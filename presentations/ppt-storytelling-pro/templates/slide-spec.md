[English](slide-spec.md) · [繁體中文](slide-spec.zh-TW.md)

# Frame and native implementation spec (L4–L5)
For each page: ID, section, role (claim/required evidence/optional depth/navigation/recap/resource), audience question/answer/new knowledge/next question, rubric and evidence ID, new terms/prerequisites, headline/context, thread callback, actual spoken script, entry/exit and time.
- Refer to visual-system.md: semantic/instance IDs, previous and next use, mechanism.md mapping.
- Semantic grammar and two candidate compositions (required for representative difficult frames): what relation, why choose it, which text can the visual replace?
- Source assets: provenance, use/crop/annotate/reconstruct/omit reason, legibility, evidence vs context, logo.
- Typography roles, size ratio, weight, spacing/leading, semantic line breaks; common boundaries, alignment, baseline, group spacing, first focus.
- Background purpose, independent image, crop, blur/mask/contrast, compare two intensities, Z0–Z6; rationale if omitted.
- Cognitive load: new concepts, recalled knowledge, visual search locations, stable objects, deletion test; screen vs speaker responsibility.

| Object ID | Role | Text/value | Position/size | Size/weight/color | Layer/group | Source |
|---|---|---|---|---|---|---|

| Relation ID | from | to | type | label | route | stroke/dash/arrow | evidence |
|---|---|---|---|---|---|---|---|
Chart T/I/F, raw data/split/period/units, axes, conditions. Expected intentional overlap; no unintended occlusion.
R reading order (object IDs) → S speaking → A appearance. Each click:

| click | before | enter/exit group | pointing/spoken cue | after | next question | seconds |
|---|---|---|---|---|---|---|
Zoom: native type, source, target/section ID, actual thumbnail, return, next action, fallback. Never fake unsupported behavior.
Acceptance: final render, actual title, legibility, correct relations, each state, desktop result, failed checks.
Map back to segment/frame IDs. Predictions list clues, withheld answer cues, reveal timing, transfer and exit judgment. Check cross-page IDs/positions. Local revisions record before/after visual, notes, order, page numbers and protected scope.
