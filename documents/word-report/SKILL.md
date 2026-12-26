---
name: word-report
description: Create, edit, redesign and verify editable Word reports, DOCX and matching PDF. Includes MECE, templates, page layout, diagrams and before/after review. 用於整理、美化、撰寫及驗收 Word 報告與正式文件，包含範本填寫、合併修訂、證據盤點、舊圖擇優與重畫、逐頁圖表及排版驗收。
metadata:
  version: '1.4.1'
---
# Word Report · 報告設計與驗收

**Before delivery, [compare figures, spacing and terminology](references/delivery.md).** Keep the better valid original on a tie or loss. Pair pages by content, resolve new gaps and verify terms against sources.

**交付前必做[舊圖、留白與術語對照](references/delivery.zh-TW.md)。** 新圖未勝過合格舊圖就保留舊圖。按內容配頁，逐一處理新增空洞，依來源核實專業用語。

**Read one guide before editing. 修改前先讀一份完整指南。**

[English guide](guide.md) · [繁體中文指南](guide.zh-TW.md)

完整改版必做[設計研究、四類樣張與量化驗收](examples/editorial/README.zh-TW.md)。選兩個相關手法，先開樣張，臨摹同一難頁兩種結構，量原稿與成稿，保留取捨和複測。只修指定文字時不擴大範圍。

For full redesigns follow [editorial studies, four layouts and page metrics](examples/editorial/README.md). Open the samples, select two techniques, render two structures for the hardest page, measure both original and final, and retain the choice and retest. Keep local edits scoped.

讓讀者能找到並核對證據。情境照可以帶出章節，內頁應讓主張、資料、單位和限制就近出現。

Help readers locate and check evidence. A contextual photo can open a section. Keep the claim, data, units and caveat together on evidence pages.

Use the requested language, otherwise follow the user. For two editions keep facts, names, units, limits and evidence aligned. Verify each document in its actual language. Retain user edits, URLs, forms and signatures. Stay within scope on local edits and audits.

**Check even inherited figure and table references.** Open the cited art, split each sentence by claim and match each quantity to its own evidence. An existing number can still lead to the wrong chart. Use packaged, user-provided or publicly viewable design references. Never search old installations, previous jobs or external benchmark directories. See [reference checks](references/proof-workflow.md).

For a full revision export the unmodified source first. Open every page and the visual references. Run the integrated MECE, figure and layout steps. Use icon-flowchart when installed. Inventory **every original figure** and compare at equal width. Cover the prose. If a promised threshold, distinction or recovery condition is missing, redraw and recheck. Evidence for a page cannot substitute for evidence about its figures.

依指定語言交付，未指定就跟隨使用者。雙語輸出分開排版驗收，核對人名、數值、單位、限制與證據。保留既有修訂、網址、表單與簽名。局部修改及唯讀稽核依委託範圍辦理。

**原稿中的圖表引用也要審。** 逐句拆出主張，打開對應圖表，按量與單位找依據。圖號存在仍可能指錯內容。設計可參考安裝包、使用者指定素材或公開作品，不搜尋舊安裝、前次作業或其他目錄。詳見[引用核對](references/proof-workflow.zh-TW.md)。

全面改版先匯出未修改的原件，逐頁開圖並看標竿。依序完成內建 MECE、製圖與排版流程。已安裝 icon-flowchart 時一起使用。**每一張舊圖都要獨立登記及等寬並排**。遮住正文，若圖應呈現的門檻、區別或復原條件看不出來，就重畫再驗。逐頁表無法取代逐圖證據。

## Full revision · 全面修訂

Use --lang zh-TW for Traditional Chinese, en for English. 繁中請用 --lang zh-TW，英文用 en。 Follow the [proof workflow](references/proof-workflow.md) or [逐圖程序](references/proof-workflow.zh-TW.md) for **all intervening steps**. Choose private paths. Replace 3 and 4 with independent counts. 下方摘錄開工與交件命令，中間須完成指南內所有盤點、對照及複驗，數字改成獨立清點的張數。

    python scripts/report_proof.py before original.pdf evidence --docx original.docx --lang en
    python scripts/check_references.py final.docx
    python scripts/verify_delivery.py original.pdf final.pdf --work evidence --counts 3 4

`REVIEW_REQUIRED` means the evidence is incomplete. `RECORDS_MATCH` only confirms identities and records. Open the final pages and verify every applicable lookup. 缺少逐圖證據須明說，檔案核對通過仍要實際看最終頁面。 [Example](examples/coast/README.md) · [範例](examples/coast/README.zh-TW.md)
