"""data-chart 引擎：數據 -> SVG 和 PNG，並在 Chrome 裡量測重疊、超出、壓線與字級。只用標準函式庫，另需 Chrome 或 Edge。

單位就是印出來的 pt：w=510 是 A4 版心全寬，字級 9 就是 9pt。放簡報用 w=960、scale=1.7。
每個圖種回傳一個面板，交給 figure() 排版、加上標題與資料來源，再輸出。用法見 examples/demo.py。
"""
import base64, datetime, json, math, os, re, shutil, subprocess, sys
from html import escape
from pathlib import Path

INK, MUTE, AXIS, GRID, REST = '#14283a', '#52616f', '#8a97a4', '#e4e9ee', '#aeb8c2'
LINE = ['#1f5fbf', '#c2452f', '#177a55', '#6b3fa0']          # 線與點：四色都夠深，字也能用
FILL = ['#1f5fbf', '#f0a04b', '#8fcfc0', '#5d6773']          # 色塊：灰階下深淺不同
DASH = ['', '9 4', '2.5 3.5', '10 3 2.5 3']
FONT = "'Noto Sans TC','Noto Sans CJK TC','Microsoft JhengHei','PingFang TC',sans-serif"
KINDS = ('實測', '模擬', '公式計算', '問卷', '統計', '估計', '描點', '示範')
BODY, HEAD, TITLE = 9, 10, 13
BAD, GOOD, OKBG, HOLE = '#b3201b', '#2f7d46', '#e6f3e8', '#eceef1'          # 超標、正常範圍的邊線與底色、缺資料的底色


def tw(s, z):
    """估計字寬，寧可略寬。"""
    return sum(1 if ord(c) > 0x2e7f else .3 if c in " .,:;'|!il" else .62 if c.isdigit() or c in '+−-–~=<>%' else .72 if c.isupper() else .57 for c in s) * z
def num(v, d=None):
    if v is None: return '無資料'
    if isinstance(v, str): return v
    fix = d is not None
    if d is None: d = 0 if abs(v) >= 1000 or float(v).is_integer() else 1 if abs(v) >= 10 else 2
    s = f'{v:,.{d}f}'
    return (s.rstrip('0').rstrip('.') if '.' in s and not fix else s).replace('-', '−')
def digits(vals):
    """同一組數字用同樣的小數位數。"""
    return max((len(f'{v:.6f}'.rstrip('0').split('.')[1]) for v in vals if isinstance(v, (int, float))), default=0) if vals else 0
def ticks(lo, hi, n=5):
    raw = (hi - lo) / n or 1; p = 10 ** math.floor(math.log10(raw)); step = next(p * m for m in ((1, 2, 2.5, 5, 10) if p >= 10 else (1, 2, 5, 10)) if p * m >= raw * .999)
    a, b = math.floor(lo / step + 1e-9), math.ceil(hi / step - 1e-9); return [round(k * step, 10) for k in range(a, b + 1)]
def lum(c):
    r = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; r = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in r]; return .2126 * r[0] + .7152 * r[1] + .0722 * r[2]
def on(c): return '#ffffff' if lum(c) < .3 else INK
def wrap(s, z, room):
    """照寬度折行；已經有 \\n 就照寫的折。"""
    out = []
    for part in str(s).split('\n'):
        cur = ''
        for tok in re.findall(r'[A-Za-z0-9.,%+−–\-/]+|\s|.', part):
            if cur and tw(cur + tok, z) > room - z and (tok not in '，。、；：）」' or tw(cur + tok, z) > room): out.append(cur.strip()); cur = ''
            cur += tok
        out.append(cur.strip())
    if len(out) > 1 and '\n' not in str(s) and len(out[-1]) < 3 and len(out[-2]) > 4: out[-2], out[-1] = out[-2][:-2], out[-2][-2:] + out[-1]
    return out


class Scene:
    """畫布：記住每段字的框和每條線經過的點，新的標籤才找得到空位。"""
    def __init__(s, w, scale): s.w, s.k, s.o, s.boxes, s.ink, s.warn, s.bad = w, scale, [], [], [], [], []
    def add(s, x): s.o.append(x)
    def text(s, x, y, v, z=BODY, c=INK, b=400, a='start', halo=False, keep=True):
        w = tw(v, z); x0 = x - (w if a == 'end' else w / 2 if a == 'middle' else 0)
        if keep: s.boxes.append((x0, y - z * .88, x0 + w, y + z * .22))
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" font-weight="{b}" text-anchor="{a}"' + (' paint-order="stroke" stroke="#fff" stroke-width="3" stroke-linejoin="round"' if halo else '') + f'>{escape(v)}</text>')
    def path(s, d, c, w=1, dash='', cls='', cap='round'): s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="{cap}"' + (f' stroke-dasharray="{dash}"' if dash else '') + (f' class="{cls}"' if cls else '') + '/>')
    def rect(s, x, y, w, h, c, r=0, cls='', o=1): s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{c}"' + (f' rx="{r}"' if r else '') + (f' class="{cls}"' if cls else '') + (f' opacity="{o}"' if o != 1 else '') + '/>')
    def mark(s, x, y, c, k=0, r=3):
        d = {0: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"', 1: f'<rect x="{x-r*.9:.1f}" y="{y-r*.9:.1f}" width="{r*1.8:.1f}" height="{r*1.8:.1f}"', 2: f'<path d="M{x:.1f} {y-r*1.2:.1f}L{x+r*1.15:.1f} {y+r*.85:.1f}H{x-r*1.15:.1f}Z"', 3: f'<path d="M{x:.1f} {y-r*1.3:.1f}L{x+r*1.3:.1f} {y:.1f}L{x:.1f} {y+r*1.3:.1f}L{x-r*1.3:.1f} {y:.1f}Z"'}[k % 4]
        s.add(d + f' fill="{c}" stroke="#fff" stroke-width="1"/>'); s.ink += [(x + i, y + j, 2) for i in (-r, 0, r) for j in (-r, 0, r)]
    def trace(s, pts, wt=1):
        for (a, b), (c, d) in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(c - a, d - b) / 2.5)); s.ink += [(a + (c - a) * i / n, b + (d - b) * i / n, wt) for i in range(n + 1)]
    def place(s, x, y, lines, box, z=BODY, c=INK, b=600, want='', gap=6, pref='', value=False):
        """在錨點附近找空位放字；離得遠就拉一條細線。want 可指定 N NE E SE S SW W NW。"""
        w = max(tw(v, z) for v in lines); h = z * (1.0 if value else 1.28) * len(lines); best = None
        for dist in (gap, gap + 4) if value else (gap, gap + 8, gap + 18, gap + 32, gap + 50, gap + 72):
            for k, (n, dx, dy) in enumerate((('N', 0, -1), ('NE', 1, -.8), ('E', 1, 0), ('SE', 1, .8), ('S', 0, 1), ('SW', -1, .8), ('W', -1, 0), ('NW', -1, -.8))):
                if want and n != want: continue
                cx = x + dx * (dist + w / 2 if dx else 0); cy = y + dy * (dist + h / 2 if n in 'NS' else (dist * .7 + h / 2)); B = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
                out = max(0, box[0] - B[0]) + max(0, B[2] - box[2]) + max(0, box[1] - B[1]) + max(0, B[3] - box[3])
                hit = sum(max(0, min(B[2], q[2]) - max(B[0], q[0]) + 2) * max(0, min(B[3], q[3]) - max(B[1], q[1]) + 1) for q in s.boxes if q[0] < B[2] + 2 and q[2] > B[0] - 2 and q[1] < B[3] + 1 and q[3] > B[1] - 1)
                run = sum(q[2] for q in s.ink if B[0] - 2 < q[0] < B[2] + 2 and B[1] - 1 < q[1] < B[3] + 1)
                cost = out * 40 + hit * 6 + run * 9 + (dist - gap) * .5 + k * .2 + (4 if pref and n[0] != pref else 0) + (3 if value and dx else 0)
                if best is None or cost < best[0]: best = (cost, B, dist, dx, dy)
        cost, B, dist, dx, dy = best
        if value and cost > 45: return False
        if dist > gap + 10:
            tx, ty = min(max(x, B[0]), B[2]), (B[3] + 1 if B[3] < y else B[1] - 1 if B[1] > y else (B[1] + B[3]) / 2); L = math.hypot(tx - x, ty - y) or 1
            s.path(f'M{x+(tx-x)/L*4:.1f} {y+(ty-y)/L*4:.1f}L{tx:.1f} {ty:.1f}', MUTE, .7)
        a, tx = ('middle', (B[0] + B[2]) / 2) if not dx else ('start', B[0]) if dx > 0 else ('end', B[2])
        for i, v in enumerate(lines): s.text(tx, B[1] + z * ((.88 if value else 1.0) + 1.28 * i), v, z, c, b if i == 0 else 400, a, True)
        return True


