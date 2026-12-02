"""Protect reusable operational startup instructions from project-specific edits."""
import re
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class GenericStartupTests(unittest.TestCase):
 def test_fresh_prompt_uses_project_and_input_placeholders(self):
  text=(ROOT/'docs/FRESH_START_PROMPT.md').read_text()
  self.assertIn('Project name: <PROJECT_NAME>',text)
  self.assertIn('Input B — structured design-export ZIP: <ABSOLUTE_STRUCTURED_EXPORT_ZIP>',text)
  self.assertNotRegex(text,r'/Users/|/home/|[A-Z]:\\\\')
 def test_startup_does_not_pin_obsolete_plugin_version_or_hide_flutter_scope(self):
  text=(ROOT/'docs/FRESH_START_PROMPT.md').read_text()
  self.assertNotRegex(text,r'ios-adlc-plugin 0\.\d+')
  self.assertIn('Full Flutter story/native/production gates remain disabled',text)
  self.assertIn('FLUTTER_BEHAVIOR_AUDIT.md',text)
