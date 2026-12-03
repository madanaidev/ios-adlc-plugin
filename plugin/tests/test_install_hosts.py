"""Installer renders every host from the plugin's single source of truth."""
import sys
import tempfile
try:
    import tomllib
except ImportError:  # Python 3.10
    tomllib = None
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import install_hosts as ih

PLUGIN = Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent.name for p in PLUGIN.glob('skills/*/SKILL.md'))
AGENTS = sorted(yaml.safe_load(p.read_text().split('---', 2)[1])['name'] for p in PLUGIN.glob('agents/*.md'))


def meta(path):
    text = path.read_text()
    assert text.startswith('---\n'), path
    return yaml.safe_load(text.split('---', 2)[1])


class InstallHostsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.app = Path(self.temp.name) / 'app'
        self.app.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def test_all_hosts_project_install(self):
        report = ih.install(['all'], project=self.app)
        self.assertEqual(report['hosts'], list(ih.HOSTS))
        self.assertTrue((self.app / '.agents/plugins/ios-adlc-plugin/plugin.json').is_file())
        self.assertFalse(list((self.app / '.agents/plugins/ios-adlc-plugin').rglob('__pycache__')))
        for skills_dir in ('.agent/skills', '.claude/skills', '.codex/skills', '.opencode/skill'):
            with self.subTest(skills_dir=skills_dir):
                installed = sorted(p.parent.name for p in (self.app / skills_dir).glob('*/SKILL.md'))
                self.assertEqual(installed, SKILLS)
                data = meta(self.app / skills_dir / 'ios-adlc/SKILL.md')
                self.assertEqual(data['name'], 'ios-adlc')
                self.assertIn('.agents/plugins/ios-adlc-plugin', (self.app / skills_dir / 'ios-adlc/SKILL.md').read_text())
        for name in AGENTS:
            data = meta(self.app / '.claude/agents' / (name + '.md'))
            self.assertEqual(data['name'], name)
            self.assertNotIn('view_file', data['tools'])
            self.assertEqual(meta(self.app / '.opencode/agent' / (name + '.md'))['mode'], 'subagent')
        for command in ('ios-adlc', 'mobile-adlc'):
            self.assertIn('$ARGUMENTS', (self.app / '.claude/commands' / (command + '.md')).read_text())
            self.assertIn('$ARGUMENTS', (self.app / '.opencode/command' / (command + '.md')).read_text())
            raw = (self.app / '.gemini/commands' / (command + '.toml')).read_text()
            self.assertIn('{{args}}', tomllib.loads(raw)['prompt'] if tomllib else raw)
            self.assertIn('description', meta(self.app / '.agent/workflows' / (command + '.md')))
            self.assertIn('description', meta(self.app / '.windsurf/workflows' / (command + '.md')))
            self.assertTrue((self.app / '.cursor/commands' / (command + '.md')).is_file())
        self.assertFalse(meta(self.app / '.cursor/rules/ios-adlc.mdc')['alwaysApply'])
        self.assertEqual(meta(self.app / '.windsurf/rules/ios-adlc.md')['trigger'], 'model_decision')
        agents_md = (self.app / 'AGENTS.md').read_text()
        self.assertEqual(agents_md.count(ih.BLOCK_START), 1)
        self.assertIn('mobile-adlc/SKILL.md', (self.app / 'GEMINI.md').read_text())

    def test_rerun_is_idempotent_and_preserves_user_content(self):
        (self.app / 'AGENTS.md').write_text('# My project rules\n\nKeep tabs.\n')
        ih.install(['codex', 'opencode'], project=self.app)
        first = (self.app / 'AGENTS.md').read_text()
        ih.install(['codex', 'opencode'], project=self.app)
        second = (self.app / 'AGENTS.md').read_text()
        self.assertEqual(first, second)
        self.assertTrue(second.startswith('# My project rules'))
        self.assertEqual(second.count(ih.BLOCK_START), 1)

    def test_user_files_are_never_overwritten_without_force(self):
        own = self.app / '.claude/commands/ios-adlc.md'
        own.parent.mkdir(parents=True)
        own.write_text('my own command\n')
        with self.assertRaisesRegex(ValueError, 'not generated'):
            ih.install(['claude'], project=self.app)
        self.assertEqual(own.read_text(), 'my own command\n')
        self.assertFalse((self.app / '.claude/skills').exists())
        ih.install(['claude'], project=self.app, force=True)
        self.assertIn(ih.MARK, own.read_text())

    def test_dry_run_writes_nothing(self):
        report = ih.install(['all'], project=self.app, dry_run=True)
        self.assertGreater(report['files'], 50)
        self.assertEqual(list(self.app.iterdir()), [])

    def test_global_install_limited_to_supported_hosts(self):
        home = Path(self.temp.name) / 'home'
        home.mkdir()
        report = ih.install(['claude', 'codex', 'gemini', 'opencode'], global_mode=True, home=home)
        self.assertEqual(report['pluginRoot'], str(PLUGIN))
        self.assertTrue((home / '.claude/skills/mobile-adlc/SKILL.md').is_file())
        self.assertTrue((home / '.codex/prompts/ios-adlc.md').is_file())
        self.assertTrue((home / '.config/opencode/command/ios-adlc.md').is_file())
        self.assertFalse((home / 'AGENTS.md').exists())
        for host in ('cursor', 'windsurf', 'antigravity'):
            with self.subTest(host=host), self.assertRaises(ValueError):
                ih.install([host], global_mode=True, home=home)

    def test_no_vendor_references_absolute_plugin(self):
        report = ih.install(['claude'], project=self.app, no_vendor=True)
        self.assertIsNone(report['vendoredPlugin'])
        self.assertIn(str(PLUGIN), (self.app / '.claude/skills/ios-adlc/SKILL.md').read_text())
        self.assertFalse((self.app / '.agents').exists())

    def test_invalid_arguments(self):
        for kwargs in ({'hosts': ['vim'], 'project': self.app}, {'hosts': ['claude']},
                       {'hosts': ['claude'], 'project': self.app, 'global_mode': True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                ih.install(**kwargs)


if __name__ == '__main__':
    unittest.main()
