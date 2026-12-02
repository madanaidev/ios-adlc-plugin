"""Project-wide QA data, contract and scenario coverage. No database mutations."""
import json,re
from validate_artifacts import load
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

DOCUMENTS=('qa-data-plan.json','edge-case-matrix.json')
RISKS=('render','accessibility','responsive','locale-theme','navigation','rapid-tap','validation','boundary','empty','loading','timeout','network-error','unauthorized','forbidden','malformed-response','retry-cancellation','pagination','persistence','money-rounding','inventory','session-expiry','logout-isolation','demo-payment','demo-otp')
BASE={'render','accessibility','responsive','locale-theme'}
UNIT_RISKS={'navigation','rapid-tap','validation','boundary','malformed-response','retry-cancellation','timeout','network-error','unauthorized','forbidden','money-rounding','inventory','session-expiry','logout-isolation'}


def enabled(store):
    row=store.db.execute("SELECT value FROM metadata WHERE key='qualityPolicy'").fetchone()
    return bool(row and int(row[0])>=3)


def text(value,label):
    if not isinstance(value,str) or not value.strip():raise ValueError('Missing '+label)


def validate_pointer(path):
    if not isinstance(path,str) or (path and not path.startswith('/')) or re.search(r'~(?![01])',path):raise ValueError('Invalid JSON pointer')

def pointer(value,path):
    validate_pointer(path)
    if path=='':return value
    for part in path[1:].split('/'):
        part=part.replace('~1','/').replace('~0','~')
        if isinstance(value,list):
            if not part.isascii() or not part.isdigit() or (len(part)>1 and part.startswith('0')):raise ValueError('Invalid array JSON pointer index')
            try:value=value[int(part)]
            except IndexError as exc:raise ValueError('JSON pointer index out of range') from exc
        else:value=value[part]
    return value


