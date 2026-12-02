import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from flutter_visual_observe import observe


class FlutterVisualObservationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
        (self.root / 'evidence/views').mkdir(parents=True)
        self.reference = self.root / 'evidence/views/frame.png'
        self.actual = self.root / 'actual.png'
        Image.new('RGB', (100, 100), 'white').save(self.reference)
        image = Image.new('RGB', (100, 100), 'white')
        for x in range(10):
            for y in range(10): image.putpixel((x, y), (0, 0, 0))
        image.save(self.actual)
        self.screen = {'designViewport': {'w': 100, 'h': 100},
                       'reference': {'path': 'views/frame.png'}, 'source': {'path': 'views/frame.json'}}
        tree = {'id': '1:1', 'type': 'FRAME', 'box': {'x': 0, 'y': 0, 'w': 100, 'h': 100},
                'children': [{'id': '1:2', 'type': 'TEXT', 'text': 'Important text', 'box': {'x': 0, 'y': 0, 'w': 10, 'h': 10}}]}
        (self.root / 'evidence/views/frame.json').write_text(json.dumps({'tree': tree}))

    def tearDown(self): self.temp.cleanup()
    def run_observe(self, width=100, height=100):
        with patch('flutter_visual_observe.inspect', return_value={'screens': [self.screen]}):
            return observe(self.root, 'SCR-1', self.actual, width, height)

    def test_large_background_does_not_hide_fully_wrong_text_region(self):
        result = self.run_observe()
        self.assertEqual(result['nodes'][0]['mismatchFraction'], 1.0)
        self.assertFalse(result['visualAcceptance'])
        self.assertEqual(result['status'], 'needs-review')

    def test_different_logical_viewport_is_not_stretched_to_match(self):
        with self.assertRaisesRegex(ValueError, 'viewport'):
            self.run_observe(90, 100)

    def test_nonuniform_capture_scaling_is_rejected(self):
        Image.new('RGB', (200, 100), 'black').save(self.actual)
        with self.assertRaisesRegex(ValueError, 'density'):
            self.run_observe()

    def test_reference_density_is_explicit_and_node_boxes_stay_logical(self):
        Image.new('RGB', (200, 200), 'white').save(self.reference)
        result = self.run_observe()
        self.assertEqual(result['referenceDensity'], 2)
        self.assertEqual(result['referencePixels'], [200, 200])
        self.assertEqual(result['nodes'][0]['mismatchFraction'], 1.0)

    def test_solid_scrim_is_not_misclassified_as_missing_gradient(self):
        path = self.root / 'evidence/views/frame.json'; data = json.loads(path.read_text())
        data['tree']['children'].append({'id': '1:3', 'name': 'Thumbnail scrim', 'type': 'RECTANGLE',
          'box': {'x': 0, 'y': 0, 'w': 100, 'h': 100}, 'fills': [{'hex': '#30290f', 'opacity': 0.5}]})
        path.write_text(json.dumps(data))
        self.assertEqual(self.run_observe()['unresolvedSourceProperties'], [])

    def test_missing_scrim_fill_does_not_invent_gradient_type(self):
        path = self.root / 'evidence/views/frame.json'; data = json.loads(path.read_text())
        data['tree']['children'].append({'id': '1:3', 'name': 'Thumbnail scrim', 'type': 'RECTANGLE',
          'box': {'x': 0, 'y': 0, 'w': 100, 'h': 100}})
        path.write_text(json.dumps(data))
        self.assertEqual(self.run_observe()['unresolvedSourceProperties'][0]['property'], 'fill-or-opacity')

    def test_ink_geometry_explains_one_pixel_raster_difference_without_passing(self):
        path = self.root / 'evidence/views/frame.json'; data = json.loads(path.read_text())
        data['tree']['children'][0]['color'] = {'hex': '#000000', 'opacity': 1}
        path.write_text(json.dumps(data))
        for file, offset in ((self.reference, 0), (self.actual, 1)):
            image = Image.new('RGB', (100, 100), 'white')
            for x in range(2 + offset, 7 + offset):
                for y in range(2, 8): image.putpixel((x, y), (0, 0, 0))
            image.save(file)
        result = self.run_observe(); node = result['nodes'][0]
        self.assertGreater(node['mismatchFraction'], 0)
        self.assertEqual(node['inkDiagnostics']['referenceInkOutsideActualNeighborhood'], 0)
        self.assertEqual(node['inkDiagnostics']['actualInkOutsideReferenceNeighborhood'], 0)
        self.assertFalse(result['visualAcceptance'])

    def test_reference_bytes_cannot_be_relabelled_actual(self):
        self.actual.write_bytes(self.reference.read_bytes())
        with self.assertRaisesRegex(ValueError, 'Reference copy'):
            self.run_observe()

    def test_reencoded_identical_pixels_still_cannot_prove_actual_render(self):
        with Image.open(self.reference) as image:
            image.save(self.actual, format='BMP')
        with self.assertRaisesRegex(ValueError, 'Decoded reference'):
            self.run_observe()
