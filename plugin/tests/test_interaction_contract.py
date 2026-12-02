import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from interaction_contract import validate,draft,FEATURES
from interaction_fixture import fixture


class InteractionContractTests(unittest.TestCase):
    def test_draft_cannot_pass_as_approved_specification(self):
        specs,stories=fixture(['image-slider']);generated=draft(specs)
        self.assertEqual(generated['S']['image-slider']['suggestedComponentIds'],['COMP-image-slider'])
        self.assertIsNone(generated['S']['image-slider']['applicable'])
        specs['S']['interactionInventory']=generated['S']
        with self.assertRaisesRegex(ValueError,'applicability'):validate(specs,stories)

    def test_different_screen_and_domain_names_are_not_hardcoded(self):
        specs,stories=fixture(['load-more','like-unlike'])
        specs['LIBRARY-42']=specs.pop('S');specs['LIBRARY-42']['name']='Book library'
        for kind in ('unit','ui'):
            for case in stories['P']['testSubtasks'][kind]:case['screenIds']=['LIBRARY-42']
        self.assertIn('LIBRARY-42',validate(specs,stories))
    def test_each_requested_control_has_distinct_unit_ui_scenarios(self):
        for feature in FEATURES:
            with self.subTest(feature=feature):
                specs,stories=fixture([feature]);coverage=validate(specs,stories)
                check,scenarios=FEATURES[feature]
                self.assertEqual(set(coverage['S'][check]['scenarios']),set(scenarios))

    def test_arbitrary_static_screen_needs_no_invented_features(self):
        specs,stories=fixture();self.assertTrue(all(v is None for v in validate(specs,stories)['S'].values()))

    def test_inventory_is_required_even_without_product_specific_names(self):
        specs,stories=fixture();del specs['S']['interactionInventory']
        with self.assertRaisesRegex(ValueError,'complete interaction inventory'):validate(specs,stories)

    def test_present_password_control_cannot_be_waived(self):
        specs,stories=fixture(['password-visibility']);specs['S']['interactionInventory']['password-visibility']={'applicable':False,'reason':'not needed','sourceKind':'approved','decisionSource':'fixture'}
        with self.assertRaisesRegex(ValueError,'cannot be marked'):validate(specs,stories)

    def test_each_missing_scenario_fails_for_each_control(self):
        for feature,(_,scenarios) in FEATURES.items():
            for scenario in scenarios:
                with self.subTest(feature=feature,scenario=scenario):
                    specs,stories=fixture([feature]);del specs['S']['interactionInventory'][feature]['scenarios'][scenario]
                    with self.assertRaisesRegex(ValueError,'scenario coverage'):validate(specs,stories)

    def test_one_happy_path_cannot_cover_multiple_scenarios(self):
        specs,stories=fixture(['load-more']);entries=specs['S']['interactionInventory']['load-more']['scenarios']
        first,next_key=list(entries)[:2];entries[next_key]['uiCaseIds']=entries[first]['uiCaseIds']
        with self.assertRaisesRegex(ValueError,'Distinct cases'):validate(specs,stories)

    def test_different_case_ids_cannot_alias_one_executed_test(self):
        specs,stories=fixture(['password-visibility'])
        cases=stories['P']['testSubtasks']['ui'];cases[1]['automationName']=cases[0]['automationName']
        with self.assertRaisesRegex(ValueError,'Distinct automation'):validate(specs,stories)

    def test_missing_interaction_oracle_blocks_presence_only_test(self):
        specs,stories=fixture(['image-slider']);stories['P']['testSubtasks']['ui'][0]['interactionAssertions']={}
        with self.assertRaisesRegex(ValueError,'oracle'):validate(specs,stories)

    def test_oracle_must_be_rendered_expected_result(self):
        specs,stories=fixture(['page-indicator']);stories['P']['testSubtasks']['ui'][0]['expectedResults']=['Button exists']
        with self.assertRaisesRegex(ValueError,'expected results'):validate(specs,stories)

    def test_other_screen_and_component_cases_are_rejected(self):
        for field in ('screenIds','componentIds'):
            specs,stories=fixture(['pull-refresh']);stories['P']['testSubtasks']['unit'][0][field]=['wrong']
            with self.assertRaisesRegex(ValueError,'mismatch'):validate(specs,stories)

    def test_unknown_behavior_does_not_silently_pass(self):
        specs,stories=fixture();specs['S']['interactionInventory']['invented-feature']={}
        with self.assertRaisesRegex(ValueError,'complete interaction inventory'):validate(specs,stories)

    def test_unknown_source_blocks_approval(self):
        specs,stories=fixture(['like-unlike']);specs['S']['interactionInventory']['like-unlike']['sourceKind']='unknown'
        with self.assertRaisesRegex(ValueError,'Unresolved'):validate(specs,stories)

    def test_request_and_persistence_rules_are_required(self):
        for feature in ('pull-refresh','load-more','like-unlike'):
            for field in ('requestPolicy','persistencePolicy'):
                specs,stories=fixture([feature]);del specs['S']['interactionInventory'][feature][field]
                with self.assertRaisesRegex(ValueError,field):validate(specs,stories)
