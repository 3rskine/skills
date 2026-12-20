"""Regression tests for fixed-denominator arithmetic and actual native shape geometry."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from outcomes import cohort,check,crossings,UNIT
from validate_plan import validate
import json


def rejects(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('Invalid comparison accepted')


window={'value':9,'unit':'h','inclusive':True}
record=cohort(11,6,3,2,'70',window=window)
assert record['required']==8 and record['minimum_additional']==2 and record['upper_bound']==8
assert record['within_upper_bound'] and check(record)==record
assert not cohort(11,6,4,1,70)['within_upper_bound']
assert cohort(200,93,80,27,46.5)['minimum_additional']==0
assert cohort(11,11,0,0,100)['gap_pp']==0
assert cohort(300,0,0,300,'33.333334')['required']==101
for args in [(0,0,0,0,55),(10,3,7,2,90),(7,7,0,0,101),(2,True,1,0,10),(1,0,-2,3,95)]:
    rejects(lambda:cohort(*args))
rejects(lambda:check(dict(record,unresolved=4)))
rejects(lambda:check(dict(record,window=dict(window,inclusive='yes'))))
plan=json.loads((root/'examples/lesson/plan.json').read_bytes())
assert not validate(dict(plan,cohort=record))['issues']
assert 'COHORT' in {it['code'] for it in validate(dict(plan,cohort=dict(record,minimum_additional=1)))['issues']}


def fixture(x,label,depth=0,vertical=True,tick_y=55):
    def xy(a,b):
        return (a*UNIT,b*UNIT) if vertical else (b*UNIT,a*UNIT)
    def shape(name,a,b,w,h,tag='sp',kind='rect',txt=''):
        ax,ay=xy(a,b)
        dx,dy=xy(w,h)
        return f'''<p:{tag}><p:nv><p:cNvPr name="{name}"/></p:nv><p:spPr>
        <a:xfrm><a:off x="{ax}" y="{ay}"/><a:ext cx="{dx}" cy="{dy}"/></a:xfrm>
        <a:prstGeom prst="{kind}"/></p:spPr><p:t>{txt}</p:t></p:{tag}>'''
    art=shape('passed',10,60,95,20)+shape('lost',105,60,32,20)+shape('pending',137,60,15,20)
    tick=shape('tick',x,tick_y,0,9,'cxnSp','line')+shape('caption',x-20,tick_y-13,40,12,txt=label)
    for j in range(depth):
        art=f'''<p:grpSp><p:nv><p:cNvPr name="group"/></p:nv><p:grpSpPr><a:xfrm>
        <a:off x="{5*UNIT}" y="{5*UNIT}"/><a:ext cx="{2*UNIT}" cy="{2*UNIT}"/>
        <a:chOff x="0" y="0"/><a:chExt cx="{UNIT}" cy="{UNIT}"/>
        </a:xfrm></p:grpSpPr>{art}{tick}</p:grpSp>'''
        tick=''
    return ET.fromstring(f'<p:sld xmlns:p="p" xmlns:a="a"><p:cSld><p:spTree>{art}{tick}</p:spTree></p:cSld></p:sld>')


for lang in ('目標 70%','Target 70%'):
    for vertical in (True,False):
        for depth in (0,1,2):
            assert crossings(fixture(112,lang,depth,vertical))[0]['segment']=='lost'
            assert not crossings(fixture(105,lang,depth,vertical))
            assert not crossings(fixture(112,lang,depth,vertical,tick_y=14))
            assert not crossings(fixture(112,'sample',depth,vertical))
print('PASS integer ceilings, unresolved ceiling, invalid plans and bilingual category tick geometry')
