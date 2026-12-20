"""Rebuild the editable, fictional Word example. Needs python-docx and resvg-py."""
import argparse
import io
from pathlib import Path
from html import escape
import resvg_py
from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE=Path(__file__).resolve().parent
INK, TEAL, MUTED, RUST = '0D2C3C','006B62','425B68','A33816'
ROWS=[('北岬',120,120),('東灣',120,96),('南堤',120,84)]
TOTAL=sum(r[1] for r in ROWS)
ON=sum(r[2] for r in ROWS)
assert (TOTAL, ON, TOTAL-ON)==(360,300,60)
doc=Document()
sec=doc.sections[0]
sec.page_width,sec.page_height=Mm(210),Mm(297)
sec.top_margin=Mm(23)
sec.bottom_margin=Mm(21)
sec.left_margin=sec.right_margin=Mm(21)
sec.header_distance=Mm(11)
sec.footer_distance=Mm(10)
doc.core_properties.author='Skills design examples'
doc.core_properties.last_modified_by='Skills design examples'
doc.core_properties.title='潮位觀測網｜從收齊率到準時率'
doc.core_properties.comments='Fictional data, for layout demonstration only.'
normal=doc.styles['Normal']
normal.font.name='Arial'
normal.font.size=Pt(11)
normal._element.rPr.rFonts.set(qn('w:eastAsia'),'Microsoft JhengHei')
normal.paragraph_format.line_spacing=1.35
normal.paragraph_format.space_after=Pt(5)


def item(tag,**kw):
    el=OxmlElement('w:'+tag)
    for k,v in kw.items():
        el.set(qn('w:'+k),str(v))
    return el


def run(p,s,size=11,color=INK,bold=False):
    r=p.add_run(s)
    r.font.name='Arial'
    r._element.rPr.rFonts.set(qn('w:eastAsia'),'Microsoft JhengHei')
    r.font.size=Pt(size)
    r.font.color.rgb=RGBColor.from_string(color)
    r.font.bold=bold
    r.font.italic=False
    return r


def para(s,size=11,col=INK,bold=False,style='Normal',before=0,after=5,leading=1.35):
    p=doc.add_paragraph(style=style)
    f=p.paragraph_format
    f.space_after=Pt(after)
    f.space_before=Pt(before)
    f.line_spacing=leading
    f.keep_together=True
    if style.startswith('Heading'):
        f.keep_with_next=True
    run(p,s,size,col,bold)
    return p


def section(k,s):
    p=para(s,15,INK,True,'Heading 2',12,5,1.2)
    if k:
        p.clear()
        run(p,k+'    ',12,TEAL,True)
        run(p,s,15,INK,True)


def heading(k,s,br=False):
    p=para(k,10,TEAL,True,after=4)
    p.paragraph_format.page_break_before=br
    p.paragraph_format.keep_with_next=True
    para(s,23,INK,True,'Heading 1',0,8,1.17)


def furniture(en=False):
    for p in (sec.header.paragraphs[0],sec.footer.paragraphs[0]):
        p.style=doc.styles['Normal']
        p.paragraph_format.space_after=Pt(0)
        p.paragraph_format.tab_stops.add_tab_stop(Mm(168),WD_TAB_ALIGNMENT.RIGHT)
        p.paragraph_format.line_spacing=1
    p=sec.header.paragraphs[0]
    run(p,'TIDE GAUGES     /     FIELD NOTES' if en else '潮位觀測網     /     FIELD NOTES',9,TEAL,True)
    run(p,'\tService quality     •     Simulation' if en else '\t通訊品質檢核     •     模擬演練',9,MUTED)
    p=sec.footer.paragraphs[0]
    run(p,'Source   /   Simulated data from three stations.' if en else '資料來源　虛構三站回傳紀錄，僅供教學。',9,MUTED)
    run(p,'\t',9)
    p._p.append(item('fldSimple',instr='PAGE'))
    run(p,'   /   ',9,MUTED)
    p._p.append(item('fldSimple',instr='NUMPAGES'))


def table(caption,rows,widths,numeric=True,pad=5):
    p=para(caption,9.5,TEAL,True,'Caption',7,5,1.1)
    p.paragraph_format.keep_with_next=True
    table=doc.add_table(rows=len(rows),cols=len(widths))
    table.alignment=WD_TABLE_ALIGNMENT.CENTER
    table.autofit=False
    table._tbl.tblPr.append(item('tblCaption',val=caption))
    for col,width in zip(table.columns,widths):
        col.width=Mm(width)
    for i,values in enumerate(rows):
        row=table.rows[i]
        props=row._tr.get_or_add_trPr()
        props.append(item('cantSplit'))
        if i==0:
            props.append(item('tblHeader'))
        for j,(value,mm) in enumerate(zip(values,widths)):
            cell=row.cells[j]
            cell.width=Mm(mm)
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            total=numeric and i==len(rows)-1
            fill=INK if i==0 else 'DCEEEA' if total else ('EFF4F6' if i%2==1 else 'F9FBFB')
            cell._tc.get_or_add_tcPr().append(item('shd',fill=fill))
            p=cell.paragraphs[0]
            if numeric and j:
                p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
            p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(pad)
            p.paragraph_format.line_spacing=1.16
            run(p,value,10,'FFFFFF' if not i else TEAL if total else INK,i==0 or total or j==0)


