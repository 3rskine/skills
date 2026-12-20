"""Check paired templates, semantic changes and independent role names."""
from pathlib import Path
from xml.etree import ElementTree as ET
from check_routes import load, rename, svg


def reject(run):
    try:
        run()
    except ValueError:
        return
    raise AssertionError('Accepted missing or inconsistent topology')


base=Path(__file__).resolve().parents[1]/'examples'
pairs=0
for en in base.rglob('*.en.json'):
    assert load(en)==load(en.with_name(en.name.replace('.en.json','.json')))
    pairs+=1
example='''<svg xmlns="http://www.w3.org/2000/svg">
<text data-node="lab">Lab</text><text data-node="vault">Vault</text><text data-node="desk">Desk</text>
<path d="M 8 2 H 48" marker-end="url(#tip)" data-flow="lab vault report approved"/>
<path d="M 8 8 H 48" marker-end="url(#tip)" data-flow="lab desk reading le:5:h"/>
</svg>'''
def read(s):
    return svg(ET.fromstring(s))
a=read(example)
assert a==read(example.replace('Lab','現場').replace('Vault','庫房'))
assert a!=read(example.replace('lab vault','desk vault'))
assert a!=read(example.replace('approved','pending'))
assert a!=read(example.replace('le:5:h','lt:5:h'))
assert a==rename(read(example.replace('lab','field')) ,{'nodes':{'field':'lab'}})
reject(lambda:rename(a,{'nodes':{'desk':'lab'}}))
for v in ('lt:5:h','le:5:s','le:6:h'):
    reject(lambda:rename(a,{'conditions':{'le:5:h':v}}))
for old,new in [('lab vault','lab other'),(' data-flow="lab vault report approved"',''),
                ('data-node="desk"','data-node="lab"'),('lab desk reading le:5:h','lab desk'),
                ('data-node="desk"','visibility="hidden" data-node="desk"')]:
    reject(lambda:read(example.replace(old,new)))
print('PASS',pairs,'template pairs. Detected changed producer, payload, boundary, unit, hidden node and unknown arrows.')
