"""Original, synthetic examples. Dependencies: python-pptx, Pillow. No external assets."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
P=Path(__file__).resolve().parent; V=P.parent/'visual'; A=V/'assets'; A.mkdir(exist_ok=True)
ink='193338'; paper='F7F5EF'; green='087B70'; muted='667D80'; gray='DDE4DF'; gold='D6A44C'; dark='142C31'; white='FFFFFF'
def rgb(s):return RGBColor.from_string(s)
def text(s,t,x,y,w,h,pt=23,c=ink,b=False,align=PP_ALIGN.LEFT):
 a=s.shapes.add_textbox(I(x),I(y),I(w),I(h));f=a.text_frame;f.clear();f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0;f.word_wrap=True;f.vertical_anchor=MSO_ANCHOR.MIDDLE
 p=f.paragraphs[0];p.alignment=align;r=p.add_run();r.text=t;r.font.name='Noto Sans';r.font.size=Pt(pt);r.font.bold=b;r.font.color.rgb=rgb(c);return a
def sh(s,x,y,w,h,c,k=MSO_SHAPE.RECTANGLE):
 a=s.shapes.add_shape(k,I(x),I(y),I(w),I(h));a.fill.solid();a.fill.fore_color.rgb=rgb(c);a.line.fill.background();a._element.spPr.append(OxmlElement('a:effectLst'));a.shadow.inherit=False
 ref=a._element.find('.//{*}effectRef')
 if ref is not None:ref.set('idx','0')
 return a
def line(s,x,y,X,Y,c=muted,pt=1.6,arrow=False):
 a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(x),I(y),I(X),I(Y));a.line.color.rgb=rgb(c);a.line.width=Pt(pt)
 if arrow:
  e=OxmlElement('a:tailEnd');e.set('type','triangle');a._element.spPr.ln.append(e)
 a._element.spPr.append(OxmlElement('a:effectLst'));a.shadow.inherit=False
 ref=a._element.find('.//{*}effectRef')
 if ref is not None:ref.set('idx','0')
 return a
def deck():
 r=Presentation();r.slide_width=I(13.333);r.slide_height=I(7.5);return r
def slide(r,k,t,note,d=False):
 s=r.slides.add_slide(r.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(dark if d else paper)
 c=white if d else ink; mc='A4C4C0' if d else muted
 text(s,k,.65,.28,12,.35,14,mc,True);text(s,t,.65,.8,12.05,.96,32,c,True);line(s,.65,1.86,12.65,1.86,mc,.7)
 text(s,'PPT STORYTELLING PRO  /  SYNTHETIC TEACHING EXAMPLE',.65,7.08,12,.25,10,mc);s.notes_slide.notes_text_frame.text=note;return s
def signal(s,x,y,label,col=green):
 sh(s,x,y,2.1,1.1,gray,MSO_SHAPE.ROUNDED_RECTANGLE)
 for i,v in enumerate([.29,.69,.43,.59,.33] if label=='Unknown signal' else [.18,.55,.36,.82,.25]):sh(s,x+.25+.32*i,y+.94-v,.16,v,col)
 text(s,label,x,y+1.15,2.1,.55,18,ink,True,PP_ALIGN.CENTER)
def machine(s,x,y):
 sh(s,x,y,2.35,1.1,green,MSO_SHAPE.ROUNDED_RECTANGLE);sh(s,x+.23,y+.24,.57,.62,white,MSO_SHAPE.ROUNDED_RECTANGLE)
 for i in range(2):sh(s,x+.34+.22*i,y+.43,.11,.11,green,MSO_SHAPE.OVAL)
 text(s,'Encoder',x+.94,y+.14,1.3,.75,20,white,True);text(s,'Shared tool',x,y+1.15,2.35,.55,18,ink,True,PP_ALIGN.CENTER)
def vec(s,x,y,label,col=green):
 for i,v in enumerate([.62,.44,.73,.39,.57,.26] if label=='Query vector' else [.38,.85,.56,.29,.72,.46]):sh(s,x+i*.31,y+(1-v)/2,.19,v,col)
 text(s,label,x-.1,y+1.15,2.2,.55,18,ink,True,PP_ALIGN.CENTER)
def row(s,y,lab,end='Representation'):
 signal(s,.9,y,lab);line(s,3.1,y+.55,4.1,y+.55,muted,2,True);machine(s,4.35,y);line(s,6.85,y+.55,8.1,y+.55,muted,2,True);vec(s,8.4,y,end)
r=deck();s=slide(r,'01 / BEFORE','Signal processing architecture','Intentional counterexample: the same rectangle changes from model to vector; training and usage are not distinguished.')
for y,labs in [(2.5,['Signal','Features','Encoder']),(4.6,['Signal','Representation','Result'])]:
 for i,t in enumerate(labs):
  sh(s,1+i*4.05,y,3.25,.95,green if i==2 or (i==1 and y>4) else gray,MSO_SHAPE.ROUNDED_RECTANGLE);text(s,t,1+i*4.05,y,3.25,.95,22,white if i==2 or (i==1 and y>4) else ink,True,PP_ALIGN.CENTER)
  if i<2:line(s,4.3+i*4.05,y+.48,4.95+i*4.05,y+.48,muted,2,True)
s=slide(r,'02 / AFTER · INPUT','One signal becomes a list of measurements','Define input only. The bars are raw readings, not the encoder output.')
signal(s,.9,3,'Raw signal');line(s,3.1,3.55,4.1,3.55,muted,2,True)
for i,t in enumerate(['Amplitude','Duration','Shape']):text(s,t,4.35,2.55+i*.85,4.8,.62,26,ink,True)
text(s,'These are inputs, not a learned representation.',.9,5.65,11.5,.8,24,green,True)
s=slide(r,'03 / AFTER · PROCESS','The encoder produces the representation','The encoder is a tool; the representation is its output. Both training and use can apply the same encoding operation.')
row(s,3,'Input measurements');text(s,'Model is not its output',.9,5.65,11.5,.8,28,green,True)
s=slide(r,'04 / AFTER · LEARN','Labels guide learning, not a prewritten vector','This is a conceptual learned encoder. Known category labels provide supervision. The arrow shows model parameter updates, not measured improvement.')
row(s,2.4,'Labeled signal');text(s,'Known label',.9,5.05,2.5,.5,20,ink,True);line(s,3.3,5.3,5.05,5.3,muted,1.6,True);sh(s,5.2,4.95,2.0,.65,gold,MSO_SHAPE.ROUNDED_RECTANGLE);text(s,'Loss',5.2,4.95,2,.65,21,ink,True,PP_ALIGN.CENTER);line(s,9.25,4.15,9.25,5.28);line(s,9.25,5.28,7.3,5.28,muted,1.6,True);line(s,6.2,4.95,6.2,3.57,green,2,True);text(s,'Update parameters',6.35,4.43,3.7,.48,17,green,True)
s=slide(r,'05 / AFTER · USE','Use the same encoder for references and unknowns','Two kinds of input use the same trained encoder. Reference category labels are known; the unknown category is not.')
row(s,2.25,'Known reference','Reference vector');row(s,4.65,'Unknown signal','Query vector');text(s,'Same trained weights',10.5,3.7,2.0,1.1,18,green,True)
s=slide(r,'06 / AFTER · PREDICT','Which reference is closest to the query?','Fictional numerical values. The query is neutral. Ask for reasoning before revealing the answer.')
for i in range(11):
 x=1.3+i;line(s,x,3.8,x,4.0,muted,1);text(s,str(i),x-.3,4.05,.6,.4,15,muted,False,PP_ALIGN.CENTER)
line(s,1.3,3.9,11.3,3.9,muted,2)
for v,lab in [(2,'Reference A'),(8,'Reference B')]:
 sh(s,1.3+v-.13,3.77,.26,.26,green,MSO_SHAPE.OVAL);text(s,lab,1.3+v-1,4.6,2,.6,19,ink,True,PP_ALIGN.CENTER)
sh(s,7.3-.18,3.72,.36,.36,ink,MSO_SHAPE.DIAMOND);text(s,'Query = 6',6.1,3,2.4,.5,22,ink,True,PP_ALIGN.CENTER)
s=slide(r,'07 / AFTER · REVEAL','The query is closer to B: 2 rather than 4','Same scale and markers as the previous frame; only distance and conclusion are added. The numerical demonstration is not real embedding performance.')
for i in range(11):
 x=1.3+i;line(s,x,3.8,x,4.0,muted,1);text(s,str(i),x-.3,4.05,.6,.4,15,muted,False,PP_ALIGN.CENTER)
line(s,1.3,3.9,11.3,3.9,muted,2)
for v,lab in [(2,'Reference A'),(8,'Reference B')]:
 sh(s,1.3+v-.13,3.77,.26,.26,green,MSO_SHAPE.OVAL);text(s,lab,1.3+v-1,4.6,2,.6,19,ink,True,PP_ALIGN.CENTER)
sh(s,7.3-.18,3.72,.36,.36,ink,MSO_SHAPE.DIAMOND);text(s,'Query = 6',6.1,3,2.4,.5,22,ink,True,PP_ALIGN.CENTER)
line(s,3.3,2.9,7.3,2.9,muted,2);line(s,7.3,2.9,9.3,2.9,green,4);text(s,'4',4.8,2.3,1,.5,24,muted,True,PP_ALIGN.CENTER);text(s,'2',7.8,2.3,1,.5,26,green,True,PP_ALIGN.CENTER)
text(s,'Transfer: what if the query is 3?',.9,5.8,11.5,.65,23,green,True);r.save(P/'mechanism.pptx')
# Independent context picture: abstract repair workbench, created programmatically.
im=Image.new('RGB',(1000,640),'#214047');d=ImageDraw.Draw(im)
d.rectangle((0,390,1000,640),fill='#9d8866')
for x,y,w,h,c in [(100,90,290,280,'#728e91'),(460,145,400,240,'#d4b67d'),(170,420,580,80,'#394d50'),(760,435,130,85,'#ad6745')]:d.rounded_rectangle((x,y,x+w,y+h),radius=16,fill=c)
for x in [140,205,270,335]:d.line((x,125,x,340),fill='#c9d9d3',width=10)
im.save(A/'context.png')
for rad in [8,16,28]:
 b=ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(rad))).enhance(.65);b=Image.blend(b,Image.new('RGB',im.size,'#142c31'),.52);mask=Image.new('L',im.size,0);ImageDraw.Draw(mask).rectangle((70,70,930,570),fill=255);mask=mask.filter(ImageFilter.GaussianBlur(28));Image.composite(b,Image.new('RGB',im.size,'#142c31'),mask).save(A/f'blur-{rad}.png')
r=deck();s=slide(r,'01 / BEFORE','Repair desk workload','Synthetic estimate: 20 jobs/day × 5 days/week × 6 minutes/job = 10 person-hours/week. Bad hierarchy and missing decision.')
for i,t in enumerate(['20 jobs per day','5 days per week','6 minutes per job','10 person-hours per week']):sh(s,.9,2.3+i*.93,11.5,.7,gray);text(s,t,1.2,2.3+i*.93,10.9,.7,24,ink)
s=slide(r,'02 / AFTER · HIERARCHY','Manual entry consumes an estimated 10 hours/week','Same synthetic inputs. Highlight the estimate, not savings. Darkened independent context image is not a real repair desk photograph.',True)
s.shapes.add_picture(str(A/'blur-16.png'),I(6.35),I(2.14),width=I(6.0),height=I(3.84));text(s,'10',.8,2.25,3.45,1.9,110,gold,True);text(s,'person-hours\nper week',3.25,2.9,3.3,1.25,27,white,True);text(s,'20 jobs/day × 5 days × 6 min/job',.9,4.76,11.4,.6,22,white);text(s,'Illustrative estimate, not measured savings.',.9,5.85,11.4,.65,20,'B6D5CF')
s=slide(r,'03 / BEFORE','Processing time comparison','Synthetic scenario: three request types take 2, 5 and 8 minutes. Intentional counterexample: equal boxes make the comparison mental.')
for i,(t,v) in enumerate([('Type A',2),('Type B',5),('Type C',8)]):sh(s,1.0+i*4.0,2.7,3.4,2.3,gray,MSO_SHAPE.ROUNDED_RECTANGLE);text(s,t,1+i*4,3,3.4,.65,24,ink,True,PP_ALIGN.CENTER);text(s,str(v)+' min',1+i*4,3.9,3.4,.65,27,ink,True,PP_ALIGN.CENTER)
s=slide(r,'04 / AFTER · TIF','Type C takes longest; inspect its workflow first','F: comparable synthetic minutes per job. I: prioritize investigation, not proven savings. T: Type C takes longest.')
for i,(t,v) in enumerate([('Type A',2),('Type B',5),('Type C',8)]):
 y=2.45+i*1.08;text(s,t,.9,y,2,.65,22,ink,True);sh(s,3.0,y+.08,v*.95,.52,green if i==2 else 'A9BCB8');text(s,f'{v} min',3.15+v*.95,y,1.65,.65,23,green if i==2 else muted,True)
text(s,'Same unit: minutes per request. Synthetic comparison.',.9,6.15,11.5,.6,19,muted);r.save(V/'visual-workshop.pptx')
