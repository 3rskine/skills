"""Original isolated draft. Reproduce the layout, not a v5 delivery plan."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pathlib import Path
import argparse
ap = argparse.ArgumentParser(description='Reproduce the first visual study, for comparison only.')
ap.add_argument('output',type=Path)
dest = ap.parse_args().output
if dest.exists() or dest.suffix.lower()!='.pptx':
    ap.error('Choose an unused PPTX path')
p=Presentation()
p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
bg='102E3C'; white='F5F8F8'; mint='73DDC4'; muted='B4C9CF'; amber='FFB47D'; dark='204554'
def rgb(h): return RGBColor.from_string(h)
def box(s,x,y,w,h,c):
 sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
 sh.fill.solid(); sh.fill.fore_color.rgb=rgb(c); sh.line.fill.background()
 return sh
def txt(s,x,y,w,h,t,size=20,c=white,b=False):
 sh=s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
 tf=sh.text_frame; tf.word_wrap=True
 tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
 for i,line in enumerate(t.split('\n')):
  par=tf.paragraphs[0] if i==0 else tf.add_paragraph()
  par.text=line; par.font.name='Microsoft JhengHei'; par.font.size=Pt(size); par.font.bold=b; par.font.color.rgb=rgb(c)
 return sh
def slide(n,title,sub):
 s=p.slides.add_slide(p.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=rgb(bg)
 txt(s,.7,.35,10,.3,'活動座位決策  /  虛構案例',13,mint,True)
 box(s,.7,.85,11.9,.015,dark)
 txt(s,.7,1.1,12,.65,title,32,white,True)
 txt(s,.7,1.85,12,.45,sub,17,muted)
 box(s,.7,6.95,11.9,.015,dark)
 txt(s,.7,7.08,11,.25,'資料來源：題述虛構案例',11,muted)
 txt(s,12,7.08,.6,.25,f'{n}/3',11,muted)
 return s
s=slide(1,'建議先維持 120 席，改善候補遞補','下場先採現有容量，保留擴位評估')
txt(s,.9,2.75,5,.9,'150',54,mint,True)
txt(s,.9,3.7,5,.45,'人報名',20,white)
txt(s,6.8,2.75,5,.9,'102 / 120',45,white,True)
txt(s,6.8,3.7,5,.45,'人出席／座位數  ·  使用率 85%',20,white)
box(s,.9,4.65,11.5,.04,dark)
txt(s,.9,5.05,11,.9,'報名超額 30 人，當天仍有 18 席空位。\n是否擴位，先看候補能否轉成實際出席。',22,muted)
s.notes_slide.notes_text_frame.text='【約 15 秒】建議下場先維持一百二十席。上次有一百五十人報名，但當天出席一百零二人，使用率百分之八十五。先改善候補流程，再評估擴位。'
s=slide(2,'取消後遞補 15 人，仍有出席落差','名額變化與當天出席  ·  單位：人')
for x,num,label,clr in [( .9,'120','原獲名額',mint),(4,'−18','原名額取消',amber),(7.1,'+15','候補遞補',mint),(10.2,'117','推算名額',white)]:
 txt(s,x,2.6,2.7,.8,num,40,clr,True); txt(s,x,3.48,2.8,.45,label,17,muted)
box(s,.9,4.3,11.5,.025,dark)
txt(s,.9,4.65,5,.8,'102 人出席',30,white,True)
txt(s,6.5,4.65,5.8,.8,'差 15 人',30,amber,True)
txt(s,.9,5.55,11.4,.85,'117 為未計其他異動的推算；缺乏未到原因紀錄，無法判定落差原因。',17,muted)
s.notes_slide.notes_text_frame.text='【約 22 秒】原有一百二十個名額，十八人取消，候補補進十五人。若沒有其他異動，推算有一百一十七人持有名額，與實際出席差十五人。沒有未到原因紀錄，無法認定原因。'
s=slide(3,'下場先試確認出席，再決定是否擴位','請系辦確認流程與擴位條件')
txt(s,.9,2.65,2,.6,'會前',24,mint,True)
txt(s,3,2.65,9,.9,'發送出席確認與取消期限，依序通知候補遞補。',22,white)
box(s,.9,3.75,11.5,.02,dark)
txt(s,.9,4.05,2,.6,'會後',24,mint,True)
txt(s,3,4.05,9,1,'記錄確認、遞補與實到人數；若確認需求超過 120 席，請系辦評估場地與成本。',22,white)
box(s,.9,5.5,11.5,.025,dark)
txt(s,.9,5.85,11.5,.65,'今天討論  ·  是否同意維持 120 席並試行確認機制？',21,amber,True)
s.notes_slide.notes_text_frame.text='【約 18 秒】請系辦同意下場先維持一百二十席，會前確認出席並依序遞補。會後記錄確認、遞補與實到。如果確認需求超過一百二十席，再評估場地和成本。今天可否先確認這個做法？'
p.core_properties.author=p.core_properties.last_modified_by='Skills design examples'
p.core_properties.title='活動座位決策｜初次版面對照'
p.core_properties.comments='Visual comparison only. Fictional practice example.'
p.save(dest)
