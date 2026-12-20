from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pathlib import Path
import json

OUT=Path(__file__).parent
p=Presentation();p.slide_width=Inches(13.333333);p.slide_height=Inches(7.5)
W,H=13.333333,7.5
BG='F6F4ED'; INK='15332D'; MUT='536C64'; DARK='102B26'; DEEP='0D211D'; GREEN='146B52'; LIME='D7F36D'; SOFT='E2E9DD'; WHITE='FFFFFF'; LINE='C9D4CB'; ORANGE='BA5835'; PALE='F4DFD3'; GRAY='A3B3AA'; FONT='Inter'; FF='Inter Display'
slides=[]; links=[]
plan=json.loads((OUT/'plan.json').read_text(encoding='utf-8'))
def rgb(x):return RGBColor.from_string(x)
def X(x):return Inches(x)
def shape(s,x,y,w,h,fill,stroke=None,r=0,name=None):
    sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,X(x),X(y),X(w),X(h));
    if r: sh.adjustments[0]=min(.5,r)
    sh.fill.solid();sh.fill.fore_color.rgb=rgb(fill);sh.line.fill.background() if not stroke else None
    if stroke:sh.line.color.rgb=rgb(stroke);sh.line.width=Pt(1)
    if name:sh.name=name
    if hasattr(sh._element,'spPr'):
        el=OxmlElement('a:effectLst');sh._element.spPr.append(el)
    return sh
def circle(s,x,y,d,fill,stroke=None):
    sh=s.shapes.add_shape(MSO_SHAPE.OVAL,X(x),X(y),X(d),X(d));sh.fill.solid();sh.fill.fore_color.rgb=rgb(fill)
    if stroke: sh.line.color.rgb=rgb(stroke);sh.line.width=Pt(1.2)
    else:sh.line.fill.background()
    sh._element.spPr.append(OxmlElement('a:effectLst'))
    return sh
def line(s,x1,y1,x2,y2,col=LINE,wt=1.2):
    sh=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,X(x1),X(y1),X(x2),X(y2));sh.line.color.rgb=rgb(col);sh.line.width=Pt(wt);sh._element.spPr.append(OxmlElement('a:effectLst'));return sh
def arrow(s,x1,y1,x2,y2,col=GREEN,wt=2):
    sh=line(s,x1,y1,x2,y2,col,wt);end=OxmlElement('a:tailEnd');end.set('type','triangle');sh._element.spPr.ln.append(end);return sh
def t(s,txt,x,y,w,h,size=20,col=INK,bold=False,font=FONT,align=None,name=None,margin=0):
    sh=s.shapes.add_textbox(X(x),X(y),X(w),X(h)); tf=sh.text_frame;tf.clear();tf.word_wrap=True;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=X(margin)
    for i,ln in enumerate(txt.split('\n')):
        pp=tf.paragraphs[0] if i==0 else tf.add_paragraph();pp.text=ln;pp.space_before=Pt(0);pp.space_after=Pt(0);pp.font.name=font;pp.font.size=Pt(size);pp.font.bold=bold;pp.font.color.rgb=rgb(col)
        if align is not None:pp.alignment=align
    if name:sh.name=name
    return sh
def num(s,txt,x,y,w,h,size=60,col=INK):return t(s,txt,x,y,w,h,size,col,True,FF)
def label(s,txt,x,y,w=5,col=MUT):return t(s,txt,x,y,w,.25,11,col,True)
def button(s,txt,x,y,w,h,fill=GREEN,col=WHITE,target=None):
    sh=shape(s,x,y,w,h,fill,r=.18);sh.text_frame.clear();sh.text_frame.margin_left=X(.12);sh.text_frame.margin_right=X(.12);sh.text_frame.margin_top=sh.text_frame.margin_bottom=0;sh.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE;pp=sh.text_frame.paragraphs[0];pp.text=txt;pp.font.name=FONT;pp.font.size=Pt(13);pp.font.bold=True;pp.font.color.rgb=rgb(col);pp.alignment=PP_ALIGN.CENTER
    if target:links.append((sh,target))
    return sh
