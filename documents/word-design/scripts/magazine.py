"""word-design 排版引擎：元件 -> HTML -> Chrome 印成 A4 PDF，每頁自動放大到填滿，並回報驗收數字。

放不下的內容自動加頁，不縮字也不裁切。用法見 examples/demo.py。需要：markdown、pygments、pymupdf、pillow、Google Chrome（或 Edge）。
"""
import base64, html, io, math, mimetypes, os, re, shutil, subprocess, sys, tempfile, unicodedata, zipfile
from pathlib import Path

import fitz, markdown
from PIL import Image, ImageChops, ImageDraw
from pygments import lex
from pygments.lexers import get_lexer_by_name
from pygments.token import STANDARD_TYPES

HERE = Path(__file__).parent
D3 = '--3d' in sys.argv      # 3D 示意圖的開關：預設關，執行時加 --3d，或在程式裡 use3d()
PG = '<!--pg-->'   # 指定在這裡換頁。不寫也可以：放不下時引擎會自動加頁
EMOJI = '"Segoe UI Emoji","Noto Color Emoji"'
CJK = '"Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC","PingFang TC"'      # Windows／Linux／macOS 都有對應的黑體
BODY = f'{CJK},{EMOJI},sans-serif'
NUM = f'"Segoe UI","Inter","Helvetica Neue",{CJK},{EMOJI},sans-serif'
HEAD = f'"Noto Sans TC","Noto Sans CJK TC","PingFang TC","Microsoft JhengHei",{EMOJI},sans-serif'
MONO = f'Consolas,Menlo,"DejaVu Sans Mono",{CJK},{EMOJI},monospace'
PALETTE = {'navy': ('#1a569e', '#e8f0fe'), 'red': ('#b83a30', '#fdeeec'), 'blue': ('#2f62bd', '#e9f0fd'),
           'green': ('#23774a', '#e6f5ec'), 'amber': ('#8a5a00', '#fff8e8'), 'purple': ('#6b3fa0', '#f3edfb'),
           'teal': ('#12727a', '#e4f5f6')}
WIDE = re.compile(r'[\u2e80-\u9fff\uf900-\ufaff\uff00-\uff60\u3000-\u303f]+')


# ---------- 元件（文字都吃 Markdown 的 **粗體** 與 `code`） ----------
_UNIT = (r'mm/h|km/h|km|cm|mm|m|kg|g|dBm|dBi|dB|ms|µs|ns|s|hr|h|kWh|Wh|W|V|N|Pa|[KMGT]?Hz|[KMG]bps|[KMG]?B|pt|px|'
         r'小時|分鐘|秒|美元|元|個百分點|個月|個|台|天|週|次|人|處|座|種|%|筆|張|段|倍|頁|章|列|套|站|度|條|年|月|日|跳|款|項|字|行|村')
_BIND = re.compile(rf'(?<![\w.])[+\-−≥≤]?\$?\d[\d,.]*(?:%?[–~]\d[\d,.]*)? ?(?:{_UNIT})(?![A-Za-z])|(?<![\w.–/])[A-Z](?:[–/][A-Z])+(?![\w])|(?<![\w.])\d[\d,.]*[–~]\d[\d,.]*|(?<!\w)[A-Z]\.\d+-\d+|(?:第|圖|表|問題|Ch|Band|Port|Fig\.) ?\d+(?: ?[章頁節列])?')
def _bind(h):
    """數字和單位、圖號不拆成兩行；程式碼不動。"""
    out, code = [], False
    for x in re.split(r'(<[^>]+>)', h):
        if x.startswith('<'): code = x == '<code>' or (code and x != '</code>')
        elif not code: x = _BIND.sub(r'<span class="nb">\g<0></span>', x)
        out.append(x)
    return ''.join(out)
def m(s):
    h = _bind(markdown.markdown(re.sub(r'([①-⑳]) +', '\\1\u00a0', s.strip())))      # 編號不單獨成一行
    return h[3:-4] if h.count('<p>') == 1 and h.startswith('<p>') and h.endswith('</p>') else h

def sec(t, color=''):
    """小節標題。color 用在有固定意思的標題：red 問題、green 解法。"""
    return f'<h2{f" style={chr(34)}--c:{PALETTE[color][0]}{chr(34)}" if color else ""}>{m(t)}</h2>'
def sub(t): return f'<h3>{m(t)}</h3>'
def lead(t): return f'<div class="lead">{m(t)}</div>'
def p(t): return f'<div class="tx">{m(t) if chr(10) in t.strip() else "<p>" + m(t) + "</p>"}</div>'
def prose(*paras):
    """長文：雙欄直排，一段一個參數。三段以上的說明用它，比整頁單欄好讀；放不下會從段落間換頁。"""
    return '<div class="prose">' + ''.join(f'<div class="tx">{m(x) if chr(10) in x.strip() else "<p>" + m(x) + "</p>"}</div>' for x in paras) + '</div>'
def refs(*items):
    """參考文獻：雙欄、編號凸排。item 自帶 [1] 這種編號時沿用，沒有就自動編。"""
    r = [re.match(r'\s*(\[[^\]]+\])?\s*(.*)', x, re.S).groups() for x in items]
    return '<div class="refs">' + ''.join(f'<div><b>{a or f"[{k}]"}</b><span>{m(b)}</span></div>' for k, (a, b) in enumerate(r, 1)) + '</div>'
def pull(big, small=''):
    return f'<div class="pull"><b>{m(big)}</b>' + (f'<span>{m(small)}</span>' if small else '') + '</div>'
def cols(*c, w=None):
    """並排，也用來排圖文並排：cols(p(…) + card(…), fig(…), w='1fr 1.3fr')。"""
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
def _group(kind, cards, shape, n=None):
    c = ''.join(x.replace('<div class="card', f'<div style="--k:{k}" class="card', 1) for k, x in enumerate(cards))
    return _same(f'<div class="{kind}{"" if shape == "auto" else " " + shape}" data-shape="{shape}" style="--n:{len(cards)}">{c}</div>', len(cards))
