"""Check paired templates, semantic changes and independent role names."""
from pathlib import Path
from xml.etree import ElementTree as ET
from check_routes import load, rename, svg, parallel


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

# The same actor may receive several alternatives, but that alone gives no order.
seq=example.replace('</svg>', '<path d="M48 8V2" marker-end="url(#tip)" data-flow="desk vault report cleared"/></svg>')
path=['lab','desk','vault']
ordered=seq.replace('<svg ', '<svg data-order="lab desk vault" ')
assert read(ordered)==svg(ET.fromstring(seq),[path])
reject(lambda:svg(ET.fromstring(example),[path]))
reject(lambda:svg(ET.fromstring(seq),[list(reversed(path))]))
reject(lambda:load(base/'library.json',[path]))
reject(lambda:read(ordered.replace('marker-end="url(#tip)" data-flow="desk','data-flow="desk')))
reject(lambda:read(ordered.replace('data-order="lab desk vault"','data-order="lab"')))
reject(lambda:read(ordered.replace('data-order="lab desk vault"','data-order="lab z"')))
reject(lambda:read(ordered.replace('d="M48 8V2"','display="none" d="M48 8V2"')))
reject(lambda:read(ordered.replace('d="M48 8V2"','style="marker-end:none" d="M48 8V2"')))
assert parallel(read(seq))==[]
assert parallel(read(seq.replace('desk vault report cleared','lab vault report cleared')))==[('lab','vault')]
assert svg(ET.fromstring(ordered.replace('marker-end="url(#tip)"','style="marker-end: url(#tip)"')))==read(seq)
print('PASS ordered cases, disconnected events, missing heads and parallel alternatives.')
