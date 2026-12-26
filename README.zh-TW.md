[English](README.md) · [繁體中文](README.zh-TW.md)

# 架構圖、Word 報告與 PowerPoint 簡報

**Agent 請先讀 [AGENTS.md](AGENTS.md)**：怎麼判斷要抓哪幾套技能、更新前要做的盲測與紀錄，以及如何對規則提出質疑。

把技術流程、書面報告和現場簡報做成可查證、可編輯的成品。每一套都能獨立安裝。幾套一起使用時，以同一份來源為準，按各媒介的閱讀方式重新編排。

| 你要交付的東西 | 使用哪一套 | 可以直接看什麼 |
|---|---|---|
| 架構圖、流程圖、技術文件插圖 | [icon-flowchart](visuals/icon-flowchart/README.zh-TW.md) | [復線補傳](visuals/icon-flowchart/examples/coast/README.zh-TW.md) · [圖書預約兩版](visuals/icon-flowchart/examples/library.zh-TW.md) · [檢索回路](visuals/icon-flowchart/examples/retrieval.png) |
| 折線、長條、散布、分布、雷達等數據圖 | [data-chart](visuals/data-chart/SKILL.md) | [各種圖的示範](visuals/data-chart/examples/preview.png) · [演進與未通過的候選版](visuals/data-chart/evolution/README.md) |
| 草稿重整、技術報告、Word 和 PDF | [word-report](documents/word-report/README.zh-TW.md) | [初稿與成稿](documents/word-report/examples/coast/README.zh-TW.md) · [可編輯 DOCX](documents/word-report/examples/coast/coast.docx) · [PDF](documents/word-report/examples/coast/coast.pdf) |
| 雜誌感的 PDF、作業成果、說明手冊 | [word-design](documents/word-design/SKILL.md) | [演進與未通過的嘗試](documents/word-design/evolution/README.md) |
| 繁體中文潤稿，讓沒參與過程的人也看得懂 | [humanizer](writing/humanizer/SKILL.md) | [改寫案例](writing/humanizer/evolution/README.md) |
| 短講、提案、研究說明與多路徑簡報 | [ppt-storytelling-pro](presentations/ppt-storytelling-pro/README.zh-TW.md) | [一分鐘前後對照](presentations/ppt-storytelling-pro/examples/seats/README.zh-TW.md) · [四頁可編輯 PPTX](presentations/ppt-storytelling-pro/examples/coast/coast.pptx) · [多路徑導覽](presentations/ppt-storytelling-pro/examples/product-proposal/README.zh-TW.md) |

每個技能只安裝一次。可用繁中或英文下指令，也可另外指定交付語言。要求雙語時，保留同一組證據、數值及單位，逐版驗證。

[同題盲評與限制](TRIALS.zh-TW.md) · [跨技能驗證](VERIFY.zh-TW.md)

[六套中英簡報原檔](presentations/ppt-storytelling-pro/README.zh-TW.md) · [數線教學](presentations/ppt-storytelling-pro/examples/lesson/README.zh-TW.md) · [互動提案](presentations/ppt-storytelling-pro/examples/product-proposal/README.zh-TW.md)

## 1.3　讓兩種語言回答同一個問題

- [報告](documents/word-report/references/proof-workflow.zh-TW.md)會列出可回查的圖表引用，提示哪些句子可能把不同量指到同一張圖。16 個[公開標竿](documents/word-report/assets/studies/index.json)隨套件分發，有獨立的來源與摘要。
- [簡報](presentations/ppt-storytelling-pro/references/checks.zh-TW.md)分開驗算門檻、母體和未定結果，並提醒目標線是否穿入分類色塊。
- [圖解](visuals/icon-flowchart/references/advanced.zh-TW.md)比對箭頭起訖、資料版本和條件。畫面可重排，責任與觸發邊界仍需一致。

可用[安裝驗證工具](tools/verify_install.py)把全新安裝與指定 GitHub 版本逐檔比對。[重跑方式](VERIFY.zh-TW.md)包含檔案驗證和目視檢查的分工。

## 同一批資料，三種讀法

虛構的三站觀測網在結算時收到全部 360 筆讀值，其中 300 筆在兩分鐘內送達。這一組例子專門展示如何保留同一個分母，改變讀者查找資料的方式。

**架構圖要能沿線追蹤。** 讀者要找斷線時資料存在哪裡、復線後從哪裡去重。條件放在箭頭旁，統計圖另做。

![直接上傳和本機暫存都經接收服務去重，再寫進資料庫](visuals/icon-flowchart/examples/coast/flow.png)

**報告要能重算。** 用第一頁核對站別數值及全網門檻，第二頁追補傳流程與含截止點的判定。保留可編輯表格、同版 PDF、初版與視覺修改紀錄。

![兩頁 Word 報告，含達標比較、原生表格、傳送路徑和截止時間示例](documents/word-report/examples/coast/preview.png)

**簡報要能跟著主講者做決定。** 開場說明逾時規模，接著用一筆讀值解釋時限，最後決定先查哪裡、如何複測。

![四張原生投影片，說明收齊與準時的差別、單筆時間、調查順序及差 24 筆的門檻](presentations/ppt-storytelling-pro/examples/coast/preview.png)

各案例附設計來源、修改前後、採用理由、限制和複查方法。這些示範使用合成情境，沒有量測真人理解率或承諾特定模型每次都能產出相同品質。

## 安裝

[繁中指南：架構圖](visuals/icon-flowchart/guide.zh-TW.md) · [報告](documents/word-report/guide.zh-TW.md) · [簡報](presentations/ppt-storytelling-pro/guide.zh-TW.md)

複製要用的完整目錄到 Codex 的 `~/.codex/skills/` 或 Claude Code 的 `~/.claude/skills/`。有舊版時先將舊目錄備份到技能資料夾外。原先名為 `icon` 的圖解技能已統一為 `icon-flowchart`。更新後重開工作階段。

```bash
git clone https://github.com/3rskine/skills
mkdir -p ~/.codex/skills
cp -r skills/visuals/icon-flowchart ~/.codex/skills/
cp -r skills/visuals/data-chart ~/.codex/skills/
cp -r skills/documents/word-report ~/.codex/skills/
cp -r skills/presentations/ppt-storytelling-pro ~/.codex/skills/
cp -r skills/documents/word-design ~/.codex/skills/
cp -r skills/writing/humanizer ~/.codex/skills/
```

用 `$icon-flowchart`、`$word-report` 或 `$ppt-storytelling-pro` 指定工作。套件、字型和執行指令見各自的 README。[跨技能驗證步驟](VERIFY.zh-TW.md)包含重製與目視驗收。

## 授權

本倉庫原創內容採 [MIT](LICENSE)。Tabler 圖示隨附[原始授權](visuals/icon-flowchart/assets/tabler/LICENSE)。外部網站、參考圖與商標各依原權利條款，使用前請核對。
