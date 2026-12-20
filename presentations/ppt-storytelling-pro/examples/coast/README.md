[English](README.md) · [繁體中文](README.zh-TW.md)

# A 90-second decision briefing for the tide network

[Editable PowerPoint](coast.en.pptx) · [Four-slide preview](preview.en.png) · [v5 plan](plan.en.json) · [Speaker cues](speaker-notes.md) · [Builder](../../scripts/build_english.py) · [Labels and alt text](labels.en.json)

Which site should the duty supervisor inspect first? What would count as success on the next run? All readings are fictional. Every dot, tick, bar and equation is editable in PowerPoint. The linear route includes notes.

![Of 360 readings, 300 were on time. One example explains the deadline. South accounts for 36 of 60 late arrivals. The next batch needs 24 more on time.](preview.en.png)

## Compare two openings

![Actual exports. A gives three indicators equal weight. B separates 300 on-time circles from 60 late squares within the same population.](revision.en.png)

A works for an analyst checking familiar indicators. B helps a new supervisor understand how complete delivery can still miss the deadline. It keeps the 90% criterion visible and defers the exact required count until the closing calculation. A standalone approval screenshot would need the criterion, actual count and gap together.

| Slide | What the viewer can find | Test |
|---|---|---|
| 1 | Late readings within one cohort | Ten rows of 30 circles and two rows of 30 squares. Even without color, 300 ÷ 360 gives 83.3%. Avoid this matrix when individual IDs matter. |
| 2 | Seven elapsed minutes versus five minutes late | From 09:00 to 09:02 takes two spaces. Five more take us to 09:07. Exactly 120 seconds counts. One hypothetical reading cannot describe the rest. |
| 3 | Where to start | Each site expects 120. Counts are 0, 24 and 36. Zero has no fake length. The late cohort uses 36 ÷ 60. The rate for South alone uses 36 ÷ 120. Cause remains unknown. |
| 4 | Retest criterion | Return to the dark opening background. With the same three sites, cohort and clock, 324 − 300 = 24. The improvement is required, its feasibility unproven. |

## What the design studies changed

- [Penn State's assertion–evidence approach](https://www.assertion-evidence.com/) informed the sentence headlines. Read titles alone, then cover them and find the evidence.
- [Duarte's examples](https://www.duarte.com/blog/perfect-your-slide-design/) and [glance test](https://www.duarte.com/resources/guides-tools/the-glance-test/) prompted two openings. Check focus at thumbnail size and legibility in projection. A thumbnail cannot measure human reading time.
- [Storytelling with Data](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph-yt9xj) prompted direct counts, a nearby fraction and an explicit zero.
- [ONS annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations) and the [time-band example](https://www.ons.gov.uk/visualisations/dvc0002/02-band/index.html) informed the interval. Position is proportional to elapsed minutes.
- [W3C color cues](https://www.w3.org/TR/WCAG22/#use-of-color) and [PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) informed redundant shape and text cues, titles and named groups. Inspect reading order separately.

These original examples include no external templates, screenshots or proprietary artwork.

## Rebuild and check

Use Python 3.10+, python-pptx 1.x and Arial. The English builder applies named English runs, descriptions and notes to the included editable geometry. Run from the skill root with fresh paths.

    python -m pip install "python-pptx>=1,<2" pymupdf
    python scripts/build_english.py coast new-briefing.pptx
    python scripts/english_draft.py coast opening-a.pptx
    python scripts/validate_plan.py examples/coast/plan.en.json
    python scripts/audit_pptx.py new-briefing.pptx --plan examples/coast/plan.en.json --physical --compact

Export both decks to PDF with the same application. Only the four-slide B deck has the full speaking plan. The A deck is a one-page layout comparison.

    python scripts/proof_deck.py examples/coast/plan.en.json new-briefing.pptx new-briefing.pdf review --physical
    python scripts/proof_sheet.py new-briefing.pdf opening-pair.png --baseline opening-a.pdf --pages 1

Changing the counts also changes the marks, headline, script, choice and assumptions. Recompute them together. The English and Chinese previews are actual desktop exports. The planned 19 + 23 + 24 + 24 seconds have not been timed with a speaker. Audience comprehension and screen-reader performance remain unmeasured.
