---
name: ppt-storytelling-pro
description: Plan, create, audit and improve editable PowerPoint presentations, evidence-based stories, short briefings, teaching decks, speaker notes and interactive Zoom routes. Also plan talks without slides, such as live demos, notebook walkthroughs, speeches and Q&A. 規劃、製作、修改、重建及驗收 PPTX 簡報、提案、課程、研究說明、講稿及互動導覽；也處理不做簡報的演講、現場示範、Notebook 或產品 demo、口頭報告與答辯。
metadata:
  version: '1.0.0'
  methodology: Logic-First Presentation (LFP)
---
# PPT Storytelling Pro · 簡報敘事與製作

**Choose the entry first. 先選入口。**

| 要交付什麼 · Deliverable | 讀什麼 · Read |
|---|---|
| 只有講法：演講、現場示範、口頭報告、答辯 · Talk only | [中文](playbooks/talk.zh-TW.md) or [English](playbooks/talk.md)。做完就交付，以下的簡報流程不適用 · Then deliver. The slide workflow below does not apply |
| 簡報檔，或修改、稽核簡報 · Slides | 先讀一份完整指南，照以下流程 · One complete guide, then the workflow below |

For maintenance, follow [AGENTS.md](AGENTS.md): the official version stays 1.0.0. For real historical errors and corrections, consult the [downloadable evolution archive](examples/evolution/decks/README.md).

[English guide](guide.md) · [繁體中文指南](guide.zh-TW.md)

先決定這頁要讓人看懂什麼，再分配顏色與空間。封面、轉場和樞紐看[實拍雙入口範例](examples/photo-hubs/README.zh-TW.md)。

Choose the first thing the audience must understand. Assign color and space accordingly. See the [photo cover, chapter tabs and two working hubs](examples/photo-hubs/README.md).

For photo backgrounds, run [photo calibration](references/photo-calibration.md) on actual exports before selection. Save the jobs and results. Report unavailable values explicitly. 使用情境照片時，選版前必須按[背景量化校準](references/photo-calibration.zh-TW.md)實測匯出圖，保留設定和報告，無法量測的項目明列未知。

For contextual backgrounds, run [visual hierarchy acceptance](guide.md#visual-hierarchy-acceptance) before delivery. 情境背景交付前必做[視覺主次驗收](guide.zh-TW.md#視覺主次驗收)。

Follow the requested delivery language, otherwise match the user. For bilingual work preserve facts, decision, objects and routes. Reshape lines and rehearse each language independently. Use the relevant layers for story-only, review and local edits.

For fixed-count targets, [check the denominator](references/checks.md) with Briefing.set_cohort. Show actual and goal on separate, aligned scales. Never run a goal tick through a categorical stack. State what can still change and keep timing tied to the source. When studying Pinterest or other design references, follow the style study in the guide. Save selection notes and test an original adaptation at slide scale before adopting it.

1. For a real deck, open a [rendered example](examples/seats/revision.en.png), establish what the audience must decide and save **one v5 plan per edition** before building. Use the guide's six playbooks. A short decision opening should show the result, comparator, gap and next step when available.
2. Bind evidence to the actual visible mark or group. Cover the headline. Can the reader recover the claim, denominator and limit? Redraw weak originals. Compare the hardest frame with a rendered alternative at equal size.
3. Verify the plan, PPTX and actual exported PDF. Inspect every frame, notes and route. Verify runtime and human timing separately. State limitations.

依指定語言交付，未指定就跟隨使用者。雙語稿保留相同事實、判斷、物件與路徑，分開調整換行和排練。只要大綱、稽核或局部修改就採用相關層次。

固定母體的比例目標先用 Briefing.set_cohort [核對分母](references/checks.zh-TW.md)。現況與目標各用一列同尺度比較，禁止把門檻線穿過分類堆疊。指出還有哪些結果可改變，行動時間依原題設定。參考 Pinterest 或任何設計網站時，必做指南中的風格研究。留下選圖筆記、原創試作與等寬比較，確認有效才納入版型。

1. 製作完整簡報時先開[實際範例](examples/seats/revision.png)，確認聽眾要判斷什麼。依六層手冊先存**每語言一份 v5 計畫**。短講開場在資料允許時同時呈現結果、基準、缺口和行動。
2. 證據綁定實際圖形或群組。遮住標題後還能從畫面讀出結論、分母和限制嗎？不合格的舊圖也要重畫。最難一頁用實際渲染的替代稿等寬並排。
3. 核對計畫、PPTX 和真正匯出的 PDF。逐頁查看實際畫面、講詞與路徑，另驗播放和真人時間，說明未驗範圍。

    python scripts/validate_plan.py plan.json
    python scripts/audit_pptx.py deck.pptx --plan plan.json
    python scripts/proof_deck.py plan.json deck.pptx deck.pdf fresh-proof

[Scope of checks](references/checks.md) · [查核範圍](references/checks.zh-TW.md)

[Evolution Showcase: documented failure → correction → rule](examples/evolution/README.md) · [演進案例：失敗、修正及規則](examples/evolution/README.zh-TW.md)。Use the cases to diagnose failures at the originating layer; never impose their exact slide structures.
