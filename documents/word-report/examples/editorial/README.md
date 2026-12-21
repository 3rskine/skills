[English](README.md) · [繁體中文](README.zh-TW.md)

# Four editorial layouts for reports

[Editable samples](atlas.docx) · [Word export](atlas.pdf) · [Measured pages](atlas.json) · [Script](../../scripts/page_metrics.py)

## From references to new work

For full redesigns, choose two relevant studies by reader task and open the actual sample PDF. For a new genre, a new aesthetic or on request, explore Pinterest for spread rhythm and Behance for a designer's internal pages and captions. Search by genre plus editorial, spread, case study or information design. Distinguish snippets from images. Use the shipped examples offline. Never search private work, send private files or mix data across jobs.

Log the URL, author or unknown, extent seen, problem, visible technique, estimated proportions, prototype settings, choices, original and revised pages and retest. Only keep a private reference copy when repeated measurement warrants it and reuse permits it. Record a reason for each copy. Ship original layouts and cleared assets. The first three entries below are public Pinterest previews. Curators are not necessarily creators. The rest are Behance project pages. Source proportions are visual estimates. Millimeters and points belong to our own samples.

- [Annual Report Spread Design](https://www.pinterest.com/ideas/annual-report-spread-design/951992836279/) Annual preview. Large numbers mark chapter changes. Page 1 keeps a small locator and spends the strongest color on the 75% ratio.
- [Cole Lauren · Impact Report Inspiration](https://uk.pinterest.com/laurencole8853/impact-report-inspiration/) Impact board. Yellow figures sit along one baseline below a band. Page 1 links cohort, count and rate in 59, 57 and 54 mm columns. Omit decorative icons.
- [Olenamois22 · Annual Report](https://www.pinterest.com/olenamois22/annual-report/) A violet strip below a map joins a spread. Page 3 pairs assumptions and capacity on one sheet so a loose page is still usable.
- [Studio Kosmos · Pride & Poverty](https://www.behance.net/gallery/251953943/Pride-Poverty-Research-Report) Policy. Colored edges index dense pages. Page 4 moves blue labels inside the printable area and drops the cover collage.
- [Market Research Report · Editorial Design](https://www.behance.net/gallery/257651549/Market-Research-Report-Editorial-Design) Market survey. Place names and percentages share an edge, apart from the pink illustrations. Page 2 uses one highlight and direct bar labels.
- [Akshay Kumar Gupta · FED](https://www.behance.net/gallery/253644877/FED-Research-Report-Editorial-Information) Economics. Green notes span roughly a quarter of the visible spread. Page 3 assigns 55/170 of the width to the limit. No industrial photo stands in for test evidence.
- [Muhammad Faishal · Who Decides](https://www.behance.net/gallery/254114977/AI-Foresight-Research-Report-Who-Decides-2025) White paper. Serif headline, magenta marginalia and two-color chart. Page 2 couples a 48 mm figure with 122 mm of interpretation and a limit on inference.
- [CST Ethiopia · Compendium of Cases](https://www.behance.net/gallery/247287277/CST-Ethiopia-Compendium-of-Cases) Cases. Pale contents, a deep blue divider and fine lead rules. Page 4 condenses the divider into a heading so known facts, omissions and action fit together.

## Recipes and limits

1. Annual or management summary. Establish a common denominator before putting three figures on one line. Supply mutually exclusive details and avoid merging periods. Released share is 900 / 1,200 = 75%.
2. Research, survey or thesis. Use a shared zero for category bars, with units, population and limitations by the figure. The lowest rate need not imply the slowest process. Follow academic typography requirements.
3. Engineering, audit or finance. Pair assumptions with the threshold. Align numbers in native tables. Show below, at and above the limit. 120 attempts × 75% = 90. Rework if a reader cannot find the failure action.
4. Policy or qualitative case. A 38 mm label beside 132 mm of text distinguishes facts, gaps and recommendations. Keep interviews attributed and verbatim. Avoid decorative numbers and omit standalone section covers for short documents.

## Measurement and acceptance for every full redesign

Measure the original, prototype the hardest page in two structures with identical evidence and save both renders. Choose using the same lookup task. Remeasure all final pages. Requires Python and PyMuPDF.

    python scripts/page_metrics.py original.pdf --docx original.docx -o before.json
    python scripts/page_metrics.py final.pdf --docx final.docx -o after.json

- Record character-weighted modal size, maximum and their ratio. A large value may be a number. Outlined or scanned text can be unknown. Read nominal section columns and table grids from Word. Check merged cells and auto-fit in the PDF. Median line width and recurring left edges are alignment clues only.
- Union line boxes and embedded image rectangles on an approximately one-point grid. Free layout area excludes both without double-counting. Vector charts and shading do not count as embedded images. Near-white coverage at gray ≥245 does not measure usable space. Footers, page numbers and full backgrounds can distort these signals.
- Inspect blank tails over 28%, internal gaps over 14% of page height, more than 10% of characters below 9 pt and pages without text. These are prompts for review, never a quality score. Check actual pages, grayscale and thumbnails. Repair orphans, clipping, unit drift, detached captions and missing evidence. Record purposeful blank space. Never shrink everything, fill space for its own sake or optimize page count alone.
- The first English study left 30–35% below the content. Page 2 had a small chart. We reset Chinese and English leading to 1.22 and 1.40 respectively, enlarged the plot and aligned folios with a tab stop. Final tails span 18–25% in English and 14–20% in Chinese. Modal type is 12 pt. Page 2 has 16.72% image coverage. These values describe this A4 study only. Required templates prevail.
