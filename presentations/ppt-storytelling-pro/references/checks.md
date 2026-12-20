[English](checks.md) · [繁體中文](checks.zh-TW.md)

# Checks and verification boundaries

## Targets for a fixed population

For a minimum rate with mutually exclusive integer outcomes, attach the arithmetic to the existing v5 plan. Call this after constructing Briefing and before save. This fictional example uses batch inspection. Supply your own values. Omit window when unspecified.

    result = brief.set_cohort(total=35, met=24, ineligible=8, unresolved=3,
                              target_pct="75", window=dict(value=9, unit="h", inclusive=True))
    python scripts/outcomes.py plan.json
    python scripts/outcomes.py plan.zh.json plan.en.json

- In 35 samples, ceil(35 × 75%) = 27 must qualify. With 24 confirmed successes and eight confirmed misses, all three unresolved samples need evidence of success for this batch to pass. Recovering records only resolves uncertainty. Retain unknowns in the denominator. Say when the best possible outcome still misses the target.
- Compare actual and goal on separate rows with a common zero and denominator. Show category counts directly on a separate composition view. Hide the notes. Can the audience tell which results could still change, and under what conditions? TARGET_INSIDE_STACK flags ticks near a goal label that enter adjacent native segments. Inspect native charts, images, rotated shapes and undetected lines manually.
- Preserve population, qualifying event, owner, action and review trigger across languages. When a deadline is running and timestamps are missing, propose immediate triage, verify source records, then recalculate for the original cohort when reconciled. Do not invent pilot lengths, reporting intervals or a rolling population. Keep proposals distinct from existing policy.
- The pair command compares declared counts and time windows. Also compare the final notes, completion conditions and visuals. A number can refer to different events. Complex decks can store the result of outcomes.cohort directly in plan['cohort'] within the same v5 plan.


```sh
python3 scripts/validate_plan.py examples/lesson/plan.json
python3 scripts/validate_plan.py examples/product-proposal/plan.json
python3 scripts/audit_pptx.py examples/lesson/lesson.pptx --plan examples/lesson/plan.json --physical --compact
python3 scripts/audit_pptx.py examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx --plan examples/product-proposal/plan.json --physical --compact
python3 scripts/presenter_playbook.py examples/product-proposal/plan.json
python3 tests/run_all.py
python3 scripts/audit_public_assets.py
```

Use absolute paths for working files; standard library Python 3.10+. The plan checks declared evidence/claim references, mechanism, scope comparisons, chapter continuity, frame/instance semantics, ordered definitions, predictions, threads, all route visits, claims/evidence and navigation stack, entry coverage and time. Actual OOXML inspection reads physical order, native sections, notes, counters, target relationships, click groups and named object anchors, explicit links and native Slide/Section Zoom coverage and return attributes. Summary Zoom requires manual checking when not recognized. Static prediction text and planned one-frame speech are searched only for declared forbidden strings. Animated visibility, arbitrary leaks, group/image/chart text, factual accuracy, aesthetic quality, human comprehension, real timing and runtime are not established. Manual exit does not necessarily reset native return stack. Run all route tests and record unresolved issues honestly.

For a local edit use `--before ORIGINAL.pptx` on the new file to compare XML parts, slide IDs and changed notes; apply `--physical` only if every slide has literal n/N, and `--steps '{"Model":4}'` for conceptual denominators. A step may span multiple pages. REVIEW is a manual check, not a pass. FAIL/ERROR are nonzero. The read-only scanner does not render or modify the PPTX. Use real render, notes comparison, actual animation-state viewing, native runtime and human tests as described in L6. Named objects may exist but be hidden; slide numbers may be inside data. The literal notes time sum is not route time.

For public distribution audit the binary allowlist, inspect actual sources and hidden content, obtain permission where needed, review notes/authors and license. Hashes are change detectors, not rights clearance. The three QA layers are complementary: structural, semantic and perceptual. Record PASS/FAIL/BLOCKED/NOT_APPLICABLE with evidence, not self-certification.

## Evidence bindings

An actual short-deck trial bound each evidence instance to the slide title. All names existed, but that did not identify the graphic. For vocabulary marked `role: evidence` the scanner now flags title placeholders and exact title text, hidden targets (including hidden parent groups) and ambiguous names. Bind the actual quantitative mark, example, note or visible group representing the stated evidence. These checks cannot certify the semantic content, proximity of labels, correct data marks, or occlusion. Test the exported slide with its headline covered. If the claim cannot be recovered, repair the source before rerendering.

## Speaker cues and actual IDs

    python scripts/presenter_playbook.py PLAN.json --deck DECK.pptx --lang en --out cues.md

Select en, zh-TW or auto for headings. Supply a localized plan for the actual speech. The optional deck is checked before reading the physical slide IDs. Use a new output file. When the deck is unavailable, undeclared IDs remain unassigned.

Strict folios support consistent footer prefixes and true page numbers. A body ratio or declared conceptual step cannot stand in for a physical number. When the claim involves a comparison, bind and inspect the complete set of meaningful marks, labels and reference conditions. A correct individual value can still omit a critical relationship.
