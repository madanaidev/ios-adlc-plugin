"""Offline evidence protocol fixtures; archived audit is not fresh execution."""
import copy
import hashlib
import json
import shutil
import stat
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import test_flutter_native as native_fixture
import test_flutter_behavior_audit as host_fixture
from flutter_adapter import sha
from flutter_portable import create,restore,audit
from flutter_native import verify
from flutter_behavior_audit import verify_receipt
from adlc import atomic


class PortableTests(unittest.TestCase):
 def setUp(self):
  self.n=native_fixture.NativeEvidenceTests();self.n.setUp();self.root=self.n.root;self.bundle=self.root/'bundle'
  create(self.n.repo,self.n.receipt,self.bundle);self.restored=self.root/'restored'
 def tearDown(self):self.n.tearDown()
 def manifest(self,action):
  p=self.bundle/'bundle.json';d=json.loads(p.read_text());action(d);atomic(p,d)
 def archive(self,entries):
  with ZipFile(self.bundle/'sources.zip','w',ZIP_DEFLATED) as z:
   for name,data,mode in entries:
    i=ZipInfo(name);i.external_attr=mode<<16;z.writestr(i,data)
  self.manifest(lambda d:d.update(sourceArchiveSha256=sha(self.bundle/'sources.zip')))
 def test_native_original_repository_can_disappear(self):
  shutil.rmtree(self.n.repo);restore(self.bundle,self.restored);r=audit(self.bundle,self.restored)
  self.assertEqual(r['nativeCaseCount'],1)
  for k in ('newExecution','currentCheckoutVerified','visualAcceptance','productionReady'):self.assertFalse(r[k])
 def test_bundle_can_move_with_unchanged_receipt_identity(self):
  before=(self.bundle/'evidence/receipt.json').read_bytes();moved=self.root/'moved';shutil.move(self.bundle,moved);shutil.rmtree(self.n.repo)
  restore(moved,self.restored);self.assertEqual(audit(moved,self.restored)['nativeCaseCount'],1)
  self.assertEqual(before,(moved/'evidence/receipt.json').read_bytes())
 def test_normal_native_verifier_still_rejects_other_repository(self):
  restore(self.bundle,self.restored)
  with self.assertRaisesRegex(ValueError,'scope/acceptance'):verify(self.restored,self.bundle/'evidence/receipt.json')
 def test_existing_destination_never_overwritten(self):
  self.restored.mkdir();(self.restored/'keep').write_text('keep')
  with self.assertRaisesRegex(ValueError,'fresh directory'):restore(self.bundle,self.restored)
  self.assertEqual((self.restored/'keep').read_text(),'keep')
 def test_archive_tampering_rejected(self):
  with (self.bundle/'sources.zip').open('ab') as f:f.write(b'changed')
  with self.assertRaisesRegex(ValueError,'archive changed'):restore(self.bundle,self.restored)
  self.assertFalse(self.restored.exists())
 def test_evidence_tampering_rejected(self):
  (self.bundle/'evidence/stdout.log').write_text('fabricated')
  with self.assertRaisesRegex(ValueError,'evidence file changed'):restore(self.bundle,self.restored)
 def test_evidence_extra_case_image_rejected(self):
  (self.bundle/'evidence/extra.png').write_bytes(b'not png')
  with self.assertRaisesRegex(ValueError,'file set'):restore(self.bundle,self.restored)
 def test_restored_source_changed_rejected(self):
  restore(self.bundle,self.restored);(self.restored/'lib/main.dart').write_text('changed')
  with self.assertRaisesRegex(ValueError,'snapshot differs'):audit(self.bundle,self.restored)
 def test_source_zip_symlink_rejected_before_restore(self):
  files=json.loads((self.bundle/'bundle.json').read_text())['sourceFiles']
  self.archive([(name,(self.n.repo/name).read_bytes(),stat.S_IFLNK|0o777) for name in files])
  with self.assertRaisesRegex(ValueError,'file type'):restore(self.bundle,self.restored)
  self.assertFalse(self.restored.exists())
 def test_source_zip_extra_file_rejected(self):
  files=json.loads((self.bundle/'bundle.json').read_text())['sourceFiles']
  self.archive([(name,(self.n.repo/name).read_bytes(),stat.S_IFREG|0o644) for name in files]+[('../escape',b'bad',stat.S_IFREG|0o644)])
  with self.assertRaisesRegex(ValueError,'file set'):restore(self.bundle,self.restored)
 def test_source_zip_hash_binding_rejected_even_if_zip_sha_updated(self):
  files=json.loads((self.bundle/'bundle.json').read_text())['sourceFiles']
  self.archive([(name,b'changed' if name=='lib/main.dart' else (self.n.repo/name).read_bytes(),stat.S_IFREG|0o644) for name in files])
  with self.assertRaisesRegex(ValueError,'source bytes'):restore(self.bundle,self.restored)
 def test_size_limit_checked_before_restore(self):
  with patch('flutter_portable.MAX_FILE',1):
   with self.assertRaisesRegex(ValueError,'size limit'):restore(self.bundle,self.restored)
  self.assertFalse(self.restored.exists())
 def test_unsafe_manifest_path_rejected(self):
  self.manifest(lambda d:d['sourceFiles'].update({'../escape':'a'*64}))
  with self.assertRaisesRegex(ValueError,'Unsafe'):restore(self.bundle,self.restored)
 def test_acceptance_escalation_rejected(self):
  self.manifest(lambda d:d.update(productionReady=True))
  with self.assertRaises(ValueError):restore(self.bundle,self.restored)
 def test_bundle_inside_source_rejected(self):
  with self.assertRaisesRegex(ValueError,'outside application'):create(self.n.repo,self.n.receipt,self.n.repo/'bundle')
 def test_repeat_bundle_creation_rejected(self):
  with self.assertRaisesRegex(ValueError,'fresh bundle'):create(self.n.repo,self.n.receipt,self.bundle)
 def test_host_receipt_and_machine_events_survive_original_deletion(self):
  h=host_fixture.BehaviorAuditTests();h.setUp()
  try:
   output=h.root/'portable';create(h.repo,h.receipt,output);shutil.rmtree(h.repo);destination=h.root/'restore';restore(output,destination)
   self.assertEqual(audit(output,destination)['hostCaseCount'],10)
   with self.assertRaisesRegex(ValueError,'scoped Flutter host'):verify_receipt(destination,output/'evidence/receipt.json')
  finally:h.tearDown()
 def test_cli_restore_and_audit(self):
  runner=str(Path(__file__).resolve().parents[1]/'scripts/adlc_runtime.py');out=self.root/'audit.json'
  result=subprocess.run([sys.executable,runner,'evidence-bundle-restore','--bundle',str(self.bundle),'--destination',str(self.restored)],capture_output=True,text=True)
  self.assertEqual(result.returncode,0,result.stderr)
  result=subprocess.run([sys.executable,runner,'evidence-bundle-audit','--bundle',str(self.bundle),'--repository',str(self.restored),'--out',str(out)],capture_output=True,text=True)
  self.assertEqual(result.returncode,0,result.stderr);self.assertFalse(json.loads(out.read_text())['newExecution'])
 def test_case_colliding_archive_names_rejected(self):
  self.manifest(lambda d:d['sourceFiles'].update({'lib/Main.dart':d['sourceFiles']['lib/main.dart']}))
  with self.assertRaisesRegex(ValueError,'case-collision'):restore(self.bundle,self.restored)
 def test_duplicate_zip_members_rejected(self):
  import warnings
  files=json.loads((self.bundle/'bundle.json').read_text())['sourceFiles'];entries=[(n,(self.n.repo/n).read_bytes(),stat.S_IFREG|0o644) for n in files]
  with warnings.catch_warnings():
   warnings.simplefilter('ignore',UserWarning);self.archive(entries+[entries[0]])
  with self.assertRaisesRegex(ValueError,'file set'):restore(self.bundle,self.restored)
 def test_invalid_zip_returns_failed_audit_without_restore(self):
  (self.bundle/'sources.zip').write_bytes(b'not a zip');self.manifest(lambda d:d.update(sourceArchiveSha256=sha(self.bundle/'sources.zip')))
  with self.assertRaisesRegex(ValueError,'Invalid or unsupported'):restore(self.bundle,self.restored)
  self.assertFalse(self.restored.exists())
 def test_archive_file_size_checked_before_hash_and_decode(self):
  with patch('flutter_portable.MAX_ARCHIVE',1):
   with self.assertRaisesRegex(ValueError,'Archive size'):restore(self.bundle,self.restored)
 def test_manifest_size_limit(self):
  with patch('flutter_portable.MAX_MANIFEST',1):
   with self.assertRaisesRegex(ValueError,'Manifest size'):restore(self.bundle,self.restored)
 def test_symlink_restore_destination_rejected(self):
  self.restored.symlink_to(self.root/'missing-directory')
  with self.assertRaisesRegex(ValueError,'fresh directory'):restore(self.bundle,self.restored)
 def test_receipt_original_identity_cannot_be_relabelled_in_manifest(self):
  self.manifest(lambda d:d.update(recordedRepository='/unrelated-original'))
  with self.assertRaisesRegex(ValueError,'identity binding'):restore(self.bundle,self.restored)
 def test_host_machine_suite_escape_rejected_even_if_local_hashes_updated(self):
  h=host_fixture.BehaviorAuditTests();h.setUp()
  try:
   output=h.root/'portable';create(h.repo,h.receipt,output);destination=h.root/'restore';restore(output,destination)
   log=output/'evidence/tests.jsonl';events=[json.loads(line) for line in log.read_text().splitlines()]
   for event in events:
    if event.get('type')=='suite':event['suite']['path']='/outside-original/test/evil.dart'
   log.write_text('\n'.join(json.dumps(e) for e in events)+'\n')
   path=output/'evidence/receipt.json';receipt=json.loads(path.read_text());receipt['command']['stdoutSha256']=sha(log);atomic(path,receipt)
   p=output/'bundle.json';m=json.loads(p.read_text());m['evidenceFiles']['evidence/tests.jsonl']=sha(log);m['evidenceFiles']['evidence/receipt.json']=sha(path);m['receiptSha256']=sha(path);atomic(p,m)
   with self.assertRaisesRegex(ValueError,'Recorded test suite escapes'):audit(output,destination)
  finally:h.tearDown()
