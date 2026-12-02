"""Deterministic current-input packet: approval is checked by the host workflow."""
from validate_artifacts import load
from run_store import digest

INPUTS=('SRS.md','srs-model.json','requirements.json','screen-specifications.json','jira-story-details.json','jira-receipts.json','jira-test-receipts.json','test-plan.json','design-blueprint.json','api-contracts.md','architecture.md','qa-data-plan.json','edge-case-matrix.json','design-trace.json')

def build(store):
    from fidelity_contract import validate_blueprint
    blueprint,_,_=validate_blueprint(store)
    hashes={name:digest(store.safe_path(name)) for name in INPUTS}
    specs=load(store.safe_path('screen-specifications.json'))
    stories=load(store.safe_path('jira-story-details.json'))
    from screen_contract import validate
    validate(store,stories)
    screens={}
    for sid,design in blueprint['screens'].items():
        linked={key:value for key,value in stories.items() if sid in value['screenIds']}
        if not linked:raise ValueError('No approved story for screen: '+sid)
        tests={kind:[dict(case,storyId=key) for key,story in linked.items() for case in story['testSubtasks'][kind] if sid in case.get('screenIds',[])] for kind in ('unit','ui')}
        screens[sid]={'design':design,'specification':specs[sid],'stories':linked,'tests':tests,'requirementIds':sorted({q for story in linked.values() for q in story['requirementIds']}),'vModel':{'requirements':'UI acceptance criteria and critical journeys','screenDesign':'UI state, navigation and visual comparison','architecture':'Unit tests against production ViewModels and domain logic','apiContracts':'Real QA API integration tests including errors and persistence'}}
    return {'formatVersion':1,'inputHashes':hashes,'screens':screens}

def validate_current(store):
    actual=load(store.safe_path('implementation-context.json'))
    if actual!=build(store):raise ValueError('Implementation screen context is stale or incomplete; regenerate from current Jira/SRS/design/tests')
