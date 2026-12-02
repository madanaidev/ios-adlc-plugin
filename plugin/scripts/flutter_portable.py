"""Bounded local source/evidence bundles; no trusted attestation or new execution."""
import json
import re
import shutil
import stat
import tempfile
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED, BadZipFile
from adlc import atomic
from flutter_adapter import source_snapshot
from validate_artifacts import validate_schema

MAX_FILES = 20000
MAX_FILE = 64 * 1024 * 1024
MAX_TOTAL = 512 * 1024 * 1024
MAX_ARCHIVE = MAX_TOTAL + 64 * 1024 * 1024
MAX_MANIFEST = 16 * 1024 * 1024


def sha(path):
    import hashlib
    digest=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()


def _safe_name(name):
    if (not isinstance(name,str) or not name or len(name)>1024 or '\\' in name or ':' in name or '\x00' in name
        or PurePosixPath(name).is_absolute() or any(p in ('','.','..') for p in name.split('/'))):
        raise ValueError('Unsafe archive/source path')
    return name


def _flat_file(root, name):
    _safe_name(name)
    path = root/name
    if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError('Missing, linked or escaped evidence file: ' + name)
    return path


def _verify_sources(repo, receipt, scope, recorded=None, moved=False):
    if scope == 'experimental-host-tests':
        from flutter_behavior_audit import verify_receipt
        tests, _ = verify_receipt(repo, receipt, recorded_repository=recorded, relocated_evidence=moved)
        return {'hostCaseCount':len(tests),'nativeCaseCount':0}
    if scope == 'experimental-ios-simulator-tests':
        from flutter_native import verify
        report = verify(repo, receipt, recorded_repository=recorded)
        return {'hostCaseCount':0,'nativeCaseCount':report['caseCount'],'captureCount':report['captureCount']}
    raise ValueError('Only existing scoped Flutter host/native receipts can be bundled')


def create(repository, receipt_file, output):
    repo=Path(repository).resolve(); receipt_path=Path(receipt_file).resolve(); output=Path(output).absolute()
    if output.resolve().is_relative_to(repo) or output.exists() or output.is_symlink():
        raise ValueError('Choose a fresh bundle directory outside application sources')
    if receipt_path.stat().st_size>MAX_MANIFEST: raise ValueError('Receipt size limit exceeded')
    receipt=json.loads(receipt_path.read_text()); scope=receipt.get('scope')
    _verify_sources(repo,receipt_path,scope)
    files=receipt['sourceFiles']
    if len(files)>MAX_FILES: raise ValueError('Source archive file limit exceeded')
    sizes={}
    for name, digest in files.items():
        _safe_name(name);path=_flat_file(repo,name)
        if not re.fullmatch(r'[a-f0-9]{64}',digest) or sha(path)!=digest: raise ValueError('Source changed before archival')
        sizes[name]=path.stat().st_size
    if max(sizes.values(),default=0)>MAX_FILE or sum(sizes.values())>MAX_TOTAL:
        raise ValueError('Source archive size limit exceeded')
    evidence={'receipt.json':receipt_path}
    if scope=='experimental-host-tests':
        for key,name in [('stdout','tests.jsonl'),('stderr','stderr.log')]:
            original=Path(receipt['command'][key]).resolve()
            if original.name!=name or original.parent!=receipt_path.parent: raise ValueError('Unsupported host evidence layout')
            evidence[name]=original
    else:
        for name in ('plan.json','command.json','driver-result.json','stdout.log','stderr.log',
                     'devices-before.json','simulator-before.json','devices-after.json','simulator-after.json'):
            evidence[name]=_flat_file(receipt_path.parent,name)
        for capture in receipt['captures'].values():
            name=capture['path']
            if '/' in name: raise ValueError('Flat native capture files required')
            evidence[name]=_flat_file(receipt_path.parent,name)
    if len(evidence)>MAX_FILES: raise ValueError('Evidence file count limit exceeded')
    if any(p.stat().st_size>MAX_FILE for p in evidence.values()) or sum(p.stat().st_size for p in evidence.values())>MAX_TOTAL:
        raise ValueError('Evidence bundle size limit exceeded')
    output.mkdir(parents=True); (output/'evidence').mkdir()
    archive=output/'sources.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED) as bundle:
        for name in sorted(files):
            data=_flat_file(repo,name).read_bytes()
            import hashlib
            if hashlib.sha256(data).hexdigest()!=files[name]: raise ValueError('Source changed while archiving')
            entry=ZipInfo(name,date_time=(2026,1,1,0,0,0));entry.compress_type=ZIP_DEFLATED;entry.external_attr=(stat.S_IFREG|0o644)<<16
            bundle.writestr(entry,data)
    evidence_hashes={}
    for name,path in evidence.items():
        shutil.copyfile(path,output/'evidence'/name);evidence_hashes['evidence/'+name]=sha(output/'evidence'/name)
    manifest={'schemaVersion':'1.0','scope':'archived-local-flutter-evidence','receiptScope':scope,
        'recordedRepository':receipt['repository'],'pluginVersion':(Path(__file__).resolve().parents[1]/'VERSION').read_text().strip(),
        'sourceFiles':files,'sourceArchiveSha256':sha(archive),'receiptSha256':sha(receipt_path),
        'evidenceFiles':evidence_hashes,'newExecution':False,'currentCheckoutVerified':False,
        'visualAcceptance':False,'lifecycleAcceptance':False,'productionReady':False}
    validate_schema('flutter-portable-evidence',manifest);atomic(output/'bundle.json',manifest)
    # Re-read the copied artifacts and archive, not just the original working tree.
    with tempfile.TemporaryDirectory() as temporary:
        restored=Path(temporary)/'sources';restore(output,restored);audit(output,restored)
    return {'status':'archived-evidence-bundle-created','bundle':str(output.resolve()),'bundleManifestSha256':sha(output/'bundle.json'),
            'sourceFileCount':len(files),'newExecution':False,'currentCheckoutVerified':False,'productionReady':False}


