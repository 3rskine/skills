# 引擎參數

```python
import sys; sys.path.insert(0, '<技能資料夾>/scripts')
from chart import *
figure('圖/溶氧', 面板或[面板, 面板]或[[圖, 圖, 圖], [表]], title='結論句', sub='對象與範圍', kind='實測', source='出處、樣本數、期間、限制。')
```

`figure()` 其他參數：`w=510` 印出寬度（pt）、`h` 指定高度、`cols` 每排幾個面板、`ratio=(3, 2)` 同一排的寬度比、`scale` 整張放大、`alt` 替代文字。輸出 `.svg`、`.png`、`_check.png`，通過回傳 True。

每個面板都有 `title`（多面板時寫這一格在比什麼）和 `unit`（量的名稱與單位，寫在圖的左上角）。

| 面板 | 必填 | 常用參數 |
|---|---|---|
| `line(x, {名稱: [y…]})` | x 是數字、`'2026-03-02'`、`'2026-03'` 或類別文字 | `ok=(下限, 上限, '規定範圍')` 任一邊可給 None、`right='名稱', right_unit='…'` 右軸、`labels=True/False` 每點數值（預設點少時自動）、`focus`、`refs=[(y, '平均 50')]`、`spans=[(x0, x1, '停電')]`、`marks=[(x, 名稱, '第一行\n第二行', 'NE')]`、`band={名稱: (下限, 上限)}`、`ylim`、`zero=True`、`log`、`xlog`、`step`、`dots`、`xticks`、`xlabel`、`values=False` 不寫線尾數值 |
| `bar(名稱, [值…] 或 {組: [值…]})` | 橫條；`vertical=True` 直條 | `ok=(下限, 上限)` 不合格標紅 ×、`focus`、`sort`、`refs=[(值, '目標 80')]`、`target=[…]` 加 `target_name`、`err=[±… 或 (低, 高)]`、`stacked`、`notes=[每列右側補充]`、`lim`、`xlabel` |
| `dots(名稱, {'前': […], '後': […]})` | 一組也可以，配 `err` | `diff=['+13', …], diff_name='進步（分）'`、`err=[(低, 高)…], err_name='期末的 95% 信賴區間'`（最後一組的）、`groups=[('二年級', 2, '補一句話'), …]` 照列的順序分組、`refs`、`lim`、`focus`、`xlabel` |
| `scatter({組: [(x, y), (x, y, '名字')]})` | `xlabel` | `refs`、`xrefs`、`fit=(斜率, 截距, '說明')`、`xlim`、`ylim`、`zero` |
| `box({名稱: [樣本…]})` | 也收 `(p5, q1, 中位, q3, p95)` | `refs`、`lim`、`focus`、`xlabel` |
| `hist([樣本…], bins=12)` | `bins` 也可以給邊界 | `refs`、`xlabel` |
| `heat(列, 欄, [[值…]…])` | 沒有資料給 `None` | `xlabel` |
| `radar(指標, {對象: [分數…]}, top=5)` | 指標可寫 `'容量\n(分)'` | 單位不同時 `ranges=[(圓心的值, 外圈的值)…]`，越低越好的把大的數放圓心，直接給原始數值；`limits=[門檻或 None…]`；`focus=False` 變灰 |
| `table(欄名, [[列名, 值…]…])` | 欄名含單位 | `bad={(列, 欄)…}` 標紅 ×，從 0 數、列名那欄算 0；`focus='列名'` |

`marks` 的第二項也可以直接給 y 值。文字會自己找空位；位置不好就加方向 `N NE E SE S SW W NW`。

## 自訂面板

`prep(w)` 先算好留白和高度，`draw(S, x, y, w, h)` 在扣掉留白後的座標框裡畫。下面是瀑布圖的完整例子：

