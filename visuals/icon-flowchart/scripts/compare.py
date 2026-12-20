"""Render an equal-width comparison of real PNG/JPEG exports. Requires PyMuPDF."""
import argparse
from pathlib import Path


def compare(first, second, target, width):
    import pymupdf as pdf
    if not 240 <= width <= 2400 or target.suffix.lower() != '.png':
        raise ValueError('Use 240–2400 px per sample and an unused PNG output path')
    heights = []
    for path in (first, second):
        im = pdf.Pixmap(str(path))
        heights.append(round(width * im.height / im.width))
    if max(heights) > width * 5:
        raise ValueError('Compare matching sections of long pages')
    with pdf.open() as doc:
        page = doc.new_page(width=width*2+48, height=max(heights)+61)
        page.draw_rect(page.rect, fill=(.91,.93,.94), color=None)
        for i, (path, h, title) in enumerate(zip((first,second), heights, ('A    REFERENCE', 'B    CANDIDATE'))):
            x = 16+i*(width+16)
            page.insert_text((x,27), title, fontname='hebo', fontsize=14, color=(.07,.18,.22))
            box = pdf.Rect(x, 45, x+width, 45+h)
            page.draw_rect(box, fill=(1,1,1), color=None)
            page.insert_image(box, filename=str(path))
        png = page.get_pixmap().tobytes('png')
    with target.open('xb') as f:
        f.write(png)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('reference', 'candidate', 'output'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--width', type=int, default=760, help='Display width of each image in pixels')
    args = parser.parse_args()
    compare(args.reference, args.candidate, args.output, args.width)
