[English](README.md) · [繁體中文](README.zh-TW.md)

# 最近的點決定排序，距離上限決定能否接受

[可編輯教學簡報](lesson.zh-TW.pptx) · [六頁預覽](preview.zh-TW.png) · [v5 計畫](plan.zh-TW.json) · [講者提示](speaker-notes.zh-TW.md) · [繁中重建工具](../../scripts/build_zh.py)

![相同數線逐步引入排序、上限和邊界判斷](preview.zh-TW.png)

聽眾已認識數線。固定 A 在 2，B 在 8。改變查詢點，提出或維持規則，讓聽眾先預測再看距離。這是一維教學示意，沒有量測真實模型表現。

|畫面|遮住下一頁先問|揭示後的依據|
|---|---|---|
|1–2|讀值 7 比較靠近誰？|到 A 的距離是 5，到 B 是 1。B 較近|
|3–4|距離最多 1.5 時，讀值 4.5 可以直接分給最近點嗎？|最近距離仍有 2.5。即使較接近 A，也先不接受|
|5–6|換成 3.5 呢？|離 A 正好 1.5。包含等號就能接受|

將「最多」改成「小於」，在相同數據上驗證能否做出不同判斷。此例未給平手規則。規劃為 79 秒，需另測現場時間。

## 驗證或改作

從技能根目錄執行。[繁中起始檔](../../templates/presentation-plan.zh-TW.json)和本例一致。擬修改英文建置程式時請先複製整個案例目錄，因為 `build.py` 會在同一位置寫入檔案。

    python -m pip install lxml
    python scripts/build_zh.py lesson lesson-copy.pptx
    python scripts/validate_plan.py examples/lesson/plan.zh-TW.json
    python scripts/audit_pptx.py examples/lesson/lesson.zh-TW.pptx --plan examples/lesson/plan.zh-TW.json --physical --compact
    python scripts/presenter_playbook.py examples/lesson/plan.zh-TW.json --deck examples/lesson/lesson.zh-TW.pptx --lang zh-TW

兩版使用相同物件名稱、門檻及到訪順序。投影、理解與節奏要另外測。
