[English](VERIFY.md) · [繁體中文](VERIFY.zh-TW.md)

# 如何驗證一次修改真的有用

## 全新安裝與來源核對

先取得完整的 40 位 commit，使用相同版本的工具。用官方技能安裝器下載到空目錄。以下為 Bash 範例。在不同平台把目錄換成實際路徑。整理版面前讓技能啟動器指到新安裝，舊安裝、其他工作區、先前輸出或額外參考資料不屬於本次測試。

    REF=$(git rev-parse HEAD)
    DEST=$(mktemp -d)
    python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo 3rskine/skills --method download --ref "$REF" --dest "$DEST" --path visuals/icon-flowchart documents/word-report presentations/ppt-storytelling-pro
    python tools/verify_install.py "$DEST" --ref "$REF" --record installed.json
    python tools/verify_install.py "$DEST" --ref "$REF" --after --record after.json

第一份紀錄在產製前建立。最後一行等作品完成才執行，列出 Python 產生的快取，其餘未列檔案、導向、異動與缺檔仍須處理。工具核對三個技能資料夾內的位元組。它不限制電腦權限，也不能證明作者實際讀了哪張圖。另查讀取紀錄及產出。若用 --archive 指向已保存的 GitHub 原始碼 ZIP，請自行確認封存檔來源。

## 分開測試可能的失誤

1. 先讀原件、重排後再查每一個引用，在成稿上找得到對應的量才算有依據。兩版資料用 [check_references.py](documents/word-report/scripts/check_references.py) 的 --peer 比較。
2. 在實際檔案檢查目標線所在的色段，將分子、已無法達標及尚未判定的項目分開。[outcomes.py](presentations/ppt-storytelling-pro/scripts/outcomes.py) 可查兩份計畫。
3. 每一份的資料流都要追回原始角色。用 [check_routes.py](visuals/icon-flowchart/scripts/check_routes.py) 及畫面比對，抽查同一個事件在邊界前、中、後的處理。
4. [公開標竿](documents/word-report/assets/studies/index.json)的 01–03 和反例來自現成圖解。04–07 的資料是模擬值。使用 [build_studies.py](tools/build_studies.py) 的 --dest 指定暫存目錄可重製，字型及渲染器會影響像素。

## 從使用者看得到的地方查

| 類型 | 同一題要查什麼 | 可以推翻「已完成」的例子 |
|---|---|---|
| [架構圖](visuals/icon-flowchart/examples/coast/README.zh-TW.md) | 先沿離線路徑走到資料庫，再看即時上傳是否共用去重位置 | 圖和語法都正常，卻少了復線條件。換了配色仍看不懂箭頭 |
| [Word](documents/word-report/examples/coast/README.zh-TW.md) | 打開兩份 DOCX，比較頁首與準時率欄。用原生表核回 60 筆逾時與目標差 24 筆 | 標成「重畫」的圖仍是同一張，兩位受訪者的句子互換，或把門檻寫成另一個母體 |
| [PPT](presentations/ppt-storytelling-pro/examples/seats/README.zh-TW.md) | 由簡報回答「15 個遞補者就是名單與出席的差額嗎」。拿掉講稿後再檢查圖面 | 數量相同就指認是同一批人。投影片正確，但備註仍在解釋舊版 |

所有案例記錄可見現象、修改方式、驗收結果和適用邊界。讀圖、重算、回到來源比對，保留失敗版本。若實際做盲測，給另一位製作者原始需求與輸出位置，避免提供答案或歷史評語。作者後續改稿與盲測原件分開留存，不能合併宣稱盲測成功。

## 本次獨立試作發現的問題

| 試作 | 首次觀察 | 修改及重測 | 仍需人判斷 |
|---|---|---|---|
| 圖解 | 圖書預約完成時沒有留下標竿與成圖的同寬對照 | 製圖命令直接支援比較。不同題目的[社區派工](visuals/icon-flowchart/examples/community.zh-TW.md)留下同寬圖，兩項並行工作清楚合流 | 不能把啟動核對誤解為居民另交地址檔 |
| 報告 | 已有完整逐頁表，原圖卻只驗了數字，門檻和復原條件仍要跨段找 | 新增遮正文查找。另行目視後將缺項記入副本，攔下兩張直接沿用的舊圖。含必要資訊的改圖通過同一次檢查 | 檢查器只核對輸入、處置與檔案。案例使用私人文件，未收入本庫 |
| 簡報 | 首次短講缺計畫。另一題有計畫，但三頁都把標題綁為證據 | 增加短講計畫工具與實際物件核對。原三頁全被攔下。另將實際圖形群組綁定，重新匯出後核對成功 | 仍要查數值、證據是否成立及現場可讀性 |

這些是針對已觀察失敗的回歸測試。修訂後的作者示範與獨立試作分開記錄。沒有量測平均改善幅度。

[同題匿名盲評](TRIALS.zh-TW.md)另記複測的改善與缺口。已收錄的同題只能驗證沿用，換題另測。

## 本機回歸測試

從儲存庫根目錄執行。Python 3.10+。Word 測試需 python-docx 和 PyMuPDF，簡報與圖解的基本測試只用標準函式庫。選用 resvg-py 和 python-pptx 1.x 可重製圖片與簡報。若要重現繁中畫面，安裝 Microsoft JhengHei 和 Arial，從目標應用程式匯出。

    python -m pip install python-docx pymupdf resvg-py "python-pptx>=1,<2"
    python tools/test_install.py
    python visuals/icon-flowchart/scripts/test_routes.py
    python documents/word-report/tests/test_references.py
    python visuals/icon-flowchart/scripts/test_render.py
    python documents/word-report/tests/test_tools.py
    python documents/word-report/tests/test_report_proof.py
    python presentations/ppt-storytelling-pro/tests/run_all.py
    python presentations/ppt-storytelling-pro/scripts/audit_public_assets.py
    python tools/check_languages.py

- 圖解測試會重建 SVG，拒絕缺端點、歧義共線、錯誤回路和過長標籤。PNG 與實際字型另做等寬[成圖對照](visuals/icon-flowchart/examples/library.zh-TW.md)。
- Word 測試用五種微型文件，再改動說話者、表格數值、原圖頁次與檢查紀錄。另按[逐頁清冊](documents/word-report/references/proof-workflow.zh-TW.md)檢查真實輸出，原生繪圖與受保護附件要手動確認。
- PPT 檢查包含計畫、播放順序、圖形比例、備註與公開資產。以[短講範例](presentations/ppt-storytelling-pro/examples/coast/README.zh-TW.md)重製，從 PowerPoint 再匯出 PDF 後執行 proof_deck.py。動態導覽、時間與理解仍須另驗。

## 雙語核對範圍

在倉庫根目錄執行[雙語檢查](tools/check_languages.py)。程式會核對指南互連、架構圖結構及標籤、Word 原生表格及 12 份可編輯簡報。簡報每種語言各 34 頁，核對備忘稿、物件數量、實體頁 ID、返回路徑和有時間計畫的講者手冊。座位案例另用兩支短程式重建計畫，檢查實體頁 ID 錯置會被攔下。兩份視覺工作坊沒有計時路徑。語意、換行及播放操作仍須開啟實檔確認。
