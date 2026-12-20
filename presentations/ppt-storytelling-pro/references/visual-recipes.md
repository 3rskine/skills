[English](visual-recipes.md) · [繁體中文](visual-recipes.zh-TW.md)

# Visual parameters and composition recipes

## 1. Convert words into visuals
Inventory each source image, logo, photograph, UI, dataset, rights, purpose, legibility and reveal strategy. Prefer original evidence when it explains the point; crop, enlarge or annotate as needed. Do not place several dense full diagrams side by side at unreadable scale. Rebuild editable relations faithfully when needed. Never use someone else's whole or partial slide screenshot as your own native design. Actual leaderboard or product UI may be evidence when authorized. Label mockups and illustrations as such. Preserve requested user-provided logos; when a reliable logo is unavailable, use text or a generic icon, not an invented brand mark.

Classify each text unit as object (phone), action (compare), relationship (flow/feedback), value or necessary definition. Seek the most direct interface, photo, diagram, symbol, table, arrow or chart. Develop two representative compositions (text boxes vs concrete process, dense figure vs cropped sequence); choose the one requiring less explanation. Delete prose already conveyed visually; keep labels, claim, numbers, conditions and sources, with necessary terminology nearby. Do not add irrelevant illustration to satisfy a visual quota. Inspect the mechanism example's before/after sequence and transfer its grammar, not its style.

| Meaning | Grammar | Error check |
|---|---|---|
| Hierarchy/classification | Pyramid, tree, grouping | Siblings, parent-child, boundaries |
| Process/input-output | Flow, swimlane, arrows | Endpoints, data flow, responsibility |
| Reciprocal/feedback | Separate arrows, outer loop | Direction and label for each |
| Causal/dependency | Directed graph | Correlation is not causation |
| Comparison/trade-off | Same-scale side by side, before/after, check matrix | Units, scope, period; adoption is not causation |
| Data | Bars, trend/ordered-version lines, stacked/pie shares, large values | Axes, denominator, conditions, source |
| Architecture | Containment, layers, groups | System boundary, signals and actors |
| Result/memory | Large number, short phrase, low-frequency context | One first focus, visible evidence |
| Recap/navigation | Actual thumbnails and conclusions/questions | Legibility, correspondence, route |

## 2. Typography by semantic role, not fixed point size
Classify before sizing. Context/kicker (condition and scope): smaller, regular. Headline: prominent claim or secondary to a core number. Nodes: consistent role, semantic line breaks. Relations/evidence: next to objects, subordinate but projection-readable. Annotations/source: lower visual weight, but decision-critical limits must not be tiny. Emphasize individual words through weight, color or scale rather than bolding an entire paragraph. No mandatory two lines, 32 pt or weight; preserve role continuity across frames.

For 16:9, 13.33×7.5 in, search ranges, not rules: headline 30–40 pt, context 18–26, nodes 24–36, relationships/chart labels 18–24, body 18–24, annotations 12–16, sources 10–14 (increase when projection demands). Try headline/context ratio 1.25–1.5 and node/relation 1.4–1.7. Core numbers may be much larger; do not demote comparability conditions. Historical reconstruction trial: 24 regular, 32.2 bold, 33.2 bold, 20 bold, 9.4 credit; inferred engineering values, not universal or original-author settings. Choose compatible Latin and CJK families where needed, specify East Asian fallback, and inspect letter spacing, leading, baselines and weight in rendering. Do not distribute font files. Avoid orphan words, overflow, autoshrink, gratuitous stretching or outlines; reduce redundancy before splitting pages.

## 3. Geometry, proximity, whitespace and immediate focus
Set canvas, margins, baselines and grid (start with 5–7% horizontal margins on 16:9). Equivalent roles may align in width, height and baseline; within-group distances smaller than between-group. Establish semantic zones before coordinates; a relationship can need more space than its nodes. Equal size is not the goal: use symmetry for peer comparison, asymmetry for priority and turning points. Establish one first focus with size, placement, contrast, weight and whitespace. Images should explain, not merely decorate. Do not put everything in rounded cards; borders, lines and shadows serve grouping, boundaries or relationships only. Place labels beside objects and interpretation beside peaks/segments; avoid repeated left-right scanning. Whitespace makes the meaningful nonempty region visible, not arbitrary emptiness. Avoid overlap or excessive proximity of unrelated charts and tables; retain necessary axes and units.

