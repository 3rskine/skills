"""Check the English/Traditional Chinese skill distribution with Python 3.10+.

This compares real files, text anchors, semantic IDs and structural evidence.
Visual quality, exact translation, runtime and accessibility need separate review.
"""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
IC = ROOT / 'visuals/icon-flowchart'
WO = ROOT / 'documents/word-report'
PP = ROOT / 'presentations/ppt-storytelling-pro'
MONO = (ROOT / 'documents/word-design', ROOT / 'writing/humanizer', ROOT / 'visuals/data-chart')  # Chinese-only skills
CJK = re.compile('[\u3400-\u9fff]')
LINK = re.compile(r'!?\[[^\]\n]*\]\(([^)\n]+)\)')


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(path):
    return path.read_text(encoding='utf-8-sig')


def data(path):
    return json.loads(read(path))


def physical_files():
    for p in ROOT.rglob('*'):
        if p.is_file() and not any(x.startswith('.') or x == '__pycache__'
                                   for x in p.relative_to(ROOT).parts):
            yield p


def single(p):
    """Maintenance records and Chinese-only skills have no English twin."""
    parts = p.relative_to(ROOT).parts
    return (p.name in ('AGENTS.md', 'CLAUDE.md') or parts[0] == 'maintain' or any(p.is_relative_to(d) for d in MONO)
            or p.parent in (IC, WO) and p.name == 'CHANGELOG.md' or p.is_relative_to(IC / 'evolution') or p.is_relative_to(WO / 'evolution'))


def docs():
    files = set(physical_files())
    names = {p.relative_to(ROOT).as_posix() for p in files}
    dirs = {parent.relative_to(ROOT).as_posix() for p in files
            for parent in p.parents if parent.is_relative_to(ROOT)}
    entries = {p for p in files if p.name == 'SKILL.md'}
    require(entries == {x / 'SKILL.md' for x in (IC, WO, PP, *MONO)}, 'Unexpected active skill set')
    entries = {p for p in entries if not single(p)}
    for entry in entries:
        s = read(entry)
        meta = s.split('---', 2)[1]
        name = entry.parent.name
        require('name: ' + name + '\n' in meta and CJK.search(meta), str(entry))
        require('[English guide](guide.md)' in s and '(guide.zh-TW.md)' in s, str(entry))
        ui = read(entry.parent / 'agents/openai.yaml')
        require('$' + name in ui and CJK.search(ui), 'Missing launcher for ' + name)
    count = targets = 0
    pages = sorted(p for p in files if p.suffix == '.md' and not single(p))
    for page in pages:
        body = read(page)
        if page not in entries:
            zh = page.name.endswith('.zh-TW.md')
            ename = page.name.removesuffix('.zh-TW.md') + '.md' if zh else page.name
            zname = ename[:-3] + '.zh-TW.md'
            prefix = f'[English]({ename}) · [繁體中文]({zname})\n\n'
            require(body.startswith(prefix), f'Missing reciprocal selector: {page}')
            content = body[len(prefix):]
            require(content.startswith('# '), 'Missing real heading: ' + str(page))
            require('§' not in content and '\ufffd' not in content, 'Corrupt text: ' + str(page))
            if zh:
                require(CJK.search(content), 'Empty Chinese edition: ' + str(page))
                require(content != read(page.with_name(ename))[len(prefix):], 'Duplicate body: ' + str(page))
                count += 1
            else:
                require(len(re.findall('[A-Za-z]{3,}', content)) > 5, 'Empty English edition: ' + str(page))
                require(len(CJK.findall(content)) < 25, 'Untranslated English edition: ' + str(page))
        for target in LINK.findall(body):
            raw = unquote(target.split('#')[0])
            if not raw or raw.startswith(('https://','http://','mailto:')):
                continue
            full = (page.parent / raw).resolve()
            require(full.is_relative_to(ROOT), f'Nonportable link: {page} -> {raw}')
            # Resolve "." / ".." without discarding the spelling of a tracked path on Windows.
            import posixpath
            key = posixpath.normpath(posixpath.join(page.parent.relative_to(ROOT).as_posix(), raw))
            require(key in names or key in dirs, f'Broken local link: {page} -> {raw}')
            targets += 1
    require(len(pages) == 2 * count + 3, 'Unpaired documentation')
    print(f'PASS 3 bilingual entries, {count} document pairs, {targets} local links')