def pic(blob,alt,caption):
    p=doc.add_paragraph()
    f=p.paragraph_format
    f.line_spacing=1
    f.space_after=Pt(3)
    f.space_before=Pt(4)
    f.keep_with_next=True
    image=p.add_run().add_picture(io.BytesIO(blob),width=Mm(168))
    image._inline.docPr.set('descr',alt)
    para(caption,9,MUTED,False,'Caption',0,7,1.2)


def chart(en=False):
    # A common zero, explicit denominator, and shape-coded target tick.
    def label(x,y,txt,color=INK,size=24,end=False):
        if en:
            txt={'測站':'Station','從 0 到 100%':'0 to 100%','全網目標 90%':'Network target 90%','準時率':'On time','逾時':'Late',
                 '北岬':'North','東灣':'East','南堤':'South'}.get(txt,txt)
        anchor='end' if end else 'start'
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="#{color}" text-anchor="{anchor}">{escape(txt)}</text>'
    body=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="258" font-family="Microsoft JhengHei, Noto Sans CJK TC, Noto Sans TC, Arial, sans-serif" font-weight="600">',
          '<rect width="1080" height="258" fill="#F4F7F7"/>',
          label(32,39,'測站',MUTED,22),label(155,39,'從 0 到 100%',MUTED,22),
          label(758,39,'全網目標 90%',RUST,22,True),
          label(920,39,'準時率',MUTED,22,True),label(1040,39,'逾時',MUTED,22,True)]
    for i,(name,n,t) in enumerate(ROWS):
        y=86+63*i
        length=660*t/n
        body += [label(32,y+8,name),
                 f'<rect x="155" y="{y-11}" width="660" height="22" fill="#D7E2E6"/>',
                 f'<rect x="155" y="{y-11}" width="{length}" height="22" fill="#096D69"/>',
                 label(920,y+8,f'{100*t/n:.0f}%',INK,23,True),label(1040,y+8,str(n-t),RUST if i==2 else INK,25,True)]
    body.append('<path d="M749 54 V240" stroke="white" stroke-width="9"/><path d="M749 54 V240" stroke="#A33816" stroke-width="4" stroke-dasharray="9 4"/></svg>')
    return resvg_py.svg_to_bytes(svg_string=''.join(body),zoom=2)


def build():
    furniture()
    heading('01     /     到達時效','360 筆全數收齊，仍有 60 筆逾時')
    para('本輪要求至少九成讀值在採樣後 120 秒內送達。三站合計有 300 筆準時，準時率為 83.3%。要達到 90%，還差 24 筆。',12)
    section('A','先查南堤的收件紀錄')
    pic(chart(),'北岬準時率 100%，東灣 80%，南堤 70%。三站各應收 120 筆。','圖 1　各站準時率共用 0 至 100% 刻度。虛線為全網目標，僅供比較，不代表各站有獨立門檻。')
    para('南堤有 36 筆逾時，占全網 60 筆逾時讀值的六成。因此先查南堤。單看站別，還無法判定延遲發生在哪個環節。')
    table('表 1　以站號與序號識別每一筆讀值，重送只計一次',
          [['測站','應收','準時','逾時','結算已收','準時率']]+
          [[s,str(n),str(v),str(n-v),str(n),f'{v/n:.1%}'] for s,n,v in ROWS]+
          [['全網','360','300','60','360','83.3%']],[28,26,26,26,33,29])
    section('B','驗收要看同一批讀值')
    para('兩種比率都以應收的 360 筆為分母。結算時已收齊 360 筆，收齊率為 100%。其中 60 筆超過時限，所以準時率的分子只有 300 筆。')
    para('最低準時筆數　360 × 90% ＝ 324　　距離目標　324 − 300 ＝ 24 筆',11,TEAL,True,before=3)
    heading('02     /     稽核方法','補傳時，計時仍從採樣開始')
    para('站端離線時先保留讀值與採樣時間，復線後依序補傳。接收端以站號與序號去重，用首次收件時間減去原採樣時間，算出延遲。',12)
    pic((HERE/'transmission.png').read_bytes(),'連線時上傳，離線時暫存。兩條路徑都進入同一接收服務，去重後寫入觀測資料庫。','圖 2　傳送路徑示意。即時上傳也可能因網路延遲而逾時，不能只看傳送路徑判斷。')
    section('C','一筆 09:00 採樣的讀值')
    table('表 2　以下兩種情形分開計算，僅用來說明截止點，不另計入表 1',
          [['首次收件','距採樣時間','準時判定','結算時的處理'],['09:02','120 秒','準時，含截止點','計入準時與收齊筆數'],['09:07','420 秒','逾時 5 分鐘','只計入收齊筆數']],[29,34,45,60],False)
    section('D','下一輪要核對什麼？')
    para('先將南堤 36 筆逾時紀錄的採樣與首次收件時間，對照站端斷線日誌。若無法取得日誌，就將原因列為待查。')
    para('複測時，三站仍各送 120 筆，逐一核對站號和序號。全網至少要有 324 筆在 120 秒內送達。先查南堤是調查順序，不能保證改善 24 筆。')
    para('適用範圍　此例假設各站時鐘同步。真實部署前須另查時鐘偏差與缺件。',9.5,MUTED,before=6)
    para('圖示　Tabler Icons，Paweł Kuna，MIT。授權全文見隨附檔案。',9,MUTED,before=1)



