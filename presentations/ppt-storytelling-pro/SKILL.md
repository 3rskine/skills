---
name: ppt-storytelling-pro
description: Design, audit, revise, reconstruct and deliver understanding-first presentations, editable PPTX decks, storylines and speaker notes. Use for proposals, research, competition reports, technical explanations, teaching, visual storytelling, and interactive PowerPoint. Build evidence-backed MECE arguments, audience understanding states, visual vocabulary, and complete playback routes at appropriate depths; verify the actual deliverable.
metadata:
  version: '1.0.0'
  methodology: Logic-First Presentation (LFP)
---
# PPT Storytelling Pro

**Don't just generate slides. Engineer understanding.**

Easy for the audience to absorb, easy for the speaker to explain, worth remembering. A presentation is a sequence of audience judgments, not a collection of pictures. Design the minimum complete communication first; deepen it only to answer consequential questions. A five-minute talk is not necessarily five slides. Native interactions are tools, not objectives.

## Choose scope, then execute

| Request | Required work |
|---|---|
| Outline/script | L1–L3 and content QA; no deck unless requested. |
| New deck/major redesign | L1–L6; build one integrated Presentation Plan, then actual artifact. |
| Audit/compare | Start L6 with actual sources, deck, notes and routes; diagnose root layers, do not make unrequested edits. |
| Local edit | Freeze protected content, use L5–L6; trace impact on states, notes, thumbnails and routes. |
| Reconstruction | L4–L6 plus the reconstruction reference; editable objects, visible/inferred/unknown distinction. |

Use the latest user constraints and authoritative source; do not reuse obsolete facts or examples as project data. Ask only for material missing information. Pause for outline approval only if explicitly requested. English is the canonical skill language; audience language governs the deliverable. Record design choices and unresolved uncertainty.

## One workflow, one plan

Read each playbook before working its layer. The worksheets in `templates/` are optional thinking aids, not independent contracts. The **only machine-readable plan for new work** is [Presentation Plan v5](references/presentation-plan.md), instantiated from [the starter](templates/presentation-plan.json) or a completed example. It owns the IDs, evidence, claims, concepts, physical order, states, navigation, visit scripts and time budgets for *all* depths. No parallel depth manifest, legacy schema or separate route truth. For a short/simple job keep the plan proportional; do not fabricate mechanism nodes, questions or animation to fill fields. The six layers have feedback loops; revise the source of a defect and regenerate dependent work.

| Layer | Decision and output |
|---|---|
| [L1 Audience & intent](playbooks/01-intent.md) | What must this audience know, judge, remember or authorize? Establish shared minimum contract, audience prerequisites, constraints, grading and route budgets. |
| [L2 Logic & evidence](playbooks/02-logic.md) | Which claims are legitimate? Build argument and evidence trees, complete mechanism graph when applicable, evidence ledger and explicit boundaries. |
| [L3 Narrative & understanding](playbooks/03-story.md) | How will their understanding change? Natural questions before page order, analogy, segment/frame decisions, entry pages, complete routes, common close. |
| [L4 Visual language](playbooks/04-visual.md) | How will they see the reasoning? Whole-deck vocabulary, cross-state continuity, semantic composition, typography, purposeful visuals, comparison and visual QA. |
| [L5 Presentation engineering](playbooks/05-powerpoint.md) | How does the presentation actually play? Editable elements, state lifecycle, slides/sections, links/Zoom, cues, time, exits and revisits. |
| [L6 Evaluation & refinement](playbooks/06-qa.md) | Can a reviewer verify it? Evidence, structural/semantic/perceptual QA, each route, real playback, newcomer understanding, regression and delivery. |

## Non-negotiable design rules

P0 truth, rights, scope and explicit requirements > P1 mechanism, evidence and understanding prerequisites > P2 continuity and correct playback > P3 cognitive load and time > P4 decoration. Do not solve a higher-layer defect with lower-layer polish. Report unavoidable conflicts. MECE partitions reasoning, not necessarily speaking order. A decision entry must contain enough claim, basis, qualification and consequence to be independently useful at its promised depth. Necessary context and safeguards cannot be hidden in optional detail. Prefer chapter-local evidence, not a generic end appendix. Compare simultaneously if simultaneous comparison is needed; split into states only when it changes understanding. No fixed slide count, card template, mandatory quiz, or universal dual hub. Every extra frame must earn its time. If time changes, preserve the minimum contract or explicitly state what cannot be decided.

## Execution and gates

For a complete deck, use one plan with explicit state and visit IDs. Run:

```sh
python3 scripts/validate_plan.py PATH/plan.json
python3 scripts/audit_pptx.py PATH/deck.pptx --plan PATH/plan.json
python3 tests/run_all.py
```

See [checks and boundaries](references/checks.md). The plan validator checks declared structure; the artifact scanner checks actual OOXML, literal anchors, links and Zoom destinations, not what a human sees or real runtime behavior. Review each actual frame, spoken cue and route independently. For public distribution also use `python3 scripts/audit_public_assets.py` and the [publication checklist](docs/publication.md). Never infer rights from hashes. No invented human reviewer, real playback or timed rehearsal. Any required failure/blocker precludes a full-pass claim. Deliver usable files and distinguish pass, fail, blocked and irrelevant.

## Reference material, not fixed templates

- [Multi-depth proposal](examples/product-proposal/README.md): one decision, 30 s / 2 min / 5 min, shared entry pages and real native Zoom objects. Learn the pattern, not the numbers or mandatory dual hubs.
- [Linear lesson](examples/lesson/lesson.jpg): prediction, evidence, changed judgment and transfer; a separate teaching application of the same plan.
- [Mechanism example](examples/mechanism/README.md), [visual workshop](examples/visual/README.md), [transfer examples](examples/transfer.md): semantic continuity, original visual design and cross-domain use.
- [Visual recipes](references/visual-recipes.md), [reconstruction and iteration](references/reconstruction.md), [origins](references/origins.md), [benchmark](evals/benchmark.md).

Deliver the requested artifact, same-version preview, notes and presenter playbook where appropriate. Report actual checks and design decisions; do not claim structural conformance proves audience understanding, quality, publication permission or desktop playback.
