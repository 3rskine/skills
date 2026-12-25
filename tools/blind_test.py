"""盲測一套技能的舊版與新版。只用標準函式庫。

預設用 Codex CLI 的 gpt-6.2-sol（medium）；加 --backend gemini 改用 Antigravity CLI（agy）。兩者都要先登入。

    python tools/blind_test.py generate cases.json --old OLD_DIR --new NEW_DIR --out OUT
    python tools/blind_test.py judge    cases.json --out OUT

cases.json：
    {"skill": "humanizer",
     "files": ["SKILL.md", "references/*.md"],        要放進提示詞的技能檔案，預設就是這兩種
     "cases": [{"id": "night-bus",                    英數、- 或 _
                "task": "交給生成者的完整任務與素材",
                "criteria": "評審用的標準：讀者是誰、要完成什麼。不可提到改了什麼"}]}

提示詞會送到 OpenAI 或 Google，只放虛構內容。每次呼叫都是全新對話，在空的暫存資料夾裡以唯讀執行；Codex 用了工具的那次會作廢。
成品要看畫面時，在兩步之間自行執行生成的程式，存成 OUT/<id>/old.png 與 new.png，評審就會改看圖片。
重跑會略過已經完成的呼叫；要重測就換一個 OUT。
"""
import argparse, hashlib, json, os, random, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

SCHEMA = '''只輸出一個 JSON 物件，不加其他文字：
{"winner": "A 或 B 或 tie", "reason": "決定勝負的具體差異，引用成品內容", "A_defects": ["…"], "B_defects": ["…"], "A_serious": false, "B_serious": false}
serious 只用在遺漏或捏造事實、內容被切掉或重疊而看不到、完全無法達成讀者目的。'''


