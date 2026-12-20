[English](README.md) · [繁體中文](README.zh-TW.md)

# Icon Flowchart

可獨立使用的資料流與技術架構圖工具。九組可重製範例及一份初稿，均有繁中與英文 JSON、SVG 及 PNG、66 個專業圖示、三種版型。從[選圖入口](guide.zh-TW.md)挑一張，修改同名 JSON。圖示內嵌於 SVG，文字可編輯。下圖為虛構資料。

![從應收清單與首收紀錄，得到同一批讀值的準時率與收齊率](examples/coast/metrics.png)

[為什麼要把條件寫在箭頭上？](examples/coast/README.zh-TW.md) · [平行核對與退回](examples/community.zh-TW.md) · [深色檢索架構](examples/retrieval.png) · [直式兩分支修訂](examples/library.zh-TW.md) · [複雜拓樸與圖庫](references/advanced.zh-TW.md)

## 安裝和重製

複製整個 `icon-flowchart` 到 `~/.codex/skills/` 或 `~/.claude/skills/`。重開工作階段，以 `$icon-flowchart` 或 `/icon-flowchart` 啟用。若曾安裝舊版 `icon`，先將舊資料夾備份到技能目錄外，以免兩份重複觸發。

    python -m pip install resvg-py pymupdf
    python scripts/render.py examples/coast/flow.json example.svg --compare examples/coast/flow.png --width 760
    python scripts/test_render.py

只產生 SVG 時可省略第三方套件和 `--compare`。只要 SVG 及 PNG 時使用 `--png`。繁中請安裝 Microsoft JhengHei 或 Noto Sans CJK TC。程式只估計字寬，完成後要看實圖。比較圖以指定寬度等比呈現兩張圖，不能判定事實或好壞。

隨附 [Tabler Icons v3.34.1](https://github.com/tabler/tabler-icons/tree/v3.34.1/icons/outline) 的 66 個輪廓圖示。Copyright (c) 2020-2024 Paweł Kuna，MIT。散布含這些圖示的作品時附 [原授權](assets/tabler/LICENSE)。其餘範例皆為原創示意。
