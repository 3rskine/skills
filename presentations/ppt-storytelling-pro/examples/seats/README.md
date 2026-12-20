[English](README.md) · [繁體中文](README.zh-TW.md)

# Should the next event have more seats?

[Editable deck](seats.en.pptx) · [Speaker cues](speaker-notes.md) · [v5 plan](plan.en.json) · [English labels](labels.en.json) · [Builder](../../scripts/build_english.py) · [Draft builder](../../scripts/english_draft.py)

A prior independent run received an event brief, audience, time limit and output request. A maintainer revised it separately. The English pair localizes those designs. It is a design study using fictional data. Both previews are actual desktop exports. There was no separate English blind trial or human timing test.

![Three initial slides on the left and revised slides on the right, locating vacant seats, the roster estimate and a decision rule.](revision.en.png)

## What changed

| Slide | What worked | Problem and repair | Test |
|---|---|---|---|
| 1 | The opening recommends keeping the venue size. | 102 / 120 can look like a folio. Specify people and seats and locate 18 empty seats among the 120. | Six rows each have 17 filled circles and three open squares. 102 ÷ 120 gives 85%. The picture groups by count. |
| 2 | The source notes an assumption of no other roster changes. | Separate the 15 replacements from the gap of 15 between roster and attendance. | 120 − 18 + 15 = 117. Then 117 − 102 = 15. No record identifies who was missing or why. |
| 3 | Test confirmations before expanding. | A roster limited to 120 cannot capture all demand. Record people who still want a place. | The room must fill and people must still be waiting. The pilot has no outcome yet. |

The earlier deck had presenter notes but no comparable v5 plan. The revised source uses [Briefing](../../scripts/briefing.py) and a [three-entry authoring example](author.en.py). Both languages now have an explicit v5 plan for the revised deck. Confirm the interpretation separately from file checks.

## Design sources

- [Nielsen Norman Group on visual hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) informed the dominant occupancy rate and explicit units. A lookup handout might favor a table.
- [Storytelling with Data](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph-yt9xj) prompted alternative displays on the same evidence. Registrations of 150 do not establish concurrent demand for 150 seats. The matrix denominator stays at 120.
- [W3C color guidance](https://www.w3.org/TR/WCAG22/#use-of-color) led to redundant shape, fill and text. A palette change alone cannot demonstrate comprehension.

## Apply to another short briefing

Use fresh outputs. The builder takes the native geometry from the included Chinese deck. It applies the English notes, labels and descriptions to that exact example. Change all project fields and chart relationships for a new subject.

    python -m pip install "python-pptx>=1,<2" pymupdf
    python examples/seats/author.en.py study-plan.json
    python scripts/english_draft.py seats before.pptx
    python scripts/build_english.py seats final.pptx

Export both decks to PDF from the same PowerPoint version. Inspect every comparison PNG, then check the relationship between words and evidence.

    python scripts/proof_deck.py examples/seats/plan.en.json final.pptx final.pdf review --physical
    python scripts/proof_sheet.py final.pdf revision.png --baseline before.pdf --width 820

The proposed route uses 17 + 22 + 16 = 55 seconds with five seconds in reserve. For multiple sources, prediction and reveal, interactive navigation or multiple routes use the [full v5 contract](../../references/presentation-plan.md).
