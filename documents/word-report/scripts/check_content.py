"""Flag content drift in two Word packages. Never infers that a change is right or wrong."""
from collections import Counter
from pathlib import Path
import argparse
import json
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

PARTS = re.compile(r'word/(?:document|footnotes|endnotes|header[0-9]+|footer[0-9]+)\.xml')
TOKEN = re.compile(
    r'(?:[<>]=?|[≤≥±−+-])?\s*\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:[%％‰°℃]|[a-zA-Zμµ]+(?:/[a-zA-Z]+)?))?'
    r'|不得|除非|僅限|未驗證|不適用|禁止|未達|不含|不包括|不得少於|不超過|未經|不可|逾時'
    r'|\b(?:except|only|unless|not|never|without|must)\b',re.I)
SPACE = re.compile(r'\s+')
SPLIT = re.compile(r'[，。！？；;!?]|\.(?=\s|$)')


def normalize(s):
    return SPACE.sub(' ',s).strip()


def read(file):
    clauses,tokens,sentences,rows = (Counter() for _ in range(4))
    with ZipFile(file) as z:
        for name in z.namelist():
            if not PARTS.fullmatch(name):
                continue
            root = ET.fromstring(z.read(name))
            # Parent paragraphs may wrap a text box with paragraphs of its own.
            def local_text(node):
                if node.tag.endswith('}t'):
                    return node.text or ''
                if node.tag.endswith(('}br','}tab','}cr')):
                    return ' '
                return ''.join(local_text(child) for child in node if not child.tag.endswith('}p'))
            for par in root.findall('.//{*}p'):
                text = normalize(local_text(par))
                clauses.update(SPACE.sub('',x) for x in SPLIT.split(text) if x.strip())
                tokens.update(SPACE.sub('',x) for x in TOKEN.findall(text))
                # Retain attribution and negation spanning a comma, and split true paragraph ends.
                sentences.update(normalize(x) for x in re.split(r'[。！？!?]|\.(?=\s|$)',text) if x.strip())
            for row in root.findall('.//{*}tr'):
                cells = [' '.join(normalize(local_text(par)) for par in cell.findall('.//{*}p'))
                         for cell in row.findall('./{*}tc')]
                rows.update([' | '.join(cells)] if any(cells) else [])
            rels = 'word/_rels/'+Path(name).name+'.rels'
            if rels in z.namelist():
                tokens.update(e.get('Target','') for e in ET.fromstring(z.read(rels))
                              if e.get('TargetMode')=='External')
    return {'':tokens,'_clauses':clauses,'_sentences':sentences,'_rows':rows}


def compare(before,after):
    a,b=read(before),read(after)
    return {action+k:x[k]-y[k] for k in a for action,x,y in
            [('removed',a,b),('added',b,a)]}


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('before',type=Path)
    p.add_argument('after',type=Path)
    args=p.parse_args()
    print(json.dumps(compare(args.before,args.after),ensure_ascii=False))
