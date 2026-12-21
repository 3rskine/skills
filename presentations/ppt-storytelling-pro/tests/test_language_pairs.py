"""Exercise the distributed decks in English and Traditional Chinese, using just Python."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from audit_pptx import inspect_deck
from build_zh import STEMS, THUMBNAILS
from presenter_playbook import render, render_file
from validate_plan import validate

CASES = {
    'photo-hubs': (14, {'30s': 27, '2min': 111, '5min': 261}),
    'seats': (3, {'brief': 55}),
    'coast': (4, {'brief': 90}),
    'lesson': (6, {'lesson': 79}),
    'product-proposal': (10, {'30s': 27, '2min': 111, '5min': 251}),
    'mechanism': (7, None),
    'visual': (4, None),
}


def read(p):
    return p.read_text(encoding='utf-8-sig')


def data(p):
    return json.loads(read(p))


def contract(plan):
    return (plan['version'], plan['contract'], plan['instances'],
            [(p['id'], p['chapter'], p['role'], p['clicks']) for p in plan['pages']],
            [(r['id'], r['kind'], r['limit_seconds'], r['reserve_seconds'],
              [(v['id'], v['page'], v['frames'], v['seconds'], v['action'], v['target'])
               for v in r['visits']]) for r in plan['routes']])


def marks(deck, n, zh):
    shapes = []
    with ZipFile(deck) as z:
        for i in range(1, n + 1):
            slide = ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
            notes = ET.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml'))
            for panel in (slide, notes):
                words = ' '.join(t.text or '' for t in panel.iterfind('.//{*}t'))
                assert bool(re.search('[\u3400-\u9fff]', words)) == zh, (deck.name, i, words[:30])
            shapes.append(Counter(p.get('prst') for p in slide.findall('.//{*}prstGeom')))
    return shapes


def test_speaking(folder, plan_path, plan, deck, scan, zh, times):
    report = validate(plan)
    assert not report['issues'] and report['route_seconds'] == times, plan_path
    notes = folder / ('speaker-notes.zh-TW.md' if zh else 'speaker-notes.md')
    assert read(notes).split('\n\n', 1)[1].strip() == render_file(plan_path, 'auto', deck).strip(), notes
    ids = [p['slide_id'] for p in scan['pages']]
    if all('slide_id' in p for p in plan['pages']):
        try:
            render(plan, slide_ids=ids[::-1])
        except ValueError as exc:
            assert 'Slide ID differs' in str(exc)
        else:
            raise AssertionError('Reversed slide IDs were silently accepted')
    if folder.name == 'lesson':
        template = 'presentation-plan.zh-TW.json' if zh else 'presentation-plan.json'
        assert data(ROOT / 'templates' / template) == plan
    if folder.name == 'seats':
        script = 'author.py' if zh else 'author.en.py'
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'rebuilt.json'
            subprocess.run([sys.executable, '-B', str(folder / script), str(dest)], check=True)
            assert data(dest) == plan, script


def check():
    files = dict(STEMS, **{'photo-hubs': 'Fieldwork'})
    for name, (n, times) in CASES.items():
        folder = ROOT / 'examples' / name
        baseline = None
        for zh in (False, True):
            ext = ('.zh-TW' if zh else '') if name in files else ('' if zh else '.en')
            deck = folder / (files.get(name, name) + ext + '.pptx')
            plan_path = folder / ('plan' + ext + '.json')
            plan = data(plan_path) if times else None
            audit = inspect_deck(deck, bool(plan), plan=plan)
            assert (audit['physical_count'] == audit['notes_count'] == n
                    and not audit['issues']), (deck.name, audit['issues'])
            if times:
                test_speaking(folder, plan_path, plan, deck, audit, zh, times)
            if name == 'photo-hubs':
                assert [(e['from'], e['to'], e['return_attr']) for e in audit['zooms']] == [(2, [5], '1'), (2, [8], '1'), (2, [11], '1'), (3, [4,5,6], '1'), (3, [7,8,9], '1'), (3, [10,11,12,13], '1')]
                bad = data(plan_path)
                bad['hubs'][0]['anchors'][0]['slide_target'] = 'S08'
                assert 'HUB_SLIDE_TARGET' in str(validate(bad)['issues'])
            signature = (contract(plan) if plan else None, marks(deck, n, zh), audit['zooms'],
                         [(p['slide_id'], p['hidden'], p['click_groups']) for p in audit['pages']])
            if zh:
                assert signature == baseline, 'Editability, slide order or navigation changed in ' + name
                if name == 'product-proposal':
                    assert len(audit['zooms']) == 6
                    with ZipFile(english) as en, ZipFile(deck) as translated:
                        for part in THUMBNAILS:
                            assert en.read(part) != translated.read(part), 'Old thumbnail: ' + part
            else:
                baseline, english = signature, deck
        print('PASS', name, n, 'slides per language, notes, native marks and physical IDs,',
              str(times) if times else 'design workshop without a timed route')
    print('PASS 7 pairs, 96 slides. Check translation, clipping and live navigation separately.')


if __name__ == '__main__':
    check()
