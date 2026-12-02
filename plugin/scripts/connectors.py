"""Executable normalized connector adapters; authentication/SDK calls are host-owned.

Implement search_pages and create on a host connector using its discovered MCP schema.
Never let a service tool error masquerade as an empty successful result.
"""
import hashlib
import json
from datetime import datetime, timezone
from typing import Protocol
from adlc import atomic
from validate_artifacts import load, validate_schema
from run_store import RunStore

class JiraConnector(Protocol):
    environment: str
    search_tool: str
    create_tool: str
    def project_issue_types(self, project: str) -> set[str]: ...
    def search_pages(self, project: str, marker: str):
        """Yield all result pages, each a list of normalized {key,target,marker,tool,environment}."""
        ...
    def read_issue(self, project: str, key: str) -> dict: ...
    def subtask_issue_type(self, project: str) -> str: ...
    def create(self, project: str, payload: dict) -> dict:
        """Return the actual normalized Jira key, marker, target, tool and environment."""
        ...

class GitHubReadbackConnector(Protocol):
    """Host adapter invokes discovered authenticated MCP schemas, not fabricated JSON."""
    environment: str
    read_tool: str
    def read_pr(self,url: str) -> dict:
        """Return observed url/headRefOid/headRefName/statusCheckRollup from the provider."""
        ...

def create_jira_plan(store: RunStore, connector: JiraConnector, project: str, authorization: dict):
    """Execute and journal a validated plan. Never retry an uncertain create."""
    plan=load(store.safe_path('jira-plan.json'));validate_schema('jira-plan',plan)
    store.validate_bundle()
    from quality_policy import policy, stories
    from screen_contract import render_story
    rich=policy(store)
    details=load(store.safe_path('jira-story-details.json')) if rich else {}
    specs=load(store.safe_path('screen-specifications.json')) if rich else {}
    if rich:stories(store)
    types=connector.project_issue_types(project)
    if any(i['issueType'] not in types for i in plan['issues']):raise ValueError('Project issue types do not support this plan')
    if connector.environment not in ('live','test'):raise ValueError('Connector must declare live or test environment')
    if not connector.search_tool or not connector.create_tool:raise ValueError('Discovered tool identities required')
    # Authorization is required before dispatch; reads and confirmed reuse remain possible.
    receipts={}
    if store.safe_path('jira-receipts.json').is_file():receipts=load(store.safe_path('jira-receipts.json'))
    for issue in plan['issues']:
        payload={k:issue[k] for k in ('issueType','summary','description','acceptanceCriteria','sourceRequirements','sourceScreens') if k in issue}
        if rich:payload['description']=render_story(details[issue['planId']],specs)
        source_id='+'.join(sorted(issue['sourceRequirements']))
        # Marker is stable across run IDs and plan reordering.
        effect=store.prepare_effect('jira',project,source_id,payload)
        marker=effect['marker']
        if effect['state']!='confirmed':
            matches=[]
            for page in connector.search_pages(project,marker):
                if not isinstance(page,list):raise ValueError('Invalid paginated search response')
                matches.extend(page)
            if rich:
                for match in matches:
                    actual=connector.read_issue(project,match['key'])
                    if actual.get('description')!=payload['description']:raise ValueError('Existing story content requires explicit reconciliation')
                    match['descriptionSha256']=hashlib.sha256(payload['description'].encode()).hexdigest()
            unique={m['key']:m for m in matches}
            search={'tool':connector.search_tool,'allPagesRead':True,'searchedAt':datetime.now(timezone.utc).isoformat(),'environment':connector.environment}
            effect=store.search_result(marker,list(unique.values()),search)
            if effect['state']=='ready':
                store.dispatch(marker,authorization)
                try:
                    # Marker injected after payload hashing; mutation of payload isn't used as authorization.
                    receipt=connector.create(project,{**payload,'marker':marker})
                    if receipt.get('environment')!=connector.environment:raise ValueError('Create environment mismatch')
                    if rich:
                        if not hasattr(connector,'read_issue'):raise ValueError('Quality adapter requires read_issue')
                        actual=connector.read_issue(project,receipt['key'])
                        if actual.get('description')!=payload['description']:raise ValueError('Jira content read-back mismatch')
                        receipt['descriptionSha256']=hashlib.sha256(payload['description'].encode()).hexdigest()
                    effect=store.confirm(marker,receipt)
                except Exception:
                    store.uncertain(marker)
                    raise
        receipt=effect['receipt']
        if receipt.get('environment')!=connector.environment:raise ValueError('Existing receipt environment mismatch')
        if rich:
            if not hasattr(connector,'read_issue'):raise ValueError('Quality adapter requires provider read_issue verification')
            actual=connector.read_issue(project,receipt['key'])
            if actual.get('description')!=payload['description']:raise ValueError('Provider description differs from approved rendered story')
        receipts[issue['planId']]=receipt
        issue['duplicateSearch']={'performed':True,'matches':[receipt['key']]}
        atomic(store.safe_path('jira-receipts.json'),receipts)
        # Persist partial success so later phase failure does not erase confirmed keys.
        plan['createdKeys']=list(dict.fromkeys(r['key'] for r in receipts.values()))
        atomic(store.safe_path('jira-plan.json'),plan)
    plan['mode']='approved_create';validate_schema('jira-plan',plan)
    atomic(store.safe_path('jira-plan.json'),plan)
    trace=load(store.safe_path('traceability.json'))
    for link in trace['links']:
        link['jiraKeys']=list(dict.fromkeys(receipts[i['planId']]['key'] for i in plan['issues'] if link['requirementId'] in i['sourceRequirements']))
    atomic(store.safe_path('traceability.json'),trace);store.validate_bundle()
    return receipts