class Panel:
    """一個座標框。子類別實作 prep(寬) 和 draw(場景, x, y, w, h)。"""
    title = unit = ''; legend = (); left = right = 0; foot = 14; top = 4; min_h = 0
    def prep(s, w): pass
    def ref_y(s, S, x, w, y, v, txt, box):
        S.path(f'M{x:.1f} {y:.1f}H{x+w:.1f}', INK, 1, '5 3', cap='butt'); S.ink += [(x + i * 3, y, .6) for i in range(int(w / 3))]; s.later.append((x, w, y, txt))
    def put_refs(s, S, box):
        for x, w, y, t in s.later:
            W = tw(t, BODY); best = min(((sum(q[2] for q in S.ink if a - 2 < q[0] < a + W + 2 and b - 9 < q[1] < b + 2.5) * 9 + sum(60 for q in S.boxes if q[0] < a + W + 2 and q[2] > a - 2 and q[1] < b + 2 and q[3] > b - 8.5) + i * .4 + j, a, b) for i, a in enumerate((x + 4, x + w - W - 4, x + w * .33 - W / 2, x + w * .5 - W / 2, x + w * .67 - W / 2)) for j, b in enumerate((y - 3.5, y + 10.5)) if b - 9 > box[1] - 6 and b < box[3]), default=(0, x + 4, y - 3.5))
            S.text(best[1], best[2], t, BODY, INK, 500, halo=True)


def _span(vals, zero, lim, n=5):
    v = [x for x in vals if x is not None]; lo, hi = min(v), max(v)
    if lim: lo, hi = lim; t = [x for x in ticks(lo, hi, n) if lo - 1e-9 <= x <= hi + 1e-9]; return lo, hi, t
    if zero: lo, hi = min(lo, 0), max(hi, 0)
    if lo == hi: hi = lo + 1
    t = ticks(lo, hi, n); return t[0], t[-1], t
def _date(x):
    m = re.fullmatch(r'(\d{4})[-/](\d{1,2})(?:[-/](\d{1,2}))?', str(x)); return datetime.date(int(m[1]), int(m[2]), int(m[3] or 1)).toordinal() if m else None