## 4. Arrows and lines have grammar
Create a relation table: from, to, type, label, direction, route, stroke, dash, evidence. Read each edge as "how A reaches or affects B." Solid may mean primary flow; dashed may mean feedback, indirect, secondary or unverified; define consistently, not universally. Separate forward and reverse arrows and label each locally. Route around text, avoid misleading crossings and dangling endpoints. Segments of one logical edge have arrowheads only at the true destination. Do not remove direction when scaling down. Start at 1.2–1.8 pt connectors and 1.5–2.5 pt node outlines on 16:9; adapt to contrast and size. Avoid default shadows, oversized heads and faint lines. Check nodes, labels and endpoints appear together in every state.

## 5. Backgrounds, blur, lighting and Z0–Z6 (formerly single-slide L0–L6)
Blurred context is a useful design technique, not mandatory decoration. Three purposes: establish context, maintain theme, create local focus. Select a relevant independent image with appropriate rights or an original image (board, equipment, setting, paper); never use another slide screenshot as a background. Evidence remains sharp. Bottom to top: Z0 base/master; Z1 independent context image/gradient; Z2 mask, local lighting/contrast; Z3 semantic relations; Z4 nodes/evidence; Z5 titles, labels and core text; Z6 essential annotations, source, navigation. Adapt to meaning, prevent occlusion, name/group background separately. These layers are not the six-layer workflow.

Blur recipe (search starting points, not standards): for 1600×900 preview crop relevant content; compare local image around 40–55% width against full-bleed only if useful. After scaling, try Gaussian radius 8/16/28 px (about 0.9/1.8/3.1% of short edge), saturation 0.5–0.8, contrast 0.65–0.9, dark overlay 40–70% or light 55–80%; adjust by region. Adapt to image, renderer and foreground. Feather local edges or use gradient transitions, avoiding a hard rectangle. Render without background then two strengths; inspect reduced view for dominant claim, readable text and recognizable context. Re-crop, blur, mask or remove if competing text, hard edges, hotspots, obscured relations or low contrast appear. Prefer efficient independent images for original design; many transparent shapes are appropriate only for special screenshot-free reconstruction with missing source background. Use subtle glow, corners and outlines only to aid contours/focus; verify renderer differences. WCAG 4.5:1 normal and 3:1 large text are initial contrast heuristics, not projection acceptance. Use labels/symbols in addition to semantic color; neutral palette with few accents.

## 6. Chart TIF
T: Tagline (claim); I: Implication (meaning for understanding or decisions); F: Fact (units, period, source). This skill uses Implication for I; imagery is a medium, not the implication. Build from facts to judgment and claim; place implication near critical values. Bars for magnitude (normally zero baseline; highlight one bar); lines for time or ordered versions (label x-axis and turning point; do not imply continuous observations); pie/stacked shares (prefer ≤5 groups, verify denominator/total); enlarge one or two numbers rather than chart them. Lock comparable conditions, identify variable and scale. Separate incomparable data and label the boundary; never connect them. Mark truncated axes and avoid 3D/shadows. Let viewers see change and meaning instead of reading every number aloud.

## 7. Incremental alignment for original design and reconstruction
Shared sequence: semantic objects → text roles/line counts → canvas, proportions, baselines → node geometry and relation space → size, weight, spacing, color → arrow endpoints/routes → background layers → real render → comparison and repair. Fix L1–L3 before L4; animation cannot repair every issue. For original design compare two sketches or before/after of the hardest representative frame; document choice. For reconstruction rectify photo, mask occlusion, fix scale and compare object by object (`references/reconstruction.md`); preserve visible text, and never use low pixel error to excuse wrong wording/direction. Inspect full slide, thumbnail, crop and reveal states. Original design does not optimize color distance to an arbitrary reference: transfer the decision process.

| DON'T | DO | Evidence |
|---|---|---|
| Call text boxes visualization | Use interfaces, real objects, original evidence, icons and relations | Text/visual division, candidates, output |
| Fixed point sizes and gray cards | Semantic focus, proportion, composition, hierarchy | Text roles, thumbnails, full frame |
| Make eyes alternate between tiny chart and prose | Annotate near data, split when needed | Reading-path prediction, projection |
| Let full background compete with text | Relevant low-frequency context, mask or omit | Intensity comparison and render |
| Hide weak logic behind borders/colors | Read every arrow and compare like scales | Relation table and source data |
