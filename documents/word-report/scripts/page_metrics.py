"""Read-only page metrics for actual PDF exports. Descriptive signals, not design scores."""
import argparse
import json
import hashlib
from collections import Counter
from pathlib import Path
from statistics import median
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import pymupdf as pdf

def summary(docx):
    ns='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    with ZipFile(docx) as z:
        body=ET.fromstring(z.read('word/document.xml')).find(ns+'body')
    def mm(v):
        return round(int(v)*25.4/1440,2) if v is not None else None
    sections=[]
    for sec in body.iter(ns+'sectPr'):
        size=sec.find(ns+'pgSz')
        margins=sec.find(ns+'pgMar')
        cols=sec.find(ns+'cols')
        if size is None or margins is None:
            continue
        n=int(cols.get(ns+'num','1')) if cols is not None else 1
        explicit=[mm(col.get(ns+'w')) for col in cols.findall(ns+'col')] if cols is not None else []
        avail=int(size.get(ns+'w'))-sum(int(margins.get(ns+k,'0')) for k in ['left','right','gutter'])
        gap=int(cols.get(ns+'space','720')) if cols is not None else 0
        if not 1<=n<=100:
            raise ValueError('Invalid column count')
        sections.append(dict(count=n,usable_mm=mm(avail),columns_mm=explicit or
                            [mm((avail-(n-1)*gap)/n)]*n))
    grids=[[mm(c.get(ns+'w')) for c in t.findall(ns+'gridCol')] for t in body.iter(ns+'tblGrid')]
    return dict(section_layouts=sections,table_grids_mm=grids)

def page_metrics(page):
    if page.rotation:
        raise ValueError('Normalize rotated pages before comparison')
    w,h=page.rect.width,page.rect.height
    if max(w,h)>3000:
        raise ValueError('Expected a report-sized page')
    lines=[]
    fonts=Counter()
    # Layout occupancy in one-point cells. Count overlapping lines/images once.
    mask=bytearray(int(w+1)*int(h+1))
    def mark(b):
        r=pdf.Rect(b)&page.rect
        if r.is_empty:
            return
        x0,y0,x1,y1=r.irect
        for y in range(y0,y1):
            off=y*int(w+1)
            mask[off+x0:off+x1]=b'1'*(x1-x0)
    for block in page.get_text('dict',flags=pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES)['blocks']:
        for line in block.get('lines',[]):
            spans=[s for s in line['spans'] if s['text'].strip()]
            if not spans:
                continue
            for s in spans:
                fonts[round(s['size'],1)]+=len(s['text'].strip())
            r=pdf.Rect(line['bbox'])
            lines.append(r)
            mark(r)
    text_area=mask.count(49)
    mask[:]=bytes(len(mask))
    for obj in page.get_image_info():
        mark(obj['bbox'])
    photos=mask.count(49)
    for l in lines:
        mark(l)
    W,H=int(w+1),int(h+1)
    occupied=[j for j in range(H) if mask.find(b'1',j*W,(j+1)*W)>=0]
    gaps=[b-a-1 for a,b in zip(occupied,occupied[1:])]
    raster=page.get_pixmap(colorspace=pdf.csGRAY,alpha=False,matrix=pdf.Matrix(1,1))
    white=sum(raster.samples.translate(bytes([int(i>=245) for i in range(256)])))
    typical=fonts.most_common(1)[0][0] if fonts else None
    anchors=Counter(round(r.x0/3)*3 for r in lines)
    repeated=sorted(a for a,c in anchors.items() if c>=3)
    flags=[]
    if not fonts: flags.append('check_scan_or_blank')
    if occupied and (h-occupied[-1])/h>.28: flags.append('check_page_end')
    if max(gaps,default=0)>.14*h: flags.append('check_internal_gap')
    if fonts and sum(v for k,v in fonts.items() if k<9)>.10*sum(fonts.values()):
        flags.append('check_small_text')
    return dict(page=page.number+1,size_pt=[round(w,1),round(h,1)],modal_pt=typical,
                max_pt=max(fonts,default=None),max_to_mode=round(max(fonts)/typical,2) if typical else None,
                font_chars=dict(fonts),text_box_pct=round(100*text_area/len(mask),2),
                image_box_pct=round(100*photos/len(mask),2),
                free_layout_pct=round(100*(1-mask.count(49)/len(mask)),2),
                near_white_pct=round(100*white/(raster.height*raster.width),2),
                bottom_free_pct=round(100*(H-occupied[-1]-1)/H,2) if occupied else 100,
                longest_gap_mm=round(max(gaps,default=0)*25.4/72,2),
                line_width_p50_mm=round(median(r.width for r in lines)*25.4/72,2) if lines else None,
                recurring_left_mm=[round(x*25.4/72,1) for x in repeated],review=flags)

def inspect(path,docx=None):
    with pdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass:raise ValueError('Use unlocked PDF')
        result=dict(pdf_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                    pages=[page_metrics(page) for page in doc])
    if docx:
        result.update(summary(docx),docx_sha256=hashlib.sha256(Path(docx).read_bytes()).hexdigest())
    return result

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('pdf',type=Path)
    cli.add_argument('--docx',type=Path)
    cli.add_argument('-o',type=Path)
    opts=cli.parse_args()
    data=json.dumps(inspect(opts.pdf,opts.docx),indent=2,ensure_ascii=False,allow_nan=False)
    if opts.o:
        if opts.o.resolve() in [p.resolve() for p in (opts.pdf,opts.docx) if p]:
            cli.error("Choose a separate JSON output")
        opts.o.write_text(data+'\n',encoding='utf-8')
    else:
        print(data)
