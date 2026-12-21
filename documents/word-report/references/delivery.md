[English](delivery.md) · [繁體中文](delivery.zh-TW.md)

# Final review and handoff

## Required comparison before delivery

1. **Keep the strongest accurate figure.** Compare each original and any approved alternative supplied for this task with the proposed design, side by side at equal print width and again in place. Protect source evidence. Hide surrounding prose. Use the same question in both proof records (`probe`, `finding`, `review`). Can readers see the zero line, read +6.8, +3.8 and −1.2 dB and identify which link fails? A clearance sketch alone loses that answer. Check branch direction, labels and retrieval effort. Reject inaccurate versions first. If the valid original wins or ties, use `keep` → `kept`. Fix only the weak element when possible. Redraw for missing evidence or an actual gain with no lost answer. Retest caption, references and legibility after placement.
2. **Check both empty and crowded space.** Pair by section and task, including moved and split pages. Use the same renderer and paper size. Inspect new flags, a gap growing by ≥8 mm, bottom space growing by ≥5 percentage points, smaller typical type and every unmatched page. These are review triggers. Even without flags inspect the worst gap, tightest heading, table breaks, caption distance and footer at print size. Repair chained keep settings, empty paragraphs or misplaced breaks before changing type. Preserve intentional chapter space and standalone forms with a recorded reason. Never shrink text or remove all spacing to hit a number.
3. **Verify terminology and meaning.** Record the source passage, accepted expansion, translation, unit, forbidden variants and scope for each critical term. Check first use and all repeats in native text, tables, headers, footers, captions and rendered figures in each language. Separate signal level (dBm) from margin (dB), Mbps from MB/s, and separate clients sharing an uplink from independent uplinks. Preserve proposed versus deployed status. Resolve conflicts from the supplied specification or an authoritative reference. Flag uncertainty explicitly.

Adapt this plan to the actual page pairs (one-based, before then after) and glossary. Repeat for a stronger approved baseline when supplied.

    python scripts/page_metrics.py original.pdf --docx original.docx -o before.json
    python scripts/page_metrics.py final.pdf --docx final.docx -o after.json
    python scripts/check_regression.py before.json after.json plan.json final.pdf

```json
{"pairs":[[1,1],[2,3]],"terms":[{"term":"Network Address Translation (NAT)","source":"RFC 3022 section 1","forbid":["Internet address translation"]}]}
```

The scan finds case-insensitive substrings across whitespace within a PDF page. Inspect hits in context, missing text, raster labels, acronym expansions and case-sensitive units manually. A clean scan cannot verify meaning. Log page, decision, rationale and retest outside the report. Re-export and rerun after fixes. Unresolved factual or readability losses block acceptance.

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
