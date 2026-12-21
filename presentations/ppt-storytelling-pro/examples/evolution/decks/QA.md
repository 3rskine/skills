# Archive verification / 歷史檔驗收

Release: 1.0.0 (unchanged). Scope: 15 source-derived complete milestone decks, 242 physical slides.

| Check | Result |
|---|---|
| Ordered source physical slide IDs and native shape ID lists | Exact match for 15/15 |
| Native timing XML C14N and slide/section Zoom object-type sequence compared to private source | Exact match for 15/15; 57 timing slides, 118 native Zoom objects |
| Source embedded media hash compared against published embedded media | Zero original source media bytes retained across all 15 |
| OOXML package opening, relationship target resolution, external links | All packages open and targets resolve; zero external relationships |
| Static PDF export | All 15 exported; 10 hidden physical slides rendered in private QA copies too |
| Visual inspection | Full archive contact sheets and key source-derived comparisons reviewed; original defects and marked omitted media remain visible |
| Wrong footer and intermediate return | L08 p2 02 / 07 → L09 p2 02 / 06; P02 p8 lacks Deep view return, P03 p8 includes it |
| Data and identity redaction | Private identifiers, measured results, date/rank labels, third-party artwork and notes scrubbed; product numbers replaced with fictional figures |

The published snapshots retain original structure, not exact original imagery. Original results were withheld; some charts retain unlabelled shapes solely for visual composition analysis, and some images are explicitly marked omitted. No author-level edit log was available. A static render shows a final state, not the sequence of animation states; PowerPoint runtime, precise Zoom return behavior, accessibility and newcomer comprehension require separate live verification. No assertion is made that a historical error is suitable for use as a template.

Run `python tests/test_evolution.py` to validate the downloadable files, the reviewed asset inventory links, slide counts, case coverage, fixed version, and representative intentionally different controls.
