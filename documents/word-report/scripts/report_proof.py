"""Collect actual PDF pages and raster candidates. Verify both inventories before handoff.

Local only. Omit sensitive photos/signatures from figure comparisons and document each exclusion.
Use explicit page crops for native shapes, composite figures or charts, which an image count can miss.
"""
from collections import Counter
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import pymupdf as pdf
from studies import LANGUAGES
from check_references import audit as references

ROOT=Path(__file__).resolve().parent
PAGE=['phase','page','render','question','flow','data','result']
FIG=['phase','page','id','ref','image','review','decision','reason','probe','finding']
PLACEHOLDERS={'','ok','pass','none','todo','n/a','待查','待填','完成','已查','已看','通過','保留','重畫'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path,columns):
    with path.open(encoding='utf-8-sig',newline='') as f:
        r=csv.DictReader(f)
        if not set(columns)<=set(r.fieldnames or []):
            raise ValueError(f'Missing fields in {path.name}')
        return [{k:(v or '').strip() for k,v in row.items()} for row in r]


def write(path,header,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def read_records(work):
    return [json.loads((work/k/'record.json').read_text(encoding='utf8'))
            for k in ('before','after') if (work/k/'record.json').exists()]


def collect(path,work,stage,language=None,docx=None):
    folder=work/stage
    if folder.exists() or (stage=='before' and (work/'after').exists()):
        raise ValueError('Use a fresh work folder for a new round. Keep the previous evidence intact.')
    if work.exists() and not read_records(work) and any(work.iterdir()):
        raise ValueError('Use a new evidence folder')
    pages=load(work/'pages.csv',PAGE) if (work/'pages.csv').exists() else []
    figs=load(work/'figures.csv',FIG[:8]) if (work/'figures.csv').exists() else []
    record={'phase':stage,'pdf':str(path.resolve()),'hash':sha(path),'pages':{},'objects':{}}
    earlier=read_records(work)
    prior=earlier[0].get('language','en') if earlier else None
    if prior and language and prior!=language:
        raise ValueError('Keep the benchmark edition fixed across both phases.')
    record['language']=language or prior or 'en'
    if docx is None and path.with_suffix('.docx').is_file():
        docx=path.with_suffix('.docx')
    refs=references(docx) if docx else None
    with pdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or not len(doc):
            raise ValueError('Use an unlocked PDF export')
        folder.mkdir(parents=True)
        if refs is not None:
            log=folder/'references.json'
            log.write_text(json.dumps(refs,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
            record.update(native=str(docx.resolve()),native_hash=refs['sha256'],references_hash=sha(log))
            print('Compare each assertion with the cited artwork. See',stage+'/references.json')
            if refs['issues']:
                print('REVIEW_REQUIRED',json.dumps(refs['issues'],ensure_ascii=True))
        else:
            print('PDF only. Rerun with --docx if you have the editable source. Check all cross-references manually.')
        for n,page in enumerate(doc,1):
            name=f'{stage}/page-{n:03d}.png'
            page.get_pixmap(dpi=132).save(str(work/name))
            record['pages'][str(n)]={'render':name,'hash':sha(work/name)}
            pages.append(dict(phase=stage,page=n,render=name,question='',flow='',data='',result=''))
            seen=set()
            for info in page.get_image_info(hashes=True):
                box=pdf.Rect(info['bbox'])
                if page.rotation:
                    box=box*page.rotation_matrix
                box=box & page.rect
                coords=tuple(round(v,1) for v in box)
                if box.is_empty or (coords,info['digest']) in seen:
                    continue
                seen.add((coords,info['digest']))
                key=f'P{n:03d}-{len(seen):02d}'
                image=f'{stage}/{key}.png'
                page.get_pixmap(dpi=180,clip=box).save(str(work/image))
                record['objects'][key]={'page':str(n),'image':image,'pixel':info['digest'].hex(),
                                        'bbox':coords,'hash':sha(work/image)}
                figs.append(dict(phase=stage,page=n,id=key,ref='',image=image,review='',decision='',reason=''))
    write(work/'pages.csv',PAGE,pages)
    write(work/'figures.csv',FIG,figs)
    (folder/'record.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
    print(stage,len(record['pages']),'pages,',len(record['objects']),'raster candidates.')
    print('Open every page. Fill questions, flow, data, result. Classify the candidates and add missing vector/composite figures.')
    print('Before decision: redraw / keep / adjust / omit / protect. After: redrawn / new / adjusted / kept / protected. Exclude unrelated elements with exclude plus a reason.')


def index(rows,fields):
    out={}
    for row in rows:
        k=tuple(row[f] for f in fields)
        if k in out or not all(k):
            raise ValueError(f'Duplicate or empty key {k}')
        out[k]=row
    return out


def filled(x):
    return x.casefold() not in PLACEHOLDERS


def prepare(work,check,expected):
    records=read_records(work)
    if not records or (check and records[-1]['phase']!='after'):
        raise ValueError('Collect the final PDF first')
    pages=index(load(work/'pages.csv',PAGE),PAGE[:2])
    figs=index(load(work/'figures.csv',FIG[:8]),FIG[:3])
    errors=[]
    declared=set()
    candidates={}
    for r in records:
        k=r['phase']
        if sha(Path(r['pdf']))!=r['hash']:
            errors.append(f'{k} PDF changed')
        if r.get('native'):
            log=work/k/'references.json'
            if sha(Path(r['native']))!=r['native_hash'] or sha(log)!=r['references_hash']:
                errors.append(f'{k} DOCX or cross-reference register changed')
            if check and k=='after':
                issues=json.loads(log.read_text(encoding='utf8'))['issues']
                if issues:
                    errors.append('Review the final cross-references in after/references.json. '+json.dumps(issues))
        for n,item in r['pages'].items():
            declared.add((k,n))
            row=pages.get((k,n),{})
            if row.get('render')!=item['render'] or sha(work/item['render'])!=item['hash']:
                errors.append(f'{k} page {n} missing or replaced')
            if check:
                for field in PAGE[3:]:
                    if not filled(row.get(field,'')):
                        errors.append(f'{k} page {n} missing {field}')
        for ident,info in r['objects'].items():
            key=(k,info['page'],ident)
            candidates[key]=info
            if key not in figs or info['image']!=figs[key]['image'] or sha(work/info['image'])!=info['hash']:
                errors.append(f'{key} missing or replaced. Add a new row for a different crop.')
    if set(pages)!=declared:
        errors.append('Page inventory differs from the PDFs')
    compare=[]
    flagged=set()
    before=set()
    for key,row in figs.items():
        k,page,_=key
        if (k,page) not in declared:
            errors.append(f'{key} no corresponding page')
        decision=row['decision']
        if k=='before':
            allowed={'redraw','keep','adjust','omit','protect','exclude'}
        else:
            allowed={'redrawn','new','adjusted','kept','protected','exclude'}
        if decision not in allowed or not filled(row['reason']):
            errors.append(f'{key} needs a decision and reason')
        if decision in ('exclude','protect','protected'):
            continue
        if check:
            probe=row.get('probe','')
            finding=row.get('finding','')
            if not filled(probe) or probe.casefold() in {row[f].casefold() for f in ('review','reason')}:
                errors.append(f'{key} needs a distinct visual challenge in probe. Check an exception or threshold with body text hidden.')
            if finding not in ('visible','missing'):
                errors.append(f'{key} record visible / missing in finding. Answer the challenge in review.')
            elif finding=='missing' and (k=='after' or decision not in ('redraw','omit')):
                errors.append(f'{key} unresolved visual challenge. Redraw the failed figure or document an omission in the original.')
        if row['ref'].zfill(2) not in {f'{v:02d}' for v in range(1,8)}:
            errors.append(f'{key} choose reference 01–07')
        if not row['image'] or not (work/row['image']).is_file():
            errors.append(f'{key} missing image')
            continue
        pixels=candidates.get(key,{}).get('pixel')
        identity={('crop',sha(work/row['image']))}
        if pixels:
            identity.add(('pixel',pixels))
        if k=='before':
            before.update(identity)
            if decision=='redraw':
                flagged.update(identity)
        compare.append({v:row[v] for v in FIG[:6]})
    for key,row in figs.items():
        if key[0]!='after' or row['decision'] in ('exclude','protected') or not (work/row['image']).is_file():
            continue
        pixels=candidates.get(key,{}).get('pixel')
        identity={('crop',sha(work/row['image']))}
        if pixels:
            identity.add(('pixel',pixels))
        if identity & flagged:
            errors.append(f'{key} reuses a figure marked redraw. Replace the failed visual and re-export.')
        elif identity & before and row['decision'] in ('redrawn','new'):
            errors.append(f'{key} marked new/redrawn but the same image already exists in the original')
    counts=Counter(k[0] for k,row in figs.items() if row['decision'] not in ('exclude','protect','protected'))
    if check and expected!=[counts['before'],counts['after']]:
        errors.append(f'Expected independent counts {expected}, inventory has {counts["before"]} and {counts["after"]}')
    if errors:
        raise ValueError('\n'.join(errors))
    if compare:
        # The source CSV stays in the evidence folder so relative paths also work in the projected CSV.
        table=work/'comparisons.csv'
        if check:
            import tempfile
            with tempfile.NamedTemporaryFile(dir=work,suffix='.csv',delete=False) as f:
                table=Path(f.name)
        try:
            write(table,FIG[:6],compare)
            args=[sys.executable,str(ROOT/'audit_figures.py'),str(table),str(work/'pairs'),'--lang',records[0].get('language','en')]
            if check:
                args+=['--check','--expected-before',str(expected[0]),'--expected-after',str(expected[1])]
            subprocess.run(args,check=True)
        finally:
            if check:
                table.unlink(missing_ok=True)
    elif (work/'pairs/index.csv').exists():
        raise ValueError('Prior comparisons disappeared. Recheck classifications in a fresh proof folder.')
    print(('File checks complete.' if check else 'Open each pair. Record a challenge (probe), finding (visible/missing) and visual observations (review) in figures.csv.'),
          'Review includes',len(pages),'page rows and',len(compare),'comparison rows. No automatic visual verdict.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='cmd',required=True)
    for stage in ['before','after','pairs','check']:
        q=commands.add_parser(stage)
        if stage in ('before','after'):
            q.add_argument('pdf',type=Path)
            q.add_argument('--docx',type=Path,help='Native file when the basename differs from the PDF')
            q.add_argument('--lang',choices=LANGUAGES,help='Choose the reference edition in the first phase')
        q.add_argument('work',type=Path)
        if stage=='check':
            q.add_argument('--counts',required=True,nargs=2,type=int,metavar=('BEFORE','AFTER'))
    args=parser.parse_args()
    try:
        if args.cmd in ('before','after'):
            collect(args.pdf,args.work,args.cmd,args.lang,args.docx)
        else:
            prepare(args.work,args.cmd=='check',getattr(args,'counts',None))
    except (OSError,ValueError,RuntimeError,subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__=='__main__':
    main()