def build_en(first_export=False):
    furniture(True)
    heading('01     /     SERVICE LEVEL','All 360 readings arrived. 60 were late.')
    para('The network must deliver 90% of readings within 120 seconds of sampling. Only 300 of 360 arrived on time (83.3%). The shortfall was 24 readings.',12)
    section('A','Start with the South station')
    pic(chart(True),'North met the deadline for 100% of readings, East for 80% and South for 70%. The network target is 90%.',
        'Figure 1   The dashed line marks the network target. It is not a separate requirement for each station.')
    para('South accounted for 36 of the 60 late readings. This makes it the first place to investigate. The station totals alone cannot establish what caused the delay.')
    table('Table 1   Count each site and sequence number once, even after a retry.',
          [['Station','Expected','On time','Late','Received','Rate']]+
          [[label,str(n),str(v),str(n-v),str(n),f'{v/n:.1%}'] for label,(_,n,v) in zip(['North','East','South'],ROWS)]+
          [['Network','360','300','60','360','83.3%']],[29,28,26,22,33,30],pad=5 if first_export else 9)
    section('B','Use the same denominator for both rates')
    para('All 360 expected readings arrived by the reporting cutoff, a receipt rate of 100%. Exclude the 60 late arrivals from the on-time numerator. The denominator stays at 360.')
    para('Minimum on time    360 × 90% = 324           Shortfall    324 − 300 = 24 readings',11,TEAL,True,before=3 if first_export else 10)
    heading('02     /     MEASUREMENT','The clock starts when the gauge samples',not first_export)
    para('An offline station stores each reading with its original timestamp. On reconnection, the queue sends the readings in order. The receiver counts the first arrival for each site and sequence number.',12)
    pic((HERE/'transmission.en.png').read_bytes(),
        'Direct uploads and queued readings reach one receiver. It drops duplicates and records the time of first receipt.',
        'Figure 2   A direct upload can also arrive late. The path alone does not tell us whether it met the deadline.')
    section('C','A single reading sampled at 09:00')
    table('Table 2   Alternative examples of one reading. Neither adds a record to Table 1.',
          [['First receipt','Elapsed','Status','Reported totals'],['09:02','120 s','On time, at cutoff','On time and received'],['09:07','420 s','5 minutes late','Received only']],[33,27,45,63],False)
    section('D','What should the next check establish?')
    para('Compare the sampling and first-receipt times of the 36 late South readings with the station outage log. If the log is unavailable, keep the cause open.')
    para('In the next run, collect 120 readings per station. Match each ID. At least 324 of 360 must arrive within 120 seconds. Investigating South first does not guarantee a gain of 24 readings.')
    para('Scope   Synchronized clocks are assumed. Check clock skew and missing readings before applying this test in the field.',9.5,MUTED,before=6)
    para('Icons   Tabler Icons by Paweł Kuna, MIT. The license is included.',9,MUTED,before=1)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('--lang',choices=('zh-TW','en'),default='zh-TW')
    parser.add_argument('--first-export',action='store_true',help='Reproduce the English pagination defect for comparison')
    args=parser.parse_args()
    if args.first_export and args.lang!='en':
        parser.error('The archived first export switch is for English only.')
    target=args.output
    if target.exists() or target.suffix.lower()!='.docx':
        parser.error('Choose a fresh .docx path')
    build_en(args.first_export) if args.lang=="en" else build()
    doc.save(target)
