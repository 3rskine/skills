"""Rebuild a Traditional Chinese teaching deck from its distributed editable original.

Use --proof-copy for the first Fieldwork render only. Export physical slides 3,
5 and 7 to PNG from that copy. Pass those exports via --thumbs to finalize.
The source deck, topic, slide order and link targets are specific to this example.
"""
import argparse
from collections import Counter
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

from audit_pptx import inspect_deck
from validate_plan import validate

STEMS = {
    'lesson': 'lesson',
    'mechanism': 'mechanism',
    'visual': 'visual-workshop',
    'product-proposal': 'Fieldwork_Multi_Depth_Proposal',
}
SOURCE = Path(__file__).resolve().parents[1] / 'examples'
THUMBNAILS = {f'ppt/media/image{i}.png': n for i, n in enumerate((3, 5, 7), 1)}
FONT = 'Microsoft JhengHei'


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def translate_xml(raw, glossary, counts):
    from lxml import etree as ET
    xml = ET.fromstring(raw, ET.XMLParser(resolve_entities=False, no_network=True))
    a = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
    for obj in xml.iter():
        if obj.tag == a + 't':
            source = obj.text or ''
            if source not in glossary:
                if re.search('[A-Za-z]{2,}', source):
                    raise ValueError('Review new text in the source: ' + source)
                continue
            counts[source] += 1
            obj.text = glossary[source]
            if not re.search('[\u3400-\u9fff]', obj.text):
                continue
            parent = obj.getparent()
            if parent.tag not in (a+'r', a+'fld'):
                continue
            rpr = parent.find(a+'rPr')
            if rpr is None:
                rpr = ET.Element(a+'rPr')
                parent.insert(0, rpr)
            rpr.set('lang', 'zh-TW')
            # Keep typefaces in DrawingML schema order, before any click action.
            for tag in ('latin', 'ea'):
                face = rpr.find(a+tag)
                if face is None:
                    face = ET.Element(a+tag)
                    later = [a+x for x in ('cs','sym','hlinkClick','hlinkMouseOver','rtl','extLst')]
                    if tag == 'latin':
                        later.append(a+'ea')
                    index = next((i for i,x in enumerate(rpr) if x.tag in later), len(rpr))
                    rpr.insert(index, face)
                face.set('typeface', FONT)
                for attr in ('panose', 'pitchFamily', 'charset'):
                    face.attrib.pop(attr, None)
        elif obj.get('descr') in glossary:
            key = obj.get('descr')
            counts[key] += 1
            obj.set('descr', glossary[key])
        elif str(obj.tag).endswith('}section') and obj.get('name') in glossary:
            key = obj.get('name')
            counts[key] += 1
            obj.set('name', glossary[key])
    return ET.tostring(xml, encoding='UTF-8', xml_declaration=True, standalone=True)


def build(case, dest, thumbs=None, proof_copy=False):
    folder = SOURCE / case
    original = folder / (STEMS[case]+'.pptx')
    interactive = case == 'product-proposal'
    if interactive:
        if (thumbs is not None) == proof_copy:
            raise ValueError('Choose --proof-copy to prepare a draft or --thumbs DIR for final slide previews.')
    elif thumbs or proof_copy:
        raise ValueError('Only the product proposal uses these thumbnail options.')
    glossary = load(folder / 'labels.zh-TW.json')
    counts = Counter()
    stream = BytesIO()
    with ZipFile(original) as source, ZipFile(stream, 'w') as result:
        for item in source.infolist():
            name = item.filename
            raw = source.read(name)
            if name == 'ppt/presentation.xml' or re.fullmatch(
                    r'ppt/(slides/slide|notesSlides/notesSlide)\d+\.xml', name):
                raw = translate_xml(raw, glossary, counts)
            if interactive and name in THUMBNAILS and thumbs:
                raw = (thumbs / f'slide-{THUMBNAILS[name]}.png').read_bytes()
                w, h = (int.from_bytes(raw[i:i+4], 'big') for i in (16,20))
                if (not raw.startswith(b'\x89PNG\r\n\x1a\n') or w < 800 or h < 450
                        or abs(w/h - 16/9) > .01):
                    raise ValueError('Supply a real, full 16:9 PNG export for ' + name)
            result.writestr(item, raw)
    missing = set(glossary) - set(counts)
    if missing:
        raise ValueError('Unmatched source strings: ' + repr(sorted(missing)))
    plan = folder / 'plan.zh-TW.json'
    if plan.exists():
        content = load(plan)
        issues = validate(content)['issues']
        if not issues:
            stream.seek(0)
            issues = inspect_deck(stream, True, plan=content)['issues']
        if issues:
            raise ValueError(issues)
    with dest.open('xb') as f:
        f.write(stream.getvalue())
    if proof_copy:
        print('PREVIEW ONLY: thumbnail images still show the source language.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', choices=STEMS)
    parser.add_argument('output', type=Path)
    parser.add_argument('--thumbs', type=Path)
    parser.add_argument('--proof-copy', action='store_true')
    args = parser.parse_args()
    try:
        build(args.case, args.output, args.thumbs, args.proof_copy)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
