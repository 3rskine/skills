[English](casebook.md) · [繁體中文](casebook.zh-TW.md)

# 簡報修訂案例集

以下九張圖為重新繪製的教學示意，圖中數值與標籤均為虛構。人工督導代表所記錄的最終狀態，無法推斷各筆修改由誰完成。可對照[匿名資料索引](archive-index.zh-TW.md)及[規則紀錄](rule-trace.json)。

## E01　抽象輸入規格 → 可觀察的行為例子，接上編碼器


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G21](decks/G21.pptx) (p. 8) → Later / 後續 [G22](decks/G22.pptx) (p. 8). (human-supervised comparison.)


![抽象輸入規格 → 可觀察的行為例子，接上編碼器](visuals/01-function.png)

先理解功能，才引入術語。 遮住尺寸後，請聽眾指出哪個行為成為輸入，以及編碼器保留了什麼。

依據　G21 p8 → G22 p8; A01 pp2–3 · [E01](casebook.md#e01--meaning-before-technical-dimensions)

## E02　輸入、模型、表示、標籤混雜 → 逐層分清


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G10](decks/G10.pptx) (p. 7) → Later / 後續 [G11](decks/G11.pptx) (p. 7), [G22](decks/G22.pptx) (p. 8–9). (documented agent QA and final snapshot.)


![輸入、模型、表示、標籤混雜 → 逐層分清](visuals/02-mechanism.png)

機制圖與論證樹、證據樹分開。 逐一指出模型、模型產出和監督標籤。若同一色塊代表兩種角色，拆開重畫。

依據　G10 p7 → G11 p7; G22 pp8–9; A02 · [E02](casebook.md#e02--separate-model-output-and-label)

## E03　同時變動太多 → 穩定身分、只改條件


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G21](decks/G21.pptx) (p. 10) → Later / 後續 [G22](decks/G22.pptx) (p. 10). (human-supervised comparison.)


![同時變動太多 → 穩定身分、只改條件](visuals/03-invariant.png)

物件語意不變，避免暗示數值相等。 疊看前後兩圖。固定物件位置和識別色，標明唯一改動的條件，查有無暗示兩個值相等。

依據　G21 p10 → G22 p10; A01 pp2–3 · [E03](casebook.md#e03--change-one-condition-not-the-whole-scene)

## E04　每頁強制改標題 → 同一問題、多個理解狀態


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G05](decks/G05.pptx) (p. 5–9) → Later / 後續 [G22](decks/G22.pptx) (p. 11–14, 22–24). (comparative baseline; inferred principle, not same-slide edit.)


![每頁強制改標題 → 同一問題、多個理解狀態](visuals/04-sequence.png)

只有真正新增判斷才保留畫面。 每一幕都寫出觀眾此刻多知道的事。若沒有新增判斷，合併該幕。

依據　G22 pp11–14,22–24; A01 pp1,3–4 · [E04](casebook.md#e04--a-sequence-may-share-one-title)

## E05　標題提前說出驗證方式 → 先問、停頓、揭曉


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G21](decks/G21.pptx) (p. 19) → Later / 後續 [G22](decks/G22.pptx) (p. 19). (human-supervised comparison.)


![標題提前說出驗證方式 → 先問、停頓、揭曉](visuals/05-reveal.png)

檢查標題、備忘、色彩、縮圖等洩題。 停在提問前，連同標題、顏色、縮圖和提前說出的講稿一起檢查。能猜出指定答案就延後揭示。

依據　G21 p19 → G22 p19; A01 pp2–3; A03 · [E05](casebook.md#e05--do-not-reveal-a-requested-prediction)

## E06　查詢資料似乎進入調整 → 參考與推論分離


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G10](decks/G10.pptx) (p. 9) → Later / 後續 [G11](decks/G11.pptx) (p. 9), [G22](decks/G22.pptx) (p. 13–14). (documented agent QA.)


![查詢資料似乎進入調整 → 參考與推論分離](visuals/06-boundary.png)

每條箭頭都應符合真實資料權限與角色。 從未知查詢逆向沿線追蹤。確認它不會回流到只允許已知資料的調整環節。

依據　G10 p9 → G11 p9; A02 · [E06](casebook.md#e06--keep-known-reference-and-unknown-query-separate)

## E07　示意參數、不同驗證集與組合結果混看 → 比較邊界分開


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G10](decks/G10.pptx) (p. 12–15) → Later / 後續 [G11](decks/G11.pptx) (p. 12–15), [G13](decks/G13.pptx) (p. 12–16), [G22](decks/G22.pptx) (p. 18–25). (QA and comparative structure; not an isolated causal edit.)


