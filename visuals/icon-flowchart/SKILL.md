---
name: icon-flowchart
description: Design, redraw or review standalone architecture diagrams, data flows, decision paths, recovery and metric diagrams for websites, READMEs, papers, Word or slides. Produce editable SVG and PNG. Statistical charts belong to data-chart. 製作或重畫獨立架構圖、流程圖、系統拓樸、分支、回復與雙指標圖解；折線、長條、散布等統計圖交給 data-chart。使用者說 icon、/icon 或 icon-flowchart 時適用。
metadata:
  version: '1.4.2'
---
# Icon Flowchart · 架構圖與流程圖

**Open the guide before drawing. Use one edition. 先讀一份完整指南再製圖。**

[English guide](guide.md) · [繁體中文指南](guide.zh-TW.md)

先讓人看出分支和先後。圖示用來辨認角色，縮小後仍要能沿箭頭走完例外路徑。

Prioritize branches and sequence. Use icons to identify actors. Readers must be able to trace the exception at reduced size.

Follow the requested output language, otherwise match the user. Read the chosen guide and open its closest **rendered image** and source JSON before drafting. For bilingual output keep one graph with two sets of labels. Preserve every direction, actor, number, unit and condition. Reflow and inspect each export separately.

Use only this installation's examples and supplied references. **Freeze who sends each data object.** If several recipients need the same unchanged object and the source gives no relay, draw logical branches from its authoritative producer. Avoid implying an extra hop. For a custom SVG mark the actual nodes and arrows and run [route checks](references/advanced.md), even for a single language.

**Keep time visible.** First split the alternatives. Inside a branch with successive actions, connect the earlier state directly to the later state with a labeled arrow. Keep them inside the responsible actor or a separate state strip. Three independent arrows to one receiver cannot express a two-step recovery. Read the [ordered path check](references/advanced.md) and require the chain with --order.

1. Trace an actual input, the normal path, each exception and any return. If the exact case is bundled, disclose reuse and recheck each edge.
2. Check an authorized professional icon library first. Generate a missing asset with an image tool if necessary. Never fabricate pictograms with drawing code.
3. Render the editable SVG, PNG and equal-width comparison. Open the pair, hide color and check arrows and labels at the intended size. Keep a valid original on a tie or loss. Check spacing and technical terms in context. Repair or redraw failed figures and retest. Report any missing verification. Keep standalone requests standalone.

依指定語言交付，未指定就跟隨使用者。先開指南中最相近的**實圖**和 JSON。中英文共用相同結構，逐條核對角色、方向、數字、單位和條件，各自排版與驗收。

設計標竿只用本安裝包和使用者提供的參考。**先固定每種資料由誰送出。** 同一份未變更資料有多個收件者，且原題未指定轉送者時，從該資料的權威產生者分接，表示邏輯關係，避免暗示額外中繼。自訂 SVG 要在實際節點及箭頭上標記並執行[路徑檢查](references/advanced.zh-TW.md)，單一語言也適用。

**讓人能順著箭頭讀出先後。** 先畫互斥分支。同一分支若有連續動作，在同一角色內或獨立的狀態列中，直接用有觸發條件的箭頭連接前後狀態。把兩步回復畫成多條平行輸入會丟掉順序。依[有序路徑檢查](references/advanced.zh-TW.md)使用 --order 驗證。

1. 用一筆輸入走過正常、失敗、回復與退回。題目已收進範例時，說明沿用範圍並重查每條線。
2. 先上專業圖庫查找並確認授權。缺合適素材才用生圖工具，禁止用程式拼圖示。
3. 產出 SVG、PNG 與等寬對照，實際打開，以交付尺寸和去色情境檢查。合格舊圖勝出或平手就保留。實際嵌入後驗留白與專業名詞，未達標則修補或重畫再驗。說明未驗部分。只要一張圖時直接交圖。

For audits preserve the source. 只要求稽核時保留原件。 [Examples](README.md) · [範例](README.zh-TW.md)
