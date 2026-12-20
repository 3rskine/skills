"""Mutation tests for cross-reference, caption scope and packaged benchmarks."""
from pathlib import Path
import hashlib
import sys
import tempfile
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import check_references as refs
import studies


def run(captions, claim):
    rows=[(i+1,'Caption','',s) for i,s in enumerate(captions)]
    rows.append((len(rows)+1,'Normal','',claim))
    return refs.inspect(rows)


for caps,right,wrong in [
    (['Figure 2. Queue latency','Figure 6. Site costs'],
     'Figure 2 shows response time. Figure 6 gives costs.',
     'Figure 6 shows response time.'),
    (['圖 2　等候時間與延遲','圖 6　站點成本'],
     '圖 2 顯示延遲。圖 6 列出成本。','圖 6 顯示延遲。'),
    (['Table 2. Trip distance','Table 6. Fuel costs'],
     'The longest trip (Table 2) had the highest cost (Table 6).',
     'Table 6 lists the longest trip.'),
]:
    assert run(caps,wrong)['issues'][0]['code']=='CHECK_QUANTITY'
    assert not run(caps,right)['issues'],run(caps,right)

a=run(['圖 2　工作流程','圖 2　時間'], '請見圖 8。')
assert {x['code'] for x in a['issues']}=={'UNRESOLVED','DUPLICATE_CAPTION'}
assert run([], 'Error! Reference source not found.')['issues'][0]['code']=='BROKEN_FIELD'
assert not run([], 'There are five inputs.')['issues']
assert run(['Figure 3-2. Trial'], 'As shown in Fig. 3-2, the run completed.')['references'][0]['destinations']==[1]
assert run(['Figure 1. Map','Figure 2. Same extent as Figure 1.'],'')['references'][0]['id']=='figure:1'
assert run(['Figure 1. Control'], 'Figure 2 shows the control.')['issues'][0]['code']=='UNRESOLVED'

with tempfile.TemporaryDirectory() as folder:
    p=Path(folder)/'test.docx'
    with ZipFile(p,'w') as doc:
        doc.writestr('word/document.xml','''<w:document xmlns:w="urn:w"><w:body>
        <w:p><w:pPr><w:pStyle w:val="Caption"/></w:pPr><w:r><w:t>圖 1　數量</w:t></w:r></w:p>
        <w:p><w:del><w:r><w:t>圖 7</w:t></w:r></w:del><w:r><w:t>如圖</w:t></w:r><w:r><w:t> 1 所示。</w:t></w:r></w:p>
        </w:body></w:document>'''.encode('utf8'))
    a=refs.audit(p)
    assert a['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
    assert len(a['references'])==1 and not a['issues']

    def file(name,value):
        dest=Path(folder)/name
        with ZipFile(dest,'w') as package:
            package.writestr('word/document.xml',('<w:document xmlns:w="w"><w:body><w:p><w:r><w:t>'+value+
                             '</w:t></w:r></w:p></w:body></w:document>').encode())
        return dest
    first=file('first.docx','總共 1,215.60 美元，3 公里，−62 dBm，7 天，14.0%')
    second=file('second.docx','US$1,215.6 over 3 km. -62 dBm, 7 days and 14%')
    q=refs.compare_quantities(first,second)
    assert not q['first_only'] and not q['second_only'] and len(q['shared'])==5, q
    drift=file('third.docx','US$1,216 over 3 km. -62 dB, 7 days and 14%')
    assert set(refs.compare_quantities(first,drift)['first_only'])=={'1215.6 USD','-62 dBm'}

    for lang in studies.LANGUAGES:
        for k in studies.KEYS:
            assert studies.resolve(k,lang).is_file()
    # The lookup must not read a newer or similarly named copy elsewhere.
    studies.ROOT=Path(folder)
    (studies.ROOT/'en').mkdir()
    (studies.ROOT/'en/01.png').write_bytes(b'changed')
    (studies.ROOT/'index.json').write_text('{"en/01.png":{"sha256":"changed","source":"synthetic"}}')
    for k in ('01','02','../en/01','unknown'):
        try:
            studies.resolve(k,'en')
        except ValueError:
            continue
        raise AssertionError('Missing or modified reference accepted')
print('PASS semantic cue conflicts, fields, missing and duplicate destinations, isolated reference lookup')
