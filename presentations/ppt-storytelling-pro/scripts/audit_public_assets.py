"""Fail closed on changes to reviewed public binary assets. No authorization inference."""
import argparse,json,hashlib
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
SUFFIXES={'.pptx','.png','.jpg','.jpeg','.gif','.svg','.webp','.pdf','.zip','.mp4','.wav','.docx','.xlsx','.ttf','.otf','.bmp','.tif','.tiff'}
def digest(x):return hashlib.sha256(x).hexdigest()
def deck_inventory(p):
    with ZipFile(p) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('duplicate archive member')
        media={}; parts={}; external=[]; hidden=[]; metadata={}
        for n in names:
            if n.endswith('/'):continue
            data=z.read(n); parts[n]=digest(data)
            if n.startswith('ppt/media/'):media[n]=parts[n]
            if n.endswith('.rels') or (n.endswith('.xml') and n.startswith(('ppt/slides/','docProps/'))):
                if b'<!DOCTYPE' in data.upper() or b'<!ENTITY' in data.upper():raise ValueError('unsupported DTD')
                x=ET.fromstring(data)
                if n.endswith('.rels'):
                    external.extend({'part':n,'id':r.get('Id'),'target':r.get('Target')} for r in x if r.get('TargetMode','').lower()=='external')
                elif n.startswith('ppt/slides/'):
                    if x.get('show') in ('0','false'):hidden.append(n)
                    hidden.extend(n+':'+str(e.get('name')) for e in x.iter() if e.tag.rsplit('}',1)[-1]=='cNvPr' and e.get('hidden') in ('1','true'))
                elif n.startswith('docProps/'):
                    metadata[n]=parts[n]
        return dict(parts=parts,media=media,external=external,hidden=hidden,metadata=metadata,notes_parts={n:v for n,v in parts.items() if n.startswith('ppt/notesSlides/')})
def audit(root,manifest):
    issues=[]
    entries=manifest['assets']; found={p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file() and p.suffix.lower() in SUFFIXES and not any(v in ('.git','.venv','__pycache__') for v in p.relative_to(root).parts)}
    for n in sorted(set(found)-set(entries)):issues.append(('UNREVIEWED_ASSET',n))
    for n in sorted(set(entries)-set(found)):issues.append(('MISSING_ASSET',n))
    for n in sorted(set(entries)&set(found)):
        p=found[n];e=entries[n]
        if digest(p.read_bytes())!=e['sha256']:issues.append(('ASSET_HASH',n))
        if not e.get('source') or not e.get('rights_status'):issues.append(('PROVENANCE_MISSING',n))
        if p.suffix.lower()=='.pptx':
            try:
                inv=deck_inventory(p); old=e['pptx']
                if inv['external']:issues.append(('EXTERNAL_RELATIONSHIP',n))
                if inv['hidden']!=old['hidden']:issues.append(('HIDDEN_CHANGED',n))
                if inv['media']!=old['media']:issues.append(('MEDIA_CHANGED',n))
                if inv['parts']!=old['parts']:issues.append(('PPTX_PART_CHANGED',n))
            except (ValueError,KeyError,ET.ParseError,OSError) as exc:issues.append(('PPTX_INVENTORY_ERROR',f'{n}: {exc}'))
    return issues
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--manifest',type=Path,default=ROOT/'docs/public-assets.json');a=ap.parse_args()
    issues=audit(a.root,json.loads(a.manifest.read_text())); print(json.dumps({'status':'FAIL' if issues else 'PASS','issues':issues,'scope':'Approved binary inventory and OOXML parts; human rights, text privacy and visible state review remain necessary.'},indent=2));raise SystemExit(bool(issues))
