"""Compare editable routes in two languages. Works on template JSON or marked SVGs.

A marked SVG stores data-node="id" on each visible node and
data-flow="source sink payload condition" on each directed connector.
This verifies declarations, not pixel geometry or translation accuracy.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

TOKEN=re.compile(r'[a-z0-9][a-z0-9_.:+-]*')
ID='data-node'
FLOW='data-flow'


def check(test, error):
    if not test:
        raise ValueError(error)


def svg(root):
    check(root.tag.rsplit('}',1)[-1]=='svg','Expected SVG')
    nodes=set()
    edges=[]
    def visit(item, bound=False):
        tag=item.tag.rsplit('}',1)[-1]
        style=re.sub(r'\s+','',item.get('style','').lower())
        if (tag in ('defs','symbol','clipPath','marker','metadata','title','desc')
                or item.get('display')=='none' or item.get('visibility')=='hidden'
                or item.get('opacity')=='0' or 'display:none' in style or 'visibility:hidden' in style):
            return
        if ID in item.attrib:
            name=item.get(ID)
            check(TOKEN.fullmatch(name) and name not in nodes,'Invalid or repeated node '+name)
            check(tag in ('text','g','rect','use','image','path','circle','ellipse','polygon'),
                  'A node must identify the corresponding graphic or label')
            nodes.add(name)
        if FLOW in item.attrib:
            fields=item.get(FLOW).split()
            check(not bound and len(fields)==4 and all(TOKEN.fullmatch(t) for t in fields),
                  'Use source destination payload condition on one connector: '+str(fields))
            check(tag in ('line','polyline','path','g') and (
                tag!='g' or any(s.tag.rsplit('}',1)[-1] in ('path','line','polyline') for s in item.iter())),
                'Attach data-flow to the actual line or connector group')
            edges.append(tuple(fields))
            bound=True
        if any('marker-'+k in item.attrib or 'marker-'+k+':' in style for k in ('start','end')):
            check(bound,'Unmarked arrow. Declare the route on the connector or its immediate group.')
        for child in item:
            visit(child,bound)
    visit(root)
    check(nodes and edges,'Mark visible nodes and connectors before checking custom SVGs')
    check({v for edge in edges for v in edge[:2]}==nodes,'Check dangling nodes or unknown destinations')
    check(len(set(edges))==len(edges),'Repeated relation. Check missing distinction or duplicated connector.')
    return sorted(edges)


def template(spec):
    if spec.get('profile')=='decision':
        return dict(entry=spec['entry'][0],finish=spec['finish'][0],
                    choices=[(bool(branch['when']),[n[0] for n in branch['steps']]) for branch in spec['choices']])
    labels=spec.get('labels',['']*len(spec['edges']))
    check(len(labels)==len(spec['edges']),'Each label corresponds to one edge')
    return dict(nodes=sorted((row[0],row[1]) for column in spec['columns'] for row in column),
                edges=sorted((a,b,bool(label)) for (a,b),label in zip(spec['edges'],labels)),
                return_path=spec.get('feedback',[])[:2],values=sorted(spec.get('values',[])))


def load(path):
    raw=path.read_bytes()
    if path.suffix.lower()=='.json':
        return template(json.loads(raw))
    if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
        raise ValueError('Use self-contained SVGs without a DTD')
    return svg(ET.fromstring(raw))


def rename(edges,maps):
    """Align independently chosen names using a bijection, never rewrite the arrows."""
    check(isinstance(maps,dict) and isinstance(edges,list),'Aliases are for marked SVGs')
    roles=('nodes','nodes','payloads','conditions')
    check(set(maps)<=set(roles),'Unknown alias set')
    types={r:set() for r in roles}
    for edge in edges:
        for role,k in zip(roles,edge):
            types[role].add(k)
    for group,changes in maps.items():
        check(isinstance(changes,dict) and set(changes)<=types[group],'Unknown alias in '+group)
        check(all(isinstance(v,str) and TOKEN.fullmatch(v) for v in changes.values()),'Invalid alias')
        targets={changes.get(x,x) for x in types[group]}
        check(len(targets)==len(types[group]),'Do not merge roles or conditions')
        if group=='conditions':
            for k,v in changes.items():
                check(re.findall(r'\d+(?:\.\d+)?',k)==re.findall(r'\d+(?:\.\d+)?',v),
                      'A condition changed its threshold')
                for word in ('le','lt','ge','gt','eq','ms','s','min','h','day'):
                    check((word in re.split('[.:_-]',k))==(word in re.split('[.:_-]',v)),
                          'Preserve comparators and units')
    return sorted(tuple(maps.get(r,{}).get(k,k) for r,k in zip(roles,e)) for e in edges)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first',type=Path)
    parser.add_argument('second',nargs='?',type=Path)
    parser.add_argument('--aliases',type=Path,help='Map the second marked SVG vocabulary to the first')
    a=parser.parse_args()
    try:
        first=load(a.first)
        print(json.dumps(first,ensure_ascii=False))
        if a.aliases and not a.second:
            parser.error('Aliases require a second SVG')
        if a.second:
            second=load(a.second)
            if a.aliases:
                second=rename(second,json.loads(a.aliases.read_bytes()))
            if first!=second:
                if isinstance(first,list) and isinstance(second,list):
                    print(json.dumps({'first_only':sorted((Counter(first)-Counter(second)).elements()),
                                      'second_only':sorted((Counter(second)-Counter(first)).elements())}))
                raise ValueError('Route mismatch. Check source, destination, payload and guard against the brief.')
        print('Declarations checked. Trace actual arrowheads, label meanings, units and boundaries in each rendering.')
    except (OSError,ET.ParseError,TypeError,KeyError,ValueError,IndexError) as exc:
        parser.error(str(exc))


if __name__=='__main__':
    main()
