import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from behavior_audit import inspect, audit, validate, sha, CHECKS
from interaction_fixture import fixture
from interaction_contract import FEATURES


class BehaviorAuditTests(unittest.TestCase):
    def test_nourish_sleep_and_append_is_not_real_pagination(self):
        source='func loadMoreDays() async { try? await Task.sleep(nanoseconds: 10); days.append(contentsOf: ["Monday"]) }'
        self.assertEqual(inspect(source,'VM.swift')[0]['rule'],'simulated-pagination')
    def test_real_repository_pagination_is_not_simulation(self):
        self.assertEqual(inspect('func loadMoreDays() async { let page = try await repository.fetchNext(cursor: cursor); items.append(contentsOf: page.items) }','VM.swift'),[])
    def test_all_interaction_scenarios_must_be_reviewed_and_executed(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            class Store:
                def safe_path(self,name):return root/name
                def snapshot(self):return {'input':{'repository':str(root)}}
            store=Store()
            def write(name,value):(root/name).write_text(json.dumps(value))
            (root/'V.swift').write_text('func load() { model.load() }')
            write('implementation.json',{'entries':[{'path':'V.swift','sha256':sha(root/'V.swift')}]})
            specs,stories=fixture(FEATURES)
            write('screen-specifications.json',specs);write('jira-story-details.json',stories)
            write('qa-data-plan.json',{'screens':{'S':{'mode':'api'}}})
            checks={k:{'applicable':True,'reason':'Synthetic test fixture','status':'passed','oracle':'Scenario-specific native outcomes','unitCaseIds':[stories['P']['testSubtasks']['unit'][0]['caseId']],'uiCaseIds':[stories['P']['testSubtasks']['ui'][0]['caseId']]} for k in CHECKS}
            for feature,(check,scenarios) in FEATURES.items():
                mappings=specs['S']['interactionInventory'][feature]['scenarios']
                checks[check].update({kind+'CaseIds':[cid for mapping in mappings.values() for cid in mapping[kind+'CaseIds']] for kind in ('unit','ui')})
                checks[check]['scenarioReviews']={s:{'status':'passed','evidence':'Synthetic source review fixture, not a real native run'} for s in scenarios}
            review={'producer':'producer','reviewer':'independent','reviewedAt':'fixture','sourceHashes':{'V.swift':sha(root/'V.swift')},'inputHashes':{n:sha(root/n) for n in ('screen-specifications.json','qa-data-plan.json','jira-story-details.json')},'resolutions':{},'screens':{'S':checks}}
            write('behavior-review.json',review);validate(store)
            results={kind:{case['caseId']:{'status':'passed','testId':'FixtureTests/'+case['automationName']} for case in stories['P']['testSubtasks'][kind]} for kind in ('unit','ui')}
            write('qa-test-results.json',results);validate(store,executed=True)
            cid=checks['password-visibility']['uiCaseIds'][0];results['ui'][cid]['status']='skipped';write('qa-test-results.json',results)
            with self.assertRaisesRegex(ValueError,'not passed'):validate(store,executed=True)
            del checks['load-more']['scenarioReviews']['failure-retry-same-cursor'];write('behavior-review.json',review)
            with self.assertRaisesRegex(ValueError,'scenario review incomplete'):validate(store)
            checks['load-more']['scenarioReviews']['failure-retry-same-cursor']={'status':'passed','evidence':'fixture'}
            checks['pull-refresh']['applicable']=False;write('behavior-review.json',review)
            with self.assertRaisesRegex(ValueError,'applicability differs'):validate(store)

    def test_empty_button_and_callback_are_blockers(self):
        source = 'Button(action: { /* later */ }) { Text("Like") }\nview(onAddToCart: {})'
        self.assertEqual([f['rule'] for f in inspect(source, 'View.swift')], ['empty-action', 'empty-action'])

    def test_refresh_and_load_more_cannot_be_empty_actions(self):
        source='.refreshable { /* no request */ }\nList(onLoadMore: {}, onRefresh: {})'
        self.assertEqual(len(inspect(source,'View.swift')),3)
        self.assertEqual(inspect('.refreshable { await model.refresh() }','View.swift'),[])

    def test_comments_and_string_examples_are_not_actions(self):
        self.assertEqual(inspect('// Button(action: {})\nlet help = "Button(action: {})"', 'V.swift'), [])

    def test_real_action_has_no_empty_action_finding(self):
        self.assertEqual(inspect('Button(action: { model.toggleFavorite() }) { Text("Like") }', 'V.swift'), [])

    def test_trailing_button_and_gesture_empty_actions_are_blocked(self):
        self.assertEqual(len(inspect('Button("Like") {}\nButton {} label: { Text("Add") }\n.onTapGesture {}', 'V.swift')), 3)

    def test_uploaded_silent_fallback_is_blocked_even_with_error_message(self):
        findings = inspect('do { try load() } catch { errorMessage = error.localizedDescription; self.product = ProductDetailDTO(id: id) }', 'V.swift')
        self.assertEqual(findings[0]['rule'], 'catch-sample-data')
        self.assertEqual(findings[0]['severity'], 'blocker')

    def test_error_retry_state_is_allowed(self):
        self.assertEqual(inspect('do { try load() } catch { product = nil; errorMessage = error.localizedDescription }', 'V.swift'), [])

    def test_currency_and_local_base_price_need_contract_review(self):
        findings = inspect('let basePrice = 4.50\nText("1 kg · $9.00")', 'V.swift')
        self.assertEqual({f['rule'] for f in findings}, {'local-price', 'literal-money'})
        self.assertEqual({f['severity'] for f in findings}, {'review'})

    def test_comments_do_not_supply_monetary_findings(self):
        self.assertEqual(inspect('// Example $4.50\n/* Text("$9") */', 'V.swift'), [])

    def test_audit_rejects_stale_and_escaped_sources(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); file = root / 'V.swift'; file.write_text('Button(action: {}) {}')
            with self.assertRaisesRegex(ValueError, 'Stale'):
                audit(root, [{'path': 'V.swift', 'sha256': 'old'}])
            with self.assertRaisesRegex(ValueError, 'Invalid'):
                audit(root, [{'path': '../V.swift', 'sha256': sha(file)}])
            self.assertEqual(audit(root, [{'path': 'V.swift', 'sha256': sha(file)}])['status'], 'blocked')

    def test_review_gate_rejects_staleness_missing_cases_and_false_applicability(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            class Store:
                def safe_path(self, name): return root / name
                def snapshot(self): return {'input': {'repository': str(root)}}
            store = Store()
            def write(name, value): (root / name).write_text(json.dumps(value))
            (root / 'V.swift').write_text('func load() { model.load() }')
            write('implementation.json', {'entries': [{'path': 'V.swift', 'sha256': sha(root / 'V.swift')}]})
            specs,_=fixture();specs['S']['components'][0]['interactive']=True
            write('screen-specifications.json', specs)
            write('qa-data-plan.json', {'screens': {'S': {'mode': 'api'}}})
            write('jira-story-details.json', {'P': {'testSubtasks': {kind: [{'caseId': kind + '-1', 'screenIds': ['S'], 'automationName': 'testBehavior'}] for kind in ('unit', 'ui')}}})
            checks = {k: {'applicable': True, 'reason': 'screen has this behavior', 'status': 'passed', 'oracle': 'record and state equal the approved contract', 'unitCaseIds': ['unit-1'], 'uiCaseIds': ['ui-1']} for k in CHECKS}
            for name,_ in FEATURES.values():checks[name]['applicable']=False
            review = {'producer': 'author', 'reviewer': 'reviewer', 'reviewedAt': '2026-10-14', 'sourceHashes': {'V.swift': sha(root / 'V.swift')}, 'inputHashes': {n: sha(root / n) for n in ('screen-specifications.json', 'qa-data-plan.json', 'jira-story-details.json')}, 'resolutions': {}, 'screens': {'S': checks}}
            write('behavior-review.json', review); validate(store)
            write('qa-test-results.json', {kind: {kind + '-1': {'status': 'passed', 'testId': 'Tests/testBehavior'}} for kind in ('unit', 'ui')})
            validate(store, executed=True)
            write('qa-test-results.json', {'unit': {}, 'ui': {}})
            with self.assertRaisesRegex(ValueError, 'not passed'): validate(store, executed=True)
            checks['safe-area-responsive']['applicable'] = False; write('behavior-review.json', review)
            with self.assertRaisesRegex(ValueError, 'Mandatory'): validate(store)
            checks['safe-area-responsive']['applicable'] = True
            checks['navigation-mutations']['uiCaseIds'] = ['wrong-screen']; write('behavior-review.json', review)
            with self.assertRaisesRegex(ValueError, 'another screen'): validate(store)
            checks['navigation-mutations']['uiCaseIds'] = ['ui-1']
            review['sourceHashes'] = {}; write('behavior-review.json', review)
            with self.assertRaisesRegex(ValueError, 'stale'): validate(store)


if __name__ == '__main__': unittest.main()
