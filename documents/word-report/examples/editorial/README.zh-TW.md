[English](README.md) · [繁體中文](README.zh-TW.md)

# 紙本報告的四種構圖

[可編輯樣張](atlas.zh-TW.docx) · [Word 匯出](atlas.zh-TW.pdf) · [實測](atlas.zh-TW.json) · [量測工具](../../scripts/page_metrics.py)

## 研究與轉用

全面改版先依讀者任務選兩個相關例子，打開樣張 PDF 看實頁。換領域、需要新風格或使用者要求時，先在 Pinterest 找跨頁節奏，再到 Behance 查看作者的內頁和圖說。按報告類別搜尋加上 editorial、spread、case study 或 information design。不可把只讀到的搜尋摘要當成看過的圖。離線使用本包。不得翻舊任務、傳送私人原稿或混入其他案件內容。

記錄來源網址、作者或未知、看到的範圍、想解決的問題、可見手法、估計比例、試作值、保留與捨棄、重排前後頁碼和驗收結果。只在需要重複量測且來源允許時留本機副本，每份另記保存理由。公開包只放自製版面和獲准素材。以下 Pinterest 前三筆為公開預覽，收藏者不等同原作者。其餘為 Behance 作品頁。原作比例為目測，毫米與點數為自製樣張。

- [Annual Report Spread Design](https://www.pinterest.com/ideas/annual-report-spread-design/951992836279/) 年報縮圖。大章號固定靠邊，萊姆色標示轉場。第 1 頁以小章號保留位置，把強調色留給 75% 的分母關係。
- [Cole Lauren · Impact Report Inspiration](https://uk.pinterest.com/laurencole8853/impact-report-inspiration/) 公益報告收藏。水平色帶下黃色數字共用基線。第 1 頁將母體、公開量、比例排成 59、57、54 mm 三欄。移除無助核對的圖示。
- [Olenamois22 · Annual Report](https://www.pinterest.com/olenamois22/annual-report/) 地圖下紫色時間帶連接跨頁。第 3 頁改為單頁通欄假設與產能，印成單張仍完整。
- [Studio Kosmos · Pride & Poverty](https://www.behance.net/gallery/251953943/Pride-Poverty-Research-Report) 政策研究。外側色邊讓密文可翻查。第 4 頁改用內側藍色標籤，不把封面拼貼帶進審查紀錄。
- [Market Research Report · Editorial Design](https://www.behance.net/gallery/257651549/Market-Research-Report-Editorial-Design) 市調。城市與占比靠同一邊界排列，粉色插畫另佔一區。第 2 頁只強調最低類別，數值改為直接標在條末。
- [Akshay Kumar Gupta · FED](https://www.behance.net/gallery/253644877/FED-Research-Report-Editorial-Information) 經濟研究。深藍主文旁的綠欄約占所見跨頁四分之一。第 3 頁讓門檻占 55/170，保留操作空間，不用工業情境照冒充測試。
- [Muhammad Faishal · Who Decides](https://www.behance.net/gallery/254114977/AI-Foresight-Research-Report-Who-Decides-2025) 白皮書。襯線標題、洋紅旁批、雙色圖表分工。第 2 頁用 48 mm 數值欄連到 122 mm 解釋欄，明示無法推斷的原因。
- [CST Ethiopia · Compendium of Cases](https://www.behance.net/gallery/247287277/CST-Ethiopia-Compendium-of-Cases) 個案集。淺色目錄、深藍章首與細線導讀。第 4 頁將整頁扉頁縮成標題帶，把篇幅還給已知、待查及處置。

## 配方與退場條件

1. 年報、經營摘要。先確認分母再放指標列，底下提供可查的互斥明細。不同期間不合併。公開量 900 ÷ 1,200 = 75%。
2. 研究、調查與論文。類別長條共用零點，單位、樣本與限制貼圖。最低比例並不等於速度最慢。正式論文依格式縮小標題，保留樣本與圖說。
3. 工程、稽核與財務。並排輸入假設與界線，原生表貼齊數值，列出界線下、剛好和上方。120 次 × 75% = 90。若找不到失敗處置便回修。
4. 政策、質性與個案。窄欄 38 mm 對 132 mm 內文。分清事實、待查與建議。訪談保留原句與出處，無比較量就不放大數字。短篇省略獨立扉頁。

## 每次完整改版的量測與驗收

先量原稿，再用相同內容臨摹兩個不同結構的難頁。保留實際渲染。用同一查找題選版，完成全稿後重測。工具需 Python、PyMuPDF。

    python scripts/page_metrics.py original.pdf --docx original.docx -o before.json
    python scripts/page_metrics.py final.pdf --docx final.docx -o after.json

- 逐頁報告最常見字級（按字元加權）、最大字級及倍數。最大值可能是數字，不能直接當標題。字體轉曲或掃描時標未知。以文件原生分節及表格格線讀取名義欄寬，合併欄與自動調整要在 PDF 複核。文字行寬中位數與重複左緣僅提示實際對齊。
- 在約 1 pt 網格合併文字行框與嵌入影像框，空餘比例不重複計算重疊。純向量圖與底色不算嵌圖。另量灰階達 245 的近白比例，勿把它視為可放內容的面積。頁尾、背景圖、頁碼均可能改變結果。
- 頁底無內容超過 28%、內部垂直空帶超過頁高 14%、超過一成字元小於 9 pt 或無文字，逐筆人工判斷。這些是檢查起點，不能作為品質總分。查實頁、灰階及縮圖。有孤題、截字、單位錯位、圖說跨頁、證據缺口就修正再匯出。記下保留留白的用途。禁用縮小全文、硬填空白和頁數競賽。
- 樣張初版英文頁尾空間 30–35%，第二頁圖表偏小。中英文分別改用 1.22 和 1.40 倍行距，放大圖表並以定位點對齊頁碼。英文終稿 18–25%，繁中 14–20%。主文字級 12 pt，第 2 頁圖框占 16.72%。只適用這份 A4 試作。若使用者有指定版式，依指定要求。
