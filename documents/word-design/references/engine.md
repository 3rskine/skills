# 引擎說明與踩過的坑

`scripts/magazine.py` 組 HTML、量測、印 PDF；`scripts/style.css` 管外觀。

**自動加頁**：內容先用下限 `gmin` 試一頁，放不下才拆。`breaks()` 量每一塊的高度，標題跟著後面的內容走；表格從列、程式從行、`prose`／`refs`／`checklist`／`layers` 從段落切開，表頭重複、程式框標題加「（續）」。頁數固定後，`even()` 用動態規劃試過所有換頁位置，選每頁最平均的一種（空白越多罰得越重）。卡片、`cols`、圖切不開，所以長文用 `prose`，不要塞進卡片。

**比對原稿**：`source` 逐句比三個字一組的重疊，低於六成就列為漏掉，所以換行、換位置不影響，改寫太多會被列出。`original` 只比數字和英文名詞。兩者都吃 .md、.txt、.docx、.pdf、.html 或直接給文字；圖片裡的字比不到，要用眼睛看。

**自動填滿**：每張紙有自己的 `--g`，瀏覽器內用二分搜尋找出不溢出的最大值（`gmin`～`gmax`）。CSS 裡 `G(n)` 全幅跟著放大，`B(n)` 內文只跟三分之一，`K(n)` 是程式碼。剩餘不到 14% 時再把間距攤開；超過 12% 會提醒，超過 20% 才 FAIL。

**圖示名稱**（`points` 的錨點和 `icon()` 用）：`alert-triangle`、`antenna`、`api`、`archive`、`battery`、`bell`、`bolt`、`book`、`bookmark`、`books`、`box`、`brain`、`building`、`calculator`、`camera`、`chart-bar`、`chart-line`、`check`、`circle-check`、`clipboard-check`、`cloud-upload`、`cloud`、`code`、`cpu`、`database`、`device-desktop-code`、`device-desktop`、`device-mobile`、`file-code`、`file-text`、`files`、`filter`、`flask`、`git-branch`、`headset`、`heart-rate-monitor`、`key`、`layers-linked`、`list-numbers`、`lock`、`mail`、`message`、`microscope`、`network`、`package`、`photo`、`plug`、`refresh`、`report`、`robot`、`router`、`satellite`、`school`、`search`、`server`、`settings`、`shield-check`、`shopping-cart`、`stack`、`table`、`temperature`、`truck`、`user`、`users`、`wifi`、`world`。

**少字成行**：`tidy()` 量出每一段最後一行的寬度，太短就依序試：收緊字距少一行、放寬字距多帶幾個字、縮窄欄寬。標題、表頭和置中的短句用 `Intl.Segmenter` 找詞界，只在詞和詞之間換行；標題有冒號時在冒號後換行。`_bind()` 把數字和單位、圖表章號、`A–F`、數字範圍包成不換行。新增放文字的元件時，把它的選擇器加進 `TEXT`，否則不會處理。

**卡片換排法**：`data-shape=auto` 的群組會逐一試 `SHAPES`，用 `ugly()` 計分：標題折行 3 分、末行太短 2 分、每多一行 1 分，再加上留白和字級縮小的扣分。

**同排數字同字級**：`row`、`steps` 依最長的數字決定整排字級。上下兩排要一致，或數字太長整排變小時，把單位換成萬，例如 `num('100', '萬 B')`。

| FAIL 訊息 | 處理 |
|---|---|
| 切不開又放不下 | 大圖、`cols`、`row` 太高：縮圖寬、把卡片裡的長文改成 `prose`，或分成兩組 |
| 超出欄寬 | 雙欄改單欄、調 `cols(w=…)`、大數字換算成萬或拆位 |
| 留白 | 併頁、換元件順序，或用 `PG` 讓同一主題集中在一頁。`gmax` 維持預設，調高後字會大得不自然 |
| 連續幾百字沒有視覺錨點 | 把那幾段改成 `points`，或在中間插入 `bars`、`share`、圖 |
| 3D 圖的文字要移開 | 改場景檔裡那個標籤的 `dx`、`dy` |
| 組成條和總量不合 | 各項加起來要等於 `total`，先檢查數字 |
| 大字句太多 | 和同頁重複的刪掉，其餘改成 `p` 或 `card`；留下有鋪陳的轉折 |
| 定稿有幾句沒排進去 | 補上。給製作者看的內容才寫進 `omit`，並附理由 |
| 原稿的數字在潤稿後不見了 | 回定稿補上，再重排 |
| 逐字內容少了 | 程式碼、輸出真的漏放，或被裁切；兩者都要修 |
| 圖裡的字太小 | 圖占滿全寬、裁空白，或請 icon-flowchart 放大字、折成兩排 |
| 退回襯線體 | 這台電腦沒有字型清單裡的任何一種：安裝 Noto Sans TC，或把現有黑體加進 `CJK` |
| 封面放不下 | 縮短章節說明；章節太少留白則用 `cover_extra` |

改樣式時注意：

- **程式碼上色的類別一律加 `hl-`。** pygments 用 `.k`、`.c1`、`.w` 這種短名，曾蓋掉封面小標、章節顏色，還讓中文變成淺灰。自訂類別名也先搜尋一次有沒有重複。
- **一張紙固定高、超出就裁掉**，所以溢出不會自己顯示出來，只能靠 `build()` 的檢查。
- 任何東西超出頁寬，Chrome 會默默把整份縮小，字級全部跑掉。
- 頁首用具名頁面 `@page cN` 的 `@top-right`，是 Chrome 才支援的寫法。
- 程式碼折行要凸排（原縮排 +2 字），中文字距加 .1em 才會剛好佔兩格，註解欄位才對得齊。
- **字型代號要一次換完。** `Noto Sans CJK TC` 裡面也有 CJK 三個字，逐個取代會換壞字型，數字退回 Times。
- 舊 PDF 開在閱讀器裡會寫不進去，先關掉再印。
