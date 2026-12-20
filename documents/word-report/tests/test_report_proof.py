"""Test automated evidence checks with synthetic fixtures. No human-review claim."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import pymupdf as pdf

root=Path(__file__).resolve().parents[1]
script=root/'scripts/report_proof.py'
example=root/'examples/coast/coast.pdf'


def call(*argv, reject=None):
    proc=subprocess.run([sys.executable,str(script),*map(str,argv)],capture_output=True)
    if reject is None:
        assert proc.returncode==0,proc.stderr
    else:
        assert proc.returncode!=0 and reject in proc.stderr.decode('utf-8',errors='replace'),proc.stderr


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as src:
        return list(csv.DictReader(src))


def write(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as dst:
        obj=csv.DictWriter(dst,fieldnames=list(rows[0]))
        obj.writeheader()
        obj.writerows(rows)


with TemporaryDirectory() as folder:
    base=Path(folder)
    work=base/'proof'
    with pdf.open(example) as d:
        d.select([1,0])
        d.save(base/'permuted.pdf')
    call('before',example,work)
    call('after',base/'permuted.pdf',work)
    pages,figs=work/'pages.csv',work/'figures.csv'
    inventory=read(figs)
    assert len(read(pages))==len(inventory)==4
    call('pairs',work,reject='needs a decision')
    for r in inventory:
        r['decision']='keep' if r['phase']=='before' else 'kept'
        r['reason']='Synthetic fixture for verifying unchanged image hashes'
        r['ref']='01' if (r['phase'],r['page']) in [('before','2'),('after','1')] else '04'
    inventory[1]['decision']='redraw'
    write(figs,inventory)
    call('pairs',work,reject='reuses a figure marked redraw')
    inventory[1]['decision']='keep'
    inventory[-1]['decision']='new'
    write(figs,inventory)
    call('pairs',work,reject='marked new/redrawn')
    inventory[-1]['decision']='kept'
    write(figs,inventory)
    call('pairs',work)
    final=('check',work,'--counts',2,2)
    call(*final,reject='missing question')
    listing=read(pages)
    for row in listing:
        for field in ('flow','data','result','question'):
            row[field]='Synthetic regression fixture for '+field
    write(pages,listing)
    call(*final,reject='needs a distinct visual challenge')
    for row in inventory:
        row['probe']='Which threshold can be located on the chart? Synthetic test.'
        row['finding']='visible'
    inventory[0]['finding']='missing'
    write(figs,inventory)
    call(*final,reject='unresolved visual challenge')
    inventory[0]['finding']='visible'
    inventory[-1]['finding']='missing'
    write(figs,inventory)
    call(*final,reject='unresolved visual challenge')
    inventory[-1]['finding']='visible'
    write(figs,inventory)
    call(*final,reject='Missing visual observations')
    for row in inventory:
        row['review']='Synthetic test record, never a visual inspection.'
    write(figs,inventory)
    call(*final)
    call('check',work,'--counts',2,1,reject='Expected independent counts')
    write(figs,inventory[:-1])
    call(*final,reject='missing or replaced')
    write(figs,inventory)
    (work/'before/page-001.png').write_bytes(b'altered')
    call(*final,reject='page 1 missing or replaced')
    call('after',example,work,reject='fresh work folder')
print('PASS Report proof rejects missing rows, uninspected pages, unresolved challenges, false redraws, reused images, stale files and workspace collisions')
