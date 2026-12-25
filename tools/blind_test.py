"""用 Gemini 盲測一套技能的舊版與新版。只用標準函式庫，需要已登入的 Antigravity CLI（agy）。

    python tools/blind_test.py generate cases.json --old OLD_DIR --new NEW_DIR --out OUT
    python tools/blind_test.py judge    cases.json --out OUT

cases.json：
    {"skill": "humanizer",
     "files": ["SKILL.md", "references/*.md"],        要放進提示詞的技能檔案，預設就是這兩種
     "cases": [{"id": "night-bus",                    英數、- 或 _
                "task": "交給生成者的完整任務與素材",
                "criteria": "評審用的標準：讀者是誰、要完成什麼。不可提到改了什麼"}]}

提示詞會送到 Google，只放虛構內容。生成者與評審都在空的暫存資料夾裡執行，不能寫檔或執行指令。
成品要看畫面時，在兩步之間自行執行生成的程式，存成 OUT/<id>/old.png 與 new.png，評審就會改看圖片。
重跑會略過已經完成的呼叫；要重測就換一個 OUT。
"""
import argparse, hashlib, json, os, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

SCHEMA = '''只輸出一個 JSON 物件，不加其他文字：
{"winner": "A 或 B 或 tie", "reason": "決定勝負的具體差異，引用成品內容", "A_defects": ["…"], "B_defects": ["…"], "A_serious": false, "B_serious": false}
serious 只用在遺漏或捏造事實、內容被切掉或重疊而看不到、完全無法達成讀者目的。'''


def agy(prompt, model, files=()):
    exe = shutil.which('agy') or os.path.join(os.environ.get('LOCALAPPDATA', ''), 'agy', 'bin', 'agy.exe')
    if not os.path.isfile(exe): sys.exit('找不到 agy。盲測標成「待補」，不要改用其他模型。')
    with tempfile.TemporaryDirectory() as d:
        settings = Path(d) / 'readonly.json'
        settings.write_text('{"permissions":{"deny":["write_file(*)","command(*)"]}}', encoding='utf-8')
        work = Path(d) / 'work'; work.mkdir()
        for name, src in files: shutil.copyfile(src, work / name)
        msg = json.dumps({'event': 'user', 'message': {'content': prompt}}) + '\n'
        r = subprocess.run([exe, '--model', model, '--input-format', 'stream-json', '--output-format', 'stream-json',
                            '--settings', str(settings)], input=msg, cwd=work, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=900)
    res = {}
    for line in r.stdout.splitlines():
        try: e = json.loads(line)
        except ValueError: continue
        if isinstance(e, dict) and e.get('event') == 'result': res = e.get('result') or {}
    text = (res.get('response') or '').strip()
    if r.returncode or res.get('status') != 'SUCCESS' or not text:
        sys.exit('Gemini 呼叫失敗，已完成的部分會保留：' + str(res.get('error') or r.stderr.strip()[-600:] or '沒有回應'))
    return text


def skill_text(folder, patterns):
    folder = Path(folder); out = []
    for f in dict.fromkeys(f for pat in patterns for f in sorted(folder.glob(pat))):
        t = re.sub(r'(?m)^\s*version:.*\n', '', f.read_text(encoding='utf-8-sig'))      # 不讓生成者知道版本
        out.append(f'<file path="{f.relative_to(folder).as_posix()}">\n{t}\n</file>')
    if not out: sys.exit(f'{folder} 沒有符合的技能檔案')
    return '\n\n'.join(out)


def generate(spec, a):
    for side, folder in (('old', a.old), ('new', a.new)):
        skill = skill_text(folder, spec.get('files', ['SKILL.md', 'references/*.md']))
        for c in spec['cases']:
            dst = a.out / c['id'] / f'{side}.md'
            if dst.exists(): continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(agy('依照下面這套技能完成任務。只輸出成品，不要解釋過程，也不要提到這套技能。不能開子代理或詢問使用者時，'
                               f'略過那一步。\n\n<skill>\n{skill}\n</skill>\n\n<task>\n{c["task"]}\n</task>', a.model), encoding='utf-8')
            print('生成', c['id'], side, flush=True)
    meta = {'model': a.model, 'skill': spec['skill'], 'cases_sha256': digest(spec)}
    (a.out / 'generate.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')


