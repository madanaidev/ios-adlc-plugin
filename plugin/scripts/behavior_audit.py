#!/usr/bin/env python3
"""Conservative Swift behavior triage and hash-bound independent screen review."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from test_source_quality import mask_comments_and_strings

CHECKS = ('api-error-recovery', 'price-cart-consistency', 'gallery-selection',
          'favorite-state', 'navigation-mutations', 'safe-area-responsive',
          'page-indicator', 'password-visibility', 'pull-refresh', 'load-more')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def inspect(source, path):
    code = mask_comments_and_strings(source, True)
    uncommented = mask_comments_and_strings(source)
    findings = []

    def add(rule, match, severity, message):
        line = source.count('\n', 0, match.start()) + 1
        findings.append({'id': f'{path}:{line}:{rule}', 'path': path, 'line': line,
                         'rule': rule, 'severity': severity, 'message': message})

    for match in re.finditer(r'\b(?:Button\s*\(\s*action\s*:|on(?:Add|Checkout|Like|Favorite|Tap|Refresh|LoadMore|TogglePassword|PageChange|Swipe)\w*\s*:)\s*\{\s*\}', code):
        add('empty-action', match, 'blocker', 'Interactive action has an empty closure.')
    for match in re.finditer(r'\b(?:Button\s*(?:\([^()]*\))?|(?:onTapGesture|refreshable)\s*(?:\([^()]*\))?)\s*\{\s*\}', code):
        add('empty-action', match, 'blocker', 'Interactive action has an empty trailing closure.')
    # Balanced catch bodies avoid hiding an error assignment in a nested closure.
    for match in re.finditer(r'\bcatch\b[^{}]*\{', code):
        end = match.end(); depth = 1
        while end < len(code) and depth:
            depth += (code[end] == '{') - (code[end] == '}'); end += 1
        if depth:
            raise ValueError('Unbalanced Swift catch body: ' + path)
        body = code[match.end():end - 1]
        if re.search(r'(?:self\.)?\b(?:product|products|cart|items)\s*=\s*(?:\[|\w+(?:DTO|Product)\s*\()', body):
            add('catch-sample-data', match, 'blocker',
                'API failure assigns replacement domain data. Inject preview fixtures outside production failure handling.')
    for match in re.finditer(r'"[^"\n]*(?:[$€£₹]\s*\d|\d+(?:\.\d+)?\s*(?:USD|EUR|INR))[^"\n]*"', uncommented):
        add('literal-money', match, 'review', 'Monetary literal needs approved static-copy provenance or an API binding.')
    for match in re.finditer(r'\b(?:let|var)\s+(?:basePrice|unitPrice|subtotal|discount|deliveryFee|totalPrice)\s*(?::\s*(?:Double|Float))?\s*=\s*\d', code):
        add('local-price', match, 'review', 'Local monetary source/calculation needs an approved pricing contract and boundary tests.')
    for match in re.finditer(r'\bfunc\s+(loadMore\w*|sendMessage)\s*\([^)]*\)[^{]*\{',code):
        end=match.end();depth=1
        while end<len(code) and depth:
            depth+=(code[end]=='{')-(code[end]=='}');end+=1
        body=code[match.end():end-1]
        if re.search(r'\bTask\s*\.\s*sleep\b',body) and not re.search(r'\bawait\s+(?:self\.)?(?:\w*[Rr]epository|repo|service|client|api|dataSource)\.',body):
            add('simulated-pagination',match,'blocker','Pagination sleeps and mutates local data without a data-source request; use the approved cursor/API contract.')
        if match[1]=='sendMessage' and re.search(r'\bisUser\s*:\s*false\b',body):
            add('local-domain-response',match,'review','A local non-user message needs an approved response-provider contract; canned replies cannot qualify an actual AI/backend integration.')
    return findings


def audit(repository, entries):
    root = Path(repository).resolve(); hashes = {}; findings = []
    for entry in entries:
        relative = entry['path']; path = (root / relative).resolve()
        if Path(relative).is_absolute() or not path.is_relative_to(root) or not path.is_file():
            raise ValueError('Invalid implementation source path: ' + relative)
        if sha(path) != entry['sha256']:
            raise ValueError('Stale implementation source: ' + relative)
        hashes[relative] = entry['sha256']
        if path.suffix == '.swift':
            findings.extend(inspect(path.read_text(), relative))
    if not hashes:
        raise ValueError('Nonempty implementation manifest required')
    return {'formatVersion': 1, 'sourceHashes': hashes, 'findings': findings,
            'status': 'blocked' if any(f['severity'] == 'blocker' for f in findings) else 'review-required',
            'limitation': 'Textual triage only. Static gallery/state, currency arithmetic, cancellation, persistence and safe areas require independent native scenario review.'}


def validate(store, executed=False,screen_ids=None):
    from validate_artifacts import load
    manifest = load(store.safe_path('implementation.json'))
    current = audit(store.snapshot()['input']['repository'], manifest['entries'])
    if current['status'] == 'blocked':
        raise ValueError('Behavior source blockers: ' + '; '.join(f['id'] for f in current['findings'] if f['severity'] == 'blocker'))
    review = load(store.safe_path('behavior-review.json'))
    for key in ('producer', 'reviewer', 'reviewedAt'):
        if not isinstance(review.get(key), str) or not review[key].strip():
            raise ValueError('Missing behavior reviewer metadata: ' + key)
    if review['producer'] == review['reviewer']:
        raise ValueError('Independent behavior reviewer required')
    if review.get('sourceHashes') != current['sourceHashes']:
        raise ValueError('Behavior review source hashes are stale')
    inputs = ('screen-specifications.json', 'qa-data-plan.json', 'jira-story-details.json')
    if review.get('inputHashes') != {n: sha(store.safe_path(n)) for n in inputs}:
        raise ValueError('Behavior review inputs are stale')
    resolutions = review.get('resolutions', {})
    if set(resolutions) != {f['id'] for f in current['findings']}:
        raise ValueError('Every behavior finding requires a current resolution')
    for item in resolutions.values():
        # This is independent review, not a whitelist or an automatic proof.
        if item.get('decision') != 'approved-contract' or not item.get('reason', '').strip():
            raise ValueError('Unresolved dynamic behavior finding')
        ref = item.get('contractReference', {})
        if ref.get('path') not in inputs or ref.get('sha256') != review['inputHashes'][ref['path']] or not ref.get('locator', '').strip():
            raise ValueError('Finding requires a current approved contract reference')
    specs = load(store.safe_path('screen-specifications.json'))
    data_plan = load(store.safe_path('qa-data-plan.json'))
    screens = review.get('screens', {})
    if screen_ids is not None:
        if not screen_ids or not set(screen_ids).issubset(specs) or not set(screen_ids).issubset(screens):raise ValueError('Story behavior screen coverage mismatch')
        screens={sid:screens[sid] for sid in screen_ids}
    elif set(screens) != set(specs):
        raise ValueError('Behavior review must cover every screen')
    stories = load(store.safe_path('jira-story-details.json'))
    from interaction_contract import validate as validate_interactions
    interactions = validate_interactions(specs, stories)
    cases = {kind: {} for kind in ('unit', 'ui')}
    for story in stories.values():
        for kind in cases:
            for case in story['testSubtasks'][kind]:
                if case['caseId'] in cases[kind]:
                    raise ValueError('Duplicate behavior test case ID')
                cases[kind][case['caseId']] = case
    results = load(store.safe_path('qa-test-results.json')) if executed else None
    for sid, checks in screens.items():
        if set(checks) != set(CHECKS):
            raise ValueError('Incomplete screen behavior review: ' + sid)
        for name, check in checks.items():
            if type(check.get('applicable')) is not bool or not check.get('reason', '').strip():
                raise ValueError('Specific applicability reason required: ' + sid + '/' + name)
            interaction = interactions[sid].get(name)
            if name in interactions[sid] and check['applicable'] != (interaction is not None):
                raise ValueError('Behavior applicability differs from approved interaction inventory: ' + name)
            if not check['applicable']:
                mandatory = name == 'safe-area-responsive' or (
                    name == 'navigation-mutations' and any(c.get('interactive') for c in specs[sid].get('components', []))) or (
                    name == 'api-error-recovery' and data_plan.get('screens', {}).get(sid, {}).get('mode') == 'api')
                if mandatory:
                    raise ValueError('Mandatory screen behavior cannot be marked inapplicable: ' + name)
                continue
            if check.get('status') != 'passed' or not check.get('oracle', '').strip():
                raise ValueError('Unresolved behavior check: ' + sid + '/' + name)
            if interaction:
                scenario_reviews = check.get('scenarioReviews', {})
                if set(scenario_reviews) != set(interaction['scenarios']):
                    raise ValueError('Behavior scenario review incomplete: ' + name)
                for scenario, mapping in interaction['scenarios'].items():
                    item = scenario_reviews[scenario]
                    if item.get('status') != 'passed' or not item.get('evidence', '').strip():
                        raise ValueError('Unresolved interaction scenario: ' + scenario)
                    for kind in cases:
                        if not set(mapping[kind + 'CaseIds']).issubset(check.get(kind + 'CaseIds', [])):
                            raise ValueError('Behavior review omits planned interaction cases: ' + scenario)
            for kind in cases:
                ids = check.get(kind + 'CaseIds', [])
                if not ids or len(ids) != len(set(ids)):
                    raise ValueError('Distinct native scenario cases required: ' + name)
                for cid in ids:
                    case = cases[kind].get(cid)
                    if not case or sid not in case.get('screenIds', []):
                        raise ValueError('Behavior case belongs to another screen: ' + cid)
                    if executed:
                        result = results.get(kind, {}).get(cid, {})
                        if result.get('status') != 'passed' or result.get('testId', '').split('/')[-1].removesuffix('()') != case['automationName'].removesuffix('()'):
                            raise ValueError('Native behavior case not passed: ' + cid)
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', required=True)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    try:
        report = audit(args.repository, json.loads(Path(args.manifest).read_text())['entries'])
        Path(args.out).write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps({'status': report['status'], 'findings': len(report['findings'])}))
        return 2 if report['status'] == 'blocked' else 0
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, str(error) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
