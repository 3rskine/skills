"""Check one v5 plan against a PPTX and its actual static PDF export, and prepare visual proofs.

Use the original editable file for OOXML checks. Never infer runtime success from this command.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from types import SimpleNamespace
import unicodedata

from audit_pptx import inspect_deck
from validate_plan import validate
from proof_sheet import run as sheet
from presenter_playbook import render


def compact(value):
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',value))


def exported(plan, path):
    import pymupdf as pdf
    issues=[]
    with pdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or len(doc)!=len(plan['pages']):
            raise ValueError('Use an unlocked static PDF with exactly one page per physical slide. Audit custom paths separately.')
        for i,(spec,page) in enumerate(zip(plan['pages'],doc),1):
            actual=compact(page.get_text())
            for token in spec['visible_tokens']:
                if compact(token) not in actual:
                    issues.append({'code':'PDF_ANCHOR','page':i,'detail':token,'level':'review'})
    return issues


def run(args):
    if args.output.exists():
        raise ValueError('Use a fresh proof directory')
    plan=json.loads(args.plan.read_text(encoding='utf-8-sig'))
    structure=validate(plan)
    if structure['issues']:
        raise ValueError(json.dumps(structure['issues'],ensure_ascii=False))
    scan=inspect_deck(args.deck,args.physical,plan=plan)
    issues=list(scan['issues'])+exported(plan,args.pdf)
    status='FAIL' if any(s.get('level')=='error' for s in issues) else 'REVIEW' if issues else 'FILES_MATCH'
    args.output.mkdir(parents=True)
    report={'status':status,'route_seconds':structure['route_seconds'],'slides':scan['physical_count'],
            'sha256':{name:hashlib.sha256(getattr(args,name).read_bytes()).hexdigest()
                      for name in ('plan','deck','pdf')},'issues':issues,
            'limits':'Review every panel, projection, build and live route. A PDF cannot prove runtime behavior or meaning.'}
    if 'cohort' in plan:
        report['cohort']=plan['cohort']
    (args.output/'checks.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    (args.output/'cues.md').write_text(render(plan, slide_ids=None if scan['issues'] else [p['slide_id'] for p in scan['pages']]),encoding='utf8')
    for n in range(0,len(plan['pages']),4):
        indices=','.join(str(i+1) for i in range(n,min(n+4,len(plan['pages']))))
        sheet(SimpleNamespace(pdf=args.pdf,output=args.output/f'frames-{n+1:03d}.png',pages=indices,
                              baseline=None,before_pages=None,width=680,
                              lang='zh-TW' if re.search('[\u3400-\u9fff]', plan['brief']['takeaway']) else 'en'))
    print(json.dumps(report,ensure_ascii=False))
    return int(status!='FILES_MATCH')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for item in ['plan','deck','pdf','output']:
        parser.add_argument(item,type=Path)
    parser.add_argument('--physical',action='store_true',help='Only for decks intended to have literal n/N folios')
    try:
        raise SystemExit(run(parser.parse_args()))
    except (ValueError, OSError, KeyError, RuntimeError) as exc:
        parser.error(str(exc))
