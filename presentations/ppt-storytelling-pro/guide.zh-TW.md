[English](guide.md) · [繁體中文](guide.zh-TW.md)

# 從聽眾要做的判斷開始

## 先決定讀者要完成的事

先用一句話說出讀者第一眼要抓到的訊息。參考設計作品時，選一個可轉用的手法，例如共用基線、留白比例、字級對比或色彩角色。用自己的內容重排，保留來源和取捨。不要直接拿別人的成品當底圖。照片要能交代情境，圖表要能核對數字，生成示意須明確標示。

先排沒有裝飾的版本。用一致的網格、字體層級和間距建立閱讀順序，強調色只標示同一種含義，另有文字或形狀提示。把最難的一頁與另一種構圖等寬並排，用縮圖、灰階及最終輸出尺寸各看一次。若先看見的是裝飾、圖片壓過結論或刪掉圖更好讀，移除或縮小圖片。比較稿和棄稿留在工作目錄。

**按頁面用途選擇美術手法。** 封面以有再散布權的實景照建立情境。比較無照片與兩種柔焦強度，疊色只處理背景，標題、頁籤、證據與操作提示保持清晰。章節扉頁說明目前位置與接下來的問題，固定章名次序，以文字及線條標出當前章。樞紐負責選路，只有在返回範圍不同時才拆快速及深入入口。快速可直達同章的單頁證據，深入由扉頁進入整節。用實頁縮圖，既要有返回方式也要驗證重新進入。短篇直線簡報不必硬加選單。

數據頁以顏色連結主張和對應的資料標記。例如將缺口 6 件與圖中 58 到 64 的區間用同色，兩列都用 80 件作分母。遮住標題仍要能重算。不要讓巨大工具照片佔去比較空間。看[完整雙入口範例](examples/photo-hubs/README.zh-TW.md)。

**實際做簡報前，先存一份 v5 計畫。** 一分鐘的線性簡報先打開[三頁改稿](examples/seats/revision.png)，參考[短版撰寫範例](examples/seats/author.py)，用 [Briefing](scripts/briefing.py) 寫出同一規格。複雜簡報採用下方完整規格。工作區保留可編輯檔、計畫、講稿及該版實際匯出。每頁的證據要連到真正支撐主張的物件或群組。標題只有主張，無法代替證據。檢查失敗時修正文字、圖或關係，維持原有驗收標準。交付使用者要求的檔案。

**簡報有達標率時。** 先讀[母體與行動](references/checks.zh-TW.md)。固定母體在 v5 計畫記錄 cohort，分開畫現況對目標、各類別組成。說明尚可改變的上限與條件。行動依原始時限排序，時限仍在跑就建議立即分流，查核後重算原批。題目沒有訂試辦期或回報週期，就不要自行添加。雙語分別檢查講詞中的日期、責任人和母體。

製圖或重畫前，實際開啟至少一個相近的**渲染範例**。短講看[四頁簡報](examples/coast/preview.png)與[兩種開場](examples/coast/revision.png)，非線性導覽看[分層提案](examples/product-proposal/preview.zh-TW.png)，課程看[教學範例](examples/lesson/preview.zh-TW.png)。學習主張和證據如何對應，題材、數字、頁數、色彩要回到本題。已見過的同題範例只用來驗證套用能力。

系統與流程依[視覺手冊](playbooks/04-visual.zh-TW.md)製作。裝有 icon-flowchart 時一起使用。追一次正常路徑、一次例外和所有回復條件。先到專業圖示網站查找可用素材，缺件才用生圖工具。禁止以程式拼製圖示。原生圖表資料標記、接線及數字標籤可用程式排版。

先試作最難的一頁，等寬並排對照，再看前後頁。既有簡報也要先測舊圖。若讀者看不到分母、例外或運作機制，就要實際重畫，保留受保護原件與真實觀察。記錄看得見的障礙、改動、保留證據、複測與限制。參見[修改案例](examples/coast/README.zh-TW.md)。

先確保最短講法也能支持一個完整判斷，再依重要追問加深。短講開頭須讓聽眾同時找到現況、比較基準、缺口與行動。實際頁數隨理解需求調整，互動功能必須有用途。

## 按委託決定深度

| 任務 | 要完成的工作 |
|---|---|
| 只要大綱或講稿 | L1–L3 和內容查核。收到製檔要求才建檔 |
| 新簡報或重整 | L1–L6。用唯一計畫建置實檔 |
| 稽核或比較 | 由 L6 讀來源、簡報、講稿和路徑，回找問題層。未授權不改原稿 |
| 局部修改 | 保護指定內容，做 L5–L6 並回查狀態、講稿、縮圖與路徑影響 |
| 看圖重建 | L4–L6 加重建指引，分清可見、推定及未知，優先可編輯物件 |

