"""Rebuild the two English decision examples from shared PowerPoint geometry and localized text.

Requires python-pptx 1.x. Use the case's build.py to recreate the underlying zh-TW geometry.
The content and plan are specific to these examples, never a source for production data.
"""
import argparse
import json
from pathlib import Path
import re
from zipfile import ZipFile
from io import BytesIO
from xml.etree import ElementTree as ET
from pptx import Presentation
from pptx.util import Pt
from validate_plan import validate
from audit_pptx import inspect_deck

ROOT = Path(__file__).resolve().parents[1]


def objects(shapes):
    for obj in shapes:
        yield obj
        if hasattr(obj,'shapes'):
            yield from objects(obj.shapes)


def build(case, output):
    if output.suffix.lower() != '.pptx' or output.exists():
        raise ValueError('Use a new .pptx path')
    directory=ROOT/'examples'/case
    load=lambda name: json.loads((directory/name).read_text(encoding='utf8'))
    plan=load('plan.en.json')
    labels=load('labels.en.json')
    if validate(plan)['issues']:
        raise ValueError('Check the English plan before exporting')
    deck=Presentation(directory/(case+'.pptx'))
    deck.core_properties.title=labels['title']
    if not len(deck.slides)==len(plan['pages'])==len(labels['slides']):
        raise ValueError('Slide count mismatch')
    for page, slide, visit in zip(labels['slides'],deck.slides,plan['routes'][0]['visits']):
        seen=set()
        for obj in objects(slide.shapes):
            if obj.name not in page:
                continue
            if obj.name in seen:
                raise ValueError('Ambiguous slide object '+obj.name)
            seen.add(obj.name)
            info=page[obj.name]
            if 'alt' in info:
                obj._element.xpath('./*/p:cNvPr')[0].set('descr',info['alt'])
            if 'text' in info:
                runs=[r for p in obj.text_frame.paragraphs for r in p.runs]
                if len(runs)!=1:
                    raise ValueError('Verify styled runs on '+obj.name)
                run=runs[0]
                run.text=info['text']
                run.font.name='Arial'
                run._r.get_or_add_rPr().set('lang','en-US')
                if 'size' in info:
                    run.font.size=Pt(info['size'])
                for name in ('left','top','width','height'):
                    if name in info:
                        setattr(obj,name,Pt(info[name]))
        if seen!=set(page):
            raise ValueError('Missing shapes '+str(set(page)-seen))
        slide.notes_slide.notes_text_frame.text=(
            visit['say']+'\n\n'+visit['cue']+f"\nPlan   {visit['seconds']} seconds. Fictional example.")
    stream=BytesIO()
    deck.save(stream)
    with ZipFile(stream) as z:
        for n in z.namelist():
            if n.startswith(('ppt/slides/slide','ppt/notesSlides/notesSlide')) and n.endswith('.xml'):
                xml=ET.fromstring(z.read(n))
                body=''.join(xml.itertext())+' '.join(x.get('descr','') for x in xml.iter())
                if re.search('[一-鿿]',body):
                    raise ValueError('Untranslated visible label, description or notes on '+n)
    stream.seek(0)
    issues=inspect_deck(stream,True,plan=plan)['issues']
    if issues:
        raise ValueError(issues)
    with output.open('xb') as fp:
        fp.write(stream.getvalue())


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('case',choices=('coast','seats'))
    ap.add_argument('output',type=Path)
    args=ap.parse_args()
    build(args.case,args.output)
