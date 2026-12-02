"""Synthetic exporter evidence for testing contracts; never a live app result."""
import json
from pathlib import Path
from PIL import Image
from build_design_blueprint import build


def blueprint_fixture(run, import_root):
    run=Path(run);import_root=Path(import_root)
    evidence=import_root/'evidence';(evidence/'views').mkdir(parents=True,exist_ok=True);(evidence/'assets').mkdir(exist_ok=True)
    model={'screens':[{'id':'SCR-ONE','figmaNodeId':'1:1','name':'Welcome'}]}
    tree={'id':'1:1','name':'Welcome','type':'FRAME','box':{'x':-5,'y':10,'w':10,'h':10},'fills':[{'hex':'#ffffff','opacity':1}], 'children':[
        {'id':'1:2','name':'Headline','type':'TEXT','box':{'x':-4,'y':12,'w':8,'h':4},'text':'Exact copy', 'font':{'family':'Fixture Serif','style':'Regular','weight':400,'size':14,'lineHeight':16,'letterSpacing':0,'align':'LEFT'},'color':{'hex':'#faf8f1','opacity':1}},
        {'id':'1:3','name':'Hero','type':'RECTANGLE','box':{'x':-5,'y':10,'w':10,'h':10},'asset':'assets/hero.png'}]}
    (import_root/'design-model.json').write_text(json.dumps(model));(evidence/'views/1-1.json').write_text(json.dumps({'nodeId':'1:1','tree':tree}))
    Image.new('RGB',(10,10),'white').save(evidence/'views/1-1.png');Image.new('RGB',(10,10),'green').save(evidence/'assets/hero.png')
    return build(import_root,run/'design-blueprint.json')
