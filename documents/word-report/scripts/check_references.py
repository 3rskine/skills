"""Resolve visible English/Chinese numbered references against the DOCX captions.

This is a triage aid. No OCR. Check the referenced artwork, fields, unnumbered
or grouped references and the final export even when no issues are reported.
"""
import argparse
from collections import defaultdict
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import unicodedata
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

REF = re.compile(r'(?i)(?<![A-Za-z])(?P<type>fig(?:ure)?\.?|table|圖|表)\s*'
                 r'(?P<n>(?:[A-Z][.-]?)?\d+(?:[.‐‑–-]\d+)*[a-z]?)(?![a-z0-9])')
# Require a positive competing caption before flagging a semantic mismatch.
# These cues are deliberately broad. They cannot identify the content of a bitmap.
CUES = {
    'distance': r'\b(?:longest|shortest|distance|length|kilomet(?:res|ers)|mileage)\b|(?:最長|最短|里程|距離|長度|公里)',
    'throughput': r'\b(?:throughput|bandwidth|traffic demand|[gmkt]bps|data rate)\b|頻寬|流量|吞吐|傳輸速率',
    'price': r'\b(?:budget|price|costs?|expense|revenue|USD|EUR)\b|預算|單價|成本|費用|營收',
    'latency': r'\b(?:latency|response time|elapsed time|duration)\b|延遲|反應時間|耗時|經過時間',
    'recovery': r'\b(?:failover|fallback|restore|recovery|failback)\b|切回|回切|備援|復原',
    'sample': r'\b(?:sample size|respondent count|participant count)\b|樣本數|受訪人數',
    'uncertainty': r'\b(?:confidence interval|margin of error|standard error)\b|信賴區間|誤差範圍|標準誤',
}
PREDICATE = re.compile(r'(?i)^(?:shows?|lists?|presents?|compares?|reports?|depicts?|'
                       r'explains?|illustrates?|indicates?|describes?|contains?|gives?)\b|'
                       r'^(?:顯示|列出|比較|有|呈現|說明|可見|可看出|可知|為|的|所示|與圖|和圖|中|與表|和表)')


def key(match):
    tag = match['type'].lower()
    return ('table' if tag in {'table', '表'} else 'figure') + ':' + re.sub(
        '[‐‑–]', '-', match['n'].lower())


def dimensions(s):
    return {label for label, cue in CUES.items() if re.search(cue, s, re.I)}


def paragraphs(path):
    with ZipFile(path) as z:
        raw = z.read('word/document.xml')
    if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
        raise ValueError('Unsupported XML declaration')
    body = ET.fromstring(raw).find('{*}body')
    if body is None:
        raise ValueError('Missing Word document body')
    for number, node in enumerate(body.findall('.//{*}p'), 1):
        parts = []
        def walk(elem):
            kind = elem.tag.rsplit('}', 1)[-1]
            if kind in ('del','moveFrom') or (kind=='p' and elem is not node):
                return
            if kind=='t':
                parts.append(elem.text or '')
            elif kind in ('tab','br'):
                parts.append(' ')
            for child in elem:
                walk(child)
        walk(node)
        style = node.find('./{*}pPr/{*}pStyle')
        sty = next((v for k,v in style.attrib.items() if k.endswith('}val')), '') if style is not None else ''
        flags = ' '.join(t.text or '' for t in node.findall('.//{*}instrText'))
        flags += ' '.join(v for field in node.findall('.//{*}fldSimple') for k,v in field.attrib.items() if k.endswith('}instr'))
        yield (number, sty, flags, unicodedata.normalize('NFKC',''.join(parts)).strip())


