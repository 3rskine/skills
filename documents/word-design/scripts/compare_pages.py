"""Render old/new page pairs at 150 dpi. Never modify the input PDFs."""
import argparse
import json
from pathlib import Path
import pymupdf as pdf
from PIL import Image

def review(a):
    old, new = pdf.open(a.old), pdf.open(a.new)
    pairs = (json.loads(a.map.read_text(encoding="utf-8-sig")) if a.map
             else [[n, n] for n in range(1, len(old) + 1)])
    errors, rows = [], []
    for side, doc in enumerate((old, new)):
        if {p[side] for p in pairs} != set(range(1, len(doc) + 1)):
            raise ValueError("Map must cover every page. Use --map for different page counts.")
    if not set(a.lock) <= set(range(1, len(old) + 1)):
        raise ValueError("Unknown locked page")
    a.out.mkdir(parents=True)
    for i, j in pairs:
        left, right = old[i-1], new[j-1]
        pix = [p.get_pixmap(dpi=150, colorspace=pdf.csRGB, alpha=False) for p in (left, right)]
        same = left.rect == right.rect and pix[0].digest == pix[1].digest
        if i in a.lock and not same:
            errors.append(f"Locked page {i} changed")
        for link in right.get_links():
            if link["kind"] == pdf.LINK_GOTO and not 0 <= link.get("page", -1) < len(new):
                errors.append(f"Broken target on {j}")
        canvas = Image.new("RGB", (sum(q.width for q in pix)+12, max(q.height for q in pix)), "#d0d5da")
        for q, x in zip(pix, (0, pix[0].width+12)):
            canvas.paste(Image.frombytes("RGB", (q.width,q.height),q.samples), (x,0))
        name = f"{i:03d}-{j:03d}.png"
        canvas.save(a.out/name, compress_level=2)
        rows.append(dict(old=i, new=j, identical=same, image=name))
    (a.out/"audit.json").write_text(json.dumps(dict(pairs=rows,errors=errors),indent=2),encoding="utf8")
    if errors:
        raise SystemExit(errors)
    print(len(rows), "pairs,", sum(r["identical"] for r in rows), "identical. Review visually.")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ("old", "new", "out"):
        ap.add_argument(key, type=Path)
    ap.add_argument("--map", type=Path)
    ap.add_argument("--lock", nargs="+", type=int, default=[])
    review(ap.parse_args())
