[English](README.md) · [繁體中文](README.zh-TW.md)

# Word Report

[Start here](guide.md) · [Editable Word file](examples/coast/coast.en.docx) · [Two-page PDF](examples/coast/coast.en.pdf) · [Revision and first export](examples/coast/README.md)

![Two pages with a numerical comparison, editable table, routing diagram and cutoff test](examples/coast/preview.en.png)

Install this directory on its own. Invoke `$word-report` or `/word-report` with the source, audience and constraints. The skill integrates evidence review, MECE, illustration and page-by-page checks.

- Choose the [domain](references/domain.md) and verify [source claims and exceptions](references/source-and-mece.md).
- Use the [page and figure workflow](references/proof-workflow.md) to generate actual comparisons. The final check detects missing evidence and counts reused images in the exported pages. The author still needs to interpret each illustration.
- Complete [five delivery checks](references/delivery.md) including the same-version PDF, original attachments, correct links and protected content.

The tools require Python 3.10+, PyMuPDF and python-docx. To recreate this example also install resvg-py and the matching fonts. Pagination varies across environments. Treat reference images as internal design aids. Check permission before redistributing any reference content.


[Public study sources and digests](assets/studies/index.json) · [Tabler license](assets/studies/Tabler-LICENSE.txt). Studies 01–03 and the draft use diagram examples from this repository. Rebuild simulated charts 04–07 with tools/build_studies.py in the source checkout.
