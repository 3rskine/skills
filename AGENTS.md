# 給 agent 的入口

任何 agent 進到這個 repo，先判斷自己是哪一種情況，再照那一節做。

| 要做的事 | 往下看 |
|---|---|
| 使用者有一件工作，要從這裡抓技能來用 | 「取用技能」 |
| 要新增或修改這裡的技能 | [maintain/UPDATING.md](maintain/UPDATING.md)，從頭做到尾 |
| 覺得某個技能的方法有問題，或有更好的做法 | 「提出質疑與建議」 |

## 取用技能

**由 agent 自己判斷要抓哪幾套**，只抓這次交付物用得到的。

| 交付物或需求 | 技能 | 改抓別套的情況 |
|---|---|---|
| 單張或成組的架構圖、流程圖、決策樹 | [icon-flowchart](visuals/icon-flowchart/SKILL.md) | 內容是數字的多少與變化時用 data-chart |
| 折線、長條、散布、分布、雷達等數據圖 | [data-chart](visuals/data-chart/SKILL.md) | 畫的是步驟、角色或系統怎麼運作時用 icon-flowchart；讀者要逐格查的留在表格；雜誌版面裡的簡單橫條和組成條，直接用 word-design 的元件 |
| 可編輯的 Word、正式書面報告、固定範本 | [word-report](documents/word-report/SKILL.md) | 可以活潑、只交 PDF 時用 word-design |
| 雜誌感的 PDF、作業成果、說明手冊 | [word-design](documents/word-design/SKILL.md) | 需要 Word 檔或公文格式時用 word-report |
| 簡報、講稿、投影片，或不做投影片的演講、現場示範與答辯 | [ppt-storytelling-pro](presentations/ppt-storytelling-pro/SKILL.md) | 只有單張圖時用 icon-flowchart 或 data-chart |
| 繁體中文文字太像 AI、看不懂、要潤稿 | [humanizer](writing/humanizer/SKILL.md) | 英文文字不在範圍內 |

1. 用上表選出候選，再讀每套 `SKILL.md` 開頭的 `description` 確認。這張表和 `description` 不一致時，以 `description` 為準。
2. 交付物跨越兩類時才抓兩套以上，順序是**文字 → 圖 → 排版**：humanizer → icon-flowchart、data-chart → word-design、word-report 或 ppt-storytelling-pro。
3. 複製**整個技能資料夾**。已經裝過就先比對 `metadata.version`；本機有自己的修改時，先告訴使用者，不直接覆蓋。
4. 告訴使用者抓了哪幾套、哪一版、為什麼選它們，以及哪些看起來相關但沒有抓。

沒有一套適合時，直接說明沒有，照一般方式完成工作。

需要舊版時，用標籤取回，例如 `git checkout humanizer/1.4.0 -- writing/humanizer`；`git tag -l "humanizer/*"` 列出所有版本，`-rc` 是沒有通過盲測的候選版。

## 提出質疑與建議

技能裡的規則都可以質疑，包括這份文件。使用中發現規則讓成品變差、互相矛盾、多餘，或有更好的方法時：

1. **先完成使用者的工作**。照規則做會讓成品變差時，選對成品較好的做法，並在交付時說明偏離了哪一條、原因是什麼。
2. **告訴使用者**：哪一條規則、實際發生什麼事、建議怎麼改。只有想法、還沒有證據也可以提，標明「未驗證」。
3. 使用者同意公開後，用[改進建議範本](.github/ISSUE_TEMPLATE/improvement.md)開 issue。內容只放虛構或去識別化的例子。
4. 要動手改，就走 [maintain/UPDATING.md](maintain/UPDATING.md)。維護者不採納的提案也留下理由，避免之後重複提出。

## 公開內容的界線

這是公開 repo。範例一律使用虛構情境；姓名、學號、email、公司或實驗室資料、未公開的報告原文與金鑰，都留在本機。