def plan(store):
    from fidelity_contract import validate_blueprint
    blueprint,_,_=validate_blueprint(store)
    specs=load(store.safe_path('screen-specifications.json'))
    details=load(store.safe_path('jira-story-details.json'))
    data=load(store.safe_path('qa-data-plan.json'));matrix=load(store.safe_path('edge-case-matrix.json'))
    if data.get('environment') not in ('qa','test'):raise ValueError('Design seed data is QA/test only')
    for field in ('databaseTarget','seedCommand','resetCommand','migrationCommand','isolationPolicy','secretPolicy'):text(data.get(field),field)
    if data.get('productionSeedAllowed') is not False:raise ValueError('QA seed must exclude production')
    if set(data.get('screens',{}))!=set(specs) or set(matrix.get('screens',{}))!=set(specs):raise ValueError('Project QA screen coverage mismatch')
    datasets=data.get('datasets',{});endpoints=data.get('endpoints',{})
    if not isinstance(datasets,dict) or not isinstance(endpoints,dict):raise ValueError('Datasets/endpoints must be keyed objects')
    record_ids=set()
    for did,dataset in datasets.items():
        for field in ('entity','keyField','decisionSource'):text(dataset.get(field),field)
        if not dataset.get('records'):raise ValueError('Empty QA dataset')
        local=set()
        for record in dataset['records']:
            values=record.get('values',{});key=values.get(dataset['keyField'])
            if not isinstance(key,str) or not key or key in local:raise ValueError('Stable unique QA record keys required')
            local.add(key);record_ids.add(did+'|'+key)
            if set(record.get('provenance',{}))!=set(values):raise ValueError('QA field provenance coverage mismatch')
            for field,origin in record['provenance'].items():
                if origin.get('kind')=='observed':
                    sid=origin.get('screenId');nid=origin.get('nodeId')
                    node=next((n for n in blueprint['screens'].get(sid,{}).get('nodes',[]) if n['id']==nid),None)
                    if not node or origin.get('sourceText')!=node.get('copy'):raise ValueError('QA observed field differs from source')
                    if values[field]!=node['copy']:
                        text(origin.get('normalizationRule'),'typed normalization rule')
                        if origin.get('normalizedValue')!=values[field]:raise ValueError('QA normalized value differs')
                elif origin.get('kind')=='synthetic':
                    text(origin.get('reason'),'synthetic field reason');text(origin.get('decisionSource'),'synthetic decision source')
                else:raise ValueError('Unclassified QA field')
    for eid,endpoint in endpoints.items():
        for field in ('method','path','decisionSource'):text(endpoint.get(field),field)
        if endpoint['method'] not in ('GET','POST','PUT','PATCH','DELETE'):raise ValueError('Invalid API method')
        if not isinstance(endpoint.get('responseSchema'),dict) or not endpoint['responseSchema']:raise ValueError('API response schema required')
        try:Draft202012Validator.check_schema(endpoint['responseSchema'])
        except SchemaError as exc:raise ValueError('Invalid API response schema') from exc
        if not endpoint.get('assertions'):raise ValueError('API seed assertions required')
        for assertion in endpoint['assertions']:
            validate_pointer(assertion.get('pointer'))
            if 'equals' not in assertion:raise ValueError('Exact API assertion oracle required')
            if assertion.get('recordId') not in record_ids:raise ValueError('API assertion unknown QA record')
            did,key=assertion['recordId'].split('|',1)
            record=next(r['values'] for r in datasets[did]['records'] if r['values'][datasets[did]['keyField']]==key)
            if assertion.get('field') not in record or record[assertion['field']]!=assertion['equals']:raise ValueError('API oracle differs from seed field')
    cases={};automation=set()
    for detail in details.values():
        for kind in ('unit','ui'):
            for case in detail['testSubtasks'][kind]:
                cid=case['caseId'];identity=(kind,case['automationName'].removesuffix('()'))
                if cid in cases or identity in automation:raise ValueError('Duplicate QA case/automation ID')
                cases[cid]=(kind,case);automation.add(identity)
    for sid,spec in specs.items():
        binding=data['screens'][sid]
        if binding.get('mode') not in ('api','static'):raise ValueError('Screen data mode required')
        if binding['mode']=='static':text(binding.get('reason'),'static screen data reason')
        else:
            if not binding.get('endpointIds') or not set(binding['endpointIds']).issubset(endpoints):raise ValueError('Screen API binding missing')
            if not binding.get('recordIds') or not set(binding['recordIds']).issubset(record_ids):raise ValueError('Screen QA record binding missing')
            fields=binding.get('fieldBindings')
            if not isinstance(fields,list):raise ValueError('Screen API field bindings required')
            observed=set()
            for rid in binding['recordIds']:
                did,key=rid.split('|',1);dataset=datasets[did]
                record=next(r for r in dataset['records'] if r['values'][dataset['keyField']]==key)
                observed.update((rid,f,o['nodeId']) for f,o in record['provenance'].items() if o.get('kind')=='observed' and o.get('screenId')==sid)
            covered=set()
            for field in fields:
                eid=field.get('endpointId');rid=field.get('recordId');nid=field.get('nodeId')
                if eid not in binding['endpointIds'] or rid not in binding['recordIds']:raise ValueError('Screen field endpoint/record differs')
                node=next((n for n in blueprint['screens'][sid]['nodes'] if n['id']==nid and not n['systemChrome']),None)
                if not node or 'copy' not in node:raise ValueError('Screen API field must bind a source text node')
                assertion=next((a for a in endpoints[eid]['assertions'] if a['recordId']==rid and a['field']==field.get('field') and a['pointer']==field.get('pointer')),None)
                if not assertion:raise ValueError('Screen field lacks exact API seed assertion')
                if assertion['equals']!=node['copy']:
                    text(field.get('displayRule'),'API-to-screen display rule')
                    if field.get('expectedCopy')!=node['copy']:raise ValueError('Screen formatted value differs from source')
                covered.add((rid,field['field'],nid))
            if not observed.issubset(covered):raise ValueError('Observed screen data field omitted from API binding')
        applicability=matrix['screens'][sid].get('risks',{})
        if set(applicability)!=set(RISKS):raise ValueError('Every screen risk needs an applicability decision')
        mandatory=BASE|({'navigation','rapid-tap'} if any(c['interactive'] for c in spec['components']) else set())
        if binding['mode']=='api':mandatory|={'loading','empty','timeout','network-error','unauthorized','malformed-response','retry-cancellation'}
        for risk,entry in applicability.items():
            text(entry.get('reason'),'risk applicability reason')
            if type(entry.get('applicable'))!=bool or (risk in mandatory and not entry['applicable']):raise ValueError('Required QA risk cannot be waived: '+risk)
            if entry['applicable']:
                if not entry.get('caseIds'):raise ValueError('Applicable QA risk has no test cases: '+risk)
                kinds=set()
                for cid in entry['caseIds']:
                    if cid not in cases:raise ValueError('Unknown edge-case test ID')
                    kind,case=cases[cid];kinds.add(kind)
                    if sid not in case['screenIds'] or risk not in case.get('categories',[]):raise ValueError('Edge-case test linkage differs')
                    if not case.get('scenario') or risk not in case.get('riskAssertions',{}):raise ValueError('Risk-specific setup/oracle required')
                    text(case['riskAssertions'][risk],'risk assertion')
                if risk in ('render','accessibility','responsive','locale-theme','navigation') and 'ui' not in kinds:raise ValueError('UI risk needs UI test')
                if risk in UNIT_RISKS and 'unit' not in kinds:raise ValueError('Domain risk needs unit test')
    for eid, endpoint in endpoints.items():
        consumer = endpoint.get('clientContract', {})
        if not isinstance(consumer,dict):raise ValueError('Client contract must be an object')
        for field in ('model', 'decoder', 'sourcePath'):
            text(consumer.get(field), 'client contract ' + field)
        ids = consumer.get('unitCaseIds')
        if not isinstance(ids, list) or not ids:
            raise ValueError('Native decoder cases required for every API endpoint')
        for cid in ids:
            if cid not in cases or cases[cid][0] != 'unit':
                raise ValueError('Client decoder must map to a planned native unit case')
            case = cases[cid][1]
            if 'malformed-response' not in case.get('categories', []):
                raise ValueError('Client decoder case needs malformed-response coverage')
            text(case.get('riskAssertions', {}).get('malformed-response'), 'native decoder oracle')
    return data,matrix,cases


