# A 90-second decision briefing · 潮位觀測網

[Editable PowerPoint](coast.pptx) · [Four-slide preview](preview.png) · [Presentation Plan v5](plan.json) · [Speaker cues](speaker-notes.md) · [Builder](build.py)

**Audience decision.** Which station should the duty lead inspect first, and what would count as success on the next run? The readings are fictional. All four slides, including the dots, time axis, station bars and arithmetic, use editable PowerPoint objects. This is a short linear route with notes, no navigation menu.

![Four frames. Of 360 received observations 300 arrived in time. One record illustrates the cutoff. The south station accounts for 36 of 60 late records. The next comparable run needs 24 more timely arrivals.](preview.png)

## Before choosing a layout, compare two openings

![Two real renders. A puts three percentages on an equal footing. B emphasizes 83.3 percent, rendering the 300 timely arrivals as circles and the 60 late arrivals as squares.](revision.png)

A suits a returning analyst checking three known indicators. For a new duty lead it leaves a missing step. Why can the number received look perfect while service falls short? B shows that each late arrival belongs to the same cohort. Its cost is that the exact target count moves to the close. Keep the 90% criterion visible on slide 1. If the audience needs a single screenshot for approval, combine criterion, actual count and shortfall on that screenshot. Do not require a later slide to complete a standalone decision.

## 實際修訂與重看方式

| 頁 | 要讓觀眾當下做的事 | 視覺取捨和可查結果 |
|---|---|---|
| 1 | 找出同一批讀值裡的逾時部分 | 標題直接說明收齊和逾時並存。每列 30 筆，10 列圓點、2 列方點。遮色後仍有形狀和數字。300 ÷ 360 為 83.3%。這種矩陣不適合逐筆識別或大量記錄。 |
| 2 | 說清楚 7 分鐘和 5 分鐘的差別 | 將「何時算逾時」改成具體時間。09:00 到 09:02 占兩格，09:02 到 09:07 占五格。第 120 秒仍算準時。單筆假設不能用來推斷其他讀值。 |
| 3 | 決定先查哪一站 | 三站各應收 120 筆，零值只標 0，沒有假長度。逾時數為 0、24、36。六成指 36 ÷ 60。若要說南堤自己的逾時率，則是 36 ÷ 120。尚無故障原因的證據。 |
| 4 | 確認複測條件 | 回到開頭的深底，以 324 − 300 ＝ 24 結尾。三站仍各應收 120 筆時，先查南堤並沿用相同期限。尚未證實可以改善 24 筆。 |

## What the design studies changed

- [Penn State's assertion–evidence approach](https://www.assertion-evidence.com/) informed the full-sentence headlines and the choice of one defensible piece of evidence per slide. Read just the four titles, then cover each title and look for the evidence behind it.
- [Duarte's slide examples](https://www.duarte.com/blog/perfect-your-slide-design/) and [glance test](https://www.duarte.com/resources/guides-tools/the-glance-test/) informed the opening comparison. Inspect the reduced view for competing focal points, then inspect the full projection for small type. A thumbnail inspection gives no human reading-time result.
- [Storytelling with Data's redesign](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph-yt9xj) compares alternative displays for different questions. Keep the station counts beside the marks. Show the relevant fraction next to them. Preserve the zero.
- [ONS annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations) and the [ONS time-band example](https://www.ons.gov.uk/visualisations/dvc0002/02-band/index.html) inspired the directly annotated timing interval. The positions are proportional to elapsed minutes. An equally spaced set of milestones would convey a different relationship.
- [W3C use of color](https://www.w3.org/TR/WCAG22/#use-of-color) and [PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) informed the paired shape and text cues, title placeholders and named groups with descriptions. Inspect object order in the target application before claiming assistive-technology support.

These are original materials. The sites above supplied design principles. Their screenshots, templates and proprietary artwork are not distributed here.

## Rebuild and verify

Run from the skill root. Building requires Python 3.10+, python-pptx 1.x, Microsoft JhengHei and Arial for matching display. The included PPTX can be opened directly.

    python -m pip install "python-pptx>=1,<2"
    python examples/coast/build.py new-briefing.pptx
    python examples/coast/build.py opening-a.pptx --alternate-opening
    python scripts/validate_plan.py examples/coast/plan.json
    python scripts/audit_pptx.py new-briefing.pptx --plan examples/coast/plan.json --physical --compact
    python tests/test_coast.py

The optional second build produces the standalone A opening. Its single slide is for layout comparison only. The four-slide speaking plan applies to the complete B briefing. Export both to PDF using the same application, then inspect the two openings together.

    python -m pip install pymupdf
    python scripts/proof_sheet.py new-briefing.pdf opening-pair.png --baseline opening-a.pdf --pages 1

The builder is deliberately specific to the given data. Changing station counts also changes the grid, titles, script, decision and assumptions. Recompute those together. The sample test checks the distributed deck and includes deliberately altered geometry. The previews were exported by desktop PowerPoint. The planned 19 + 23 + 24 + 24 seconds have not been timed with a live speaker. Neither comprehension nor screen-reader behavior was tested with users.
