import sys,unittest,tempfile,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from audit_client_contracts import inspect

class ClientContractTests(unittest.TestCase):
    original='''public struct Product: Codable {
 public let id: String
 public let imageName: String
 public let isOrganic: Int
}'''
    repaired='''public struct Product: Codable {
 public let id: String
 public let imageName: String
 public let isOrganic: Int
 enum CodingKeys: String, CodingKey {
  case id
  case imageName = "image_name"
  case isOrganic = "is_organic"
 }
}'''
    sample={'Product':{'id':'prod-1','image_name':'product-photograph-8','is_organic':1}}
    def test_uploaded_failure_is_rejected(self):self.assertEqual(inspect(self.original,self.sample)['status'],'blocked')
    def test_explicit_backend_keys_are_compatible(self):self.assertEqual(inspect(self.repaired,self.sample)['status'],'static-contract-compatible')
    def test_bool_does_not_pass_integer_flag(self):
        sample={'Product':{**self.sample['Product'],'is_organic':True}};self.assertEqual(inspect(self.repaired,sample)['status'],'blocked')
    def test_nullable_optional_is_allowed(self):
        source=self.repaired.replace('public let imageName: String','public let imageName: String?');sample={'Product':{'id':'prod-1','is_organic':1}};self.assertEqual(inspect(source,sample)['status'],'static-contract-compatible')
    def test_empty_examples_cannot_pass(self):self.assertEqual(inspect(self.repaired,{'Product':[]})['status'],'blocked')
    def test_missing_catalog_image_rejected(self):
        with tempfile.TemporaryDirectory() as t:self.assertEqual(inspect(self.repaired,self.sample,t)['status'],'blocked')
    def test_custom_decoder_requires_native_check(self):
        source=self.repaired.replace(' enum CodingKeys',' init(from decoder: Decoder) throws {}\n enum CodingKeys');self.assertEqual(inspect(source,self.sample)['status'],'blocked')
    def test_actual_asset_name_lookup(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'product-photograph-8.imageset';p.mkdir();(p/'image.png').write_bytes(b'synthetic-unit-fixture');(p/'Contents.json').write_text(json.dumps({'images':[{'filename':'image.png'}]}));self.assertEqual(inspect(self.repaired,self.sample,t)['status'],'static-contract-compatible')

    def test_empty_catalog_metadata_cannot_pass(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'product-photograph-8.imageset';p.mkdir();(p/'Contents.json').write_text('{}');self.assertEqual(inspect(self.repaired,self.sample,t)['status'],'blocked')
    def test_no_models_cannot_claim_compatible(self):
        with self.assertRaises(ValueError):inspect(self.repaired,{})
