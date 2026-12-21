[English](README.md) · [繁體中文](README.zh-TW.md)

# PPT Storytelling Pro

[Photographic cover, chapter tabs and quick/deep hubs](examples/photo-hubs/README.md)

**Design for a decision the audience can explain.**

A logic-first Agent Skill for transforming complex ideas into clear, persuasive, memorable and editable presentations. Evolved from Logic-First Presentation (LFP 3.0.0).

[English guide](guide.md) · [Skill entry](SKILL.md) · [Flagship showcase](examples/product-proposal/README.md) · [Evaluation](evals/benchmark.md)

[Maintenance policy · 版本固定 1.0.0](AGENTS.md)

## Evolution Showcase — from real review to skill rules

[Explore the evolution](examples/evolution/README.md) · [12-case before/after casebook](examples/evolution/casebook.md) · [Anonymous inventory](examples/evolution/archive-index.md) · [Rule trace](examples/evolution/rule-trace.json)

![Observable behavior before technical specifications](examples/evolution/visuals/01-function.png)

A retrospective of 41 distinct PowerPoint snapshots, 595 physical slides, 12 evidence-to-rule cases and nine original schematics. Human-supervised comparisons, prior QA and inferred transfer rules are deliberately separated. Download 15 full native, anonymized historical decks (242 slides) through the [PPTX archive](examples/evolution/decks/README.md); all twelve cases link to exact pages. Raw private decks and actual competition results are not published.

## Bilingual workflows and editable examples

[One-minute redesign](examples/seats/README.md) · [55-second deck](examples/seats/seats.en.pptx) · [short v5 authoring example](examples/seats/author.en.py). Compare all three draft and revised slides. The plan, notes and renders are checked together with the optional proof utility.

[Four-slide decision briefing](examples/coast/README.md) · [Editable PowerPoint](examples/coast/coast.en.pptx) · [Opening alternatives](examples/coast/revision.en.png). Includes a v5 plan, speaker notes, a build script, a PDF comparison tool, and tests for the visual arithmetic of the actual example.

![A synthetic telemetry briefing about arrivals, elapsed time, investigation priority and the next threshold](examples/coast/preview.en.png)

## Six editable examples

Each edition covers 34 slides. Use one language-specific plan per deck. The visual workshop and signal illustration demonstrate composition only and do not include a navigation plan.

| Case | Native file | Preview and guide |
|---|---|---|
| Seats | [3 slides](examples/seats/seats.en.pptx) | [One-minute decision](examples/seats/README.md) |
| Tide network | [4 slides](examples/coast/coast.en.pptx) | [Operations briefing](examples/coast/README.md) |
| Number line | [6 slides](examples/lesson/lesson.pptx) | [Prediction and reveal](examples/lesson/README.md) |
| Signal classification | [7 slides](examples/mechanism/mechanism.pptx) | [Mechanism](examples/mechanism/README.md) |
| Visual workshop | [4 slides](examples/visual/visual-workshop.pptx) | [Before and after](examples/visual/README.md) |
| Fieldwork | [10 slides](examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx) | [Three routes](examples/product-proposal/README.md) |

## Language and release

The unified official version is 1.0.0; it retains all prior development work, with all six playbooks organized around one Presentation Plan v5 (the internal data format, independent of the release number). Teaching, research and multi-depth decisions now share claims, evidence, concept states, object identities and real playback routes. There is no second depth contract or legacy schema in the active skill. Both English and Traditional Chinese have full workflows, templates, examples and review protocols. Choose the requested delivery language. The original six worked presentations include editable decks and actual exports in both languages.

## What makes it different?

The workflow starts with what an audience needs to understand or decide, not a slide count. It links MECE arguments, evidence, system mechanisms, knowledge prerequisites, visual roles and playback states. It supports native PowerPoint implementation where the host can do it, and explicitly distinguishes actual verification from simulation or unavailable functionality.

