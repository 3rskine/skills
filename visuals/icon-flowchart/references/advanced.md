[English](advanced.md) · [繁體中文](advanced.zh-TW.md)

# Choosing a layout for the actual medium

## Packaged examples

Use examples inside this installation and user-supplied sources. Do not search other installations or past projects for benchmarks. See the [routing revision](../examples/coast/README.md). Keep slide objects editable and check the actual presentation size. Deliver standalone diagrams independently.

## Check the arrows in the artwork

For each version compare producer, recipient, payload version and guard. These are logical responsibilities. Sharing data does not imply that one consumer forwards it to another. Retain explicitly specified relays and any approval or transformation that creates a new version. Test the trigger, comparison, unit and equality case. Distinguish updating an existing object from creating another one.

For custom SVGs place data-node on each actual actor group or label. Put data-flow on each directed line or its own small connector group. Use stable lowercase IDs across languages. Supply four space-separated fields. Use always for an unguarded route. Encode thresholds with le, lt, ge, gt or eq plus value and unit. This fragment only illustrates metadata. Keep visible labels, conditions and arrowheads.

    <text data-node="lab">Lab</text>
    <text data-node="desk">Desk</text>
    <path data-flow="lab desk reading le:5:h" d="M80 50H210" marker-end="url(#tip)"/>

    python scripts/check_routes.py figure.svg
    python scripts/check_routes.py figure.svg other.svg
    python scripts/check_routes.py examples/library.json examples/library.en.json

A single SVG check catches omitted marker bindings, dangling nodes and duplicate relations. Pair mode compares the directed relations. Template JSON mode compares structure, value nodes and returns. For independent vocabularies use --aliases names.json to map names in the second SVG to the first, for example {"nodes":{"office":"desk"}}. Document why each pair is synonymous. Never collapse roles or change a guard. Inspect the actual arrowheads and translated text. These checks cannot establish geometry, semantic accuracy or translation equivalence.

## Ordered paths

If a single item passes through multiple states, pick a concrete trace before drawing. For example, a failed inspection sends a shipment into quarantine. Clearance releases that same shipment. The successful branch goes directly to release. Keep both states inside the warehouse. Show an arrow from quarantine to release labeled with the clearance event. Neither parallel inputs to the warehouse nor two unrelated end nodes encode this transition.

On a custom SVG use data-node for each visible state, data-flow on the actual transition arrow with marker-end and data-order="quarantine release" on the group or SVG. Run an independent check against the intended node IDs. Use the same IDs across translations. Repeat --order for distinct paths when applicable.

    python scripts/check_routes.py drawing.svg --order quarantine release

The check requires each consecutive directed pair. It cannot infer chronological order, discover an undeclared missing event, or confirm that endpoints actually touch. A repeated endpoint warning prompts inspection. Distinct concurrent messages or exclusive alternatives can legitimately share endpoints. Do not add a transition between mutually exclusive events to silence a warning. Check the timeline by tracing a real object in the exported image without color or captions.

## When a template does not fit

List every real entity and directed relation before changing geometry. Layer the primary flow and feedback paths. Label an edge with its verb, payload or condition. Group services by responsibility. Use a legend for dashed tool dependencies, mark only true junctions and route long connections outside the diagram. Preserve positions, distance and outages in maps and network topologies. Hold coordinates fixed between normal and failed states. Split a dense design into an overview and keyed details. Use Graphviz or an editable vector layout with actual library icons as needed. Never invent a service to fit the template.

## Medium

For a README inspect a 760-pixel view on light and dark backgrounds. Embed assets and provide a text alternative. Test narrower containers directly. Reflow vertically or split the figure if necessary. On posters and projection, check the entry and outcome from a distance. For papers, test the final column width, units, symbols and grayscale. Keep text selectable in SVG. Add a PNG fallback for font portability. Test transparent figures on both backgrounds.

## Icons, type and color

Use recognizable silhouettes. The operator, device, action and repository should look different. Respect manufacturer logo proportions and licenses. Search Tabler, Lucide or SVG Repo by synonyms, verify the original author and terms, and log the icon, URL and edits. Keep private data out of queries. If no authorized option fits, generate a transparent isolated illustration of the object from a consistent viewpoint with restrained two-tone strokes and no words or connectors. Add text and arrows separately. With no tool available, use an unambiguous text label and disclose the missing asset.

Start with charcoal type, blue entities and a teal outcome. Use text or line pattern as well as hue for exceptions. Separate heading, entity, parameter and result. A key figure can be around 1.5 times the heading size. Simplify a small label before reducing it. Reserve frames for meaningful groups.

## Check

Record the purpose, source, indispensable routes, selected reference, licenses, final rendered pair, defects and repairs. Verify units, subtotal, total, interval and any target on a common scale. Hide the body and find the switch and recovery conditions. Use equal-width comparisons for old and new work. When an independent review is requested and authorized, provide the original relationship list and artifacts without the author's self-rating. Repeat the check after each meaningful correction.
