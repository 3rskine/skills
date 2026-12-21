[English](README.md) · [繁體中文](README.zh-TW.md)

# Evolution Showcase｜從真實的失敗到 Skill 規則

[中文案例](casebook.zh-TW.md) · [中文索引](archive-index.zh-TW.md) · [英文完整案例](casebook.md) · [匿名來源盤點](archive-index.md) · [機器可讀規則追溯](rule-trace.json)

**[Download the 15 full anonymized PPTX files / 下載 15 份完整匿名 PPTX](decks/README.md)** · [Machine-readable deck / case index](deck-index.json). All 12 cases link to physical slide numbers in native historical snapshots. The schematics below remain a quick visual index, not substitutes for the full files.

這次回顧的中心不是美化，而是讓原本不熟悉圍棋棋手辨識的聽眾，能正確說出機制、證據的意義與限制。私有來源包含 102 份頂層檔案，連同封裝成員及重複檔共 898 筆，去重後 541 份不同內容；其中 41 份不同 PPTX、595 張實體頁。全部 PPTX 完成結構、文字、備忘與靜態渲染，關鍵前後對照另作目視檢查；並非宣稱所有頁面逐頁完成獨立人工視覺驗收。

以下圖是根據已記錄修正自行重繪的匿名示意，**不是原始投影片**。未公開原始比賽資料、人物、真實數字或第三方素材。原始檔案分支不能一律視為連續提交，各次修正作者亦不一定可辨。

## 12 組案例

| 案例 | 初稿問題 → 修正 | 正式規則 |
|---|---|---|
| [E01](casebook.md#e01--meaning-before-technical-dimensions) | 抽象輸入規格 → 可觀察的行為例子，接上編碼器 | 先理解功能，才引入術語。 |
| [E02](casebook.md#e02--separate-model-output-and-label) | 輸入、模型、表示、標籤混雜 → 逐層分清 | 機制圖與論證樹、證據樹分開。 |
| [E03](casebook.md#e03--change-one-condition-not-the-whole-scene) | 同時變動太多 → 穩定身分、只改條件 | 物件語意不變，避免暗示數值相等。 |
| [E04](casebook.md#e04--a-sequence-may-share-one-title) | 每頁強制改標題 → 同一問題、多個理解狀態 | 只有真正新增判斷才保留畫面。 |
| [E05](casebook.md#e05--do-not-reveal-a-requested-prediction) | 標題提前說出驗證方式 → 先問、停頓、揭曉 | 檢查標題、備忘、色彩、縮圖等洩題。 |
| [E06](casebook.md#e06--keep-known-reference-and-unknown-query-separate) | 查詢資料似乎進入調整 → 參考與推論分離 | 每條箭頭都應符合真實資料權限與角色。 |
| [E07](casebook.md#e07--an-evaluation-counterexample-is-not-a-causal-result) | 示意參數、不同驗證集與組合結果混看 → 比較邊界分開 | 不拿組合增益歸因單一改動。 |
| [E08](casebook.md#e08--a-hub-returns-understanding-not-only-position) | 返回選單卻不收斂理解 → 回來補上已取得的判斷 | 到訪與畫面不同；未看過的證據仍是預告。 |
| [E09](casebook.md#e09--a-short-route-must-be-independently-complete) | 短講需要額外翻頁才能比較 → 章節入口自足 | 30 秒、2 分、5 分各自達成最低契約。 |
| [E10](casebook.md#e10--reveal-the-evidence-before-the-conclusion) | 改善箭頭早於端點 → 先揭示依據，再揭示結果及限制 | 依真正可見狀態協調講詞與動作。 |
| [E11](casebook.md#e11--narrow-edits-must-preserve-the-story) | 頁碼錯、講詞過時 → 局部修復及另列問題 | 凍結範圍，重新驗證受影響的關係。 |
| [E12](casebook.md#e12--same-material-different-audience-priorities) | 固定頁數或強制 Zoom → 適配線性、分層及教學 | 由聽眾、任務與時間決定策略。 |

![功能先於抽象規格](visuals/01-function.png)

![固定身分與改變條件](visuals/03-invariant.png)

![一個理解目標，多個狀態](visuals/04-sequence.png)

![同一決策，不同深度](visuals/08-route.png)

## 看演進，而不是看版號

- G01–G06：早期依技術模組排列，逐漸導入受眾主線。
- G07–G11：以互動樞紐、資料流、逐步解說及 QA 改善。
- G12–G20：不同時間、不同受眾的替代分支。
- G21–G23：人工監修定稿前後的實質比較及局部頁碼修復。
- G24–G25、L01–L13、P01–P03：後續修整、教學及產品提案方法移轉。

這是匿名歷史案例的整理，不是 Skill 版本升級記錄。每一案例的來源角色、頁碼、根因、規則位置及測試方式在[完整案例書](casebook.md)。配套結構驗證及回歸測試檢查規則追溯、來源代號及新圖雜湊；人類理解成效、真實講述耗時與桌面動畫或 Zoom 播放仍須獨立驗證。
