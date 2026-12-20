from pathlib import Path
import json,runpy,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
render=runpy.run_path(str(root/'scripts/render.py'))['render']
for f in (root/'examples').glob('*.json'):
    data=json.loads(f.read_text(encoding='utf-8-sig'))
    svg=render(data)
    ET.fromstring(svg)
    assert svg==f.with_suffix('.svg').read_text(encoding='utf8')
    assert svg.count('marker-end=')==len(data['edges'])+int('feedback' in data)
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