def row(*cards, shape='auto'):
    """並排卡片。shape='auto' 由引擎看空間決定：row 一排、grid 兩排（oo/oo）、stack 一張一列；也可以指定，另有 stair 斜著往下排。"""
    return _group('cards', cards, shape)
def steps(*cards):
    """階梯：越後面越高，用在逐步變好的比較。"""
    return _group('steps', cards, 'row')
def flow(*cards, shape='auto'):
    """箭頭卡片。auto：空間夠又放不順時，改成斜著往下的階梯（stair）。"""
    return _group('flow', cards, shape)
def icon(name):
    """Tabler 圖示（assets/tabler，MIT）。找不到會列出可用的名稱。"""
    f = HERE.parent / 'assets/tabler' / f'{name}.svg'
    assert f.exists(), f'沒有圖示 {name}，可用：' + ' '.join(x.stem for x in f.parent.glob('*.svg'))
    s = re.sub(r'<!--.*?-->', '', f.read_text(encoding='utf-8'), flags=re.S)
    return re.sub(r'<svg[^>]*>', '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">', s, count=1).strip()
def points(*items):
    """帶視覺錨點的說明。item＝(錨點, 主題, 內文)；錨點是圖示名稱，或 '=48 Mbps' 這種內文裡最關鍵的數字。取代一整塊的 prose。"""
    o = ''
    for a, t, b in items:
        if a.startswith('='):
            v = re.match(r'=(\S+)(?: +(.+))?$', a); w = _w(v[1]); k = f'<div class="an" style="--z:{min(24, 54 / max(w, 1) / .6):.1f}"><b>{html.escape(v[1])}</b>' + (f'<small>{v[2]}</small>' if v[2] else '') + '</div>'
        else: k = f'<div class="an i">{icon(a)}</div>'
        o += f'<div class="pt">{k}<div class="tx"><h4>{m(t)}</h4><p>{m(b)}</p></div></div>'
    return f'<div class="points">{o}</div>'
def bars(*rows, unit='', best=None):
    """橫條比較，從 0 開始。row＝(名稱, 數值, 說明)；best 是要強調的那一列（從 0 數），其餘用灰色。"""
    x = lambda v: float(str(v).replace(',', '')); top = max(x(v) for _, v, _ in rows)
    room = max(62, max(len(str(v)) for _, v, _ in rows) * 9.6 + _w(unit) * 4.6 + 10)      # 替最長的數字留位置
    return '<div class="bars">' + ''.join(
        f'<div class="br{" on" if k == best else ""}"><span>{m(a)}</span><div style="padding-right:{room:.0f}pt"><i style="width:{x(v) / top * 100:.1f}%"></i><b>{v}<small> {unit}</small></b></div><em>{m(t)}</em></div>'
        for k, (a, v, t) in enumerate(rows)) + '</div>'
def checklist(*items): return '<ol class="req">' + ''.join(f'<li><span>{m(x)}</span></li>' for x in items) + '</ol>'
def layers(*pairs): return '<ul class="layer">' + ''.join(f'<li><b>{m(a)}</b><em>{m(b)}</em></li>' for a, b in pairs) + '</ul>'
def so(): return '<div class="so">↓</div>'
def aside(title, body): return f'<div class="aside"><h3>{m(title)}</h3>{m(body) if chr(10) in body.strip() else "<p>" + m(body) + "</p>"}</div>'
def share(*parts, unit='', total=None):
    """組成條：一個總量由哪幾塊組成，長度照比例。part＝(名稱, 數值, 顏色)；total 是右端要寫的總量。"""
    x = lambda v: float(str(v).replace(',', '')); s = sum(x(v) for _, v, _ in parts); f = str
    u = '' if total and len(parts) > 5 else f'<small> {unit}</small>'      # 項目多時，單位只寫在合計
    assert total is None or abs(s - x(total)) < .011 * s, f'組成條加起來是 {s:g}，和總量 {total} 不合'
    return ('<div class="split"><div class="sb">' + ''.join(f'<i class="{c}" style="flex:{x(v) / s * 100:.2f}"></i>' for _, v, c in parts) + '</div><div class="sl">'
            + ''.join(f'<div class="{c}"><b>{f(v)}{u}</b><div>{m(a)}</div></div>' for a, v, c in parts)
            + (f'<div class="sum"><b>{f(total)}<small> {unit}</small></b>合計</div>' if total else '') + '</div></div>')
def shot(path, caption, source, license, marks=(), page=None, box=None, px=None, width=100, dpi=300):
    """論文或文件的截圖。path 是 PDF 時用 page（從 1 數）和 box（x0,y0,x1,y1，佔整頁的比例）裁切。
    marks：[(x0,y0,x1,y1,'①')]，佔圖的比例，畫成紅框；編號會壓到圖上的字時，最後加 'r' 改放右上角。source、license 必填；做法見 references/papers.md。"""
    assert source and license, '截圖一定要寫出處與授權'
    p_ = Path(path)
    if p_.suffix.lower() == '.pdf':
        q = fitz.open(p_)[page - 1]; R = q.rect; b = box or (0, 0, 1, 1)
        raw = q.get_pixmap(dpi=dpi, clip=fitz.Rect(R.width * b[0], R.height * b[1], R.width * b[2], R.height * b[3])).tobytes('png')
    else: raw = p_.read_bytes()
    size = Image.open(io.BytesIO(raw)).size
    h = _img(raw, 'image/png', size, f'{caption}<br>截圖出處：{source}，{license}' + ('；紅框與編號為本報告加註。' if marks else '。'), f'{width}%', px)
    o = ''.join(f'<u style="left:{x0 * 100:.1f}%;top:{y0 * 100:.1f}%;width:{(x1 - x0) * 100:.1f}%;height:{(y1 - y0) * 100:.1f}%"><b{" class=r" if at else ""}>{t}</b></u>' for x0, y0, x1, y1, t, *at in marks)
    return re.sub(r'(<img[^>]*>)', lambda x: f'<div class="shot">{x[1]}{o}</div>', h, count=1)
