import json
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from visual_corrections import validate
from flutter_adapter import sha


class VisualCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
        evidence = self.root / 'evidence'; (evidence / 'views').mkdir(parents=True)
        self.raw = evidence / 'views/1-1.json'
        self.raw.write_text(json.dumps({'nodeId': '1:1', 'tree': {'id': '1:1', 'type': 'FRAME',
          'box': {'x': 0, 'y': 0, 'w': 100, 'h': 100}, 'children': [{'id': '1:2', 'type': 'TEXT',
          'text': 'Title', 'font': {'family': 'Fixture', 'style': 'Regular', 'weight': 400, 'letterSpacing': 0.6}}]}}))
        Image.new('RGB', (100, 100), 'white').save(evidence / 'views/1-1.png')
        (self.root / 'design-model.json').write_text(json.dumps({'screens': [{'id': 'SCR-1', 'name': 'Example', 'figmaNodeId': '1:1'}]}))
        files = {str(p.relative_to(evidence)): sha(p) for p in evidence.rglob('*') if p.is_file()}
        (self.root / 'import-receipt.json').write_text(json.dumps({'archiveSha256': 'a' * 64, 'files': files}))
        self.candidate = {'screenId': 'SCR-1', 'nodeId': '1:2', 'property': 'font.letterSpacing',
          'sourceValue': 0.6, 'value': 0, 'sourceSha256': files['views/1-1.json'],
          'referenceSha256': files['views/1-1.png'], 'status': 'candidate-pending-review',
          'reason': 'Reference geometry differs; explicit candidate for review'}

    def tearDown(self): self.temp.cleanup()

    def test_valid_candidate_preserves_raw_source_and_never_claims_approval(self):
        before = self.raw.read_bytes()
        result = validate(self.root, [self.candidate])
        self.assertEqual(result['1:2']['value'], 0)
        self.assertEqual(result['1:2']['status'], 'candidate-pending-review')
        self.assertEqual(before, self.raw.read_bytes())

    def test_changed_reference_invalidates_candidate(self):
        self.candidate['referenceSha256'] = 'b' * 64
        with self.assertRaisesRegex(ValueError, 'stale'): validate(self.root, [self.candidate])

    def test_changed_source_value_invalidates_candidate(self):
        self.candidate['sourceValue'] = 0.5
        with self.assertRaisesRegex(ValueError, 'precondition'): validate(self.root, [self.candidate])

    def test_arbitrary_property_cannot_be_injected(self):
        self.candidate['property'] = 'text'
        with self.assertRaisesRegex(ValueError, 'Unsupported'): validate(self.root, [self.candidate])

    def test_candidate_cannot_fabricate_approved_status(self):
        self.candidate['status'] = 'approved'
        with self.assertRaisesRegex(ValueError, 'fabricate approval'): validate(self.root, [self.candidate])

    def test_duplicate_node_decisions_are_ambiguous(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'): validate(self.root, [self.candidate, self.candidate])

    def test_boolean_is_not_a_numeric_source_precondition(self):
        self.candidate['sourceValue'] = False
        with self.assertRaisesRegex(ValueError, 'precondition'): validate(self.root, [self.candidate])

    def text_candidate(self):
        return {'1:2': {'sourceText':'Title','sourceSha256':self.candidate['sourceSha256'],
          'referenceSha256':self.candidate['referenceSha256'], 'status':'candidate-pending-review',
          'reason':'Missing mixed sizes in source', 'runs':[{'text':'Ti','size':24},{'text':'tle','size':14}]}}

    def test_missing_size_runs_preserve_copy_and_hashes(self):
        from visual_corrections import validate_text_runs
        self.assertEqual(validate_text_runs(self.root,self.text_candidate()),self.text_candidate())

    def test_stale_text_run_evidence_rejected(self):
        from visual_corrections import validate_text_runs
        candidate=self.text_candidate(); candidate['1:2']['sourceSha256']='b'*64
        with self.assertRaisesRegex(ValueError,'Stale'):validate_text_runs(self.root,candidate)

    def test_text_runs_cannot_replace_source_copy(self):
        from visual_corrections import validate_text_runs
        candidate=self.text_candidate(); candidate['1:2']['runs'][0]['text']='Other'
        with self.assertRaisesRegex(ValueError,'alter source'):validate_text_runs(self.root,candidate)

    def test_text_run_boolean_size_rejected(self):
        from visual_corrections import validate_text_runs
        candidate=self.text_candidate(); candidate['1:2']['runs'][0]['size']=True
        with self.assertRaisesRegex(ValueError,'Invalid'):validate_text_runs(self.root,candidate)

    def geometry_fixture(self):
        node={'id':'vector','type':'VECTOR','asset':'assets/icon.pdf','box':{'w':14,'h':14}}
        manifest={'scale':3,'assets':{'assets/icon.pdf':{'sha256':'c'*64,'dimensions':[48,48]}}}
        owners={'vector':(node,'a'*64,'b'*64)}
        candidates={'vector':{'asset':'assets/icon.pdf','sourceSha256':'a'*64,'referenceSha256':'b'*64,'assetSha256':'c'*64,
          'sourceWidth':14,'sourceHeight':14,'width':16,'height':16,'policy':'export-intrinsic-centered',
          'status':'candidate-pending-review','reason':'Preserve PDF stroke bounds'}}
        return candidates, owners, manifest

    def test_intrinsic_geometry_preserves_declared_density(self):
        from visual_corrections import validate_asset_geometry
        candidates,owners,manifest=self.geometry_fixture()
        self.assertEqual(validate_asset_geometry(candidates,owners,manifest),candidates)

    def test_arbitrary_geometry_warp_rejected(self):
        from visual_corrections import validate_asset_geometry
        candidates,owners,manifest=self.geometry_fixture(); candidates['vector']['width']=15
        with self.assertRaisesRegex(ValueError,'density'):validate_asset_geometry(candidates,owners,manifest)

    def test_geometry_source_box_and_asset_hash_are_bound(self):
        from visual_corrections import validate_asset_geometry
        candidates,owners,manifest=self.geometry_fixture();candidates['vector']['sourceWidth']=13
        with self.assertRaisesRegex(ValueError,'source geometry'):validate_asset_geometry(candidates,owners,manifest)
        candidates,owners,manifest=self.geometry_fixture();candidates['vector']['assetSha256']='d'*64
        with self.assertRaisesRegex(ValueError,'Stale geometry'):validate_asset_geometry(candidates,owners,manifest)

    def test_zero_height_vector_path_can_have_visible_exported_stroke(self):
        from visual_corrections import validate_asset_geometry
        candidates,owners,manifest=self.geometry_fixture()
        owners['vector'][0]['box']['h']=0; candidates['vector']['sourceHeight']=0
        self.assertEqual(validate_asset_geometry(candidates,owners,manifest),candidates)
