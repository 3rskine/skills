"""Render small layered diagrams from trusted local Tabler assets. Python 3.9+."""
import argparse
import json
import re
import unicodedata
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INK, BLUE, TEAL, MUTED = "#15324A", "#2276AC", "#087D72", "#486476"


def units(s):
    return sum(1 if unicodedata.east_asian_width(c) in "WF" else .61 for c in s)


def render(spec):
    if spec.get('profile') in ('trace','decision'):
        from runpy import run_path
        return run_path(str(ROOT / "scripts" / "trace.py"))['render'](spec)
    if spec.get('profile', 'compact') != 'compact' or any(k in spec for k in ['labels','values','accent','heading','note','theme']):
        raise ValueError("Use profile trace for labelled connectors and value nodes")
    cols = spec["columns"]
    if not 2 <= len(cols) <= 6 or any(not 1 <= len(c) <= 4 for c in cols):
        raise ValueError("Use 2–6 columns of 1–4 nodes. Split larger diagrams.")
    width = 290 * len(cols) - 40
    height = max(map(len, cols)) * 156 + 44
    loop = spec.get('feedback')
    if loop:
        height += 116
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">',
           '<title>'+escape(spec['title'])+'</title>',
           '<rect width="100%" height="100%" fill="#F4F7F9"/>',
           '<defs><marker id="tip" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#486476"/></marker></defs>']
    pos = {}
    for i, col in enumerate(cols):
        for j, node in enumerate(col):
            uid = node[0]
            if uid in pos or not uid:
                raise ValueError("Duplicate or empty ID: "+uid)
            pos[uid] = (i, 125+i*290, (height-(116 if loop else 0))/2+(j-(len(col)-1)/2)*156)
    used = set()
    pad = {n[0]:max(56,units(n[2])*11+10,units(n[3])*8.5+10) for c in cols for n in c}
    for a, b in spec["edges"]:
        if a not in pos or b not in pos:
            raise ValueError("Missing edge endpoint")
        i, x, y = pos[a]
        k, X, Y = pos[b]
        if k != i+1 or (a,b) in used:
            raise ValueError("Use unique forward edges between adjacent columns")
        for u,v in used:
            if pos[u][0] != i or a == u or b == v:
                continue
            if max(min(y,Y),min(pos[u][2],pos[v][2])) <= min(max(y,Y),max(pos[u][2],pos[v][2])):
                raise ValueError("Ambiguous shared lane. Reorder nodes or route manually.")
        used.add((a,b))
        mid = (x+X)/2
        out.append(f'<path d="M{x+pad[a]} {y} H{mid} V{Y} H{X-pad[b]}" stroke="{MUTED}" stroke-width="2.4" marker-end="url(#tip)" fill="none"/>')
    if set(pos) != {n for edge in used for n in edge}:
        raise ValueError("Disconnected node")
    if loop:
        a,b,label = loop
        i,x,y = pos[a]
        k,X,Y = pos[b]
        if i <= k or cols[i][-1][0]!=a or cols[k][-1][0]!=b or not label or units(label)>12:
            raise ValueError("Return from a lower node to an earlier lower node. Use a short label.")
        rail = height-69
        out.append(f'<path d="M{x} {y+70} V{rail} H{X} V{Y+70}" stroke="{MUTED}" stroke-width="2.4" marker-end="url(#tip)" fill="none"/>')
        out.append(f'<text x="{(x+X)/2}" y="{rail+34}" text-anchor="middle" font-family="Microsoft JhengHei, Noto Sans CJK TC, Arial, sans-serif" font-size="18" fill="{INK}">{escape(label)}</text>')
    for col in cols:
        for uid, icon, name, detail in col:
            i,x,y = pos[uid]
            if not re.fullmatch('[a-z0-9-]+',icon):
                raise ValueError("Expected a bundled icon name")
            color = TEAL if i == len(cols)-1 else BLUE
            svg = (ROOT/'assets/tabler'/(icon+'.svg')).read_text(encoding='utf8')
            body = svg.split('>',1)[1].split('</svg>')[0].replace('currentColor',color)
            out.append(f'<g transform="translate({x-28} {y-58}) scale(2.333)" stroke="{color}" stroke-width="1.65" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</g>')
            for s,offset,size,weight,c in [(name,27,22,700,INK),(detail,54,17,400,color if color==TEAL else MUTED)]:
                if not name or units(s)*size > 186 or '\n' in s:
                    raise ValueError("Shorten label: "+s)
                out.append(f'<text x="{x}" y="{y+offset}" text-anchor="middle" font-family="Microsoft JhengHei, Noto Sans CJK TC, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}">{escape(s)}</text>')
    return '\n'.join(out+['</svg>'])


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('input',type=Path)
    p.add_argument('output',type=Path,help='New .svg path')
    p.add_argument('--png',action='store_true')
    p.add_argument('--compare',type=Path,help='Also create a side-by-side proof with this PNG/JPEG reference')
    p.add_argument('--width',type=int,default=760,help='Width of each image in the proof')
    a = p.parse_args()
    if a.compare:
        a.png = True
        pair = a.output.with_name(a.output.stem+'-proof.png')
        if not a.compare.is_file() or pair.exists() or not 240<=a.width<=2400:
            p.error('Check the reference, new proof name and 240–2400 px width')
        import pymupdf
        from runpy import run_path
        compare = run_path(str(ROOT/'scripts'/'compare.py'))['compare']
    if a.output.suffix.lower() != '.svg':
        p.error('Expected .svg')
    svg = render(json.loads(a.input.read_text(encoding='utf-8-sig')))
    if a.png:
        import resvg_py
        data = resvg_py.svg_to_bytes(svg_string=svg,zoom=2)
    png = a.output.with_suffix('.png')
    if a.output.exists() or (a.png and png.exists()):
        p.error('Choose a fresh output path')
    with a.output.open('x',encoding='utf8') as f:
        f.write(svg)
    if a.png:
        with png.open('xb') as f:
            f.write(data)
    if a.compare:
        compare(a.compare,png,pair,a.width)
        print('Open and inspect the proof:',pair)
    elif a.png:
        print('PNG exported. Compare at target size with --compare or scripts/compare.py before delivery.')
