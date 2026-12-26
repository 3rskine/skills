"""Verify a flat skills installation against a public GitHub commit or its ZIP.

No writes to an installation. No credentials, fallback paths, source execution or
user data transmission. The only network request is an optional public ZIP GET.
"""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path, PurePosixPath
import re
from stat import S_ISLNK
from urllib.request import urlopen
from zipfile import ZipFile, BadZipFile

FOLDERS=('visuals/icon-flowchart','documents/word-report','presentations/ppt-storytelling-pro',
         'documents/word-design','writing/humanizer','visuals/data-chart')
BILINGUAL=FOLDERS[:3]
LIMIT=128*1024**2


def checked_archive(blob, ref):
    """Inspect the full GitHub source archive in memory, without extraction."""
    if not re.fullmatch('[0-9a-f]{40}',ref):
        raise ValueError('Use a full commit ID from the skills repository')
    if len(blob)>LIMIT:
        raise ValueError('Unexpected download size')
    prefix=f'skills-{ref}/'
    index={}
    with ZipFile(io.BytesIO(blob)) as z:
        if sum(a.file_size for a in z.infolist())>LIMIT:
            raise ValueError('Unexpected unpacked size')
        for a in z.infolist():
            name=a.filename
            if (not name.startswith(prefix) or S_ISLNK(a.external_attr>>16) or
                    '..' in PurePosixPath(name).parts or '\\' in name or ':' in name or
                    PurePosixPath(name).as_posix()!=name.rstrip('/')):
                raise ValueError('Unexpected archive member '+name)
            if a.is_dir():
                continue
            for folder in FOLDERS:
                if name.startswith(prefix+folder+'/'):
                    key=name[len(prefix+folder.split('/')[0]+'/'):]
                    if key.casefold() in index:
                        raise ValueError('Duplicate archive path '+key)
                    index[key.casefold()]=(key,sha256(z.read(a)).hexdigest())
    for folder in FOLDERS:
        for doc in ('SKILL.md','guide.md','guide.zh-TW.md') if folder in BILINGUAL else ('SKILL.md',):
            name=folder.split('/')[-1]+'/'+doc
            if name.casefold() not in index:
                raise ValueError('Incomplete public archive. Missing '+name)
    return dict(index.values())


def local_files(directory, after=False, folders=FOLDERS):
    """Fail closed on redirected paths, including junctions under the skill root."""
    directory=directory.absolute()
    if not directory.is_dir() or directory.resolve()!=directory:
        raise ValueError('Use a real installation directory')
    result={}
    caches=[]
    def visit(p):
        if p.is_symlink() or p.resolve()!=p:
            raise ValueError('Redirected path '+p.name)
        if p.is_dir():
            for f in p.iterdir():
                visit(f)
        elif p.is_file():
            rel=p.relative_to(directory).as_posix()
            if after and p.parent.name=='__pycache__' and p.suffix=='.pyc':
                caches.append(rel)
            else:
                result[rel]=sha256(p.read_bytes()).hexdigest()
        else:
            raise ValueError('Missing or unsupported path '+p.name)
    for folder in folders:
        visit(directory/folder.split('/')[-1])
    return result,sorted(caches)


def verify(directory, blob, ref, after=False, skills=None):
    names=[f.split('/')[-1] for f in FOLDERS]
    if skills and set(skills)-set(names):
        raise ValueError('Unknown skill '+', '.join(sorted(set(skills)-set(names))))
    chosen=tuple(f for f,n in zip(FOLDERS,names) if not skills or n in skills)
    keep={f.split('/')[-1] for f in chosen}
    expected={k:v for k,v in checked_archive(blob,ref).items() if k.split('/')[0] in keep}
    got,caches=local_files(directory,after,chosen)
    different=sorted(k for k in expected.keys()|got.keys() if expected.get(k)!=got.get(k))
    return dict(status='MISMATCH' if different else 'MATCH',ref=ref,
                archive_sha256=sha256(blob).hexdigest(),differences=different,
                files=len(got),source_files=len(expected),generated_caches=caches,
                sha256=dict(sorted(got.items())))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('installation',type=Path)
    parser.add_argument('--ref',required=True,help='Full 40-character SHA for 3rskine/skills')
    parser.add_argument('--archive',type=Path,help='Use a saved codeload ZIP instead of downloading it')
    parser.add_argument('--after',action='store_true',help='Report generated Python caches separately after a run')
    parser.add_argument('--skill',action='append',help='Check only this skill; repeat for more. Default: all')
    parser.add_argument('--record',type=Path,help='Write a new manifest outside the installation')
    args=parser.parse_args()
    try:
        if not re.fullmatch('[0-9a-f]{40}',args.ref):
            parser.error('Use a full 40-character commit ID')
        if args.archive:
            blob=args.archive.read_bytes()
        else:
            with urlopen('https://codeload.github.com/3rskine/skills/zip/'+args.ref,timeout=60) as response:
                blob=response.read(LIMIT+1)
        report=verify(args.installation,blob,args.ref,args.after,args.skill)
        if args.record:
            if args.record.resolve().is_relative_to(args.installation.resolve()):
                parser.error('Keep verification records outside the installation')
            with args.record.open('x',encoding='utf-8') as dest:
                json.dump(report,dest,indent=2)
                dest.write('\n')
        del report['sha256']
        print(json.dumps(report,indent=2))
        return int(report['status']!='MATCH')
    except (ValueError,OSError,BadZipFile,KeyError) as exc:
        parser.error(str(exc))


if __name__=='__main__':
    raise SystemExit(main())
