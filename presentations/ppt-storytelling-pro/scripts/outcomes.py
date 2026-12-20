"""Check a fixed population and inspect native category bars for goal-line collisions.

The arithmetic applies to unweighted, integer counts with a minimum target.
Shape warnings are leads for a visual review. No OCR, SmartArt or chart axes.
"""
import argparse
from decimal import Decimal
from fractions import Fraction
import json
from math import ceil
from pathlib import Path
import re

UNIT = 12700  # DrawingML units per point
GOAL = re.compile(r'目標|門檻|達標|基準|\b(?:target|goal|threshold|quota)\b',re.I)


def cohort(total, met, ineligible, unresolved, target_pct, *, window=None):
    counts=(total,met,ineligible,unresolved)
    if any(type(n)!=int or n<0 for n in counts) or not total or sum(counts[1:])!=total:
        raise ValueError('Partition the fixed total into met, known misses and unresolved cases.')
    if isinstance(target_pct,bool) or not re.fullmatch(r'\d{1,3}(?:\.\d{1,9})?',str(target_pct)):
        raise ValueError('Supply the minimum percentage as a decimal from 0 to 100.')
    goal=Fraction(str(target_pct))
    if goal>100:
        raise ValueError('Minimum percentage exceeds 100.')
    if window is not None and (not isinstance(window,dict) or set(window)!={'value','unit','inclusive'}
                               or type(window['value']) not in (int,float) or
                               not 0<window['value']<float('inf') or
                               window['unit'] not in ('s','min','h','day','week','month','year')
                               or type(window['inclusive'])!=bool):
        raise ValueError('Define the verified time window with value, unit and inclusive.')
    required=ceil(total*goal/100)
    gap=max(0,required-met)
    current=Fraction(met*100,total)
    return dict(total=total,met=met,ineligible=ineligible,unresolved=unresolved,
                target_pct=format(Decimal(str(target_pct)).normalize(),'f'),window=window,
                required=required,minimum_additional=gap,upper_bound=met+unresolved,
                within_upper_bound=gap<=unresolved,actual_pct=round(float(current),6),
                gap_pp=round(float(max(0,goal-current)),6))


def check(basis):
    if not isinstance(basis,dict):
        raise ValueError('Expected a cohort record')
    expected=cohort(*(basis[k] for k in ('total','met','ineligible','unresolved','target_pct')),
                    window=basis.get('window'))
    if any(k not in basis or type(basis[k])!=type(v) or basis[k]!=v for k,v in expected.items()):
        raise ValueError('The cohort or a derived result changed. Recalculate all fields.')
    return expected


def boxes(parent, scale=(1,1,0,0)):
    """Use slide coordinates, including nested translated and resized groups."""
    sx,sy,ox,oy=scale
    for shape in parent:
        kind=shape.tag.rsplit('}',1)[-1]
        if kind not in ('sp','cxnSp','grpSp'):
            continue
        nv=shape.find('./*/{*}cNvPr')
        if nv is None or nv.get('hidden') in ('1','true'):
            continue
        tf=shape.find('./*/{*}xfrm')
        if tf is None or int(tf.get('rot','0'))%21600000 or any(tf.get(k) in ('1','true') for k in ('flipH','flipV')) and kind=='grpSp':
            continue
        off,ext=tf.find('{*}off'),tf.find('{*}ext')
        if off is None or ext is None:
            continue
        x=ox+sx*int(off.get('x','0'))
        y=oy+sy*int(off.get('y','0'))
        w=sx*int(ext.get('cx','0'))
        h=sy*int(ext.get('cy','0'))
        if kind=='grpSp':
            coff,cext=tf.find('{*}chOff'),tf.find('{*}chExt')
            if coff is None or cext is None:
                continue
            dx,dy=int(cext.get('cx','0')),int(cext.get('cy','0'))
            if dx and dy:
                yield from boxes(shape,(w/dx,h/dy,x-int(coff.get('x','0'))*w/dx,y-int(coff.get('y','0'))*h/dy))
            continue
        geom=shape.find('./{*}spPr/{*}prstGeom')
        txt=' '.join(e.text or '' for e in shape.findall('.//{*}t')).strip()
        fill=shape.find('./{*}spPr/{*}noFill') is None
        yield (nv.get('name',''),txt,x/UNIT,y/UNIT,w/UNIT,h/UNIT,
               geom.get('prst') if geom is not None else '',fill,kind)


def crossings(slide):
    tree=slide.find('./{*}cSld/{*}spTree')
    if tree is None:
        return []
    marks=list(boxes(tree))
    tags=[s for s in marks if GOAL.search(s[1]) and len(s[1])<=42]
    if not tags:
        return []
    out=[]
    for vertical in (True,False):
        def axes(mark):
            x,y,w,h=mark[2:6]
            return (x,y,w,h) if vertical else (y,x,h,w)
        bars=[s for s in marks if s[6] in ('rect','roundRect') and s[7] and min(s[4:6])>=5]
        for tick in marks:
            a,b,thin,long=axes(tick)
            if thin>4 or long<5 or (tick[8]!='cxnSp' and not (tick[6] in ('rect','line') and not tick[1])):
                continue
            pos=a+thin/2
            if not any((u-5<=pos<=u+t+5 and b-23<=v+q and v<=b+long+23)
                       for u,v,t,q in map(axes,tags)):
                continue
            for bar in bars:
                x,y,w,h=axes(bar)
                if not (x+1<pos<x+w-1 and b+long>y and b<y+h):
                    continue
                nearby=[s for s in bars if s is not bar and abs(axes(s)[1]-y)<=1 and abs(axes(s)[3]-h)<=1]
                if any(min(abs(px+pw-x),abs(x+w-px))<=2 for px,py,pw,ph in map(axes,nearby)):
                    out.append({'marker':tick[0],'segment':bar[0],
                                'check':'A goal tick enters a category. Move the target to a separate comparison or verify a genuinely ordered scale.'})
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('plans',nargs='+',type=Path,help='One v5 plan or matched editions')
    args=ap.parse_args()
    try:
        records=[check(json.loads(f.read_text(encoding='utf-8-sig'))['cohort']) for f in args.plans]
        if any(rec!=records[0] for rec in records[1:]):
            raise ValueError('Different cohort, window or goal across editions')
        print(json.dumps(records[0],indent=2))
        print('Compare the visible marks, recommendations and notes separately.')
    except (ValueError,KeyError,TypeError,OSError) as exc:
        ap.error(str(exc))


if __name__=='__main__':
    main()
