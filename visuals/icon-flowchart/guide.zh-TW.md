[English](guide.md) · [繁體中文](guide.zh-TW.md)

# 一張圖要能追完一個實例

預設交付獨立 SVG、高解析 PNG 與可重畫的來源，遵守指定媒介。別自行建立簡報、Word 或網頁。唯讀檢查只回報。以下路徑從本技能目錄起算，輸出放工作區。

**先決定資料的來源，再拉線。** 同一資料若要送往多處，除非題目明示轉交、核准或轉換，預設由產生該版本的角色直接分送。這是邏輯流向，實際傳輸端點未定就別聲稱已部署。不要因為某角色離接收端較近就讓它代轉。原件明列中繼時照原件。每個判斷測邊界前、恰好命中和邊界後，確認觸發點、物件 ID 和最終狀態。自訂圖要按[向量檔路徑驗收](references/advanced.zh-TW.md)加 data-node 與 data-flow，完成後執行 python scripts/check_routes.py file.svg。

**區分擇一與先後。** 先問同一物件在一次執行中會不會經歷兩個動作。若兩者都會發生且有先後關係，就在同一分支內畫成一條連續的路。遇到這種結構，先開[長短分支圖](examples/library.png)與[原始資料](examples/library.json)。將觸發條件放在轉換箭頭旁，保留資料的真正來源。狀態置於負責角色內或註明用途的局部圖中，避免被誤認成多一個服務。短路徑直接抵達結果。有順序的 SVG 依[有序路徑檢查](references/advanced.zh-TW.md)加上 --order。遮住圖注並去色，手指要能沿著較長的分支一筆走完。若得靠圖例猜先後，重排再驗。

1. **定義問題。** 先開原圖，寫出讀者要查的一件事。用原始證據列出角色、每條邊的方向、傳遞內容、分支條件、失敗與恢復。並行、互斥、合流、時序分清楚。缺資料不要猜。
2. **動手前用看圖工具開下表最相近的 PNG，再讀同名 JSON。** 混合題最多先加一張。選兩個可用做法並說出一個不能照搬的細節。資料只用本次來源。若題目已收入範例，主動說明沿用範圍並逐條重新核對。相同題目只能驗證套用能力，遷移能力須另找不同情境。舊圖也要同寬並排，低於標竿就重畫。若處理整份文件，每頁都查缺圖、舊圖及數據比較。
3. **實作。** 先核對專業圖庫原頁、圖示及授權。優先用隨附的 [Tabler 官方圖示](https://tabler.io/icons)，缺件查其他專業圖庫，找不到合適可用素材才用生圖工具。[構圖、版權與生成細則](references/advanced.zh-TW.md)。禁止用程式手拼幾何設備、表情符號或自繪圖示路徑。連線、資料標記與文字由排版工具繪製。
4. **重看實際輸出。** 依下方指令產生並排圖並打開。以刊登尺寸查字級、層級、辨識、線路和單位，再放大核對每條邊。走一次正常路徑與一次例外，遮字仍能區分實體，去色仍看得出條件。失敗處重排或換素材，再匯出重查。不能目視就說明缺口。附一句替代文字、複雜路徑的可讀說明與圖示授權。

| 要回答的問題 | 必看範例 | 取用方法 |
|---|---|---|
| 兩條互斥路徑步數不同，仍有共同終點？ | [圖書預約](examples/library.png) | [直式判斷](examples/library.zh-TW.md)，條件放在各自路徑上方 |
| 兩項必須都完成，矛盾時還能退回？ | [社區派工](examples/community.png) | [平行與退回](examples/community.zh-TW.md)，同時標出合流條件和退回對象 |
| 何時改道、何時合流？ | [補傳](examples/coast/flow.png) | `trace` 將條件放在箭頭旁 |
| 同一批資料怎麼得到兩個值？ | [雙指標](examples/coast/metrics.png) | `values` 標結果 ID，保留各自分母 |
| 多路檢索如何退回校核？ | [深底回路](examples/retrieval.png) | `theme: night`，回程走外側 |
| 正文已有標題，只需要短圖 | [順序](examples/linear.png) · [合併](examples/merge.png) · [分流](examples/branch.png) · [審查](examples/review.png) | 只選結構吻合的一張。需寫條件時換 trace |

## 快速出第一張實圖

從相近 JSON 另存工作副本。直式判斷照 library.json 的 entry、兩個 choices 和 finish。其餘橫式圖每個節點為 `[ID, 圖示名或數值, 名稱, 說明]`。欄從左至右，列從上至下。每條 `edges` 連相鄰兩欄，`labels` 逐條對應。底部回路填 `feedback: [起點, 回到哪裡, 觸發條件]`。複雜拓樸先看[進階配置](references/advanced.zh-TW.md)，不可為了符合腳本刪邊、增加虛構角色或扭曲關係。

    python scripts/render.py INPUT.json OUTPUT.svg --compare examples/coast/flow.png --width 760

這會留下 SVG、PNG 和 OUTPUT-proof.png。**手排圖與其他工具匯出的圖也要合併對照**，改用下列命令。打開成對實圖後才記錄驗收。逐圖留下檔案路徑，無並排檔就補做，不能從文字自評判定通過。

    python scripts/compare.py examples/library.png OUTPUT.png PAIR.png --width 760

使用新檔名，換成實際選定標竿與寬度。SVG 只需 Python 3.9+，PNG 加 resvg-py 和對應字型，並排工具加 PyMuPDF。無工具就用等效向量與看圖工具。保留「原圖問題、參考特徵、修改、實際查找答案、仍有限制」，參見[同一架構的兩版修訂與網站拆解](examples/coast/README.zh-TW.md)。
