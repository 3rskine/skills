[English](README.md) · [繁體中文](README.zh-TW.md)

# One decision, three depths — Fieldwork product proposal

**Approve the asset-scan pilot by Friday.** A decision presentation should survive a shortened meeting without losing its recommendation, rationale, or safeguards. This showcase uses one editable PowerPoint deck, not three different decks. It is a fictional training case, not live product data or a completed experiment.

![Ten-slide overview](Preview.png)

[Download the editable PowerPoint](Fieldwork_Multi_Depth_Proposal.pptx) · [Full presenter playbook](speaker-notes.md) · [Evidence and plan](plan.json) · [QA and limitations](QA.md)

## Try it in PowerPoint

Open the PPTX in a desktop version supporting PowerPoint Zoom (Microsoft 365 or PowerPoint 2019+), and press F5. The opening slide already contains the approval request, scope, three reasons and outcome timing. Choose the depth rather than reading every slide in physical order.

- **30 seconds:** stay on Quick view (S01), then click **Decide** to close (S10). No chapter navigation needed.
- **2 minutes:** on S01, click the three preview thumbnails in order. Each is a native **Slide Zoom** to one decision-relevant evidence slide; press Next at the destination to return to S01. Then click **Decide**.
- **5 minutes:** click **5 min · Deep view** on S01. On S02, open each chapter in order using native **Section Zoom**. Advance through its slides and press Next at the section end to return to S02. Then click **Decide**.

The thumbnail destinations are shared across modes, not copies of the evidence. The two hubs are intentionally distinct: a single-slide return and a section-end return are different behaviors. Deep view includes chapter ranges and subtopics. Shared entry pages have both return anchors, and every deep evidence page has an explicit Deep view exit. Both use actual native Zoom objects with `returnToParent=1`. They are manually composed summary-style hubs, **not** the distinct Office-generated Summary Zoom group object. If native Zoom is unsupported, use the thumbnail hyperlinks and the explicit Quick/Deep view return links on the evidence slides. For the full route, advance normally; use a manual Deep view link only to deliberately exit early or recover. Use manual links for fallback or deliberate early exit only; interaction with the native return stack has not been tested. If Next or re-entry behaves unexpectedly, restart from the intended hub.

## Presenter playbook

Sxx denotes the physical slide number; stable OOXML slide IDs are listed below. Arrows show visits, including returns to the same hub. Timing is a planned budget, not a measured human rehearsal.

| Mode | Slide visits | What to say | Planned time |
|---|---|---|---:|
| 30 seconds | S01 → S10 | Ask for Friday approval: asset-tag scanning, 50% variant, 21 days of enrollment. Explain the 42% synthetic baseline, four-day planning estimate and day-22 readout. Expand only if safe and credible. | 27s |
| 2 minutes | S01 → S03 → S01 → S05 → S01 → S07 → S01 → S10 | Identify the candidate bottleneck without claiming causation. Show the UI and protected checks. Explain randomization, the common outcome, timeline, and rollout gate. Ask for approval. | 111s |
| 5 minutes | S01 → S02 → S03 → S04 → S02 → S05 → S06 → S02 → S07 → S08 → S09 → S02 → S10 | Add the conditional upside, scoped work and owners, diagnostic metrics, guardrails, and three-way decision policy. | 251s |

### Slide inventory

| Slide | OOXML ID | Role | Required at depth |
|---|---:|---|---|
| S01 | 256 | Quick decision hub: request and all three reasons | All |
| S02 | 257 | Deep decision hub: same overview, chapter-level expansion | 5 min |
| S03 | 258 | Correct closeout and synthetic funnel | 2 and 5 min |
| S04 | 259 | Conditional full-rollout benefit | 5 min |
| S05 | 260 | Editable before/after UI, estimated effort, protected checks | 2 and 5 min |
| S06 | 261 | Scope, owners and pre-launch commitments | 5 min |
| S07 | 262 | Randomized test, primary metric, timing and gate | 2 and 5 min |
| S08 | 263 | Diagnostic and guardrail metrics | 5 min |
| S09 | 264 | Rollout / revise / stop policy | 5 min |
| S10 | 265 | Universal decision close | All |

## Why this matters

The short route combines visible claims and spoken safeguards; it does not omit the decision. The long route earns its additional time by answering specific management questions. Depth is not slide count. The repeated hub is a memory anchor, not a mandatory recap of every detail. Conditional estimates and proposed UI are identified as such, and the experiment's enrollment window is distinguished from outcome maturity.

## Rebuild

Requires Python 3, python-pptx, lxml, Pillow, Inter fonts and a PPTX-to-PNG renderer. Run `python build.py`, render `demo-base.pptx` to `render-base/slide-1.png` through `slide-10.png`, then run `python assemble.py` and `python audit_routes.py`. Render the final deck to `render-final/slide-1.png` through `slide-10.png`, then run `python preview.py`. [plan.json](plan.json) is the single v5 plan for claims, states, chapters, navigation, all visits and time. From the skill directory run `python scripts/validate_plan.py examples/product-proposal/plan.json` and `python scripts/audit_pptx.py examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx --plan examples/product-proposal/plan.json`. The presenter playbook is generated from that plan. The deck and preview are generated for the original Fieldwork scenario.

## Provenance and limitations

Fieldwork is an independently authored fictional maintenance-workflow case. All product screens, baseline, volumes, costs, target and protocol are synthetic. No course case, actual customer data, third-party screenshots or lecture assets are included. Native PowerPoint playback and timed human comprehension tests remain unverified.

## Traditional Chinese edition

[Editable PowerPoint](Fieldwork_Multi_Depth_Proposal.zh-TW.pptx) · [Actual export](preview.zh-TW.png) · [Plan](plan.zh-TW.json). To regenerate, install lxml and run from the skill directory.

    python scripts/build_zh.py product-proposal draft.pptx --proof-copy

Export physical slides 3, 5 and 7 from this working copy as 16:9 PNGs named thumbs/slide-3.png, thumbs/slide-5.png and thumbs/slide-7.png. The draft still has English thumbnails. Use the three new exports to replace them before release.

    python scripts/build_zh.py product-proposal final.pptx --thumbs thumbs
    python scripts/audit_pptx.py final.pptx --plan examples/product-proposal/plan.zh-TW.json --physical --compact

For the published Chinese edition the three embedded previews matched the corresponding desktop exports byte for byte. Inspect both menus and test native return behavior separately.
