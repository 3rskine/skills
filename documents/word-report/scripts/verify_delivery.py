"""Audit the actual draft and final PDFs, including an absent review directory.

Exit 0 = matching files and review records. Exit 1 = review needed, exit 2 = unusable input.
Does not infer whether an unchanged illustration is appropriate.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import subprocess
import sys
import pymupdf as pdf

from report_proof import read_records, sha


def inventory(path):
    items = []
    with pdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or not len(doc):
            raise ValueError('Supply a readable PDF with at least one page.')
        for page_number, page in enumerate(doc, 1):
            seen = set()
            for image in page.get_image_info(hashes=True):
                rect = pdf.Rect(image['bbox'])
                if page.rotation:
                    rect = rect * page.rotation_matrix
                rect = rect & page.rect
                key = tuple(round(n, 1) for n in rect), image['digest'].hex()
                if rect.is_empty or key in seen:
                    continue
                seen.add(key)
                items.append((page_number, key[1]))
        return len(doc), items


def verify(source, final, work, counts):
    npages, old = inventory(source)
    nnew, new = inventory(final)
    pages = defaultdict(set)
    for pg, digest in old:
        pages[digest].add(pg)
    repeats = [dict(after=p, before=sorted(pages[k])) for p, k in new if k in pages]
    output = dict(status='REVIEW_REQUIRED', pages=[npages,nnew], raster_candidates=[len(old), len(new)],
                  reused_occurrences=len(repeats), occurrences=repeats,
                  check='Compare every reused graphic against what the reader must decide. Include native shapes and composite figures separately.')
    if not work or not work.is_dir() or not (work/'figures.csv').is_file() or not (work/'pages.csv').is_file():
        output['reason'] = 'MISSING_EVIDENCE'
        output['action'] = 'Run report_proof.py for both PDFs. A page list alone cannot verify unchanged illustrations.'
        return output
    records = read_records(work)
    if [(r['phase'],r['hash']) for r in records] != [('before',sha(source)),('after',sha(final))]:
        output['reason'] = 'DIFFERENT_PDFS'
        return output
    output['native_reference_checks']=[bool(r.get('native')) for r in records]
    output['reference_language']=records[0].get('language','en')
    if counts is None:
        output['reason'] = 'INDEPENDENT_COUNTS_REQUIRED'
        return output
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('report_proof.py')),
                             'check', str(work), '--counts', *map(str, counts)], capture_output=True)
    if result.returncode:
        output['reason'] = 'INCOMPLETE_OR_STALE'
        output['detail'] = result.stderr.decode('utf8','replace')[:1600]
        return output
    output['status'] = 'RECORDS_MATCH'
    output['limits'] = 'Counts, file identities and records only. This does not certify meaning or quality.'
    return output


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('before',type=Path)
    cli.add_argument('after',type=Path)
    cli.add_argument('--work',type=Path)
    cli.add_argument('--counts',nargs=2,type=int,metavar=('BEFORE','AFTER'))
    args = cli.parse_args()
    try:
        result = verify(args.before,args.after,args.work,args.counts)
    except (RuntimeError,OSError,ValueError,KeyError,TypeError) as error:
        cli.error(str(error))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result['status']=='RECORDS_MATCH' else 1)
