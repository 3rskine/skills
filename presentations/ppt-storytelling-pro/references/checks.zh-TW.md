[English](checks.md) · [繁體中文](checks.zh-TW.md)

# 查核方法及限制

從技能目錄執行。外部工作檔建議使用絕對路徑。一般驗證器用 Python 3.10 以上標準函式庫。

    python scripts/validate_plan.py examples/lesson/plan.zh-TW.json
    python scripts/validate_plan.py examples/product-proposal/plan.zh-TW.json
    python scripts/audit_pptx.py examples/lesson/lesson.zh-TW.pptx --plan examples/lesson/plan.zh-TW.json --physical --compact
    python scripts/audit_pptx.py examples/product-proposal/Fieldwork_Multi_Depth_Proposal.zh-TW.pptx --plan examples/product-proposal/plan.zh-TW.json --physical --compact
    python scripts/presenter_playbook.py examples/seats/plan.json --deck examples/seats/seats.pptx --lang zh-TW
    python tests/run_all.py
    python scripts/audit_public_assets.py

計畫檢查宣告的機制、概念依賴、定義與使用、預測、主線、各次到訪、主張、證據、導覽堆疊、入口覆蓋及時間。OOXML 查實體順序、節、備忘、頁碼、目標關聯、點擊群組、物件名稱、明確連結、原生投影片與節 Zoom 的涵蓋與返回設定。無法辨認的摘要 Zoom 另查。靜態預測及單畫面講詞只搜尋宣告的禁用詞。動畫可見性、其他洩題、群組或圖片與圖表內文字、事實、美感、理解、真人時間和執行狀態須另驗。手動離開未必重設原生堆疊。逐條操作並記錄剩餘問題。

局部修訂在新版加 `--before ORIGINAL.pptx` 比較 XML 部件、投影片 ID 和備忘。所有投影片都有實體 n/N 才用 `--physical`。嚴格模式支援跨頁固定頁尾前綴加正確頁碼，檢查前綴位置與一致性。內文比值及已宣告的概念步驟不能充當頁碼。概念分母可用 `--steps '{"Model":4}'`，同一步可跨頁。REVIEW 須人工複查，FAIL 和 ERROR 回傳非零。掃描器唯讀且不渲染。依 L6 查實際匯出、講稿、各動畫狀態、真機與真人。備忘內秒數加總未必等於路徑耗時。

發布前查公開二進位清單、實際來源、隱藏內容、備忘、作者及授權。有必要時取得許可。雜湊只表示版本有無改變。結構、語意及感知都要驗，附證據分別標記 PASS、FAIL、BLOCKED 或 NOT_APPLICABLE。

## 證據綁定

一次實際短講把證據都綁到標題。名稱存在，卻找不到圖。`role: evidence` 會檢查標題預留位置、文字等於標題、隱藏物件或上層群組，以及重複名稱。請對應真正的數量標記、例子、可見註記或群組。若主張涉及多項比較，數字、基準和差距要一起找得到。綁到一個正確數字也未必完整。另查語意、標籤距離、數量及遮擋。遮住標題後若讀不出判斷就先改原檔再匯出。
