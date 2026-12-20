import copy,json,sys,shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from audit_public_assets import audit,digest
manifest=json.loads((ROOT/'docs/public-assets.json').read_text(encoding='utf-8'))
assert not audit(ROOT,manifest);print('PASS reviewed public asset inventory')
with TemporaryDirectory() as t:
    root=Path(t);shutil.copytree(ROOT/'examples',root/'examples')
    target=root/'examples/lesson/lesson.pptx'
    original=target.read_bytes(); rel='ppt/slides/_rels/slide1.xml.rels'
    def mutate(kind):
        target.write_bytes(original); temp=target.with_suffix('.tmp')
        with ZipFile(target) as src,ZipFile(temp,'w') as dst:
            for n in src.namelist():
                b=src.read(n)
                if kind=='external' and n==rel:b=b.replace(b'</Relationships>',b'<Relationship Id="rId999" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="https://example.invalid/" TargetMode="External"/></Relationships>')
                dst.writestr(n,b)
            if kind=='media':dst.writestr('ppt/media/unreviewed.png',b'unreviewed')
        temp.replace(target)
        return {x[0] for x in audit(root,manifest)}
    assert 'MEDIA_CHANGED' in mutate('media');print('PASS injected embedded media rejected')
    assert 'EXTERNAL_RELATIONSHIP' in mutate('external');print('PASS injected external relationship rejected')
    target.write_bytes(original);(root/'extra.png').write_bytes(b'unknown')
    assert 'UNREVIEWED_ASSET' in {x[0] for x in audit(root,manifest)};print('PASS unexpected standalone asset rejected')
print('4 public asset regression checks passed')