def inspect(rows):
    caps = defaultdict(list)
    mentions, issues = [], []
    for n, style, codes, text in rows:
        if re.search(r'Error!\s*(?:Reference source|Bookmark) not found|錯誤[!！]?\s*(?:找不到|尚未定義)',text,re.I):
            issues.append(dict(code='BROKEN_FIELD',paragraph=n))
        matches = list(REF.finditer(text))
        if not matches:
            continue
        head = matches[0]
        tail = text[head.end():].lstrip()
        is_title = not text[:head.start()].strip() and (
            re.search(r'caption|題注|標號|標題說明',style,re.I) or re.search(r'\bSEQ\b',codes,re.I)
            or (re.match(r'^[.:|·—-]',tail) and not re.search(r'\bREF\b',codes,re.I))
            or (not PREDICATE.match(tail) and len(text)<95 and
                not re.search(r'[。.!?]$',text) and not re.search(r'\bREF\b',codes,re.I)))
        if is_title:
            caps[key(head)].append(dict(paragraph=n,caption=text,topics=sorted(dimensions(tail))))
        for j, m in enumerate(matches):
            if is_title and j==0:
                continue
            left = matches[j-1].end() if j else 0
            right = matches[j+1].start() if j+1<len(matches) else len(text)
            prev = re.split(r'(?<=[。！？!?;；])|(?<=\.)\s+', text[left:m.start()])[-1]
            post = re.split(r'[。！？!?;；]|\.\s+',text[m.end():right])[0]
            if prev.rstrip().endswith('(') and post.lstrip().startswith(')') and prev.rstrip()[:-1].strip():
                post = ')'
            if j:
                prev = re.split(r'[,，]',prev)[-1]
            if j+1<len(matches):
                post = re.split(r'[,，](?=[^,，]{0,24}$)',post)[0]
            clause = (prev+m[0]+post).strip()
            mentions.append(dict(paragraph=n,id=key(m),claim=clause,
                                 topics=sorted(dimensions(clause))))
    for k, targets in caps.items():
        if len(targets)!=1:
            issues.append(dict(code='DUPLICATE_CAPTION',id=k,paragraphs=[x['paragraph'] for x in targets]))
    for ref in mentions:
        k = ref['id']
        targets = caps.get(k,[])
        ref['destinations'] = [t['paragraph'] for t in targets]
        if not targets:
            issues.append(dict(code='UNRESOLVED',id=k,paragraph=ref['paragraph']))
        elif len(targets)==1:
            for topic in sorted(set(ref['topics'])-set(targets[0]['topics'])):
                alternatives = sorted(x for x,items in caps.items() if x!=k and len(items)==1
                                      and x.split(':')[0]==k.split(':')[0]
                                      and topic in items[0]['topics'])
                if alternatives:
                    issues.append(dict(code='CHECK_QUANTITY',id=k,paragraph=ref['paragraph'],
                                       topic=topic,also_check=alternatives))
    return dict(status='REVIEW_REQUIRED' if issues else 'INDEXED',captions=dict(caps),
                references=mentions,issues=issues,
                limits='Check every destination in the export. A caption cue is a lead, never proof or an automatic renumbering instruction.')


UNITS = {
    'day':r'days?\b|日(?!期)|天', 'hour':r'hours?\b|hrs?\b|h\b|小時',
    'minute':r'minutes?\b|mins?\b|分鐘', 'second':r'seconds?\b|s\b|秒',
    '%':r'%', 'dBm':r'dBm(?![a-z])', 'dB':r'dB(?![a-z])',
    'Mbps':r'Mbps(?![a-z])|Mbit/s', 'Gbps':r'Gbps(?![a-z])|Gbit/s',
    'GHz':r'GHz(?![a-z])','MHz':r'MHz(?![a-z])',
    'km':r'kilomet(?:res?|ers?)\b|km(?![a-z])|公里',
    'm':r'met(?:res?|ers?)\b|m(?![a-z])|公尺',
    'USD':r'USD(?![a-z])|美元|美金','Wh':r'Wh(?![a-z])','W':r'W(?![a-z])',
}
NUMBER=r'(?<![\d.])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?'
QUANTITY=re.compile('('+NUMBER+r')\s*('+ '|'.join(UNITS.values()) +')',re.I)
DOLLARS=re.compile(r'(?:USD|US\$|美元|美金)\s*('+NUMBER+r')',re.I)


def measured(path):
    loc=defaultdict(set)
    for n,_,_,line in paragraphs(path):
        s=line.replace('−','-')
        for m in QUANTITY.finditer(s):
            unit=next(k for k,v in UNITS.items() if re.fullmatch(v,m[2],re.I))
            loc[format(Decimal(m[1].replace(',','')).normalize(),'f')+' '+unit].add(n)
        for m in DOLLARS.finditer(s):
            loc[format(Decimal(m[1].replace(',','')).normalize(),'f')+' USD'].add(n)
    return {k:sorted(v) for k,v in loc.items()}


def compare_quantities(left,right):
    a,b=measured(left),measured(right)
    return dict(first_only={k:a[k] for k in sorted(a.keys()-b.keys())},
                second_only={k:b[k] for k in sorted(b.keys()-a.keys())},
                shared=sorted(a.keys()&b.keys()),
                limits='Explicit unit-bearing values only. Reconcile differences and compare units, roles, bare table cells, rounding, deadlines and visual content manually.')


def audit(path):
    findings = inspect(paragraphs(path))
    findings['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    return findings


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('docx',type=Path)
    ap.add_argument('--peer',type=Path,help='Compare quantities and references in a second language edition')
    ap.add_argument('--save',type=Path,help='Save a new private JSON register')
    args=ap.parse_args()
    try:
        a=audit(args.docx)
        if args.peer:
            a['peer']=audit(args.peer)
            q=a['quantities']=compare_quantities(args.docx,args.peer)
            if a['peer']['issues'] or q['first_only'] or q['second_only']:
                a['status']='REVIEW_REQUIRED'
        payload=json.dumps(a,ensure_ascii=False,indent=2)
        if args.save:
            with args.save.open('x',encoding='utf8') as out:
                out.write(payload+'\n')
            print(json.dumps(dict(status=a['status'],issues=a['issues']),ensure_ascii=True))
        else:
            print(payload)
        return int(a['status']=='REVIEW_REQUIRED')
    except (ET.ParseError,ValueError,KeyError,BadZipFile,OSError) as exc:
        ap.error(str(exc))


if __name__=='__main__':
    raise SystemExit(main())
