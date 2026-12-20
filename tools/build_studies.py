"""Rebuild bilingual report benchmarks from repository examples and data.

Run from an actual checkout. PNG rendering uses resvg-py and Microsoft JhengHei.
Use --dest to preview changes. The published PNGs work without the renderer.
"""
from pathlib import Path
import argparse
import hashlib
import json
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'visuals/icon-flowchart'
WORD = ROOT/'documents/word-report'
INK = '#102f3e'
SOFT = '#405d6e'
SEA = '#007469'
RUST = '#a94324'
BLUE = '#196793'
GUIDE = '#c0d1d5'
TRACK = '#e3ebeb'
WHITE = '#ffffff'
EXAMPLES = {'01':'community','02':'retrieval','03':'coast/metrics','draft':'coast/initial'}


def chart(key, lang):
    zh = lang=='zh-TW'
    def tr(en, tw):
        return tw if zh else en
    def text(x,y,s,size=23,color=INK,anchor='start',bold=False):
        w=700 if bold else 400
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
                     f'fill="{color}" font-weight="{w}">{escape(s)}</text>')
    def bar(x,y,w,h,c):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
    def dot(x,y,c):
        parts.append(f'<circle cx="{x}" cy="{y}" r="9" stroke="#fff" stroke-width="2" fill="{c}"/>')
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="430" '
           'viewBox="0 0 1080 430" font-family="Microsoft JhengHei, Noto Sans TC, Arial, sans-serif">']
    bar(0,0,1080,430,'#fafbf9')
    text(36,43,tr('FIELD NOTES    /    SIMULATED DATA','觀測紀錄    /    模擬資料'),18,SEA,bold=True)
    text(1044,43,key,18,SEA,'end',True)
    bar(36,119,1008,2,GUIDE)
    bar(36,363,1008,2,GUIDE)
    if key=='04':
        text(36,92,tr('24 more readings would have met the target','距離準時率目標還差 24 筆'),34,bold=True)
        for j,(name,count,c) in enumerate([(tr('On time','準時送達'),300,SEA),(tr('Target','目標'),324,BLUE)]):
            y=171+92*j
            text(36,y+33,name,25,bold=True)
            bar(202,y,612,48,TRACK)
            bar(202,y,612*count/360,48,c)
            text(223,y+33,f'{count} / 360',25,WHITE,bold=True)
            text(1044,y+35,f'{count/360:.1%}',32,c,'end',True)
        note=tr('Both rows count all 360 readings. The 90% threshold requires 324 on time.',
                '兩列的分母都含 360 筆應收資料。要達到 90%，至少需有 324 筆在期限內送達。')
    elif key=='05':
        text(36,92,tr('The largest gain was at site C','C 站的準時率增幅最大'),34,bold=True)
        text(36,165,tr('Site','測站'),19,SOFT)
        text(216,165,tr('First run','初測'),19,SOFT,'end')
        text(846,165,tr('Rerun','複測'),19,SOFT)
        text(1044,165,tr('Change','差值'),19,SOFT,'end')
        for j,(a,b) in enumerate([(100,100),(80,85),(70,90)]):
            y=206+j*56
            text(40,y+8,'ABC'[j],25,bold=True)
            text(216,y+8,f'{a}%',24,SOFT,'end')
            bar(260,y-1,544,2,GUIDE)
            x0,x1=260+(a-65)*544/35,260+(b-65)*544/35
            bar(x0,y-3,x1-x0,6,SEA)
            dot(x0,y,SOFT)
            if b!=a:
                dot(x1,y,SEA)
            text(846,y+8,f'{b}%',24,SEA,bold=True)
            d=b-a
            text(1044,y+8,(f'+{d}' if d else '0')+tr(' pp',' 百分點'),22,INK,'end',True)
        note=tr('120 unique readings per site per run. Gains are in percentage points.',
                '每站每次各有 120 筆不同觀測。兩次準時率相減，單位為百分點。')
    elif key=='06':
        text(36,92,tr('All 360 arrived, including 60 late readings','360 筆都已收到，其中 60 筆逾時'),34,bold=True)
        for x,count,c,s in [(36,300,SEA,tr('On time','準時')),(876,60,RUST,tr('Late','逾時'))]:
            text(x,181,s,24,c,bold=True)
            bar(x,203,count*2.8,72,c)
            text(x+20,251,str(count),32,WHITE,bold=True)
            text(x,324,f'{count/360:.1%}',24,SOFT,bold=True)
        note=tr('Count each reading once at first receipt. Retries do not increase the total.',
                '每筆觀測只按首次收到的時間計入一次。重送不增加總數。')
    else:
        text(36,92,tr('Exactly two minutes still counts as on time','剛好在兩分鐘送達，仍計入準時'),34,bold=True)
        x0=66
        step=134
        bar(x0,222,step*2,6,SEA)
        bar(x0+step*2,222,step*5,6,RUST)
        for j in range(8):
            bar(x0+step*j,217,2,16,SOFT)
        for j,cap,c,anchor in [(0,tr('Sample','取樣'),INK,'start'),(2,tr('On time','準時'),SEA,'middle'),
                               (7,tr('5 min late','逾時 5 分鐘'),RUST,'end')]:
            x=x0+j*step
            dot(x,225,c)
            text(x,192,f'09:0{j}',28,c,anchor,True)
            text(x,283,cap,24,c,anchor,True)
        text(670,325,tr('One tick per minute','每一格為 1 分鐘'),19,SOFT,'middle')
        note=tr('Compare two possible first receipts of the same sample. Reconnecting never restarts the clock.',
                '兩個送達時間是同一筆資料的兩種假設。恢復連線時，時限仍從原始取樣算起。')
    text(36,405,note,20,SOFT)
    return '\n'.join(parts+['</svg>'])


def build(dest):
    import resvg_py
    index={}
    for lang,suffix in (('zh-TW',''),('en','.en')):
        folder=dest/lang
        folder.mkdir(exist_ok=True,parents=True)
        sources={}
        for name,stem in EXAMPLES.items():
            image = SOURCE/'examples'/(stem+suffix+'.png')
            sources[name]=(image.read_bytes(),image.relative_to(ROOT).as_posix())
        for key in ('04','05','06','07'):
            sources[key]=(resvg_py.svg_to_bytes(svg_string=chart(key,lang),zoom=2.0),
                          'tools/build_studies.py#'+key)
        for key,(data,source) in sources.items():
            target=folder/(key+'.png')
            target.write_bytes(data)
            index[target.relative_to(dest).as_posix()]={'source':source,'sha256':hashlib.sha256(data).hexdigest()}
    (dest/'index.json').write_bytes((json.dumps(index,sort_keys=True,indent=2)+'\n').encode())
    print(len(index),'report references in',dest)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dest',type=Path,default=WORD/'assets/studies')
    build(ap.parse_args().dest)
