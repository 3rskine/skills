[English](page-and-figures.md) · [繁體中文](page-and-figures.zh-TW.md)

# Page composition for a reader task

## Decide what the reader will do

Export the original with the same renderer and inspect every page, including the existing captions and tables. Anchor by page **and** section. Keep a row for each page recording the question, first visible answer, evidence for comparison, obstacle, concrete change, test and any protected area. This inventory does not require manual page breaks.

- **Look up a value.** Put the conclusion, unit and comparison basis early. Use editable native tables for precise values. Align precision and denominators. Use a chart for a trend, constraint or relationship worth seeing.
- **Trace a route.** Draw actual data flow, operating order, devices, model dependencies and branch conditions. Replace generic boxes or missing diagrams when evidence supports the relationship.
- **Locate a mechanism.** Use a map, topology, cross-section or original context. Keep a landmark and matching scale across states or mark the drawing schematic. Pair a zoom with the location in its original context.
- **Choose.** Compare candidates against common criteria and show limits and trade-offs. Draw a decision tree only for real thresholds. One clear sentence can suffice.
- **Judge every existing graphic.** Keep, adjust, redraw, merge or split according to the promise, labels, recognizable features and size in the document. Preserve evidence and record the mapping even for merges and splits.

## Technical diagrams

Components have recognizable icons. Arrows carry data, scores or signals. Provide a previewable, embeddable image in the requested format and an editable source when needed.

### Confirm the working process

1. Consult the released code, settings, run logs or authoritative document selected by the user. Read the old diagram and caption. Match visual qualities independently from technical facts. Explain consequential corrections to the source diagram.
2. List inputs, core operations, independent paths, joins and outputs. Verify direction, endpoints, provenance, execution order and weights. Connect helpers, settings or pre-existing results only where consumed. Leave unsupported relationships unresolved.
3. Trace every meaningful input to output. Show dependencies, split and merge points with distinct icons and directed lines. A score table can supplement this topology. Parallel work must remain parallel.

### Inventory opportunities before drawing

Check text pages and attractive pages alike. Plan new writing by section, then inspect each rendered page. For local edits cover the requested scope and its effects. Record page and section, question, visual or textual obstacle, proposed figure with evidence, reason to add, redraw, keep or skip, action and observed result. Repeat at final pagination, including new pages. Resolve missing branches, values and captions detached from their figures.

### Find assets by component

1. **Search professional icon sites first.** For each new or replacement pictogram, actually search [Magnific Icons](https://www.magnific.com/icons), [Tabler](https://tabler.io/icons), Flaticon, Icons8, SVG Repo or a relevant specialist library. Try Chinese and English synonyms and concrete visual features. Open the item page, inspect distinguishing traits, family, size, author, reuse terms and attribution. Verify rights from the source. Use an appropriate available asset and preserve required credits. Respect instructions to keep a supplied original.
2. If suitable, usable assets are unavailable, inaccessible, unclear in rights or inconsistent in style, **use an image generation tool** for the missing object. Keep the lookup, failed candidates, prompt and selected result. Disclose an unavailable tool and outstanding gap. Never improvise icons from Python, Pillow, Matplotlib, hand-drawn SVG paths, Unicode or programmatic primitives. Code can place genuine assets, labels, connectors, charts and guides.
3. For each page and component retain search terms, candidate, source URL, creator, terms, credit or generation record. For a GPU try graphics card, GPU and 顯示卡. A card outline and recognizable hardware details can carry the concept. Abstract processes may use familiar analogies with an explicit name such as model training.
4. Check peer categories for overlap, omissions and justified shared membership. Use distinct silhouettes for different roles, consistent symbols for repeated roles, readable names and official terminology.

### Default appearance

Use a very light surface such as `#F1F3F4` and dark text and slim arrows such as `#25313A`. Start with blue `#337FAC` and light blue `#C0DFF3`. Reserve restrained teal for joins. Put names below lightly filled, independent icons, parameters on a second line and short action labels adjacent to their edges. Group only real shared tools or configurations with a pale sage frame such as `#E1EBD8` and `#86A96C`. Match the benchmark's scale, spacing and amount of fill to the actual route. Follow the template for title, caption and typography. Keep formal names intact and use Traditional Chinese for a Chinese audience unless directed otherwise.

### Preserve information through a redraw

Inventory entities, directions, parameters, states, warnings and sources before editing. Check the silhouette at thumbnail size, then labels and routes at printed width. Hide color and labels briefly to test role recognition. Reconcile every arrow, word and number against the source. Fix generated spelling, swapped paths or missing arrows before delivery. A polished original can still conceal the longest span or smallest spare capacity. Solve the reading obstacle on the same evidence and keep any original advantage. Test both using the [visual checklist](visual-quality-checklist.md).

## Word layout

- Build native heading levels, numbering, indents, searchability and editable prose. A starting point for body spacing is 4–6 pt after a paragraph. Add more separation between groups than within them, then inspect the export.

### Traditional Chinese formal reports: levels and indents

Follow the template or organizer rules first. Without them, use these defaults for zh-TW formal reports (competition reports, proposals, official-style documents):

Positions are measured in cm from the inner edge of the left margin, so they equal Word's left indent. "Number" is where the number or first line starts; "text" is where wrapped lines align (Word's left indent). The difference is the hanging indent. At 12 pt one Chinese character is about 0.42 cm.