class line(Panel):
    """折線。x 可以是數字、日期（'2026-03-01' 或 '2026-03'，照實際間隔排）或類別文字；series＝{名稱: [y…]}，沒有資料的點給 None，線會斷開。
    ok＝(下限, 上限, '規定範圍') 鋪綠底，範圍外的點變紅，任一邊可給 None；right＝名稱或 [名稱…]，改用右邊的軸（兩軸都從 0 開始）。
    點少時每一點自動標數值，labels=True／False 可強制。
    focus 其餘變灰；band＝{名稱: (下限, 上限)}；refs＝[(y, '門檻 50')]；spans＝[(x0, x1, '停電')]；marks＝[(x, 名稱, '說明'[, 方向])]；step=True 畫階梯；dots 控制資料點。"""
    def __init__(s, x, series, title='', unit='', xlabel='', focus=None, band=None, refs=(), spans=(), marks=(), ylim=None, zero=False, log=False, step=False, dots=None, xticks=None, xlog=False, values=True, ok=None, right=None, right_unit='', labels=None):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.focus = [focus] if isinstance(focus, str) else focus; s.later = []; s.twin = [right] if isinstance(right, str) else list(right or [])
        if s.twin: s.zero = True; s.values = False; s.legend = [(f"{n}（{'右' if n in s.twin else '左'}軸）", s.color(i, n) + '~' + str(i)) for i, n in enumerate(series)]; assert all(n in series for n in s.twin), 'right 要和名稱完全相同'
        for n, y in series.items(): assert len(y) == len(x), f'「{n}」有 {len(y)} 個值，x 有 {len(x)} 個'
        d = [_date(v) for v in x]; s.kind = 'num' if all(isinstance(v, (int, float)) for v in x) else 'date' if all(v is not None for v in d) else 'cat'
        s.X = list(x) if s.kind == 'num' else d if s.kind == 'date' else list(range(len(x)))
        if xlog: s.X = [math.log10(v) for v in s.X]
    def at(s, v):
        if s.kind == 'cat': return s.x.index(v) if v in s.x else float(v)
        v = _date(v) if s.kind == 'date' else v; return math.log10(v) if s.xlog else v
    def color(s, i, n): return LINE[i % 4] if not s.focus else LINE[s.focus.index(n) % 4] if n in s.focus else '#8d98a3'
    def prep(s, w):
        f = (lambda v: math.log10(v)) if s.log else (lambda v: v); s.f = lambda v: None if v is None else f(v)
        vals = [s.f(v) for k, y in s.series.items() if k not in s.twin for v in y if v is not None] + [s.f(v) for v in (s.ok or ())[:2] if v is not None] + [s.f(r[0]) for r in s.refs] + [s.f(v) for b in (s.band or {}).values() for e in b for v in e if v is not None]
        if s.log: s.lo, s.hi = math.floor(min(vals) + 1e-9), math.ceil(max(vals) - 1e-9); s.T = [(k, num(10 ** k)) for k in range(s.lo, s.hi + 1)]
        else: s.lo, s.hi, t = _span(vals, s.zero, s.ylim); d = digits(t); s.T = [(v, num(v, d)) for v in t]
        s.d = digits([v for y in s.series.values() for v in y if v is not None]); s.left = max(tw(t, BODY) for _, t in s.T) + 6
        s.end = [(n, next((k for k in range(len(y) - 1, -1, -1) if y[k] is not None), None)) for n, y in s.series.items()]
        many = max(sum(v is not None for v in y) for y in s.series.values()); s.all = s.labels if s.labels is not None else (len(s.series) <= 2 and many <= 14 and not s.step and w / max(len(s.X), 1) >= tw(num(max(abs(v) for y in s.series.values() for v in y if v is not None), min(s.d, 2)), BODY) * .72)
        s.lab = {n: [n] if len(s.series) > 1 and not s.twin else [] for n, _ in s.end}
        if s.values and not s.all:
            for n, k in s.end: s.lab[n] = s.lab[n] + [num(s.series[n][k], min(s.d, 2))]
        one = lambda L: '　'.join(L); room = w * .27
        s.lab = {n: ([one(L)] if L and tw(one(L), BODY) <= room else [y for q in L for y in wrap(q, BODY, room)]) for n, L in s.lab.items()}
        s.right = max([tw(t, BODY) for L in s.lab.values() for t in L] + [0]) + 12; s.foot = 26 if s.xlabel else 14
        if s.twin:
            top = max(v for n in s.twin for v in s.series[n] if v is not None); k = len(s.T) - 1; raw = top / k; e = 10 ** math.floor(math.log10(raw)); st = next(e * m for m in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10) if e * m >= raw * .9999); s.hi2 = st * k; d = digits([st * i for i in range(k + 1)]); s.T2 = [num(st * i, d) for i in range(k + 1)]; s.right = max(tw(t, BODY) for t in s.T2) + 8
            if s.lo < 0: s.fail = '有負值時不能用左右兩軸：改成上下兩個面板'
        if len(s.series) > 4 and not s.focus: s.fail = f'{len(s.series)} 條線同樣重要會分不清：用 focus 指定主角，或拆成小圖'
    def draw(s, S, x, y, w, h):
        a, b = min(s.X), max(s.X); pad = 0 if s.kind != 'cat' else .25; a -= pad; b += pad; b = b if b > a else a + 1; box = (x, y - 4, x + w, y + h)
        px = lambda v: x + (v - a) / (b - a) * w; py = lambda v: y + h - (v - s.lo) / (s.hi - s.lo) * h
        Y = lambda n: (lambda v: y + h - v / s.hi2 * h) if n in s.twin else (lambda v: py(s.f(v)))
        if s.ok:
            a0, b0 = s.ok[0], s.ok[1]; u, v = (y if b0 is None else py(s.f(b0))), (y + h if a0 is None else py(s.f(a0))); S.rect(x, u, w, v - u, OKBG)
        s.hole = []; gone = [all(q[i] is None for q in s.series.values()) for i in range(len(s.X))]; i = 0
        while i < len(gone):
            if not gone[i]: i += 1; continue
            j = i
            while j + 1 < len(gone) and gone[j + 1]: j += 1
            u = px((s.X[i - 1] + s.X[i]) / 2) if i else x; v = px((s.X[j] + s.X[j + 1]) / 2) if j + 1 < len(s.X) else x + w; S.rect(u, y, v - u, h, HOLE); s.hole.append((u, v)); i = j + 1
            if v - u > tw('缺資料', BODY) + 2: S.text((u + v) / 2, y + h - 5, '缺資料', BODY, MUTE, a='middle')
            else: [S.text((u + v) / 2, y + h - 5 - 10.5 * (2 - k), c, BODY, MUTE, a='middle') for k, c in enumerate('缺資料')]
        for p in s.spans:
            u, v = px(s.at(p[0])), px(s.at(p[1])); S.rect(u, y, v - u, h, '#f1ead9'); L = wrap(p[2], BODY, max(v - u - 4, 40)); [S.text((u + v) / 2, y + 10 + 11 * i, t, BODY, '#6a5525', 500, 'middle') for i, t in enumerate(L)]
        for v, t in s.T: S.path(f'M{x:.1f} {py(v):.1f}H{x+w:.1f}', AXIS if (v == 0 or v == s.lo) else GRID, 1 if (v == 0 or v == s.lo) else .8, cap='butt'); S.text(x - 5, py(v) + 3.2, t, BODY, MUTE if not s.twin or len(s.series) != 2 else s.color(0, '') if list(s.series)[0] not in s.twin else s.color(1, ''), a='end')
        if s.twin:
            for i, t in enumerate(s.T2): S.text(x + w + 5, y + h - h * i / (len(s.T2) - 1) + 3.2, t, BODY, MUTE if len(s.series) != 2 else s.color(list(s.series).index(s.twin[0]), ''))
            if s.right_unit: S.text(x + w + s.right, y - 10, s.right_unit, BODY, MUTE, a='end')
        if s.ok:
            for v, t in ((s.ok[1], '上限'), (s.ok[0], '下限')):
                if v is not None: S.path(f'M{x:.1f} {py(s.f(v)):.1f}H{x+w:.1f}', GOOD, 1.2, cap='butt'); S.ink += [(x + i * 3, py(s.f(v)), .6) for i in range(int(w / 3))]; s.later.append((x, w, py(s.f(v)), f'{t} {num(v)}' + (f'（{s.ok[2]}）' if len(s.ok) > 2 and v == (s.ok[1] if s.ok[1] is not None else s.ok[0]) else '')))
        s.xaxis(S, px, x, y + h, w, a, b)
        order = sorted(enumerate(s.series.items()), key=lambda t: bool(s.focus and t[1][0] in s.focus)); ends = []
        for i, (n, ys) in order:
            c = s.color(i, n); P = [(px(u), None if v is None else Y(n)(v)) for u, v in zip(s.X, ys)]; main = not s.focus or n in s.focus
            if s.band and n in s.band:
                lo, hi = s.band[n]; q = [(p[0], py(s.f(l)), py(s.f(u))) for p, l, u in zip(P, lo, hi) if l is not None]; S.add('<path d="M' + 'L'.join(f'{e[0]:.1f} {e[2]:.1f}' for e in q) + 'L' + 'L'.join(f'{e[0]:.1f} {e[1]:.1f}' for e in q[::-1]) + f'Z" fill="{c}" opacity=".14"/>')
            seg = []; run = []
            for p in P + [(0, None)]:
                if p[1] is None: seg += [run] if run else []; run = []
                else:
                    if s.step and run: run.append((p[0], run[-1][1]))
                    run.append(p)
            for q in seg: S.path('M' + 'L'.join(f'{u:.1f} {v:.1f}' for u, v in q), c, 2.2 if main else 1.5, DASH[i % 4] if not s.focus else '' if main else DASH[(i % 3) + 1], 'ink'); S.trace(q, 1)
            out = [v is not None and s.ok and n not in s.twin and ((s.ok[0] is not None and v < s.ok[0]) or (s.ok[1] is not None and v > s.ok[1])) for v in ys]
            for i0 in range(len(P) - 1):
                if out[i0] and out[i0 + 1] and not s.step and (s.ok[1] is None or (ys[i0] > s.ok[1]) == (ys[i0 + 1] > s.ok[1])): S.path(f'M{P[i0][0]:.1f} {P[i0][1]:.1f}L{P[i0+1][0]:.1f} {P[i0+1][1]:.1f}', BAD, 2.6)
            for q, r in zip(seg, seg[1:]):
                if r[0][0] - q[-1][0] > 24 and not any(a0 < (q[-1][0] + r[0][0]) / 2 < b0 for a0, b0 in s.hole): s.gap = getattr(s, 'gap', []) + [((q[-1][0] + r[0][0]) / 2, (q[-1][1] + r[0][1]) / 2)]
            few = sum(p[1] is not None for p in P) <= 14
            if (few and not s.step) if s.dots is None else s.dots: [S.mark(p[0], p[1], c, i, 2.7 if main else 2) for p in P if p[1] is not None]
            else: [S.mark(q[0][0], q[0][1], c, i, 2.4) for q in seg if len(q) == 1]
            for p, o in zip(P, out):
                if o: S.mark(p[0], p[1], BAD, i, 3.8)
            s.out = getattr(s, 'out', {}); s.out[n] = out
            k = dict(s.end)[n]
            if k is not None: ends.append([P[k][1], P[k][0], n, c, main])
        for r in s.refs: s.ref_y(S, x, w, py(s.f(r[0])), r[0], r[1], box)
        # 線尾標籤：放在右側留白，太擠就上下推開並拉細線
        H = lambda e: 11.5 * len(s.lab[e[2]]); ends = sorted([e for e in ends if s.lab[e[2]]]); pos = [e[0] for e in ends]
        for _ in range(300):
            moved = False
            for i in range(len(ends) - 1):
                need = (H(ends[i]) + H(ends[i + 1])) / 2 + 1.5 - (pos[i + 1] - pos[i])
                if need > .05: pos[i] -= need / 2; pos[i + 1] += need / 2; moved = True
            for i, e in enumerate(ends): pos[i] = min(max(pos[i], y - 6 + H(e) / 2), y + h + 6 - H(e) / 2)
            if not moved: break
        for p, e in zip(pos, ends):
            tx = x + w + 11
            if abs(p - e[0]) > 3 or x + w - e[1] > 8: S.path(f'M{e[1]+4:.1f} {e[0]:.1f}L{tx-6:.1f} {p:.1f}H{tx-2:.1f}', e[3], .8)
            for i, t in enumerate(s.lab[e[2]]): S.text(tx, p - H(e) / 2 + 9 + 11.5 * i, t, BODY, e[3] if e[4] else MUTE, 700 if e[4] else 500)
        for m in s.marks:
            u = s.at(m[0]); ys = s.series[m[1]] if m[1] in s.series else None; v = Y(m[1])(ys[s.X.index(u)]) if ys else py(s.f(m[1])); i = list(s.series).index(m[1]) if ys else 0
            S.mark(px(u), v, BAD if ys and s.out[m[1]][s.X.index(u)] else s.color(i, m[1]) if ys else INK, i, 3.8); S.place(px(u), v, m[2].split('\n'), box, want=m[3] if len(m) > 3 else '')
        if s.all:
            told = {(m[1], s.at(m[0])) for m in s.marks if m[1] in s.series and num(s.series[m[1]][s.X.index(s.at(m[0]))], min(s.d, 2)) in m[2]}; miss = 0; N = list(s.series)
            for i, n in enumerate(N):
                for j, (u, v) in enumerate(zip(s.X, s.series[n])):
                    if v is None or (n, u) in told: continue
                    q = Y(n)(v); rest = [Y(k)(s.series[k][j]) for k in N if k != n and s.series[k][j] is not None]; near = [Y(n)(s.series[n][k]) for k in (j - 1, j + 1) if 0 <= k < len(s.X) and s.series[n][k] is not None]
                    pref = 'S' if (rest and q > min(rest)) or (not rest and near and all(k < q for k in near)) else 'N'; o = s.out[n][j]
                    miss += not S.place(px(u), q, [num(v, min(s.d, 2))], (x - 12, y - 6, x + w + 12, y + h), c=BAD if o else s.color(i, n) if len(N) > 1 and (not s.focus or n in s.focus) else INK if len(N) == 1 else MUTE, b=700 if o else 500, gap=5, pref=pref, value=True)
            if miss: S.warn.append(f'有 {miss} 個點太擠，沒有標數值：加大 h，或用 labels=False 只留 marks')
        seen = []
        for u, v in getattr(s, 'gap', []):
            if any(abs(u - q) < 12 for q in seen): continue
            seen.append(u); S.place(u, v, ['缺資料'], box, c=MUTE, b=400, gap=-5)
        s.put_refs(S, box)
    def xaxis(s, S, px, x, y, w, a, b):
        if s.kind == 'cat': T = [(i, str(v)) for i, v in enumerate(s.x)]
        elif s.xticks: T = [(s.at(v[0]), v[1]) if isinstance(v, tuple) else (s.at(v), num(v) if s.kind == 'num' else str(v)) for v in s.xticks]
        elif len(s.x) <= 9 and not s.xlog and (s.kind == 'num' or all(re.fullmatch(r'\d{4}[-/]\d{1,2}[-/]\d{1,2}', str(v)) for v in s.x)):      # 點不多：直接標實際量測的位置
            d = digits(s.x); T = [(v, num(v, d) if s.kind == 'num' else '{0.month}/{0.day}'.format(datetime.date.fromordinal(v))) for v in s.X]
        elif s.kind == 'date':
            D = datetime.date.fromordinal; months = (b - a) > 75; full = all(re.fullmatch(r'\d{4}[-/]\d{1,2}', str(v)) for v in s.x)
            if months or full:
                d0, d1 = D(int(a)), D(int(b)); c = [(yy, mm) for yy in range(d0.year, d1.year + 1) for mm in range(1, 13) if a <= datetime.date(yy, mm, 1).toordinal() <= b]; st = next(k for k in (1, 2, 3, 6, 12) if len(c) / k * 34 <= w or k == 12); c = [q for q in c if (q[1] - 1) % st == 0]
                T = [(datetime.date(q[0], q[1], 1).toordinal(), f'{q[0]}/{q[1]}' if (i == 0 or q[1] == 1) else f'{q[1]} 月') for i, q in enumerate(c)]
            else: st = next(k for k in (1, 2, 5, 7, 14) if (b - a) / k * 28 <= w or k == 14); T = [(v, f'{D(v).month}/{D(v).day}') for v in range(int(a), int(b) + 1, st)]
        elif s.xlog: T = [(k, num(10 ** k)) for k in range(math.ceil(a - 1e-9), math.floor(b + 1e-9) + 1)]
        else: t = [v for v in ticks(a, b, max(2, min(6, int(w / 45)))) if a - 1e-9 <= v <= b + 1e-9]; d = digits(t); T = [(v, num(v, d)) for v in t]
        last = -1e9; slot = w / max(len(T), 1); lines = 1
        for v, t in T:
            L = wrap(t, BODY, slot - 3) if s.kind == 'cat' and tw(t, BODY) > slot - 3 else [t]; W = max(tw(q, BODY) for q in L); X = px(v)
            if X - W / 2 < last + 4: continue
            S.path(f'M{X:.1f} {y:.1f}v3', AXIS, .8); [S.text(X, y + 12 + 10.5 * i, q, BODY, MUTE, a='middle') for i, q in enumerate(L)]; last = X + W / 2; lines = max(lines, len(L))
        if s.xlabel: S.text(x + w, y + 12 + 12 * lines, s.xlabel, BODY, MUTE, a='end')


