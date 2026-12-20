"""Generate the six physical steps of the original numerical teaching sample. Needs python-pptx 1.x."""
import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement

folder=Path(__file__).resolve().parent
p=json.loads((folder/'plan.json').read_text(encoding='utf-8'))
prs=Presentation()
prs.slide_width,prs.slide_height=I(13+1/3),I(7.5)
ink,mut,green,paper,ochre,red='112E39','46636E','006B62','FAF9F4','9D5305','AE3932'
rgb=RGBColor.from_string

def label(name,s,x,y,w,h,sz,c=ink,b=False,align='left'):
    a=slide.shapes.add_textbox(I(x),I(y),I(w),I(h))
    a.name=name
    t=a.text_frame
    t.auto_size=None
    t.word_wrap=False
    t.margin_top=t.margin_left=t.margin_bottom=t.margin_right=0
    t.vertical_anchor=MSO_ANCHOR.MIDDLE
    par=t.paragraphs[0]
    par.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[align]
    r=par.add_run()
    r.text=s
    r.font.name='Liberation Sans'
    r.font.size=Pt(sz)
    r.font.bold=b
    r.font.color.rgb=rgb(c)
    prop=r._r.get_or_add_rPr()
    ea=OxmlElement('a:ea')
    ea.set('typeface',r.font.name)
    prop.append(ea)

def shape(name,x,y,w,h,c,kind=MSO_SHAPE.RECTANGLE):
    a=slide.shapes.add_shape(kind,I(x),I(y),I(w),I(h))
    a.name=name
    a.fill.solid()
    a.fill.fore_color.rgb=rgb(c)
    a.line.fill.background()
    a.shadow.inherit=False
    props=a._element.find('.//{*}effectRef')
    if props is not None:
        props.set('idx','0')

def coord(v):
    return 1.4+1.05*v

def distance(v,u,y,c,tag):
    x,x2=sorted((coord(v),coord(u)))
    shape('E_'+tag,x,y,x2-x,.035,c)
    for n,xx in enumerate((x,x2)):
        shape('E_'+tag+str(n),xx-.015,y-.09,.03,.21,c)
    label('F_'+tag,f'Gap {abs(v-u):g}',(x+x2)/2-.6,y-.51,1.2,.43,19,c,True,'center')

for i,f in enumerate(p['frames']):
    page=p['pages'][i]
    visit=p['routes'][0]['visits'][i]
    slide=prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb=rgb(paper)
    x=[7,7,4.5,4.5,3.5,3.5][i]
    label('Context','Teaching illustration    /    '+['Compare distance','Check the limit','Transfer'][i//2],.8,.32,7,.39,15,green,True)
    label('PageNumber',f'{i+1:02} / 06',10.8,.32,1.7,.39,14,mut,False,'right')
    label('H_title',page['title'],.8,.86,11.8,.76,33,ink,True)
    label('Condition','Distance is the absolute difference.' if i<2 else 'Acceptance rule: nearest distance at most 1.5.',.84,1.73,11,.49,19,mut)
    shape('axis',coord(0),3.86,10.5,.033,mut)
    for v in range(21):
        dx=coord(v/2)
        shape('tick'+str(v),dx-.012,3.79,.024,.18 if v%2==0 else .11,mut)
        if v%2==0:
            label('unit'+str(v),str(v//2),dx-.35,4.03,.7,.36,14,mut,False,'center')
    for u,tag in ((2,'A'),(8,'B')):
        shape('N_'+tag,coord(u)-.115,3.765,.23,.23,green,MSO_SHAPE.OVAL)
        label('L_'+tag,tag,coord(u)-.35,4.45,.7,.44,21,green,True,'center')
    shape('N_query',coord(x)-.165,3.71,.33,.33,ink,MSO_SHAPE.DIAMOND)
    label('L_query',f'{x:g}',coord(x)-.57,3.12,1.14,.5,24,ink,True,'center')
    if i%2:
        distance(2,x,2.93,green if i>1 else mut,'left')
        distance(8,x,2.93,green if i==1 else mut,'right')
    shape('rule',.84,5.44,11.6,.018,'CBD6D4')
    label('Instruction',['Choose a reference and explain why.','Does being nearer B guarantee acceptance?','Find the nearest reference, then test the rule.','Minimum gap 2.5 exceeds 1.5: reject for now.','Explain the basis of your judgment.','Minimum gap 1.5 equals the limit: accept into A.'][i],.84,5.75,11.75,.68,24,red if i==3 else green if i%2 else ink,True)
    label('F_origin','Constructed values and rules for reasoning practice only.',.85,6.89,11,.32,12,mut)
    slide.notes_slide.notes_text_frame.text=(f"[{visit.get('speech_seconds',visit['seconds'])}s] {f['say']}\n[{visit['cue']}]\n" + 'Evidence: '+ ', '.join(f['evidence'])+', Teaching illustration')
prs.save(folder/'lesson.pptx')
