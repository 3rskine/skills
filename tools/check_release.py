"""檢查每套技能的版本、更新紀錄、演進案例與公開內容。只用標準函式庫。"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVOLUTION = {'ppt-storytelling-pro': 'examples/evolution/README.zh-TW.md'}      # 其他技能都放 evolution/README.md
LOG = {'ppt-storytelling-pro': 'CHANGELOG.zh-TW.md'}
PRIVATE = re.compile(r'[\w.+-]+@(?:gmail|yahoo|outlook|hotmail)\.\w+|[A-Z]:[\\/]Users[\\/](?!<)\w+|\b4\d{8}\b(?=\D*(?:學號|\)))', re.I)


def main():
    sys.stdout.reconfigure(encoding='utf-8'); bad = []; found = []
    agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8'); readmes = [(ROOT / f).read_text(encoding='utf-8') for f in ('README.md', 'README.zh-TW.md')]
    for entry in sorted(ROOT.glob('*/*/SKILL.md')):
        d = entry.parent; n = d.name; rel = d.relative_to(ROOT).as_posix(); head = entry.read_text(encoding='utf-8').split('---')[1]; found.append(n)
        v = re.search(r"(?m)^  version: '?(\d+\.\d+\.\d+)'?\s*$", head)
        if not v: bad.append(f'{n}: SKILL.md 沒有 metadata.version'); continue
        v = v[1]; log = d / LOG.get(n, 'CHANGELOG.md'); evo = d / EVOLUTION.get(n, 'evolution/README.md')
        if not log.exists(): bad.append(f'{n}: 沒有 {log.name}'); continue
        parts = re.split(r'(?m)^## ', log.read_text(encoding='utf-8')); top = parts[1] if len(parts) > 1 else ''
        if not top.startswith(v): bad.append(f'{n}: CHANGELOG 最上面不是 {v}')
        if n not in LOG:
            for k in ('改了什麼', '為什麼', '盲測'):
                if k not in top: bad.append(f'{n}: {v} 的紀錄缺「{k}」')
            b = re.search(r'盲測[^\n]*?(未通過|通過|免做|待補|規則建立前)', top)
            if not b or b[1] in ('待補', '未通過'): bad.append(f'{n}: {v} 的盲測沒有通過或免做')
            elif b[1] == '通過' and not (d / f'evolution/blind/{v}.md').exists(): bad.append(f'{n}: 缺 evolution/blind/{v}.md')
        if not evo.exists(): bad.append(f'{n}: 沒有演進案例')
        elif n not in EVOLUTION:
            cases = re.split(r'(?m)^## 案例', evo.read_text(encoding='utf-8'))[1:]
            if not 3 <= len(cases) <= 5: bad.append(f'{n}: 經典案例有 {len(cases)} 個，要 3～5 個')
            for i, c in enumerate(cases, 1):
                for k in ('原本的問題', '為什麼這樣比較好', '留下的規則', '適用界線'):
                    if k not in c: bad.append(f'{n}: 案例 {i} 缺「{k}」')
        for name, text in (('AGENTS.md', agents), *zip(('README.md', 'README.zh-TW.md'), readmes)):
            if rel not in text: bad.append(f'{n}: {name} 沒有列出 {rel}')
    for f in ROOT.rglob('*'):
        if '.git' in f.parts or f.suffix not in ('.md', '.py', '.json', '.js', '.css', '.yaml', '.yml', '.svg') or not f.is_file(): continue
        t = f.read_text(encoding='utf-8', errors='ignore')
        for m in PRIVATE.finditer(t): bad.append(f'疑似個資：{f.relative_to(ROOT).as_posix()}：{m[0][:30]}')
        if f.suffix == '.md':
            for link in re.findall(r'\]\((?!https?:|mailto:|#)([^)#\s]+)', re.sub(r'(?s)```.*?```|`[^`\n]*`', '', t)):
                if not (f.parent / link).exists(): bad.append(f'連結失效：{f.relative_to(ROOT).as_posix()} → {link}')
    print('\n'.join('FAIL ' + x for x in bad) or f'通過：{len(found)} 套技能（{"、".join(found)}）'); return bool(bad)


if __name__ == '__main__': sys.exit(main())
