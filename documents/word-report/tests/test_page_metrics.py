"""Exercise page measures and both editable examples."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,json
import pymupdf as pdf
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from page_metrics import inspect
for tag in ('atlas','atlas.zh-TW'):
    folder=ROOT/'examples/editorial'
    r=inspect(folder/(tag+'.pdf'),folder/(tag+'.docx'))
    saved=json.loads((folder/(tag+'.json')).read_text(encoding='utf8'))
    assert r['pdf_sha256']==saved['pdf_sha256'] and r['docx_sha256']==saved['docx_sha256']
    assert len(r['pages'])==4
    assert abs(r['section_layouts'][0]['usable_mm']-170)<.2
    assert abs(r['table_grids_mm'][0][0]-59)<.2
    assert 16<r['pages'][1]['image_box_pct']<18
    assert all(p['modal_pt']==12 and p['max_to_mode']>2 for p in r['pages'])
with TemporaryDirectory() as d:
    f=Path(d)/'test.pdf'
    report=pdf.open()
    report.new_page()
    page=report.new_page()
    page.insert_text((50,80),'small text',fontsize=8)
    report.save(f)
    blank,small=inspect(f)['pages']
    assert blank['free_layout_pct']==100 and blank['modal_pt'] is None
    assert 'check_small_text' in small['review'] and 'check_page_end' in small['review']
print('PASS blank, small text, two atlas exports, table grids and embedded figure area')
