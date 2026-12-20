[English](VERIFY.md) · [繁體中文](VERIFY.zh-TW.md)

# Test what a reader can actually find

| Medium | Reader task | A result that should fail |
|---|---|---|
| [Diagram](visuals/icon-flowchart/examples/coast/README.md) | Follow the delayed reading and find where the two paths deduplicate | A valid SVG leaves the retry condition to guesswork |
| [Word](documents/word-report/examples/coast/README.md) | Check the header, compare 60 late readings with the 24-reading shortfall and confirm both in the native table | An illustration marked for replacement returns unchanged on a different page |
| [PowerPoint](presentations/ppt-storytelling-pro/examples/seats/README.md) | Count empty seats and check the two different groups of 15 in the notes | A chart-sized title box is named as the evidence shape |

To repeat the experiment, give a new author only the original task, the installed skill and an output location. Keep later human or agent repairs apart from first submissions. Mark any overlap between the task and bundled examples.

## Fresh installation and provenance

Use a full 40-character commit and tools from the same revision. Have the official skill installer download into a new directory. This Bash example assumes a local source checkout for the verification script. Point the skill launcher at the clean installation. Exclude prior installs, project directories, earlier results and private benchmarks from the trial.

    REF=$(git rev-parse HEAD)
    DEST=$(mktemp -d)
    python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo 3rskine/skills --method download --ref "$REF" --dest "$DEST" --path visuals/icon-flowchart documents/word-report presentations/ppt-storytelling-pro
    python tools/verify_install.py "$DEST" --ref "$REF" --record installed.json
    python tools/verify_install.py "$DEST" --ref "$REF" --after --record after.json

Run the final line only after production. It accounts for generated Python caches separately. Missing, changed, redirected or extra files still fail. Only these three skill folders are compared. File identity cannot enforce OS permissions or prove which references an author actually opened. Check access records and outputs separately. When using --archive with a saved GitHub ZIP, establish its provenance independently.

## Exercise each failure separately

1. After reflow, find the quantity supporting each citation in the final art. Compare explicit units across reports with [check_references.py](documents/word-report/scripts/check_references.py) and --peer.
2. Inspect the tick in the real slide. Identify successes, confirmed misses and unresolved items separately. Compare two plans with [outcomes.py](presentations/ppt-storytelling-pro/scripts/outcomes.py).
3. Trace each payload to its producer using [check_routes.py](visuals/icon-flowchart/scripts/check_routes.py) and both actual renderings. Walk the same event just before, at and after the boundary.
4. [Public references](documents/word-report/assets/studies/index.json) 01–03 and the early draft use the diagram examples. Charts 04–07 are synthetic. Use [build_studies.py](tools/build_studies.py) with --dest pointing to a scratch folder to rebuild them. Fonts and renderer versions can change pixels.

## What independent trials uncovered

- The reservation diagram preserved both paths but omitted the comparison. Rendering with `--compare` now creates that file. [The dispatch case](visuals/icon-flowchart/examples/community.md) tests two concurrent checks and an explicit return.
- An early report included a page inventory but omitted the threshold and recovery test. A visual review found two copied diagrams that needed revision. The delivery tool checks records against both PDFs. It cannot decide what the picture means. Private sources are not included.
- A short talk lacked a plan. In another trial three slide titles were incorrectly named as evidence. The new authoring helper produces a single v5 plan. The scanner rejected the three headings and accepted an independently repaired copy bound to visible objects.

The follow-up [paired trial](TRIALS.md) records what remained unresolved. Neither trial estimates an average improvement.

## Reproduce the checks

Use Python 3.10 or later from the repository root. Word requires python-docx and PyMuPDF. Basic SVG and deck checks use the standard library. To rebuild examples install resvg-py and python-pptx 1.x. The desktop examples used Microsoft JhengHei and Arial. Re-export in the intended application.

    python -m pip install python-docx pymupdf resvg-py "python-pptx>=1,<2"
    python tools/test_install.py
    python visuals/icon-flowchart/scripts/test_routes.py
    python documents/word-report/tests/test_references.py
    python visuals/icon-flowchart/scripts/test_render.py
    python documents/word-report/tests/test_tools.py
    python documents/word-report/tests/test_report_proof.py
    python presentations/ppt-storytelling-pro/tests/run_all.py
    python presentations/ppt-storytelling-pro/scripts/audit_public_assets.py
    python tools/check_languages.py

The diagram suite checks reproducibility, endpoints, ambiguous paths, feedback and label lengths. Compare the actual typography at publication size. The Word suite uses synthetic report pairs and mutations of attribution, table cells, image positions and review files. Check native vector objects and protected originals manually. The presentation tests cover routes, evidence, visual arithmetic and public assets. Use proof_deck.py on a real PDF export. Test playback, timing and audience understanding independently.

## What the language check covers

Run [the bilingual checks](tools/check_languages.py) from the repository root. They verify reciprocal guide links, diagram structure and labels, native Word tables and 12 editable presentations. The presentation suite examines 34 slides per language including notes, object counts, physical IDs, return routes and regenerated cues for timed talks. It rebuilds both seat plans from their short authoring scripts and rejects mismatched slide IDs. The two visual workshops have no timed route. Use the actual slides to review meaning, line breaks and navigation.