以最新指示和權威來源為準。只追問會實質影響交付的缺漏。只有使用者要求時才停下等大綱核准。依聽眾與交付要求選語言，註明自行做的設計選擇與未確定事項。

## 一份計畫串起六層

做到哪一層，就先讀對應手冊。`templates/` 的工作表供選用。新作只用 [Presentation Plan v5](references/presentation-plan.zh-TW.md)，由[起始檔](templates/presentation-plan.zh-TW.json)或完整範例改寫。所有深度共用 ID、主張、證據、概念、實體順序、狀態、導覽、各次到訪講稿和預算。勿另建第二套餐單或路徑資料。短講只留必要內容，勿為填欄杜撰機制、動畫或追問。改動上游時重建受影響的下游項目。

| 層次 | 判斷與產物 |
|---|---|
| [L1 受眾與目的](playbooks/01-intent.zh-TW.md) | 聽眾須知道、判斷、記得或授權什麼？確立共同最低資訊、先備知識、限制、評分與時間 |
| [L2 論證與證據](playbooks/02-logic.zh-TW.md) | 主張是否成立？建立論證樹、證據表、適用的機制圖與結論邊界 |
| [L3 敘事與理解](playbooks/03-story.zh-TW.md) | 理解如何改變？先列自然追問，再決定比喻、段落、畫面、入口、完整路徑與共同收束 |
| [L4 視覺語言](playbooks/04-visual.zh-TW.md) | 如何看出推論？定義全份簡報共用符號、狀態連續性、組版、字體、比較及視覺查驗 |
| [L5 PowerPoint 製作](playbooks/05-powerpoint.zh-TW.md) | 現場如何操作？處理可編輯物件、狀態、投影片與節、連結與 Zoom、時間、退出與回訪 |
| [L6 驗證與改進](playbooks/06-qa.zh-TW.md) | 查核證據、結構、語意、感知、各條路徑、真實播放、新手理解、回歸和交付 |

## 取捨順序

依序保護 P0 事實、授權、範圍與明示要求，P1 機制、證據與理解前提，P2 連續性與正確播放，P3 認知負荷及時間，最後才是 P4 裝飾。衝突無法解決就明說。MECE 協助拆解論證，口頭順序由自然追問決定。每個決策入口都要給該深度所需的主張、依據、限定及後果。重要保障不能藏在可跳過的頁面。證據放在相關章節。需要同時比較就並列，理解有變化才分畫面。縮時時保留最低資訊，否則須明說還不能判斷什麼。

## 執行與查驗

完整簡報以明確的狀態和到訪 ID 表達。先跑前兩條，再以同版靜態 PDF 執行第三條取得提示表與實際畫面。逐一開啟所有預覽。修改技能時跑整包測試。

    python scripts/validate_plan.py PATH/plan.json
    python scripts/audit_pptx.py PATH/deck.pptx --plan PATH/plan.json
    python scripts/proof_deck.py PATH/plan.json PATH/deck.pptx PATH/deck.pdf NEW_PROOF_DIR

[檢查邊界](references/checks.zh-TW.md)說明宣告結構、實際 OOXML、字面錨點、連結與 Zoom 目的地的差異。每一頁、口頭提示和播放路徑要獨立檢查。公開前執行 `python scripts/audit_public_assets.py` 和[發布檢查](docs/publication.zh-TW.md)。雜湊不能證明授權。沒有真人測試、實機播放或計時排練就如實說明。結果分為通過、失敗、受阻及不適用，必要項目失敗不可宣稱全面通過。

## 實作案例

- [一分鐘現場決策](examples/seats/README.zh-TW.md)與[三頁簡報](examples/seats/seats.pptx)區分推算、實到和分母。
- [短講](examples/coast/README.zh-TW.md)、[可編輯簡報](examples/coast/coast.pptx)、[計畫](examples/coast/plan.json)、[提示](examples/coast/speaker-notes.zh-TW.md)示範截止點、分母、優先順序與行動。
- [分層提案](examples/product-proposal/README.zh-TW.md)用同一決策和原生 Zoom 支援 30 秒、2 分鐘及 5 分鐘。[線性教學](examples/lesson/preview.zh-TW.png)呈現預測、證據、修正和遷移。
- [機制](examples/mechanism/README.zh-TW.md)、[視覺工作坊](examples/visual/README.zh-TW.md)、[跨域案例](examples/transfer.zh-TW.md)、[視覺做法](references/visual-recipes.zh-TW.md)、[重建](references/reconstruction.zh-TW.md)、[來源](references/origins.zh-TW.md)、[評測](evals/benchmark.zh-TW.md)。

依需求交付簡報、同版預覽、講稿及操作手冊，列出實際查核和設計取捨。結構正確仍須分別驗證是否看得懂、播放正確以及是否有權公開。
