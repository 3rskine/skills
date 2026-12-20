"""Pair each real figure with a benchmark, then check that the reviewed files still match.

This checks inventory integrity. It cannot assert that someone looked at a picture.
"""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import pymupdf as pdf
from studies import resolve, LANGUAGES

ROOT = Path(__file__).resolve().parent
FIELDS = ('phase', 'page', 'id', 'ref', 'image', 'review')
KEY = FIELDS[:3]
EXTRA = ('pair', 'sha256', 'pair_sha256')
EMPTY = {'', '-', 'ok', 'pass', 'done', 'todo', 'tbd', 'n/a', '通過', '已看', '待查', '待確認', '待驗收'}


def rows(path, fields):
    with path.open('r', encoding='utf-8-sig', newline='') as f:
        obj = csv.DictReader(f)
        if not obj.fieldnames or not set(fields) <= set(obj.fieldnames):
            raise ValueError(f'{path.name} requires {", ".join(fields)}')
        for row in obj:
            if None in row or any(row[k] is None for k in fields):
                raise ValueError(f'Bad CSV record at line {obj.line_num}')
            yield {k: row[k].strip() for k in fields}


def keyed(items):
    result = {}
    for row in items:
        key = tuple(row[f] for f in KEY)
        if key in result or not all(key) or key[0] not in ('before', 'after'):
            raise ValueError(f'Invalid or duplicate phase,page,id {key}')
        result[key] = row
    return result


def pair_hash(path):
    pdf.Pixmap(str(path))
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit(a):
    inventory = keyed(rows(a.csv, FIELDS))
    index = a.dest/'index.csv'
    if not inventory:
        raise ValueError('Empty inventory. For a text-only report document the absence of figures separately.')
    if a.check and not index.is_file():
        raise ValueError('No saved comparisons. Generate the pairs first.')
    saved = keyed(rows(index, FIELDS+EXTRA)) if index.exists() else {}
    if a.check and inventory.keys() != saved.keys():
        raise ValueError('Inventory changed. Check both source and final page counts and regenerate.')
    if not a.check and saved.keys() - inventory.keys():
        raise ValueError('Records removed or renamed. Keep the earlier proof and create a new evidence folder.')
    counts = {s: sum(k[0]==s for k in inventory) for s in ('before','after')}
    for phase in counts:
        expected = getattr(a,'expected_'+phase)
        if expected is not None and expected != counts[phase]:
            raise ValueError(f'{phase} expected {expected}, found {counts[phase]}')
    if not a.check:
        a.dest.mkdir(parents=True, exist_ok=True)
    prepared = {}
    for key,r in inventory.items():
        ref = r['ref'].zfill(2)
        if ref not in {f'{i:02}' for i in range(1,8)}:
            raise ValueError(f'Unknown reference for {key}')
        src = a.csv.parent/r['image']
        if src.suffix.lower() not in ('.png','.jpg','.jpeg') or not src.is_file():
            raise ValueError(f'Missing PNG/JPEG for {key}')
        base = resolve(ref,a.lang)
        digest = hashlib.sha256(base.read_bytes()+src.read_bytes()).hexdigest()
        out = a.dest/(ref+'-'+digest[:16]+'.png')
        old = saved.get(key,{})
        changed = any(old.get(k) != v for k,v in [('sha256',digest), ('image',r['image']),
                                                    ('ref',r['ref']), ('pair',out.name)])
        if changed and (a.check or r['review']):
            raise ValueError(f'New or changed figure {key}. Clear its review, regenerate, inspect both sides again.')
        if a.check:
            if r['review'].casefold() in EMPTY:
                raise ValueError(f'Missing visual observations and lookup answer for {key}')
            if not out.is_file() or pair_hash(out) != old.get('pair_sha256'):
                raise ValueError(f'Missing or changed comparison {key}. Create a fresh evidence folder.')
        elif out.name not in prepared:
            if out.exists():
                known = {rec['pair_sha256'] for rec in saved.values() if rec['pair']==out.name}
                if pair_hash(out) not in known:
                    raise ValueError(f'Unrecognized comparison for {key}. Start a fresh evidence folder.')
            else:
                if old and not changed and r['review']:
                    raise ValueError(f'Missing comparison, clear review before regenerating {key}')
                subprocess.run([sys.executable,str(ROOT/'compare_visual.py'),ref,str(src),str(out),'--lang',a.lang],check=True)
        sha = prepared.get(out.name) or pair_hash(out)
        prepared[out.name] = sha
        r.update(pair=out.name,sha256=digest,pair_sha256=sha)
    if not a.check:
        with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8-sig',newline='',dir=a.dest,
                                         suffix='.csv',delete=False) as tmp:
            writer = csv.DictWriter(tmp,fieldnames=FIELDS+EXTRA)
            writer.writeheader()
            writer.writerows(inventory.values())
        os.replace(tmp.name,index)
    print('checked' if a.check else 'prepared',counts,len(prepared),'unique pairs')
    if a.check:
        print('Reviews remain in the input CSV. File checks do not verify visual quality or human review.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv',type=Path)
    parser.add_argument('dest',type=Path)
    parser.add_argument('--lang',choices=LANGUAGES,default='en')
    parser.add_argument('--check',action='store_true',help='Read-only verification against the saved index')
    parser.add_argument('--expected-before',type=int,help='Independent count from the original document')
    parser.add_argument('--expected-after',type=int,help='Independent count from the final PDF')
    try:
        audit(parser.parse_args())
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))
