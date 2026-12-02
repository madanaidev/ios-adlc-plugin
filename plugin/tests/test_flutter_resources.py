import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from flutter_adapter import sha
from flutter_resources import stage


class FlutterResourcesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / 'import/evidence/assets').mkdir(parents=True)
        self.image = self.root / 'import/evidence/assets/hero.png'
        Image.new('RGBA', (12, 8), '#aabbcc').save(self.image)
        self.report = {'fonts': [], 'screens': [], 'sourceArchiveSha256': 'a' * 64,
                       'assetFiles': {'assets/hero.png': sha(self.image)}}

    def tearDown(self): self.temp.cleanup()

    def run_stage(self, bindings=(), scale=3):
        with patch('flutter_resources.inspect', return_value=self.report):
            return stage(self.root / 'import', [], bindings, self.root / 'out', '/nonexistent-converter', scale)

    def test_png_asset_is_copied_with_exact_bytes_and_no_runtime_claim(self):
        result = self.run_stage()
        entry = result['assets']['assets/hero.png']
        self.assertEqual(entry['sourceSha256'], entry['sha256'])
        self.assertEqual(entry['dimensions'], [12, 8])
        self.assertFalse(result['runtimeVerified'])
        self.assertFalse(result['productionReady'])

    def test_existing_destination_is_preserved(self):
        self.run_stage()
        with self.assertRaisesRegex(ValueError, 'fresh'):
            self.run_stage()
        self.assertTrue((self.root / 'out/resource-manifest.json').is_file())

    def test_unknown_asset_type_leaves_no_success_manifest(self):
        self.report['assetFiles'] = {'assets/photo.svg': 'b' * 64}
        with self.assertRaisesRegex(ValueError, 'converter required'):
            self.run_stage()
        self.assertFalse((self.root / 'out').exists())

    def test_missing_pdf_converter_leaves_no_success_manifest(self):
        pdf = self.root / 'import/evidence/assets/photo.pdf'
        pdf.write_bytes(b'Offline malformed PDF fixture; process execution mocked only by missing executable')
        self.report['assetFiles'] = {'assets/photo.pdf': sha(pdf)}
        with self.assertRaises(OSError): self.run_stage()
        self.assertFalse((self.root / 'out').exists())

    def test_changed_asset_hash_is_rejected(self):
        self.report['assetFiles']['assets/hero.png'] = 'b' * 64
        with self.assertRaisesRegex(ValueError, 'changed'):
            self.run_stage()
        self.assertFalse((self.root / 'out').exists())

    def test_missing_font_bindings_rejected_before_output(self):
        self.report['fonts'] = [{'family': 'Fixture Serif', 'style': 'Regular', 'weight': 400}]
        with self.assertRaisesRegex(ValueError, 'coverage'):
            self.run_stage()
        self.assertFalse((self.root / 'out').exists())

    def test_scale_outside_bounds_rejected(self):
        for scale in (0, 5, 2.5):
            with self.assertRaisesRegex(ValueError, 'scale'):
                self.run_stage(scale=scale)

    def test_font_binary_identity_cannot_be_faked_by_filename(self):
        font = self.root / 'Claimed-Regular.ttf'
        fb = FontBuilder(1000, isTTF=True)
        fb.setupGlyphOrder(['.notdef', 'A']); fb.setupCharacterMap({65: 'A'})
        pen = TTGlyphPen(None); glyph = pen.glyph()
        fb.setupGlyf({'.notdef': glyph, 'A': glyph})
        fb.setupHorizontalMetrics({'.notdef': (600, 0), 'A': (600, 0)})
        fb.setupHorizontalHeader(ascent=800, descent=-200)
        fb.setupNameTable({'familyName': 'Actual Family', 'styleName': 'Regular',
                          'uniqueFontIdentifier': 'Actual Regular', 'fullName': 'Actual Regular', 'psName': 'Actual-Regular'})
        fb.setupOS2(sTypoAscender=800, sTypoDescender=-200, usWinAscent=800, usWinDescent=200, usWeightClass=400)
        fb.setupPost(); fb.save(font)
        license_file = self.root / 'LICENSE'; license_file.write_text('Offline license fixture')
        self.report['fonts'] = [{'family': 'Claimed', 'style': 'Regular', 'weight': 400}]
        with self.assertRaisesRegex(ValueError, 'binary identity'):
            self.run_stage([{'family': 'Claimed', 'style': 'Regular', 'weight': 400,
                             'path': str(font), 'license': str(license_file)}])
        self.assertFalse((self.root / 'out').exists())
