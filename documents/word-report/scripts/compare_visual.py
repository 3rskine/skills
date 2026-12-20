import argparse
from pathlib import Path
import pymupdf as pdf
from studies import resolve, LANGUAGES

def main():
    p = argparse.ArgumentParser(description='Compare reference and candidate at equal width')
    p.add_argument('reference', choices=['01','02','03','04','05','06','07'])
    p.add_argument('candidate', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--lang',choices=LANGUAGES,default='en')
    args = p.parse_args()
    if args.output.suffix.lower() != '.png':
        p.error('Use a new PNG output path')
    paths = [resolve(args.reference,args.lang), args.candidate]
    imgs = [pdf.Pixmap(str(path)) for path in paths]
    heights = [960 * im.height / im.width for im in imgs]
    with pdf.open() as doc:
        page = doc.new_page(width=1980, height=max(heights)+68)
        for x, label, path, height in zip([20,1000], ['REFERENCE '+args.reference, 'CANDIDATE'], paths, heights):
            page.insert_text((x,29), label, fontsize=17, fontname='hebo')
            page.insert_image(pdf.Rect(x,48,x+960,48+height), filename=str(path))
        data = page.get_pixmap().tobytes('png')
    with args.output.open('xb') as stream:
        stream.write(data)
if __name__ == '__main__':
    main()
