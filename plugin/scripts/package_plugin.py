#!/usr/bin/env python3
"""Produce a reproducible archive; production packaging needs live release gates."""
import argparse
import hashlib
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]

def package(live_run=None,production=False,runtimes=None):
    from release_check import runtime_scope
    scope=[r.name for r in runtime_scope(runtimes)]
    if production:
        from release_check import evaluate
        report=evaluate(live_run,scope)
        if not report['productionReady']:raise ValueError('Production release blocked: '+str(report['checks']))
    version=(ROOT/'VERSION').read_text().strip()
    if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:-rc\.[0-9]+)?',version):raise ValueError('Invalid release version')
    output=ROOT.parent/('ios-adlc-plugin-'+version+'.zip')
    with ZipFile(output,'w',ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob('*')):
            rel=path.relative_to(ROOT)
            if not path.is_file() or path.is_symlink() or any(p in ('.git','.venv','__pycache__','.ios-adlc','.build','DerivedData') for p in rel.parts):continue
            if path.suffix in ('.zip','.pyc','.sqlite3','.db') or path.name=='.DS_Store':continue
            if any(p.endswith('.xcodeproj') for p in rel.parts):continue # demo project generated on Mac
            info=ZipInfo(str(Path('ios-adlc-plugin')/rel),date_time=(2026,1,1,0,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=(0o100755 if path.suffix=='.sh' else 0o100644)<<16
            archive.writestr(info,path.read_bytes())
    with ZipFile(output) as archive:
        if archive.testzip():raise ValueError('ZIP integrity failed')
    return {'path':str(output),'sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'productionRelease':production,'runtimeScope':scope}

def main():
    p=argparse.ArgumentParser();p.add_argument('--production',action='store_true');p.add_argument('--live-run')
    from runtime_contract import RUNTIMES
    p.add_argument('--runtime',action='append',choices=RUNTIMES)
    a=p.parse_args()
    try:print(package(a.live_run,a.production,a.runtime));return 0
    except ValueError as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