def base(k,sec,title,notes,seconds,dark=False,sub=None):
    page=plan['pages'][k-1]; frame=next(f for f in plan['frames'] if f['page']==page['id']);title=page['title'];notes=frame['say']
    s=p.slides.add_slide(p.slide_layouts[6]);slides.append(s);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(DARK if dark else BG)
    c=WHITE if dark else INK; m='A8C3B7' if dark else MUT; lc='37574D' if dark else LINE
    label(s,'FIELDWORK / PRODUCT OPERATIONS',.58,.28,5,m);t(s,sec.upper(),8.6,.28,4.1,.25,11,m,True,align=PP_ALIGN.RIGHT)
    t(s,title,.58,.74,12.17,1.18,32,c,True,FF)
    if sub:t(s,sub,.6,1.88,12.0,.43,16,m)
    line(s,.58,6.97,12.75,6.97,lc,.8);label(s,'ORIGINAL SYNTHETIC CASE  /  NOT LIVE PRODUCT DATA',.58,7.1,10,m);t(s,f'{k:02d} / 10',11.75,7.08,1,.25,10,m,align=PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text=f'{seconds} seconds | {sec}\n{notes}'
    return s
def phone(s,x,y,w,h,screen='home',accent=GREEN,small=False):
    # phone and all UI elements are editable vectors; no external graphics
    shape(s,x+.10,y+.10,w,h,'091B17',r=.12);shape(s,x,y,w,h,'253B34',r=.12);shape(s,x+.07,y+.07,w-.14,h-.14,'FCFCF8',r=.12)
    shape(s,x+w*.35,y+.10,w*.30,.09,'253B34',r=.45)
    xx=x+.20;yy=y+.35;ww=w-.4
    t(s,'fieldwork.',xx,yy,ww,.26,13,GREEN,True,FF)
    if screen=='profile':
        label(s,'MANUAL ENTRY',xx,yy+.38,ww,GREEN);t(s,'Enter asset\ndetails',xx,yy+.72,ww,.70,22,INK,True,FF)
        for i,nm in enumerate(['Asset ID','Building','Equipment type']):
            a=yy+1.52+i*.60;t(s,nm,xx,a,ww,.17,9,MUT,True);shape(s,xx,a+.20,ww,.33,'F1F4EE','D7DFD7',r=.10)
        shape(s,xx,y+h-.64,ww,.38,GREEN,r=.13);t(s,'Confirm details',xx,y+h-.57,ww,.23,10,WHITE,True,align=PP_ALIGN.CENTER)
    elif screen=='start':
        label(s,'SCAN + VERIFY',xx,yy+.38,ww,GREEN);t(s,'Tag matched\nP-204',xx,yy+.72,ww,.7,22,INK,True,FF)
        circle(s,xx+(ww-1.05)/2,yy+1.48,1.05,'D7EBD6');t(s,'✓',xx+(ww-1.05)/2,yy+1.66,1.05,.62,35,GREEN,True,align=PP_ALIGN.CENTER)
        t(s,'Bay 3 / Pump',xx,yy+2.69,ww,.39,10,MUT,align=PP_ALIGN.CENTER)
        shape(s,xx,y+h-.64,ww,.38,GREEN,r=.13);t(s,'Confirm asset',xx,y+h-.57,ww,.23,10,WHITE,True,align=PP_ALIGN.CENTER)
    return

def flow(s,x,y,w,steps,highlight=None,dim=None):
    gap=.11;bw=(w-gap*(len(steps)-1))/len(steps)
    for i,st in enumerate(steps):
        xx=x+i*(bw+gap);active=i==highlight;fill=PALE if active else SOFT;co=ORANGE if active else INK
        shape(s,xx,y,bw,.95,fill,r=.10);label(s,f'{i+1:02d}',xx+.13,y+.1,bw-.23,co);t(s,st,xx+.13,y+.36,bw-.26,.48,15,co,True)
        if i<len(steps)-1:arrow(s,xx+bw+.02,y+.47,xx+bw+gap-.02,y+.47,MUT,1)

# 1 and 2: stable anchors, visibly distinct depths.
for k,mode in [(1,'QUICK VIEW'),(2,'DEEP VIEW')]:
    s=base(k,mode,'Approve an asset-scan pilot by Friday', 'Approve an asset-scan pilot for the next cycle by Friday. In this fictional case, 42% of work orders close on time. Build estimate: four engineering days. Randomize half of eligible orders for three weeks, read on day 22, and expand only if the lift is credible and quality checks pass.',24 if k==1 else 6,True)
    t(s,'Asset scan  /  Asset scan / 50% variant / 21 days  /  next cycle',.61,1.79,12.1,.51,22,'D2E5D8',True)
    if k==2:s.background.fill.fore_color.rgb=rgb(DEEP)
    deep_topics=[('S03–04 · 2 slides','Closeouts · funnel · upside'),('S05–06 · 2 slides','UI · scope · owners'),('S07–09 · 3 slides','Test · metrics · decision rules')]
    for i,(n,heading,metric,desc,target) in enumerate([('01','Opportunity','42%','correct closeout within 24h',3),('02','Feasibility','~4 days','estimate; reconfirm',5),('03','Evidence','Day 22','readout; quality gate',7)]):
        xx=.62+i*4.17;label(s,n if k==1 else n+'  /  '+deep_topics[i][0],xx,2.58,3.9,'A8C3B7');t(s,heading,xx,2.89,3.8,.36,20,WHITE,True);num(s,metric,xx,3.28,3.9,.75,42,LIME);t(s,desc,xx,4.05,3.92,.28,14,'C6DFD0');
        if k==2:t(s,deep_topics[i][1],xx,4.36,3.94,.24,12,LIME,True)
        shape(s,xx,4.72 if k==2 else 4.62,3.40 if k==2 else 3.58,1.9125 if k==2 else 2.01375,'DDEAD8',name=f'ZOOM_PLACEHOLDER_{target}');
    # navigation strip above the chapter columns
    button(s,'5 min · Deep view' if k==1 else '2 min · Quick view',8.52,2.15,2.48,.36,'37574D',WHITE,2 if k==1 else 1)
    button(s,'Decide →',11.13,2.15,1.6,.36,LIME,DEEP,10)
    # small navigation instruction, no extra title / footer overlap
    t(s,'30s: summarize, then Decide  •  2 min: open each preview' if k==1 else '5 min: open each chapter; Next returns here',.63,2.19,7.6,.27,12,'C6DFD0')
# 3: short opportunity summary, also first slide of full section
s=base(3,'01 / Opportunity','42% close correctly; asset entry may be the bottleneck', 'Only 42% of eligible work orders close correctly within 24 hours. In the fictional funnel, 91% open the order, 76% reach asset entry and 54% reach review. The 22-point drop identifies where to test, but does not prove that manual entry caused the loss.',22,sub='Synthetic funnel: share of eligible orders reaching each stage; verify event definitions.')
num(s,'42%',.66,2.49,4.1,1.15,80,GREEN);t(s,'close correctly\nwithin 24 hours',.73,3.79,4.45,.89,25,INK,True)
line(s,5.0,2.48,5.0,5.85,LINE)
for i,(v,st,co) in enumerate([(91,'Open',GRAY),(76,'Asset entry',GRAY),(54,'Review',ORANGE)]):
    yy=2.56+i*.91;t(s,st,5.33,yy+.08,1.55,.30,14,INK,True);shape(s,6.95,yy,4.24,.48,SOFT,r=.04);shape(s,6.95,yy,4.24*v/100,.48,co,r=.04);num(s,f'{v}%',11.43,yy-.04,1.12,.46,25,INK if i<2 else ORANGE)
t(s,'−22 pp from entry to review',6.52,5.41,5.9,.41,20,ORANGE,True);t(s,'Candidate bottleneck',6.52,5.89,5.9,.28,15,MUT)
button(s,'← Quick view',.67,6.43,1.69,.36,SOFT,INK,1)
button(s,'← Deep view',2.50,6.43,1.69,.36,SOFT,INK,2)
# 4: conditional payoff, additional details
s=base(4,'01 / Opportunity','An 8-point lift means 768 more on-time closeouts', 'At 2,400 eligible orders per week, four weeks give 9,600 orders. An eight-point lift would mean 768 additional correct on-time closeouts at full rollout. This is a conditional capacity scenario, not a measured saving or a forecast.',26,sub='Conditional full-rollout scenario, not a forecast or a measured result.')
for i,(v,desc) in enumerate([('2,400','eligible orders / week'),('4','weeks in scenario'),('8 pp','assumed lift')]):
    xx=.77+i*4.0;num(s,v,xx,2.65,3.5,.9,56,GREEN);t(s,desc,xx,3.63,3.5,.42,17,MUT)
    if i<2:t(s,'×',xx+3.49,2.95,.4,.5,25,MUT,True)
line(s,.78,4.37,12.54,4.37,LINE);num(s,'768',.79,4.60,6.5,1.35,82,GREEN);t(s,'additional correct on-time\ncloseouts / 4 weeks',7.04,4.82,5.4,.85,25,INK,True)
button(s,'← Deep view',.67,6.43,1.69,.36,SOFT,INK,2)
# 5: compare UI, concise feasibility
s=base(5,'02 / Feasibility','Scan the asset tag instead of typing its details', 'Replace manual asset entry with a tag scan that retrieves ID, location and equipment type. Technicians confirm the match before submitting, and can use manual entry if a tag is unreadable. The prototype is original. Four engineering days is a scenario estimate to reconfirm.',24,sub='Original concept UI. Both paths require the technician to confirm the asset before submission.')
# simple two phones, slightly wider and positioned to avoid template overlap
phone(s,.80,2.36,2.35,4.30,'profile');phone(s,4.10,2.36,2.35,4.30,'start');arrow(s,3.39,4.40,3.88,4.40,GREEN,2.5)
line(s,6.98,2.47,6.98,6.25,LINE)
num(s,'~4 days',7.32,2.61,5.2,.87,53,GREEN);t(s,'engineering estimate; reconfirm',7.34,3.62,5.1,.35,17,MUT)
t(s,'Keep',7.34,4.36,5.0,.32,19,INK,True);t(s,'Asset confirmation, permissions and manual fallback',7.34,4.78,5.0,.60,17,MUT)
t(s,'Replace',7.34,5.47,5.0,.32,19,INK,True);t(s,'Typing the asset ID and location',7.34,5.87,5.0,.52,17,MUT)
button(s,'← Quick view',10.77,6.44,1.69,.36,SOFT,INK,1)
button(s,'← Deep view',8.94,6.44,1.69,.36,SOFT,INK,2)
# 6: bounded build scope
s=base(6,'02 / Feasibility','Keep the pilot inside the closeout workflow', 'Keep the scope to tag lookup, field autofill, confirmation and manual fallback. Product defines the screen, engineering and QA verify permissions, matching and rollback, and analytics checks event quality. No inventory-system rebuild or automatic approval. Confirm the capacity estimate before scheduling.',26,sub='Pre-launch gate: confirm effort, release capacity, access rights and measurement.')
for i,(head,body,co) in enumerate([('Product + design','Define scan, autofill, confirmation and fallback.',GREEN),('Engineering + QA','Implement tag lookup, feature flag and rollback.',GREEN),('Analytics','Verify assignment, events and technician clustering.',GREEN),('Out of scope','Inventory rebuild, auto-approval or full rollout.',ORANGE)]):
    yy=2.42+i*.94;circle(s,.78,yy,.32,co);t(s,str(i+1),.78,yy+.04,.32,.24,12,WHITE,True,align=PP_ALIGN.CENTER);t(s,head,1.30,yy-.04,3.0,.40,20,INK,True);t(s,body,4.52,yy-.02,7.81,.61,20,MUT);line(s,1.3,yy+.70,12.55,yy+.70,LINE,.65)
button(s,'← Deep view',.67,6.43,1.69,.36,SOFT,INK,2)
# 7: evidence summary includes decision criteria and timeline
s=base(7,'03 / Evidence','Test 50/50, then expand only if credible and safe', 'Randomize eligible orders equally to manual entry or tag scan. Enroll for 21 days and follow the last order for 24 hours. Compare correct closeouts within 24 hours against control, targeting eight points. Verify sufficient independent evidence and quality safeguards before recommending expansion.',29,sub='Expected 7,200 orders over 21 days; validate volume and dependence by technician.')
shape(s,.76,2.60,2.25,1.35,SOFT,r=.10);num(s,'~7.2k',.97,2.78,1.8,.62,42,GREEN);t(s,'expected orders',.97,3.43,1.8,.31,15,INK,True)
line(s,3.01,3.27,3.62,3.27,GREEN,2);line(s,3.62,2.65,3.62,4.00,GREEN,2);arrow(s,3.62,2.65,4.16,2.65);arrow(s,3.62,4.00,4.16,4.00)
for yy,ttl,co,fill in [(2.18,'A: Manual',INK,SOFT),(3.53,'B: Asset scan',WHITE,GREEN)]:
    shape(s,4.17,yy,3.07,.95,fill,r=.10);t(s,ttl,4.40,yy+.22,2.64,.47,25,co,True);arrow(s,7.24,yy+.48,7.75,yy+.48)
shape(s,7.76,2.18,4.77,2.30,'DDEAD8',r=.1);label(s,'PRIMARY METRIC',8.0,2.42,4,GREEN);t(s,'Correct closeout within 24h',8.0,2.87,4.27,.76,25,INK,True);t(s,'Target: +8 pp vs control',8.0,3.76,4.27,.37,17,GREEN,True)
line(s,.79,4.89,12.54,4.89,LINE);t(s,'Day 21',.80,5.17,3.6,.46,25,INK,True);t(s,'Close enrollment',.80,5.69,3.6,.30,16,MUT);t(s,'Day 22',4.76,5.17,3.6,.46,25,INK,True);t(s,'Mature readout',4.76,5.69,3.6,.30,16,MUT);t(s,'Quality gate',8.70,5.17,3.6,.46,25,GREEN,True);t(s,'Guardrails must pass',8.70,5.69,3.6,.30,16,MUT)
button(s,'← Quick view',.67,6.43,1.69,.36,SOFT,INK,1)
button(s,'← Deep view',2.50,6.43,1.69,.36,SOFT,INK,2)
# 8: diagnostics and cohort timing
s=base(8,'03 / Evidence','Measure closeout quality, speed and wrong-asset risk', 'The primary denominator is all assigned eligible work orders. Count correct closeouts within 24 hours. Diagnose time spent on asset entry, scan failures and completion. Monitor wrong-asset associations and reopen rates. Check repeated technicians, assignment, event definitions and guardrail limits before launch.',28,sub='Use all assigned eligible orders and the same 24-hour window in both arms.')
for i,(a,b,c) in enumerate([('PRIMARY','Correct closeout within 24h','Shows whether more orders close correctly on time.'),('DIAGNOSTIC','Entry time, scan failures, completion','Identifies where the workflow improves or fails.'),('GUARDRAILS','Wrong-asset links and reopen rate','Protects data integrity and service quality.')]):
    yy=2.46+i*1.20;label(s,a,.79,yy,2.3,GREEN if i<2 else ORANGE);t(s,b,3.0,yy-.05,9.2,.46,24,INK,True);t(s,c,3.0,yy+.51,9.2,.38,17,MUT);line(s,.79,yy+.91,12.52,yy+.91,LINE,.8)
t(s,'Confirm traffic, clustering, tracking and thresholds.',.80,6.26,10.1,.35,18,GREEN,True)
button(s,'← Deep view',10.77,6.43,1.69,.36,SOFT,INK,2)
# 9: explicit decision matrix
s=base(9,'03 / Evidence','Agree when to expand, revise or stop', 'Pre-agree the eight-point target and uncertainty rule, with power accounting for repeated technicians. Recommend expansion only when credible lift clears the target and quality safeguards pass. An inconclusive result requires an agreed extension or revision. If a quality safeguard fails, halt or roll back.',27,sub='Decision policy is proposed, not a result. Confirm sample size, thresholds and analysis before enrollment.')
for i,(head,body,action,fill,co) in enumerate([('MEETS TARGET','Credible ≥8 pp lift; guardrails pass.','Recommend expansion','DDEAD8',GREEN),('INCONCLUSIVE','Uncertainty or insufficient mature sample.','Revise / agreed extension',SOFT,INK),('FAILS / UNSAFE','Misses agreed criteria or breaches safety.','Stop / roll back',PALE,ORANGE)]):
    xx=.78+i*4.07;shape(s,xx,2.53,3.81,3.53,fill,r=.08);label(s,head,xx+.20,2.80,3.45,co);t(s,body,xx+.20,3.25,3.36,1.24,22,INK,True);line(s,xx+.20,4.73,xx+3.58,4.73,LINE);t(s,action,xx+.20,5.06,3.36,.75,20,co,True)
button(s,'← Deep view',.67,6.43,1.69,.36,SOFT,INK,2)
# 10: universal close
s=base(10,'Decision','Approve the bounded pilot by Friday', 'Please approve the four-day scoped pilot for the next cycle by Friday. Product and engineering will confirm scope and launch gates. Return with mature results on day 22. Today we authorize the experiment only.',12,True)
num(s,'PILOT',.63,2.34,6.1,1.20,80,LIME);t(s,'Asset scan / 50% variant / 21 days',.71,3.76,6.95,.64,22,WHITE,True);t(s,'4-day estimate; readout day 22',.71,4.52,6.8,.5,20,'C6DFD0')
line(s,8.03,2.32,8.03,6.14,'43675B');label(s,'NEXT CYCLE',8.36,2.49,4.18,LIME);t(s,'Confirm scope and launch gates.',8.36,2.91,4.18,.78,24,WHITE,True);label(s,'AFTER READOUT',8.36,4.15,4.18,LIME);t(s,'Recommend expansion, revision or rollback.',8.36,4.55,4.18,1.0,23,WHITE,True)
button(s,'Return to overview',.71,6.30,2.43,.40,'37574D',WHITE,1)
for sh,target in links:sh.click_action.target_slide=slides[target-1]
for slide in slides:
    for sh in slide.shapes:
        for node in list(sh._element.xpath('./p:style')):node.getparent().remove(node)
p.core_properties.title='Fieldwork | One decision, three depths';p.core_properties.author='PPT Storytelling Pro';p.core_properties.subject='Fictional product decision showcase; synthetic case data';p.core_properties.comments='Original concept UI; no live customer data.'
p.save(OUT/'demo-base.pptx')
