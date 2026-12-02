import json,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
class FoundationTests(unittest.TestCase):
 def test_manifest_is_minimal(self):
  m=json.loads((R/'plugin.json').read_text()); self.assertEqual(set(m),{'$schema','name','description'})
 def test_entry_skill_exists(self): self.assertTrue((R/'skills/ios-adlc/SKILL.md').exists())
 def test_no_legacy_mcp_url(self):
  m=json.loads((R/'mcp_config.json').read_text())
  for c in m['mcpServers'].values(): self.assertNotIn('url',c); self.assertNotIn('httpUrl',c)
 def test_examples_parse(self):
  for p in (R/'examples').glob('*.json'): json.loads(p.read_text())
if __name__=='__main__': unittest.main()