class bar(Panel):
    """長條，永遠從 0 開始。data＝[值…] 或 {組名: [值…]}。預設橫放（名稱放得下），vertical=True 直放。
    focus＝要強調的名稱；ok＝(下限, 上限) 畫出門檻並把不合格的數值標成紅色 ×；target＝[門檻…] 畫短刻線；err＝[±…] 或 [(低, 高)…]；refs＝[(值, '目標 80')]；stacked=True 堆疊；sort=True 由大到小；notes＝[每一條右邊的補充]。"""
    def __init__(s, labels, data, title='', unit='', focus=None, target=None, target_name='門檻', err=None, refs=(), stacked=False, vertical=False, sort=False, lim=None, notes=None, colors=None, xlabel='', ok=None):
        refs = list(refs) + ([(v, f'{t} {num(v)}') for v, t in zip(ok, ('至少', '上限')) if v is not None] if ok and not refs else [])
        data = data if isinstance(data, dict) else {'': data}
        for n, v in data.items(): assert len(v) == len(labels), f'「{n}」有 {len(v)} 個值，名稱有 {len(labels)} 個'
        if sort:
            o = sorted(range(len(labels)), key=lambda i: -sum(v[i] or 0 for v in data.values())); pick = lambda q: q and [q[i] for i in o]; labels = pick(labels); data = {n: pick(v) for n, v in data.items()}; target, err, notes = pick(target), pick(err), pick(notes)
        s.__dict__.update({k: v for k, v in locals().items() if k not in ('s', 'o', 'pick')}); s.focus = [focus] if isinstance(focus, str) else focus; s.later = []
        s.legend = [(n, s.col(j, None)) for j, n in enumerate(data)] if len(data) > 1 else []
        if target: s.legend = (s.legend or [(title or '數值', s.col(0, focus and s.focus[0]))]) + [(target_name, '|')]
        if s.focus and len(data) == 1: assert all(f in labels for f in s.focus), 'focus 要和名稱完全相同'
    def col(s, j, lab): return s.colors[j] if s.colors else (LINE[0] if not s.focus or lab in s.focus else REST) if len(s.data) == 1 else FILL[j % 4]
    def prep(s, w):
        n = len(s.labels); V = list(s.data.values()); E = []
        if s.err: E = [e for v, q in zip(V[0], s.err) if v is not None and q is not None for e in (q if isinstance(q, tuple) else (v - q, v + q))]
        tot = [sum(max(v[i] or 0, 0) for v in V) for i in range(n)] + [sum(min(v[i] or 0, 0) for v in V) for i in range(n)] if s.stacked else [q for v in V for q in v]
        s.lo, s.hi, t = _span(tot + E + [r[0] for r in s.refs] + [q for q in s.target or [] if q is not None], True, s.lim); d = digits(t); s.T = [(v, num(v, d)) for v in t]; s.d = min(digits([q for v in V for q in v if q is not None]), 2)
        if s.lo > 0 or (s.hi < 0): s.fail = '長條圖的軸一定要包含 0；要看小差距請改用 dots()'
        s.room = max(tw(num(q, s.d), BODY) for v in V for q in v) + (15 if s.ok else 6)
        g = 1 if s.stacked else len(V)
        if s.vertical:
            s.left = max(tw(t, BODY) for _, t in s.T) + 6; slot = (w - s.left) / n; s.L = [wrap(q, BODY, slot - 4) for q in s.labels]; s.foot = 5 + 11 * max(map(len, s.L)) + (12 if s.xlabel else 0); s.top = 14; s.min_h = 120; s.slot = slot
            if any(tw(q, BODY) > slot for L in s.L for q in L): s.fail = '直條下面的名稱放不下：拿掉 vertical=True 改成橫條'
        else:
            s.L = [wrap(q, BODY, w * .34) for q in s.labels]; s.left = max(tw(q, BODY) for L in s.L for q in L) + 8; s.bw = 14 if g == 1 else 11; s.min_h = n * max(g * (s.bw + 1) + (11 if g == 1 else 9), 11 * max(map(len, s.L)) + 5)
            s.right = s.room + (max(tw(q, BODY) for q in s.notes) + 8 if s.notes else 0) + (12 if s.target else 0); s.foot = 26 if s.xlabel else 14; s.top = 14 if s.refs else 2
    def draw(s, S, x, y, w, h):
        n = len(s.labels); V = list(s.data.items()); g = 1 if s.stacked else len(V)
        if s.vertical: p = lambda v: y + h - (v - s.lo) / (s.hi - s.lo) * h; slot = w / n
        else: p = lambda v: x + (v - s.lo) / (s.hi - s.lo) * w; slot = h / n
        for v, t in s.T:
            z = v == 0
            if s.vertical: S.path(f'M{x:.1f} {p(v):.1f}H{x+w:.1f}', AXIS if z else GRID, 1 if z else .8, cap='butt'); S.text(x - 5, p(v) + 3.2, t, BODY, MUTE, a='end')
            else: S.path(f'M{p(v):.1f} {y:.1f}V{y+h:.1f}', AXIS if z else GRID, 1 if z else .8, cap='butt')
        if not s.vertical:
            last = -1e9
            for v, t in s.T:
                W = tw(t, BODY)
                if p(v) - W / 2 > last + 5: S.text(p(v), y + h + 12, t, BODY, MUTE, a='middle'); last = p(v) + W / 2
        if s.xlabel: S.text(x + w, y + h + s.foot - 2, s.xlabel, BODY, MUTE, a='end')
        lab = []
        for i in range(n):
            c0 = (x if s.vertical else y) + slot * (i + .5); bw = min(34, slot * .62 / g) if s.vertical else s.bw; bw = min(bw, slot * .86 / g); up = dn = 0; f = s.focus and s.labels[i] in s.focus
            for j, q in enumerate(s.L[i]):
                if s.vertical: S.text(c0, y + h + 12 + 11 * j, q, BODY, INK, 700 if f else 400, 'middle')
                else: S.text(x + (p(0) - x if s.lo < 0 and False else 0) - 7, c0 + 3.2 + 11 * (j - (len(s.L[i]) - 1) / 2), q, BODY, INK, 700 if f else 400, 'end')
            for j, (name, vs) in enumerate(V):
                v = vs[i]; c = s.col(j, s.labels[i]); at = c0 - bw / 2 if g == 1 else c0 - g * (bw + 1) / 2 + j * (bw + 1)
                if v is None: (S.text(at + bw / 2, p(0) - 4, '無', BODY, MUTE, a='middle') if s.vertical else S.text(p(0) + 4, at + bw / 2 + 3.2, '無資料', BODY, MUTE)); continue
                a0 = (up if v >= 0 else dn) if s.stacked else 0; a1 = a0 + v
                if v >= 0: up = a1 if s.stacked else up
                else: dn = a1 if s.stacked else dn
                u0, u1 = sorted((p(a0), p(a1))); gap = .6 if s.stacked else 0
                R = (at, u0 + gap, bw, u1 - u0 - gap) if s.vertical else (u0 + gap, at, u1 - u0 - gap, bw); S.rect(*R, c, 0 if s.stacked else 2)
                if not s.stacked: S.rect(*((at, p(0) - (3 if v >= 0 else 0), bw, 3) if s.vertical else (p(0) - (0 if v >= 0 else 3), at, 3, bw)), c) if u1 - u0 > 4 else None
                S.ink += [(R[0] + R[2] * k / 6, R[1] + R[3] * m / 6, .5) for k in range(7) for m in range(7)]; t = num(v, s.d) + (' ×' if s.ok and ((s.ok[0] is not None and v < s.ok[0]) or (s.ok[1] is not None and v > s.ok[1])) else '')
                if s.stacked:
                    fits = (R[3] > 12 and tw(t, BODY) < R[2] + 6) if s.vertical else tw(t, BODY) + 5 < R[2]
                    if fits: S.text(R[0] + R[2] / 2, R[1] + R[3] / 2 + 3.2, t, BODY, on(c), 600, 'middle')
                    else: s.small = getattr(s, 'small', []) + [f'{s.labels[i]}／{name} {t}']
                    continue
                e = s.err[i] if s.err and j == 0 else None; tip = v
                if e is not None:
                    lo, hi = e if isinstance(e, tuple) else (v - e, v + e); m = at + bw / 2; tip = hi if v >= 0 else lo
                    S.path(f'M{m:.1f} {p(lo):.1f}V{p(hi):.1f}M{m-3:.1f} {p(lo):.1f}h6M{m-3:.1f} {p(hi):.1f}h6' if s.vertical else f'M{p(lo):.1f} {m:.1f}H{p(hi):.1f}M{p(lo):.1f} {m-3:.1f}v6M{p(hi):.1f} {m-3:.1f}v6', INK, 1.1)
                if s.target and j == 0 and s.target[i] is not None:
                    q = p(s.target[i]); S.path(f'M{at-3:.1f} {q:.1f}h{bw+6:.1f}' if s.vertical else f'M{q:.1f} {at-3:.1f}v{bw+6:.1f}', INK, 2.4, cap='butt')
                    if v <= s.target[i] and abs(p(tip) - q) < (12 if s.vertical else s.room + 4): tip = s.target[i]
                lab.append((v, tip, at + bw / 2, t, f))
            if s.stacked and len(V) > 1 and up > 0 and dn == 0:
                t = num(up, s.d); (S.text(c0, p(up) - 4, t, BODY, INK, 700, 'middle') if s.vertical else S.text(p(up) + 5, c0 + 3.2, t, BODY, INK, 700))
        for r in s.refs:
            q = p(r[0])
            if s.vertical: s.ref_y(S, x, w, q, r[0], r[1], None)
            else: S.path(f'M{q:.1f} {y-3:.1f}V{y+h:.1f}', INK, 1, '5 3', cap='butt'); W = tw(r[1], BODY); S.text(min(max(q, x + W / 2), x + w + s.right - W / 2), y - 6, r[1], BODY, INK, 500, 'middle')
        for v, tip, m, t, f in lab:
            pos = v >= 0; W = tw(t, BODY)
            if not s.vertical and not s.err and len(V) == 1:      # 門檻線會穿過數字時，把數字放進長條裡，或移到線的另一側
                a = p(tip) + 3; cut = [q for q in [p(r[0]) for r in s.refs] if a - 2 < q < a + W + 4]
                if pos and cut:
                    c = s.col(0, s.labels[[x[2] for x in lab].index(m)]); inside = p(v) - 5
                    if inside - W > p(0) + 4 and not any(inside - W - 2 < p(r[0]) < inside + 2 for r in s.refs): S.text(inside, m + 3.2, t, BODY, on(c), 700, 'end'); continue
                    S.text(max(cut) + 5, m + 3.2, t, BODY, BAD if '×' in t else INK, 700 if f else 500, halo=True); continue
            if s.vertical: S.text(m, p(tip) + (-4 if pos else 11), t, BODY, BAD if '×' in t else INK, 700 if f or not s.focus else 500, 'middle', True)
            else: S.text(p(tip) + (5 if pos else -5), m + 3.2, t, BODY, BAD if '×' in t else INK, 700 if f or not s.focus else 500, 'start' if pos else 'end', True)
        if s.notes:
            for i, t in enumerate(s.notes): S.text(x + w + s.room + 6 + (12 if s.target else 0), y + slot * (i + .5) + 3.2, t, BODY, MUTE)
        s.put_refs(S, (x, y - 8, x + w, y + h))
        if getattr(s, 'small', None): S.warn.append('太窄、沒有標數字的色塊（要寫進內文或表格）：' + '、'.join(s.small))