def fig(path, caption='', width=100, px=None):
    """px：圖檔裡最小的字是幾像素，用來算印出後幾 pt；SVG 會自動讀。"""
    raw = Path(path).read_bytes(); t = mimetypes.guess_type(str(path))[0] or 'image/png'
    if t == 'image/svg+xml':
        s = raw.decode('utf-8'); v = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', s)
        size = tuple(map(float, v.groups())) if v else tuple(float(re.search(rf'<svg[^>]*\b{k}="([\d.]+)', s)[1]) for k in ('width', 'height'))
        px = px or min((float(x) for x in re.findall(r'font-size[=:]\s*"?([\d.]+)', s)), default=None)
    else: size = Image.open(io.BytesIO(raw)).size
    return _img(raw, t, size, caption, f'{width}%', px)
def use3d(on=True):
    global D3; D3 = on
def fig3d(scene, caption, width=100, size=(1200, 560), alt=''):
    """3D 示意圖。scene 是場景檔（.js，寫法見 references/3d.md）。開關關著時回傳 alt（預設什麼都不放），所以重要資訊一定要在內文裡。"""
    if not D3: return alt
    import scene3d
    with tempfile.TemporaryDirectory() as t: f = Path(t) / 's.png'; px = scene3d.render(scene, f, *size); return fig(f, caption, width, px)
def _img(raw, t, size, caption, w, px=None):
    a = f' data-px="{px}" data-w="{size[0]:g}"' if px else ''
    return (f'<figure style="--w:{w}"><img width="{size[0]:g}" height="{size[1]:g}"{a} src="data:{t};base64,{base64.b64encode(raw).decode()}">'
            + (f'<figcaption>{m(caption)}</figcaption>' if caption else '') + '</figure>')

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
def frames(paths, caption='', keep=46, px=None):
    """連環圖：寬圖直向疊，每格加框、裁掉空白，字才夠大。窄圖改用 row 或 cols 並排。"""
    I = [_trim(Image.open(x).convert('RGB'), keep) for x in paths]; P = 34; w = max(i.width for i in I) + 2 * P
    O = Image.new('RGB', (w, sum(i.height + 2 * P + 16 for i in I) - 16), 'white'); d = ImageDraw.Draw(O); y = 0
    for i in I:
        h = i.height + 2 * P; O.paste(i, (P, y + P)); d.rounded_rectangle((1, y + 1, w - 2, y + h - 2), 16, outline='#c3cedd', width=3); y += h + 16
    b = io.BytesIO(); O.save(b, 'PNG')
    return _img(b.getvalue(), 'image/png', O.size, caption, '200%', px)
