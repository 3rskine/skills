from pathlib import Path
import json,runpy,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
render=runpy.run_path(str(root/'scripts/render.py'))['render']
for f in (root/'examples').rglob('*.json'):
    data=json.loads(f.read_text(encoding='utf-8-sig'))
    svg=render(data)
    ET.fromstring(svg)
    assert svg==f.with_suffix('.svg').read_text(encoding='utf8')
    # A labelled junction has one arrowhead at its destination, even for many inputs.
    expected=len(data.get('edges',[]))
    if data.get('profile')=='decision':
        expected=1+sum(len(c['steps']) for c in data['choices'])
        visible=[x.text for x in ET.fromstring(svg).findall('{*}text')]
        assert all(c['when'] in visible for c in data['choices'])
        assert all(name in visible for c in data['choices'] for _,name in c['steps'])
    if data.get('profile')=='trace':
        expected=len({b for a,b in data['edges']})
        assert ET.fromstring(svg).find('{*}desc').text==data['description']
        visible=[x.text for x in ET.fromstring(svg).findall('{*}text')]
        assert all(not label or label in visible for label in data['labels'])
    assert svg.count('marker-end=')==expected+int('feedback' in data)
    print(f.stem,'OK')
a=['a','user','A','']
b=['b','user','B','']
c=['c','user','C','']
d=['d','user','D','']
for spec in [
    dict(columns=[[a],[a]],edges=[]),
    dict(columns=[[a,b],[c,d]],edges=[['a','d'],['b','c']]),
    dict(columns=[[a],[b]],edges=[]),
    dict(columns=[[a],[b]],edges=[['a','b']],feedback=['a','b','bad']),
    dict(columns=[[a],[['b','user','X'*80,'']]],edges=[['a','b']]),
    dict(columns=[[a],[['b','../user','B','']]],edges=[['a','b']])
]:
    try:
        render(dict(title='Test',**spec))
    except ValueError:
        continue
    raise AssertionError(spec)
print('6 invalid fixtures rejected')
from copy import deepcopy
sample=json.loads((root/'examples/coast/flow.json').read_text(encoding='utf8'))
for patch in [
    {'labels':['one']},
    {'labels':['x'*32]*5},
    {'accent':['absent']},
    {'theme':'unknown'},
    {'description':''},
    {'edges':sample['edges'][:-1]+[['station','store']]},
    {'feedback':['live','station','check']},
    {'values':['station']},
    {'columns':[[['x','user','too long'*10,'']]]+sample['columns'][1:]},
]:
    try:
        render({**sample,**patch})
    except ValueError:
        continue
    raise AssertionError(patch)
sample['title']='A & B < C'
assert ET.fromstring(render(sample)).find('{*}title').text==sample['title']
long=deepcopy(sample)
long['columns'][0][0][-1]='甲'*9
try:
    render(long)
except ValueError as e:
    assert 'Shorten' in str(e)
else:
    raise AssertionError('caption must clear the rail')
print('10 labelled-layout errors rejected and XML escaping preserved')

decision=json.loads((root/'examples/library.json').read_text(encoding='utf8'))
for patch in [{'choices':decision['choices'][:1]},{'choices':decision['choices'][:1]*2},
              {'feedback':['end','start','lost']},{'entry':['book','x'*40,'']}]:
    try:
        render({**decision,**patch})
    except ValueError:
        continue
    raise AssertionError(patch)
for file in (root/'assets'/'tabler').glob('*.svg'):
    probe=dict(title='Test',columns=[[['x',file.stem,'Test','']],[b]],edges=[['x','b']])
    ET.fromstring(render(probe))
    ET.fromstring(render(dict(probe,profile='trace',description='test')))
print('4 decision errors rejected. All bundled icon outlines parse in both layout engines.')
