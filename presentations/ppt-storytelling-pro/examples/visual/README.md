[English](README.md) · [繁體中文](README.zh-TW.md)

# Single-frame design workshop

[Editable PPTX](visual-workshop.pptx) · [Rendered contact sheet](contact-sheet.jpg). Four original synthetic teaching slides, not templates for every deck.

- P1 → P2: equal rows obscure the result. Define the dominant number, separate unit and condition, retain supporting formula, use a low-frequency contextual illustration. The 10 hours are estimated workload, not measured time saved.
- P3 → P4: equal rectangles require mental comparisons. Use a common zero baseline and consistent scale; emphasize just the relevant bar and put the unit beside each value. TIF: conclusion, implication, fact. Investigate Type C first; no claim that intervention works.
- `assets/context.png` is an independent, programmatically made illustration, not an actual workplace photo. `blur-8/16/28.png` are candidates, with saturation 0.65, dark overlay 52%, feathered edges. Select based on contrast and first-glance testing, not a fixed blur radius. The shown 16px setting is a design choice.

Rebuild via `python examples/mechanism/build.py` (python-pptx, Pillow). No third-party images. Review at full scale and in contact sheet; no real user study is implied.

[Editable Traditional Chinese edition](visual-workshop.zh-TW.pptx) · [Actual export](preview.zh-TW.png). Install lxml and run the following command from the skill directory to apply the [reviewed translations](labels.zh-TW.json) to the same editable objects.

    python scripts/build_zh.py visual new-visual-workshop.pptx
