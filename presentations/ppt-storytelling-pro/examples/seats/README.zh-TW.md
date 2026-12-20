[English](README.md) · [繁體中文](README.zh-TW.md)

# 一分鐘要決定的事，下一場要加座位嗎？

[可編輯簡報](seats.pptx) · [逐頁講稿](speaker-notes.zh-TW.md) · [簡短作者範例](author.py) · [完整 v5 計畫](plan.json) · [初稿原始碼](first.py) · [修訂原始碼](build.py)

這是虛構情境的獨立試作。左邊的初稿由未接收歷史對話的製作者完成，只收到原始資料、受眾、時限和輸出要求。右邊由維護者另行改稿。兩版都由桌面 PowerPoint 匯出。這是一次個案檢查，尚無真人計時或理解度比較。

![左為三頁深色初稿，右為改稿。改稿在相同資訊上明示空位、名單推算與何時應評估加席。](revision.png)

## 修訂紀錄

| 頁 | 初稿已經做對的事 | 仍有的問題和改動 | 複查 |
|---|---|---|---|
| 1 | 一開始就提出維持場地規模的建議 | 「102 / 120」和「1/3」在文字檢查都像頁碼。新版直接寫出席者和席數，並將 18 席空位畫在 120 席中。保留本頁建議 | 6 排各有 17 個實心圓和 3 個空心方格。102 ÷ 120 為 85%。圖例說明這是數量分組 |
| 2 | 初稿已指出「沒有其他異動」的假設 | 兩個相等的 15 容易混讀。新版將推算放上方，把名單與實到的差額另列 | 120 − 18 + 15 ＝ 117。117 − 102 ＝ 15。沒有逐人證據，不能指認缺席者 |
| 3 | 先做出席確認再評估加席 | 若只記正取名單，確認人數可能被 120 席上限截住。另記有意願而未取得名額的人數 | 觀眾能說出重新評估的兩個條件。這是試辦提案，尚無成效資料 |

初稿有三張投影片和講者備註，缺少可對照的 v5 計畫與圖面對照檔。新版用 [Briefing](../../scripts/briefing.py) 產生單一 v5 計畫，讓投影片與講稿共用資料。檔案能核對，人仍需判斷推論是否合理。

## 參考與取捨

- 依 [Nielsen Norman Group 的視覺層級說明](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) 控制層級。首頁放大一個使用率，讓報名數和實到數各有明確單位。印刷講義如果主要用來查數，保留直接比較表會更合適。
- 參考 [Storytelling with Data 的圖表修訂案例](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph-yt9xj)，用同一組數據比較兩種讀法。報名 150 人不等於同時需要 150 個座位。座位圖只使用 120 席這個分母。
- 依 [W3C 色彩建議](https://www.w3.org/TR/WCAG22/#use-of-color) 同時使用填色、形狀與文字。新舊版深淺色的差別本身不能證明理解度提升。

## 套用到另一個短講

在技能根目錄執行。建立簡報需 python-pptx 1.x，製作對照需 PyMuPDF。兩種語言字型分別使用 Microsoft JhengHei、Arial。先把示例複製到工作區，再調整腳本指向技能的 scripts 目錄，勿把工作檔寫回安裝目錄。

    python examples/seats/author.py study-plan.json
    python examples/seats/first.py before.pptx
    python examples/seats/build.py final.pptx

將兩版用同一版本的 PowerPoint 匯出成同名 PDF。執行以下命令，逐張打開 PNG，看證據與講稿是否對應。改題材時請自行改寫每個欄位、素材和圖表關係，不可只換標題。

    python scripts/proof_deck.py study-plan.json final.pptx final.pdf review --physical
    python scripts/proof_sheet.py final.pdf revision.png --baseline before.pdf --width 820

[初稿](first.py)保留當時的內容與版面供重建，只有輸出路徑及檔案屬性做整理。正式案例的單一路徑是 17 + 22 + 16 秒，總計 55 秒，預留 5 秒。對多來源比較、教學揭示、互動導覽、多條路徑，直接使用[完整 v5](../../references/presentation-plan.zh-TW.md)。

[英文簡報](seats.en.pptx)及[英文對照](revision.en.png)是同一設計的在地化檔案，未另做英文盲測。
