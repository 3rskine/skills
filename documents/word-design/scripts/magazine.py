"""word-design 排版引擎：元件 -> HTML -> Chrome 印成 A4 PDF，每頁自動放大到填滿，並回報驗收數字。

用法見 examples/demo.py。需要：markdown、pygments、pymupdf、pillow、Google Chrome（或 Edge）。
"""
import base64, html, io, math, mimetypes, os, re, shutil, subprocess, unicodedata
from pathlib import Path

import fitz, markdown
from PIL import Image, ImageChops, ImageDraw
from pygments import lex
from pygments.lexers import get_lexer_by_name
from pygments.token import STANDARD_TYPES

HERE = Path(__file__).parent
PG = '<!--pg-->'   # 換頁：放在章節內容裡，一段 = 一張紙
EMOJI = '"Segoe UI Emoji","Noto Color Emoji"'
NUM = f'"Segoe UI","Microsoft JhengHei",{EMOJI},sans-serif'
HEAD = f'"Noto Sans TC","Microsoft JhengHei",{EMOJI},sans-serif'
PALETTE = {'navy': ('#1a569e', '#e8f0fe'), 'red': ('#b83a30', '#fdeeec'), 'blue': ('#2f62bd', '#e9f0fd'),
           'green': ('#23774a', '#e6f5ec'), 'amber': ('#8a5a00', '#fff8e8'), 'purple': ('#6b3fa0', '#f3edfb'),
           'teal': ('#12727a', '#e4f5f6')}
WIDE = re.compile(r'[\u2e80-\u9fff\uf900-\ufaff\uff00-\uff60\u3000-\u303f]+')


# ---------- 元件（文字都吃 Markdown 的 **粗體** 與 `code`） ----------
def m(s):
    h = markdown.markdown(s.strip())
    return h[3:-4] if h.count('<p>') == 1 and h.startswith('<p>') and h.endswith('</p>') else h

def sec(t, color=''):
    """小節標題。color 用在有固定意思的標題：red 問題、green 解法。"""
    return f'<h2{f" style={chr(34)}--c:{PALETTE[color][0]}{chr(34)}" if color else ""}>{m(t)}</h2>'
def sub(t): return f'<h3>{m(t)}</h3>'
def lead(t): return f'<div class="lead">{m(t)}</div>'
def p(t): return f'<div class="tx">{m(t) if chr(10) in t.strip() else "<p>" + m(t) + "</p>"}</div>'
def pull(big, small=''):
    return f'<div class="pull"><b>{m(big)}</b>' + (f'<span>{m(small)}</span>' if small else '') + '</div>'
def cols(*c, w=None):
    """並排。w 例：'1fr 1.3fr'。"""
    return f'<div class="cols" style="grid-template-columns:{w or f"repeat({len(c)},1fr)"}">' + ''.join(f'<div>{x}</div>' for x in c) + '</div>'
def _w(s): return sum(2 if WIDE.match(c) else 1 for c in str(s))
def _same(h, k):
    """同一排的數字用同一個字級，由最長的決定；否則 4.5 會比 20.6 大，看起來大小顛倒。"""
    ns = [float(x) for x in re.findall(r'data-n="([\d.]+)"', h)]
    if not ns: return h
    z = max(20, min(54, int(((510 - 9 * (k - 1)) / k - 24) / (max(ns) * .66))))
    return re.sub(r'--z:\d+', f'--z:{z}', h)
def num(v, unit=''):
    n = _w(v); z = 54 if n < 4 else 38 if n < 6 else 30 if n < 8 else 22
    return f'<span class="num" data-n="{n + _w(unit) * .3:.1f}" style="--z:{z}">{v}</span>' + (f'<small> {unit}</small>' if unit else '')
def card(title='', body='', color='', big='', center=False):
    return (f'<div class="card {color}{" c" if center else ""}">' + (f'<div class="big">{big}</div>' if big else '')
            + (f'<h4>{m(title)}</h4>' if title else '') + (f'<div>{m(body)}</div>' if body else '') + '</div>')
