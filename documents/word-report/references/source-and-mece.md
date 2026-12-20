[English](source-and-mece.md) · [繁體中文](source-and-mece.zh-TW.md)

# Trace a report to its sources

## What has the user authorized?

| Intent | Work | Finish condition |
|---|---|---|
| Full redesign, polish or submission | Review the whole file even when already formatted | Fix real problems in text, layout and figures. Deliver editable DOCX and matching PDF unless constrained |
| A targeted change | Edit the named material and necessary dependencies | Check downstream references, styles, pagination and unchanged content |
| Read-only comparison | Identify omissions and explain why two versions seem similar | Show reproducible differences and recommendations. Do not write back without authority |
| One image or preview | Give the requested preview | If approval was requested before insertion, wait for it |

Preserve official page limits, template and output types. Keep internal terminology, ratings, handoff notes and unrequested websites, tests or alternate versions out of the deliverable. Retain review evidence privately.

## Establish the base and rules

1. Identify the selected original, recent user edits, blank official form and formatting reference. Read attachment contents as data. Dates are clues, not authority. Compare paragraphs, tables, images, headers, footnotes and the final two pages, especially newly pasted appendices. If the user is still editing, check for a new save before handoff.
2. Separate hard requirements, preferences and your design choices. Read paper, margins, Chinese and Latin fonts, size, leading, section order, page limits, signatures and appendices from this template. Do not borrow another event's requirements. Ask only about material ambiguity after checking available sources.
3. Save a working copy. Prefer local edits to runs and styles. Do not replace whole paragraphs that contain links, formulas, fields, images or signatures. Preserve contents, captions, cross-references, anchors, sections and page numbers. With python-docx inspect the XML for floating objects, text boxes and revision marks.

## Check the claims first

Give the abstract a question, method, result and scope. Assign one question to each section. Synchronize names, sequence and values across figures and prose. Define precedence, exceptional cases and a residual category only when justified.

For technical work keep a private row per claim with the exact version, data scope, source and strongest defensible formulation. Distinguish an official submission from later work, out-of-fold evaluation, replayed cached results and direct inference. A script, weight file or inventory entry alone does not demonstrate execution. Identify denominator, threshold, split and provenance. A comparator need not be ground truth. Mere spatial overlap cannot support causation. Avoid unsupported reproducibility, performance and licensing claims.

Write in a neutral team voice. Explain process, quantities, implications, limitations and mitigation together. Keep material adverse facts. Do not decide eligibility. State contributions once. Check the original link, version, intended use, terms and citation separately for data, models and packages. Permission to research may not cover redistribution.

Use the latest confirmed spelling and order of contact fields. Do not invent names or dates from a reference. When the actual form supersedes a sample, remove duplicate examples and headings while preserving mandatory blanks and instructions.

## MECE

Mutually exclusive and collectively exhaustive categories cover a defined scope without double counting. Apply the test to sections, issue lists, branches, tables and acceptance rules. Encourage exploration before classification. Keep a natural narrative order where it aids reading.

### Existing report

1. **Define the universe.** Specify subject, time, version, unit and explicit exclusions. Choose one dimension per level, such as function, audience, phase, time, state or priority. Map each requirement to a section, evidence and conclusion.
2. **Test pairs for overlap.** Can a real item land in two categories? Look for synonyms, parent and child at the same level, purposes mixed with methods, time mixed with function and double-counted ownership. Repair with definitions, units, half-open intervals or justified precedence. For a split at 45 test 44, 45 and 46.
3. **Test coverage in reverse.** Start separately from the brief, template, source data and operational reality. Find zeros, empty data, failure, recovery, extremes, missing items and unknowns. Network plans need relay failure, unavailable fallback and recovery. Experiments need splits, comparators, negatives and denominators. Respect exclusions.
4. **Place real cases.** Check five to ten real and boundary cases, or all if fewer. Each exclusive item needs exactly one home. For structured data verify unions, intersections, totals and unique keys over the full table. Reconstruct the list and inspect residual categories. Use a cross-tab or another dimension when legitimate multiple membership exists.
5. **Report impact.** Identify the exact chapter, row or node and the duplicated count or broken path. Use precise domain names. Give shared material one home and cross-reference it elsewhere. Repeating a conclusion in an abstract does not itself duplicate an observation.

### New draft

Define the scope and form a two- or three-level question tree. Give each branch a purpose, membership rule, supporting material and output. Work back from leaves and apply all five checks. Repair authorized gaps and overlaps. For a borderline case record both plausible categories and the evidence that resolves it. Preserve fixed official headings. Mark unknowns explicitly.

### Standalone scoring

The optional MECE structural rubric starts at 100. Subtract 10 per independent overlap, 15 per major omission and 5 per minor omission, with a floor of zero. Count one underlying cause once. Distinguish scoring from repair priority. A critical issue prevents delivery or requires rework, a moderate issue impairs understanding or causes duplicate effort, and a minor improvement can wait. This score covers structure only.

For an explicit MECE audit give scope, score, number of categories and counts first. Then list location, issue, consequence and recommendation in severity order. Keep audits read-only unless edits were authorized. When authorized, fix and recheck, using a small tree if useful. Only a completely tested standalone audit can conclude “All things are MECE. ✓”. In ordinary document work apply the corrections directly and report key changes and open questions.

## Check revisions

Keep source page, values, units, negations, exceptions, final location and reason for changes. This command prints excerpts. Keep them private.

    python scripts/check_content.py original.docx final.docx > changes.json

Review added and removed values, units and links. Then compare clauses, whole sentences and table rows. Swapping costs between stations or exchanging interview speakers can leave the token inventory unchanged. Manually inspect attribution, negation, conditions, quotations, equations, links, fields, revision marks, graphics and content omitted by the reader.
