#!/usr/bin/env python3
"""Host-neutral runtime discovery/preflight and experimental Flutter, Android and React Native host tests."""
import argparse
import json
from adlc import atomic
from runtime_contract import RUNTIMES, resolve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list')
    p = sub.add_parser('design-readiness')
    p.add_argument('--import-root', required=True)
    p.add_argument('--screen-id', action='append', default=[])
    p.add_argument('--out', required=True)
    p = sub.add_parser('flutter-source-audit')
    for name in ('repository','manifest','out'):
        p.add_argument('--'+name,required=True)
    p = sub.add_parser('flutter-source-host-audit')
    for name in ('repository','receipt','out'):
        p.add_argument('--'+name,required=True)
    p.add_argument('--manifest',action='append',required=True)
    p = sub.add_parser('preflight')
    p.add_argument('--runtime', required=True, choices=RUNTIMES)
    p.add_argument('--repository', required=True)
    p.add_argument('--target', action='append', choices=('android', 'ios'))
    p.add_argument('--flutter', default='flutter')
    p.add_argument('--out')
    p = sub.add_parser('android-host-tests', help='Run one Gradle test task and audit its JUnit XML (experimental)')
    p.add_argument('--repository', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--expected', required=True, help='JSON array of <fully.qualified.Class>::<testMethod> identifiers')
    p.add_argument('--task', default='testDebugUnitTest', help='testDebugUnitTest (JVM) or connectedDebugAndroidTest (device)')
    p.add_argument('--module', default='app')
    p.add_argument('--timeout', type=int, default=1200)
    p = sub.add_parser('react-native-host-tests', help='Run explicit Jest files and audit the JSON report (experimental)')
    p.add_argument('--repository', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--test', action='append', required=True)
    p.add_argument('--expected', required=True, help='JSON array of <relative/test/file>::<full test name> identifiers')
    p.add_argument('--timeout', type=int, default=900)
    p = sub.add_parser('junit-audit', help='Re-read JUnit XML from Detox/Maestro/Espresso/other runners against expected IDs')
    p.add_argument('--report', action='append', required=True)
    p.add_argument('--expected', required=True)
    p.add_argument('--out', required=True)
    p = sub.add_parser('flutter-host-tests')
    p.add_argument('--repository', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--test', action='append', required=True)
    p.add_argument('--expected', required=True, help='JSON array of test/file_test.dart::full test name identifiers')
    p.add_argument('--flutter', default='flutter')
    p.add_argument('--timeout', type=int, default=600)
    p.add_argument('--archive-sources', action='store_true')
    p.add_argument('--capture-directory', help='Optional experimental host rasters outside the app; never device capture evidence')
    p = sub.add_parser('behavior-draft')
    p.add_argument('--import-root', required=True); p.add_argument('--specs', required=True)
    p.add_argument('--out', required=True)
    p = sub.add_parser('behavior-audit')
    p.add_argument('--import-root', required=True); p.add_argument('--repository', required=True)
    p.add_argument('--packet', required=True); p.add_argument('--receipt', required=True)
    p.add_argument('--out', required=True)
    p = sub.add_parser('screen-inventory')
    p.add_argument('--import-root', required=True); p.add_argument('--repository', required=True)
    p.add_argument('--bindings', required=True); p.add_argument('--out', required=True)
    p = sub.add_parser('flutter-native-tests')
    p.add_argument('--repository', required=True); p.add_argument('--output', required=True)
    p.add_argument('--device', required=True); p.add_argument('--target', required=True)
    p.add_argument('--plan', required=True); p.add_argument('--flutter', default='flutter')
    p.add_argument('--timeout', type=int, default=1200)
    p.add_argument('--archive-sources', action='store_true')
    p = sub.add_parser('flutter-native-audit')
    p.add_argument('--repository', required=True); p.add_argument('--receipt', required=True)
    p.add_argument('--out', required=True)
    p = sub.add_parser('native-requirements-audit')
    for name in ('import-root', 'repository', 'packet', 'host-receipt', 'native-receipt', 'requirements', 'srs-model', 'bindings', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('native-visual-audit')
    for name in ('import-root', 'repository', 'receipt', 'bindings', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('evidence-input-audit')
    for name in ('import-root', 'requirements', 'srs-model', 'packet', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('evidence-plan-draft')
    for name in ('import-root', 'requirements', 'srs-model', 'specs', 'stories', 'output'):
        p.add_argument('--' + name, required=True)
    p.add_argument('--viewport-width', type=int, required=True)
    p.add_argument('--viewport-height', type=int, required=True)
    p = sub.add_parser('scroll-reference-audit')
    for name in ('import-root', 'plan', 'reference-root', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('evidence-bundle-create')
    for name in ('repository', 'receipt', 'output'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('evidence-bundle-restore')
    for name in ('bundle', 'destination'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('evidence-bundle-audit')
    for name in ('bundle', 'repository', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('obligation-plan-draft')
    for name in ('import-root', 'requirements', 'srs-model', 'output'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('obligation-plan-audit')
    for name in ('import-root', 'requirements', 'srs-model', 'plan', 'out'):
        p.add_argument('--' + name, required=True)
    p = sub.add_parser('obligation-plan-export')
    for name in ('plan', 'output'):
        p.add_argument('--' + name, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'list':
            report = {'runtimes': [r.describe() for r in RUNTIMES.values()]}
        elif args.command == 'flutter-source-audit':
            from flutter_source_quality import audit
            report=audit(args.repository,args.manifest)
            atomic(args.out,report)
        elif args.command == 'flutter-source-host-audit':
            from flutter_source_quality import audit_execution
            report=audit_execution(args.repository,args.manifest,args.receipt)
            atomic(args.out,report)
        elif args.command == 'design-readiness':
            from flutter_design_readiness import inspect
            report = inspect(args.import_root, args.screen_id)
            atomic(args.out, report)
        elif args.command == 'flutter-native-tests':
            from flutter_native import run
            report = run(args.repository, args.output, args.device, args.target, args.plan, args.flutter, args.timeout)
        elif args.command == 'flutter-native-audit':
            from flutter_native import verify
            report = verify(args.repository, args.receipt)
            atomic(args.out, report)
        elif args.command == 'obligation-plan-draft':
            from flutter_obligations import draft, export
            report = export(draft(args.import_root, args.requirements, args.srs_model), args.output)
        elif args.command == 'obligation-plan-audit':
            from flutter_obligations import audit
            report = audit(args.import_root, args.requirements, args.srs_model, args.plan)
            atomic(args.out, report)
        elif args.command == 'obligation-plan-export':
            from flutter_obligations import export
            from pathlib import Path
            report = export(json.loads(Path(args.plan).read_text()), args.output)
        elif args.command == 'evidence-bundle-create':
            from flutter_portable import create
            report = create(args.repository, args.receipt, args.output)
        elif args.command == 'evidence-bundle-restore':
            from flutter_portable import restore
            report = restore(args.bundle, args.destination)
        elif args.command == 'evidence-bundle-audit':
            from flutter_portable import audit
            report = audit(args.bundle, args.repository)
            atomic(args.out, report)
        elif args.command == 'evidence-plan-draft':
            from flutter_evidence_plan import draft, write_draft
            documents = draft(args.import_root, args.requirements, args.srs_model, args.specs, args.stories,
                              args.viewport_width, args.viewport_height)
            report = write_draft(args.output, documents)
        elif args.command == 'scroll-reference-audit':
            from flutter_evidence_plan import audit_references
            report = audit_references(args.import_root, args.plan, args.reference_root)
            atomic(args.out, report)
        elif args.command == 'evidence-input-audit':
            from flutter_evidence_inputs import audit
            report = audit(args.import_root, args.requirements, args.srs_model, args.packet)
            atomic(args.out, report)
        elif args.command == 'native-requirements-audit':
            from flutter_requirement_evidence import audit
            report = audit(args.import_root, args.repository, args.packet, args.host_receipt,
                           args.native_receipt, args.requirements, args.srs_model, args.bindings)
            atomic(args.out, report)
        elif args.command == 'native-visual-audit':
            from flutter_native_visual import audit
            report = audit(args.import_root, args.repository, args.receipt, args.bindings)
            atomic(args.out, report)
        elif args.command == 'behavior-draft':
            from flutter_behavior_audit import prepare
            from validate_artifacts import load
            from pathlib import Path
            if Path(args.out).exists(): raise ValueError('Preserve existing draft; choose a fresh output')
            report = prepare(args.import_root, load(args.specs))
            atomic(args.out, report)
        elif args.command == 'behavior-audit':
            from flutter_behavior_audit import audit
            report = audit(args.import_root, args.repository, args.packet, args.receipt)
            atomic(args.out, report)
        elif args.command == 'screen-inventory':
            from flutter_screen_inventory import audit
            report = audit(args.import_root, args.repository, args.bindings)
            atomic(args.out, report)
        elif args.command == 'preflight':
            resolve(args.runtime)
            if args.runtime == 'native-ios':
                raise ValueError('Use existing native setup-report/Xcode preflight for native-ios')
            if args.runtime == 'flutter':
                from flutter_adapter import preflight
                report = preflight(args.repository, args.target or ('android', 'ios'), args.flutter)
            else:
                from mobile_adapters import preflight
                report = preflight(args.runtime, args.repository, args.target)
            if args.out:
                atomic(args.out, report)
        elif args.command in ('android-host-tests', 'react-native-host-tests', 'junit-audit'):
            import mobile_adapters
            from validate_artifacts import load
            expected = load(args.expected)
            if not isinstance(expected, list):
                raise ValueError('Expected identifiers must be a JSON array')
            if args.command == 'android-host-tests':
                report = mobile_adapters.run_android_tests(args.repository, args.output, expected, args.task, args.module, args.timeout)
            elif args.command == 'react-native-host-tests':
                report = mobile_adapters.run_react_native_tests(args.repository, args.output, args.test, expected, args.timeout)
            else:
                report = mobile_adapters.audit_junit(args.report, expected)
                atomic(args.out, report)
        else:
            from flutter_adapter import run_host_tests
            from validate_artifacts import load
            expected = load(args.expected)
            if not isinstance(expected, list):
                raise ValueError('Expected identifiers must be a JSON array')
            report = run_host_tests(args.repository, args.output, args.test, expected, args.flutter, args.timeout, args.capture_directory)
        if getattr(args, 'archive_sources', False):
            from pathlib import Path
            from flutter_portable import create
            report['sourceBundle'] = create(args.repository, report['receipt'], Path(report['receipt']).parent/'portable')
        print(json.dumps(report, indent=2))
        return 2 if report.get('status') in ('blocked', 'needs-decisions', 'needs-native-or-integration-evidence', 'needs-requirement-evidence', 'visual-mismatch-or-source-gap', 'needs-independent-visual-review', 'needs-canonical-evidence-inputs', 'needs-executable-evidence-and-independent-review', 'needs-current-evidence-plan-review', 'needs-scroll-reference-evidence', 'needs-independent-reference-and-runtime-review', 'needs-verification-obligations', 'needs-independent-obligation-review-and-execution') else 0
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, 'ERROR: ' + str(error) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