| Layer | Main output |
|---|---|
| L1 Audience & Intent | Audience knowledge, decisions, requirements and transfer target |
| L2 Logic & Evidence | Claim tree, evidence ledger, mechanism graph |
| L3 Narrative & Understanding | Question chain, concept states, routes |
| L4 Visual Language | Shared visual vocabulary, typography and visual composition |
| L5 Presentation Engineering | Native objects, state script, animation, sections and Zoom |
| L6 Evaluation & Refinement | Render review, structural checks, comprehension and regression |

## Flagship showcase: one decision, three depths

[Open the product-proposal showcase](examples/product-proposal/README.md) · [Download the editable deck](examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx) · [Presenter playbook](examples/product-proposal/speaker-notes.md)

![Multi-depth product proposal](examples/product-proposal/Preview.png)

| Time limit | Presenter path | Planned time (not a rehearsal) |
|---|---|---:|
| 30 seconds | S01 → S10 | 27s |
| 2 minutes | S01 → S03 → S01 → S05 → S01 → S07 → S01 → S10 | 111s |
| 5 minutes | S01 → S02 → S03–04 → S02 → S05–06 → S02 → S07–09 → S02 → S10 | 251s |

The opening and closing are shared. The chapter entry gives a standalone evidence summary; the deeper hub shows the actual chapter range and subtopics. Native Slide Zoom and Section Zoom are present; runtime behavior remains untested. Fieldwork is an independently authored synthetic maintenance-workflow case; no figures are live product data.

## Technical storytelling case study

[Go player identification: design decisions](examples/mechanism/go-player-identification.md) · [Editable synthetic visual companion](examples/mechanism/README.md)

An abstracted reference from the author’s real presentation iteration explains how to separate input, encoder, representation, supervision and inference, and why consistent visual semantics matter. No original contest deck, data or results are published.

## Install / use

Download or clone the repository. If you have a development copy, back it up outside the installed skill and replace its entire directory; do not merge files. The directory containing `SKILL.md` is the skill directory. For Claude Code copy it into `~/.claude/skills/ppt-storytelling-pro/`; for Codex use a supported skills directory (for example `.agents/skills/ppt-storytelling-pro/` in your project). Other Agent Skills-compatible hosts: follow their current installation instructions. Restart or reload the host if necessary. These are installation patterns, not claims that every host/version has been tested. For ordinary chat, provide the skill and relevant playbooks as context; host tool capabilities still govern output.

Example request: “Use ppt-storytelling-pro to turn this research report into a five-minute editable presentation. Start from the audience's knowledge and grading rubric. Show the actual mechanism and preserve evidence boundaries.”

You can also ask for story-only, slide audit, a local revision or reference reconstruction. No mandatory questionnaire or fixed deck template.

## Run the checks

Python 3.10+ (standard library for the validators):

```sh
python3 tests/run_all.py
python3 scripts/audit_public_assets.py
python3 scripts/validate_plan.py examples/product-proposal/plan.json
python3 scripts/validate_plan.py examples/lesson/plan.json
python3 scripts/audit_pptx.py examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx --plan examples/product-proposal/plan.json --physical --compact
```

The lesson can be rebuilt with `python-pptx` (see `examples/lesson/build.py`). The product showcase also includes source and rebuild instructions. These checks do not render arbitrary decks or certify native PowerPoint playback, design quality, human understanding or timing. Read [scope and commands](references/checks.md).

## Contents

- `playbooks/`: six implementation guides in both languages.
- `templates/`: optional worksheets and one canonical plan starter.
- `references/`: visual recipes, reconstruction, checks, provenance and plan schema.
- `examples/`: original editable teaching lesson, visual storyboard comparisons and the multi-depth product showcase.
- `scripts/`, `tests/`: read-only PPTX inspection and structural validation with regression fixtures.
- `evals/`: proposed cross-domain benchmark and blind-review procedure.

## Status and provenance

The examples demonstrate specific methods. Broader cross-agent performance remains unmeasured. See [release checks](docs/release.md). The instructor's photos, transcript, reproduced slides, detailed course materials and private decks are excluded. Acknowledgments and boundaries are in [origins](references/origins.md). No third-party skill code was copied. The product showcase uses an independently authored Fieldwork scenario. The repository root MIT license covers the original project material; see [publication checklist](docs/publication.md) for future contributions.
