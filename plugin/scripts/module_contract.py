"""Validate consolidated product modules and approved integration scope."""
import re
from validate_artifacts import load,validate_schema

def validate(store):
    plan=load(store.safe_path('module-plan.json'))
    validate_schema('module-plan',plan)
    reqs={q['id'] for q in load(store.safe_path('requirements.json'))['requirements']}
    screens={s['id'] for s in load(store.safe_path('design-model.json'))['screens']}
    if not isinstance(plan,dict) or not isinstance(plan.get('modules'),list) or not plan['modules']:raise ValueError('Module plan is required')
    ids=set();covered_req=set();covered_screens=set()
    for module in plan['modules']:
        for key in ('id','name','purpose','scope','outOfScope','decisionSource'):
            if not isinstance(module.get(key),str) or not module[key].strip():raise ValueError('Missing module '+key)
        if module['id'] in ids:raise ValueError('Duplicate module ID')
        ids.add(module['id'])
        for key,known,covered in (('requirementIds',reqs,covered_req),('screenIds',screens,covered_screens)):
            values=module.get(key)
            if not isinstance(values,list) or not set(values).issubset(known):raise ValueError('Unknown module '+key)
            covered.update(values)
        if not isinstance(module.get('flows'),list):raise ValueError('Module flows must be explicit')
        for flow in module['flows']:
            for key in ('trigger','destination','sourceEvidence'):
                if not isinstance(flow.get(key),str) or not flow[key].strip():raise ValueError('Missing flow '+key)
            if flow.get('sourceKind') not in ('observed','approved'):raise ValueError('Unresolved module flow blocks approval')
    if covered_req!=reqs or covered_screens!=screens:raise ValueError('Module plan coverage mismatch')
    scope=load(store.safe_path('integration-scope.json'))
    validate_schema('integration-scope',scope)
    if not re.fullmatch(r'[A-Z][A-Z0-9_]*',scope.get('jira','')):raise ValueError('Jira project scope required')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',scope.get('github','')):raise ValueError('GitHub owner/repository scope required')
    if scope['jira']!=load(store.safe_path('project-profile.json'))['jiraProject']:raise ValueError('Integration/project Jira scope mismatch')
    allowed=scope.get('allowedActions',[])
    if not isinstance(allowed,list) or not allowed or set(allowed)-{'jira.create','jira.update','github.create'}:raise ValueError('Invalid approved integration actions')
    return plan,scope

def authorize(store, service,target,action):
    from quality_policy import require_approval
    require_approval(store)
    _,scope=validate(store)
    if scope.get(service)!=target or action not in scope['allowedActions']:raise ValueError('Action or target is outside approved module execution scope')