class dots(Panel):
    """點圖：前後或兩組比較（labels, {'改善前': […], '改善後': […]}），中間連線；只有一組時就是點加誤差線。軸不必從 0 開始，適合看小差距。
    err＝最後一組的 [± 或 (低, 高)…]，畫成色帶並寫出範圍；diff＝['+13'…] 加 diff_name；groups＝[('二年級', 2, '補一句話')…] 把列分組。"""
    def __init__(s, labels, data, title='', unit='', err=None, err_name='誤差範圍', refs=(), lim=None, xlabel='', diff=None, diff_name='差值', groups=None, focus=None):
        data = data if isinstance(data, dict) else {'': data}; s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.focus = [focus] if isinstance(focus, str) else focus; s.legend = [(n, ('#7f8b97' if len(data) == 2 and j == 0 else LINE[(j - (len(data) == 2)) % 4]) + 'o') for j, n in enumerate(data)] if len(data) > 1 else []
        for n, v in data.items(): assert len(v) == len(labels), f'「{n}」有 {len(v)} 個值，名稱有 {len(labels)} 個'
        if err: s.E = [e if isinstance(e, tuple) else (v - e, v + e) for e, v in zip(err, list(data.values())[-1])]; s.legend = s.legend + ([(err_name, '#c9d8ee')] if len(data) > 1 else [])
        if groups: assert sum(g[1] for g in groups) == len(labels), 'groups 的列數加起來要等於名稱數'
    def prep(s, w):
        V = [q for v in s.data.values() for q in v if q is not None]; A = V + ([k for e in s.E for k in e] if s.err else []) + [r[0] for r in s.refs]
        s.lo, s.hi, t = _span(A, False, s.lim); s.d = min(digits(V), 2)
        if not s.lim and (min(A) - s.lo) < (s.hi - s.lo) * .09 and s.lo != 0: s.lo -= t[1] - t[0]; t = [s.lo] + t
        if not s.lim and (s.hi - max(A)) < (s.hi - s.lo) * .09: s.hi += t[-1] - t[-2]; t = t + [s.hi]
        d = digits(t); s.T = [(v, num(v, d)) for v in t]; s.L = [wrap(q, BODY, w * .34) for q in s.labels]; s.left = max(tw(q, BODY) for L in s.L for q in L) + 12
        s.row = max(36 if s.err and len(s.data) > 1 else 25, 11 * max(map(len, s.L)) + 6); s.min_h = len(s.labels) * s.row + 17 * len(s.groups or []); s.foot = 26 if s.xlabel else 14; s.right = max(tw(q, BODY) for q in s.diff + [s.diff_name]) + 30 if s.diff else 24; s.top = 14 if s.refs or s.diff else 2
    def draw(s, S, x, y, w, h):
        p = lambda v: x + (v - s.lo) / (s.hi - s.lo) * w; V = list(s.data.values()); G = s.groups or []; row = (h - 17 * len(G)) / len(s.labels); two = len(V) > 1
        for v, t in s.T: S.path(f'M{p(v):.1f} {y:.1f}V{y+h:.1f}', GRID, .8, cap='butt')
        _xt(S, p, y + h + 12, s.T)
        for r in s.refs: S.path(f'M{p(r[0]):.1f} {y-3:.1f}V{y+h:.1f}', INK, 1, '5 3', cap='butt'); W = tw(r[1], BODY); S.text(min(max(p(r[0]), x + W / 2), x + w - W / 2), y - 6, r[1], BODY, INK, 500, 'middle')
        if s.xlabel: S.text(x + w, y + h + 24, s.xlabel, BODY, MUTE, a='end')
        if s.diff: S.text(x + w + 28, y - 6, s.diff_name, BODY, MUTE)
        at = y; first = {}; n = 0
        for g in G: first[n] = g; n += g[1]
        for i, L in enumerate(s.L):
            if i in first:
                g = first[i]; S.rect(x - s.left, at, w + s.left + s.right, 15, '#eef2f7'); S.text(x - s.left + 5, at + 11, g[0], BODY, INK, 700)
                if len(g) > 2: S.text(x - s.left + 14 + tw(g[0], BODY), at + 11, g[2], BODY, INK)
                at += 17
            m = at + row / 2; at += row; main = not s.focus or s.labels[i] in s.focus; C = LINE[0] if main else '#66727e'
            [S.text(x - 8, m + 3.2 + 11 * (j - (len(L) - 1) / 2), q, BODY, INK, 700 if s.focus and main else 400, 'end') for j, q in enumerate(L)]; S.path(f'M{x:.1f} {m:.1f}H{x+w:.1f}', GRID, .8); q = [v[i] for v in V]
            if s.err:
                lo, hi = s.E[i]
                if two: S.rect(p(lo), m - 6, p(hi) - p(lo), 12, '#c9d8ee' if main else '#dce1e6', 2); S.text((p(lo) + p(hi)) / 2, m + 15.5, f'{num(lo, s.d)}～{num(hi, s.d)}', BODY, MUTE, a='middle')
                else: S.path(f'M{p(lo):.1f} {m:.1f}H{p(hi):.1f}M{p(lo):.1f} {m-3.5:.1f}v7M{p(hi):.1f} {m-3.5:.1f}v7', C, 1.4)
            if len(q) == 2 and None not in q: S.path(f'M{p(q[0]):.1f} {m:.1f}H{p(q[1]):.1f}', '#7f8b97' if main else '#a9b3bc', 3)
            for j, v in enumerate(q):
                if v is None: continue
                last = j == len(q) - 1; S.mark(p(v), m, '#7f8b97' if len(q) == 2 and j == 0 else C if len(q) <= 2 else LINE[j % 4], j, 4.3); t = num(v, s.d)
                if s.err and not two: S.text(p(s.E[i][1]) + 5, m + 3.2, t, BODY, INK, 700, halo=True); continue
                if s.err and last: S.text(p(v), m - 8.5, t, BODY, INK, 700, 'middle', True); continue
                other = [k for g, k in enumerate(q) if g != j and k is not None]; side = 1 if not other or v > max(other) or (v == max(other) and j) else -1
                if len(q) > 2 and other and min(other) < v < max(other): S.text(p(v), m - 7, t, BODY, INK, 600, 'middle', True)
                else: S.text(p(v) + 8 * side, m + 3.2, t, BODY, INK, 700 if last else 500, 'start' if side > 0 else 'end', True)
            if s.diff: S.text(x + w + 28, m + 3.2, s.diff[i], BODY, INK if main else MUTE, 700)


