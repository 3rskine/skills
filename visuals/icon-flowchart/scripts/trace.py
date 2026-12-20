"""Labelled fan-in, fan-out, recovery and direct-value figures. No network calls."""
from collections import Counter
from html import escape
from pathlib import Path
import re
import unicodedata
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FONT = "Microsoft JhengHei, Noto Sans CJK TC, Noto Sans TC, PingFang TC, Arial, sans-serif"
PAPER, INK, MUTED, LINE = "#FBFBF8", "#102E40", "#405969", "#486474"
OCEAN, TEAL, RUST = "#126599", "#007269", "#AA4627"


def width(s, size):
    def advance(c):
        if unicodedata.east_asian_width(c) in 'WF':
            return 1
        if c in 'MiW%@':
            return .9 if c != 'i' else .31
        return .31 if c in ' .,:/' else .63
    return sum(advance(c) for c in s) * size


def require(test, message):
    if not test:
        raise ValueError(message)


def text(x, y, value, size, color=INK, weight=500, align='middle', limit=None):
    require(isinstance(value, str) and '\n' not in value, 'Use one line per label')
    if limit:
        require(width(value, size) < limit, 'Shorten or split this label: ' + value)
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{align}" fill="{color}" '
            f'font-size="{size}" font-weight="{weight}">{escape(value)}</text>')


def icon(name, x, y, color):
    require(re.fullmatch('[a-z0-9-]+', name), 'Use an icon name, not a path')
    source = ROOT / 'assets' / 'tabler' / (name + '.svg')
    require(source.is_file(), 'Icon not bundled: '+name)
    body = source.read_text(encoding='utf8').split('>', 1)[1].split('</svg>')[0]
    # Use the packaged outlines, preserving negative space and proportions.
    return (f'<g transform="translate({x-32:g} {y-32:g}) scale(2.66667)" '
            f'fill="none" stroke="{color}" stroke-width="1.65" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            + body.replace('currentColor', color) + '</g>')


def segment(path, arrow=True):
    marker = ' marker-end="url(#arrow)"' if arrow else ''
    return (f'<path d="{path}" fill="none" stroke="{LINE}" stroke-width="2.4" '
            f'stroke-linejoin="round"{marker}/>')


def decision(spec):
    """Two mutually exclusive paths of unequal length, with a single shared outcome."""
    title, desc, choices = spec['title'], spec['description'], spec['choices']
    require(title.strip() and desc.strip(), 'A title and text alternative are required')
    require(len(choices)==2 and len({c['when'].strip() for c in choices})==2, 'Give two different conditions')
    require(all(c['when'].strip() and 1<=len(c['steps'])<=4 for c in choices), 'Use 1–4 steps per path')
    require(not set(spec)-{'profile','title','heading','description','entry','choices','finish'},
            'Do not omit extra paths or feedback. Route the full network instead.')
    require(all(set(c)=={'when','steps'} for c in choices), 'Use when and steps only for each branch')
    base=98 if spec.get('heading') else 69
    rows=max(len(c['steps']) for c in choices)
    h=base+403+rows*107
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{h}" viewBox="0 0 840 {h}" role="img" aria-labelledby="title desc" font-family="{FONT}">',
         '<title id="title">'+escape(title)+'</title>',
         '<desc id="desc">'+escape(desc)+'</desc>',
         '<metadata>Tabler Icons. MIT. Paweł Kuna. See assets/tabler/LICENSE.</metadata>',
         f'<rect width="100%" height="100%" fill="{PAPER}"/>',
         f'<defs><marker id="arrow" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="{LINE}"/></marker></defs>']
    if spec.get('heading'):
        out.append(text(38,36,spec['heading'],19,TEAL,700,'start',760))
    out.extend([text(36,base-13,title,36,INK,700,'start',764),
                f'<path d="M38 {base+12}H802" stroke="#B7C9CE" stroke-width="1.4"/>'])
    def main_node(node, y, color):
        pic,name,note=node
        require(name.strip(),'Supply the action')
        out.append(icon(pic,259,y,color))
        out.append(text(320,y-4,name,28,INK,700,'start',422))
        out.append(text(320,y+30,note,21,MUTED,500,'start',422))
    main_node(spec['entry'],base+81,OCEAN)
    split=base+153
    join=h-147
    out.append(segment(f'M420 {base+127}V{split}',False))
    for j,choice in enumerate(choices):
        x=225 if j==0 else 615
        tint=TEAL if j==0 else OCEAN
        out.extend([segment(f'M420 {split}H{x}V{split+24}'),
                    text(x,split+61,choice['when'],23,tint,700,limit=333)])
        steps=choice['steps']
        start=split+117
        prev=split+74
        for i,(pic,name) in enumerate(steps):
            require(name.strip(),'Supply a branch action')
            y=start+107*i
            if i:
                out.append(segment(f'M{x} {prev}V{y-38}'))
            out.append(f'<rect x="{x-171}" y="{y-35}" width="342" height="70" rx="12" fill="#F0F5F5" stroke="#BFCECF" stroke-width="1.25"/>')
            out.append(f'<g transform="translate({x-128} {y}) scale(.68)">'+icon(pic,0,0,tint)+'</g>')
            out.append(text(x-86,y+9,name,24,INK,700,'start',248))
            prev=y+36
        out.append(segment(f'M{x} {prev}V{join}H420',False))
    out.append(segment(f'M420 {join}V{join+37}'))
    main_node(spec['finish'],h-61,TEAL)
    result='\n'.join(out+['</svg>'])
    ET.fromstring(result)
    return result



