# PPT Storytelling Pro v1.1.0

[English README](README.md) · [Skill](SKILL.md) · [產品提案展示](examples/product-proposal/README.md)

觀眾好消化、我們好解釋、觀眾帶得走。英文為主要維護語言，簡報語言則依聽眾和需求決定。完整整合 L1–L6，採單一 Presentation Plan v5（內部資料格式，與發布版號獨立） 串連聽眾、主張、證據、機制、理解狀態、視覺語彙、章節、播放造訪與時間，不再維護平行的深度契約。短路徑和完整路徑都需保留必要決策；只有能補足理解或決策的細節才展開。

## 新增短講示範

[一分鐘提案的三頁前後對照](examples/seats/README.md) · [活動座位決策簡報](examples/seats/seats.pptx) · [快速建立 v5 計畫](examples/seats/author.py)。以同一份虛構題目說明名單、場地和實際到場的差別。

[完整案例](examples/coast/README.md) · [可編輯簡報](examples/coast/coast.pptx) · [開場設計比較](examples/coast/revision.png) · [逐頁講稿](examples/coast/speaker-notes.md)

![四頁示範，從同一批讀值說明收齊與準時的差別、哪個站值得先查、下一輪如何驗收](examples/coast/preview.png)

計畫講述時間 90 秒，尚未做真人計時。可用 `scripts/proof_sheet.py` 以兩份 PDF 產生同寬前後對照，再逐張開圖檢查。檔案檢查會另測範例的時間刻度、數量和比例。

## 多路徑提案

![產品提案展示](examples/product-proposal/Preview.png)

[下載可編輯 PPTX](examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx) · [三套講者動線](examples/product-proposal/speaker-notes.md)

30 秒 / 2 分鐘 / 5 分鐘為示範，並非所有簡報的強制格式。原生 Slide Zoom、Section Zoom 的 OOXML 可驗證；桌面播放、真人理解及計時尚未驗證。

[圍棋棋手辨識案例：技術敘事與人工設計取捨](examples/mechanism/go-player-identification.md)（英文公開案例解析，另附原創可編輯的訊號分類示範；不公開競賽原始簡報或數據）。

若已安裝開發版，請先備份至其他位置，再完整替換 `ppt-storytelling-pro` 資料夾，不要合併檔案。

```sh
python3 tests/run_all.py
python3 scripts/validate_plan.py examples/product-proposal/plan.json
python3 scripts/audit_public_assets.py
```

Fieldwork 展示案例為獨立創作的虛構維修工單情境，所有數字均為模擬假設，不含講座原始案例或素材。公開貢獻規則請見 [publication.md](docs/publication.md) 及 [release.md](docs/release.md)。