class scatter(Panel):
    """散布圖。data＝{組名: [(x, y) 或 (x, y, '要標的名字')…]}；fit＝(斜率, 截距, '說明')；xrefs／refs 畫垂直／水平參考線。只替需要說明的點寫名字。"""
    def __init__(s, data, title='', unit='', xlabel='', fit=None, refs=(), xrefs=(), xlim=None, ylim=None, zero=False):
        data = data if isinstance(data, dict) else {'': data}; s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.later = []; s.legend = [(n, LINE[j % 4] + 'o') for j, n in enumerate(data)] if len(data) > 1 else []; s.foot = 26; s.min_h = 160
        if len(data) > 4: s.fail = '散布圖超過 4 組會分不清，合併成其他或拆成小圖'
    def prep(s, w):
        P = [p for v in s.data.values() for p in v]; s.lo, s.hi, t = _span([p[1] for p in P] + [r[0] for r in s.refs], s.zero, s.ylim); d = digits(t); s.T = [(v, num(v, d)) for v in t]; s.left = max(tw(t, BODY) for _, t in s.T) + 6
        s.a, s.b, t = _span([p[0] for p in P] + [r[0] for r in s.xrefs], s.zero, s.xlim, max(3, min(6, int(w / 50)))); d = digits(t); s.XT = [(v, num(v, d)) for v in t]; s.right = 10; s.top = 14 if s.xrefs else 4
    def draw(s, S, x, y, w, h):
        px = lambda v: x + (v - s.a) / (s.b - s.a) * w; py = lambda v: y + h - (v - s.lo) / (s.hi - s.lo) * h; box = (x, y - 2, x + w + 8, y + h)
        for v, t in s.T: S.path(f'M{x:.1f} {py(v):.1f}H{x+w:.1f}', AXIS if v == s.lo else GRID, .8, cap='butt'); S.text(x - 5, py(v) + 3.2, t, BODY, MUTE, a='end')
        for v, t in s.XT: S.path(f'M{px(v):.1f} {y+h:.1f}v3', AXIS, .8); S.text(px(v), y + h + 12, t, BODY, MUTE, a='middle')
        S.text(x + w, y + h + 24, s.xlabel, BODY, MUTE, a='end')
        for r in s.xrefs: S.path(f'M{px(r[0]):.1f} {y-3:.1f}V{y+h:.1f}', INK, 1, '5 3', cap='butt'); W = tw(r[1], BODY); S.text(min(max(px(r[0]), x + W / 2), x + w - W / 2), y - 6, r[1], BODY, INK, 500, 'middle')
        for r in s.refs: s.ref_y(S, x, w, py(r[0]), r[0], r[1], box)
        if s.fit:
            k, b, t = s.fit; X = [p[0] for v in s.data.values() for p in v]; q = [(px(u), py(k * u + b)) for u in (min(X), max(X))]; S.path(f'M{q[0][0]:.1f} {q[0][1]:.1f}L{q[1][0]:.1f} {q[1][1]:.1f}', MUTE, 1.3, '6 4', 'ink'); S.trace(q)
        for j, v in enumerate(s.data.values()): [S.mark(px(p[0]), py(p[1]), LINE[j % 4], j, 3.4) for p in v]
        for j, v in enumerate(s.data.values()): [S.place(px(p[0]), py(p[1]), p[2].split('\n'), box, gap=5) for p in v if len(p) > 2]
        if s.fit: S.place((q[0][0] * .25 + q[1][0] * .75), (q[0][1] * .25 + q[1][1] * .75), s.fit[2].split('\n'), box, c=MUTE, b=500, gap=8)
        s.put_refs(S, box)


class box(Panel):
    """分布比較。data＝{名稱: [原始樣本…]} 或 {名稱: (p5, q1, 中位, q3, p95)}；每列標中位數，樣本數自動寫在名稱下。"""
    def __init__(s, data, title='', unit='', refs=(), lim=None, xlabel='', focus=None):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.Q = {}; s.n = {}
        for k, v in data.items():
            if isinstance(v, tuple) and len(v) == 5: s.Q[k] = v
            else: q = sorted(v); s.n[k] = len(q); g = lambda p: q[int(p * (len(q) - 1))] + (q[min(int(p * (len(q) - 1)) + 1, len(q) - 1)] - q[int(p * (len(q) - 1))]) * (p * (len(q) - 1) % 1); s.Q[k] = tuple(map(g, (.05, .25, .5, .75, .95)))
        s.legend = [('中間 50%', '#b9cfee'), ('中位數', '|'), ('5%～95%', '-')]
        if any(n < 8 for n in s.n.values()): s.fail = '樣本少於 8 筆，箱形會誤導：直接用 scatter 或 dots 畫出每一筆'
    def prep(s, w):
        s.lo, s.hi, t = _span([v for q in s.Q.values() for v in q] + [r[0] for r in s.refs], False, s.lim); d = digits(t); s.T = [(v, num(v, d)) for v in t]; s.L = [wrap(k, BODY, w * .3) + ([f'n = {s.n[k]:,}'] if k in s.n else []) for k in s.Q]; s.left = max(tw(q, BODY) for L in s.L for q in L) + 10; s.min_h = len(s.Q) * max(38, 11 * max(map(len, s.L)) + 14); s.foot = 26 if s.xlabel else 14; s.right = 8; s.top = 14 if s.refs else 2
    def draw(s, S, x, y, w, h):
        p = lambda v: x + (v - s.lo) / (s.hi - s.lo) * w; slot = h / len(s.Q)
        for v, t in s.T: S.path(f'M{p(v):.1f} {y:.1f}V{y+h:.1f}', GRID, .8, cap='butt')
        _xt(S, p, y + h + 12, s.T)
        for r in s.refs: S.path(f'M{p(r[0]):.1f} {y-3:.1f}V{y+h:.1f}', INK, 1, '5 3', cap='butt'); W = tw(r[1], BODY); S.text(min(max(p(r[0]), x + W / 2), x + w - W / 2), y - 6, r[1], BODY, INK, 500, 'middle')
        if s.xlabel: S.text(x + w, y + h + 24, s.xlabel, BODY, MUTE, a='end')
        for i, (k, q) in enumerate(s.Q.items()):
            m = y + slot * (i + .5) + 5; L = s.L[i]; [S.text(x - 8, m - 1.8 + 11 * (j - (len(L) - 1) / 2), t, BODY, MUTE if t.startswith('n = ') else INK, 700 if s.focus == k and j == 0 else 400, 'end') for j, t in enumerate(L)]
            S.path(f'M{p(q[0]):.1f} {m:.1f}H{p(q[4]):.1f}M{p(q[0]):.1f} {m-4:.1f}v8M{p(q[4]):.1f} {m-4:.1f}v8', MUTE, 1.2); S.rect(p(q[1]), m - 7.5, p(q[3]) - p(q[1]), 15, '#b9cfee' if not s.focus or s.focus == k else '#d5dbe1', 2); S.path(f'M{p(q[2]):.1f} {m-9:.1f}v18', INK, 2.4, cap='butt'); S.text(p(q[2]), m - 11.5, num(q[2], 2 if abs(q[2]) < 10 else 1), BODY, INK, 700, 'middle', True)


class hist(Panel):
    """直方圖。samples 是原始樣本；bins 給組距邊界或組數；refs＝[(x, '門檻')]。"""
    def __init__(s, samples, bins=12, title='', unit='', xlabel='', refs=()):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.later = []
        if isinstance(bins, int): t = ticks(min(samples), max(samples), bins); s.B = t
        else: s.B = list(bins)
        s.C = [sum(a <= v < b or (b == s.B[-1] and v == b) for v in samples) for a, b in zip(s.B, s.B[1:])]; assert sum(s.C) == len(samples), '有樣本落在組距外'; s.foot = 26; s.min_h = 130
    def prep(s, w): s.lo, s.hi, t = _span(s.C, True, None); s.T = [(v, num(v)) for v in t if float(v).is_integer()]; s.left = max(tw(t, BODY) for _, t in s.T) + 6; s.right = 8; s.top = 14 if s.refs else 4
    def draw(s, S, x, y, w, h):
        px = lambda v: x + (v - s.B[0]) / (s.B[-1] - s.B[0]) * w; py = lambda v: y + h - v / s.hi * h
        for v, t in s.T: S.path(f'M{x:.1f} {py(v):.1f}H{x+w:.1f}', AXIS if v == 0 else GRID, .8, cap='butt'); S.text(x - 5, py(v) + 3.2, t, BODY, MUTE, a='end')
        for a, b, c in zip(s.B, s.B[1:], s.C): S.rect(px(a) + .5, py(c), px(b) - px(a) - 1, py(0) - py(c), LINE[0])
        d = digits(s.B); last = -1e9
        for v in s.B:
            t = num(v, d); W = tw(t, BODY)
            if px(v) - W / 2 > last + 5: S.text(px(v), y + h + 12, t, BODY, MUTE, a='middle'); last = px(v) + W / 2
        for r in s.refs: S.path(f'M{px(r[0]):.1f} {y-3:.1f}V{y+h:.1f}', INK, 1.2, '5 3', cap='butt'); W = tw(r[1], BODY); S.text(min(max(px(r[0]), x + W / 2), x + w - W / 2), y - 6, r[1], BODY, INK, 500, 'middle')
        S.text(x + w, y + h + 24, s.xlabel, BODY, MUTE, a='end')


