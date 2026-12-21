[English](presentation-plan.md) · [繁體中文](presentation-plan.zh-TW.md)

# Presentation Plan v5 共用計畫

單頁 Zoom 的 anchors 可指定 slide_target 直達同章內的證據頁。省略時採章節首頁。整節 Zoom 必須從首頁開始並涵蓋完整章節。

單一路徑、每頁一個狀態和一組證據的短講，可用 [Briefing](../scripts/briefing.py) 直接產生 v5。參考[三筆實例](../examples/seats/author.py)。每筆要有標題以外的原文證據、PPTX 裡真實的物件名稱、來源、限制、講稿和複測。示例要在投影片上標明。沒有根據的依賴留空。複雜需求直接使用完整格式。

[起始檔](../templates/presentation-plan.zh-TW.json)是可驗證的短課程。[教學案例](../examples/lesson/plan.zh-TW.json)與[分層決策](../examples/product-proposal/plan.zh-TW.json)示範不同路徑。範例內容、ID 和時間一律改為本案資料。計畫說明預計怎麼做，實檔要另驗。驗證器使用 Python 3.10 以上標準函式庫。

| 欄位 | 用途與規則 |
|---|---|
| `version` | 整數 5。舊格式已停用 |
| `brief` | 受眾、目的、範圍、要記住的事、策略與可觀察驗收 |
| `concepts`、`known_concepts` | 概念 ID 和初始已知子集。每條路徑都要查定義與使用順序 |
| `contract` | `required_claims`、`required_evidence`、`opening_claims`、`closing_claims` 適用所有完整路徑。教學開場要求可空，決策開場先說必要授權及理由 |
| `claims` | 唯一 `id`、`statement`、`boundary`、`evidence` ID，可用 `parent` 建論證樹 |
| `evidence` | 唯一 `id`、`kind`（observed、design、illustration、estimate、reflection、unknown）、`source`、`scope`、`boundary`。補原值、位置和假設。相同範圍須確實可比 |
| `mechanism` | `nodes` 記 id、type、definition、evidence。`edges` 記 id、from、to、type、meaning、condition、evidence。空圖要有 `not_applicable` 理由 |
| `visual_vocabulary`、`instances` | 詞彙為 id、node、meaning、visual、role，實例為 id、semantic、page、shape（實檔名稱）。刻意不放答案可設 `absent: true`。相同語意可有多個實例 |
| `threads`、`segments` | 主線 ID，段落 id、thread、question、answer、test，可加 `revises`、`revision` 和比喻。概念段落可跨頁 |
| `chapters` | id、pages（連續實體頁 ID）、entry（首張）、entry_claims、question。必須在實際拜訪的畫面滿足入口主張 |
| `pages` | 按實體順序，含 id、chapter、role（required、optional、hub、close、reference）、title、clicks、visible_tokens、note_tokens。建成後記實際 `slide_id`。字面錨點仍須查可見性 |
| `frames` | 全域唯一 id、page、segment、click（0 起）、phase（show、predict、reveal、transfer、recap）、focus、say、delta。`claims` 和 `evidence` 限本狀態實際傳達的內容。構造示例使用 `example_label`。`comparisons` 可記 evidence、direct、attribution、changes |
| `frames` 續 | `events` 依序定義和使用概念。另有 `visible_instances`、`required_clues`、`withheld_instances`、`bindings`（instance、semantic）、可選 `operations`（action、instance，操作為 introduce、keep、move、transform、exit、reappear）、`withheld_text` 禁止洩露的字句、`opens`、`resolves`、`closes_threads`。缺席和隱藏須分開測 |
| `hubs` | 選填 id、page、family、mode_label、zoom（slide、section、summary、link）、anchors（chapter、coverage_label）與 `visible_cues`。同類入口共用位置順序，不同深度呈現不同範圍與線索 |
| `navigation` | 唯一 id、from、to、kind、label。kind 可為 link、slide_zoom、section_zoom、summary_zoom。原生 Zoom 另列有序 `coverage` 和 `return_to`。節範圍符合實體章節，涵蓋頁要有明確返回連結。掃描器無法辨認的摘要 Zoom 另行手測 |
| `routes` | id、kind（complete、followup、recovery）、limit_seconds、reserve_seconds、required_claims、required_evidence、可選 required_pages、initial_concepts。非完整路徑註明 purpose。完整路徑還須符合共用要求並收束所有主線 |
| `visits` | 路徑內各次到訪有全域唯一 id、page、有序 frames、seconds（講述、操作、停頓各算一次）、say、cue、action、target（下一頁或 null）。zoom、link、abort 引用導覽連線 ID。動作可為 next、zoom、link、return、abort、stop。回訪要填 return_reason。只有真能保留狀態時才接續。設計中的 abort 模擬跳出，仍要另驗。speech_seconds 只供估算。最後一次必須 stop |

全部陣列共用一份 JSON。到訪重用畫面 ID。回到同頁時講詞可以不同，外部手冊記實際增量，實體頁備忘保留完整解說。計畫宣告的覆蓋範圍要用實際畫面、台詞、條件和理解測試核實。

## 單一路徑及多路徑

直線只需 next 和 stop，無須選單或額外連線。短講可回訪入口或只看部分狀態，依實際到訪檢查概念順序、覆蓋及待答主線。深入版在相同入口補指定證據和主張。章內追問可用 followup 並註明已知概念及目的。提前離開用真實退出連結配 abort，再測原生堆疊。不能測就記下從安全入口手動重啟的方法。

    python scripts/presenter_playbook.py PLAN.json --deck DECK.pptx --lang zh-TW --out 講者手冊.md
    python scripts/validate_plan.py PLAN.json
    python scripts/audit_pptx.py DECK.pptx --plan PLAN.json

`--lang` 只控制表頭。講詞取自該語言的計畫。提供 `--deck` 會核對來源並讀實際投影片 ID。`--out` 須指定新檔。實檔另查備忘、物件、字面線索、點擊、頁 ID、Zoom 目標及連結。人工檢查見[查核指引](checks.zh-TW.md)。
