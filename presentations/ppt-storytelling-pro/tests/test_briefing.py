"""Verify short-plan authoring and actual data marks with stdlib alone."""
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json
import runpy
import sys
from tempfile import TemporaryDirectory
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from audit_pptx import inspect_deck
from validate_plan import validate

directory=ROOT/'examples/seats'
brief=runpy.run_path(str(directory/'author.py'))['brief']
b=brief()
plan=b.plan()
assert plan==json.loads((directory/'plan.json').read_text(encoding='utf-8'))
assert validate(plan)['route_seconds']=={'brief':55}
assert not inspect_deck(directory/'seats.pptx',True,plan=plan)['issues']
with ZipFile(directory/'seats.pptx') as z:
    s=ET.fromstring(z.read('ppt/slides/slide1.xml'))
    group=s.find('.//{*}grpSp')
    assert group.find('.//{*}cNvPr').get('name')=='evidence-empty'
    assert Counter(n.get('prst') for n in group.findall('.//{*}prstGeom'))=={'rect':18,'ellipse':102}
    assert len({(x.get('x'),x.get('y')) for x in group.findall('./{*}sp/{*}spPr/{*}xfrm/{*}off')})==120
    assert all('ppt/media/' not in f for f in z.namelist())
    assert '85%' in ''.join(s.itertext())
with TemporaryDirectory() as d:
    f=Path(d)/'plan.json'
    b.save(f)
    try:
        b.save(f)
    except FileExistsError:
        pass
    else:
        raise AssertionError('Would overwrite a plan')
for k,v in [('limit',50),('reserve',0),('slides',[])]:
    b=brief()
    setattr(b,k,v)
    try:
        b.plan()
    except ValueError:
        continue
    raise AssertionError(k)
print('PASS Short v5 authoring, deck, 120 seat marks, budget, reserve, empty input and overwrite protection')

import copy
wrong=copy.deepcopy(plan)
wrong['instances'][0]['shape']='message'
assert 'EVIDENCE_IS_TITLE' in {x['code'] for x in inspect_deck(directory/'seats.pptx',True,plan=wrong)['issues']}
for mutation in ('hidden','duplicate'):
    with TemporaryDirectory() as tmp:
        target=Path(tmp)/'test.pptx'
        with ZipFile(directory/'seats.pptx') as src, ZipFile(target,'w') as dst:
            for part in src.namelist():
                data=src.read(part)
                if part=='ppt/slides/slide1.xml':
                    if mutation=='hidden':
                        data=data.replace(b'name="evidence-empty"',b'name="evidence-empty" hidden="1"',1)
                    else:
                        data=data.replace(b'name="guide"',b'name="evidence-empty"',1)
                dst.writestr(part,data)
        codes={x['code'] for x in inspect_deck(target,True,plan=plan)['issues']}
        assert {'hidden':'HIDDEN_EVIDENCE','duplicate':'AMBIGUOUS_EVIDENCE_BINDING'}[mutation] in codes,codes
print('PASS Renamed title, hidden evidence and duplicated object labels flagged')


from audit_pptx import stable_footers
def numbered(n, prefix="Brief", y=930, hidden=0):
    return ET.fromstring(f'<sld><cSld><spTree><sp><nvSpPr><cNvPr name="page" hidden="{hidden}"/></nvSpPr>'
       f'<spPr><xfrm><off x="10" y="{y}"/></xfrm></spPr><txBody><p><r><t>{prefix}     {n} / 2</t></r></p></txBody></sp></spTree></cSld></sld>')
for label in ('Brief','館長決策簡報'):
    series=[numbered(k,label) for k in (1,2)]
    assert stable_footers(series,1000,None)=={1:[1,2],2:[2,2]}
    assert stable_footers(series,1000,{label:2})=={}
    assert not stable_footers([numbered(k,label,500) for k in (1,2)],1000,None)
assert not stable_footers([numbered(1),numbered(2,'Other')],1000,None)
assert not stable_footers([numbered(1),numbered(2,hidden=1)],1000,None)
assert not stable_footers([numbered(1)],1000,None)
assert stable_footers([numbered(2),numbered(1)],1000,None)[1]==[2,2]
print('PASS Labelled slide footers, body ratios, logical steps, hidden objects, mixed prefixes and page order')
