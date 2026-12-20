"""Build the fictional 90-second briefing. Python 3.10+ and python-pptx 1.x.
Use a fresh output path. The plan and the example's numerical assertions travel together.
"""
import argparse
from pathlib import Path
import json
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Pt

import sys
base = Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/"scripts"))
from native_parts import shape, alt, label, rgb
plan = json.loads((base/'plan.json').read_text(encoding='utf8'))
rows = plan['evidence'][2]['rows']
tot = sum(row[1] for row in rows)
on = sum(row[2] for row in rows)
late = [row[1]-row[2] for row in rows]
# This example's words, units, grid and axis describe this exact snapshot.
assert (tot,on,late)==(360,300,[0,24,36])
ink, paper, muted, mid = '0D2C3C','FBFAF5','405969','C3D1CF'
white, teal, mint, rust, apricot = 'FFFFFF','006C63','81DFCC','A33816','FFAA70'
prs=Presentation()
prs.slide_width=Pt(960)
prs.slide_height=Pt(540)
prs.core_properties.author='Skills design examples'
prs.core_properties.last_modified_by='Skills design examples'
prs.core_properties.title='潮位觀測網｜兩分鐘內到了幾筆？'
prs.core_properties.comments='Original fictional training example. No field measurements.'


def frame(i):
    spec=plan['pages'][i]
    s=prs.slides.add_slide(prs.slide_layouts[5])
    assert s.slide_id==spec['slide_id']
    dark=i in [0,3]
    fill=s.background.fill
    fill.solid()
    fill.fore_color.rgb=rgb(ink if dark else paper)
    fg=white if dark else ink
    soft='BDD4DE' if dark else muted
    accent=mint if dark else teal
    label(s,'title',spec['title'],50,66,866,60,34,fg,True,holder=s.shapes.title)
    label(s,'series','潮位觀測網    /    模擬演練',52,21,380,25,14,accent,True)
    label(s,'chapter',['到達時效','單筆判讀','站別比較','複測決策'][i],700,21,210,25,14,soft,True,'right')
    shape(s,'top-rule',52,54,856,1,'396070' if dark else mid)
    shape(s,'bottom-rule',52,474,856,1,'396070' if dark else mid)
    label(s,'footer',['同一批 360 筆讀值，按站號與序號去重。','時間線為單筆示例，不能用來推算其餘讀值的延遲。','三站各應收 120 筆。逾時筆數只能指出優先調查的站點。','複測須沿用同一個 120 秒期限和去重規則。'][i],52,484,790,33,14,soft)
    label(s,'page',f'{i+1}/4',818,484,90,33,15,soft,True,'right',True)
    notes=s.notes_slide.notes_text_frame
    v=plan['routes'][0]['visits'][i]
    notes.text=v['say']+'\n\n'+v['cue']+'\n預估 '+str(v['seconds'])+' 秒。資料為虛構案例。'
    return s


