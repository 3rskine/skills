"""Use a synthetic miniature distribution to check unexpected file handling."""
import io
from pathlib import Path
import tempfile
from zipfile import ZipFile
from verify_install import FOLDERS,verify

commit='a'*40
data=io.BytesIO()
with tempfile.TemporaryDirectory() as d:
    root=Path(d).resolve()
    with ZipFile(data,'w') as out:
        out.writestr('skills-'+commit+'/',b'')
        for path in FOLDERS:
            folder=root/path.split('/')[-1]
            folder.mkdir()
            for name in ('SKILL.md','guide.md','guide.zh-TW.md','figure.png'):
                (folder/name).write_text(name)
                out.writestr('skills-'+commit+'/'+path+'/'+name,name)
    blob=data.getvalue()
    assert verify(root,blob,commit)['status']=='MATCH'
    assert verify(root,blob,commit,skills=['humanizer'])['files']==4
    extra=folder/'unlisted.png'
    extra.write_bytes(b'extra')
    assert verify(root,blob,commit)['status']=='MISMATCH'
    extra.unlink()
    stale=folder/'figure.png'
    stale.write_bytes(b'changed')
    assert verify(root,blob,commit)['status']=='MISMATCH'
    stale.unlink()
    assert verify(root,blob,commit)['status']=='MISMATCH'
    stale.write_bytes(b'figure.png')
    cache=folder/'__pycache__'
    cache.mkdir()
    (cache/'demo.cpython-312.pyc').write_bytes(b'example')
    assert verify(root,blob,commit)['status']=='MISMATCH'
    report=verify(root,blob,commit,after=True)
    assert report['status']=='MATCH' and len(report['generated_caches'])==1
    (cache/'photo.png').write_bytes(b'surprise')
    assert verify(root,blob,commit,after=True)['status']=='MISMATCH'
    try:
        verify(root,blob,'b'*40)
    except ValueError:
        pass
    else:
        raise AssertionError('Bad reference accepted')
print('PASS missing, changed, extra, cached and mismatched archive checks')
