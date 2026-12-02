import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_store import RunStore
from fidelity_fixture import blueprint_fixture
from fidelity_contract import validate_blueprint,resource_bindings,rendered_nodes,visual_acceptance,CHECKS
from visual_compare import compare,compare_scaled


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


class FidelityContractTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name);self.repo=self.root/'repo';self.repo.mkdir();self.store=RunStore(self.root/'run')
        self.store.init('https://www.figma.com/design/ABC/Test?node-id=1-1',self.repo)
        self.blueprint=blueprint_fixture(self.store.root,self.root/'import')
        self.write('design-model.json',{'screens':[{'id':'SCR-ONE','figmaNodeId':'1:1'}]})
        self.fid=next(iter(self.blueprint['fonts']));self.aid=next(iter(self.blueprint['assets']))
        font=self.repo/'Fonts/Fixture.ttf';font.parent.mkdir()
        fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(['.notdef','A']);fb.setupCharacterMap({65:'A'})
        pen=TTGlyphPen(None);glyph=pen.glyph();fb.setupGlyf({'.notdef':glyph,'A':glyph});fb.setupHorizontalMetrics({'.notdef':(600,0),'A':(600,0)});fb.setupHorizontalHeader(ascent=800,descent=-200)
        fb.setupNameTable({'familyName':'Fixture Serif','styleName':'Regular','uniqueFontIdentifier':'Fixture Serif Regular','fullName':'Fixture Serif Regular','psName':'FixtureSerif-Regular'});fb.setupOS2(sTypoAscender=800,sTypoDescender=-200,usWinAscent=800,usWinDescent=200,usWeightClass=400);fb.setupPost();fb.save(font)
        plist=self.repo/'Info.plist';plist.write_text('Synthetic registration fixture')
        runtime={'postScriptName':'FixtureSerif-Regular','family':'Fixture Serif','style':'Regular','weight':400,'resolved':True,'fallbackUsed':False}
        self.write('font-runtime.json',runtime)
        catalog=self.repo/'Assets.xcassets/Hero.imageset';catalog.mkdir(parents=True)
        src=self.blueprint['assets'][self.aid]['variants']['source'];shutil.copyfile(self.store.root/src['path'],catalog/'hero.png')
        (catalog/'Contents.json').write_text(json.dumps({'images':[{'filename':'hero.png','idiom':'universal'}]}));self.write('asset-runtime.json',{'assetName':'Hero','loaded':True})
        self.bindings={'fonts':{self.fid:{**self.blueprint['fonts'][self.fid],'status':'verified','fallbackUsed':False,'postScriptName':'FixtureSerif-Regular','fontFiles':[self.evidence(font,self.repo)],'registrationFiles':[self.evidence(plist,self.repo)],'runtimeEvidence':self.evidence(self.store.root/'font-runtime.json')}},'assets':{self.aid:{'status':'verified','assetName':'Hero','sourceVariant':'source','installedFile':self.evidence(catalog/'hero.png',self.repo),'catalogContents':self.evidence(catalog/'Contents.json',self.repo),'runtimeEvidence':self.evidence(self.store.root/'asset-runtime.json')}}}
        self.write('resource-bindings.json',self.bindings)
        self.render={'viewportPoints':[10,10],'renderedNodes':{}}
        for n in self.blueprint['screens']['SCR-ONE']['nodes']:
            if n['systemChrome'] or not ('copy' in n or 'assetId' in n or n['appearance']):continue
            item=copy.deepcopy(n)
            if 'fontId' in n:item.update({'postScriptName':'FixtureSerif-Regular','fallbackUsed':False})
            if 'assetId' in n:item['assetName']='Hero'
            self.render['renderedNodes'][n['id']]=item
    def tearDown(self):self.store.close();self.temp.cleanup()
    def write(self,name,data):(self.store.root/name).write_text(json.dumps(data))
    def evidence(self,path,base=None):return {'path':str(path.relative_to(base or self.store.root)),'sha256':digest(path)}
    def audit(self):return rendered_nodes(self.blueprint['screens']['SCR-ONE'],self.render,self.bindings,'observed')
    def test_blueprint_preserves_copy_geometry_and_fonts(self):
        result,fonts,assets=validate_blueprint(self.store)
        self.assertEqual(result['screens']['SCR-ONE']['nodes'][1]['frame'],{'x':1,'y':2,'w':8,'h':4});self.assertIn(self.fid,fonts);self.assertIn(self.aid,assets)
    def test_missing_descendant_rejected(self):
        self.blueprint['screens']['SCR-ONE']['nodes'].pop();self.write('design-blueprint.json',self.blueprint)
        with self.assertRaisesRegex(ValueError,'descendants'):validate_blueprint(self.store)
    def test_changed_source_copy_rejected(self):
        self.blueprint['screens']['SCR-ONE']['nodes'][1]['copy']='Invented copy';self.write('design-blueprint.json',self.blueprint)
        with self.assertRaisesRegex(ValueError,'copy/font'):validate_blueprint(self.store)
    def test_blueprint_reparenting_rejected(self):
        self.blueprint['screens']['SCR-ONE']['nodes'][1]['parentId']=None
        self.write('design-blueprint.json',self.blueprint)
        with self.assertRaisesRegex(ValueError,'raw geometry/style'):validate_blueprint(self.store)
    def test_blueprint_asset_path_substitution_rejected(self):
        old=self.blueprint['assets'][self.aid]['variants']['source']
        alternate=self.store.root/'design-evidence/assets/alternate.png';shutil.copyfile(self.store.root/old['path'],alternate)
        old['path']='design-evidence/assets/alternate.png';self.write('design-blueprint.json',self.blueprint)
        with self.assertRaisesRegex(ValueError,'asset source path'):validate_blueprint(self.store)
    def test_real_font_metadata_and_assets_pass_binding(self):resource_bindings(self.store)
    def test_font_fallback_rejected(self):
        self.bindings['fonts'][self.fid]['fallbackUsed']=True;self.write('resource-bindings.json',self.bindings)
        with self.assertRaisesRegex(ValueError,'fallback'):resource_bindings(self.store)
    def test_fake_font_name_rejected(self):
        self.bindings['fonts'][self.fid]['postScriptName']='Georgia-Bold';self.write('resource-bindings.json',self.bindings)
        with self.assertRaisesRegex(ValueError,'metadata'):resource_bindings(self.store)
    def test_asset_catalog_wrong_file_rejected(self):
        catalog=self.repo/'Assets.xcassets/Hero.imageset/Contents.json';catalog.write_text(json.dumps({'images':[{'filename':'wrong.png'}]}));self.bindings['assets'][self.aid]['catalogContents']=self.evidence(catalog,self.repo);self.write('resource-bindings.json',self.bindings)
        with self.assertRaisesRegex(ValueError,'does not reference'):resource_bindings(self.store)
    def test_rendered_properties_pass(self):self.assertTrue(self.audit())
    def test_changed_copy_rejected_even_without_pixel_score(self):
        self.render['renderedNodes']['1:2']['copy']='Organically grown produce'
        with self.assertRaisesRegex(ValueError,'copy differs'):self.audit()
    def test_small_hero_rejected(self):
        self.render['renderedNodes']['1:3']['frame']['w']=2
        with self.assertRaisesRegex(ValueError,'geometry'):self.audit()
    def test_wrong_font_weight_rejected(self):
        self.render['renderedNodes']['1:2']['typography']['weight']=700
        with self.assertRaisesRegex(ValueError,'font differs'):self.audit()
    def test_reversed_color_rejected(self):
        self.render['renderedNodes']['1:2']['appearance']['color']['hex']='#315d3d'
        with self.assertRaisesRegex(ValueError,'color/fill'):self.audit()
    def test_color_hex_case_is_equivalent(self):
        self.render['renderedNodes']['1:2']['appearance']['color']['hex']='#FAF8F1';self.assertTrue(self.audit())
    def test_nan_geometry_rejected(self):
        self.render['renderedNodes']['1:3']['frame']['w']=float('nan')
        with self.assertRaisesRegex(ValueError,'geometry'):self.audit()
    def test_missing_rendered_node_rejected(self):
        self.render['renderedNodes'].pop('1:3')
        with self.assertRaisesRegex(ValueError,'coverage'):self.audit()

    def visual_fixture(self):
        profile={'appType':'mobile','mobileStrategy':'native-ios','frontendStack':'SwiftUI','backendStack':'NestJS','database':'PostgreSQL','repository':str(self.repo),'jiraProject':'APP','deploymentTarget':'staging','architecture':'MVVM','decisionSource':'test fixture','languages':['en'],'themeModes':['light']}
        self.write('project-profile.json',profile);self.write('stack-decision.json',{'selected':{k:profile[k] for k in ('frontendStack','backendStack','database','architecture')},'rationale':'fixture','alternatives':'fixture','userDecisionSource':'fixture'})
        self.write('setup-report.json',{k:{'status':'passed','checkedAt':'2026-10-07','tool':'test fixture','evidence':'test fixture, not live evidence'} for k in ('interpreter','repository','design-input','jira','github','xcode')})
        self.write('implementation.json',{'kind':'implementation','entries':[]});implementation=digest(self.store.root/'implementation.json')
        reference=self.blueprint['screens']['SCR-ONE']['reference'];actual=self.store.root/'actual.png';image=Image.new('RGB',(10,10),'white');image.putpixel((0,0),(0,0,0));image.save(actual)
        diff=self.store.root/'diff.png';metrics=compare(self.store.root/reference['path'],actual,0,0.02,diff)
        self.write('capture.json',{'platform':'Darwin','tool':'synthetic unit fixture','command':'fixture only; no simulator executed','bundleId':'fixture.app','implementationDigest':implementation,'actualSha256':digest(actual)})
        self.write('hierarchy.json',{'fixture':'not real app execution'})
        self.write('screen-specifications.json',{'SCR-ONE':{'components':[{'id':'COMP-ONE'}]}})
        self.write('visual-criteria.json',{'SCR-ONE|light|en':{'channelTolerance':0,'maxMismatchFraction':0.02}})
        self.write('visual-report.json',{'entries':[{'screenId':'SCR-ONE','theme':'light','language':'en','referenceKind':'observed','reference':reference,'actual':self.evidence(actual),'diff':self.evidence(diff),'captureEvidence':self.evidence(self.store.root/'capture.json'),'metrics':metrics,'status':'passed','unresolvedDifferences':[],'reviewer':'unit fixture','device':'fixture','viewport':'10x10','referenceDimensions':[10,10],'actualDimensions':[10,10]}]})
        record={**self.render,'screenId':'SCR-ONE','theme':'light','language':'en','hierarchyEvidence':self.evidence(self.store.root/'hierarchy.json'),'components':{'COMP-ONE':{k:{'status':'passed','evidence':'synthetic test assertion'} for k in CHECKS}},'reviewer':'unit fixture','unresolvedDifferences':[]}
        self.write('render-audit.json',{'implementationDigest':implementation,'entries':[record]})

    def test_complete_synthetic_contract_passes(self):
        self.visual_fixture();self.assertTrue(visual_acceptance(self.store))

    def test_density_gate_requires_matching_capture_and_runtime_viewport(self):
        self.visual_fixture()
        actual=self.store.root/'actual.png';Image.new('RGB',(30,30),'white').save(actual)
        report=json.loads((self.store.root/'visual-report.json').read_text());entry=report['entries'][0]
        entry['density']={'viewportPoints':[10,10],'referenceScale':1,'actualScale':3}
        entry['actual']=self.evidence(actual);entry['actualDimensions']=[30,30]
        entry['metrics']=compare_scaled(self.store.root/entry['reference']['path'],actual,0,.02,[10,10],1,3,self.store.root/'diff.png')
        entry['diff']=self.evidence(self.store.root/'diff.png')
        capture=json.loads((self.store.root/'capture.json').read_text())
        capture.update(actualSha256=digest(actual),viewportPoints=[10,10],actualScale=3)
        self.write('capture.json',capture);entry['captureEvidence']=self.evidence(self.store.root/'capture.json')
        self.write('visual-report.json',report);self.assertTrue(visual_acceptance(self.store))
        capture['actualScale']=2;self.write('capture.json',capture)
        entry['captureEvidence']=self.evidence(self.store.root/'capture.json');self.write('visual-report.json',report)
        with self.assertRaisesRegex(ValueError,'viewport/scale'):visual_acceptance(self.store)

    def test_copied_reference_path_rejected(self):
        self.visual_fixture();report=json.loads((self.store.root/'visual-report.json').read_text());report['entries'][0]['actual']=report['entries'][0]['reference'];self.write('visual-report.json',report)
        with self.assertRaisesRegex(ValueError,'substitute'):visual_acceptance(self.store)

    def test_nourish_reference_copied_to_different_actual_path_rejected(self):
        self.visual_fixture();report=json.loads((self.store.root/'visual-report.json').read_text());entry=report['entries'][0]
        actual=self.store.root/entry['actual']['path'];shutil.copyfile(self.store.root/entry['reference']['path'],actual)
        entry['actual']=self.evidence(actual);self.write('visual-report.json',report)
        with self.assertRaisesRegex(ValueError,'substitute'):visual_acceptance(self.store)

    def test_stale_implementation_render_audit_rejected(self):
        self.visual_fixture();self.write('implementation.json',{'changed':True})
        with self.assertRaisesRegex(ValueError,'implementation manifest'):visual_acceptance(self.store)

    def test_incomplete_component_audit_rejected(self):
        self.visual_fixture();report=json.loads((self.store.root/'render-audit.json').read_text());report['entries'][0]['components']['COMP-ONE'].pop('typography');self.write('render-audit.json',report)
        with self.assertRaisesRegex(ValueError,'fidelity checks'):visual_acceptance(self.store)

    def test_arbitrary_reference_rejected(self):
        self.visual_fixture();image=self.store.root/'invented-ref.png';Image.new('RGB',(10,10),'green').save(image);report=json.loads((self.store.root/'visual-report.json').read_text());report['entries'][0]['reference']=self.evidence(image);self.write('visual-report.json',report)
        with self.assertRaisesRegex(ValueError,'approved blueprint'):visual_acceptance(self.store)

    def test_real_user_bad_screenshot_cannot_pass_pixel_comparison(self):
        fixture=Path(__file__).resolve().parents[1]/'evaluations/render-regressions/welcome-mismatch'
        with self.assertRaisesRegex(ValueError,'sizes differ'):compare(fixture/'reference.png',fixture/'actual.png',0,0.02)
