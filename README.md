[English](README.md) · [繁體中文](README.zh-TW.md)

# Skills for diagrams, reports and presentations

**Agents: start with [AGENTS.md](AGENTS.md).** It covers which skills to install, how updates are blind-tested and recorded, and how to challenge a rule.

[Architecture diagrams](visuals/icon-flowchart/) · [Word reports](documents/word-report/) · [PowerPoint storytelling](presentations/ppt-storytelling-pro/) · [Verification](VERIFY.md) · [Paired trials](TRIALS.md)

Install one skill or several. The diagram, Word and PowerPoint skills understand English and Traditional Chinese; word-design, data-chart and humanizer are written for Chinese deliverables. Choose the language of the deliverable independently of the language of your instructions. Ask for both to get two matched editions with the same evidence and units.

| Deliverable | Skill | See an actual result |
|---|---|---|
| Architecture, data flow or operating procedure | [icon-flowchart](visuals/icon-flowchart/) | [Offline queue](visuals/icon-flowchart/examples/coast/README.md) · [Library hold](visuals/icon-flowchart/examples/library.md) · [Routing and return](visuals/icon-flowchart/examples/community.md) |
| Line, bar, scatter, distribution and radar charts | [data-chart](visuals/data-chart/SKILL.md) (Chinese) | [Chart samples](visuals/data-chart/examples/preview.png) · [How it evolved, including a rejected candidate](visuals/data-chart/evolution/README.md) |
| An editable report and matching PDF | [word-report](documents/word-report/) | [First export and revision](documents/word-report/examples/coast/README.md) · [Word](documents/word-report/examples/coast/coast.en.docx) · [PDF](documents/word-report/examples/coast/coast.en.pdf) |
| A magazine-style PDF for coursework, manuals or showcases | [word-design](documents/word-design/SKILL.md) (Chinese) | [How it evolved, including a rejected version](documents/word-design/evolution/README.md) |
| Traditional Chinese text that outsiders can follow | [humanizer](writing/humanizer/SKILL.md) | [Rewriting cases](writing/humanizer/evolution/README.md) |
| A decision briefing, lesson or interactive proposal | [ppt-storytelling-pro](presentations/ppt-storytelling-pro/) | [One-minute revision](presentations/ppt-storytelling-pro/examples/seats/README.md) · [Editable slides](presentations/ppt-storytelling-pro/examples/coast/coast.en.pptx) · [Guided routes](presentations/ppt-storytelling-pro/examples/product-proposal/README.md) |

[All six bilingual deck examples](presentations/ppt-storytelling-pro/README.md) · [Number-line lesson](presentations/ppt-storytelling-pro/examples/lesson/README.md) · [Interactive proposal](presentations/ppt-storytelling-pro/examples/product-proposal/README.md)

## 1.3 · Check the same claim in both languages

- [Reports](documents/word-report/references/proof-workflow.md) index numbered references and flag possible conflicts between a claim and a caption. All 16 [visual studies](documents/word-report/assets/studies/index.json) are packaged with provenance.
- [Presentations](presentations/ppt-storytelling-pro/references/checks.md) reconcile a minimum target against a fixed cohort and flag native goal ticks crossing category segments.
- [Diagrams](visuals/icon-flowchart/references/advanced.md) compare the producer, recipient, payload and condition of each annotated connector across editions.

[Check a fresh installation](tools/verify_install.py) against one GitHub commit. [Verification instructions](VERIFY.md) separate file checks from visual review.

## One dataset, three reading tasks

A fictional monitoring network received all 360 readings eventually. Only 300 arrived in the first two minutes. Keep that denominator fixed when moving between media.

**Trace a reading.** Follow the offline path. Find the queue and the point where a retry is identified.

![Online and offline paths meet at the same duplicate check before a single write](visuals/icon-flowchart/examples/coast/flow.en.png)

**Check the calculation.** The first page compares stations and includes an editable table. Page two explains how a reading on the exact cutoff is counted.

![Two-page report showing the network target, station comparison, transmission and elapsed time](documents/word-report/examples/coast/preview.en.png)

**Make a decision.** Explain why full receipt can coexist with late arrivals. Decide where to investigate first and what the next measurement has to show.

![Four slides showing the gap, one timestamp, the priority station and the 324-reading threshold](presentations/ppt-storytelling-pro/examples/coast/preview.en.png)

The examples include design references, real exports, revisions and retests. The scenarios are synthetic. There are no claims of measured reader speed or a guaranteed result from a particular agent.

## Install

[Diagram guide](visuals/icon-flowchart/guide.md) · [Report guide](documents/word-report/guide.md) · [Deck guide](presentations/ppt-storytelling-pro/guide.md)

Copy the complete directories under `~/.codex/skills/` or `~/.claude/skills/`. Move older versions outside that directory first. The earlier `icon` package is now `icon-flowchart`. Restart the session after installation.

```sh
git clone https://github.com/3rskine/skills
mkdir -p ~/.codex/skills
cp -r skills/visuals/icon-flowchart ~/.codex/skills/
cp -r skills/visuals/data-chart ~/.codex/skills/
cp -r skills/documents/word-report ~/.codex/skills/
cp -r skills/presentations/ppt-storytelling-pro ~/.codex/skills/
cp -r skills/documents/word-design ~/.codex/skills/
cp -r skills/writing/humanizer ~/.codex/skills/
```

Invoke `$icon-flowchart`, `$word-report` or `$ppt-storytelling-pro`. Every install has a single skill entry. Use the language link on a guide to change editions. File names, commands and JSON keys are shared. [Check both editions](VERIFY.md) after modifying this repository.

## Rights

Original project material is under [MIT](LICENSE). Keep the [Tabler notice](visuals/icon-flowchart/assets/tabler/LICENSE) with redistributed icons. Check third-party terms for external references, trademarks and design benchmarks.
