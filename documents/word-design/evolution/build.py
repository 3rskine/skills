"""同一份虛構內容交給不同版本的引擎排版。用法：python build.py 技能資料夾 輸出資料夾 [drop]
drop 會故意漏掉「做不到的事」那一段，看引擎會不會發現。"""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'scripts'))
import magazine as M
from magazine import *
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); has = lambda n: hasattr(M, n)

TEXT = [('users', '誰會用到', '校門口每逢大雨就積水，每天約有 640 位學生經過。積水超過 5 cm 時，學生只能改走車道，和汽車爭道。'),
        ('=48 小時', '水要多久退掉', '雨水花園把水留在土壤裡慢慢滲下去。設計目標是 48 小時內退完，因為積水更久就可能孳生蚊蟲。'),
        ('settings', '誰來維護', '落葉會堵住入水口，所以每週清理一次。寒暑假由值班人員接手，避免開學時入水口已經堵死。'),
        ('alert-triangle', '做不到的事', '花園只能處理每小時 40 mm 以下的雨。超過這個雨量時，多出來的水仍會流到校門口。')]
SOIL = [('表土', 5.5), ('砂層', 3.0), ('礫石', 1.5)]
CARDS = [('先量積水', '連續記錄三場雨的積水深度', 'blue'), ('再挖花園', '挖深 60 cm 並換上透水土壤', 'teal'),
         ('種耐濕植物', '選擇泡水兩天也能存活的種類', 'green'), ('追蹤一學期', '每場大雨後再量一次積水深度', 'amber')]
FULL = list(TEXT)
if 'drop' in sys.argv: TEXT = TEXT[:3]
parts = [lead('雨水花園把校門口的積水**留在土裡**，讓學生不用改走車道。'), row(*[card(a, b, c) for a, b, c in CARDS])]
if has('points'): parts += [points(*TEXT)]
elif has('prose'): parts += [prose(*[f'**{b}。** {c}' for _, b, c in TEXT])]
else: parts += [p(f'**{b}。** {c}') for _, b, c in TEXT]
line = '每平方公尺需要三種材料，由上到下是表土 5.5 kg、砂層 3.0 kg 和礫石 1.5 kg，合計 10.0 kg。'
parts += [p(line)] + ([share(*[(a, n, c) for (a, n), c in zip(SOIL, ('teal', 'amber', 'blue'))], unit='kg', total='10.0')] if has('share') else [])
d = Doc('校園雨水花園', '虛構案例', '同一份內容，不同版本的排版', stats=[('640 位', '每天經過的學生'), ('48 小時', '退水目標'), ('40 mm', '每小時雨量上限')],
        summary=[('問題', '大雨時校門口**積水**'), ('做法', '挖一座**雨水花園**'), ('限制', '**超大雨**仍會積水')])
d.chapter('做法與限制', '四個步驟、四件要先知道的事', 'teal', *parts)
src = '\n\n'.join([line] + [f'{b}。{c}' for _, b, c in FULL] + [a + '，' + b for a, b, _ in CARDS])
d.build(out / 'demo.pdf', **({'source': src} if has('missing') else {}))
import fitz
fitz.open(out / 'demo.pdf')[1].get_pixmap(dpi=110).save(out / 'page.png')
