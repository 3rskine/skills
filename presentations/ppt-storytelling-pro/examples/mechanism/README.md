[English](README.md) · [繁體中文](README.zh-TW.md)

# Multi-frame visual semantics: signal classification

Original synthetic example. See the [Go player-identification design walkthrough](go-player-identification.md) for the real-world communication problem that inspired this public analogue. [Editable PPTX](mechanism.pptx) · [Rendered contact sheet](contact-sheet.jpg) · [Builder](build.py).

| Frame | Diagnosis / decision | Transferable method |
|---|---|---|
| 1, intentional bad example | Two rows with the same green box but ambiguous meaning. | A shape must not silently change between tool and output. |
| 2–3 | Define the raw measurements, then introduce the encoder and its output. | Separate input, processing and representation. Teach the visual vocabulary before using it. |
| 4 | Label and loss are a separate supervision path. | Show the feedback loop only during learning. Never equate ground truth with a prewritten embedding. |
| 5 | Both inputs use the same encoder role, label the two uses as shared weights. | Distinguish reference/unknown data from the learned representation; explain what is fixed. |
| 6–7 | Maintain the scale and neutral query, then reveal distances. | Predict → evidence → answer → transfer. The unknown must not acquire answer color before comparison. |

The numbers on the last two slides are deliberately fictional. A one-dimensional distance example is not the actual representation or evidence of model accuracy. A real study needs a separately labeled measured experiment with scope, metric, source, and limits. To test understanding, change query to 3, and ask why A is now closer. If the example used a decision threshold, define that threshold separately. Frames are physical slides, not native animation states. No claim of live Zoom, Morph or human comprehension.

Builder uses python-pptx and Pillow; all vectors, shapes and source illustration are original. Rebuild also creates the visual workshop.

[Editable Traditional Chinese edition](mechanism.zh-TW.pptx) · [Actual export](preview.zh-TW.png). Install lxml and run the following command from the skill directory to apply the [reviewed translations](labels.zh-TW.json) to the same editable objects.

    python scripts/build_zh.py mechanism new-mechanism.pptx
