[English](README.md) · [繁體中文](README.zh-TW.md)

# 單頁設計工作坊

[可編輯簡報](visual-workshop.zh-TW.pptx) · [渲染預覽](preview.zh-TW.png)。四頁為原創教學對照。依題目決定構圖。

- 第 1 到 2 頁。等重文字列會掩蓋結論。只放大一個數字，區分單位和條件，保留公式，背景只作情境。10 小時是推算工作量，尚無實測節省。
- 第 3 到 4 頁。相同方框讓人只能心算。改成共用零點和尺度的條圖，只強調相關長條，單位緊貼數值。TIF 對應主張、含義、事實。先查 C 類，處理效果仍未知。
- `assets/context.png` 是獨立製作的示意影像。`blur-8/16/28.png` 分別試三種強度，飽和度 0.65、暗色覆蓋 52%、邊緣羽化。依對比與首眼測試選擇。使用 16 px 是本例取捨。

在技能目錄執行 `python examples/mechanism/build.py`，需 python-pptx、Pillow。未用第三方影像。檢查全頁和預覽。沒有真人研究結果。

## 重建繁中版

在技能目錄使用下列指令。重建時沿用英文原件的原生物件與順序，套用[文字對照](labels.zh-TW.json)。改版後要實際匯出，檢查所有畫面。

    python -m pip install lxml
    python scripts/build_zh.py visual new-visual-workshop.pptx

[英文原件](visual-workshop.pptx) · [繁中預覽](preview.zh-TW.png)
