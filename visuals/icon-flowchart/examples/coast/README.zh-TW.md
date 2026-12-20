[English](README.md) · [繁體中文](README.zh-TW.md)

# 一張圖如何交代斷線之後的事

這是一個虛構的潮位觀測網。值班人員最想知道的是，站端斷線時，這筆資料去了哪裡，復線後會不會多算一次？

![同樣五個節點。左版缺少切換條件，右版將連線、離線與復線寫在箭頭旁。](revision.png)

## 視覺修改紀錄

| 看到的問題 | 實際改動 | 如何複查 |
|---|---|---|
| 初版兩路箭頭容易被看成同時傳送 | 在分支起點標連線和離線。在離線路徑的出口標復線補傳 | 沿下路讀出「斷線 → 先進本機佇列 → 復線後補傳」 |
| 初版已正確合流，重排時要保住去重位置 | 沿用接收服務和唯一入庫箭頭。增補「寫入」標籤，檢查站號與序號仍在接收服務下 | 同一讀值重送一次，沿路能找到判斷重複的位置和識別欄位 |
| 讀者可能用顏色直接判定逾時 | 橘色提醒有暫存，圖下另寫計時條件。將比率另畫一圖 | 用 09:00 採樣、09:02 首收檢查含端點規則。由暫存送出的讀值也可能準時 |

![離線時暫存，復線後進入與直接上傳相同的去重和入庫路徑](flow.png)

[追蹤連線的 JSON](flow.json) · [可編輯 SVG](flow.svg) · [PNG](flow.png)

### 重製這兩版

左邊是[初版 JSON](initial.json)和[初版向量檔](initial.svg)。右邊用相同角色與邊，另加文字標記和層級。在技能目錄執行以下命令，打開新產生的 final-proof.png。

    python scripts/render.py examples/coast/initial.json initial.svg --png
    python scripts/render.py examples/coast/flow.json final.svg --compare initial.png

## 換一個問題就換構圖

「全收齊了，為什麼時效不達標？」兩張輸入清單先對齊，**同一筆**再做兩個判斷。兩路可以同時成立。截止時間不同，分母都用同一份應收清單。

![300 筆準時占 360 筆的 83.3%，結算前 360 筆到齊。逾時 60 筆仍在分母中。](metrics.png)

[數值節點 JSON](metrics.json) · [SVG](metrics.svg) · [PNG](metrics.png)

第三種關係是校核退回。看[深色檢索圖](../retrieval.png)的外側箭頭。校核失敗回到合併後的候選資料，並未要求重新建立索引。換題時應從實際機制確定退回點，禁止沿用此例的規則。

## 從實際網站學什麼

| 看原例 | 本圖採用方式 | 適用界線 |
|---|---|---|
| [C4 範例](https://c4model.com/diagrams/container#example)與[表示規則](https://c4model.com/diagrams/notation) | 用標題限縮問題、用有方向的關係和短標籤交代傳遞內容 | 這是傳送行為圖，不聲稱採用完整 C4 容器規格 |
| [Azure 架構圖建議](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) | 先定義讀者，再把傳送、衡量、校核拆成三張。回程獨立，讀者能看出起訖 | 實際沒有回程的流程不加箭頭 |
| [AWS 圖示資源](https://aws.amazon.com/architecture/icons/)及 [Tabler 圖庫](https://tabler.io/icons) | 真正使用雲端產品再考慮對應品牌資產。此例用同系列輪廓，設施和動作有不同外觀 | 不以品牌圖示暗示部署環境 |
| [W3C 複雜圖解](https://www.w3.org/WAI/tutorials/images/complex/) | SVG 提供標題和描述，圖外保留例外路徑與數據。PNG 須隨文說明 | 圖中所有箭頭仍需人工對照，替代文字也要查對 |

圖示取自 Tabler 的 [antenna](https://tabler.io/icons/icon/antenna)、[cloud-upload](https://tabler.io/icons/icon/cloud-upload)、[archive](https://tabler.io/icons/icon/archive)、[server](https://tabler.io/icons/icon/server)、[database](https://tabler.io/icons/icon/database) 等。等比縮放，修改線色和線寬。[原始授權](../../assets/tabler/LICENSE)隨檔提供。三張圖、數字與情境為自行編寫的教學材料。

## 換領域時的最短驗收

- 診斷舊圖時先問「讀者靠哪個標籤決定走哪條線」。如果必須靠猜，改完再走一次。
- 新圖用自己的兩筆輸入測試。一筆經主路，一筆走例外。記錄從圖上實際看見的節點與終點。
- 校核回路、實體位置、時間線不可互換。多對多或跨欄關係依[進階配置](../../references/advanced.zh-TW.md)手動分區，勿硬塞成線性欄位。
