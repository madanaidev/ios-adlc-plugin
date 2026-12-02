import json
import sys
import tempfile
import unittest
import zipfile
import stat
import subprocess
from unittest.mock import patch
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from import_figma_export import import_export

class ExportImportTests(unittest.TestCase):
    def test_export_only_identity_is_explicit_and_hash_bound(self):
        from adlc import export_identity,parse_source
        from run_store import RunStore
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d);out=Path(d)/'out';report=import_export(archive,out)
            model=json.loads((out/'design-model.json').read_text())
            self.assertEqual(model['figma']['url'],export_identity(archive))
            self.assertTrue(model['figma']['fileKey'].startswith('LOCAL-'))
            with self.assertRaises(ValueError):parse_source('urn:ios-adlc:export:not-a-hash')
            store=RunStore(Path(d)/'run')
            try:
                result=store.init(export_identity(archive),d)
                self.assertEqual(result['input']['figma']['sourceKind'],'local-export')
            finally:store.close()
    def bundle(self, folder, extra=None, asset=False):
        data={'meta.json':{'fileName':'Demo','fileKey':'slug','scope':'page'},'tokens.json':{},'styles.json':{},'components.json':{},'views/2-1.json':{'nodeId':'2:1','tree':{'id':'2:1','name':'Home','type':'FRAME','children':[{'id':'2:2','name':'Title','type':'TEXT','font':{'family':'Inter','size':16},'color':{'hex':'#ffffff'},**({'asset':'assets/missing.png'} if asset else {})}]}}}
        p=Path(folder)/'export.zip'
        with zipfile.ZipFile(p,'w') as z:
            for name,obj in data.items():z.writestr('demo/'+name,json.dumps(obj))
            if extra:z.writestr(extra,'bad')
        return p
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'out';r=import_export(self.bundle(d),out,'https://www.figma.com/design/ABC/Demo?node-id=2-2')
            model=json.loads((out/'design-model.json').read_text())
            self.assertEqual(model['tokens']['observedColors'],['#ffffff'])
            self.assertEqual(r['counts']['nodes'],2)
            self.assertEqual(model['flows'],[])
            self.assertTrue((out/'evidence/views/2-1.json').exists())
            with self.assertRaises(ValueError):import_export(Path(d)/'export.zip',out,'https://www.figma.com/design/ABC/Demo?node-id=2-2')
    def test_whole_file_url_does_not_warn_about_absent_requested_node(self):
        with tempfile.TemporaryDirectory() as d:
            report=import_export(self.bundle(d),Path(d)/'out','https://www.figma.com/design/ABC/AnotherDesign')
            self.assertFalse(any('Requested URL node' in w for w in report['warnings']))
    def test_unsupported_partial_export_has_actionable_error(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'partial.zip'
            with zipfile.ZipFile(p,'w') as z:z.writestr('meta.json','{}');z.writestr('assets/photo.png','fixture')
            with self.assertRaisesRegex(ValueError,'image assets alone'):import_export(p,Path(d)/'out','https://www.figma.com/file/XYZ/Other')
            self.assertFalse((Path(d)/'out').exists())
    def test_traversal_rejected_without_output(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'out'
            with self.assertRaises(ValueError):import_export(self.bundle(d,'../escape'),out,'https://www.figma.com/design/ABC/Demo?node-id=2-2')
            self.assertFalse(out.exists())
    def test_missing_asset_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):import_export(self.bundle(d,asset=True),Path(d)/'out','https://www.figma.com/design/ABC/Demo?node-id=2-2')

    def test_noncanonical_or_platform_ambiguous_paths_rejected(self):
        for name in ('demo/assets//a.png','demo/assets/./a.png','demo/C:/a.png', 'demo/assets/../a.png', 'demo\\bad.png'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                archive=self.bundle(d,name)
                with self.assertRaises(ValueError):import_export(archive,Path(d)/'out')
                self.assertFalse((Path(d)/'out').exists())

    def test_case_collisions_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d,'demo/META.json')
            with self.assertRaisesRegex(ValueError,'collision'):import_export(archive,Path(d)/'out')
            self.assertFalse((Path(d)/'out').exists())

    def test_unicode_normalization_collisions_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d,'demo/assets/é.png')
            with zipfile.ZipFile(archive,'a') as z:z.writestr('demo/assets/e\u0301.png','other')
            with self.assertRaisesRegex(ValueError,'collision'):import_export(archive,Path(d)/'out')

    def test_special_members_rejected(self):
        for mode in (stat.S_IFLNK,stat.S_IFIFO,stat.S_IFCHR,stat.S_IFSOCK):
            with self.subTest(mode=mode),tempfile.TemporaryDirectory() as d:
                archive=self.bundle(d)
                info=zipfile.ZipInfo('demo/assets/special');info.create_system=3;info.external_attr=(mode|0o600)<<16
                with zipfile.ZipFile(archive,'a') as z:z.writestr(info,'fixture')
                with self.assertRaisesRegex(ValueError,'Unsafe ZIP'):import_export(archive,Path(d)/'out')

    def test_directory_entries_are_accepted_but_counted(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d)
            with zipfile.ZipFile(archive,'a') as z:z.writestr('demo/assets/','')
            self.assertEqual(import_export(archive,Path(d)/'out')['counts']['views'],1)

    def test_compressed_archive_limit_checked_before_identity_hash(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d)
            with patch('import_figma_export.MAX_ARCHIVE_BYTES',1),patch('import_figma_export.export_identity') as identity:
                with self.assertRaisesRegex(ValueError,'compressed input'):import_export(archive,Path(d)/'out')
                identity.assert_not_called()

    def test_node_count_and_depth_limits_leave_no_output(self):
        for limit in ('MAX_NODES','MAX_DEPTH'):
            with self.subTest(limit=limit),tempfile.TemporaryDirectory() as d:
                archive=self.bundle(d)
                with patch('import_figma_export.'+limit,1 if limit=='MAX_NODES' else 0):
                    with self.assertRaisesRegex(ValueError,'depth/count'):import_export(archive,Path(d)/'out')
                self.assertFalse((Path(d)/'out').exists())

    def test_duplicate_nodes_within_tree_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d)
            with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
            view=json.loads(data['demo/views/2-1.json']);view['tree']['children'].append(view['tree']['children'][0])
            data['demo/views/2-1.json']=json.dumps(view)
            with zipfile.ZipFile(archive,'w') as z:
                for n,value in data.items():z.writestr(n,value)
            with self.assertRaisesRegex(ValueError,'Duplicate node'):import_export(archive,Path(d)/'out')

    def test_encrypted_and_nul_members_fail_name_preflight(self):
        from import_figma_export import member_name
        encrypted=zipfile.ZipInfo('demo/private.json');encrypted.flag_bits=1
        nul=zipfile.ZipInfo('demo/private\x00hidden.json')
        for info in (encrypted,nul):
            with self.subTest(name=info.orig_filename),self.assertRaises(ValueError):member_name(info)

    def test_broken_output_symlink_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            archive=self.bundle(d);output=Path(d)/'out';output.symlink_to(Path(d)/'missing')
            with self.assertRaisesRegex(ValueError,'already exists'):import_export(archive,output)
            self.assertTrue(output.is_symlink())

    def test_corrupt_zip_cli_has_actionable_error_without_traceback(self):
        with tempfile.TemporaryDirectory() as d:
            archive=Path(d)/'corrupt.zip';archive.write_text('not a ZIP')
            result=subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/import_figma_export.py'),str(archive),'--output',str(Path(d)/'out')],capture_output=True,text=True,timeout=10)
            self.assertEqual(result.returncode,1)
            self.assertIn('ERROR:',result.stderr)
            self.assertNotIn('Traceback',result.stderr)
