"""Stage reviewed exported assets/fonts for a Flutter trial, with conversion provenance."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from adlc import atomic
from flutter_adapter import sha
from flutter_design_readiness import inspect


def stage(import_root, screen_ids, font_bindings, output, converter, scale=3):
    if type(scale) is not int or not 1 <= scale <= 4:
        raise ValueError('PDF rendering scale must be 1..4')
    root = Path(import_root).resolve()
    output = Path(output).resolve()
    if output.is_relative_to(root):
        raise ValueError('Keep staged resources outside immutable imported evidence')
    if output.exists():
        raise ValueError('Stage into a fresh resource directory')
    report = inspect(root, screen_ids)
    wanted = {(f['family'], f['style'], f['weight']) for f in report['fonts']}
    bindings = {(f['family'], f['style'], f['weight']): f for f in font_bindings}
    if set(bindings) != wanted or len(bindings) != len(font_bindings):
        raise ValueError('Font binding coverage differs from selected design')
    font_entries = []
    for identity, binding in bindings.items():
        source, license_file = Path(binding['path']).resolve(), Path(binding['license']).resolve()
        with TTFont(source) as font:
            actual = (font['name'].getDebugName(1), font['name'].getDebugName(2), font['OS/2'].usWeightClass)
        if actual != identity or not license_file.is_file() or not license_file.stat().st_size:
            raise ValueError('Font binary identity/license differs from binding')
        font_entries.append((source, license_file, identity, sha(source), sha(license_file)))
    output.mkdir(parents=True)
    manifest = {'schemaVersion': '1.0', 'sourceArchiveSha256': report['sourceArchiveSha256'],
                'scale': scale, 'assets': {}, 'fonts': [], 'screens': report['screens'],
                'runtimeVerified': False, 'productionReady': False}
    try:
        for relative, source_hash in report['assetFiles'].items():
            source = root / 'evidence' / relative
            name = source_hash + '.png'
            destination = output / 'images' / name
            destination.parent.mkdir(exist_ok=True)
            command = None
            if source.suffix.lower() not in ('.pdf', '.png'):
                raise ValueError('Explicit converter required for asset format: ' + source.suffix)
            if sha(source) != source_hash:
                raise ValueError('Source asset changed after input inspection')
            if not destination.exists():
                if source.suffix.lower() == '.pdf':
                    argv = [str(Path(converter).resolve()), str(source), str(destination), str(scale)]
                    result = subprocess.run(argv, capture_output=True, text=True, timeout=60)
                    command = {'argv': argv, 'exitCode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr,
                               'converterSha256': sha(converter)}
                    if result.returncode:
                        raise ValueError('PDF rendering failed: ' + relative)
                elif source.suffix.lower() == '.png':
                    shutil.copyfile(source, destination)
            if sha(source) != source_hash:
                raise ValueError('Source asset changed during conversion')
            with Image.open(destination) as image:
                dimensions = list(image.size)
            manifest['assets'][relative] = {'sourceSha256': source_hash, 'path': 'images/' + name,
                                            'sha256': sha(destination), 'dimensions': dimensions, 'command': command}
        for source, license_file, identity, font_hash, license_hash in font_entries:
            if sha(source) != font_hash or sha(license_file) != license_hash:
                raise ValueError('Font/license changed during staging')
            name = sha(source) + source.suffix.lower()
            target = output / 'fonts' / name
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(source, target)
            license_target = output / 'licenses' / (sha(license_file) + '.txt')
            license_target.parent.mkdir(exist_ok=True)
            shutil.copyfile(license_file, license_target)
            if sha(target) != font_hash or sha(license_target) != license_hash:
                raise ValueError('Staged font/license differs from inspected source')
            manifest['fonts'].append({'family': identity[0], 'style': identity[1], 'weight': identity[2],
                                      'path': 'fonts/' + name, 'sha256': sha(target),
                                      'license': 'licenses/' + license_target.name, 'licenseSha256': sha(license_target)})
        atomic(output / 'resource-manifest.json', manifest)
        return manifest
    except BaseException:
        shutil.rmtree(output)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--import-root', required=True)
    p.add_argument('--screen-id', action='append', required=True)
    p.add_argument('--font-bindings', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--converter', required=True)
    a = p.parse_args()
    try:
        report = stage(a.import_root, a.screen_id, json.loads(Path(a.font_bindings).read_text()), a.output, a.converter)
        print(json.dumps({'assets': len(report['assets']), 'fonts': len(report['fonts']), 'runtimeVerified': False}))
    except (ValueError, OSError, KeyError, TypeError) as error:
        p.exit(1, str(error) + '\n')


if __name__ == '__main__':
    main()
