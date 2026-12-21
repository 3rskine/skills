"""Detect obsolete executable contracts and broken internal Markdown links."""
from pathlib import Path
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[1];n=0
def ok(x,label):
 global n
 assert x,label;n+=1;print('PASS',label)
for f in ('scripts/validate_depth.py','scripts/plan_v4.py','templates/depth-contract.json','templates/lesson-v4.json','templates/lesson.json','templates/plan-example.json','examples/product-proposal/routes.json','examples/product-proposal/depth-contract.json'):
 ok(not (ROOT/f).exists(),f+' retired')
for p in ROOT.rglob('*.md'):
 if p.name=='CHANGELOG.md':continue
 for m in re.finditer(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  target=m[1].split('#',1)[0];
  if not target or ':' in target or target.startswith('/') or ' ' in target:continue
  assert (p.parent/target).exists(),(p.relative_to(ROOT),target)
ok(True,'Markdown local links resolve')
ok('version: \'1.0.0\'' in (ROOT/'SKILL.md').read_text(encoding='utf-8'),'skill version')
for p in ROOT.rglob('plan.json'):ok(json.loads(p.read_text(encoding='utf-8'))['version']==5,p.relative_to(ROOT).as_posix())
print(n,'package checks passed')