def create_jira_test_subtasks(store, connector, project, authorization):
    """Create/reuse detailed test subtasks; host adapter discovers actual subtask type."""
    from quality_policy import stories
    from screen_contract import render_case
    stories(store)
    if not hasattr(connector,'read_issue') or not hasattr(connector,'subtask_issue_type'):
        raise ValueError('Adapter must support read-back and discover a subtask issue type')
    issue_type=connector.subtask_issue_type(project)
    if issue_type not in connector.project_issue_types(project):raise ValueError('Unknown provider subtask type')
    parents=load(store.safe_path('jira-receipts.json'));details=load(store.safe_path('jira-story-details.json'))
    receipts=load(store.safe_path('jira-test-receipts.json')) if store.safe_path('jira-test-receipts.json').exists() else {}
    for pid,d in details.items():
        parent=parents[pid];store.confirmed_receipt('jira',parent)
        for kind in ('unit','ui'):
            for case in d['testSubtasks'][kind]:
                payload={'issueType':issue_type,'parentKey':parent['key'],'summary':case['caseId']+' '+case['title'],'description':render_case(case),'testKind':kind,'branchName':d['branchName']}
                effect=store.prepare_effect('jira',project,'test-case/'+case['caseId'],payload);marker=effect['marker']
                if effect['state']!='confirmed':
                    matches={m['key']:m for page in connector.search_pages(project,marker) for m in page}
                    for match in matches.values():
                        actual=connector.read_issue(project,match['key'])
                        if actual.get('description')!=payload['description'] or actual.get('parentKey')!=parent['key']:raise ValueError('Existing test case requires explicit reconciliation')
                        match['parentKey']=actual['parentKey'];match['descriptionSha256']=hashlib.sha256(payload['description'].encode()).hexdigest()
                    effect=store.search_result(marker,list(matches.values()),{'tool':connector.search_tool,'allPagesRead':True,'searchedAt':datetime.now(timezone.utc).isoformat(),'environment':connector.environment})
                    if effect['state']=='ready':
                        store.dispatch(marker,authorization)
                        try:
                            receipt=connector.create(project,{**payload,'marker':marker})
                            if receipt.get('parentKey')!=parent['key'] or receipt.get('environment')!=connector.environment:raise ValueError('Subtask response parent/environment mismatch')
                            actual=connector.read_issue(project,receipt['key'])
                            if actual.get('description')!=payload['description'] or actual.get('parentKey')!=parent['key']:raise ValueError('Subtask read-back mismatch')
                            receipt['descriptionSha256']=hashlib.sha256(payload['description'].encode()).hexdigest()
                            effect=store.confirm(marker,receipt)
                        except Exception:
                            if store.effect(marker)['state']=='dispatched':store.uncertain(marker)
                            raise
                receipt=effect['receipt'];actual=connector.read_issue(project,receipt['key'])
                if actual.get('description')!=payload['description'] or actual.get('parentKey')!=parent['key']:raise ValueError('Subtask read-back differs from approved test case')
                receipts[case['caseId']]=receipt;atomic(store.safe_path('jira-test-receipts.json'),receipts)
    return receipts
