"""Render local PDF pages for human review. Does not modify input documents."""
import argparse
import csv
import hashlib
from contextlib import ExitStack
from pathlib import Path
import pymupdf as pdf


def render(doc, i, dpi):
    if doc is None or i >= len(doc):
        return None, ""
    pix = doc[i].get_pixmap(dpi=dpi, alpha=False, annots=True)
    h = hashlib.sha256(f"{pix.width}x{pix.height}:".encode())
    h.update(pix.samples_mv)
    return pix, h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--dpi", type=int, default=144)
    args = parser.parse_args()
    if not 72 <= args.dpi <= 300:
        parser.error("Choose a DPI between 72 and 300")
    with ExitStack() as stack:
        def read(path):
            doc = stack.enter_context(pdf.open(path))
            if not doc.is_pdf or doc.needs_pass:
                parser.error("Expected an unlocked PDF")
            return doc
        new = read(args.file)
        old = read(args.baseline) if args.baseline else None
        if args.output.exists():
            parser.error("Choose a new output directory to avoid stale page images")
        args.output.mkdir(parents=True)
        stream = stack.enter_context((args.output / "index.csv").open(
            "w", encoding="utf-8-sig", newline=""))
        writer = csv.writer(stream)
        writer.writerow(["page", "same_index_pixels", "text_chars", "links",
                         "pixel_sha256", "baseline_sha256", "visual_review"])
        for i in range(max(len(new), len(old) if old else 0)):
            pix, h = render(new, i, args.dpi)
            _, prev = render(old, i, args.dpi)
            if pix is None:
                writer.writerow([i+1, "removed", "", "", "", prev, ""])
                continue
            state = ("no_baseline" if old is None else "added" if not prev
                     else "same" if prev == h else "changed")
            pix.save(args.output / f"page-{i+1:03d}.png")
            page = new[i]
            writer.writerow([i+1, state, len(page.get_text().strip()),
                             len(page.get_links()), h, prev, ""])
        print(f"Rendered {len(new)} pages. Visual review pending.")


if __name__ == "__main__":
    main()
