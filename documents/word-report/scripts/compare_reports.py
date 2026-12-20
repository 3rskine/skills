"""Compare native DOCX structure and render paired PDF pages. Read-only inputs."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import pymupdf as pdf
from docx import Document
from docx.oxml.ns import qn


def inspect(path):
    doc = Document(path)
    imgs = []
    for node in doc.element.body.xpath(".//a:blip"):
        rid = node.get(qn("r:embed"))
        if rid and rid in doc.part.related_parts:
            imgs.append(hashlib.sha256(doc.part.related_parts[rid].blob).hexdigest())
    cells = [cell for table in doc.tables for row in table.rows for cell in row.cells]
    return dict(paragraphs=len(doc.paragraphs),
                styles=dict(Counter(p.style.name for p in doc.paragraphs)),
                tables=[[len(t.rows), len(t.columns)] for t in doc.tables],
                cells=[c.text for c in cells],
                fills=[c._tc.xpath("./w:tcPr/w:shd/@w:fill") for c in cells],
                images=imgs)


def compare(old, new):
    result = {}
    for key in ("cells", "fills"):
        a, b = old.pop(key), new.pop(key)
        result[key] = dict(before=len(a), after=len(b),
                           same_position=sum(x == y for x, y in zip(a, b)))
    result["same_image_bytes"] = sum((Counter(old["images"]) &
                                      Counter(new["images"])).values())
    result["before"] = old
    result["after"] = new
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("before_docx", "after_docx", "before_pdf", "after_pdf", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    result = compare(inspect(args.before_docx), inspect(args.after_docx))
    result["scope"] = ("Body embedded images, body paragraph styles, top-level table grid "
                       "positions including merged cells and direct shading only. "
                       "Equal file bytes do not determine visual or semantic quality.")
    with pdf.open(args.before_pdf) as left, pdf.open(args.after_pdf) as right, pdf.open() as out:
        if any(not x.is_pdf or x.needs_pass for x in (left, right)):
            parser.error("Two unlocked PDF files required")
        args.output.mkdir(parents=True, exist_ok=False)
        result["pages"] = [len(left), len(right)]
        result["visual_review"] = "pending"
        for i in range(max(len(left), len(right))):
            width = max(d[i].rect.width for d in (left, right) if i < len(d))
            height = max(d[i].rect.height for d in (left, right) if i < len(d))
            page = out.new_page(width=2 * width + 48, height=height + 60)
            page.draw_rect(page.rect, fill=(.91, .94, .95), color=None)
            for col, doc in enumerate((left, right)):
                x = 16 + col * (width + 16)
                label = ("BEFORE", "AFTER")[col]
                page.insert_text((x, 28), f"{label}  /  {i+1}", fontname="hebo",
                                 fontsize=14, color=(.1, .26, .34))
                if i >= len(doc):
                    page.insert_text((x, 70), "No corresponding page")
                    continue
                src = doc[i]
                box = pdf.Rect(x, 44, x + src.rect.width, 44 + src.rect.height)
                page.draw_rect(box, fill=(1, 1, 1), color=None)
                if src.get_contents():
                    page.show_pdf_page(box, doc, i)
        out.save(args.output / "compare.pdf", garbage=4, deflate=True)
    (args.output / "structure.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Open compare.pdf for visual review. Structure alone cannot prove improvement.")


if __name__ == "__main__":
    main()