![示意參數、不同驗證集與組合結果混看 → 比較邊界分開](visuals/07-evidence.png)

不拿組合增益歸因單一改動。 逐項核對比較群體、基準及同時改動的因素。若一次改兩項，只能聲稱組合結果。

依據　G11 pp12–15; G13 pp12–16; G22 pp18–25; A02,A04 · [E07](casebook.md#e07--an-evaluation-counterexample-is-not-a-causal-result)

## E08　返回選單卻不收斂理解 → 回來補上已取得的判斷


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G06](decks/G06.pptx) (p. 2–8) → Later / 後續 [G07](decks/G07.pptx) (p. 3), [G11](decks/G11.pptx) (p. 3, 6, 8, 11), [G22](decks/G22.pptx) (p. 4–7). (documented navigation iteration.)


![返回選單卻不收斂理解 → 回來補上已取得的判斷](visuals/08-route.png)

到訪與畫面不同；未看過的證據仍是預告。 逐條試走分支並返回。說出已取得的判斷，確認跳過的證據仍標為待看。

依據　G06 → G07 p3 → G11 pp3,6,8,11 → G22 pp4–7; A02,A05 · [E08](casebook.md#e08--a-hub-returns-understanding-not-only-position)

## E09　短講需要額外翻頁才能比較 → 章節入口自足


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [P01](decks/P01.pptx) (p. 1–13) → Later / 後續 [P02](decks/P02.pptx) (p. 1–10), [P03](decks/P03.pptx) (p. 1–10). (documented product feedback; anonymized fictional adaptation.)


![短講需要額外翻頁才能比較 → 章節入口自足](visuals/08-route.png)

30 秒、2 分、5 分各自達成最低契約。 分別試講 30 秒、2 分及 5 分。關閉選讀頁後，最短路線也能完成必要比較。

依據　P01 pp1–7 → P02 pp1–9 → P03; current Fieldwork example; A03 · [E09](casebook.md#e09--a-short-route-must-be-independently-complete)

## E10　改善箭頭早於端點 → 先揭示依據，再揭示結果及限制


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G10](decks/G10.pptx) (p. 15) → Later / 後續 [G11](decks/G11.pptx) (p. 15), [G22](decks/G22.pptx) (p. 22–25). (documented agent QA and final structure.)


![改善箭頭早於端點 → 先揭示依據，再揭示結果及限制](visuals/07-evidence.png)

依真正可見狀態協調講詞與動作。 逐次點擊核對講稿。兩個端點都出現後才能講變化量，再交代限制。

依據　G10 p15 → G11 p15; G22 pp22–25; A01,A02 · [E10](casebook.md#e10--reveal-the-evidence-before-the-conclusion)

## E11　頁碼錯、講詞過時 → 局部修復及另列問題


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G22](decks/G22.pptx) (full deck), [L08](decks/L08.pptx) (p. 2) → Later / 後續 [G23](decks/G23.pptx) (full deck), [L09](decks/L09.pptx) (p. 2). (historical numbering repair plus separately deliberate fixture.)


![頁碼錯、講詞過時 → 局部修復及另列問題](visuals/09-local.png)

凍結範圍，重新驗證受影響的關係。 只改指定項目，逐一核對實體頁碼、跳轉目標和講稿指稱，範圍外問題另列。

依據　G22 → G23; A01 pp3,5–6; L08,L09 · [E11](casebook.md#e11--narrow-edits-must-preserve-the-story)

## E12　固定頁數或強制 Zoom → 適配線性、分層及教學


**Download the complete native snapshots / 完整 PPTX：** Earlier / 初稿 [G12](decks/G12.pptx) (full deck) → Later / 後續 [G13](decks/G13.pptx) (full deck), [G22](decks/G22.pptx) (full deck). (alternative briefs, not wrong/right or direct lineage.)


![固定頁數或強制 Zoom → 適配線性、分層及教學](visuals/08-route.png)

由聽眾、任務與時間決定策略。 同一素材分別試排短講、分層問答與教學。說明哪個聽眾需求支撐每次跳轉。

依據　G12 → G13 → G22 (branches, not proven direct ancestry); A04,A06; P01–P03 · [E12](casebook.md#e12--same-material-different-audience-priorities)
