[English](README.md) · [繁體中文](README.zh-TW.md)

# 一份能讓值班主管重新算出答案的兩頁報告

[可編輯 Word](coast.docx) · [桌面 Word 匯出 PDF](coast.pdf) · [原始碼](build.py) · [流程圖向量檔](transmission.svg) · [圖示授權](Tabler-LICENSE.txt)

資料完全虛構。讀者要決定先查哪一站，再說明下一輪的驗收條件。設計可沿用，虛構站名、數字和決策不可移植到使用者報告。

![第一頁用條圖、原生表和算式核對 300 筆準時與差距 24 筆，第二頁說明斷線補傳並查核 120 秒截止點。](preview.png)

## 先把問題分給兩頁

| 讀者要查的事 | 版面決定 | 實際查找答案 |
|---|---|---|
| 全數收齊，為什麼準時率仍不合格？ | 首段放分母、120 秒期限和結果。下方用同一個計算式核回所需筆數 | 表 1 收齊 360 筆，準時 300 筆。全網最低 324 筆，差 24 筆 |
| 先查南堤就能保證達標嗎？ | 圖 1 將各站百分比和逾時筆數分欄，旁邊寫清全網門檻的適用範圍 | 南堤 36 筆，占全網逾時的 60%。沒有資料顯示其原因或可改善的筆數 |
| 斷線後從哪一刻計時？ | 第 2 頁上半部追補傳，下半部用兩筆互斥情境算同一筆讀值 | 標記 09:00 採樣。09:02 首收仍準時，09:07 首收晚五分鐘。重送不重複計數 |

## 遮住正文查圖

| probe | finding | review |
|---|---|---|
| 圖 1 的 90% 是每站分別驗收嗎？ | visible | 圖側標出全網目標。站別條長用於比較準時率，不能據此對各站分別宣告驗收結果 |
| 圖 2 的離線讀值會直接寫入資料庫嗎？ | visible | 暫存後標出復線補傳，先回到接收服務，唯一的入庫箭頭從接收服務出發 |

反例測試可以暫時遮掉復線條件。若無法分清何時送出，填 missing，重畫該路徑後再查。不要把這份示例紀錄貼進另一份報告。

## 初次列印後怎麼修

[開啟初版可編輯 Word](first-export.docx)。這是初次實際輸出的版面對照，保留定位點與圖欄問題。將這份初稿和成稿用同一台 Word 匯出，依下面兩條命令比較。

    python scripts/check_content.py examples/coast/first-export.docx examples/coast/coast.docx
    python scripts/compare_reports.py examples/coast/first-export.docx examples/coast/coast.docx first-export.pdf examples/coast/coast.pdf first-final

檢查兩版時，除了圖中改動，也要核對表 2 題注，以及正文新增的 100% 收齊率、300 筆分子與收件時間差。每一項都能從同一份表格資料核回。

![同一份 Word 兩次實際匯出。左版頁首右段落在中間，百分比和逾時筆數擠在一起。右版抬頭與表格右沿對齊，圖表補尺度並增加數值欄間距。](revision.png)

初版在 Word 預設頁首樣式內新增右定位點。原本的置中定位點先截住了 Tab，右側欄名跑到紙面中央。修訂時改用能掌握的段落樣式並設一個正文寬度的靠右定位點。頁碼仍是 PAGE 和 NUMPAGES 欄位。實際開啟兩頁，將右側欄名和頁碼對照正文右緣。若範本禁止更換樣式，先檢查既有定位點和繼承關係。

初版第一列的 100% 緊鄰 0，可能誤讀為同一數值。縮短條圖的繪圖區，調整兩個數值欄的位置。每個長條都重新按 0 至 100% 比例計算，90% 線同時移動。重驗北岬的 100% 與 0、南堤的 70% 與 36，最後和可編輯的表 1 交叉核對。不能只移動文字，把目標線留在舊位置。

## 參考網站與採用界線

| 研究對象 | 可見的採用方式 | 換領域要調整的事 |
|---|---|---|
| [GOV.UK 表格](https://design-system.service.gov.uk/components/table/)和[版面](https://design-system.service.gov.uk/styles/layout/) | 長條處理比較，原生表保留精確值，數值靠右，合計獨立成列。題注緊貼表格 | 印刷寬度以 Word 實際紙張為準，網頁欄寬不能直接換成中文字數 |
| [FT 圖表選擇](https://ft-interactive.github.io/visual-vocabulary-templates/)及 [Datawrapper 的圖中文字](https://www.datawrapper.de/blog/text-in-data-visualizations) | 站點以同一零點比較，在資料旁直接放數字，圖說交代門檻 | 若查趨勢改用時間軸，若查原話保留直接引文與位置 |
| [ONS 圖表註解](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations) | 「全網目標 90%」在參考線上方，說明與數值分開 | 個體門檻不同時每列畫各自的刻線，不能強套同一條參考線 |
| [Microsoft Word 協助工具](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-everyone-with-accessibility-assistant)及 [W3C 複雜圖解](https://www.w3.org/WAI/tutorials/images/complex/) | 保留原生標題階層、表頭、圖說與替代文字。正文解釋圖中的判斷 | 另在目標環境查閱讀順序、輔助技術與 PDF 標記，勿自稱已通過無障礙認證 |

## 在自己的題材上重做

先取最難閱讀的一頁，寫一句讀者要能直接回答的問題。對同一份資料嘗試兩種組織方法。以「找得到依據、能查例外、讀得清標籤、沒有改變原意」選稿。例如訪談報告可把受訪者、逐字引句和相反觀點並置。不要編造訪談頻次，也不必硬套長條圖。

在技能目錄執行下列命令，產生新檔後從安裝字型的 Word 重新匯出。重製工具需 python-docx、resvg-py，繁中字型用 Microsoft JhengHei。替代環境可能改變換行。

    python -m pip install python-docx resvg-py pymupdf
    python examples/coast/build.py new-report.docx
    python scripts/check_content.py examples/coast/coast.docx new-report.docx
    python scripts/compare_reports.py examples/coast/coast.docx new-report.docx examples/coast/coast.pdf new-report.pdf comparison

第 2 頁使用 [Tabler](https://tabler.io/icons) 專業圖示。圖示所有權屬 Paweł Kuna，[MIT 原文](Tabler-LICENSE.txt)隨檔提供。實際量測照片、簽名或正式表單均不可由示意圖替代。

[英文原生檔](coast.en.docx)及[英文 PDF](coast.en.pdf)使用相同資料。重建時加入 `--lang en`，兩種語言分別匯出。
