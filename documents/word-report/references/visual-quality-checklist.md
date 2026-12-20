[English](visual-quality-checklist.md) · [繁體中文](visual-quality-checklist.zh-TW.md)

# Compare images side by side

Use the packaged public references. The scripts check [source and digest](../assets/studies/index.json) before comparison. Reinstall from the same release if a file is missing.

[04 target](../assets/studies/en/04.png) · [05 change](../assets/studies/en/05.png) · [06 composition](../assets/studies/en/06.png) · [07 time boundary](../assets/studies/en/07.png)

1. **Look before drawing.** The person doing the work must open the three actual references and counterexample with an image viewer before each illustration task. Text descriptions cannot convey the standard.
   - [01 Roles, a join and a return](../assets/studies/en/01.png)
   - [02 Parallel retrieval and source verification](../assets/studies/en/02.png)
   - [03 Two inputs, separate numerical outputs](../assets/studies/en/03.png)
   - [Draft missing the retry trigger](../assets/studies/en/draft.png)
2. For each figure record ID, reader question, closest benchmark, two visible features to adopt, details to leave behind and required entities and edges. Use 04 for a threshold, 05 for an experimental difference, 06 for a cumulative total and 07 for timing when applicable.
3. Follow [asset and layout rules](page-and-figures.md). Compare the finished image with the closest reference at equal widths. Use Python and PyMuPDF from the skill directory, a full-size PNG or JPG and a fresh output path.

    python scripts/compare_visual.py 03 "work/figure.png" "work/check-v1.png" --lang en

Open the pair, zoom into details, then inspect the image on the actual exported page. Record version, reference, pair path, observations, repair and retest.

- Locate the entrance, reading direction, split and end at a glance. Trace every normal, exceptional and restoration path.
- Cover labels. Distinguish roles from form. Replace generic three-dot boxes and improvised devices with recognizable assets. Reuse an icon for the same role.
- Compare perspective, stroke weight, fill and spacing. Resolve mismatches with a coherent family or generated replacement.
- Remove frames that do not carry grouping. Thin borders may support multi-line parameters in 02.
- Distinguish object, name, parameter and answer. The central finding should survive reduction.
- Inspect crossings, arrow ends, spelling, units, thresholds, weights, numeric sources, rights and credits against the actual process.
- At final size inspect clipping, contrast, caption, neighboring prose and page breaks.

Reroute or split a confused diagram. Re-export after every substantive repair and repeat the applicable checks. Disclose any remaining concrete limitation.

## Include old and missing illustrations

Before committing to reuse, number every visible original, including native drawings, groups and small embedded illustrations. List unsupported key processes on text pages too.

1. Open each existing figure beside the closest reference at equal widths. Test completeness, order, silhouettes, hierarchy, routing and units at the embedded size. Try a consequential lookup with the prose hidden.
2. Redraw any failed component. A missing condition, weak device shape or ambiguous route requires a visible change. Protect photographs, signed material and fixed inserts. Keep original evidence alongside any explanation.
3. Where source facts allow, draw missing wiring, inputs and outputs, decisions or failover conditions that currently require assembling fragments from several paragraphs or tables.
4. Keep both sets of pairs and a row with page, original or omission, reference, concrete gap, action, asset source, pair and result. For reuse record two observable strengths and an actual lookup answer. Identical output may share a pair but still needs an entry for every use. A page thumbnail cannot stand in for a figure audit.

## Test diagrams and quantitative comparisons separately

For each page trace entities, connections, branches and return conditions in one column. In the other record values, basis and acceptance marks. Check each independently using the designated source.

- Place requirements, capacity and a supported target on a shared scale. Mark any limit derived from an explicit formula. Show scope, units and the critical margin. Never invent a threshold.
- Reconcile one-time cost, installments, period, formula and precise total in an editable budget table. Distinguish estimates from quotes, exclusions and rounding. Add comparable bars where composition matters. State the bottleneck, value and acceptance location early, then give an order of action.
- Recheck each applicable task on final pages. Identify the most restrictive item, reconstruct the total and follow a complete connection and return path. Repair missing answers and re-export.

## Evidence for a single-figure job

For a full document use [the integrated workflow](proof-workflow.md). For an isolated image use a separate new directory and a UTF-8 CSV with `phase,page,id,ref,image,review`. Independently count the before and after images by source, section and figure ID. Account for additions, removal, merges and splits.

    python scripts/audit_figures.py figures.csv evidence
    python scripts/audit_figures.py figures.csv evidence --check --expected-before 3 --expected-after 4

Set `phase` to `before` or `after`, `ref` to 01–07 and `image` to a PNG or JPG relative to the CSV. Leave `review` empty initially. Open each generated pair, then enter two observable criteria and a real lookup in the input CSV. Repair failures and repeat. Use the actual independent counts in place of 3 and 4. A new figure can start at 0. Prose-only work still gets a page inventory.

The final check leaves input and index unchanged. Retain the CSV, `index.csv` and pairs. Clear stale review text and recheck after changes. Start a fresh directory for removals, renumbering, replaced pairs or legacy indices without `pair_sha256`. File checks cannot prove visual inspection. If a tool is unavailable, create the equivalent evidence manually and disclose what remains unverified.
