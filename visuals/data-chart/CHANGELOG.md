# data-chart 更新紀錄

每一版的完整內容都在標籤 `data-chart/<版本>`。規則見 [maintain/UPDATING.md](https://github.com/3rskine/skills/blob/main/maintain/UPDATING.md)，代表性的改變見 [evolution/README.md](evolution/README.md)。

## 1.0.0（2026-12-26）

- **改了什麼**：新技能。把數據畫成折線、長條、點圖、散布、箱形、直方、熱度、雷達圖與對照表，輸出 SVG 和 PNG，並在瀏覽器裡量文字重疊、超出、壓線與字級。
- **為什麼**：icon-flowchart 處理「東西怎麼運作」，三套排版技能處理「放在哪裡」，「數字差多少、怎麼變」原本沒有技能負責，每次都要重寫一份繪圖程式。
- **盲測**：通過。生成用沒有上文的 Claude Sonnet medium 子代理，評審用 Codex `gpt-6.2-sol` medium。有技能對沒有技能是 2 勝 1 敗 1 平；有技能對作者自己畫的是 3 勝 0 敗 1 平。見 [evolution/blind/1.0.0.md](evolution/blind/1.0.0.md)。
- **沒有改善或變差的地方**：
  - 對沒有技能的優勢不大，而且只有四題。輸的那題，對手畫出每一點的測量誤差，也把每天的開放狀態排在日期下面，引擎還做不到這兩件事。
  - 用 `dots` 的 `focus` 時，非主角的「後」點會變灰，和圖例的顏色不一致，評審指出過兩次。
  - 雷達圖排成兩排時，上下的留白偏多。
- **試過但沒有採用**：遇到雙 Y 軸和多對象雷達圖一律換成別種圖、一張圖只標 1～3 個數字（1.0.0-rc.1，對沒有技能 1 勝 3 敗）。

## 未發布的候選版本

- **1.0.0-rc.1（2026-12-26）**：盲測未通過，摘要見 [evolution/blind/1.0.0-rc.1.md](evolution/blind/1.0.0-rc.1.md)，內容在標籤 `data-chart/1.0.0-rc.1`。
