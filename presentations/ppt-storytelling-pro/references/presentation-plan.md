[English](presentation-plan.md) · [繁體中文](presentation-plan.zh-TW.md)

# Presentation Plan v5 — the single source of truth

A slide Zoom anchor may set slide_target to an evidence page in the same chapter. The default is the chapter entry. Section Zoom always starts at the entry and covers the entire chapter.

For a short, one-route briefing with one state and one evidence scope per page, [Briefing](../scripts/briefing.py) builds this same v5 structure directly. See [three authored entries](../examples/seats/author.en.py). Each entry needs a literal evidence token outside the headline, a named object in the actual PPTX, a source, limit, script and retest. An illustrative example requires an on-slide label. Leave dependencies empty unless supported. Use the full plan for more complex work. This helper creates no alternative plan format.

Use `templates/presentation-plan.json` as a valid starter (a small linear lesson), `examples/lesson/plan.json` for instruction, and `examples/product-proposal/plan.json` for multi-depth decisions. Replace all illustrative content, IDs and timings with project-specific data. A plan is a design specification, not evidence of successful delivery. The validators use Python 3.10+ standard library.

| Field | Meaning |
|---|---|
| `version` | Integer 5; earlier plan versions are intentionally retired. |
| `brief` | Audience, intent, scope, takeaway, strategy, observable acceptance. |
| `concepts`, `known_concepts` | Concept ID list and initial subset; define/use events must be valid on every route. |
| `contract` | `required_claims`, `required_evidence`, `opening_claims`, `closing_claims` apply to every complete route. Teaching can have an empty opening requirement; decisions should start with essential authorization and rationale. |
| `claims` | Unique `id`, `statement`, `boundary`, `evidence` IDs, optional `parent` claim for argument tree. |
| `evidence` | Unique `id`, `kind` (observed/design/illustration/estimate/reflection/unknown), `source`, `scope`, `boundary`; add original value, locator and assumptions. Same scope must mean genuinely comparable conditions. |
| `mechanism` | `nodes`: id/type/definition/evidence; `edges`: id/from/to/type/meaning/condition/evidence. Empty graph requires `not_applicable` reason. |
| `visual_vocabulary`, `instances` | Vocabulary id/node/meaning/visual/role. Instance id/semantic/page/shape (actual native name); `absent:true` for an intentionally absent answer instance. Same semantic identity can have multiple physical instances. |
| `threads`, `segments` | Thread IDs; segment id/thread/question/answer/test; optional `revises`, `revision` and analogy details. Segment is a conceptual unit, not a physical page. |
| `chapters` | id/pages (contiguous physical IDs)/entry (first page)/entry_claims/question. Required entry claims must be satisfied in the states actually visited, not merely later clicks. |
| `pages` | Physical order, id/chapter/role (required/optional/hub/close/reference), title/clicks/visible_tokens/note_tokens; actual numeric `slide_id` once built. Tokens are literal artifact anchors, not a declaration that every word is visible. |
| `frames` | Globally unique id, page, segment, click (0 then successive states), phase (show/predict/reveal/transfer/recap), focus/say/delta. `claims`, `evidence` cover what this state communicates; label constructed examples with `example_label`. `comparisons` optionally list evidence, `direct`, `attribution`, `changes`. |
| `frames` (continued) | `events` ordered define/use of concept; `visible_instances`, `required_clues`, `withheld_instances`, `bindings` (instance/semantic), optional `operations` (action/instance: introduce/keep/move/transform/exit/reappear), `withheld_text` literal forbidden phrases, `opens`, `resolves`, `closes_threads`. An absent answer and a hidden answer are distinct; test actual visibility. |
| `hubs` | Optional id/page/family/mode_label/zoom (slide/section/summary/link), anchors (chapter/coverage_label), actual `visible_cues`. Hubs in same family share anchor order; distinct depth modes need distinct cues and coverage. |
| `navigation` | Unique id/from/to/kind/label; kind link/slide_zoom/section_zoom/summary_zoom. Native Zoom additionally has ordered `coverage` and `return_to`. Section coverage matches chapter physical range; every reachable covered page has explicit return link. Native Summary Zoom must be verified manually if scanner lacks support. |
| `routes` | id/kind (complete/followup/recovery), limit_seconds, reserve_seconds, required_claims, required_evidence, optional required_pages, initial_concepts, purpose for noncomplete routes. Complete routes also inherit shared contract and thread closure. Follow-up/recovery is not a claim of complete presentation. |
| `visits` (inside route) | Globally unique id/page/ordered frames/seconds (speech + operation + pause exactly once)/say/cue/action/target (next visited page or null). For zoom/link/abort use navigation edge ID. Actions: next, zoom, link, return, abort, stop. Revisit requires return_reason; resume only when actual retained state permits it. An explicit abort is modeled as stack exit for design; verify actual runtime separately. Optional speech_seconds is an estimate. Final visit stops. |

All arrays above belong to one JSON file. Reuse frame IDs across route visits; do not clone frame claims into a parallel contract. A visit's spoken increment may differ from physical slide notes, especially at hub returns. Keep actual visit words in the external presenter playbook; physical notes anchor the canonical full explanation. The plan does not prove that a claimed route's words and screen are sufficient: inspect actual words, screen and conditions. Required route coverage is declarative and must be corroborated by semantic/perceptual QA.

## Single-route and multi-route use

A linear deck needs no hubs or navigation edges; use next and stop. A short route may revisit a hub and show a prefix of its states; coverage, concept ordering and pending threads are checked only on actual visits. A deeper route adds explicitly required claims/evidence and uses the same entries. A chapter-local branch can be declared as a followup with inherited concepts and purpose; it must not be falsely labeled complete. For early-exit paths use an actual explicit link with `abort`, then verify real PowerPoint stack behavior. A declared link is not a native return. Record a safe manual restart if testing is blocked.

Use `scripts/presenter_playbook.py PLAN.json` for readable route inventory and visit scripts. Use `scripts/validate_plan.py` for structural declarations and `scripts/audit_pptx.py DECK --plan PLAN` for actual parts, notes, named visible objects, literal cues, click counts, slide IDs, native Slide/Section Zoom targets and explicit links. See checks.md for manual gates and limitations.

## Speaker cues and actual IDs

    python scripts/presenter_playbook.py PLAN.json --deck DECK.pptx --lang en --out cues.md

Select en, zh-TW or auto for headings. Supply a localized plan for the actual speech. The optional deck is checked before reading the physical slide IDs. Use a new output file. When the deck is unavailable, undeclared IDs remain unassigned.