def call(prompt, a, files=()):
    """回傳文字與用掉的 token。兩種後端都用全新對話、空資料夾、唯讀。"""
    prompt += '\n\n不要使用任何工具，也不要讀取其他檔案。' if not files or a.backend == 'codex' else ''
    with tempfile.TemporaryDirectory() as d:
        work = Path(d) / 'work'; work.mkdir()
        for name, src in files: shutil.copyfile(src, work / name)
        if a.backend == 'codex':
            exe = shutil.which('codex.cmd') or shutil.which('codex')
            if not exe: sys.exit('找不到 codex。盲測標成「待補」，或改用 --backend gemini。')
            cmd = [exe, 'exec', '-m', a.model, '--effort', a.effort, '-s', 'read-only', '--ephemeral', '--skip-git-repo-check',
                   '--ignore-user-config', '--ignore-rules', '--no-subagents', '--web-search', 'disabled', '--json']
            for name, _ in files: cmd += ['-i', str(work / name)]
            cmd += ['-']; msg = prompt
        else:
            exe = shutil.which('agy') or os.path.join(os.environ.get('LOCALAPPDATA', ''), 'agy', 'bin', 'agy.exe')
            if not os.path.isfile(exe): sys.exit('找不到 agy。盲測標成「待補」。')
            settings = Path(d) / 'readonly.json'; settings.write_text('{"permissions":{"deny":["write_file(*)","command(*)"]}}', encoding='utf-8')
            cmd = [exe, '--model', a.model, '--input-format', 'stream-json', '--output-format', 'stream-json', '--settings', str(settings)]
            msg = json.dumps({'event': 'user', 'message': {'content': prompt}}) + '\n'
        r = subprocess.run(cmd, input=msg, cwd=work, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
    text, tokens, used, err = '', 0, [], ''
    for line in r.stdout.splitlines():
        try: e = json.loads(line)
        except ValueError: continue
        if not isinstance(e, dict): continue
        item = e.get('item') or {}
        if e.get('type') == 'item.completed' and item.get('type') == 'agent_message': text = item.get('text') or ''
        elif e.get('type') == 'item.completed' and item.get('type') not in ('reasoning', 'error', None): used.append(item['type'])
        elif e.get('type') == 'turn.completed': u = e.get('usage') or {}; tokens = u.get('input_tokens', 0) + u.get('output_tokens', 0)
        elif e.get('type') in ('turn.failed', 'error'): err = json.dumps(e, ensure_ascii=False)
        elif e.get('event') == 'result':
            res = e.get('result') or {}; text = res.get('response') or ''; err = '' if res.get('status') == 'SUCCESS' else str(res.get('error'))
    if r.returncode or err or not text.strip(): raise RuntimeError('呼叫失敗：' + (err or r.stderr.strip()[-600:] or '沒有回應'))
    if used: raise RuntimeError(f'這次呼叫用了工具 {used}，可能看過其他檔案，不採用')
    return text.strip(), tokens


def run_all(jobs, a):
    """平行執行；失敗的留到最後一起回報，已完成的下次會略過。"""
    bad = []
    with ThreadPoolExecutor(a.jobs) as ex:
        fs = {ex.submit(fn): name for name, fn in jobs}
        for f in as_completed(fs):
            try: f.result(); print('完成', fs[f], flush=True)
            except Exception as e: bad.append(f'{fs[f]}：{e}')
    if bad: sys.exit('\n'.join(bad) + '\n重跑同一個指令，會只補沒完成的部分。')


def skill_text(folder, patterns):
    folder = Path(folder); out = []
    for f in dict.fromkeys(f for pat in patterns for f in sorted(folder.glob(pat))):
        t = re.sub(r'(?m)^\s*version:.*\n', '', f.read_text(encoding='utf-8-sig'))      # 不讓生成者知道版本
        out.append(f'<file path="{f.relative_to(folder).as_posix()}">\n{t}\n</file>')
    if not out: sys.exit(f'{folder} 沒有符合的技能檔案')
    return '\n\n'.join(out)


def generate(spec, a):
    a.out.mkdir(parents=True, exist_ok=True); m = a.out / 'generate.json'
    meta = {'backend': a.backend, 'model': a.model, 'effort': a.effort, 'skill': spec['skill'], 'cases_sha256': digest(spec)}
    if m.exists() and json.loads(m.read_text(encoding='utf-8')) != meta: sys.exit('題目或模型和這個 --out 之前的不同，這算新的一輪，請換一個 --out')
    m.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8'); jobs = []
    for side, folder in (('old', a.old), ('new', a.new)):
        skill = skill_text(folder, spec.get('files', ['SKILL.md', 'references/*.md']))
        for c in spec['cases']:
            dst = a.out / c['id'] / f'{side}.md'
            if dst.exists(): continue
            def one(c=c, dst=dst, skill=skill):
                t, n = call('依照下面這套技能完成任務。只輸出成品，不要解釋過程，也不要提到這套技能。技能裡需要開子代理或詢問使用者的步驟，這次略過。'
                            f'\n\n<skill>\n{skill}\n</skill>\n\n<task>\n{c["task"]}\n</task>', a)
                dst.parent.mkdir(parents=True, exist_ok=True); dst.write_text(t, encoding='utf-8'); dst.with_suffix('.tokens').write_text(str(n))
            jobs.append((f'生成 {c["id"]} {side}', one))
    run_all(jobs, a)


def digest(spec): return hashlib.sha256(json.dumps(spec, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def judge(spec, a):
    meta = json.loads((a.out / 'generate.json').read_text(encoding='utf-8'))
    if meta['cases_sha256'] != digest(spec): sys.exit('題目在生成之後被改過，這算新的一輪，請換一個 --out 重跑')
    jobs = []
    for c in spec['cases']:
        d = a.out / c['id']; image = (d / 'old.png').exists() and (d / 'new.png').exists()
        first = random.Random(digest(spec) + c['id']).choice([('old', 'new'), ('new', 'old')])
        for n, order in enumerate((first, first[::-1]), 1):
            raw = d / f'judge{n}.json'
            if raw.exists(): continue
            def one(c=c, d=d, image=image, order=order, raw=raw):
                p = f'你是第一次看到這兩份成品的評審。兩份都在回應同一個任務。\n\n<task>\n{c["task"]}\n</task>\n\n<criteria>\n{c["criteria"]}\n</criteria>\n\n'
                if image: p += '第一張圖 A.png 是成品 A，第二張圖 B.png 是成品 B。看完每一頁再評，只評看得到的成品。\n\n'; files = [(f'{k}.png', d / f'{s}.png') for k, s in zip('AB', order)]
                else: p += ''.join(f'<{k}>\n{(d / f"{s}.md").read_text(encoding="utf-8")}\n</{k}>\n\n' for k, s in zip('AB', order)); files = []
                t, n = call(p + SCHEMA, a, files); v = json.loads(re.search(r'\{.*\}', t, re.S)[0])
                if v['winner'] not in ('A', 'B', 'tie'): raise ValueError('winner 格式不對')
                raw.write_text(json.dumps({'A': order[0], 'B': order[1], **v, 'tokens': n}, ensure_ascii=False, indent=1), encoding='utf-8')
            jobs.append((f'評審 {c["id"]} 第 {n} 次', one))
    run_all(jobs, a); rows = []
    for c in spec['cases']:
        rounds = [json.loads((a.out / c['id'] / f'judge{n}.json').read_text(encoding='utf-8')) for n in (1, 2)]
        won = [v.get(v['winner'], 'tie') for v in rounds]
        serious = {s: all(v['A_serious' if v['A'] == s else 'B_serious'] is True for v in rounds) for s in ('old', 'new')}
        rows.append({'id': c['id'], 'result': won[0] if won[0] == won[1] else 'tie', 'rounds': won, 'serious': serious, 'reasons': [f"（A={v['A']}，B={v['B']}）{v['reason']}" for v in rounds]})
        print(c['id'], rows[-1]['result'], won)
    n = {k: sum(r['result'] == k for r in rows) for k in ('new', 'old', 'tie')}
    regress = [r['id'] for r in rows if r['serious']['new'] and not r['serious']['old']]
    ok = len(rows) >= 3 and n['new'] > n['old'] and not regress
    tokens = sum(int(f.read_text()) for f in a.out.glob('*/*.tokens')) + sum(json.loads(f.read_text(encoding='utf-8')).get('tokens', 0) for f in a.out.glob('*/judge?.json'))
    (a.out / 'result.json').write_text(json.dumps({**meta, 'judge': f'{a.model} {a.effort}', 'score': n, 'new_serious_defects': regress, 'pass': ok, 'tokens': tokens, 'cases': rows}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"新版 {n['new']} 勝、舊版 {n['old']} 勝、平手 {n['tie']}；新增嚴重缺陷：{regress or '無'}；共 {tokens:,} token → {'通過' if ok else '未通過'}")


def main():
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('step', choices=['generate', 'judge']); p.add_argument('cases', type=Path)
    p.add_argument('--old', type=Path); p.add_argument('--new', type=Path); p.add_argument('--out', type=Path, required=True)
    p.add_argument('--backend', choices=['codex', 'gemini'], default='codex'); p.add_argument('--model'); p.add_argument('--effort', default='medium')
    p.add_argument('-j', '--jobs', type=int, default=3)
    a = p.parse_args(); a.model = a.model or {'codex': 'gpt-6.2-sol', 'gemini': 'gemini-4-neon-medium'}[a.backend]
    if re.search(r'carbon|^gemini-pro-orchestrator$', a.model, re.I): p.error('禁用 Gemini Carbon（含以它執行的 gemini-pro-orchestrator），請改用 gpt-6.2-sol 或 gemini-4-neon-medium')
    spec = json.loads(a.cases.read_text(encoding='utf-8-sig'))
    if a.step == 'generate':
        if not (a.old and a.new): p.error('generate 需要 --old 和 --new')
        generate(spec, a)
    else: judge(spec, a)


if __name__ == '__main__': main()
