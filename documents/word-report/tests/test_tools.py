"""Local tests for factual comparisons, figure inventories and the distributed Word example."""
import csv
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import pymupdf as pdf
from docx import Document

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0,str(ROOT/'scripts'))
from check_content import compare

for tag in ['business','policy','qualitative','research','engineering']:
    original = HERE/(tag+'0.docx')
    result = compare(original,HERE/(tag+'1.docx'))
    assert result['removed_clauses'] and result['added_clauses'],tag
    assert not any(compare(original,original).values())
    if tag!='qualitative':
        assert result['removed'],tag
print('PASS Five original pairs and self comparisons')
sample = ROOT/'examples/coast'
word = sample/'coast.docx'
with ZipFile(word) as z:
    xml=ET.fromstring(z.read('word/document.xml'))
    assert len(xml.findall('.//{*}tbl'))==len(xml.findall('.//{*}tblHeader'))==2
    alts=[n.get('descr') for n in xml.findall('.//{*}docPr')]
    assert len(alts)==2 and all(alts)
    assert z.read('word/media/image2.png')==(sample/'transmission.png').read_bytes()
    assert not any(b'TargetMode="External"' in z.read(f) for f in z.namelist() if f.endswith('.rels'))
table = Document(word).tables[0]
assert [cell.text for cell in table.rows[-1].cells]==['全網','360','300','60','360','83.3%']
for col in range(1,5):
    assert sum(int(row.cells[col].text) for row in table.rows[1:-1])==int(table.rows[-1].cells[col].text)
with pdf.open(sample/'coast.pdf') as doc:
    assert len(doc)==2
    assert '83.3%' in doc[0].get_text() and '09:07' in doc[1].get_text()
print('PASS Native tables, totals, alt text and companion PDF')
with TemporaryDirectory() as tmp:
    work=Path(tmp)
    paths=[]
    for i in range(2):
        doc=Document()
        tab=doc.add_table(rows=2,cols=2)
        for j in range(2):
            tab.rows[j].cells[0].text=['North','South'][j]
            tab.rows[j].cells[1].text=['12','45'][j^i]
        doc.add_paragraph(['甲表示，支持','乙表示，支持'][i])
        doc.add_paragraph(['乙表示，反對','甲表示，反對'][i])
        paths.append(work/f'{i}.docx')
        doc.save(paths[-1])
    comp=compare(*paths)
    assert not comp['removed'] and not comp['removed_clauses']
    assert len(comp['removed_rows'])==len(comp['removed_sentences'])==2
    print('PASS Reassigned table values and speakers with identical token counts')
    src=work/'figure.png'
    shutil.copyfile(sample/'transmission.png',src)
    dest=work/'evidence'
    inventory=work/'figures.csv'
    fields=['phase','page','id','ref','image','review']
    def write(review='',count=2):
        with inventory.open('w',encoding='utf8',newline='') as f:
            w=csv.writer(f)
            w.writerow(fields)
            for phase in ['before','after'][:count]:
                w.writerow([phase,2,'f2','01',src.name,review])
    def call(passes,*flags):
        r=subprocess.run([sys.executable,str(ROOT/'scripts/audit_figures.py'),str(inventory),str(dest),*flags],
                         capture_output=True)
        assert (r.returncode==0)==passes,(r.stdout,r.stderr)
    write()
    call(True)
    assert len(list(dest.glob('*.png')))==1
    check=['--check','--expected-before','1','--expected-after','1']
    call(False,*check)
    write('pass')
    call(False,*check)
    # Synthetic test fixture, not a human review.
    review='Fixture only. Distinct roles and labelled branches lead to one receiving service.'
    write(review)
    index=(dest/'index.csv').read_bytes()
    call(True,*check)
    assert index==(dest/'index.csv').read_bytes()
    call(False,'--check','--expected-before','2')
    write(review,1)
    call(False,'--check')
    write(review)
    saved=src.read_bytes()
    src.write_bytes((sample/'preview.png').read_bytes())
    call(False,*check)
    call(False)
    src.write_bytes(saved)
    pair=next(dest.glob('*.png'))
    pair.write_bytes(saved)
    call(False,*check)
    print('PASS Pair reuse, read-only checks and seven rejected stale, incomplete or mismatched reviews')