def table(head, rows, w=''):
    """w 例：'24% 38% 38%'。第一欄是項目名稱，自動加粗置中。"""
    g = ''.join(f'<col style="width:{x}">' for x in w.split())
    return ('<table class="tb">' + g + '<tr>' + ''.join(f'<th>{m(x)}</th>' for x in head) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{m(x)}</td>' for x in r) + '</tr>' for r in rows) + '</table>')

def _lines(text, lang):
    """逐行輸出，折行時凸排到原縮排 +2；中文一字佔兩格，註解的欄位才會對齊。"""
    toks = list(lex(text + '\n', get_lexer_by_name(lang, stripnl=False, ensurenl=False))) if lang else [(None, text)]      # 有結尾換行，最後一行的註解才認得出來
    if lang: toks[-1] = (toks[-1][0], toks[-1][1][:-1])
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
# 在瀏覽器裡完成：放不下就自動加頁、補上目錄頁碼、每頁找出剛好填滿的放大倍率
FIT = r"""<script>
const $=(e,s)=>[...e.querySelectorAll(s)], box=x=>x.getBoundingClientRect(), G0=PACE;
const H=document.querySelector('.sheet').clientHeight-3;
const h=e=>{e.style.height='auto';const v=box(e).height;e.style.height='';return v};
const wide=e=>e.scrollWidth>e.clientWidth+1||$(e,'.cards .card,.steps .card,.box,.cols>div,.pt .tx,.tb td').some(x=>x.scrollWidth>x.clientWidth+1);
const key=x=>x.matches('h2,h3,.chh');            // 標題要跟著後面的內容
// ---- 標題只在詞和詞之間換行：在詞界插 <wbr>，配合 keep-all
const seg=new Intl.Segmenter('zh-Hant',{granularity:'word'});
const texts=e=>{const w=document.createTreeWalker(e,4),a=[];while(w.nextNode())if(w.currentNode.data.trim())a.push(w.currentNode);return a};
$(document,'h1,h2,h3,h4,th,.pull b,.tb td:first-child,.br>span,.card>div:not(.big),.stat div>span').forEach(e=>{
  if(e.matches('.card>div,.stat div>span')){if(getComputedStyle(e).textAlign!='center'&&!e.closest('.cover')) return; e.classList.add('bal')} e.classList.add('kw');   // 置中的短句：只在詞界換行，而且各行長度相近
  texts(e).forEach(t=>{ if(t.parentNode.closest('.nb,code')) return;
    const W=[...seg.segment(t.data)].map(x=>x.segment), o=[]; W.forEach((w,i)=>{
      const a=W[i-1]; if(a=='/'&&/^[A-Za-z]{2}/.test(w)&&(W[i-2]||'').length>3) o.push(document.createElement('wbr')); if(i&&!(w.length==1&&!W.slice(i+1).join('').trim())&&!(a.length==1&&/[（「『《]$/.test(W[i-2]||''))&&!/^[，。、；：！？）」』】》\/\s…%的了嗎呢吧性化者]/.test(w)&&!/[（「『【《\/\s]$/.test(a)&&!/^[和與或在從到不再更最未可為是用要]$/.test(a)&&!(a.length==1&&w.length==1)&&(/[\u4e00-\u9fff）」：，、。]/.test(a+w))) o.push(document.createElement('wbr')); o.push(w)});
    t.replaceWith(...o)});
  const at=e.matches('.pull b')?'，':'：'; if(e.matches('.chh h1,h2,h3,.pull b')&&e.textContent.slice(0,-1).includes(at)&&[...e.childNodes].some(x=>x.nodeType==3&&x.data.endsWith(at))){      // 標題在冒號（標語在逗號）前後各自成塊
    const A=document.createElement('span'),B=document.createElement('span'); A.className=B.className='ib'; let d=A; [...e.childNodes].forEach(x=>{d.append(x); if(x.nodeType==3&&x.data.endsWith(at)) d=B}); e.replaceChildren(A,B)}
});
$(document,'.card code').forEach(x=>{if(x.textContent.length<15) x.classList.add('nb')});
// ---- 有 <br> 的格子：每段各自成一塊，才能分別檢查最後一行
$(document,'td,.card>div:not(.big),figcaption').forEach(e=>{ if(![...e.childNodes].some(x=>x.nodeName=='BR')) return;
  let d=document.createElement('div'); const o=[d]; [...e.childNodes].forEach(x=>{ if(x.nodeName=='BR'){d=document.createElement('div');o.push(d)} else d.append(x)});
  o.forEach(x=>x.className='seg'); e.replaceChildren(...o)});
function lines(e){                                // 量出每一行的左右界
  const L=[],g=document.createRange(); texts(e).forEach(t=>{g.selectNodeContents(t); for(const q of g.getClientRects()){ if(q.width<.5) continue;
    const a=L[L.length-1], mid=(q.top+q.bottom)/2; if(a&&mid>a.t&&mid<a.b&&q.left>=a.l-2){a.r=Math.max(a.r,q.right);a.t=Math.min(a.t,q.top);a.b=Math.max(a.b,q.bottom)} else L.push({l:q.left,r:q.right,t:q.top,b:q.bottom})}}); return L}
function runt(e){                                 // 最後一行是不是只剩幾個字
  const L=lines(e); if(L.length<2) return null; const f=parseFloat(getComputedStyle(e).fontSize), W=Math.max(...L.map(x=>x.r-x.l)), z=L[L.length-1];
  const w=z.r-z.l-(/[，。；：、！？）」]\s*$/.test(e.textContent)?f*.9:0); return w<(W<9*f?1.9*f:Math.max(3.3*f,W*.14))?{n:L.length,w:w/f,W}:null}
const TEXT='p,.lead,.tx,.seg,td,li,figcaption,.card>div:not(.big),.pull span,.refs span,.br em,h1,h2,h3,h4,th';
const leaf=e=>!$(e,TEXT).length&&!e.closest('.toc')&&e.textContent.trim();
function tidy(e){                                 // 先收緊字距少一行，再放寬字距，最後縮窄欄寬，讓最後一行有伴
  const a=runt(e); if(!a) return 0; const S=e.style, old=[S.letterSpacing,S.paddingRight,S.paddingLeft], good=n=>{const b=lines(e).length;return b<a.n||(n&&b==a.n&&!runt(e))}, em=getComputedStyle(e).fontSize;
  if(!e.matches('h1,h2,h3,h4,th')){
    for(let k=1;k<=7;k++){S.letterSpacing=-k*.004+'em'; if(good(0)&&!runt(e)) return 1}
    for(let k=1;k<=6;k++){S.letterSpacing=k*.005+'em'; if(good(1)) return 1} }
  S.letterSpacing=old[0]; const c=getComputedStyle(e), mid=c.textAlign=='center', R=parseFloat(c.paddingRight), Q=parseFloat(c.paddingLeft), u=parseFloat(em)*.25;
  for(let k=1;k*u<a.W*.3;k++){ if(mid){S.paddingLeft=Q+k*u/2+'px';S.paddingRight=R+k*u/2+'px'} else S.paddingRight=R+k*u+'px'; if(lines(e).length>a.n) break; if(!runt(e)) return 1}
  [S.letterSpacing,S.paddingRight,S.paddingLeft]=old; return -1}
function shrink(E,min){                           // 一組標題一起縮一點點，能放成一行就放成一行
  E=E.filter(x=>x.textContent.trim()); const one=()=>E.every(x=>lines(x).length<2); if(!E.length||one()) return; const z=E.map(x=>parseFloat(getComputedStyle(x).fontSize));
  for(let k=1;k>=min;k-=.01){E.forEach((x,i)=>x.style.fontSize=z[i]*k+'px'); if(one()) return} E.forEach(x=>x.style.fontSize='')}
function oneRow(e){for(let g=16;g>=5&&e.lastElementChild.offsetTop>e.firstElementChild.offsetTop;g--) e.style.columnGap=g+'pt'}      // 組成條的說明：縮小間距，讓合計留在同一行
function ugly(G){let s=0; $(G,'h4').forEach(x=>{if(lines(x).length>1)s+=3}); $(G,'.card>div:not(.big),.seg').forEach(x=>{if(!leaf(x))return; if(runt(x))s+=2; s+=Math.max(0,lines(x).length-4)}); return s}
const SHAPES={cards:n=>n==3?['row','stack']:n>3?['row','grid','stack']:['row'],flow:n=>['row','stair']};
$(document,'.big').forEach(b=>{                  // 窄欄放不下大數字：同一組一起縮，大小才一致
  const all=$(b.closest('.cards,.steps,.cols')||b.parentNode,'.num');
  for(let k=0;k<20&&b.scrollWidth>b.clientWidth+1;k++) all.forEach(x=>x.style.setProperty('--z',x.style.getPropertyValue('--z')*.93))});
function bits(x){                                 // 可以從中間切開的元件：切成哪些小塊
  if(x.matches('table.tb')) return [...x.rows].slice(1);
  if(x.matches('.box')) return [...x.querySelector('pre').children];
  if(x.matches('.prose,.refs,.req,.layer,.points,.bars')) return [...x.children];
  if(x.matches('.tx')) return x.children.length==1&&x.firstChild.matches('ul,ol')?[...x.firstChild.children]:[...x.children];
  return [];
}
function atoms(e){
  e.style.setProperty('--g',G0); e.style.height='auto';
  const c=[...e.children], end=box(e).bottom, A=c.map((x,i)=>{
    const full=(c[i+1]?box(c[i+1]).top:end)-box(x).top, b=bits(x);
    if(b.length<2) return {full,key:key(x),n:0};
    const hs=b.map(y=>[...y.getClientRects()].reduce((s,r)=>s+r.height,0)+1), sum=hs.reduce((s,v)=>s+v,0);
    const head=x.matches('table.tb')?box(x.rows[0]).height+12:x.matches('.box')?box(x.firstChild).height+16:6;
    const least=x.matches('table.tb,.req')?2:x.matches('.box')?4:1;
    return {full,key:false,n:b.length,head,least,hs:hs.map(v=>v*Math.max(1,full-head)/sum)}});
  e.style.height=''; return A;
}
function breaks(A,L){                              // 由前往後塞滿，每頁最多 L 高，回傳換頁位置 [第幾塊, 塊內第幾小塊]
  const out=[]; let u=0,n=0; const next=(i,k)=>{out.push([i,k]);u=0;n=0};
  const first=a=>a.n?Math.min(a.full,a.head+a.hs.slice(0,a.least).reduce((s,v)=>s+v,0)):a.full;
  A.forEach((a,i)=>{
    if(a.key){ let j=i,s=0; while(A[j]&&A[j].key) s+=A[j++].full; if(A[j]) s+=first(A[j]); if(u+s>L&&n) next(i,0); u+=a.full; return }
    if(u+a.full<=L){ u+=a.full;n++; return }
    if(a.n<2*a.least||!a.n){ if(n) next(i,0); u+=a.full;n++; return }
    for(let k0=0;;){
      let s=a.head,k=k0; while(k<a.n&&u+s+a.hs[k]<=L) s+=a.hs[k++];
      if(k==a.n){u+=s;n++;break}
      k=Math.min(k,a.n-a.least);
      if(k-k0<a.least){ if(n||(u&&k0)){next(i,k0);continue} k=Math.min(a.n,k0+a.least); if(k==a.n){u+=s;n++;break} }
      u+=a.head+a.hs.slice(k0,k).reduce((s,v)=>s+v,0); next(i,k); k0=k;
    }});
  return out;
}
function even(A,L,cuts){                           // 頁數不變，試過所有換頁位置，讓每頁一樣滿（動態規劃，空白越多罰得越重）
  const P=[[0,0]]; A.forEach((a,i)=>{ if(i&&!A[i-1].key) P.push([i,0]); for(let k=a.least;a.n&&k<=a.n-a.least;k++) P.push([i,k])}); P.push([A.length,0]);
  const part=(a,x,y)=>x==0&&y==a.n?a.full:a.head+a.hs.slice(x,y).reduce((s,v)=>s+v,0);
  const tall=([i,x],[j,y])=>{let s=0; for(let q=i;q<=j&&q<A.length;q++){ if(q==j&&!y) break; const a=A[q]; s+=a.n?part(a,q==i?x:0,q==j?y:a.n):a.full} return s};
  let D=P.map((_,b)=>b?null:{c:0,w:[]});
  for(let p=0;p<=cuts;p++){ const N=P.map(()=>null);
    D.forEach((d,a)=>{ if(d) for(let b=a+1;b<P.length;b++){ if(p==cuts&&b<P.length-1) continue; const u=tall(P[a],P[b]); if(u>L) break; const c=d.c+(1-u/L)**3; if(!N[b]||c<N[b].c) N[b]={c,w:[...d.w,P[b]]} }});
    D=N }
  const z=D[P.length-1]; return z&&z.w.slice(0,-1)}
function cut(x,k){                                 // 把第 k 小塊以後的內容移到新的一塊
  const y=x.cloneNode(true); bits(x).slice(k).forEach(z=>z.remove()); bits(y).slice(0,k).forEach(z=>z.remove());
  const b=y.matches('.box')&&y.querySelector('.bt b'); if(b&&!b.textContent.endsWith('（續）')) b.append('（續）');
  if(y.matches('.req')) y.style.counterReset='r '+k;
  x.after(y); return y;
}
const grown=[];
$(document,'.sheet').forEach((p,i)=>{
  const e=p.firstChild; e.style.setProperty('--g',GMIN); if(h(e)<=H) return;
  const A=atoms(e), B=breaks(A,H); if(!B.length) return;
  const C=even(A,H,B.length)||B;
  const ch=[...e.children]; grown.push([i+2,C.length+1].join('+'));
  C.reverse().forEach(([j,k])=>{ let x=k?cut(ch[j],k):ch[j]; const q=p.cloneNode(false), f=e.cloneNode(false); q.append(f); p.after(q); while(x){const z=x.nextSibling;f.append(x);x=z} });
});
let fixed=0; const still=[], turned=[], dense=[];
$(document,'.sheet').forEach((p,pi)=>{const e=p.firstChild, ok=g=>{e.style.setProperty('--g',g);return h(e)<=H&&!wide(e)};
  const fit=()=>{let lo=GMIN,hi=GMAX;for(let k=0;k<14;k++){const g=(lo+hi)/2;ok(g)?lo=g:hi=g} return {lo,good:ok(lo),left:(H-h(e))/H}};
  let F=fit(); const cost=(G,F,g0)=>ugly(G)+Math.max(0,F.left-.08)*30+Math.max(0,(g0-F.lo)/g0)*18+(F.good?0:1e3);
  $(e,'[data-shape=auto]').forEach(G=>{ const kind=G.classList[0], g0=F.lo; let best=['row',cost(G,F,g0),F];     // 換排法：字少折行、少留白的那種勝出
    for(const s of SHAPES[kind](G.children.length).slice(1)){G.classList.add(s); const X=fit(), c=cost(G,X,g0); G.classList.remove(s); if(c<best[1]-1) best=[s,c,X]}
    if(best[0]!='row'){G.classList.add(best[0]); turned.push((pi+2)+':'+best[0])} F=fit()});
  const lo=F.lo,good=F.good;
  $(e,'.cards,.steps,.flow').forEach(G=>shrink($(G,'h4'),.86)); $(e,'.sl').forEach(oneRow); $(e,'.bt b').forEach(x=>shrink([x],.78)); $(e,'table.tb').forEach(t=>[...t.rows[0].cells].forEach(x=>shrink([x],.86))); $(e,'h2,h3,.pt h4').forEach(x=>runt(x)&&shrink([x],.85));
  $(e,TEXT).filter(leaf).forEach(x=>{const k=tidy(x); if(k>0)fixed++; if(k<0) still.push((pi+2)+'|'+x.textContent.trim().slice(-9))});
  const left=H-h(e); let run=0,most=0; [...e.children].forEach(x=>{ if(x.matches('.tx,.prose,.lead')){run+=x.textContent.replace(/\s/g,'').length; most=Math.max(most,run)} else if(!key(x)) run=0}); if(most>320) dense.push((pi+2)+':'+most);
  if(good&&left<H*.14){const s=[...e.children].slice(1).filter(x=>!key(x.previousElementSibling)), d=Math.min(34,left/s.length);   // 餘白分到各區塊之間，標題不離開內容
    s.forEach(x=>x.style.marginTop=parseFloat(getComputedStyle(x).marginTop)+d+'px')}
  p.dataset.fit=[lo.toFixed(2),(left/H*100).toFixed(0),good?'ok':wide(e)?'wide':'tall'].join();
  $(e,'img[data-px]').forEach(x=>x.dataset.pt=(+x.dataset.px*box(x).width/+x.dataset.w*.75).toFixed(1))});
$(document,'.sheet').forEach((p,i)=>{const s=p.parentNode; if(!s.dataset.pg) s.dataset.pg=i+2});
$(document,'.toc a').forEach(x=>x.querySelector('.pg').textContent=document.querySelector(x.getAttribute('href')).dataset.pg);
Object.assign(document.body.dataset,{grown:grown.join(),fixed,still:still.join('\t'),turned:turned.join(),dense:dense.join()});
const c=document.querySelector('.cover');
for(let g=1;g>.7&&(c.scrollHeight>c.clientHeight+2||$(c,'.stat div').some(x=>x.scrollWidth>x.clientWidth+1));g-=.02) c.style.setProperty('--g',g);
$(c,'.stat div>span,.card>div,p').filter(leaf).forEach(x=>{if(tidy(x)>0)fixed++}); document.body.dataset.fixed=fixed;
c.dataset.cover=c.scrollHeight>c.clientHeight+2?'tall':'ok';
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

# ---------- 和原稿比對：哪些句子、數字、專有名詞沒有排進去 ----------
def _read(x):
    """原稿轉成純文字。x 是 .md／.txt／.docx／.pdf／.html 的路徑，或直接給文字。"""
    f = Path(x) if isinstance(x, Path) or (len(str(x)) < 260 and '\n' not in str(x)) else None
    if not f: return str(x)
    e = f.suffix.lower()
    if e == '.pdf': return '\n'.join(q.get_text() for q in fitz.open(f))
    if e == '.docx':
        s = zipfile.ZipFile(f).read('word/document.xml').decode('utf-8')
        s = re.sub(r'<w:(tab|br)[ /][^>]*>', ' ', re.sub(r'</w:p>', '\n', s)); return html.unescape(re.sub(r'<[^>]+>', '', s))
    s = f.read_text(encoding='utf-8')
    return _text(s) if e in ('.html', '.htm') else s
def _text(h):
    """HTML 轉文字；區塊之間換行，不同格子的字才不會黏在一起。"""
    h = re.sub(r'<(style|script|title)\b.*?</\1>', '', h, flags=re.S)
    h = re.sub(r'</?(strong|b|em|i|code|span|a|sub|sup|small)\b[^>]*>', '', h)
    return html.unescape(re.sub(r'<[^>]+>', '\n', h))
def _md(s):
    """去掉 Markdown 記號，留下讀者看得到的字。"""
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s); s = re.sub(r'\[([^\]]+)\]\(([^)]*)\)', r'\1 \2', s)
    return re.sub(r'(?m)^\s*(?:(?:#{1,6}|>|[-*+]|\d+\.)\s+|```.*)|\*\*|`|^\s*\|?[\s:|-]+\|?\s*$', '', s)
FACT = re.compile(r'\d+(?:[.,:]\d+)*|[A-Za-z][A-Za-z0-9_]*[A-Za-z0-9]')
def _facts(s): return {x.replace(',', '').lower(): x for x in FACT.findall(unicodedata.normalize('NFKC', s))}
def missing(src, done, omit=(), share=.6):
    """回傳（沒排進去的句子, 沒出現的數字與名詞）。omit 裡的片段視為已說明理由的省略。"""
    keep = [x for x in re.split(r'(?<=[。！？；\n|])', _md(_read(src))) if not any(_plain(o) in _plain(x) for o in omit)]
    gram = lambda v: {v[k:k + 3] for k in range(len(v) - 2)}
    G, lost = gram(_plain(done)), []
    for x in dict.fromkeys(x.strip(' \n|') for x in keep):      # PDF 每頁重複的頁首只算一次
        g = gram(_plain(x))
        if len(g) >= 6 and len(g & G) < share * len(g): lost.append(x)
    have, gone, s = _facts(done), [], ''.join(keep)
    q = unicodedata.normalize('NFKC', s)
    for k, v in _facts(s).items():
        if k not in have:
            i = q.find(v); gone.append(f'{v}（…{" ".join(q[max(0, i - 8):i + len(v) + 8].split())}…）')
    return lost, gone

class Doc:
    def __init__(self, title, kicker='', subtitle='', stats=(), summary=(), hero='#143f78', ink='#0d2f5e', toc='目錄', palette=None, cover_extra=''):
        """stats: [(大數字, 說明)] 建議 3 個；summary: [(標題, 一句話)] 建議 3 個；cover_extra: 目錄下方的元件，章節少時補滿封面。"""
        self.title, self.kicker, self.subtitle, self.stats, self.summary = title, kicker, subtitle, stats, summary
        self.cover_extra = cover_extra
        self.hero, self.ink, self.toc, self.palette, self.ch = hero, ink, toc, {**PALETTE, **(palette or {})}, []

    def chapter(self, title, desc, color, *parts):
        assert color in self.palette, f'沒有這個顏色：{color}'
        s = ''.join(parts)
        assert not re.search(r'<style|!important', s), '內容裡有外加樣式。缺少的元件請加進 magazine.py 和 style.css，不要另外疊樣式'
        self.ch.append((title, desc, color, s.split(PG)))

    def _css(self):
        s = (HERE / 'style.css').read_text(encoding='utf-8')
        s = re.sub(r'\bG\(([\d.]+)\)', r'calc(\1pt*var(--g))', s)
        s = re.sub(r'\bB\(([\d.]+)\)', r'calc(\1pt*(.65 + .35*var(--g)))', s)
        s = re.sub(r'\bK\(([\d.]+)\)', r'calc(\1pt*(.6 + .4*var(--g)))', s)
        s = s.replace('PALETTE', ''.join(f'.{k},.card.{k}{{--c:{c};--s:{b}}}' for k, (c, b) in self.palette.items()))
        q = lambda t: t.replace('\\', '\\\\').replace('"', '\\"')
        f = f'font:9pt {CJK},sans-serif'
        s = s.replace('PAGES', '\n'.join(
            f'@page c{k} {{@top-left{{content:"{q(" | ".join(x for x in (self.kicker, self.title) if x))}";{f};color:#80868b}}'
            f'@top-right{{content:"{k}　{q(t)}";font:bold 9.5pt {CJK},sans-serif;color:{self.palette[c][0]}}}}} .c{k}{{page:c{k}}}'
            for k, (t, _, c, _) in enumerate(self.ch, 1)))
        s = re.sub(r'(?<![\w"-])(NUM|HEAD|BODY|MONO|CJK|EMOJI)\b(?! TC)', lambda x: globals()[x[1]], s)      # 一次換完，字型名稱裡的 CJK 不能再被換
        return f':root{{--hero:{self.hero};--ink:{self.ink};--c:{self.hero};--s:#eef3fb}}' + s

    def html(self, gmin, gmax, pace):
        toc = body = ''               # 頁碼要等自動加頁後才知道，由 FIT 填入
        for k, (t, d, c, sheets) in enumerate(self.ch, 1):
            toc += f'<a href="#c{k}" class="{c}"><div class="n">{k}</div><div><b>{m(t)}</b><span>{m(d)}</span></div><div class="pg"></div></a>'
            head = f'<div class="chh"><div class="no">{k}</div><div><h1>{m(t)}</h1><p>{m(d)}</p></div></div>'
            body += f'<section class="ch c{k} {c}" id="c{k}">' + ''.join(
                f'<div class="sheet"><div class="in">{(head if j == 0 else "") + x}</div></div>' for j, x in enumerate(sheets)) + '</section>'
        w = max(_w(self.title) / 2, 1); big = 48 if w <= 10.2 else 490 / w if w <= 15.5 else 42      # 11～15 個字縮成一行，不從詞的中間斷開
        stat = f'<div class="stat" style="grid-template-columns:repeat({len(self.stats)},1fr)">' + ''.join(f'<div><b>{a}</b><span>{m(b)}</span></div>' for a, b in self.stats) + '</div>' if self.stats else ''
        cover = (f'<div class="cover"><div class="hero"><div class="k">{self.kicker}</div><h1 style="--h:{big:.1f}">{self.title}</h1><p>{m(self.subtitle)}</p>{stat}</div>'
                 f'<div class="cbody">{row(*[card(a, b) for a, b in self.summary]) if self.summary else ""}<h2>{self.toc}</h2><div class="toc">{toc}</div>{self.cover_extra}</div></div>')
        return (f'<!DOCTYPE html><html lang="zh-Hant"><meta charset="utf-8"><title>{html.escape(self.title)}</title><style>{self._css()}</style>'
                f'<body>{cover}{body}{FIT.replace("GMIN", str(gmin)).replace("GMAX", str(gmax)).replace("PACE", str(pace))}</body></html>')

    def build(self, pdf, source=None, original=None, omit=None, must_contain='', gmin=.85, gmax=1.45, pace=.95, max_blank=20, min_pt=8.9):
        """印 PDF、存縮圖總覽、回報驗收，回傳是否全過。
        source：排版前的定稿，每一句、每個數字都要排進去。original：潤稿前的原稿，只比對數字與名詞。
        omit：{'原文片段': '不放的理由'}。must_contain：逐字不能差的內容（程式碼、指令、輸出）。"""
        pdf = Path(pdf).resolve(); pdf.parent.mkdir(parents=True, exist_ok=True)
        bad, note, omit = [], [], omit or {}
        pdf.unlink(missing_ok=True)      # 舊檔開著會在這裡報錯，不會把舊檔誤當新檔
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:      # HTML 是中間檔，不留給使用者
            h = Path(tmp) / 'page.html'; h.write_text(self.html(gmin, gmax, pace), encoding='utf-8')
            base = [_chrome(), '--headless=new', '--disable-gpu', '--virtual-time-budget=60000']
            subprocess.run([*base, '--no-pdf-header-footer', f'--print-to-pdf={pdf}', h.as_uri()], capture_output=True, timeout=300)
            dom = subprocess.run([*base, '--dump-dom', h.as_uri()], capture_output=True, timeout=300).stdout.decode('utf-8', 'replace')
        dom = re.sub(r'src="data:[^"]+"', '', dom)
        fits = [x.split(',') for x in re.findall(r'data-fit="([^"]+)"', dom)]
        d = fitz.open(pdf); n = len(d)
        if not fits: raise SystemExit('量不到每頁的填滿結果')
        if n != len(fits) + 1: bad.append(f'頁數 {n}，應為 {len(fits) + 1}：有內容撐破一頁，目錄頁碼會錯')
        if 'data-cover="ok"' not in dom: bad.append('封面放不下：減少章節或摘要文字')
        for k, (g, left, st) in enumerate(fits, 2):
            if st == 'tall': bad.append(f'第 {k} 頁有一塊切不開又放不下（大圖、並排或卡片）：把它拆小，或縮小圖寬')
            elif st == 'wide': bad.append(f'第 {k} 頁有東西超出欄寬：改單欄，或拆成兩張表')
            elif int(left) > max_blank: bad.append(f'第 {k} 頁留白 {left}%：和相鄰頁合併、調整元件順序，或把旁邊的圖放大')
            elif int(left) > 12: note.append(f'第 {k} 頁留白 {left}%，看一眼是否能併頁')
        plain = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h)).strip()
        pages = list(enumerate(re.split(r'<div class="sheet"', dom)[1:], 2)); cover = re.split(r'<div class="sheet"', dom)[0]
        # 有沒有漏：逐句、逐數字比對
        done = _text(dom)
        if source is not None:
            lost, gone = missing(source, done, omit)
            if lost: bad.append(f'定稿有 {len(lost)} 句沒排進去：補上，或在 omit 寫明理由\n      ' + '\n      '.join(x[:60] for x in lost[:12]))
            if gone: bad.append(f'定稿有 {len(gone)} 個數字或名詞沒出現：' + '、'.join(gone[:40]))
        else: bad.append('沒有給 source：無法確認資訊有沒有漏')
        if original is not None:
            gone = missing(original, done, omit)[1]
            if gone: bad.append(f'原稿有 {len(gone)} 個數字或名詞在潤稿後不見了：' + '、'.join(gone[:40]))
        # 節奏：大字句是強調，用多了就不是強調；整頁都是字就不像雜誌
        claims = [('封面', plain(m(self.subtitle)))] + [('封面', f'{a}：{plain(m(b))}') for a, b in self.stats]
        pulls = [(k, plain(x)) for k, s in [(1, cover), *pages] for x in re.findall(r'<div class="pull"><b[^>]*>(.*?)</b>', s, re.S)]
        limit = max(1, math.ceil(n / 10))
        if len(pulls) > limit: bad.append(f'大字句 {len(pulls)} 句，{n} 頁最多 {limit} 句：重複的刪掉，其餘改成 p 或 card')
        claims += [(f'第 {k} 頁', t) for k, t in pulls]
        dull = [str(k) for k, s in pages if len(_plain(_text(s))) > 700 and not re.search(r'<img|class="(card|flow|steps|box|refs|tb|layer)', s)]
        if dull: note.append(f'第 {"、".join(dull)} 頁整頁都是文字：流程交給 icon-flowchart 畫成圖，比較改成 table，關鍵數字拉成 card')
        for x in (re.search(r'data-dense="([^"]*)"', dom) or [0, ''])[1].split(','):
            if x:
                k, c = x.split(':'); (bad if int(c) > 600 else note).append(f'第 {k} 頁有連續 {c} 字沒有視覺錨點：改成 points、bars、share，或在旁邊放圖')
        # 目錄、書籤、章節比例
        toc, k, secs = [], 2, dom.split('<section ')
        for i, (t, *_) in enumerate(self.ch, 1):
            toc.append([1, plain(m(t)), k]); size = secs[i].count('<div class="sheet"')
            if size > 8: note.append(f'第 {i} 章占 {size} 頁：能分成兩個主題就拆章，每章換一個顏色')
            for q in range(k, k + size): toc += [[2, plain(x), q] for x in re.findall(r'<h2[^>]*>(.*?)</h2>', dict(pages)[q], re.S)]
            k += size
        if n == len(fits) + 1: d.set_toc(toc); d.saveIncr()      # PDF 側邊書籤
        # 字級、字型、圖內文字
        size, small = 99, 0; allt = ''; fonts = set(); blind = []
        for k, q in enumerate(d, 1):
            allt += q.get_text()
            for b in q.get_text('dict')['blocks']:
                for l in b.get('lines', []):
                    for s in l['spans']:
                        if s['text'].strip():
                            fonts.add(s['font'].split('+')[-1])
                            if s['size'] < size: size, small = s['size'], k
        if size < min_pt: bad.append(f'第 {small} 頁有 {size:.1f}pt 的字，低於 {min_pt}')
        if odd := sorted(f for f in fonts if re.search(r'Times|MingLiU|SimSun|Song|Serif(?!.*Sans)', f)): bad.append('字型沒有對到，退回了襯線體：' + '、'.join(odd))
        for k, s in pages:
            for x in re.findall(r'<img[^>]*>', s):
                pt = re.search(r'data-pt="([\d.]+)"', x)
                if not pt: blind.append(str(k))
                elif float(pt[1]) < min_pt: bad.append(f'第 {k} 頁的圖，裡面最小的字印出來只有 {pt[1]}pt：放大圖、裁掉空白，或拆成兩張')
        if blind: note.append(f'第 {"、".join(dict.fromkeys(blind))} 頁的圖沒給 px，圖裡的字要放大到 100% 自己看')
        if '\ufffd' in allt: bad.append('有亂碼')
        if hole := re.findall(r'\[?(?:請於|TODO|待補|XXX)[^\n。]{0,40}', done): note.append('還有沒填的空格：' + ' / '.join(hole[:5]))
        flat = _plain(allt)
        miss = [l.strip() for l in must_contain.split('\n') if _plain(l) and _plain(l) not in flat]
        if miss: bad.append(f'逐字內容少了 {len(miss)} 行：' + ' / '.join(miss[:5]))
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
        grown = re.search(r'data-grown="([^"]+)"', dom)
        turned = re.search(r'data-turned="([^"]+)"', dom); fixed = re.search(r'data-fixed="(\d+)"', dom); still = re.search(r'data-still="([^"]+)"', dom)
        print(f'少字成行：修好 {fixed[1] if fixed else 0} 處' + ('，剩下 ' + '、'.join('第 {} 頁「…{}」'.format(*x.split('|', 1)) for x in html.unescape(still[1]).split('\t')) if still else '，沒有剩下的'))
        if turned: print('換了排法的卡片：', '、'.join('第 {} 頁 {}'.format(*x.split(':')) for x in turned[1].split(',')))
        if grown: print('自動加頁：', '、'.join('第 {} 張紙→{} 頁'.format(*x.split('+')) for x in grown[1].split(',')))
        print('要逐句核對的說法（和內頁的數字、限制有沒有矛盾）：', *(f'{a}　{b}' for a, b in claims), sep='\n  ')
        if omit: print('沒有放進去的內容：', *(f'{a}　{b}' for a, b in omit.items()), sep='\n  ')
        if note: print('提醒：', *dict.fromkeys(note), sep='\n  ')
        print('要用眼睛看的縮圖：', *sheets, sep='\n  '); print('通過' if not bad else 'FAIL\n  - ' + '\n  - '.join(bad))
        return not bad
