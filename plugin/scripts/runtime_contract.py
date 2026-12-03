"""Versioned runtime boundary. Capabilities describe implementation, not certification."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Runtime:
    name: str
    targets: tuple
    workflow_enabled: bool
    maturity: str
    receipt: str

    def describe(self):
        return {'contractVersion': '1.0', 'runtime': self.name,
                'targets': list(self.targets), 'workflowEnabled': self.workflow_enabled,
                'maturity': self.maturity, 'receipt': self.receipt,
                'productionCertified': False}

    def require_workflow(self):
        if not self.workflow_enabled:
            raise ValueError(self.name + ' is experimental: full story/design/device gates are not integrated; use adlc_runtime.py for preflight and host-test trials')

    def validate_profile(self, profile):
        self.require_workflow()
        if profile['appType'] != 'mobile':
            raise ValueError('Runtime requires a mobile project')
        if self.name == 'native-ios' and profile['architecture'] != 'MVVM':
            raise ValueError('Native iOS requires MVVM with documented dependency boundaries')

    def validate_test_manifest(self, repository, manifest):
        self.require_workflow()
        from test_source_quality import validate_manifest
        return validate_manifest(repository, manifest)

    def validate_build(self, store):
        self.require_workflow()
        from native_build_gate import validate
        return validate(store)


RUNTIMES = {
    'native-ios': Runtime('native-ios', ('ios',), True, 'existing-candidate', 'xcode-receipt.json'),
    'flutter': Runtime('flutter', ('android', 'ios'), False, 'experimental-host-and-ios-simulator-tests', 'flutter-host-test-receipt.json'),
    'android': Runtime('android', ('android',), False, 'experimental-gradle-host-tests', 'mobile-host-test-receipt.json'),
    'react-native': Runtime('react-native', ('android', 'ios'), False, 'experimental-jest-host-tests', 'mobile-host-test-receipt.json'),
}


def resolve(name):
    if name not in RUNTIMES:
        raise ValueError('Unsupported runtime: ' + str(name))
    return RUNTIMES[name]


def for_store(store):
    """Old runs without a profile keep their exact native behavior; never migrate silently."""
    from validate_artifacts import load
    path = store.safe_path('project-profile.json')
    name = load(path)['mobileStrategy'] if path.is_file() else 'native-ios'
    return resolve(name)
