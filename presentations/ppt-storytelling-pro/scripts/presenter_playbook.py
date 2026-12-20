"""Generate speaker cues. Localize the interface while preserving the plan's actual words."""
import argparse
import json
import re
from pathlib import Path


def clean(value):
    return str(value).replace('|', '/').replace('\r', '').replace('\n', ' ').strip()


def render(p, lang='auto', slide_ids=None):
    """Supply IDs only after checking the deck against the same plan."""
    if lang not in ('auto', 'en', 'zh-TW'):
        raise ValueError('Choose auto, en or zh-TW.')
    if slide_ids is not None and len(slide_ids) != len(p['pages']):
        raise ValueError('Slide count differs from the plan.')
    message = p['brief']['takeaway']
    zh = lang == 'zh-TW' or (lang == 'auto' and re.search('[\u3400-\u9fff]', message))
    lines = [
        '# 講者操作手冊' if zh else '# Presenter playbook', '', message, '',
        '時間含講述、停頓與操作，屬規劃值。實際排練和原生播放結果須另行記錄。' if zh else
        'Planned times include speech, pauses and navigation. Record actual rehearsal and native playback separately.', '',
        '| 路徑 | 實體投影片到訪順序 | 規劃／上限 | 預留 |' if zh else
        '| Route | Physical slide visits | Planned / limit | Reserve |', '|---|---|---:|---:|'
    ]
    for route in p['routes']:
        total = sum(v['seconds'] for v in route['visits'])
        path = ' → '.join(clean(v['page']) for v in route['visits'])
        lines.append(f"| {clean(route['id'])} | {path} | {total:g}s / {route['limit_seconds']}s | {route['reserve_seconds']}s |")
    lines += ['', '## 實體頁次' if zh else '## Physical inventory', '',
              '| 頁面 | OOXML ID | 標題 |' if zh else '| Page | OOXML ID | Title |', '|---|---:|---|']
    for i, page in enumerate(p['pages']):
        sid = page.get('slide_id', '未指定' if zh else 'Unassigned')
        if slide_ids is not None:
            sid = slide_ids[i]
            if 'slide_id' in page and str(page['slide_id']) != str(sid):
                raise ValueError('Slide ID differs from the plan at ' + page['id'])
        lines.append(f"| {clean(page['id'])} | {clean(sid)} | {clean(page['title'])} |")
    for route in p['routes']:
        lines += ['', '## ' + route['id'], '',
                  '| 到訪 | 頁面 | 本次講詞 | 操作 | 秒數 |' if zh else
                  '| Visit | Slide | Spoken increment | Operation | Seconds |', '|---|---|---|---|---:|']
        for visit in route['visits']:
            verb = visit['action']
            if zh:
                verb = {'next':'前進', 'link':'連結', 'zoom':'縮放', 'abort':'退出',
                        'return':'返回', 'stop':'停留'}.get(verb, verb)
            action = clean(verb + (' → ' + visit['target'] if visit.get('target') else ''))
            op = clean(visit['cue']) + ' · ' + action
            lines.append(f"| {clean(visit['id'])} | {clean(visit['page'])} | {clean(visit['say'])} | {op} | {visit['seconds']} |")
    return '\n'.join(lines) + '\n'


def render_file(path, lang='auto', deck=None):
    p = json.loads(path.read_text(encoding='utf-8-sig'))
    ids = None
    if deck:
        from audit_pptx import inspect_deck
        scan = inspect_deck(deck, plan=p)
        if scan['issues']:
            raise ValueError('Check the deck first. ' + json.dumps(scan['issues'], ensure_ascii=False))
        ids = [s['slide_id'] for s in scan['pages']]
    return render(p, lang, ids)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('plan', type=Path)
    cli.add_argument('--lang', choices=['auto', 'en', 'zh-TW'], default='auto',
                     help='Language of headings only. Use a translated plan for translated speech.')
    cli.add_argument('--deck', type=Path, help='Verify object bindings and read actual slide IDs.')
    cli.add_argument('--out', type=Path, help='Write a fresh UTF-8 file without shell redirection.')
    args = cli.parse_args()
    try:
        result = render_file(args.plan, args.lang, args.deck)
        if args.out:
            with args.out.open('x', encoding='utf-8', newline='\n') as f:
                f.write(result)
        else:
            print(result, end='')
    except (ValueError, OSError, KeyError, RuntimeError) as exc:
        cli.error(str(exc))
