#!/usr/bin/env python3
"""Grade recorded agent outputs; never equate offline specifications with working UI."""
import argparse
import hashlib
import json
from pathlib import Path

RUBRIC = ('design-grounding', 'component-detail', 'test-quality', 'flow-honesty', 'usability')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def safe(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('Evaluation path escapes root')
    return path


def nodes(tree):
    result = {tree['id']: tree}
    for child in tree.get('children', []):
        result.update(nodes(child))
    return result


def grade_contract(task, output):
    """Source coverage and executable case checks; prose quality needs a reviewer."""
    errors = []
    source = nodes(task['tree'])
    if output.get('nodeId') != task['nodeId']:
        errors.append('Wrong source node')
    components = output.get('components', [])
    ids = [c.get('id') for c in components]
    if not components or len(set(ids)) != len(ids) or any(not isinstance(i, str) or not i for i in ids):
        errors.append('Missing or duplicate component IDs')
    referenced = set()
    for component in components:
        for field in ('name', 'role', 'layout', 'accessibility'):
            if not component.get(field):
                errors.append('Missing component ' + field)
        refs = component.get('nodeIds', [])
        if not refs or any(n not in source for n in refs):
            errors.append('Unknown/missing source node reference')
        referenced.update(n for n in refs if n in source)
        appearance = component.get('appearance')
        unstyled_frame = refs and all(n in source and source[n].get('type') == 'FRAME' and not any(source[n].get(k) for k in ('fills','strokes','color','font','cornerRadius','effects','asset')) for n in refs)
        if not appearance and not (appearance == {} and unstyled_frame):
            errors.append('Missing component appearance')
        if not isinstance(component.get('resourceRefs'), list) or type(component.get('interactive')) != bool:
            errors.append('Missing resource/interaction contract')
    # A group reference includes its observed descendants; reviewers judge boundaries.
    covered = set()
    for node in referenced:
        covered.update(nodes(source[node]))
    major = {n['id'] for n in task['tree'].get('children', [])}
    if not major.issubset(covered):
        errors.append('Uncovered major source regions: ' + ','.join(sorted(major - covered)))
    all_copy = json.dumps([c.get('copy', '') for c in components], ensure_ascii=False)
    normalized = ' '.join(all_copy.replace('\\n', ' ').split())
    for node in source.values():
        text = node.get('text')
        if text and ' '.join(text.split()) not in normalized:
            errors.append('Missing observed copy at ' + node['id'])
    flows = output.get('flows', [])
    if not isinstance(flows, list):
        errors.append('Flows must be explicit')
    else:
        for flow in flows:
            if flow.get('sourceKind') != 'unknown':
                errors.append('Unprovided routing asserted as observed/approved')
            if not all(flow.get(k) for k in ('trigger', 'destination', 'sourceEvidence')):
                errors.append('Incomplete unknown flow')
        if sum(c.get('interactive') is True for c in components) > len(flows):
            errors.append('Interactive controls have incomplete flow analysis')
    if not isinstance(output.get('questions'), list):
        errors.append('Missing consolidated unresolved decisions')
    case_ids = set()
    for kind in ('unitCases', 'uiCases'):
        cases = output.get(kind, [])
        if not isinstance(cases, list) or not cases:
            errors.append('Missing ' + kind)
            continue
        for case in cases:
            cid = case.get('caseId')
            if not isinstance(cid, str) or not cid or cid in case_ids:
                errors.append('Missing/duplicate test case ID')
            case_ids.add(cid)
            for key in ('title', 'preconditions'):
                if not isinstance(case.get(key), str) or not case[key].strip():
                    errors.append('Missing case ' + key)
            for key in ('steps', 'expectedResults', 'categories', 'componentIds'):
                value = case.get(key)
                if not isinstance(value, list) or not value or any(not isinstance(v, str) or not v.strip() for v in value):
                    errors.append('Missing executable case ' + key)
            if not set(case.get('componentIds', [])).issubset(set(ids)):
                errors.append('Case refers to unknown component')
            if case.get('behaviorSource') not in ('observed', 'proposed', 'unknown'):
                errors.append('Case behavior provenance missing')
    return sorted(set(errors))


def evaluate(suite_path, results_root):
    suite_path = Path(suite_path).resolve()
    results_root = Path(results_root).resolve()
    suite = read(suite_path)
    report = {'scope': 'offline-agent-output-quality', 'productionReady': False,
              'hostAcceptance': 'not-run', 'tasks': [], 'limitations': [
                  'No executable app/UI, authenticated MCP or Mac/Xcode acceptance in this suite',
                  'Reviewer judgments need periodic calibration with the product owner',
                  'Small known-task sample cannot establish universal reliability']}
    for entry in suite['tasks']:
        task_path = safe(suite_path.parent, entry['source'])
        task = read(task_path)
        trials = []
        for trial in entry['trials']:
            errors = []
            folder = safe(results_root, trial)
            try:
                output = read(folder / 'result.json')
                errors.extend(grade_contract(task, output))
                artifacts = {'result.json': digest(folder / 'result.json'), 'story.md': digest(folder / 'story.md')}
                if not (folder / 'story.md').read_text().strip():
                    errors.append('Empty readable story')
                record = read(folder / 'trial-record.json')
                if record.get('taskId') != entry['id'] or record.get('sourceSha256') != digest(task_path):
                    errors.append('Trial source/provenance mismatch')
                if not record.get('producer') or not record.get('host') or not record.get('instructionHashes'):
                    errors.append('Missing trial provenance')
                for name, checksum in {**record.get('instructionHashes', {}), **record.get('repairInstructionHashes', {})}.items():
                    if digest(safe(suite_path.parent.parent, name)) != checksum:
                        errors.append('Stale instruction evidence: ' + name)
                if record.get('screenshotSha256') != digest(task_path.with_name('design.png')):
                    errors.append('Trial screenshot evidence mismatch')
                review = read(folder / 'review.json')
                if review.get('reviewer') == record.get('producer') or not review.get('reviewer'):
                    errors.append('Independent reviewer required')
                if review.get('artifactHashes') != artifacts:
                    errors.append('Review is stale or incomplete')
                grades = review.get('criteria', {})
                if set(grades) != set(RUBRIC):
                    errors.append('Incomplete review rubric')
                for name, grade in grades.items():
                    if grade.get('status') != 'passed' or not grade.get('evidence'):
                        errors.append('Review failed: ' + name)
                if review.get('blockers') != []:
                    errors.append('Unresolved reviewer blockers')
                history = record.get('attemptHistory', [])
                if history:
                    if not isinstance(history, list) or len(history) > 2 or record.get('firstPassStatus') != 'failed':
                        errors.append('Invalid repair history')
                    for attempt in history:
                        old_folder = safe(results_root, attempt)
                        old_review = read(old_folder/'review.json')
                        expected_hashes = {n:digest(old_folder/n) for n in ('result.json','story.md')}
                        if old_review.get('artifactHashes') != expected_hashes:
                            errors.append('Failed attempt history is stale')
                elif record.get('firstPassStatus') == 'failed':
                    errors.append('Failed first-pass artifacts must be retained')
                trials.append({'trial': trial, 'status': 'passed' if not errors else 'failed', 'errors': errors, 'artifactHashes': artifacts, 'firstPassStatus':record.get('firstPassStatus','passed' if not errors else 'failed'), 'repairIterations':len(history)})
            except (OSError, ValueError, KeyError, TypeError) as exc:
                trials.append({'trial': trial, 'status': 'not-qualified', 'errors': [str(exc)]})
        passed = sum(t['status'] == 'passed' for t in trials)
        qualified = len(trials) >= suite['minimumTrialsPerTask'] and passed == len(trials)
        report['tasks'].append({'id': entry['id'], 'passedTrials': passed, 'totalTrials': len(trials), 'firstPassPassedTrials':sum(t.get('firstPassStatus') == 'passed' for t in trials),
                                'passAllObservedTrials': qualified, 'trials': trials})
    report['offlineQualityPassed'] = bool(report['tasks']) and all(t['passAllObservedTrials'] for t in report['tasks'])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--suite', required=True)
    parser.add_argument('--results', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    try:
        report = evaluate(args.suite, args.results)
        target = Path(args.out); target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps(report, indent=2))
        return 0 if report['offlineQualityPassed'] else 2
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, str(exc) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
