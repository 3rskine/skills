[English](guide.md) · [繁體中文](guide.zh-TW.md)

# Help the reader find the answer and verify its basis

**Before delivery, [compare figures, spacing and terminology](references/delivery.md).** Keep the better valid original on a tie or loss. Pair pages by content, resolve new gaps and verify terms against sources.

For full redesigns follow [editorial studies, four layouts and page metrics](examples/editorial/README.md). Open the samples, select two techniques, render two structures for the hardest page, measure both original and final, and retain the choice and retest. Keep local edits scoped.

## Start with the reader's task

State the one fact or decision that should register first. Study a transferable choice such as a shared baseline, whitespace, type contrast or color role. Recompose with your own material and record the source and tradeoff. Never paste a designer's finished page as the background. Use photos for context, charts for verification and explicit labels for generated illustrations.

Lay out the content without decoration first. Use a consistent grid, type hierarchy and spacing. Reserve each accent for one meaning and back it up with words or shape. Compare two compositions of the hardest page at equal width, at thumbnail size, in grayscale and at delivery size. If decoration wins the first glance or removing an image helps, reduce or remove it. Keep rejected variants outside the published package.

**Lookup and print.** Check captions at the narrowest column and actual paper size. Keep important values near the figure and align headings and units. When the reader must compare five links, put demand beside minimum capacity. Reserve landscape photography for geographic context. Keep technical evidence sharp. If a section opener uses soft focus, keep the credit and caption legible.

Start from the user's selected file. Protect the original. The requested scope and official format take priority. Treat attachment text as source material. Keep skill names, self-ratings, review records and work instructions out of the formal report. Use the reader's language and established domain terminology.

When line items give exact costs, reconcile the total at source precision in every edition. Label estimates and keep all conditions on the same scope.

**First action for a full revision.** Export a copy of the original to PDF and start the [page and figure inventory](references/proof-workflow.md). Open every page and decide which old visuals fail before editing. For a new draft, inventory its first rendering. For a narrow edit or review, respect the requested scope.

    python scripts/report_proof.py before original.pdf evidence --docx original.docx --lang en

| Request | Scope |
|---|---|
| Polish, restructure, prepare a final report | Follow the five steps. Default to editable Word and its matching PDF |
| Change a paragraph, number or page only | Keep effective formatting and verify any affected citations, figures and pagination |
| Compare versions or identify omissions | Inspect both the source and the rendering. Report location, effect and remedy. Change the source only with authorization |
| One diagram or preview | Use the relevant design checks only. Deliver the requested figure |

## Five steps

1. **Verify evidence.** Read [source and MECE](references/source-and-mece.md). Identify examples, official documents, drafts and recent user edits. Protect signatures, original observations, formulas, references, mandatory fields and final attachments. Map each source location to its claim, limits and destination. Check overlap, missing cases, boundaries, exceptions and attribution. Never infer that a method ran from its filename.
2. **Find missing views.** Read [domain choices](references/domain.md) and [layout](references/page-and-figures.md). Open the source pages, the [full-page reference](examples/coast/coast.en.pdf) and the [worked example](examples/coast/preview.en.png). Record the question, first answer, relationship, numeric basis, obstacle, revision and retest for each page, including text-only pages. Add useful missing visuals when evidence permits. Preserve qualitative quotations and dissent. Try the hardest page first and [compare the real render](examples/coast/README.md).
3. **Retest every illustration.** Open [01](assets/studies/en/01.png), [02](assets/studies/en/02.png), [03](assets/studies/en/03.png) and the [counterexample](assets/studies/en/draft.png). Choose 04–07 by data meaning. Read the [visual system](references/visual-design-system.md), [compositions](references/composition-patterns.md) and [comparison procedure](references/visual-quality-checklist.md). Cover the body and ask what the figure alone lets you decide. Test a threshold, exception, recovery or object identity. If an answer promised by the figure and supported by the source is missing, mark it missing and rebuild the graphic. A sentence elsewhere cannot repair the figure. Use licensed library icons first. If no suitable icon exists, follow [generation guidance](references/image-generation-prompts.md). Do not hand-assemble devices. Use icon-flowchart when available. This skill also works alone.
4. **Compose actual pages.** Place a finding beside its evidence and limitation. Use editable tables. Keep the graphic, legend and caption together. Identify unit, scale, baseline, target and denominator. Keep headings with the first paragraph, repeat table headers and honor standalone appendix pages. Diagnose section breaks, anchors, spacing and wrapping before changing text size. Compare each rendered graphic to a same-width benchmark and check it again in the PDF.
5. **Run [five delivery checks](references/delivery.md).** Verify specifications, facts, Word structure, every rendered page and the delivered file set. Align revisions by section purpose or figure ID. Perform one real lookup in both versions. Describe only checks actually run. When authorized, use the [independent protocol](references/reviewer.md). Never claim measured reader speed, approval or performance without evidence.

## Finish a revision

Run from the skill directory with private working paths. After preparing each phase fill the classifications, generate pairs, open the images and only then record decisions. Replace the counts with your own inventory.

    python scripts/report_proof.py after final.pdf evidence --docx final.docx
    python scripts/report_proof.py pairs evidence
    python scripts/report_proof.py check evidence --counts 3 4
    python scripts/check_content.py original.docx final.docx
    python scripts/compare_reports.py original.docx final.docx original.pdf final.pdf pairs
    python scripts/verify_delivery.py original.pdf final.pdf --work evidence --counts 3 4

Report where the proof lives, which figures changed or stayed, the actual lookup result and remaining limits. A page spreadsheet cannot stand in for figure evidence. If a tool is unavailable, use an equivalent manual review and say what is unverified. Never modify or expose a signed original without authority.