class heat(Panel):
    """熱度表：兩個類別交叉，格子寫數值、顏色越深越大。values[列][欄]。"""
    def __init__(s, rows, cols, values, title='', unit='', xlabel=''):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); assert len(values) == len(rows) and all(len(r) == len(cols) for r in values)
    def prep(s, w): s.left = max(tw(q, BODY) for q in s.rows) + 8; s.min_h = 24 * len(s.rows); s.foot = 4 + (12 if s.xlabel else 0); s.top = 14; s.d = min(digits([v for r in s.values for v in r if v is not None]), 2)
    def draw(s, S, x, y, w, h):
        V = [v for r in s.values for v in r if v is not None]; lo, hi = min(V), max(V); cw, ch = w / len(s.cols), h / len(s.rows); mix = lambda t: '#' + ''.join(f'{round(a+(b-a)*t):02x}' for a, b in zip((235, 242, 251), (20, 66, 140)))
        for j, c in enumerate(s.cols): S.text(x + cw * (j + .5), y - 4, c, BODY, INK, a='middle')
        for i, r in enumerate(s.rows):
            S.text(x - 7, y + ch * (i + .5) + 3.2, r, BODY, INK, a='end')
            for j, v in enumerate(s.values[i]): c = '#f3f4f5' if v is None else mix((v - lo) / (hi - lo or 1)); S.rect(x + cw * j + .8, y + ch * i + .8, cw - 1.6, ch - 1.6, c, 2); S.text(x + cw * (j + .5), y + ch * (i + .5) + 3.2, '—' if v is None else num(v, s.d), BODY, MUTE if v is None else on(c), 600, 'middle')
        if s.xlabel: S.text(x + w, y + h + 13, s.xlabel, BODY, MUTE, a='end')


