# Icon

獨立的架構圖 Skill。從 JSON 直接產生內嵌圖示的 SVG，可另輸出兩倍 PNG。無需 Word、PowerPoint 或圖庫帳號。

![備援分流](examples/branch.png)

把整個 icon 目錄放入 ~/.codex/skills 或 ~/.claude/skills。在 Codex 使用 $icon，在支援技能斜線名稱的環境使用 /icon。重新開啟工作階段後測試。

    python scripts/render.py examples/review.json demo.svg
    python -m pip install resvg-py
    python scripts/render.py examples/branch.json demo-branch.svg --png

使用繁中時須安裝 Microsoft JhengHei 或 Noto Sans CJK TC。自動排版適合相鄰欄的單向邊與單一底部回路。複雜拓樸依 [進階規格](references/advanced.md) 處理。短字寬度採估算，需目視複驗。SVG 有可編輯文字，PNG 適合跨機分享。

隨附 [Tabler Icons v3.34.1](https://github.com/tabler/tabler-icons/tree/v3.34.1/icons/outline) 的 62 個輪廓圖示，取自 @tabler/icons 3.34.1。Copyright (c) 2020-2024 Paweł Kuna，MIT。散布含這些圖示的成品時附 [原授權](assets/tabler/LICENSE)。範例為示意流程。
