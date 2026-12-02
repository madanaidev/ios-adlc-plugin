"""Validate screen-specific story/test coverage and render provider-ready Markdown."""
import json
from validate_artifacts import load

def nonempty(value,label):
    if not isinstance(value,str) or not value.strip():raise ValueError('Missing '+label)

def strings(value,label):
    if not isinstance(value,list) or not value or any(not isinstance(x,str) or not x.strip() for x in value):raise ValueError('Missing '+label)

def validate(store,details,allow_unresolved=False):
    design=load(store.safe_path('design-model.json'))
    specs=load(store.safe_path('screen-specifications.json'))
    if not isinstance(specs,dict) or not isinstance(details,dict):raise ValueError('Screen specs and story details must be keyed objects')
    screens={s['id'] for s in design['screens']}
    if set(specs)!=screens:raise ValueError('Screen specification coverage mismatch')
    requirements={q['id'] for q in load(store.safe_path('requirements.json'))['requirements']}
    all_components=set();all_ac=set()
    for sid,spec in specs.items():
        for k in ('name','purpose','sourceEvidence','layoutRules','safeAreas','responsiveRules','themeRules','localizationRules','accessibilityRules'):nonempty(spec.get(k),sid+' '+k)
        if spec.get('figmaNodeId')!=next(s['figmaNodeId'] for s in design['screens'] if s['id']==sid):raise ValueError('Screen node mismatch')
        if not spec.get('components'):raise ValueError('Screen components missing')
        ids=set()
        for c in spec['components']:
            for k in ('id','name','role','sourceEvidence','layout','appearance','accessibility'):nonempty(c.get(k),k)
            if c['id'] in all_components:raise ValueError('Duplicate component ID')
            ids.add(c['id']);all_components.add(c['id'])
            if not isinstance(c.get('resourceRefs'),list) or not isinstance(c.get('interactive'),bool):raise ValueError('Resource/interaction declaration missing')
            if c['interactive']:
                for k in ('trigger','destination','guard','backBehavior','decisionSource'):nonempty(c.get('interaction',{}).get(k),k)
                if c['interaction'].get('sourceKind') not in (('observed','approved','unknown') if allow_unresolved else ('observed','approved')):raise ValueError('Navigation must be observed or user-approved')
        criteria=spec.get('acceptanceCriteria',[])
        if not criteria:raise ValueError('Screen acceptance criteria missing')
        ac_ids=set()
        for ac in criteria:
            for k in ('id','given','when','then','sourceEvidence'):nonempty(ac.get(k),k)
            if ac['id'] in all_ac:raise ValueError('Duplicate acceptance criterion ID')
            all_ac.add(ac['id']);ac_ids.add(ac['id'])
            if not ac.get('componentIds') or not set(ac['componentIds']).issubset(ids):raise ValueError('Criterion component linkage invalid')
        strings(spec.get('requiredUITestCategories'),'UI test categories')
        strings(spec.get('requiredUnitTestCategories'),'unit test categories')
    covered=set();aggregate_components={sid:set() for sid in screens};aggregate_criteria={sid:set() for sid in screens}
    for plan_id,d in details.items():
        strings(d.get('requirementIds'),'story requirements')
        if not set(d['requirementIds']).issubset(requirements):raise ValueError('Unknown story requirement')
        if not isinstance(d.get('screenIds'),list) or not set(d['screenIds']).issubset(screens):raise ValueError('Unknown story screen')
        for k in ('componentResponsibilities','definitionOfDone','apiImpact','dataImpact','securityImpact','environmentImpact'):nonempty(d.get(k),k)
        for sid in d['screenIds']:
            covered.add(sid);spec=specs[sid]
            component_ids={c['id'] for c in spec['components']};criteria_ids={c['id'] for c in spec['acceptanceCriteria']}
            required_components=set(d.get('componentIds',component_ids));required_criteria=set(d.get('acceptanceCriteriaIds',criteria_ids))
            if not required_components.issubset(component_ids) or not required_criteria.issubset(criteria_ids):raise ValueError('Story scope contains unknown screen component/criterion')
            aggregate_components[sid].update(required_components);aggregate_criteria[sid].update(required_criteria)
            ui_components=set();ui_criteria=set();tags={'unit':set(),'ui':set()}
            for kind in ('unit','ui'):
                for case in d['testSubtasks'][kind]:
                    if sid not in case.get('screenIds',[]):continue
                    for k in ('testData','priority','automationName'):nonempty(case.get(k),k)
                    if not case.get('componentIds') or not set(case['componentIds']).issubset(component_ids):raise ValueError('Test component linkage invalid')
                    if not case.get('acceptanceCriteriaIds') or not set(case['acceptanceCriteriaIds']).issubset(criteria_ids):raise ValueError('Test acceptance linkage invalid')
                    strings(case.get('stepsDetailed'),'numbered test steps');strings(case.get('expectedResults'),'test assertions')
                    strings(case.get('categories'),'test categories');tags[kind].update(case['categories'])
                    if kind=='ui':ui_components.update(case['componentIds']);ui_criteria.update(case['acceptanceCriteriaIds'])
            if not required_components.issubset(ui_components) or not required_criteria.issubset(ui_criteria):raise ValueError('UI tests must cover every approved component and criterion: '+sid)
            for kind,field in (('unit','requiredUnitTestCategories'),('ui','requiredUITestCategories')):
                if not set(spec[field]).issubset(tags[kind]):raise ValueError('Missing '+kind+' test category for '+sid)
    if covered!=screens:raise ValueError('Stories must cover all screens')
    for sid,spec in specs.items():
        if aggregate_components[sid]!={c['id'] for c in spec['components']} or aggregate_criteria[sid]!={a['id'] for a in spec['acceptanceCriteria']}:raise ValueError('Story scopes omit screen components/criteria')
    return specs