| Level | Number | Number at | Text at | Right indent | Size | Bold | Space before |
|---|---|---|---|---|---|---|---|
| Cover title | — | centered | — | — | 20 pt | yes | — |
| 1 | 壹、 | 0 | 1.13 | 0 | 16 pt | yes | 12 pt |
| 2 | 一、 | 0 | 0.85 | 0 | 12 pt | yes | 8 pt |
| 3 | （一） | 0.85 | 2.12 | 0 | 12 pt | yes | 4 pt |
| 4 | 1. | 2.12 | 2.97 | 0 | 12 pt | yes | 4 pt |
| Lead (right after 壹、) | — | 0.85 (first line, 2 characters) | 0 | 0 | 12 pt | no | 2 pt |
| Body | — | text position of the latest heading | same | 0.4 | 12 pt | no | 2 pt |
| Bullet | • | text position of the latest heading | +0.5 | 0.4 | 12 pt | no | 2 pt |
| Sub-bullet | ◦ | parent bullet symbol +0.5 | own symbol +0.5 | 0.8 | 12 pt | no | 2 pt |

Type the numbers as text rather than Word auto-numbering so the indents are exact, with no tab between number and heading. Use 0 pt after, single line spacing, and justify body text and bullets.

See [examples/zh-tw-levels](../examples/zh-tw-levels/README.md) for the good and bad samples. Check the result with `python scripts/check_zh_levels.py report.docx` and fix the paragraphs it lists on FAIL.

- **Hanging indents.** Wrapped lines align with the first character after the number, never with the number. Never align with spaces or full-width spaces.
- **Lead paragraphs.** Indent the first line of each section's lead paragraph by 2 characters, justified.
- **Split long paragraphs.** A paragraph of more than about four lines with several claims becomes a bold sub-heading plus bullets, one sentence each. Leave single sentences as indented body text. Never format a whole sentence as a bold heading.
- **Fonts.** Chinese in DFKai-SB (標楷體) or the template font; Latin text and digits in Times New Roman, set separately in the East Asian and ASCII font slots. Use only three sizes: 20/16/12 pt.
- **Mixed text.** Keep digits, units, file and program names half-width; use full-width punctuation in Chinese sentences. Keep expressions such as `e^-1` from breaking at line ends; rewrite as exp(−1) if needed.
- **Trap: indents not taking effect.** Template paragraphs often carry character-unit indents (leftChars, firstLineChars, hangingChars on w:ind) that override centimetre values. Clear them before setting centimetres, then export to PDF and confirm each level steps in.
- **Check.** In the PDF, confirm on every page that each level has the same indent, wrapped lines align with text, no heading is stranded at a page foot and every section uses the same format.
- For a large bottom gap check manual breaks, sections, page break before, chains of keep-with-next, keep-lines-together, unsplittable rows, fixed heights and image wrapping. Protect intentional standalone forms. Preserve readable space.
- Squares and line-break arrows in the margin can be nonprinting marks. Inspect the PDF and list definition before changing pagination.
- For multiple examples use a short centered label, consistently sized image, numbered caption and source, then left-aligned interpretation. When explaining a method, connect an original, the same specimen enlarged, and an explicit schematic.
- Preserve aspect ratio and evidence. Set table width to the text area, adjust columns and padding before shrinking text, and avoid one-character wraps in numbers, names and email addresses. Inspect at print size.