def graph(spec):
    if spec.get('profile') == 'decision':
        return (spec['entry'][0], [[step[0] for step in c['steps']] for c in spec['choices']],
                spec['finish'][0], [bool(c['when']) for c in spec['choices']])
    return ([[r[:2] for r in col] for col in spec['columns']], spec['edges'],
            spec.get('values'), spec.get('accent'), spec.get('theme'), spec.get('profile'),
            [bool(x) for x in spec.get('labels', [])], spec.get('feedback', [])[:2])


def studies():
    from hashlib import sha256
    folder=WO/'assets/studies'
    registered=data(folder/'index.json')
    keys={f'{lang}/{key}.png' for key in ('01','02','03','04','05','06','07','draft') for lang in ('en','zh-TW')}
    actual={p.relative_to(folder).as_posix() for p in (WO/'assets').rglob('*') if p.is_file()}
    require(actual == keys | {'index.json','Tabler-LICENSE.txt'} and set(registered)==keys,'Unexpected study files')
    require(read(folder/'Tabler-LICENSE.txt')==read(IC/'assets/tabler/LICENSE'),'Tabler attribution')
    for name,entry in registered.items():
        p=folder/name
        require(not p.is_symlink() and p.resolve().is_relative_to(folder),'Redirected study')
        raw=p.read_bytes()
        require(sha256(raw).hexdigest()==entry['sha256'] and raw.startswith(b'\x89PNG'),'Study digest '+name)
        other=(ROOT/entry['source'].split('#')[0]).resolve()
        require(other.is_relative_to(ROOT) and other.is_file(),'Unknown study source')
        if other.suffix=='.png':
            require(raw==other.read_bytes(),'Study and diagram differ')
    print('PASS 16 standalone studies with source, digest and attribution')


def diagrams():
    base = IC / 'examples'
    originals = sorted(p for p in base.rglob('*.json') if not p.name.endswith('.en.json'))
    require(len(originals) == len(list(base.rglob('*.en.json'))) >= 10, 'Diagram pair count')
    for before in originals:
        translated = before.with_suffix('.en.json')
        left, right = data(before), data(translated)
        require(graph(left) == graph(right), f'Topology drift: {before.name}')
        require(CJK.search(str(left)) and not CJK.search(str(right)), f'Diagram language: {before.name}')
        for file, spec in ((before, left), (translated, right)):
            svg = ET.parse(file.with_suffix('.svg')).getroot()
            require(svg.tag.endswith('svg') and spec['title'] in ''.join(svg.itertext()),
                    f'SVG title disagrees: {file.name}')
            require(file.with_suffix('.png').read_bytes()[:8] == b'\x89PNG\r\n\x1a\n',
                    'Missing preview: ' + str(file))
    print(f'PASS {len(originals)} diagram pairs with matching nodes, icons, routing, numbers and returns')


def report_tables(path):
    with ZipFile(path) as z:
        doc = ET.fromstring(z.read('word/document.xml'))
    tables = [[[''.join(t.text or '' for t in c.findall('.//{*}t')) for c in r.findall('./{*}tc')]
               for r in tb.findall('./{*}tr')] for tb in doc.findall('.//{*}tbl')]
    require(len(tables) == 2 and len(doc.findall('.//{*}drawing')) == 2, f'Report structure: {path}')
    counts = [r[1:] for r in tables[0][1:]]
    deadlines = [re.findall(r'\d+(?::\d+)?', ' '.join(row)) for row in tables[1][1:]]
    return counts, deadlines


def reports():
    base = WO / 'examples/coast'
    expected = ([['120','120','0','120','100.0%'], ['120','96','24','120','80.0%'],
                 ['120','84','36','120','70.0%'], ['360','300','60','360','83.3%']],
                [['09:02','120'],['09:07','420','5']])
    for ext in ('', '.en'):
        require(report_tables(base / ('coast'+ext+'.docx')) == expected, 'Report data: '+ext)
        require((base / ('coast'+ext+'.pdf')).read_bytes().startswith(b'%PDF-'), 'Missing report PDF')
        for item in ('first-export{0}.docx','revision{0}.png','preview{0}.png','transmission{0}.svg'):
            require((base / item.format(ext)).is_file(), 'Missing ' + item.format(ext))
    print('PASS paired native Word tables, timestamps, illustrations and export files')


def slides():
    import subprocess
    subprocess.run([sys.executable, '-B', str(PP / 'tests/test_language_pairs.py')], check=True)


if __name__ == '__main__':
    try:
        docs()
        studies()
        diagrams()
        reports()
        sys.stdout.flush()
        slides()
    except (ValueError, OSError, KeyError, IndexError, ET.ParseError) as error:
        sys.exit('FAIL ' + str(error))
    print('File and contract checks only. Review both renderings and their meaning separately.')
