[English](delivery.md) · [繁體中文](delivery.zh-TW.md)

# Final review and handoff

## Two language editions

When both editions are available, reconcile quantities appearing on one side only. Check scope, conversion and precision in summaries and tables. Sum the exact line items using the same precision in both editions and mark rounded estimates. Separately check graphic labels, units supplied only by a table header, negatives and ownership.

    python scripts/check_references.py first.docx --peer second.docx

## Five different passes

Correct issues as found, export again and check all affected pages and downstream breaks. Report only checks actually performed.

1. **Requirements and coverage.** Compare the instructions, sections and appendices. Account for source figures, tables, notes, human edits and intentional changes.
2. **Evidence.** Recalculate key values across the summary, tables, figures and conclusion. Check references, use rights and actual link destinations. An author with private access cannot confirm access for a reviewer.
3. **Word structure.** Inspect styles, breaks, captions, repeating headers, page references, contents and orphan lines. Locate sample text, blank fields, comments and tracked changes. Preserve user revisions unless authorized to accept or remove them.
4. **Visual inspection.** Use the target Word environment to export the same edition when available. Identify other renderers and font or pagination risks. Open every page, zoom into dense tables and captions, and check both edges, adjoining pages, whitespace, clipping, collisions, missing glyphs, resolution and the last page. Record findings with page numbers. Unchanged pixels can carry forward a previously completed visual inspection when the user permits, but links and content still require checks. Reopen every page if requested.
5. **Delivery.** Reopen the final DOCX and PDF. Confirm version, pages, signatures, dates, links and attachments. Check hashes and filenames inside any ZIP. Remove outdated instructions, duplicate editions and internal drafts from the delivery copy. Retain the originals separately.

## Compare a full redesign

Use matching renderer, paper size and zoom. Align by section, nearby prose or figure number if pagination changes. First inspect the page, then enlarge the visual. Export the original from a copy. For new writing compare the first rendered draft with the final one.

- **First look.** Can the heading, opening and primary exhibit answer the page question with its limits, units and next step? Check for decisions buried at the bottom.
- **Lookup.** Actually trace one value, one exception or workflow and one cross-reference in both versions where applicable. Record the page and useful cue. Claims about reading speed or comprehension require human testing.
- **Loss.** Repeat what worked before. Restore lost links, parallel paths, roles, URLs, labels and exceptions. Redraw confusing paths or arrows across text.
- **Scope.** For a redesign, changing the typography while leaving the principal reading obstacle intact is incomplete. Try another structure and render it. If a fixed form or the evidence genuinely limits improvements, keep the stronger option and explain. Respect narrowly scoped edits.
- **Handoff.** Summarize by page, obstacle, actual change and preserved detail. Separate easier editing from a visible improvement. Deliver the newest version unless a comparison was requested. Keep working evidence private.

### Tools

Use Python 3 with PyMuPDF, plus python-docx for Word comparisons. Choose fresh destinations. From the skill directory run

    python scripts/review_pdf.py "final.pdf" "page-check" --baseline "previous.pdf"
    python scripts/compare_reports.py "before.docx" "after.docx" "before.pdf" "after.pdf" "comparison"
    python scripts/verify_delivery.py before.pdf after.pdf --work evidence --counts 3 4

Omit `--baseline` when unavailable. Inspect `page-*.png`. The `index.csv` compares matching page numbers. Insertions shift all later pages. A suspected blank can be a scan. Fill `visual_review` after looking. Compare `compare.pdf` against `structure.json` by actual topic. The last command uses the [proof workflow](proof-workflow.md), with independent counts in place of 3 and 4. Resolve `REVIEW_REQUIRED` before claiming complete evidence.

The structural tool covers body paragraph styles, inline image bytes and directly applied cell text or shading at corresponding top-level table positions. Merged cells, inherited shading, floating or cropped shapes, vectors, text boxes, headers and footers require a visual check. Word's side-by-side view and PDF previews are alternatives if Python is unavailable. Disclose any visual work that could not be performed.

## Signed material and privacy

Preserve signed originals. Never invent consent, dates or signatures. Distinguish a changed text from the version originally signed and seek confirmation for material revisions. Check digital signature validity separately. Identify actual external requirements and keep personal information out of public code, models and working notes. Share externally only when authorized.

Provide the latest deliverable first, followed by material changes, checks completed, limitations and decisions genuinely reserved for the user. Prepare a ZIP, handoff message or extra edition when requested. Keep intermediate drafts out of the delivery.
