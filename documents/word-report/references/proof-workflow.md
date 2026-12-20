[English](proof-workflow.md) · [繁體中文](proof-workflow.zh-TW.md)

# Verify each page and each figure together

Start a full revision by exporting a PDF of the original. Work in a **new private directory**. These files can contain the author's text, photos, signatures and personal details. Run the commands from the skill directory.

## Inspect the source

    python -m pip install pymupdf python-docx
    python scripts/report_proof.py before original.pdf evidence --docx original.docx --lang en

## Verify what the reference proves

Pass --docx in both phases. Open each phase's references.json for paragraphs, captions, citations, broken fields, duplicates and possible quantity conflicts. Split each cited sentence into claims. Point to an axis, legend, cell or connection visible in the destination. Trace it back to the sentence. Share the object, quantity, unit, boundary and source across editions, then number destinations by each edition's final order. Include captions, tables, summaries and appendices. Never invent a missing URL. Preserve mandated fields or flag missing information separately.

If one sentence discusses price and duration, cite the cost table and timeline separately. Repeat after edits, translation, renumbering and field updates. CHECK_QUANTITY means another caption mentions this quantity. Inspect both. Correct the citation or make the real supporting caption explicit. Never blindly swap numbers or remove evidence to silence an issue. Report unresolved cases for manual review. Recheck the PDF itself, especially grouped references, lettered identifiers, fields and text inside the artwork.

Open every page PNG, including prose and appendices. The collector records the source, fingerprints, raster candidates, `pages.csv` and `figures.csv`. Make an **independent count by visible meaning**. Native charts, vector paths, shapes, embedded or linked objects, scans, groups, several figures in a table and decorations can be omitted, sliced or counted repeatedly. Record missing illustrations as page findings.

- In `pages.csv` put the reader's question in `question`, the specific relationship in `flow` and the comparison in `data`. Explain each inapplicable check. In `result` record the recoverable answer, missing visual or fact that required a detour and what you will change.
- In `figures.csv` complete `ref`, `decision` and `reason` after inspecting the source. The benchmarks are 01 multiple actors, 02 parallel fusion, 03 numeric outputs, 04 comparison and threshold, 05 experiment differences, 06 cumulative composition and 07 timing.
- Use `redraw`, `keep`, `adjust`, `omit`, `protect` or `exclude` before revision. After revision use `redrawn`, `kept`, `adjusted`, `new`, `protected` or `exclude`. Give reasons for protected photos, signatures and fixed inserts. Explain any excluded decorations or fragments. Inspect these on the page too. A poor illustration still belongs in the audit.
- Append any native or composite figures with a unique ID, a PNG clipped to the entire figure from the actual PDF, and an `image` path relative to the work folder. Retain candidate rows and explain how fragments map to the whole.
- Consult the [visual criteria](visual-quality-checklist.md) before filling in the records. A missing threshold, lost condition or unrecognizable device requires actual rework. Recoloring and renaming cannot fix the meaning. Preserve the source and protected evidence.

## Compare before editing

    python scripts/report_proof.py pairs evidence

Leave `review` blank when generating a comparison for the first time. Open every file in `pairs/`. At equal widths compare text, detail, paths and metrics. Write two observable criteria and the answer to the lookup in `review`, then revise the decision if needed. Turn failures into tasks you can retest.

### May an existing figure stay?

Hide the surrounding prose. Keep the title, legend and indispensable annotation on the same page. In `probe` write a question that affects the reader's judgment. Put `visible` or `missing` in `finding`. State where and how the answer can be seen in `review`. A single missing necessary condition means `missing`. Do this for both editions. Extend older forms with these fields.

| Task | Weak probe | Testable lookup |
|---|---|---|
| Acceptance | Are values shown? | Which segment falls short and by how many units on a common scale? A missing baseline fails. |
| Fallback | Is a standby route drawn? | After repair, which route restores service and under what condition? Can you tell the devices apart in monochrome? |
| Distribution | Are there multiple colors? | Can an unresolved case be mistaken for overdue? Does it remain in the denominator? |
| Categories | Are examples present? | For a borderline example, can you tell whether categories overlap and how unknowns are handled? |

Test what the figure promises and the evidence supports. A map need not show operating sequence. Narrow the title or mark unknowns if information is absent. Exact values may live in a table, but readers must be able to make the promised distinction from the figure. An original `missing` requires `redraw` or a justified `omit`. Correct any final `missing` and repeat. If every figure stays, compare the hardest one in both directions and name one criterion met and one residual risk.

## Recheck the final export

    python scripts/report_proof.py after final.pdf evidence --docx final.docx
    python scripts/report_proof.py pairs evidence
    python scripts/report_proof.py check evidence --counts 3 4
    python scripts/verify_delivery.py original.pdf final.pdf --work evidence --counts 3 4

Complete final page and figure fields between the first and second commands. Open every pair and actual page before completing `review`. Replace 3 and 4 with **independent counts of comparable figures** before and after, omitting justified `exclude`, `protect` and `protected`. For new writing start at `after` with an initial count of 0 and run the single-export check. Use 0 0 for prose-only work and still inspect each page. Keep rounds separate. Re-exporting either PDF requires a fresh matching evidence folder.

For a revision, the last command binds the records to the exact PDFs. `REVIEW_REQUIRED` asks you to investigate missing evidence, different exports, missing independent counts or invalid records. Inspect each reused occurrence. `RECORDS_MATCH` confirms file identities and completed records only. It cannot certify a figure or prove that anyone looked at it.

## Limits

The collector checks fingerprints, page renders, figures, inventory, pairs and counts. Reusing a raster marked for redraw can be detected even on a different page with another ID. Document changes in crop, annotations and composition. Pixel checks can miss transformations, native objects and misleading answers. Inspect the full visual yourself and seek independent review where needed.

Use `check_content.py` for prose and tables, `compare_reports.py` for whole pages or the [single-figure procedure](visual-quality-checklist.md) for an isolated illustration. If a tool cannot run, do the equivalent checks manually and report any remaining gap.
