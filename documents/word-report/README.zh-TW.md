[English](README.md) · [繁體中文](README.zh-TW.md)

# Word Report

[使用入口](guide.zh-TW.md) · [Word 實例](examples/coast/coast.docx) · [兩頁 PDF](examples/coast/coast.pdf) · [修訂紀錄與可編輯初版](examples/coast/README.zh-TW.md)

![兩頁虛構報告展示可查數值的條圖與表格、斷線補傳過程與時間判定](examples/coast/preview.png)

只需安裝本目錄。用 `$word-report` 或 `/word-report` 交代原稿、讀者與必要限制，即可使用已整合的內容審查、MECE、圖示設計與逐頁驗收程序。

- 用[領域規則](references/domain.zh-TW.md)辨認讀者任務，按[內容審查](references/source-and-mece.zh-TW.md)保留依據和例外。
- 用[逐頁、逐圖證據工具](references/proof-workflow.zh-TW.md)產生對照。它能指出一張被標為需要重畫的舊圖是否直接重用。審稿者仍要判讀圖意及所有頁面。
- [五輪驗收](references/delivery.zh-TW.md)包含驗證 PDF、原始附件、正確版本和連結。受保護內容依指定範圍處理。

執行輔助工具需 Python 3.10+、PyMuPDF 和 python-docx。重製案例另需 resvg-py 及對應字型。各種環境分頁可能不同。原有參考圖僅供設計對照，商標、圖示和引用各依原權利條款。請勿把使用者的原稿或私人驗收紀錄放入公開技能。

全面改稿時用 [verify_delivery.py](scripts/verify_delivery.py) 比對兩份實際 PDF 及逐圖證據，核對每次重用。


[公開圖例來源與摘要](assets/studies/index.json) · [Tabler 圖示授權](assets/studies/Tabler-LICENSE.txt)。圖例 01–03 和反例取自本庫架構圖範例。模擬數據圖 04–07 可從完整原始碼中的 tools/build_studies.py 重建。
