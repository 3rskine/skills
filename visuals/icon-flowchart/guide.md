[English](guide.md) · [繁體中文](guide.zh-TW.md)

# Can the reader trace one real case?

## Compare the original with the proposed figure

1. **Keep the stronger accurate figure.** Protect the original. Compare each figure with its replacement and any approved baseline at equal delivery width. Hide surrounding prose. Trace the same input, boundary, failure and return. Can readers still identify the sender, the condition and the next state? For a metric chart, can they still locate zero, signed values and units? Reject factual errors first. Keep a valid original if it wins or ties. Repair a local defect locally. Redraw when a required answer is missing or the revision clearly improves retrieval without losing another answer.
2. **Check spacing in the actual destination.** Record the smallest label size, closest gap between unrelated elements and widest empty lane as a share of figure width. Inspect any overlap, clipped arrow, smaller type, loss of separation or empty lane growth of five percentage points or more. Treat this as a review trigger. Preserve channels needed for returns and separation between alternative paths. Reroute or wrap before reducing type. Recheck at the embedded size and in grayscale.
3. **Check terms against the source.** Match node IDs and edge endpoints across languages. Verify full names, abbreviations, units, signs, equality and scope in visible labels, legends, captions and alternative text. A shared gateway must remain shared. For a rule that retries below 10 dB, trace 9, 10 and 11 dB. Only 9 retries. A change to ≤ or dBm changes the claim. Route checks alone cannot verify that meaning.

Record the selected version, lookup answer, measurements, source and retest in working notes. Inspect both exports after changes. With no original, compare the first draft with the revision. Report unverified items explicitly.

## Start with the reader's task

State the one fact or decision that should register first. Study a transferable choice such as a shared baseline, whitespace, type contrast or color role. Recompose with your own material and record the source and tradeoff. Never paste a designer's finished page as the background. Use photos for context, charts for verification and explicit labels for generated illustrations.

Lay out the content without decoration first. Use a consistent grid, type hierarchy and spacing. Reserve each accent for one meaning and back it up with words or shape. Compare two compositions of the hardest page at equal width, at thumbnail size, in grayscale and at delivery size. If decoration wins the first glance or removing an image helps, reduce or remove it. Keep rejected variants outside the published package.

**Trace before styling.** Use small icons from one family to identify actors. Label the input, decision, exclusive outcomes and recovery in order. Tint only the decision when it needs emphasis. Isometric views can clarify physical placement or wiring. Prefer a simple line diagram when removing equipment detail preserves the sequence. Cover the icons and identify the owner, threshold, equality case and next action.

Deliver the requested format. For standalone work, the default files are an editable SVG, a high-resolution PNG and a reproducible source. Keep output in a work folder. If asked to review, report findings without changing the file.

**Assign ownership before drawing.** When several recipients need an unchanged object, branch from the originator of that version unless the source specifies forwarding, approval or transformation. This denotes logical flow. Leave physical deployment unspecified when unknown. Never route through the closest box for convenience. Test just before, on and just after each boundary. Preserve the trigger, object ID and end state. For a custom drawing attach data-node and data-flow as in [SVG route checks](references/advanced.md), then run python scripts/check_routes.py file.svg.

**Separate a choice from a sequence.** Ask whether two actions can happen to one item on the same run. If so and one must precede the other, draw a continuous path inside the same branch. For this pattern open the [unequal branches](examples/library.en.png) and [source](examples/library.en.json) first. Put the trigger on the transition. Keep the real data producers intact. Draw state changes within the owner or in a labeled inset, so a new state cannot be mistaken for a new service. Keep the short branch short. For ordered SVG states apply [the path check](references/advanced.md) with --order. Cover the footer, hide color and follow the longer route without lifting your finger. Redraw if it needs a legend to infer order.

1. **Define the reading task.** Open the original. Trace one example from the source. Record entities, direction, payload, conditions, failure, recovery and end state. Distinguish concurrent work from alternatives and chronology. Leave unknowns explicit.
2. **Before drawing, open the nearest rendered example below, then read its JSON.** For a mixed topic, add at most one more at first. Take two useful design features and identify one thing that would misrepresent this case. If an example matches the task exactly, say so. Verify every label against this source. An exact reuse exercise does not demonstrate generalization.
3. **Build.** Check the professional icon source and license first. Start with the bundled [Tabler library](https://tabler.io/icons). Search other licensed libraries for gaps, then generate isolated illustrations only when suitable assets cannot be found. Follow [composition, rights and generation guidance](references/advanced.md). No emoji, hand-coded pictograms or geometric stand-ins for devices. Use layout tools for lines, marks and type.
4. **Inspect the result.** Render a comparison and open it. At publication size check legibility and reading order. Zoom in to verify each edge. Walk the normal and exception paths. Hide labels to test entity recognition and remove color to check the conditions. Fix defects and render again. If the task spans a document, inspect existing visuals, missing views and numeric comparisons on each page. Redraw inadequate originals. Include short alt text, the full path in words for a complex figure, and applicable license notices.

| Reader question | Open this image | Adapt this relationship |
|---|---|---|
| How do unequal alternatives reach the same outcome? | [Library hold](examples/library.en.png) | [Vertical decision](examples/library.md) with conditions above each path |
| Must both operations finish? Who receives a rejected case? | [Repairs](examples/community.en.png) | [Join and return](examples/community.md) |
| When do we change paths? | [Offline queue](examples/coast/flow.en.png) | Use `trace` to label the switching edges |
| How can one cohort produce two rates? | [Two metrics](examples/coast/metrics.en.png) | Use `values` for the result IDs and display both denominators |
| How do we return a citation for review? | [Retrieval](examples/retrieval.en.png) | Use `theme: night` and route the return around the outside |
| Need a compact figure under an existing title? | [Sequence](examples/linear.en.png) · [Merge](examples/merge.en.png) · [Branch](examples/branch.en.png) · [Review](examples/review.en.png) | Select by topology. Use trace if edge conditions matter |

## Start from a real figure

Copy the closest JSON into a work folder. A vertical decision uses `entry`, two `choices` and `finish` as in library.en.json. For horizontal layouts use `[ID, icon or value, name, detail]`. Columns run left to right and rows top to bottom. Each edge joins adjacent columns. Pair each edge with its label. A bottom return uses `feedback: [source, destination, trigger]`. For non-adjacent, nested or spatial relationships use [custom layouts](references/advanced.md). Preserve the real graph.

    python scripts/render.py INPUT.json OUTPUT.svg --compare examples/coast/flow.en.png --width 760
    python scripts/compare.py examples/library.en.png OUTPUT.png PAIR.png --width 760

The first command creates the SVG, PNG and OUTPUT-proof.png. The second compares any existing PNG, including a manually laid-out diagram. Choose a fresh output path and use the relevant benchmark width. Open the actual pair and record source problem, reference features, changes, lookup answer and remaining limits. [Study a revision](examples/coast/README.md). A missing comparison or inability to see the result is an outstanding check.

SVG requires Python 3.9+. PNG needs resvg-py and matching fonts. Side-by-side proof requires PyMuPDF. Equivalent tools are acceptable when these are unavailable.