class radar(Panel):
    """雷達圖：一格 1～3 個對象、3～8 個指標，越外圈越好。對象更多時一個對象一格，各格用相同的 ranges。
    同尺度評分給 top；單位不同時給 ranges＝[(圓心的值, 外圈的值)…]，越低越好的指標把大的數放圓心。limits＝[門檻或 None…] 畫紅色短線，沒達到的點變紅圈。"""
    def __init__(s, axes, data, top=5, title='', unit='', ranges=None, limits=None, focus=True):
        s.__dict__.update({k: v for k, v in locals().items() if k not in ('s', 'top')}); s.max = top; s.legend = [(n, LINE[j % 4] + '~' + str(j)) for j, n in enumerate(data)] if len(data) > 1 else []; s.min_h = 215 if len(data) > 1 else 118; s.rg = ranges or [(0, top)] * len(axes)
        if not 1 <= len(data) <= 3: s.fail = f'一格雷達圖放 {len(data)} 個對象會疊在一起：改成一個對象一格，各格 ranges 相同'
        elif not 3 <= len(axes) <= 8: s.fail = f'{len(axes)} 個指標不適合雷達圖（3～8 個），改用 bar 或 table'
        s.N = {n: [(q - a) / (b - a) for q, (a, b) in zip(v, s.rg)] for n, v in data.items()}
        for n, v in data.items():
            assert len(v) == len(axes) == len(s.rg), f'「{n}」的數量和指標不同'
            if any(not -1e-9 <= q <= 1 + 1e-9 for q in s.N[n]): s.fail = f'「{n}」有數值超出 ranges 或滿分，調整範圍，讓全部數值落在裡面'
    def draw(s, S, x, y, w, h):
        n = len(s.axes); L = [a.split('\n') for a in s.axes]; mw = max(tw(t, BODY) for q in L for t in q); R = min((h - 30) / 2, (w - 2 * mw - 14) / 2); cx, cy = x + w / 2, y + h / 2 + (R * (1 - math.cos(math.pi / n)) / 2 if n % 2 else 0)
        P = lambda i, v: (cx + math.sin(2 * math.pi * i / n) * R * v, cy - math.cos(2 * math.pi * i / n) * R * v); poly = lambda v: 'M' + 'L'.join('%.1f %.1f' % P(i, q) for i, q in enumerate(v)) + 'Z'
        if R < 36: s.fail = '雷達圖太小，看不出形狀：每排最多 3 個，4 個排成兩排 [[圖, 圖], [圖, 圖], [表]]'
        T = [.25, .5, .75, 1] if s.ranges else [v / s.max for v in ticks(0, s.max, 4 if s.max != 5 else 5) if 0 < v <= s.max]
        for v in T: S.path(poly([v] * n), AXIS if v == 1 else GRID, .8)
        for i, q in enumerate(L):
            a, b = P(i, 1); S.path(f'M{cx:.1f} {cy:.1f}L{a:.1f} {b:.1f}', GRID, .8); u, v = P(i, 1 + 7 / R); an = 'middle' if abs(u - cx) < 6 else 'start' if u > cx else 'end'; base = v - 11 * (len(q) - 1) - 1 if v < cy - R * .9 else v + 8 if v > cy + R * .7 else v + 3 - 5.5 * (len(q) - 1)
            for j, t in enumerate(q): S.text(u, base + 11 * j, t, BODY, INK, 600 if j == 0 else 400, an)
        lim = [None if v is None else (v - a) / (b - a) for v, (a, b) in zip(s.limits or [None] * n, s.rg)]
        for j, (k, v) in enumerate(s.N.items()):
            c = LINE[j % 4] if s.focus else '#66727e'; S.add(f'<path d="{poly(v)}" fill="{c}" fill-opacity="{.16 if j == 0 else .05}"/>'); S.path(poly(v), c, 2.1 if len(s.N) > 1 else 1.7, DASH[j % 4])
            for i, q in enumerate(v):
                if lim[i] is None or q >= lim[i] - 1e-9: S.mark(*P(i, q), c, j, 2.8)
        for i, v in enumerate(lim):
            if v is None: continue
            a, b = P(i, v); t = 2 * math.pi * i / n; S.path(f'M{a-math.cos(t)*7:.1f} {b-math.sin(t)*7:.1f}L{a+math.cos(t)*7:.1f} {b+math.sin(t)*7:.1f}', BAD, 2.2, cap='butt')
            for q in s.N.values():
                if q[i] < v - 1e-9: a, b = P(i, q[i]); S.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.6" fill="#fff" stroke="{BAD}" stroke-width="1.8"/>')
        if not s.ranges:
            for v in (T[-1], T[len(T) // 2 - 1 if len(T) > 2 else 0]): a, b = P(0, v); S.text(a + 4, b + 3, num(v * s.max), BODY, MUTE, halo=True, keep=False)


class table(Panel):
    """數值表，放在圖下面給讀者核對。cols＝欄名（含單位），rows＝[[第一欄名稱, 值…]…]；bad＝{(列, 欄)} 標紅 ×，從 0 數、含第一欄；focus＝要強調的列名。"""
    def __init__(s, cols, rows, title='', unit='', bad=(), focus=None): s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.focus = [focus] if isinstance(focus, str) else focus or []; s.foot = 2; assert all(len(r) == len(cols) for r in rows), '每一列的欄數要和 cols 相同'
    def prep(s, w):
        s.C = [[r[0]] + [num(v) if not isinstance(v, str) else v for v in r[1:]] for r in s.rows]
        for j in range(1, len(s.cols)):
            v = [r[j] for r in s.rows]
            if all(isinstance(q, (int, float)) for q in v): d = digits(v); [r.__setitem__(j, num(q, d)) for r, q in zip(s.C, v)]
        W = [max(tw(r[j], BODY) + 12 for r in s.C + [s.cols]) + 8 for j in range(len(s.cols))]; s.W = [q * w / sum(W) for q in W]; s.min_h = 17 * (len(s.rows) + 1)
        if sum(W) > w * 1.06: s.fail = '表格太寬：縮短欄名，或拿掉不影響結論的欄'
    def draw(s, S, x, y, w, h):
        r = h / (len(s.rows) + 1); X = [x + sum(s.W[:j]) for j in range(len(s.cols))]
        for i, row in enumerate([s.cols] + s.C):
            b = y + r * i; f = i and s.rows[i - 1][0] in s.focus
            if f: S.rect(x, b, w, r, '#e9f0fa')
            S.path(f'M{x:.1f} {b+r:.1f}H{x+w:.1f}', AXIS if i == 0 else GRID, 1 if i == 0 else .8, cap='butt')
            for j, t in enumerate(row):
                k = i and (i - 1, j) in s.bad; t += ' ×' if k else ''
                S.text(X[j] + (5 if j == 0 else s.W[j] / 2), b + r / 2 + 3.2, t, BODY, BAD if k else INK, 700 if i == 0 or f or k or j == 0 else 400, 'start' if j == 0 else 'middle')


def _xt(S, p, y, T):
    """橫軸刻度：太擠就等距省略，保留規律。"""
    need = max(tw(t, BODY) for _, t in T) + 7; k = next(k for k in range(1, len(T) + 1) if k * abs(p(T[1][0]) - p(T[0][0])) >= need or k == len(T))
    for v, t in T[::k]: S.text(p(v), y, t, BODY, MUTE, a='middle')


def _legend(S, items, x, y, w):
    u = x; row = 0
    for n, c in items:
        t = 9 if '~' in c else 0; W = tw(n, BODY) + 26 + t
        if u + W > x + w and u > x: u = x; row += 1
        v = y + 13 * row
        if c == '|': S.path(f'M{u+6:.1f} {v-8:.1f}v10', INK, 2.4, cap='butt')
        elif c == '-': S.path(f'M{u:.1f} {v-3:.1f}h13', MUTE, 1.2)
        elif '~' in c: q, k = c.split('~'); S.path(f'M{u+1:.1f} {v-3:.1f}h20', q, 2, DASH[int(k)]); S.mark(u + 11, v - 3, q, int(k), 2.6)
        elif c.endswith('o'): S.mark(u + 6, v - 3, c[:-1], [i[0] for i in items].index(n), 3.6)
        else: S.rect(u, v - 8, 11, 9, c, 2)
        S.text(u + 16 + t, v, n, BODY, INK); u += W
    return row + 1


def chrome():
    for c in (os.environ.get('CHROME'), shutil.which('google-chrome'), shutil.which('chrome'), shutil.which('chromium'), shutil.which('msedge'), r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'):
        if c and Path(c).exists(): return c
    sys.exit('找不到 Chrome 或 Edge，請用環境變數 CHROME 指定路徑')

PROBE = r'''<script>
const s=document.querySelector('svg'),V=s.viewBox.baseVal,k=s.getBoundingClientRect().width/V.width,O=s.getBoundingClientRect(),bad=[];
const T=[...s.querySelectorAll('text')].map(t=>{const b=t.getBoundingClientRect(),z=+t.getAttribute('font-size');const m=(b.height/k-z*1.0)/2;return{t:t.textContent,l:(b.left-O.left)/k,r:(b.right-O.left)/k,u:(b.top-O.top)/k+m,d:(b.bottom-O.top)/k-m,z}});
T.forEach((a,i)=>{if(a.l<-.5||a.r>V.width+.5||a.u<-1||a.d>V.height+1)bad.push('超出畫布：「'+a.t+'」');
 for(const b of T.slice(i+1)){const w=Math.min(a.r,b.r)-Math.max(a.l,b.l),h=Math.min(a.d,b.d)-Math.max(a.u,b.u);if(w>.8&&h>1.2)bad.push('兩段字重疊：「'+a.t+'」和「'+b.t+'」')}});
s.querySelectorAll('path.ink').forEach(p=>{const L=p.getTotalLength(),hit={};for(let i=0;i<=L;i+=1.5){const q=p.getPointAtLength(i);T.forEach(a=>{if(q.x>a.l+1&&q.x<a.r-1&&q.y>a.u+1.5&&q.y<a.d-1.5)hit[a.t]=(hit[a.t]||0)+1})}for(const t in hit)if(hit[t]>3)bad.push('字壓在線上：「'+t+'」')});
document.body.innerHTML='<pre id=out>'+JSON.stringify([...new Set(bad)]).replace(/</g,'&lt;')+'</pre>'</script>'''


def figure(out, panels, title='', sub='', source='', kind='', w=510, h=None, ratio=None, cols=None, scale=1, alt=''):
    """排好面板並輸出 out.svg、out.png、out_check.png（彩色與灰階並排）。回傳 True 代表通過。
    title 寫結論；sub 寫範圍與條件；kind 從 KINDS 選；source 寫出處、樣本數、期間。ratio＝(3, 2) 控制同一排面板的寬度比；cols 是每排幾個；面板也可以寫成 [[圖, 圖, 圖], [表]]，一個內層串列就是一排。"""
    sys.stdout.reconfigure(encoding='utf-8'); panels = list(panels) if isinstance(panels, (list, tuple)) else [panels]; nest = isinstance(panels[0], (list, tuple)); out = Path(out); W = w / scale; S = Scene(W, scale); y = 2.0; M = 2
    if title:
        for t in wrap(title, TITLE, W - 4): y += TITLE * 1.3; S.text(M, y - 2, t, TITLE, INK, 700)
    if sub:
        for t in wrap(sub, BODY, W - 4): y += 12.5; S.text(M, y, t, BODY, MUTE)
    if title or sub: y += 9
    cols = cols or (max(map(len, panels)) if nest else len(panels) if len(panels) <= 2 else 2 if len(panels) == 4 else 3)
    rows = [list(r) if isinstance(r, (list, tuple)) else [r] for r in panels] if nest else [panels[i:i + cols] for i in range(0, len(panels), cols)]; panels = [p for r in rows for p in r]; full = cols; gap = 24; auto = h is None
    for R in rows:
        cols = len(R) if nest else full
        rt = ratio if ratio and len(ratio) == len(R) else [1] * cols; tot = sum(rt[:cols]); WW = [(W - 4 - gap * (cols - 1)) * r / tot for r in rt][:len(R)]
        for p, pw in zip(R, WW): p.prep(pw)
        head = max((13 if p.title else 0) + (12 if p.unit else 0) for p in R)
        def rows_of(p, pw):
            u = n = 0
            for a, _ in p.legend: q = tw(a, BODY) + 26; n, u = (n + 1, q) if u + q > pw and u else (n, u + q)
            return n + 1 if p.legend else 0
        leg = max(rows_of(p, pw) for p, pw in zip(R, WW)); top = max(p.top for p in R); foot = max(p.foot for p in R)
        ph = max([p.min_h for p in R] + [0 if all(isinstance(p, (bar, dots, box, heat, table, radar)) and not getattr(p, 'vertical', False) for p in R) else 150 if len(R) > 1 else 190])
        if not auto: ph = max(60, (h / scale - y - 26) / len(rows) - head - leg * 13 - top - foot - 14)
        x = M
        for p, pw in zip(R, WW):
            q = y
            if p.title: q += 11; S.text(x, q, p.title, HEAD, INK, 700)
            if p.unit: q += 12; S.text(x, q, p.unit, BODY, MUTE)
            if p.legend: _legend(S, p.legend, x, y + head + 12, pw)
            p.draw(S, x + p.left, y + head + leg * 13 + (4 if head or leg else 0) + top, pw - p.left - p.right, ph)
            if getattr(p, 'fail', ''): S.bad.append(p.fail)
            x += pw + gap
        y += head + leg * 13 + 4 + top + ph + foot + 14
    y -= 6
    if kind not in KINDS: S.bad.append('kind 要從這裡選，讀者才知道數字怎麼來：' + '、'.join(KINDS))
    if not source: S.bad.append('缺 source：寫出處、樣本數或次數、期間；真的不知道就寫「出處未知」')
    for t in wrap(f'資料性質：{kind}。{source}', BODY, W - 4): y += 11.5; S.text(M, y, t, BODY, MUTE)
    H = y + 5; body = ''.join(S.o); label = escape(alt or '。'.join(x for x in (title, sub) if x) or panels[0].title)
    if BODY * scale < 9: S.bad.append(f'印出來只有 {BODY*scale:.1f}pt，低於 9pt：scale 至少 1')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*scale:.1f}pt" height="{H*scale:.1f}pt" viewBox="0 0 {W:.1f} {H:.1f}" role="img" font-family="{FONT}"><title>{label}</title><rect width="100%" height="100%" fill="#fff"/>{body}</svg>'
    out.parent.mkdir(parents=True, exist_ok=True); f = out.with_suffix('.svg'); f.write_text(svg, encoding='utf-8')
    fine = check(f)
    [print('  提醒：' + t) for t in S.warn]; own = list(dict.fromkeys(S.bad))
    if own: print('FAIL\n' + '\n'.join('  - ' + t for t in own))
    return bool(fine and not own)


def check(svg):
    """匯出 PNG 與 _check.png，並量測重疊、超出、壓線。Chrome 起不來（例如在沙盒裡）時只留 SVG，回傳 None。"""
    f = Path(svg); t = f.read_text(encoding='utf-8'); W, H = (float(re.search(rf'<svg[^>]*? {k}="([\d.]+)pt"', t)[1]) for k in ('width', 'height')); small = min(map(float, re.findall(r'font-size="([\d.]+)"', t)), default=0) * W / float(re.search(r'viewBox="0 0 ([\d.]+)', t)[1])
    px, py = math.ceil(W * 4 / 3), math.ceil(H * 4 / 3); d = f.resolve().parent / f'.chart-{os.getpid()}'; d.mkdir(exist_ok=True); png = f.with_suffix('.png').resolve(); png.unlink(missing_ok=True)
    print(f'{f.name}：{W:.0f}×{H:.0f} pt，最小字 {small:.1f} pt')
    try:
        C = [chrome(), '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={d}/u']
        def shot(name, html, a, b, z, *x): g = d / name; g.write_text('<meta charset="utf-8"><style>*{margin:0}svg,img{display:block}</style><body>' + html, encoding='utf-8'); return subprocess.run([*C, f'--window-size={a},{b}', f'--force-device-scale-factor={z}', *x, g.as_uri()], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120).stdout
        m = re.search(r'<pre id="out">(.*?)</pre>', shot('p.html', t + PROBE, px + 40, py + 40, 1, '--dump-dom'), re.S)
        if m: shot('a.html', t, px, py, 3, f'--screenshot={png}')
        if not m or not png.exists(): print(f'只有 SVG，還沒檢查：這裡無法啟動 Chrome。請在沙盒外執行 python {Path(__file__).name} {f.name}，會匯出 PNG 並列出重疊與超出'); return None
        im = 'data:image/png;base64,' + base64.b64encode(png.read_bytes()).decode()
        shot('b.html', f'<div style="display:flex;gap:16px"><img src="{im}" width="{px}"><img src="{im}" width="{px}" style="filter:grayscale(1)"></div>', px * 2 + 16, py, 1.5, f'--screenshot={png.with_name(f.stem + "_check.png")}')
    finally: shutil.rmtree(d, ignore_errors=True)
    bad = json.loads(m[1].replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')); print('FAIL\n' + '\n'.join('  - ' + q for q in bad) if bad else '版面通過（還要打開 _check.png 看一遍）'); return not bad


span, xaxis = _span, _xt      # 自訂面板用


if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); sys.exit(0 if all([check(a) for a in sys.argv[1:]]) else 1)
