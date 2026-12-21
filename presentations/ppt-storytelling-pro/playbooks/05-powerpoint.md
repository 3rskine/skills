[English](05-powerpoint.md) · [繁體中文](05-powerpoint.zh-TW.md)

# L5 — Presentation engineering

**Output:** actual deck plus the same plan's physical slides, frames, object instances, sections, navigation edges and visit sequences. Use the available native PPTX workflow where supported. Do not pretend unavailable PowerPoint features work.

## Choose operations after meaning

Do not reveal a directed comparison or improvement arrow before both endpoints are visible; reveal the measured result and the material comparability or causal qualifier together. Verify the spoken claim against the current state, not the next click or a future slide.

Distinguish reading, speaking and appearance order. Start with the required state, then choose an editable shape/chart/table/diagram or sharp authorized image; use appropriate icons/independent background. Keep a visible semantic object stable across states. Use explicit object names and stable IDs; model objects have one semantic role, individual instances belong to one physical slide. `introduce`, `keep`, `move`, `transform`, `exit`, `reappear` describe a lifecycle; replacement of identity is exit + introduce. Use animation for the intended event (input appears, processing, output, comparison, prediction, correction, recombination); not automatic effects after finishing layout. Use sequential static slides or Morph for continuity when that preserves readability and exports; choose entrance/exit/masks only when valid. A masked shape may be in XML but not visible. Check object endpoints, source text, layers and click timing at each actual state. Preserve R/S/A (reading/speaking/appearance) distinction.

## Navigation and scope

Physical order, contiguous sections, conceptual segments, slides, click states and visits differ. Plan navigation using typed edges: explicit link, native Slide Zoom, native Section Zoom, native Summary Zoom if actually supported, and ordinary advance. Do not label a hyperlink or manually composed hub as Office-generated Summary Zoom. Native single-slide vs whole-section coverage differs. Keep a shared entry page when useful. Distinct hubs expose mode and subtopic/range; native Zoom must have correct target, preview and return-to-parent configuration. Each visit specifies actual frames, spoken increment, time and action; returns use the originating hub, not merely a page with same content. Include final dwell, next action and contingency. A useful manual exit is a separate link, not proof of automatic return or reset of native stack. Test abort, Next and re-entry on target desktop; if unavailable state recovery (restart from intended hub) and mark blocked. Avoid untestable nesting. When target environment lacks native behavior, give a real fallback or clearly identify limitation. Optional detail remains with chapter; no arbitrary appendix.

## Build and preserve

Generate with native editable content where practical; use a separate revision file. When editing existing user decks inspect p:sldIdLst, rels, section IDs, timing, hidden slides, masters, fonts and alternate content; preserve extended features with scoped edits rather than unsupported roundtrips. Differentiate literal physical counters, conceptual chapter numbers and data; preserve leading zeros and exclusions. No global replacement of numbers. Refresh every affected thumbnail, note, ID, chapter range and route after a change; don't touch unrelated protected elements. Number-only work must not rewrite notes or layout. For reconstruction keep native objects and lawful independent backgrounds, never screenshot-as-editable; verify reference unknowns.

Render final deck using consistent dimensions/fonts; inspect full slide, thumbnail, crop, initial/intermediate/final/return states. Validate all declared route actions and actual relations/notes with the unified plan and `audit_pptx.py`; that tool doesn't prove visibility or runtime. Count speech plus clicks/pauses/navigation exactly once, preserve buffer and reconcile presenter notes for each route. Create a README playbook with stable logical and actual OOXML IDs, sequence, words, time and fallback if publishing. Derive route inventory from the same plan; no manually maintained duplicate truth.

**Gate:** actual artifact structure matches the plan; no missing targets, stale thumbnails, wrong counters, orphan animation, notes drift or unintended scope changes. Native desktop playback, animation visibility and timings are separate gates, not inferred from XML.