def row(*cards): return _same(f'<div class="cards" style="grid-template-columns:repeat({len(cards)},1fr)">' + ''.join(cards) + '</div>', len(cards))
def steps(*cards):
    """階梯：越後面越高，用在逐步變好的比較。"""
    return _same(f'<div class="steps" style="grid-template-columns:repeat({len(cards)},1fr)">'
            + ''.join(c.replace('<div class="card', f'<div style="--k:{k}" class="card', 1) for k, c in enumerate(cards)) + '</div>', len(cards))
def flow(*cards): return f'<div class="flow" style="grid-template-columns:repeat({len(cards)},1fr)">' + ''.join(cards) + '</div>'
def checklist(*items): return '<ol class="req">' + ''.join(f'<li><span>{m(x)}</span></li>' for x in items) + '</ol>'
def layers(*pairs): return '<ul class="layer">' + ''.join(f'<li><b>{m(a)}</b><em>{m(b)}</em></li>' for a, b in pairs) + '</ul>'
def so(): return '<div class="so">↓</div>'
def aside(title, body): return f'<div class="aside"><h3>{m(title)}</h3>{m(body) if chr(10) in body.strip() else "<p>" + m(body) + "</p>"}</div>'
def fig(path, caption='', width=100):
    b = base64.b64encode(Path(path).read_bytes()).decode(); t = mimetypes.guess_type(str(path))[0] or 'image/png'
    return f'<figure style="--w:{width}%"><img src="data:{t};base64,{b}">' + (f'<figcaption>{m(caption)}</figcaption>' if caption else '') + '</figure>'

def _trim(im, keep):
    """整列空白最多留 keep px，四邊也裁掉；底色取左上角。"""
    ink = ImageChops.difference(im, Image.new('RGB', im.size, im.getpixel((0, 0)))).convert('L').point(lambda v: 255 * (v > 9))
    x0, y0, x1, y1 = ink.getbbox() or (0, 0, *im.size)
    rows, run = [], 0
    for y in range(y0, y1):
        run = 0 if ink.crop((0, y, im.width, y + 1)).getbbox() else run + 1
        if run <= keep: rows.append(y)
    O = Image.new('RGB', (im.width, len(rows)))
    for k, y in enumerate(rows): O.paste(im.crop((0, y, im.width, y + 1)), (0, k))
    return O
def frames(paths, caption='', keep=46):
    """連環圖：寬圖直向疊，每格加框、裁掉空白，字才夠大。窄圖改用 row 或 cols 並排。"""
    I = [_trim(Image.open(x).convert('RGB'), keep) for x in paths]; P = 34; w = max(i.width for i in I) + 2 * P
    O = Image.new('RGB', (w, sum(i.height + 2 * P + 16 for i in I) - 16), 'white'); d = ImageDraw.Draw(O); y = 0
    for i in I:
        h = i.height + 2 * P; O.paste(i, (P, y + P)); d.rounded_rectangle((1, y + 1, w - 2, y + h - 2), 16, outline='#c3cedd', width=3); y += h + 16
    b = io.BytesIO(); O.save(b, 'PNG')
    return f'<figure style="--w:200%"><img src="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}">' + (f'<figcaption>{m(caption)}</figcaption>' if caption else '') + '</figure>'
