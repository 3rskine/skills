"""Build a teaching example with two different sources of a count. No network access."""
import argparse
import json
from pathlib import Path
import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Pt

base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/'scripts'))
from native_parts import shape, label, rgb, alt
from author import brief

plan=brief().plan()
assert plan==json.loads((base/'plan.json').read_text(encoding='utf8')), 'Regenerate the plan after a source change'
p=Presentation()
p.slide_width,p.slide_height=Pt(960),Pt(540)
p.core_properties.author=p.core_properties.last_modified_by='Skills design examples'
p.core_properties.title='活動報名超額，下次一定要加席嗎？'
p.core_properties.comments='Original fictional example. No student data.'
ink,blue,warm,paper,muted,rule='1D294B','353DA0','A53E22','FFFBF4','515E75','C3CBE0'
pale='E8E9FA'


def page(i):
    s=p.slides.add_slide(p.slide_layouts[5])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb=rgb(paper)
    step=plan['pages'][i]
    v=plan['routes'][0]['visits'][i]
    label(s,'message',step['title'],46,59,877,63,35,ink,True,holder=s.shapes.title)
    label(s,'series','活動決策    /    模擬案例',49,17,480,28,14,blue,True)
    label(s,'folio',f'{i+1}/3',822,17,88,28,15,muted,True,'right',True)
    shape(s,'hairline',49,48,862,1,rule)
    s.notes_slide.notes_text_frame.text=v['say']+'\n\n'+v['cue']+'\n預估 '+str(v['seconds'])+' 秒。'
    return s


def attendance():
    s=page(0)
    label(s,'sub','場地有 120 席。最初 120 人取得名額，另有 30 人候補。',49,126,864,40,21,muted)
    label(s,'ratio','85%',43,206,315,114,96,blue,True,latin=True)
    label(s,'denominator','102 人出席，場地 120 席',50,322,355,40,23,ink,True)
    label(s,'metric','當日座位使用率',50,188,320,30,18,blue,True)
    g=s.shapes.add_group_shape()
    g.name='evidence-empty'
    alt(g,'120 個座位中，102 席有人，18 席空著。圖形按使用狀況排列，並非真實座位表。')
    # 6 rows of 20. Each row has 17 occupied and three unoccupied marks.
    for j in range(120):
        row,col=divmod(j,20)
        taken=col<17
        o=shape(g,'seat-'+str(j+1),404+col*25+(11 if col>=17 else 0),192+row*25,16,16,
                blue if taken else paper,MSO_SHAPE.OVAL if taken else MSO_SHAPE.RECTANGLE)
        if not taken:
            o.line.color.rgb=rgb(warm)
            o.line.width=Pt(2)
    label(s,'legend-a','實心圓   102 席有人',402,344,267,34,18,blue,True)
    label(s,'legend-b','空心方格   18 席空著',660,344,247,34,18,warm,True,'right')
    label(s,'guide','每個記號代表一席，依使用狀況分組。',403,381,510,30,15,muted)
    shape(s,'line',49,433,861,1,rule)
    label(s,'first-call','建議先維持 120 席，核對名單和實際出席的差距。',49,450,878,53,24,ink,True)


def list_size():
    s=page(1)
    label(s,'scope','假設名單只有取消與遞補兩種異動。',49,126,861,35,21,muted)
    g=s.shapes.add_group_shape()
    g.name='evidence-list'
    alt(g,'原有 120 人，扣除 18 人取消，加上 15 人遞補，名單推算 117 人。')
    for i,(num,name,x,col) in enumerate([('120','原名單',42,ink),('−18','取消',254,warm),
                                         ('+15','候補遞補',458,blue),('117','推算名單',731,blue)]):
        label(g,'value-'+str(i),num,x,206,172,91,65,col,True,'center',True)
        label(g,'item-'+str(i),name,x,295,172,45,21,muted,True,'center')
    label(g,'equals','=',642,216,74,64,48,muted,False,'center',True)
    shape(s,'highlight',49,376,861,123,pale)
    label(s,'delta','相差 15 人',70,393,252,75,35,blue,True)
    label(s,'delta-note','117 人是名單推算值，102 人是現場出席數。',325,390,570,41,21,ink,True)
    label(s,'limit','缺少逐人資料，無法判定誰沒來或原因為何。',325,438,570,36,19,muted)


def follow_up():
    s=page(2)
    label(s,'proposal','以下為試辦建議，尚未量測成效。',49,128,865,37,20,muted)
    g=s.shapes.add_group_shape()
    g.name='evidence-next'
    alt(g,'會前詢問出席與候補意願，會後比對席位使用和未能入場的人數。')
    for i,(tag,a,b) in enumerate([('會前','確認正取和候補意願','註明回覆期限，有人取消就依序通知候補者。'),
                                  ('會後','核對實到與未能入場的人數','分開記錄出席、取消，以及願意來卻沒名額的人。')]):
        y=190+i*109
        label(g,'stage-'+str(i),tag,49,y,133,50,29,blue,True)
        label(g,'step-'+str(i),a,188,y,718,42,25,ink,True)
        label(g,'how-'+str(i),b,188,y+42,722,35,19,muted)
        if not i:
            shape(g,'separator',49,y+92,861,1,rule)
    shape(s,'strip',0,423,960,117,ink)
    label(s,'trigger','何時再評估加席？',49,452,262,53,23,'CED2FF',True)
    label(s,'trigger-text','座位用滿，仍有人願到場卻沒有名額時。',304,449,610,60,24,'FFFFFF',True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    out=ap.parse_args().output
    if out.exists() or out.suffix.lower()!='.pptx':
        ap.error('Choose a fresh .pptx path')
    attendance()
    list_size()
    follow_up()
    p.save(out)