def _checked_data(bundle):
    root=Path(bundle).resolve();manifest_file=_flat_file(root,'bundle.json')
    if manifest_file.stat().st_size>MAX_MANIFEST: raise ValueError('Manifest size limit exceeded')
    manifest=json.loads(manifest_file.read_text())
    validate_schema('flutter-portable-evidence',manifest)
    archive=_flat_file(root,'sources.zip')
    if archive.stat().st_size>MAX_ARCHIVE: raise ValueError('Archive size limit exceeded')
    if sha(archive)!=manifest['sourceArchiveSha256']: raise ValueError('Source archive changed')
    names=manifest['sourceFiles']
    if len(names)>MAX_FILES or len({n.casefold() for n in names})!=len(names): raise ValueError('Archive count/case-collision limit')
    for name in names: _safe_name(name)
    if len(manifest['evidenceFiles'])>MAX_FILES: raise ValueError('Evidence file count limit exceeded')
    actual={str(p.relative_to(root)) for p in (root/'evidence').rglob('*') if p.is_file() or p.is_symlink()}
    if actual!=set(manifest['evidenceFiles']): raise ValueError('Evidence file set differs from manifest')
    total=0
    for name,digest in manifest['evidenceFiles'].items():
        if not name.startswith('evidence/') or '/' in name[len('evidence/'):]: raise ValueError('Flat contained evidence required')
        path=_flat_file(root,name);total+=path.stat().st_size
        if path.stat().st_size>MAX_FILE or total>MAX_TOTAL: raise ValueError('Evidence bundle size limit exceeded')
        if sha(path)!=digest: raise ValueError('Archived evidence file changed')
    if sha(root/'evidence/receipt.json')!=manifest['receiptSha256']: raise ValueError('Archived receipt changed')
    receipt=json.loads((root/'evidence/receipt.json').read_text())
    if receipt['repository']!=manifest['recordedRepository'] or receipt['scope']!=manifest['receiptScope'] or receipt['sourceFiles']!=names:
        raise ValueError('Archived receipt/source/identity binding differs')
    with ZipFile(archive) as source:
        entries=source.infolist()
        if len(entries)!=len(names) or len({i.filename for i in entries})!=len(entries) or {i.filename for i in entries}!=set(names):
            raise ValueError('Archive source file set differs')
        total=0
        import hashlib
        for entry in entries:
            _safe_name(entry.filename);total+=entry.file_size
            if (entry.file_size>MAX_FILE or total>MAX_TOTAL or stat.S_IFMT(entry.external_attr>>16)!=stat.S_IFREG
                or entry.flag_bits&1 or entry.compress_type not in (ZIP_STORED,ZIP_DEFLATED)):
                raise ValueError('Archive file type or size limit rejected')
            data=source.read(entry)
            if len(data)!=entry.file_size or hashlib.sha256(data).hexdigest()!=names[entry.filename]:
                raise ValueError('Archived source bytes changed')
    return root,manifest


def _checked(bundle):
    try:return _checked_data(bundle)
    except (BadZipFile, RuntimeError, NotImplementedError) as error:
        raise ValueError('Invalid or unsupported source ZIP: '+str(error)) from error


def restore(bundle, destination):
    root,manifest=_checked(bundle);destination=Path(destination).absolute()
    if destination.exists() or destination.is_symlink() or destination.resolve().is_relative_to(root):
        raise ValueError('Restore requires a fresh directory outside the evidence bundle')
    # Entire archive is validated before any destination files are created.
    destination.mkdir(parents=True)
    with ZipFile(root/'sources.zip') as source:
        for name in sorted(manifest['sourceFiles']):
            path=destination/name;path.parent.mkdir(parents=True,exist_ok=True)
            with path.open('xb') as target:target.write(source.read(name))
    if source_snapshot(destination)!=manifest['sourceFiles']: raise ValueError('Restored source snapshot differs')
    return {'status':'archived-sources-restored','repository':str(destination.resolve()),'sourceFileCount':len(manifest['sourceFiles']),
            'newExecution':False,'currentCheckoutVerified':False,'productionReady':False}


def audit(bundle, repository):
    root,manifest=_checked(bundle);repo=Path(repository).resolve()
    if repo.is_relative_to(root) or source_snapshot(repo)!=manifest['sourceFiles']:
        raise ValueError('Restored source snapshot differs from archived execution inputs')
    counts=_verify_sources(repo,root/'evidence/receipt.json',manifest['receiptScope'],recorded=manifest['recordedRepository'],moved=True)
    return {'schemaVersion':'1.0','status':'archived-execution-consistency-verified','scope':manifest['scope'],
        'bundleManifestSha256':sha(root/'bundle.json'),'receiptSha256':manifest['receiptSha256'],**counts,
        'newExecution':False,'currentCheckoutVerified':False,'visualAcceptance':False,'lifecycleAcceptance':False,'productionReady':False,
        'limitations':['Local consistency only; mutable files are not trusted CI/provider attestation',
            'Original receipt/log identities are retained; restored sources do not establish current checkout or runtime compatibility',
            'Dependencies, SDK/toolchains, build outputs, file modes and new runtime effects are not restored or executed']}
