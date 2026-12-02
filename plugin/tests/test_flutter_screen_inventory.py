import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from flutter_screen_inventory import validate_bindings

class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.trees = {'1:1': {'children': [{'id':'1:2','name':'Content'}, {'id':'1:3','name':'Bottom navigation'}, {'id':'1:4','name':'Status bar'}]}}
        self.binding = {'figmaNodeId':'1:1','route':'home','contentSectionIds':['1:2'], 'bottomNavigationNodeId':'1:3',
                        'systemChromeSectionIds':['1:4'],'systemChromeReason':'OS draws actual status bar','verificationTest':'test/ui.dart::route home'}
    def test_complete_partition_is_inventory_only(self):
        self.assertEqual(validate_bindings(self.trees,[self.binding]), {'1:1'})
    def test_missing_screen_rejected(self):
        with self.assertRaises(ValueError): validate_bindings(self.trees,[])
    def test_missing_tab_bar_rejected(self):
        self.binding.pop('bottomNavigationNodeId')
        with self.assertRaises(ValueError): validate_bindings(self.trees,[self.binding])
    def test_navigation_cannot_be_hidden_in_chrome(self):
        self.binding.pop('bottomNavigationNodeId'); self.binding['systemChromeSectionIds'].append('1:3')
        with self.assertRaises(ValueError): validate_bindings(self.trees,[self.binding])
    def test_duplicate_section_rejected(self):
        self.binding['contentSectionIds'].append('1:2')
        with self.assertRaises(ValueError): validate_bindings(self.trees,[self.binding])
    def test_missing_executable_identity_rejected(self):
        self.binding['verificationTest']=''
        with self.assertRaises(ValueError): validate_bindings(self.trees,[self.binding])

    def test_tab_bar_cannot_be_hidden_as_ordinary_content(self):
        self.binding.pop('bottomNavigationNodeId');self.binding['contentSectionIds'].append('1:3')
        with self.assertRaisesRegex(ValueError,'Observed tab bar'):validate_bindings(self.trees,[self.binding])

    def test_source_role_detects_renamed_tab_bar(self):
        self.trees['1:1']['children'][1].update(name='Frame 902',role='tab-bar')
        self.binding.pop('bottomNavigationNodeId');self.binding['systemChromeSectionIds'].append('1:3')
        with self.assertRaisesRegex(ValueError,'Observed tab bar'):validate_bindings(self.trees,[self.binding])