def runtime(store):
    from quality_policy import evidence_file
    data,_,cases=plan(store);report=load(store.safe_path('qa-data-receipt.json'))
    import hashlib
    if report.get('implementationSha256')!=hashlib.sha256(store.safe_path('implementation.json').read_bytes()).hexdigest():raise ValueError('Stale QA API implementation evidence')
    if report.get('planSha256')!=hashlib.sha256(store.safe_path('qa-data-plan.json').read_bytes()).hexdigest():raise ValueError('Stale QA seed receipt')
    if report.get('environment')!=data['environment'] or report.get('databaseTarget')!=data['databaseTarget'] or report.get('fixtureOnly') is not False:raise ValueError('Real isolated QA database evidence required')
    for key in ('migrationEvidence','seedEvidence','resetEvidence','isolationEvidence'):evidence_file(store,report[key])
    rows=load(evidence_file(store,report['databaseEvidence']))
    if rows.get('datasets')!={did:[r['values'] for r in d['records']] for did,d in data['datasets'].items()}:raise ValueError('Persisted QA rows differ from seed plan')
    if set(report.get('endpoints',{}))!=set(data['endpoints']):raise ValueError('QA API observation coverage mismatch')
    for eid,contract in data['endpoints'].items():
        observed=report['endpoints'][eid]
        if observed.get('status')!='passed' or observed.get('httpStatus')!=contract.get('successStatus',200):raise ValueError('QA API request failed')
        payload=load(evidence_file(store,observed['responseEvidence']))
        request=load(evidence_file(store,observed['requestEvidence']))
        if request.get('method')!=contract['method'] or request.get('path')!=contract['path'] or request.get('databaseTarget')!=data['databaseTarget']:raise ValueError('QA API request target differs from contract')
        if list(Draft202012Validator(contract['responseSchema']).iter_errors(payload)):raise ValueError('QA API response schema fails')
        consumer = observed.get('clientContract', {})
        if consumer.get('runner') != 'xcodebuild' or consumer.get('status') != 'passed' or consumer.get('fixtureOnly') is not False:
            raise ValueError('Native consumer decoder execution required; static/API schema checks are insufficient')
        if consumer.get('responseSha256') != observed['responseEvidence']['sha256']:
            raise ValueError('Client decoder sample differs from actual API observation')
        expected = contract['clientContract']
        if consumer.get('model') != expected['model'] or consumer.get('decoder') != expected['decoder']:
            raise ValueError('Native decoder identity differs from plan')
        evidence_file(store, consumer['sourceEvidence'], store.snapshot()['input']['repository'])
        if consumer['sourceEvidence']['path'] != expected['sourcePath']:
            raise ValueError('Native decoder source path differs from plan')
        from xcode_runner import test_nodes
        native = test_nodes(load(evidence_file(store, consumer['executionEvidence'])))
        ids = consumer.get('testIds', [])
        if not isinstance(ids,list) or any(not isinstance(t,str) or not t.strip() for t in ids):
            raise ValueError('Native decoder test IDs must be a nonempty string list')
        if any(native.get(t.removesuffix('()')) != 'Passed' for t in ids):
            raise ValueError('Client decoder did not execute/pass in parsed xcresult')
        planned = [cases[cid][1]['automationName'].removesuffix('()') for cid in expected['unitCaseIds']]
        if not ids or set(t.split('/')[-1].removesuffix('()') for t in ids) != set(planned):
            raise ValueError('Native decoder test coverage differs from plan')
        for assertion in contract['assertions']:
            if pointer(payload,assertion['pointer'])!=assertion['equals']:raise ValueError('QA API response differs from seeded data')
    return True


