import json
import unittest
from pathlib import Path
import test_quality_policy as fixtures
from quality_policy import approve, documentation_digest
from stage_design_resources import stage


class StageDesignResourcesTests(unittest.TestCase):
    def setUp(self):
        self.f=fixtures.QualityPolicyTests();self.f.setUp();self.f.docs()
        approve(self.f.s,{'approved':True,'approvedBy':'fixture user','decisionSource':'synthetic unit fixture','approvedAt':'2026-10-07','documentDigest':documentation_digest(self.f.s)})
        self.f.s.db.execute("UPDATE phases SET status='running' WHERE name='implementation'")
    def tearDown(self):self.f.tearDown()
    def run_stage(self):return stage(self.f.s,'App/Assets.xcassets','App/Localizable.xcstrings','en')
    def test_exact_copy_colors_and_asset_bytes(self):
        result=self.run_stage();catalog=json.loads((self.f.root/'App/Localizable.xcstrings').read_text())
        self.assertEqual(catalog['strings']['SCR-ONE.1:2']['localizations']['en']['stringUnit']['value'],'Exact copy')
        name=result['colors']['SCR-ONE|1:2|text']
        color=json.loads((self.f.root/'App/Assets.xcassets'/f'{name}.colorset/Contents.json').read_text())
        self.assertEqual(float(color['colors'][0]['color']['components']['red']),250/255)
        from fidelity_contract import file_hash
        blueprint=json.loads((self.f.s.root/'design-blueprint.json').read_text())
        for aid,binding in result['assets'].items():
            contents=self.f.root/binding['catalog'];images=json.loads(contents.read_text())['images']
            source=next(iter(blueprint['assets'][aid]['variants'].values()))
            self.assertEqual(file_hash(contents.parent/images[0]['filename']),source['sha256'])
            self.assertTrue(binding['requiresNativeLookup'])
    def test_idempotent(self):self.assertEqual(self.run_stage(),self.run_stage())
    def test_preserves_conflicting_strings(self):
        path=self.f.root/'App/Localizable.xcstrings';path.parent.mkdir();path.write_text('existing content')
        with self.assertRaisesRegex(ValueError,'Existing resource differs'):self.run_stage()
        self.assertEqual(path.read_text(),'existing content')
    def test_blocks_outside_repository(self):
        with self.assertRaisesRegex(ValueError,'inside approved repository'):stage(self.f.s,'../elsewhere','App/Localizable.xcstrings','en')
    def test_requires_running_phase(self):
        self.f.s.db.execute("UPDATE phases SET status='pending' WHERE name='implementation'")
        with self.assertRaisesRegex(ValueError,'Begin approved implementation'):self.run_stage()
    def test_requires_current_approval(self):
        self.f.write('api-contracts.md','materially changed API')
        with self.assertRaises(ValueError):self.run_stage()
    def test_language_must_be_approved(self):
        with self.assertRaisesRegex(ValueError,'Source language'):stage(self.f.s,'App/Assets.xcassets','App/Localizable.xcstrings','fr')
