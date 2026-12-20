"""Make a contact sheet or paired A/B proof from actual PDF exports. Requires PyMuPDF."""
import argparse
from pathlib import Path


def indices(expr, count):
    result = list(range(count)) if not expr else [int(v)-1 for v in expr.split(',')]
    if not result or any(n < 0 or n >= count for n in result):
        raise ValueError('Use existing 1-based page numbers')
    return result


def run(args):
    import pymupdf as fitz
    from contextlib import ExitStack
    width = args.width
    if args.output.suffix.lower() != '.png' or args.output.exists():
        raise ValueError('Use a fresh .png path')
    if not 240 <= width <= 1800:
        raise ValueError('Width must be 240–1800 pixels per frame')
    with ExitStack() as stack:
        current = stack.enter_context(fitz.open(args.pdf))
        selected = indices(args.pages, len(current))
        frames = [(current, i, 'CURRENT') for i in selected]
        if args.baseline:
            old = stack.enter_context(fitz.open(args.baseline))
            old_ids = indices(args.before_pages or args.pages, len(old))
            if len(old_ids) != len(selected):
                raise ValueError('Pair matching content with --pages and --before-pages')
            frames = [f for i,j in zip(selected,old_ids) for f in
                      ((old,j,'BEFORE'),(current,i,'CURRENT'))]
        elif args.before_pages:
            raise ValueError('--before-pages requires --baseline')
        heights = [round(width * d[i].rect.height / d[i].rect.width) for d,i,_ in frames]
        row_h = max(heights)+48
        full_h = ((len(frames)+1)//2)*row_h+16
        if len(frames)>16 or (2*width+48)*full_h > 46000000 or full_h>14000:
            raise ValueError('Select fewer frames per sheet with --pages')
        out = stack.enter_context(fitz.open())
        page = out.new_page(width=2*width+48,height=full_h)
        page.draw_rect(page.rect, color=None, fill=(.91,.93,.94))
        for k, ((doc,i,label),h) in enumerate(zip(frames,heights)):
            x = 16 + (k%2)*(width+16)
            y = 16 + (k//2)*row_h
            lang = getattr(args, 'lang', 'en')
            if lang == 'zh-TW':
                caption = ('原稿' if label == 'BEFORE' else '成稿') if args.baseline else '第'
                page.insert_text((x,y+15),f'{caption} {i+1:02} 頁',fontname='china-t',fontsize=13,color=(.08,.2,.24))
            else:
                page.insert_text((x,y+15),f'{label}    {i+1:02}',fontname='hebo',fontsize=13,color=(.08,.2,.24))
            box = fitz.Rect(x,y+30,x+width,y+30+h)
            page.draw_rect(box, color=None, fill=(1,1,1))
            page.show_pdf_page(box, doc, i)
        png = page.get_pixmap().tobytes('png')
    with args.output.open('xb') as f:
        f.write(png)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pdf',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--pages',help='1-based numbers, e.g. 1,3,4')
    ap.add_argument('--baseline',type=Path)
    ap.add_argument('--before-pages',help='Match these baseline pages to --pages in order')
    ap.add_argument('--lang',choices=('en','zh-TW'),default='en',help='Labels on the proof sheet')
    ap.add_argument('--width',type=int,default=580)
    run(ap.parse_args())
