[English](README.md) · [繁體中文](README.zh-TW.md)

# Nearest is a ranking, acceptance is a decision

[Editable lesson](lesson.pptx) · [Six frames](lesson.jpg) · [v5 plan](plan.json) · [Presenter cues](speaker-notes.md) · [Original builder](build.py)

![A teaching sequence on the same number line](lesson.jpg)

The audience already knows a number line. Keep A at 2 and B at 8. Change the query, announce or retain a rule, allow a prediction, then show distances. This is a synthetic one-dimensional teaching problem. It offers no measurement of model quality.

| Frames | Hidden-next question | Evidence after the reveal |
|---|---|---|
| 1–2 | Which reference is closer to 7? | Distances to A and B are 5 and 1. B is nearer. |
| 3–4 | Does a nearer reference guarantee acceptance for 4.5 under a limit of 1.5? | The shortest distance is 2.5. Defer even though A is closer. |
| 5–6 | What if the reading is 3.5? | The distance to A equals 1.5. Equality passes the inclusive rule. |

Now replace “at most” with “less than”. A different answer using the same numbers is a useful transfer test. The example gives no tie rule. A planned 79 seconds is separate from a live rehearsal.

## Verify or adapt

Run the following from the skill directory. The [starter](../../templates/presentation-plan.json) matches this lesson. Use a copy of the original builder directory for edits because `build.py` writes the deck next to itself.

    python scripts/validate_plan.py examples/lesson/plan.json
    python scripts/audit_pptx.py examples/lesson/lesson.pptx --plan examples/lesson/plan.json --physical --compact
    python scripts/presenter_playbook.py examples/lesson/plan.json --deck examples/lesson/lesson.pptx --lang en

To rebuild the Traditional Chinese edition install lxml and run `python scripts/build_zh.py lesson lesson-copy.pptx`. Both editions use the same shape names, thresholds and visit order. Check projection, comprehension and pacing separately.