def execution(store,kind,case_ids=None):
    from quality_policy import evidence_file
    _,_,cases=plan(store)
    report=load(store.safe_path('qa-test-results.json'));results=report.get(kind,{})
    import hashlib
    expected={name:hashlib.sha256(store.safe_path(name).read_bytes()).hexdigest() for name in ('implementation.json','edge-case-matrix.json','qa-data-plan.json','jira-story-details.json',kind+'-tests.json')}
    if any(report.get('inputHashes',{}).get(name)!=h for name,h in expected.items()):raise ValueError('Stale QA execution inputs')
    required={cid:case for cid,(k,case) in cases.items() if k==kind}
    if case_ids is not None:
        if not case_ids or not set(case_ids).issubset(required) or not set(case_ids).issubset(results):raise ValueError('Story executed QA test case coverage mismatch')
        required={cid:required[cid] for cid in case_ids}
    elif set(results)!=set(required):raise ValueError('Executed QA test case coverage mismatch')
    manifest=load(store.safe_path(kind+'-tests.json'))
    identifiers={tid.removesuffix('()') for entry in manifest['entries'] for tid in entry['testIds']}
    for cid,case in required.items():
        result=results[cid];tid=result.get('testId','').removesuffix('()')
        if result.get('status')!='passed' or tid not in identifiers or tid.split('/')[-1]!=case['automationName'].removesuffix('()'):raise ValueError('QA case is skipped/failed/unmapped')
        evidence_file(store,result['executionEvidence'])
    return True
