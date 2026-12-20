[English](proof-workflow.md) · [繁體中文](proof-workflow.zh-TW.md)

# 把每頁與每張圖的驗收接在一起

全面修訂先從原件匯出 PDF。不要等完成時才回想哪些舊圖有問題。命令均從本技能目錄執行，使用本機私有的新工作夾。PDF 會含原文、圖像或簽名，請勿把工作夾當成交付物公開。

## 第一次開原稿

    python -m pip install pymupdf python-docx
    python scripts/report_proof.py before original.pdf evidence --docx original.docx --lang zh-TW

## 先核對主張，再決定圖號

原件和交件都帶 --docx。每次查看該階段 references.json。它會列出段落、題注與引用，也會報出重複、失效欄位和可能指錯的量。按段落找到原句，拆出各個判斷，指出成稿圖內的軸、圖例、格位或線路，再從圖反查引用。在雙語稿共用「對象、量、單位、限制、證據」清單，依各版實際圖序編號，核對全文與題注，包含表格、摘要與附錄。未提供的連結等欄位不捏造，按範本保留或另列待補。

若一句同時描述成本與工期，分開指向核價表與時程圖。改稿、翻譯或重排後重查所有指向。CHECK_QUANTITY 只表示另一題注提到該量。看圖確認，改正錯引或讓正確題注說清楚該量，勿機械替換。無法判定就明列待複查，不能刪除有效依據來通過。PDF 上還要親自複查原位，尤其是多圖連引、字母編號、欄位及圖中文字。

這會建立每頁 PNG、內嵌點陣圖候選、原檔與畫面指紋、pages.csv 及 figures.csv。重新開啟前述 PNG 逐張看，含純文字和附表。圖表、原生形狀、群組、畫布、連結物件、掃描影像、組合圖、表格內多圖與頁尾裝飾可能被漏算或重算。**由原件獨立清點**，缺圖要另列結果。請按可見含義調整清單。

- pages.csv 的 question 寫讀者問題，flow 和 data 各填可核對的關係與數值。沒有關聯的類型，寫明為何不適用。result 寫可查到的答案或具體障礙，包含缺圖、需要跨段找的數字及補圖決定。
- figures.csv 在看完原稿後填 ref、decision、reason。01 多角色、02 多路融合、03 數值輸出、04 比較與門檻、05 實驗差異、06 累計構成、07 時序。原稿採 redraw、keep、adjust、omit、protect 或 exclude，成稿採 redrawn、kept、adjusted、new、protected 或 exclude。保護照片、簽名或不可改附件要有依據。裝飾和切片可用 exclude 並說明。保護或排除的項目仍需在整頁驗證。勿以排除代替不合格。
- 新增的向量圖解與組合圖，從實際 PDF 裁出完整範圍另存 PNG，以原有表頭追加列，分配唯一 id，image 用相對工作夾的路徑。整張圖被切片時說明對應關係。不得刪掉程式清點的候選列。
- 在欄位填入前先看[視覺規格](visual-quality-checklist.zh-TW.md)。若裝置與品牌辨識不清、條件或門檻遺失，要填 redraw 並實際重繪。不要只改檔名、說法或圖示顏色。保留原始觀察與受保護原件。

## 對照並修訂

    python scripts/report_proof.py pairs evidence

逐張開啟 pairs/ 下的並排圖。原稿與標竿同寬，檢查小圖細節、文字、路徑、指標。將兩個看得見的判據及查找結果填入 **figures.csv** 的 review。第一次產圖時 review 必須留空。不要先填通過再反推理由。必要時修正 decision。開始成稿前，把指出的缺失變成可重看的具體任務。

### 舊圖能否留下

逐張遮住正文，保留圖題、圖例與同頁必需註解。在 figures.csv 的 **probe** 寫一個會改變讀者判斷的提問。優先測例外、門檻、基準或近似外形的辨識。**finding** 填 visible 或 missing，**review** 要指出答案的位置和視覺線索。若有多個必要條件，任何一項缺失就記 missing。這也適用成稿。舊清冊缺欄時，在表頭及各列右側加上 probe、finding 兩欄並補查。

| 圖的任務 | 太容易的問題 | 可否證的查找任務 |
|---|---|---|
| 驗收比較 | 看得到幾個數值？ | 遮住正文，讀者能否從同一尺度指出哪一段不足、差幾個單位？缺基準記 missing |
| 備援架構 | 畫了備援路徑嗎？ | 主路修復後，沿哪條線、滿足什麼條件才切回？設備在去色後仍可辨識嗎？ |
| 狀態分布 | 看得見不同顏色嗎？ | 不靠顏色，未結案會不會被讀成已逾期？是否仍算入分母？ |
| 質性分類 | 例子有放進格子嗎？ | 找一個跨類案例。從圖例能判斷可否重複歸類，以及尚未分類的處理嗎？ |

只問這張圖承諾回答、且原件有據的問題。地理位置圖不必交代操作時序。資料缺漏則限縮圖題、標出未知並保留證據，勿捏造規則。附表需要精確值時可由表提供，圖內仍須能做出承諾的判別。原稿 missing 只能採 redraw 或具體說明 omit，成稿須修正後重驗。若整份沿用，另挑最難的一張與標竿雙向比對，一項寫達到的水準，一項寫最可能誤讀處。紀錄齊全不能取代實際目視。

## 複驗成稿

    python scripts/report_proof.py after final.pdf evidence --docx final.docx
    python scripts/report_proof.py pairs evidence
    python scripts/report_proof.py check evidence --counts 3 4

第二次 collect 後再填成稿的逐頁與逐圖欄位，然後才產生對照。打開所有成稿並排圖與實際頁面。check 之前補齊 review。範例的 3、4 分別換成自行清點的原稿及成稿**需要對照**的圖數，不含已說明的 exclude、protect 和 protected。無原稿可從 after 開始，使用 0 作第一個數。純文字文件可用 0 0，但檢查逐頁結果。重匯 PDF 要保留前輪，另起新工作夾。不要把不同輪的索引混用。

## 可驗證和不可驗證的事

- 會核對原 PDF 指紋、逐頁畫面、圖檔、清點欄、對照圖及數量。標為 redraw 的原圖如果在成稿原樣重現會報錯。用相同圖像假稱新繪，即使換頁碼、id 或位置，也會依圖像指紋檢查。
- 對同一個點陣圖不同裁切、僅調整大小或標注的版本，明確記錄素材與實質差異。重繪涉及的元件必須達標。檔案指紋不能證明設計好壞，也無法偵測所有像素變動、誤判、故意填錯或漏列的原生圖。判斷仍由製作者，必要時交獨立評審。
- 字句與表格另用 check_content.py，整頁原稿對成稿另用 compare_reports.py。若只處理一張圖或沒有 PDF，使用[個別圖片程序](visual-quality-checklist.zh-TW.md)。無法執行程式時做等效逐頁、逐圖和證據核對，揭露未完成範圍。

## 核對這一版原稿和成稿

完成[逐圖紀錄](proof-workflow.zh-TW.md)後，用獨立清點數替換 3 和 4。

    python scripts/verify_delivery.py original.pdf final.pdf --work evidence --counts 3 4

全面修訂須以實際兩份 PDF 核對圖像重用、逐頁及逐圖紀錄。REVIEW_REQUIRED 表示證據缺漏、未給獨立計數、輸出版本不同或紀錄失效。逐項檢視並補驗。RECORDS_MATCH 只代表檔案和紀錄相符，無法取代實際目視。新作無原稿時用單份成稿檢查。