def digest(spec): return hashlib.sha256(json.dumps(spec, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def judge(spec, a):
    meta = json.loads((a.out / 'generate.json').read_text(encoding='utf-8'))
    if meta['cases_sha256'] != digest(spec): sys.exit('題目在生成之後被改過，這算新的一輪，請換一個 --out 重跑')
    rows = []
    for c in spec['cases']:
        d = a.out / c['id']; ext = 'png' if (d / 'old.png').exists() and (d / 'new.png').exists() else 'md'
        first = random.Random(digest(spec) + c['id']).choice([('old', 'new'), ('new', 'old')]); rounds = []
        for n, order in enumerate((first, first[::-1]), 1):
            raw = d / f'judge{n}.json'
            if not raw.exists():
                p = f'你是第一次看到這兩份成品的評審。兩份都在回應同一個任務。\n\n<task>\n{c["task"]}\n</task>\n\n<criteria>\n{c["criteria"]}\n</criteria>\n\n'
                if ext == 'png': p += '打開目前資料夾的 A.png 和 B.png，仔細看完每一頁再評。\n\n'; files = [(f'{k}.png', d / f'{s}.png') for k, s in zip('AB', order)]
                else: p += ''.join(f'<{k}>\n{(d / f"{s}.md").read_text(encoding="utf-8")}\n</{k}>\n\n' for k, s in zip('AB', order)); files = []
                t = agy(p + SCHEMA, a.model, files); m = re.search(r'\{.*\}', t, re.S)
                try: v = json.loads(m[0]); assert v['winner'] in ('A', 'B', 'tie')
                except Exception: sys.exit(f'{c["id"]} 第 {n} 次評審的格式不對，重跑一次：\n{t[:500]}')
                raw.write_text(json.dumps({'A': order[0], 'B': order[1], **v}, ensure_ascii=False, indent=1), encoding='utf-8')
            v = json.loads(raw.read_text(encoding='utf-8')); rounds.append(v)
        won = [v.get(v['winner'], 'tie') for v in rounds]
        serious = {s: all(v['A_serious' if v['A'] == s else 'B_serious'] is True for v in rounds) for s in ('old', 'new')}
        rows.append({'id': c['id'], 'result': won[0] if won[0] == won[1] else 'tie', 'rounds': won, 'serious': serious, 'reasons': [v['reason'] for v in rounds]})
        print(c['id'], rows[-1]['result'], won, flush=True)
    n = {k: sum(r['result'] == k for r in rows) for k in ('new', 'old', 'tie')}
    regress = [r['id'] for r in rows if r['serious']['new'] and not r['serious']['old']]
    ok = len(rows) >= 3 and n['new'] > n['old'] and not regress
    (a.out / 'result.json').write_text(json.dumps({**meta, 'judge': a.model, 'score': n, 'new_serious_defects': regress, 'pass': ok, 'cases': rows}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"新版 {n['new']} 勝、舊版 {n['old']} 勝、平手 {n['tie']}；新增嚴重缺陷：{regress or '無'} → {'通過' if ok else '未通過'}")


def main():
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('step', choices=['generate', 'judge']); p.add_argument('cases', type=Path)
    p.add_argument('--old', type=Path); p.add_argument('--new', type=Path); p.add_argument('--out', type=Path, required=True)
    p.add_argument('--model', default='gemini-4-neon-medium')
    a = p.parse_args(); spec = json.loads(a.cases.read_text(encoding='utf-8-sig'))
    if a.step == 'generate':
        if not (a.old and a.new): p.error('generate 需要 --old 和 --new')
        generate(spec, a)
    else: judge(spec, a)


if __name__ == '__main__': main()
