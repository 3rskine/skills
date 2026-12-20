"""Run the same general v5 validators used for every deck."""
import json, sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'scripts'))
from validate_plan import validate
from audit_pptx import inspect_deck
p=json.loads((D/'plan.json').read_text());r=validate(p);print(json.dumps(r,indent=2));assert r['structural_status']=='PASS'
a=inspect_deck(D/'Fieldwork_Multi_Depth_Proposal.pptx',True,plan=p);print(json.dumps({'physical_count':a['physical_count'],'zooms':a['zooms'],'issues':a['issues']},indent=2));assert not [x for x in a['issues'] if x['level']=='error']