def opening():
    s=frame(0)
    label(s,'criteria','目標為至少 90% 的讀值在採樣後 120 秒內送達。',52,130,830,34,20,'D0E1E7')
    label(s,'evidence-coverage','83.3%',45,204,329,123,95,mint,True,latin=True)
    label(s,'count','300 筆準時送達',52,327,320,44,28,white,True)
    label(s,'base','分母包含逾時的 60 筆',52,380,316,28,17,'B9D3DD')
    g=s.shapes.add_group_shape()
    g.name='arrival-grid'
    alt(g,'每格一筆，十排圓點表示三百筆準時，兩排方點表示六十筆逾時。')
    for j in range(tot):
        is_late=j>=on
        x,y=402+(j%30)*17,193+(j//30)*17
        shape(g,'observation-'+str(j+1),x,y,10,10,apricot if is_late else mint,
              MSO_SHAPE.RECTANGLE if is_late else MSO_SHAPE.OVAL)
    label(s,'legend-yes','圓點   300 筆準時',402,407,230,28,17,mint,True)
    label(s,'legend-late','方點   60 筆逾時',665,407,245,28,17,apricot,True,'right')


def timing():
    s=frame(1)
    label(s,'scenario','假設站端斷線，讀值暫存 7 分鐘後才送達。期限從採樣當下起算。',52,131,835,36,20,muted)
    # 110 points per minute on the same baseline.
    x0=92
    shape(s,'timely-window',x0,286,220,6,teal)
    shape(s,'late-window',x0+220,286,550,6,rust)
    for j in range(8):
        x=x0+j*110
        if j not in [0,2,7]:
            shape(s,'minute-'+str(j),x-1,282,2,14,rust if j>2 else teal)
    for j,stamp,title in [(0,'09:00','採樣'),(2,'09:02','準時截止'),(7,'09:07','首次收件')]:
        x=x0+j*110
        color=teal if j<7 else rust
        shape(s,'mark-'+str(j),x-9,280,18,18,color,MSO_SHAPE.OVAL)
        label(s,'time-'+str(j),stamp,x-74,195,148,44,32,color,True,'center',True)
        label(s,'point-'+str(j),title,x-79,236,158,30,18,ink,True,'center')
    label(s,'allowance','含第 120 秒',x0,312,220,34,18,teal,True,'center')
    label(s,'evidence-deadline','逾時 5 分鐘',312,312,550,34,19,rust,True,'center')
    label(s,'effect','這筆讀值計入收齊率，但不計入準時率的分子。',52,390,856,49,24,ink,True)


def sites():
    s=frame(2)
    label(s,'measure','逾時筆數，依測站統計',52,147,550,34,18,muted,True)
    # A zero is shown with a number, never with an artificial minimum bar.
    g=s.shapes.add_group_shape()
    g.name='evidence-location'
    alt(g,'北岬零筆，東灣二十四筆，南堤三十六筆逾時。')
    for j,((site,expected,ok),v) in enumerate(zip(rows,late)):
        y=202+j*73
        c=rust if j==2 else ink
        label(g,'station-'+str(j),site,52,y-4,86,42,23,c,True)
        if v:
            shape(g,'bar-'+str(j),144,y,v*10,31,rust if j==2 else '527084')
        label(g,'late-'+str(j),str(v),155+v*10,y-4,66,42,25,c,True,latin=True)
    shape(g,'zero-axis',142,193,2,199,mid)
    shape(s,'divider',588,181,1,222,mid)
    label(s,'fraction','60%',625,176,283,109,78,rust,True,latin=True)
    label(s,'ratio-label','南堤占所有逾時的比例',629,287,290,40,20,ink,True)
    label(s,'fraction-source','36 筆 ÷ 60 筆',629,335,280,39,20,muted)
    label(s,'priority','先調閱南堤的收件紀錄，再與斷線時間比對。',52,413,856,40,21,teal,True)


def close():
    s=frame(3)
    label(s,'criteria','若下輪仍應收 360 筆，至少要有 324 筆在兩分鐘內送達。',52,132,870,35,20,'D0E1E7')
    for j,(n,name,x,color) in enumerate([('324','最低準時筆數',57,white),('300','本輪準時筆數',387,white),('24','還差的筆數',704,mint)]):
        label(s,'evidence-action' if j==2 else 'term-'+str(j),n,x,197,202,115,85,color,True,'center',True)
        label(s,'explain-'+str(j),name,x,315,202,40,19,color,True,'center')
    for x,t in [(281,'−'),(603,'=')]:
        label(s,'operator-'+str(x),t,x,211,78,82,54,'A1C0CD',False,'center',True)
    label(s,'next','先查南堤，再用相同條件複測三站。',52,389,855,54,26,mint,True)


def alternative():
    # Preserve the three-indicator opening for a side-by-side design study.
    s=frame(0)
    s.shapes.title.text_frame.paragraphs[0].runs[0].text='三站回傳概況'
    for j,(val,title,sub) in enumerate([('100%','收齊率','結算前收到 360 筆'),
                                        ('83.3%','準時率','120 秒內收到 300 筆'),
                                        ('90%','目標','至少 324 筆準時')]):
        x=38+j*300
        label(s,'stat'+str(j),val,x,182,278,98,71,mint,True,'center',True)
        label(s,'caption'+str(j),title,x,290,278,40,23,white,True,'center')
        label(s,'value'+str(j),sub,x,340,278,35,16,'D0E1E7',False,'center')
    s.notes_slide.notes_text_frame.text='開場對照稿。從左至右分別為收齊率、準時率與目標。資料為虛構案例。'
    prs.core_properties.title='潮位觀測網｜三項指標開場對照'


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--alternate-opening',action='store_true',help='Make only the one-slide design alternative')
    args=ap.parse_args()
    out=args.output
    if out.exists() or out.suffix.lower()!='.pptx':
        ap.error('Choose an unused .pptx filename')
    if args.alternate_opening:
        alternative()
    else:
        opening()
        timing()
        sites()
        close()
    prs.save(out)
