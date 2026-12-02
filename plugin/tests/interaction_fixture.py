"""Design-neutral, explicitly synthetic contract fixtures."""
from interaction_contract import FEATURES


def fixture(enabled=()):
    components=[];inventory={};cases={kind: [] for kind in ('unit', 'ui')}
    for feature, (_, scenarios) in FEATURES.items():
        item={'applicable':feature in enabled,'reason':'Synthetic fixture scope','decisionSource':'Fixture product decision','sourceKind':'approved'}
        if feature in enabled:
            cid='COMP-'+feature
            role={'like-unlike':'like-toggle','password-visibility':'password-field','pull-refresh':'refresh-control'}.get(feature,feature)
            components.append({'id':cid,'role':role,'interactive':True})
            item.update(componentIds=[cid],stateModel='Observed state and current record ID',trigger='User input',expectedTransition='Contract transition',dataSource='Approved API or local UI state',errorBehavior='Visible recovery',accessibility='Named control with state',requestPolicy='One request per intent; ignore stale generation',persistencePolicy='Approved account scoped persistence',scenarios={})
            for scenario in scenarios:
                item['scenarios'][scenario]={}
                for kind in cases:
                    case_id=kind+'-'+feature+'-'+scenario
                    oracle=feature+' '+scenario+' produces the specified state and request outcome'
                    case={'caseId':case_id,'screenIds':['S'],'componentIds':[cid],'preconditions':'Scenario-specific fixture initial state','testData':'Fixed record IDs and response sequence','automationName':'test_'+case_id.replace('-','_'),'stepsDetailed':['Arrange contract data and initial state','Perform the named scenario actions'],'expectedResults':[oracle],'interactionAssertions':{feature:{scenario:oracle}}}
                    cases[kind].append(case);item['scenarios'][scenario][kind+'CaseIds']=[case_id]
        inventory[feature]=item
    if not components:components=[{'id':'COMP-static','role':'text','interactive':False}]
    return {'S':{'components':components,'interactionInventory':inventory}}, {'P':{'testSubtasks':cases}}
