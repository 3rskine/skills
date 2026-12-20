[English](README.md) · [繁體中文](README.zh-TW.md)

# 90 秒的潮位觀測網決策簡報

[可編輯簡報](coast.pptx) · [四頁預覽](preview.png) · [v5 計畫](plan.json) · [講者提示](speaker-notes.zh-TW.md) · [建置程式](build.py)

值班主管要先查哪一站？下一輪怎麼算達標？讀值均為虛構。四頁的點、時間軸、長條和算式都能在 PowerPoint 直接編輯。採線性講述並附備忘。

![360 筆收齊，300 筆準時。單筆時間軸說明期限，南堤占 60 筆逾時中的 36 筆。下次須多 24 筆準時。](preview.png)

## 先比較兩種開場

![兩種實際匯出。A 等量呈現三個指標，B 強調 83.3%，並將同一母體分成 300 個圓點和 60 個方點。](revision.png)

A 適合熟悉指標的分析人員。新任主管需要先理解為何收齊仍未達標。B 讓每個逾時讀值留在同一母體，保留 90% 門檻，精確目標筆數移至結尾。若決策只能看單張截圖，門檻、實際筆數和缺口就須放在同一張。

## 逐頁修正與複查

|頁|聽眾當下要做的事|視覺取捨與查找結果|
|---|---|---|
|1|在同一批讀值找到逾時的部分|標題點出收齊和逾時並存。每列 30 筆，10 列圓點、2 列方點。遮色後仍有形狀及數字。300 ÷ 360 為 83.3%。矩陣不適合辨識單筆或大量記錄|
|2|說出 7 分鐘與 5 分鐘的差別|09:00 到 09:02 占兩格，09:02 到 09:07 占五格。第 120 秒仍算準時。單筆假設不能推論其他讀值|
|3|決定先查哪一站|三站各應收 120 筆，逾時 0、24、36。零值不畫假長度。六成指 36 ÷ 60。南堤自己的逾時率則是 36 ÷ 120。尚無故障原因的證據|
|4|確認複測條件|回到開頭的深底，以 324 − 300 ＝ 24 結尾。維持三站各 120 筆與相同期限，先查南堤。尚未證實能改善 24 筆|

## 設計參考如何影響版面

- [Penn State 主張與證據](https://www.assertion-evidence.com/)用完整判斷句做標題。先單讀四個標題，再遮住標題查證據。
- [Duarte 範例](https://www.duarte.com/blog/perfect-your-slide-design/)及[快速檢視](https://www.duarte.com/resources/guides-tools/the-glance-test/)促成雙開場。縮圖查焦點，投影查小字，閱讀時間另測。
- [Storytelling with Data](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph-yt9xj)讓站別數字緊貼資料，把相關分數放在同頁，保留零值。
- [ONS 註解](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations)及[時間帶](https://www.ons.gov.uk/visualisations/dvc0002/02-band/index.html)啟發等比例分鐘軸及區間標籤。
- [W3C 色彩](https://www.w3.org/TR/WCAG22/#use-of-color)與 [PowerPoint 協助工具](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities)用於形狀加文字、標題預留位置、命名群組與描述。讀序仍需在目標環境驗證。

範例自行製作，未散布上述網站的截圖、範本或專有圖稿。

## 重建和查核

從技能根目錄執行。使用 Python 3.10 以上、python-pptx 1.x、微軟正黑體和 Arial。

    python -m pip install "python-pptx>=1,<2" pymupdf
    python examples/coast/build.py new-briefing.pptx
    python examples/coast/build.py opening-a.pptx --alternate-opening
    python scripts/validate_plan.py examples/coast/plan.json
    python scripts/audit_pptx.py new-briefing.pptx --plan examples/coast/plan.json --physical --compact
    python tests/test_coast.py

A 僅一頁供比較，四頁演講計畫適用 B。用同一程式匯出兩份 PDF 後執行

    python scripts/proof_deck.py examples/coast/plan.json new-briefing.pptx new-briefing.pdf review --physical
    python scripts/proof_sheet.py new-briefing.pdf opening-pair.png --baseline opening-a.pdf --pages 1

改站別數據要重算點陣、標題、講詞、決策及假設。範例測試會故意改壞幾何以檢查能否攔截。兩種語言的預覽皆由桌面 PowerPoint 匯出。19 + 23 + 24 + 24 秒屬規劃，未測真人時間、理解或螢幕閱讀器。
