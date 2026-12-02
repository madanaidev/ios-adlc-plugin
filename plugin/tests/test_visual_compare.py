import sys
import tempfile
import unittest
import subprocess
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from visual_compare import compare,compare_scaled

class VisualCompareTests(unittest.TestCase):
    def test_cli_accepts_complete_density_options_and_rejects_partial_metadata(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png';diff=Path(d)/'diff.png'
            Image.new('RGB',(10,20),'white').save(a);Image.new('RGB',(30,60),'white').save(b)
            command=[sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/visual_compare.py'),'--reference',str(a),'--actual',str(b),'--diff',str(diff),'--channel-tolerance','0','--max-mismatch-fraction','0','--viewport-points','10','20']
            failed=subprocess.run(command,capture_output=True,text=True)
            self.assertNotEqual(failed.returncode,0);self.assertIn('together',failed.stderr)
            passed=subprocess.run(command+['--reference-scale','1','--actual-scale','3'],capture_output=True,text=True)
            self.assertEqual(passed.returncode,0,passed.stderr);self.assertTrue(diff.is_file())
    def test_density_normalization_preserves_viewport(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png'
            Image.new('RGB',(10,20),'white').save(a);Image.new('RGB',(30,60),'white').save(b)
            result=compare_scaled(a,b,0,0,[10,20],1,3)
            self.assertEqual(result['status'],'passed');self.assertEqual(result['actualDimensions'],[30,60])
            self.assertEqual(result['dimensions'],[10,20]);self.assertEqual(result['comparisonScale'],1)
            with self.assertRaisesRegex(ValueError,'dimensions'):compare_scaled(a,b,0,0,[10,19],1,3)
            with self.assertRaisesRegex(ValueError,'scales'):compare_scaled(a,b,0,0,[10,20],1,2.5)
    def test_density_normalization_keeps_real_differences(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png'
            Image.new('RGB',(10,20),'white').save(a);Image.new('RGB',(30,60),'black').save(b)
            self.assertEqual(compare_scaled(a,b,25,.05,[10,20],1,3)['status'],'failed')
    def test_identical_images_pass_and_diff_is_visible_format(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png';diff=Path(d)/'diff.png'
            Image.new('RGBA',(10,10),'white').save(a);Image.new('RGBA',(10,10),'white').save(b)
            self.assertEqual(compare(a,b,0,0,diff)['status'],'passed')
            with Image.open(diff) as image:self.assertEqual(image.mode,'RGB')
    def test_real_changed_pixels_fail(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png'
            Image.new('RGB',(10,10),'white').save(a);image=Image.new('RGB',(10,10),'white');image.putpixel((0,0),(0,0,0));image.save(b)
            result=compare(a,b,0,0);self.assertEqual(result['status'],'failed');self.assertEqual(result['changedPixels'],1)
    def test_sizes_cannot_be_silently_resized(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.png';b=Path(d)/'b.png';Image.new('RGB',(10,10)).save(a);Image.new('RGB',(20,10)).save(b)
            with self.assertRaises(ValueError):compare(a,b,0,0)
