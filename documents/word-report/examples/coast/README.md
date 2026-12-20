[English](README.md) · [繁體中文](README.zh-TW.md)

# A two-page report the duty supervisor can verify

[Editable report](coast.en.docx) · [Desktop Word PDF](coast.en.pdf) · [Source](build.py) · [Vector diagram](transmission.en.svg) · [Icon license](Tabler-LICENSE.txt)

All station data are fictional. The reader must choose the first station to inspect and state the next acceptance criterion. Reuse the layout with fresh evidence.

![Page one reconciles 300 on-time readings and a gap of 24. Page two shows the offline path and the 120-second boundary.](preview.en.png)

## Divide the decisions between pages

| Reader question | Placement | Verifiable answer |
|---|---|---|
| Why did complete delivery miss the on-time target? | Open with the denominator, deadline and result. Recalculate from the editable table. | All 360 arrived. Only 300 arrived on time. The network needs 324, a gap of 24. |
| Will inspecting the worst site guarantee a pass? | Separate percentages and late counts. Label the network scope. | The site accounts for 36 of 60 late readings, or 60%. The cause and attainable recovery remain unknown. |
| When does the clock start after a disconnect? | Put the recovery route above mutually exclusive outcomes for one reading. | A 09:00 sample first received at 09:02 is on time. At 09:07 it is five minutes late. Retries count once. |

## Hide the prose and test the figures

| probe | finding | review |
|---|---|---|
| Is the 90% line a pass mark for every site? | visible | The label assigns the target to the network. The bars show site comparisons. |
| Can the offline queue write straight to storage? | visible | On reconnection the queued sample returns to the receiving service. Only that service writes to storage. |

Temporarily hide the reconnection condition. If a reader can no longer tell when to send, record `missing`, repair the path and repeat. Replace these sample observations with your own.

## From first export to release

[First editable export](first-export.en.docx). Export it with the same desktop Word as the final. From the skill directory run

    python scripts/check_content.py examples/coast/first-export.en.docx examples/coast/coast.en.docx
    python scripts/compare_reports.py examples/coast/first-export.en.docx examples/coast/coast.en.docx first-export.en.pdf examples/coast/coast.en.pdf first-final

Inspect the table captions, 100% eventual delivery, the 300 numerator and the timing examples against the same underlying rows. The English examples are localized editions of the design exercise.

![First and revised Word exports. Compare the right tab stop, spacing between the percentage and late count, and scale.](revision.en.png)

The default header includes a center tab that can intercept a new right tab. Use a controlled paragraph style and a single right stop at text width. Retain PAGE and NUMPAGES fields. On both pages compare the right label and page numbers with the right edge of the table. Check inherited stops in protected templates.

The first bar's 100% could run into 0. Shorten the plot, separate the numeric columns, recalculate all bar lengths from 0 to 100% and move the 90% guide accordingly. Reconcile 100% and 0, then 70% and 36 against table 1. Leaving the guide fixed would change its meaning.

## Reusable design decisions

| Source | Application | Boundary |
|---|---|---|
| [GOV.UK tables](https://design-system.service.gov.uk/components/table/) and [layout](https://design-system.service.gov.uk/styles/layout/) | Use bars to compare and a native table for exact amounts, right-aligned values and a distinct total. | Measure the actual paper width. |
| [FT vocabulary](https://ft-interactive.github.io/visual-vocabulary-templates/) and [Datawrapper text](https://www.datawrapper.de/blog/text-in-data-visualizations) | Common zero, labels beside marks and scope in the caption. | Use time for trends and attributed text for quotations. |
| [ONS annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations) | Keep the target label distinct from data labels. | Different targets require individual reference marks. |
| [Word accessibility](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-everyone-with-accessibility-assistant) and [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/) | Native headings, headers, captions, alternative text and a prose explanation. | Test reading order, assistive technology and PDF tags separately. |

## Reproduce and transfer

Start with the hardest page and one reader question. Compare two layouts on traceability, exceptions, label legibility and fidelity. Interview evidence may need side-by-side quotations and contrary views, without invented counts.

    python -m pip install python-docx resvg-py pymupdf
    python examples/coast/build.py new-report.docx --lang en
    python scripts/check_content.py examples/coast/coast.en.docx new-report.docx
    python scripts/compare_reports.py examples/coast/coast.en.docx new-report.docx examples/coast/coast.en.pdf new-report.pdf comparison

Export the new report before the last command. A different font or host may change line breaks. The second page uses [Tabler](https://tabler.io/icons) by Paweł Kuna under the [MIT license](Tabler-LICENSE.txt). Keep measured photos, signatures and official forms intact.
