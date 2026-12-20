[English](README.md) · [繁體中文](README.zh-TW.md)

# 一個決策，三種講法　Fieldwork 產品試辦

**請在週五前核准資產標籤掃描試辦。** 同一份可編輯檔在時間縮短時仍保留建議、依據和保障。資料及方案為教學虛構。

![十頁總覽](preview.zh-TW.png)

[下載簡報](Fieldwork_Multi_Depth_Proposal.zh-TW.pptx) · [講者手冊](speaker-notes.zh-TW.md) · [證據及計畫](plan.zh-TW.json) · [檢查與限制](QA.zh-TW.md)

## 在 PowerPoint 試走

在支援 PowerPoint Zoom 的桌面版開啟 PPTX，按 F5。第一頁就有請求、範圍、三項理由及判讀時間。以下操作以繁中版的按鈕名稱說明。[英文版簡報](Fieldwork_Multi_Depth_Proposal.pptx)使用相同目的頁。

- **30 秒**停在 快速總覽（S01），按「決策」 至 S10 結束。
- **2 分鐘**由 S01 依序點三張縮圖，每張透過原生 Slide Zoom 到必要證據頁。到目的地按下一張，預期回到 S01。最後按「決策」。
- **5 分鐘**由 S01 選 5 分鐘 · 深入總覽。到 S02 依序用原生 Section Zoom 開啟各章。章內依序前進，到節尾按下一張回 S02。最後按「決策」。

兩種模式指向同一份證據。單頁返回與節尾返回有不同範圍，故入口各自呈現。深入入口另列章節範圍和子題。共用頁有兩種返回位置，每張深入頁另設 深入總覽 退出。原生 Zoom 設 `returnToParent=1`，手動安排的總覽與 Office 自動產生的 Summary Zoom 群組有別。

若環境不支援原生 Zoom，就用縮圖連結與頁上的 快速／深入總覽 返回連結。完整講述時依序前進，提前離開或恢復才按手動連結。與原生返回堆疊的交互作用未實測。下一張或再進入不合預期時，從對應入口重新啟動。

## 講者路徑

Sxx 是實體頁。箭頭包含回訪。以下是規劃秒數。

|模式|到訪順序|要說的話|時間|
|---|---|---|---:|
|30 秒|S01 → S10|週五核准、標籤掃描、一半工單、21 天、42% 基準、4 人日估計及第 22 天判讀。證據可信且安全再擴大|27 秒|
|2 分鐘|S01 → S03 → S01 → S05 → S01 → S07 → S01 → S10|指出待查瓶頸，展示介面和保護條件，說明隨機分派、共同結果、時程及推行條件，提出請求|111 秒|
|5 分鐘|S01 → S02 → S03 → S04 → S02 → S05 → S06 → S02 → S07 → S08 → S09 → S02 → S10|補條件效益、工作範圍、負責人、診斷、保障及三種決策|251 秒|

|頁|OOXML ID|用途|適用模式|
|---|---:|---|---|
|S01|256|快速決策入口、請求和三項理由|全部|
|S02|257|深入入口，共用總覽及章節|5 分鐘|
|S03|258|正確結案及題設漏斗|2、5 分鐘|
|S04|259|全面推行的條件效益|5 分鐘|
|S05|260|可編輯前後介面、投入估算及檢查|2、5 分鐘|
|S06|261|範圍、分工、上線前承諾|5 分鐘|
|S07|262|隨機試驗、主要結果、時間及放行條件|2、5 分鐘|
|S08|263|診斷及保障指標|5 分鐘|
|S09|264|擴大、修訂、停止|5 分鐘|
|S10|265|共同決策結尾|全部|

短講由畫面和口述一起保留必要條件。長講多出的時間用於主管追問。回到選單只提示剛建立的記憶。條件估算和原型均有說明，收案期限與可判讀日期分開。

## 重建繁中版

安裝 lxml。先做僅供匯出用的預備稿。此時選單暫用英文縮圖，不能當成交付檔。

    python -m pip install lxml
    python scripts/build_zh.py product-proposal draft.pptx --proof-copy

用 PowerPoint 將預備稿第 3、5、7 頁匯出為 16:9 的 thumbs/slide-3.png、thumbs/slide-5.png、thumbs/slide-7.png，建議 1600 × 900。再執行

    python scripts/build_zh.py product-proposal final.pptx --thumbs thumbs
    python scripts/audit_pptx.py final.pptx --plan examples/product-proposal/plan.zh-TW.json --physical --compact

核對兩個選單的縮圖和實際目的頁。已發布檔案的三張內嵌圖已與目標頁匯出檔逐一比對。實際點擊、堆疊與計時須另驗。

## 英文來源設計

使用 Python 3、python-pptx、lxml、Pillow、Inter 字型及能將 PPTX 輸出 PNG 的工具。在案例副本執行 `python build.py`，將 `demo-base.pptx` 匯出至 `render-base/slide-1.png` 到 `slide-10.png`。再執行 `python assemble.py`、`python audit_routes.py`，將最後版本匯出至 `render-final/slide-1.png` 到 `slide-10.png` 後跑 `python preview.py`。英文版見[原始計畫](plan.json)，繁中重建使用對應語言的同一 v5 格式。

從技能根目錄檢查繁中版

    python scripts/validate_plan.py examples/product-proposal/plan.zh-TW.json
    python scripts/audit_pptx.py examples/product-proposal/Fieldwork_Multi_Depth_Proposal.zh-TW.pptx --plan examples/product-proposal/plan.zh-TW.json --physical --compact

## 來源與限制

Fieldwork 是獨立創作的虛構維修流程。畫面、數值、成本、目標及流程均為示例。沒有課程原件、真實客戶、第三方截圖或講課素材。尚未驗證原生播放及真人計時理解。