def render_story(detail,specs):
    lines=['## Purpose',detail['description'],'','## Scope',detail['scope'],'','## Out of scope',detail['outOfScope'],'','## Branch',detail['branchName'],'','## Dependencies',json.dumps(detail['dependencies']), '','## Implementation',detail['implementationNotes'],detail['componentResponsibilities']]
    for sid in detail['screenIds']:
        s=specs[sid];lines += ['','## Screen: '+s['name']+' ('+sid+')','Figma node: '+s['figmaNodeId'],s['purpose'],'Source: '+s['sourceEvidence']]
        for c in s['components']:
            lines += ['','### '+c['id']+' — '+c['name'],'Role: '+c['role'],'Layout: '+c['layout'],'Appearance: '+c['appearance'],'Accessibility: '+c['accessibility'],'Resources: '+json.dumps(c['resourceRefs']),'Source: '+c['sourceEvidence']]
            if 'copy' in c:lines += ['Copy: '+c['copy']]
            if c['interactive']:lines += ['Interaction: '+json.dumps(c['interaction'],ensure_ascii=False)]
        if s.get('interactionInventory'):
            lines += ['','### Interaction contracts',json.dumps(s['interactionInventory'],ensure_ascii=False,indent=2,sort_keys=True)]
        for k in ('layoutRules','safeAreas','responsiveRules','themeRules','localizationRules','accessibilityRules'):lines += ['',k+': '+s[k]]
        lines += ['','### Acceptance criteria']
        for ac in s['acceptanceCriteria']:lines += [ac['id']+': Given '+ac['given']+', when '+ac['when']+', then '+ac['then']]
    for k in ('apiImpact','dataImpact','securityImpact','environmentImpact','definitionOfDone'):lines += ['',k+': '+detail[k]]
    for kind in ('unit','ui'):
        lines += ['','## '+kind.upper()+' test cases']
        for case in detail['testSubtasks'][kind]:lines += ['',render_case(case)]
    return '\n'.join(lines)+'\n'

def render_case(c):
    lines=[c['caseId']+' — '+c['title'],'Preconditions: '+c['preconditions'],'Test data: '+c.get('testData',''),'Priority: '+c.get('priority',''),'Automation: '+c.get('automationName',''),'Criteria: '+', '.join(c.get('acceptanceCriteriaIds',[])),'Components: '+', '.join(c.get('componentIds',[])),'Steps:']
    if c.get('scenario'):lines += ['Scenario: '+c['scenario']]
    if c.get('riskAssertions'):lines += ['Risk assertions: '+json.dumps(c['riskAssertions'],ensure_ascii=False,sort_keys=True)]
    if c.get('interactionAssertions'):lines += ['Interaction assertions: '+json.dumps(c['interactionAssertions'],ensure_ascii=False,sort_keys=True)]
    if c.get('seedRecordIds'):lines += ['QA records: '+', '.join(c['seedRecordIds'])]
    lines += [str(i)+'. '+x for i,x in enumerate(c.get('stepsDetailed',[c['steps']]),1)]
    lines += ['Expected results:']+['- '+x for x in c.get('expectedResults',[c['expectedResult']])]
    return '\n'.join(lines)