def render(spec):
    if spec.get("profile")=="decision":
        return decision(spec)
    cols, edges = spec['columns'], spec['edges']
    title, description = spec['title'], spec['description']
    require(title.strip() and description.strip(), 'Give a title and text alternative')
    require(2 <= len(cols) <= 6 and all(1 <= len(c) <= 4 for c in cols), 'Use 2–6 nonempty columns, 1–4 nodes each')
    labels = spec.get('labels', [''] * len(edges))
    require(len(edges) == len(labels), 'One label per edge is required')
    accent, values = (set(spec.get(key, [])) for key in ('accent','values'))
    pos, names = {}, {}
    # Leave a full text channel above the icon-to-icon rail.
    pitch, row = 316, 191
    w = 252 + (len(cols)-1)*pitch
    top = 118 if spec.get('heading') else 83
    body = row * max(map(len,cols))
    h = top + body + (86 if spec.get('note') else 6) + (74 if spec.get('feedback') else 0)
    for i, col in enumerate(cols):
        for j, (uid, symbol, label, detail) in enumerate(col):
            require(uid and uid not in pos and label.strip(), 'Use unique nonempty IDs and names')
            pos[uid] = (i, 126+i*pitch, top+body/2+(j-(len(col)-1)/2)*row-30)
            names[uid] = label
    require(values | accent <= set(pos), 'Unknown value or accent ID')
    require(all(len(e)==2 and e[0] in pos and e[1] in pos for e in edges), 'Missing edge endpoint')
    require(len(set(map(tuple,edges)))==len(edges), 'Duplicate edge')
    src, dst = Counter(a for a,b in edges), Counter(b for a,b in edges)
    require(set(pos)==src.keys()|dst.keys(), 'Isolated node')
    require(all(pos[a][0] + 1 == pos[b][0] for a,b in edges), 'Use adjacent forward edges. Use feedback for a return.')
    for a,b in edges:
        require(not (src[a]>1 and dst[b]>1), 'Ambiguous shared trunk. Split the view or route explicitly.')
        for c,d in edges:
            if pos[a][0] != pos[c][0] or a==c or b==d:
                continue
            y,Y,v,V = (pos[k][2] for k in (a,b,c,d))
            require(max(min(y,Y),min(v,V)) > min(max(y,Y),max(v,V)),
                    'Unrelated edges share a channel. Reorder or use separate lanes.')
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc" font-family="{FONT}">',
           '<title id="title">'+escape(title)+'</title>',
           '<desc id="desc">'+escape(description)+'</desc>',
           '<metadata>Icons: Tabler Icons (MIT), Paweł Kuna. See assets/tabler/LICENSE.</metadata>',
           f'<rect width="100%" height="100%" fill="{PAPER}"/>',
           f'<defs><marker id="arrow" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="{LINE}"/></marker></defs>']
    if spec.get('heading'):
        out.append(text(34,35,spec['heading'],17,TEAL,700,'start',w-68))
    out.append(text(32,top-31,title,35,INK,700,'start',w-64))
    out.append(f'<path d="M34 {top-7}H{w-34}" stroke="#B7C9CE" stroke-width="1.4"/>')
    # Draw a shared half-rail just once, even at a two-to-one junction.
    trunks = set()
    for (a,b), label in zip(edges,labels):
        _, x, y = pos[a]
        _, X, Y = pos[b]
        # Below a junction the captions occupy the same vertical interval as the rail.
        start, end = x+(104 if a in values else 58), X-(104 if b in values else 58)
        if src[a]>1:
            mid = x+89
            require(a not in values,'Do not fork inside a numeric label')
            if ('out',a) not in trunks:
                out.append(segment(f'M{start} {y}H{mid}',False))
            trunks.add(('out',a))
            out.append(segment(f'M{mid} {y}V{Y}H{end}'))
            lx,ly,room = (mid+end)/2,Y,end-mid
        elif dst[b]>1:
            mid = X-89
            require(b not in values,'Do not join inside a numeric label')
            if ('in',b) not in trunks:
                out.append(segment(f'M{mid} {Y}H{end}'))
            trunks.add(('in',b))
            out.append(segment(f'M{start} {y}H{mid}V{Y}',False))
            lx,ly,room = (start+mid)/2,y,mid-start
        else:
            mid=(start+end)/2
            out.append(segment(f'M{start} {y}H{mid}V{Y}H{end}'))
            lx,ly,room = ((start+end)/2,y,end-start) if y==Y else ((start+mid)/2,y,mid-start)
        if label:
            out.append(text(lx,ly-13,label,18,MUTED,600,'middle',room-16))
    if spec.get('feedback'):
        a,b,label = spec['feedback']
        i,x,y=pos[a]
        j,X,Y=pos[b]
        require(i>j and cols[i][-1][0]==a and cols[j][-1][0]==b and label.strip(), 'Return below bottom nodes only')
        rail=top+body+17
        out.append(segment(f'M{x} {y+104}V{rail}H{X}V{Y+104}'))
        out.append(text((x+X)/2,rail+30,label,18,MUTED,600,'middle',x-X-10))
    for col in cols:
        for uid, symbol, label, detail in col:
            i,x,y=pos[uid]
            color = RUST if uid in accent else (TEAL if i==len(cols)-1 else OCEAN)
            if uid in values:
                out.append(text(x,y+17,symbol,48,color,700,limit=193))
            else:
                out.append(icon(symbol,x,y,color))
            room = 160 if src[uid]>1 or dst[uid]>1 else 212
            out.append(text(x,y+63,label,24,INK,700,limit=room))
            out.append(text(x,y+92,detail,19,MUTED,500,limit=room))
    if spec.get('note'):
        out.append(f'<path d="M34 {h-68}H{w-34}" stroke="#B7C9CE" stroke-width="1.4"/>')
        out.append(text(34,h-27,spec['note'],19,MUTED,500,'start',w-68))
    result='\n'.join(out+['</svg>'])
    require(spec.get('theme','paper') in ('paper','night'), 'Use paper or night')
    if spec.get('theme') == 'night':
        palette = {PAPER:'#0C2336', INK:'#F5FAFF', MUTED:'#B4C9D8', LINE:'#91ADBF',
                   OCEAN:'#72C3FF', TEAL:'#63DFC3', RUST:'#FFAB79', '#B7C9CE':'#335269'}
        for cold, bright in palette.items():
            result = result.replace('="'+cold+'"','="'+bright+'"')
    ET.fromstring(result)
    return result
