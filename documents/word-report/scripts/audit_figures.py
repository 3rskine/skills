import argparse,csv,hashlib,subprocess,sys
from pathlib import Path
import pymupdf as pdf

p=argparse.ArgumentParser()
p.add_argument('csv',type=Path)
p.add_argument('dest',type=Path)
p.add_argument('--check',action='store_true')
a=p.parse_args()
a.dest.mkdir(parents=True,exist_ok=True)
root=Path(__file__).resolve().parent
rows=list(csv.DictReader(a.csv.read_text(encoding='utf-8-sig').splitlines()))
if not rows: p.error('empty inventory')
seen=set()
for r in rows:
    key=(r['phase'],r['page'],r['id'])
    ref=r['ref'].zfill(2)
    if key in seen or not all(key) or key[0] not in ('before','after') or ref not in ('01','02','03','04','05','06','07'): p.error(str(key))
    seen.add(key)
    src=a.csv.parent/r['image']
    base=next((root.parent/'assets/visual-references').glob(ref+'-*.png'))
    digest=hashlib.sha256(base.read_bytes()+src.read_bytes()).hexdigest()
    out=a.dest/(ref+'-'+digest[:16]+'.png')
    if a.check and (not out.exists() or not r['review'].strip()): p.error('missing comparison or review '+str(key))
    if not out.exists(): subprocess.run([sys.executable,str(root/'compare_visual.py'),ref,str(src),str(out)],check=True)
    pdf.Pixmap(str(out))
    r.update(pair=out.name,sha256=digest)
with (a.dest/'index.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows),'entries',len(set(r['pair'] for r in rows)),'pairs')
