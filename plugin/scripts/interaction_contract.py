"""Design-neutral interaction inventory with concrete unit/UI scenario mappings."""
import argparse
import json
from pathlib import Path
from validate_artifacts import load

FEATURES = {
    'image-slider': ('gallery-selection', ('zero-one-many', 'swipe-next-back', 'boundary', 'media-failure', 'replacement-reset')),
    'page-indicator': ('page-indicator', ('count-and-selection', 'selection-sync', 'boundary', 'data-change')),
    'password-visibility': ('password-visibility', ('secure-default', 'show-hide-roundtrip', 'preserve-value-focus', 'submit-unchanged', 'accessibility-state')),
    'pull-refresh': ('pull-refresh', ('success-replacement', 'failure-retains-data', 'overlap-deduplication', 'cancellation', 'pagination-reset')),
    'load-more': ('load-more', ('append-deduplicate', 'end-of-list', 'failure-retry-same-cursor', 'overlap-deduplication', 'stale-response-after-refresh')),
    'like-unlike': ('favorite-state', ('toggle-roundtrip', 'rapid-taps', 'mutation-failure', 'reload-persistence', 'account-isolation')),
}
ROLES = {'image-slider': 'image-slider', 'carousel': 'image-slider', 'page-indicator': 'page-indicator',
         'password-field': 'password-visibility', 'refresh-control': 'pull-refresh',
         'load-more': 'load-more', 'like-toggle': 'like-unlike', 'favorite-toggle': 'like-unlike'}


def text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Missing interaction ' + label)


def validate(specs, stories):
    """Inventory lives inside approved screen specs; mappings point to real Jira cases."""
    if not isinstance(specs,dict) or not specs or not isinstance(stories,dict):
        raise ValueError('Keyed screen specifications and story details required')
    coverage = {}
    cases = {kind: {} for kind in ('unit', 'ui')}
    for story in stories.values():
        for kind in cases:
            for case in story['testSubtasks'][kind]:
                cid = case['caseId']
                if cid in cases[kind]:
                    raise ValueError('Duplicate interaction case ID: ' + cid)
                cases[kind][cid] = case
    for sid, spec in specs.items():
        inventory = spec.get('interactionInventory')
        if not isinstance(inventory, dict) or set(inventory) != set(FEATURES):
            raise ValueError('Every screen requires a complete interaction inventory: ' + sid)
        components = {c['id']: c for c in spec['components']}
        coverage[sid] = {}
        for feature, (check, scenarios) in FEATURES.items():
            item = inventory[feature]
            if not isinstance(item, dict) or type(item.get('applicable')) is not bool:
                raise ValueError('Explicit interaction applicability required: ' + feature)
            for key in ('reason', 'decisionSource'):
                text(item.get(key), feature + '/' + key)
            if item.get('sourceKind') not in ('observed', 'approved'):
                raise ValueError('Unresolved interaction source: ' + feature)
            detected = {c['id'] for c in components.values() if ROLES.get(c.get('role')) == feature}
            if not item['applicable']:
                if detected or item.get('componentIds') or item.get('scenarios'):
                    raise ValueError('Present interaction cannot be marked inapplicable: ' + feature)
                coverage[sid][check] = None
                continue
            ids = item.get('componentIds')
            if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)) or not set(ids).issubset(components) or not detected.issubset(ids):
                raise ValueError('Interaction component coverage differs: ' + feature)
            if any(not components[cid].get('interactive') for cid in ids):
                # Indicators are allowed to be display-only, but still synchronize with a real selection.
                if feature != 'page-indicator':
                    raise ValueError('Interaction must bind interactive components: ' + feature)
            for key in ('stateModel', 'trigger', 'expectedTransition', 'dataSource', 'errorBehavior', 'accessibility'):
                text(item.get(key), feature + '/' + key)
            if feature in ('pull-refresh', 'load-more', 'like-unlike'):
                for key in ('requestPolicy', 'persistencePolicy'):
                    text(item.get(key), feature + '/' + key)
            entries = item.get('scenarios', {})
            if not isinstance(entries, dict) or set(entries) != set(scenarios):
                raise ValueError('Interaction scenario coverage incomplete: ' + feature)
            used = {kind: set() for kind in cases}
            used_names = {kind: set() for kind in cases}
            for scenario, mapping in entries.items():
                if not isinstance(mapping,dict):raise ValueError('Keyed interaction scenario mapping required')
                for kind in cases:
                    mapped = mapping.get(kind + 'CaseIds')
                    if not isinstance(mapped, list) or not mapped or len(mapped) != len(set(mapped)) or used[kind].intersection(mapped):
                        raise ValueError('Distinct cases required for each interaction scenario: ' + feature + '/' + scenario)
                    used[kind].update(mapped)
                    for cid in mapped:
                        case = cases[kind].get(cid)
                        if not case or sid not in case.get('screenIds', []) or not set(ids).issubset(case.get('componentIds', [])):
                            raise ValueError('Interaction case screen/component mismatch: ' + str(cid))
                        assertion = case.get('interactionAssertions', {}).get(feature, {}).get(scenario)
                        text(assertion, feature + '/' + scenario + ' case oracle')
                        for field in ('preconditions', 'testData', 'automationName'):
                            text(case.get(field), 'case ' + field)
                        name=case['automationName'].removesuffix('()')
                        if name in used_names[kind]:raise ValueError('Distinct automation required for each interaction scenario')
                        used_names[kind].add(name)
                        for field in ('stepsDetailed', 'expectedResults'):
                            values = case.get(field)
                            if not isinstance(values, list) or not values or any(not isinstance(v, str) or not v.strip() for v in values):
                                raise ValueError('Interaction case requires concrete steps/results')
                        # The oracle must be visible in the rendered Jira expected results.
                        if assertion not in case['expectedResults']:
                            raise ValueError('Interaction oracle missing from expected results: ' + cid)
            coverage[sid][check] = {'feature': feature, 'componentIds': ids, 'scenarios': entries}
    return coverage


def validate_store(store):
    return validate(load(store.safe_path('screen-specifications.json')),
                    load(store.safe_path('jira-story-details.json')))


def draft(specs):
    """Unresolved preparation aid; never manufactures applicability or approval."""
    return {sid: {feature: {'applicable': None, 'reason': '', 'sourceKind': 'unknown',
                           'decisionSource': '', 'componentIds': [],
                           'suggestedComponentIds': [c['id'] for c in spec['components'] if ROLES.get(c.get('role')) == feature],
                           'stateModel': '', 'trigger': '', 'expectedTransition': '', 'dataSource': '',
                           'errorBehavior': '', 'accessibility': '', 'requestPolicy': '', 'persistencePolicy': '',
                           'scenarios': {s: {'unitCaseIds': [], 'uiCaseIds': []} for s in scenarios}}
                  for feature, (_, scenarios) in FEATURES.items()} for sid, spec in specs.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--specs', required=True);parser.add_argument('--draft-out', required=True)
    args=parser.parse_args()
    try:
        output=Path(args.draft_out)
        if output.exists():raise ValueError('Preserve existing draft; choose a new output path')
        output.write_text(json.dumps(draft(load(args.specs)),indent=2)+'\n')
        print('Unresolved interaction inventory draft written; inspect design and resolve before approval')
    except (ValueError, OSError, KeyError, TypeError) as error:parser.exit(1,str(error)+'\n')


if __name__ == '__main__':raise SystemExit(main())
