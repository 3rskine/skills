[English](go-player-identification.md) · [繁體中文](go-player-identification.zh-TW.md)

# Case study: explaining Go player identification

This technical-storytelling reference originates in the author's iterative work on a Go player-identification presentation. The public case below is a newly written, abstracted design walkthrough: it preserves the communication problem and the general mechanism, not the original contest deck, team identity, records, rankings, model weights, experimental settings, or artwork. It is not a verbatim before/after transcript or a claim that a particular presentation change was independently measured.

## What the audience must understand

Given a game record with an unknown player identity, explain how a model can represent playing behavior and compare that representation with known references. The audience might be a technical judge who understands machine learning but has never studied Go. Before discussing accuracy, establish the task, the data, the model output and the comparison. Do not assume the audience knows what an embedding is.

| Communication problem | Design decision | Why it matters |
|---|---|---|
| A technical architecture diagram introduces every component at once. | Start with an unknown game record, then expose inputs, encoding and comparison separately. Reassemble the complete mechanism afterward. | The audience can follow the dependency order rather than decode the whole model. |
| A single box can ambiguously mean the encoder or the embedding. | Keep the encoder glyph stable; assign a distinct representation form to the embedding. | The tool never becomes its output. |
| Training labels and inference inputs look interchangeable. | Separate the learning phase (known identity informs supervision) from the use phase (unknown identity is inferred). | The diagram does not imply access to the answer at inference time. |
| A reference game and a query game use different colors or inconsistent transformations. | Use the same encoder role and representation vocabulary wherever the method actually shares them. Mark the query neutral until evidence supports an identification. | The visual semantics match the mechanism, and the answer is not leaked. |
| A result appears before the audience understands what is being compared. | Add a small, explicitly fictional prediction/reveal example with one change at a time. Then show actual experiments only if their data and conditions are available. | The audience learns the method without mistaking a teaching analogy for evidence. |
| A presenter cannot finish the deep technical explanation under time pressure. | Establish the task, method, result (if available) and limitation in a standalone summary; drill into model or comparison details only when necessary. | A shorter route retains the research message rather than simply skipping random pages. |

## Planning the explanation

1. **Task:** contrast known reference game records with an unknown query record.
2. **Mechanism:** record → encoder → representation. Keep training supervision separate from inference; confirm the actual architecture and comparison rule from the source before depicting details.
3. **Comparison:** establish reference representations and query representation, then explain the comparison and resulting identity hypothesis. A nearest-reference demonstration is an example, not a claim about the competition's precise classifier.
4. **Evidence:** present measured evaluation with split, population, metric and limitation; if not supplied, explicitly leave results unknown.
5. **Playback:** retain stable object identities across frames, reveal only the new relation, and return to the complete mechanism when the audience is ready.

**Acceptance questions:** Can a viewer distinguish a record, encoder and embedding? Can they explain why the known labels belong to learning rather than the unknown query? Can they explain what would change if another query were introduced? Can they separate illustrative comparisons from evaluation evidence?

## Public visual companion

The [signal-classification teaching deck](README.md) is an original synthetic analogue of these communication problems, with editable diagrams, distinct visual vocabulary, staged learning/use, and a neutral-query prediction followed by a reveal. It is not a reproduction of the original Go competition slides.

The [Fieldwork proposal](../product-proposal/README.md) demonstrates a different application of the same principles: complete decision coverage at three speaking depths. Use the appropriate narrative rather than imposing a management proposal structure on a research presentation.

For the full trace of anonymized source snapshots, documented failures and human-supervised comparisons, see the [Evolution Showcase](../evolution/README.md).
