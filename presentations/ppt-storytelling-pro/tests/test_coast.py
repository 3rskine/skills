"""Check the actual data marks in the synthetic briefing. No Python Office packages needed."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from audit_pptx import inspect_deck

fixture = ROOT/'examples/coast'
plan = json.loads((fixture/'plan.json').read_text(encoding='utf-8'))
deck = fixture/'coast.pptx'
report = inspect_deck(deck, True, plan=plan)
assert not report['issues'], report['issues']
with ZipFile(deck) as z:
    slides = [ET.fromstring(z.read('ppt/slides/slide%d.xml' % i)) for i in range(1,5)]
    notes = [ET.fromstring(z.read('ppt/notesSlides/notesSlide%d.xml' % i)) for i in range(1,5)]
    assert not any(n.startswith('ppt/media/') for n in z.namelist())
    assert not any(b'TargetMode="External"' in z.read(n) for n in z.namelist() if n.endswith('.rels'))


def shapes(s):
    result = {}
    for obj in s.findall('.//{*}sp'):
        name = obj.find('./{*}nvSpPr/{*}cNvPr').get('name')
        assert name not in result, name
        result[name] = obj
    return result


def label(obj):
    return ''.join(x.text or '' for x in obj.findall('.//{*}t'))


def dim(o, axis):
    key = 'off' if axis in ('x','y') else 'ext'
    return int(o.find('./{*}spPr/{*}xfrm/{*}'+key).get(axis))


def verify(pages):
    for i, (sheet,script) in enumerate(zip(pages, notes)):
        title = shapes(sheet)['title']
        assert title.find('./{*}nvSpPr/{*}nvPr/{*}ph').get('type') in ('title','ctrTitle')
        assert label(title)==plan['pages'][i]['title']
        visit = plan['routes'][0]['visits'][i]
        assert visit['say'] in label(script) and visit['cue'] in label(script)
    one,two,three,four = map(shapes,pages)
    total = sum(x[1] for x in plan['evidence'][2]['rows'])
    ok = sum(x[2] for x in plan['evidence'][2]['rows'])
    late = [x[1]-x[2] for x in plan['evidence'][2]['rows']]
    marks = [o for n,o in one.items() if n.startswith('observation-')]
    assert len(marks)==total and len({(dim(m,'x'),dim(m,'y')) for m in marks})==total
    assert Counter(m.find('.//{*}prstGeom').get('prst') for m in marks)=={'ellipse':ok,'rect':total-ok}
    assert label(one['evidence-coverage'])==f'{ok/total:.1%}'
    times = [dim(two['mark-'+str(i)],'x') for i in (0,2,7)]
    assert 5*(times[1]-times[0])==2*(times[2]-times[1])>0
    assert [label(two['time-'+str(i)]) for i in (0,2,7)]==['09:00','09:02','09:07']
    assert 'bar-0' not in three and [int(label(three[f'late-{i}'])) for i in range(3)]==late
    assert dim(three['bar-1'],'cx')*late[2]==dim(three['bar-2'],'cx')*late[1]>0
    assert label(three['fraction'])==f'{late[2]/sum(late):.0%}'
    minimum = (total*9+9)//10
    assert [int(label(four[k])) for k in ('term-0','term-1','evidence-action')]==[minimum,ok,minimum-ok]


verify(slides)
for i,name in [(0,'observation-1'),(1,'mark-2'),(2,'bar-2'),(3,'evidence-action')]:
    broken = deepcopy(slides)
    obj = shapes(broken[i])[name]
    if i==0:
        obj.find('.//{*}prstGeom').set('prst','rect')
    elif i==1:
        obj.find('.//{*}xfrm/{*}off').set('x','100')
    elif i==2:
        obj.find('.//{*}xfrm/{*}ext').set('cx','123456')
    else:
        obj.find('.//{*}t').text='42'
    try:
        verify(broken)
    except AssertionError:
        continue
    raise AssertionError(f'Undetected change in {name}')
print('PASS Coast fixture, marks, time axis, bars, target arithmetic, notes and four negative cases')