def table(head, rows, w=''):
    """w 例：'24% 38% 38%'。第一欄是項目名稱，自動加粗置中。"""
    g = ''.join(f'<col style="width:{x}">' for x in w.split())
    return ('<table class="tb">' + g + '<tr>' + ''.join(f'<th>{m(x)}</th>' for x in head) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{m(x)}</td>' for x in r) + '</tr>' for r in rows) + '</table>')

def _lines(text, lang):
    """逐行輸出，折行時凸排到原縮排 +2；中文一字佔兩格，註解的欄位才會對齊。"""
    toks = lex(text, get_lexer_by_name(lang, stripnl=False, ensurenl=False)) if lang else [(None, text)]
    rows = [[]]
    for t, v in toks:
        for k, part in enumerate(v.split('\n')):
            if k: rows.append([])
            if part:
                while t is not None and t not in STANDARD_TYPES: t = t.parent
                s = WIDE.sub(lambda w: f'<span class="cjkw">{w[0]}</span>', html.escape(part))
                c = STANDARD_TYPES.get(t, '') if t is not None else ''
                rows[-1].append(f'<span class="hl-{c}">{s}</span>' if c and c != 'w' else s)
    src = text.split('\n'); out = []
    for raw, r in zip(src, rows):
        body = re.match(r'\s*(?:(?://|#|\*)\s*)?', raw)[0]; n = len(body) + 2
        out.append(f'<div class="ln" style="padding-left:{n}ch;text-indent:-{n}ch">{"".join(r) or "&nbsp;"}</div>')
    return '<pre>' + ''.join(out) + '</pre>'

def code(text, title, tag='', lang='c'):
    return f'<div class="box"><div class="bt"><b>{m(title)}</b><i>{tag}</i></div>{_lines(text.strip(chr(10)), lang)}</div>'
def out(text, title, cmd='', tag='執行結果'):
    """title 寫結論，不寫「輸出」。"""
    return ('<div class="run">' + (f'<div class="cmd">{_lines(cmd, None)}</div>' if cmd else '')
            + f'<div class="box out"><div class="bt"><b>{m(title)}</b><i>{tag}</i></div>{_lines(text.strip(chr(10)), None)}</div></div>')


# ---------- 組版 ----------
FIT = """<script>
document.querySelectorAll('.sheet').forEach(p=>{const e=p.firstChild,H=p.clientHeight-3;
 const h=()=>{e.style.height='auto';const v=e.getBoundingClientRect().height;e.style.height='';return v};
 const wide=()=>e.scrollWidth>e.clientWidth+1||[...e.querySelectorAll('.cards .card,.steps .card,.box,.cols>div')].some(x=>x.scrollWidth>x.clientWidth+1);
 const ok=g=>{e.style.setProperty('--g',g);return h()<=H&&!wide()};
 let lo=GMIN,hi=GMAX;for(let k=0;k<14;k++){const g=(lo+hi)/2;ok(g)?lo=g:hi=g}
 const good=ok(lo),left=H-h();if(good&&left<H*.14)e.classList.add('sp');
 p.dataset.fit=[lo.toFixed(2),(left/H*100).toFixed(0),good?'ok':wide()?'wide':'tall'].join()});
const c=document.querySelector('.cover');c.dataset.cover=c.scrollHeight>c.clientHeight+2?'tall':'ok';
</script>"""

def _chrome():
    c = [os.environ.get('CHROME'), shutil.which('chrome'), shutil.which('google-chrome'), shutil.which('chromium'),
         r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
         r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for x in c:
        if x and os.path.exists(x): return x
    raise SystemExit('找不到 Chrome／Edge，請設定環境變數 CHROME')

def _plain(s):
    """比對用：去空白、emoji 與相容字差異。"""
    return ''.join(c for c in unicodedata.normalize('NFKC', s) if not c.isspace() and unicodedata.category(c) not in ('So', 'Mn', 'Cf', 'Sk'))

class Doc:
    def __init__(self, title, kicker='', subtitle='', stats=(), summary=(), hero='#143f78', ink='#0d2f5e', toc='目錄', palette=None, cover_extra=''):
        """stats: [(大數字, 說明)] 建議 3 個；summary: [(標題, 一句話)] 建議 3 個；cover_extra: 目錄下方的元件，章節少時補滿封面。"""
        self.title, self.kicker, self.subtitle, self.stats, self.summary = title, kicker, subtitle, stats, summary
        self.cover_extra = cover_extra
        self.hero, self.ink, self.toc, self.palette, self.ch = hero, ink, toc, {**PALETTE, **(palette or {})}, []

    def chapter(self, title, desc, color, *parts):
        assert color in self.palette, f'沒有這個顏色：{color}'
        self.ch.append((title, desc, color, ''.join(parts).split(PG)))

    def _css(self):
        s = (HERE / 'style.css').read_text(encoding='utf-8')
        s = re.sub(r'\bG\(([\d.]+)\)', r'calc(\1pt*var(--g))', s)
        s = re.sub(r'\bB\(([\d.]+)\)', r'calc(\1pt*(.65 + .35*var(--g)))', s)
        s = re.sub(r'\bK\(([\d.]+)\)', r'calc(\1pt*(.6 + .4*var(--g)))', s)
        s = s.replace('PALETTE', ''.join(f'.{k},.card.{k}{{--c:{c};--s:{b}}}' for k, (c, b) in self.palette.items()))
        q = lambda t: t.replace('\\', '\\\\').replace('"', '\\"')
        f = 'font:9pt "Microsoft JhengHei"'
        s = s.replace('PAGES', '\n'.join(
            f'@page c{k} {{@top-left{{content:"{q(" | ".join(x for x in (self.kicker, self.title) if x))}";{f};color:#80868b}}'
            f'@top-right{{content:"{k}　{q(t)}";font:bold 9.5pt "Microsoft JhengHei";color:{self.palette[c][0]}}}}} .c{k}{{page:c{k}}}'
            for k, (t, _, c, _) in enumerate(self.ch, 1)))
        s = re.sub(r'\bNUM\b', lambda _: NUM, s); s = re.sub(r'\bHEAD\b', lambda _: HEAD, s); s = re.sub(r'\bEMOJI\b', lambda _: EMOJI, s)
        return f':root{{--hero:{self.hero};--ink:{self.ink};--c:{self.hero};--s:#eef3fb}}' + s

    def html(self, gmin, gmax):
        toc = body = ''; page = 2     # 一段 = 一頁，所以頁碼可以直接算
        for k, (t, d, c, sheets) in enumerate(self.ch, 1):
            toc += f'<a href="#c{k}" class="{c}"><div class="n">{k}</div><div><b>{m(t)}</b><span>{m(d)}</span></div><div class="pg">{page}</div></a>'
            head = f'<div class="chh"><div class="no">{k}</div><div><h1>{m(t)}</h1><p>{m(d)}</p></div></div>'
            body += f'<section class="ch c{k} {c}" id="c{k}">' + ''.join(
                f'<div class="sheet"><div class="in">{(head if j == 0 else "") + x}</div></div>' for j, x in enumerate(sheets)) + '</section>'
            page += len(sheets)
        stat = f'<div class="stat" style="grid-template-columns:repeat({len(self.stats)},1fr)">' + ''.join(f'<div><b>{a}</b>{m(b)}</div>' for a, b in self.stats) + '</div>' if self.stats else ''
        cover = (f'<div class="cover"><div class="hero"><div class="k">{self.kicker}</div><h1>{self.title}</h1><p>{m(self.subtitle)}</p>{stat}</div>'
                 f'<div class="cbody">{row(*[card(a, b) for a, b in self.summary]) if self.summary else ""}<h2>{self.toc}</h2><div class="toc">{toc}</div>{self.cover_extra}</div></div>')
        return (f'<!DOCTYPE html><html lang="zh-Hant"><meta charset="utf-8"><title>{html.escape(self.title)}</title><style>{self._css()}</style>'
                f'<body>{cover}{body}{FIT.replace("GMIN", str(gmin)).replace("GMAX", str(gmax))}</body></html>'), page - 1

    def build(self, pdf, must_contain='', gmin=.85, gmax=1.45, max_blank=20, min_pt=8.9):
        """印 PDF、存縮圖總覽、回報驗收。must_contain：不能少的原文（程式碼、輸出、數字）。回傳是否全過。"""
        pdf = Path(pdf).resolve(); pdf.parent.mkdir(parents=True, exist_ok=True); h = pdf.with_suffix('.html')
        text, want = self.html(gmin, gmax); h.write_text(text, encoding='utf-8')
        base = [_chrome(), '--headless=new', '--disable-gpu']; bad = []; note = []
        pdf.unlink(missing_ok=True)      # 舊檔開著會在這裡報錯，不會把舊檔誤當新檔
        subprocess.run([*base, '--no-pdf-header-footer', f'--print-to-pdf={pdf}', h.as_uri()], capture_output=True, timeout=180)
        dom = subprocess.run([*base, '--dump-dom', h.as_uri()], capture_output=True, timeout=180).stdout.decode('utf-8', 'replace')
        fits = [x.split(',') for x in re.findall(r'data-fit="([^"]+)"', dom)]
        d = fitz.open(pdf); n = len(d)
        if n != want: bad.append(f'頁數 {n}，應為 {want}：有內容撐破一頁，目錄頁碼會錯')
        if len(fits) != want - 1: bad.append('量不到每頁的填滿結果')
        if 'data-cover="ok"' not in dom: bad.append('封面放不下：減少章節或摘要文字')
        for k, (g, left, st) in enumerate(fits, 2):
            if st == 'tall': bad.append(f'第 {k} 頁太滿，縮到下限仍被裁切：加 PG 拆頁')
            elif st == 'wide': bad.append(f'第 {k} 頁有東西超出欄寬：改單欄或縮短')
            elif int(left) > max_blank: bad.append(f'第 {k} 頁留白 {left}%：併頁、移內容過來，或補讀者需要的說明；不要用大字填')
            elif int(left) > 12: note.append(f'第 {k} 頁留白 {left}%，看一眼是否能併頁')
        # 大字句是強調，用多了就不是強調；同時列出來給人核對說法
        plain = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h)).strip()
        flat_sheets = [(k, x) for k, x in enumerate((x for c in self.ch for x in c[3]), 2)]
        claims = [('封面', plain(m(self.subtitle)))] + [('封面', f'{a}：{plain(m(b))}') for a, b in self.stats]
        pulls = [(k, plain(x)) for k, s in [(1, self.cover_extra), *flat_sheets] for x in re.findall(r'<div class="pull"><b[^>]*>(.*?)</b>', s, re.S)]
        limit = max(1, math.ceil(n / 10))
        if len(pulls) > limit: bad.append(f'大字句 {len(pulls)} 句，{n} 頁最多 {limit} 句：重複的刪掉，其餘改成 p 或 card')
        claims += [(f'第 {k} 頁', t) for k, t in pulls]
        toc, k = [], 2
        for t, _, _, sheets_ in self.ch:
            toc.append([1, plain(m(t)), k])
            for s in sheets_:
                toc += [[2, plain(x), k] for x in re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S)]; k += 1
        if n == want: d.set_toc(toc); d.saveIncr()      # PDF 側邊書籤
        size, small = 99, 0; allt = ''
        for k, q in enumerate(d, 1):
            allt += q.get_text()
            for b in q.get_text('dict')['blocks']:
                for l in b.get('lines', []):
                    for s in l['spans']:
                        if s['text'].strip() and s['size'] < size: size, small = s['size'], k
        if size < min_pt: bad.append(f'第 {small} 頁有 {size:.1f}pt 的字，低於 {min_pt}')
        if '\ufffd' in allt: bad.append('有亂碼')
        flat = _plain(allt)
        miss = [l.strip() for l in must_contain.split('\n') if _plain(l) and _plain(l) not in flat]
        if miss: bad.append(f'原文少了 {len(miss)} 行：' + ' / '.join(miss[:5]))
        ims = []
        for q in d:
            x = q.get_pixmap(dpi=72); ims.append(Image.frombytes('RGB', (x.width, x.height), x.samples))
        w, t = ims[0].size; sheets = []
        for old in pdf.parent.glob(f'{pdf.stem}_check*.png'): old.unlink()
        for s in range(0, n, 8):
            S = Image.new('RGB', ((w + 6) * 4, (t + 6) * (2 if n - s > 4 else 1)), 'gray')
            for j, i in enumerate(ims[s:s + 8]): S.paste(i, ((j % 4) * (w + 6), (j // 4) * (t + 6)))
            f = pdf.with_name(f'{pdf.stem}_check{s // 8 + 1}.png'); S.save(f); sheets.append(str(f))
        print(f'{pdf.name}：{n} 頁，最小字 {size:.1f}pt'); print('每頁 放大倍率/留白%：', ' '.join(f'p{k}={g}/{l}' for k, (g, l, _) in enumerate(fits, 2)))
        print('要逐句核對的說法（和內頁的數字、限制有沒有矛盾）：', *(f'{a}　{b}' for a, b in claims), sep='\n  ')
        if note: print('提醒：', *note, sep='\n  ')
        print('要用眼睛看的縮圖：', *sheets, sep='\n  '); print('通過' if not bad else 'FAIL\n  - ' + '\n  - '.join(bad))
        return not bad
