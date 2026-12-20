[English](library.md) · [繁體中文](library.zh-TW.md)

# 直式分支如何處理步驟長度不同的兩條路

接到的需求只有預約、有書保留、沒書候補、還書後依序保留，最後通知取書。未提供取件期限、取消方式或通知管道，圖中不加這些規則。

![左為第一輪獨立試作，右為重排。直接保留與依序候補兩路在同一個通知動作前匯合。](library-comparison.png)

第一輪由未接收對話背景的製作者完成。原圖已經保留兩條路徑與還書條件。交付目錄中找不到並排畫面，因此另做對照，並將產生對照檔整合進出圖指令。這次試作只驗證一題。

| 檢查 | 修改 | 複驗 |
|---|---|---|
| 沒讀過預約規則，能找到自己那一條路嗎？ | 將「有、沒有」展開成完整條件，放在對應分支上。合併提出預約與查詢館藏的上下文 | 從任一路徑開頭看都知道在判斷什麼 |
| 空間不對稱，要補一排空節點嗎？ | 用左側長線保留短路徑。右側容納加入、等待、依序保留三步。使用共同終點前的一支箭頭 | 有可借館藏者不經候補。暫無可借館藏者須等還書，兩條路徑皆先保留再通知 |
| 弱化顏色後，仍能分辨物件嗎？ | 改用 [書架](https://tabler.io/icons/icon/books)、[書籤](https://tabler.io/icons/icon/bookmark)、[編號清單](https://tabler.io/icons/icon/list-numbers)、[書本](https://tabler.io/icons/icon/book)、[鈴鐺](https://tabler.io/icons/icon/bell) | 不靠色彩傳達先後。先辨實體，再看旁邊的動作文字。[圖示授權](../assets/tabler/LICENSE) |

[直式預覽](library.png) · [向量檔](library.svg) · [輸入 JSON](library.json)

在技能目錄執行，將 INPUT.json 改為工作副本。

    python scripts/render.py INPUT.json output.svg --compare examples/library.png --width 560

`decision` 適合一個入口、兩種互斥情況、各一至四步與一個共同終點。入口與終點為 `[圖示名, 動作, 說明]`，每條路徑有完整 `when` 條件與 `steps` 清單，每步為 `[圖示名, 動作]`。遇到平行工作、不同終點、巢狀判斷或回路，另選橫式圖或[手動分區](../references/advanced.zh-TW.md)。實際投放到手機時用目標寬度看，標籤太小就拆成兩張或重排。