```python
class waterfall(Panel):
    def __init__(s, start, steps, end, title='', unit=''):      # steps=[(名稱, 有號變動)…]，start、end=(名稱, 值)
        assert abs(start[1] + sum(v for _, v in steps) - end[1]) < 1e-6, '起點加上各項變動，不等於終點'
        s.start, s.steps, s.end, s.title, s.unit = start, steps, end, title, unit
        s.legend = [('增加', LINE[0]), ('減少', LINE[1])]         # (名稱, 色碼)；色碼後加 'o' 畫圓點
    def prep(s, w):
        run = [s.start[1]]
        for _, v in s.steps: run.append(run[-1] + v)
        s.lo, s.hi, s.T = span(run + [s.end[1]], True, None)     # True＝包含 0；回傳下限、上限、刻度
        s.rows = [(s.start[0], 0, s.start[1], INK)] + [(n, a, a + v, LINE[0] if v > 0 else LINE[1]) for (n, v), a in zip(s.steps, run)] + [(s.end[0], 0, s.end[1], INK)]
        s.left = max(tw(r[0], BODY) for r in s.rows) + 10; s.right = 40; s.min_h = 24 * len(s.rows)      # foot、top 也可以設
    def draw(s, S, x, y, w, h):
        p = lambda v: x + (v - s.lo) / (s.hi - s.lo) * w; row = h / len(s.rows)
        for v in s.T: S.path(f'M{p(v):.1f} {y:.1f}V{y+h:.1f}', AXIS if v == 0 else GRID, .8)
        xaxis(S, p, y + h + 12, [(v, num(v)) for v in s.T])       # 橫軸刻度，太擠會自動省略
        for i, (n, a, b, c) in enumerate(s.rows):
            m = y + row * (i + .5); total = i in (0, len(s.rows) - 1)
            S.rect(p(min(a, b)), m - 7, abs(p(b) - p(a)), 14, c)
            S.text(x - 8, m + 3.2, n, BODY, INK, 700 if total else 400, 'end')
            S.text(p(max(a, b)) + 5, m + 3.2, num(b) if total else ('+' if b > a else '') + num(b - a), BODY, INK, 700)
            if i < len(s.rows) - 1: S.path(f'M{p(b):.1f} {m+7:.1f}v{row-14:.1f}', MUTE, .7)
```

| 工具 | 用途 |
|---|---|
| `S.text(x, y, 字, 字級, 色, 粗細, 'start'/'middle'/'end', 白邊)` | y 是字的底線，垂直置中加 3.2；字級用 `BODY` |
| `S.path(d, 色, 粗細, 虛線, cls)`、`S.rect(x, y, 寬, 高, 色, 圓角)`、`S.mark(x, y, 色, 形狀 0～3, 半徑)` | 要檢查有沒有壓到字的線，加 `cls='ink'` |
| `S.trace([(x, y)…])` 之後 `S.place(x, y, ['第一行', '第二行'], (左, 上, 右, 下))` | 先登記線的位置，標註再自動找空位 |
| `tw(字, 字級)`、`wrap(字, 字級, 寬)`、`num(值, 小數位)`、`on(底色)` | 量字寬、折行、數字格式、色塊上的字色 |
| `INK MUTE AXIS GRID REST`、`LINE`、`FILL`、`DASH`、`BAD GOOD OKBG HOLE` | 內建顏色與線型；自訂圖也要靠深淺、形狀或線型區分，不只靠顏色 |

日期先用 `datetime.date.fromisoformat(d).toordinal()` 換成數字，再算位置。

## FAIL 怎麼修

| 訊息 | 處理 |
|---|---|
| 兩段字重疊、字壓在線上 | 縮短 `marks` 的文字、換方向、加大 `h`；仍擠就少標一個 |
| 超出畫布 | 縮短名稱或 `diff`、`notes`；把 `\n` 放在語意斷點 |
| 有幾個點太擠，沒有標數值（提醒） | 加大 `h`，或改 `labels=False` 並在下面放 `table` |
| 線太多 | 用 `focus` 指定主角，或每條線一個面板並用相同的 `ylim` |
| 長條的軸不含 0 | 拿掉 `lim`；要看小差距改用 `dots` |
| 直條名稱放不下 | 改橫條 |
| 樣本太少 | 改 `dots` 或 `scatter` 畫出每一筆 |
| 色塊太窄沒標數字（提醒） | 把那幾個數字寫進內文，或合併成「其他」 |

## 多面板

- 比同一個量的面板用相同的 `ylim` 或 `lim`，高低才能互相比較。
- 圖下面放 `table` 時用巢狀寫法 `[[圖], [table(…)]]`，內層一個串列就是一排。
- 左邊放結論，右邊放原因或細節；`ratio` 給重要的那格寬一點。
- 每格的名稱寫成「這一格在比什麼」，總結論只寫在 `title`。

## 從舊圖描點

先找原始數據或公式；有公式就重算，`kind='公式計算'`。都沒有才描點：

1. 用兩個 x 刻度、兩個 y 刻度的像素位置換算比例。
2. 在轉折處多取幾點，平緩處少取。
3. 用圖上已經標出數值的點反算誤差，寫進 `source`，例如「由舊圖描點，誤差約 0.2 ms」。
4. 舊圖標的精確數字照抄，不用描出來的值取代。
