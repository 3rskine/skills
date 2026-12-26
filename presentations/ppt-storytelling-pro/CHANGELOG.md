[English](CHANGELOG.md) · [繁體中文](CHANGELOG.zh-TW.md)

# Changelog

## 1.0.0 (2026-12-27) — Selected for talks and demos without slides

- **Changed:** Only the `SKILL.md` description. The workflow is unchanged and the version stays 1.0.0.
- **Why:** It named PowerPoint only, so agents skipped it for live demos, speeches and defense preparation.
- **Blind test:** Passed. On seven fresh requests without slides, selection rose from 0 to 7, with no false selections on unrelated requests. The existing workflow beat no skill 3–0 on such tasks. See the [record (Chinese)](evals/blind-2026-12-27.md).
- **Not improved:** How the deliverables are made.
- **Tried and rejected:** A separate talk-only playbook with two entries lost to the original, 0 wins, 3 losses and 1 tie. It is kept at tag `ppt-storytelling-pro/2026-12-27-rc.1`.

## 1.0.0 — Unified official baseline

- Added an anonymized archive inventory, 12 evidence-to-rule cases, nine original visual comparisons, bilingual summaries, canonical six-layer rules and regression checks. The official metadata is normalized to 1.0.0 at the maintainer’s request, without removing the previously developed features or rewriting Git history. Historical labels below identify development milestones, not additional active releases.

### Historical milestone (formerly 1.4.0) — Photographic cover and chapter navigation

- Added a 14-slide [pilot proposal](examples/photo-hubs/README.md) with single-slide and section returns.
- Quick anchors may name an evidence slide inside their chapter. Tests reject cross-chapter targets. The guides cover accent roles, reading order and backdrop selection.

### Historical milestone (formerly 1.3.0) — Targets and categories

- Record a fixed cohort in v5, check its upper bound and compare editions. Native slide inspection now flags goal ticks entering category bars.

### Historical milestone (formerly 1.2.0) — English and Traditional Chinese

- One entry point for both languages, with matched workflows, worksheets, case studies and checks.
- Editable English editions of both short decks include native notes, v5 plans, re-exported comparisons and rebuild commands. Speaker cues accept a real deck for slide IDs and localized headings.
- The lesson, mechanism workshop, single-frame workshop and Fieldwork deck also include Traditional Chinese native files, exported previews and a reproducible localization tool.
- Strict folio checks recognize a consistent footer prefix and still reject wrong counters, misleading evidence titles and hidden targets.

### Historical milestone (formerly 1.1.0) — Rendered comparisons and a short decision briefing

- Added a one-minute decision case, compact authoring helper for linear v5 plans and a combined static export check.
- Added a four-slide Traditional Chinese briefing with fully editable marks, v5 plan, presentation notes, reproducible builder and design studies.
- Included a PDF proof-sheet utility with explicit old/new page mapping. Added tests for mark counts and shapes, time intervals, bar lengths, notes and the numerical decision.
- Strengthened evidence binding checks for headings, hidden shapes and ambiguous object names. Added malformed-deck regressions.
- Made a visual reference, a first proof and an equal-size retest explicit before carrying a design across the deck. Plan schema remains v5.
- Desktop exports were inspected. This does not certify delivery time, audience comprehension or accessibility in a live presentation.

### Original baseline contents

- Unified six-layer understanding-first presentation workflow, from audience intent and MECE reasoning to visual language, native PowerPoint engineering and refinement.
- One Presentation Plan v5 for evidence, mechanisms, concepts, visual objects, states, chapters and playback visits, including multi-depth routes.
- Editable teaching and product-proposal showcases, with generated presenter playbooks and original visual design examples.
- Structural plan and artifact validation, adversarial regression tests, public asset inventory and root-level CI.
- English-first documentation with a Traditional Chinese README.
- Native desktop playback, human comprehension, timing and cross-agent benchmark remain unverified. See [release report](docs/release.md).
