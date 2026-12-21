"""Rebuild the original anonymized schematic PNGs (requires Pillow and a sans font).
No archival inputs are read. Figure content is illustrative, never a performance result.
"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
O=Path(__file__).resolve().parent/'visuals';O.mkdir(exist_ok=True)
W,H=1280,610
BG='#f3f5f7';INK='#17323f';MUTE='#5a6a76';BLUE='#2c6caa';RED='#b44c3f';TEAL='#12827e';GRAY='#cbd5df';WHITE='#ffffff';GOLD='#be8a25'
def font(n,bold=False):
 for path in [f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if bold else ""}.ttf',f'/usr/share/fonts/truetype/liberation2/LiberationSans-{"Bold" if bold else "Regular"}.ttf']:
  try:return ImageFont.truetype(path,n)
  except OSError:pass
 return ImageFont.load_default()
def txt(d,x,y,s,n=23,c=INK,b=False):d.text((x,y),s,font=font(n,b),fill=c)
def box(d,x,y,w,h,label='',fill=WHITE,stroke=GRAY,c=INK,n=22):
 d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill=fill,outline=stroke,width=2)
 if label:
  ls=label.split('\n'); yy=y+(h-len(ls)*(n+5))/2
  for line in ls:
   bb=d.textbbox((0,0),line,font=font(n,True));txt(d,x+(w-bb[2])/2,yy,line,n,c,True);yy+=n+5
def arrow(d,a,b,c=MUTE,width=4):
 import math
 d.line((a,b),fill=c,width=width); ang=math.atan2(b[1]-a[1],b[0]-a[0]);p=[b,(b[0]-12*math.cos(ang-.5),b[1]-12*math.sin(ang-.5)),(b[0]-12*math.cos(ang+.5),b[1]-12*math.sin(ang+.5))]; d.polygon(p,fill=c)
def node(d,x,y,label,c=TEAL):
 d.ellipse((x-14,y-14,x+14,y+14),fill=c);txt(d,x+20,y-13,label,20)
def scatter(d,x,y,cluster=False,query=False):
 for dx,dy,c in ([(30,35,BLUE),(47,63,BLUE),(65,30,BLUE),(130,90,TEAL),(150,73,TEAL),(165,108,TEAL),(85,126,GOLD),(100,154,GOLD),(115,137,GOLD)] if cluster else [(40,35,BLUE),(85,65,TEAL),(110,40,GOLD),(58,95,BLUE),(104,105,TEAL),(145,68,GOLD),(80,139,GOLD),(132,145,BLUE),(170,112,TEAL)]):
  d.ellipse((x+dx-7,y+dy-7,x+dx+7,y+dy+7),fill=c)
 if query:
  q=(x+177,y+86);d.polygon([(q[0],q[1]-11),(q[0]+11,q[1]),(q[0],q[1]+11),(q[0]-11,q[1])],fill=INK)
def base(title,left,right,lesson):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 txt(d,42,25,title,33,INK,True)
 txt(d,43,75,'ORIGINAL SCHEMATIC  /  NOT ARCHIVAL SLIDES OR MEASURED DATA',15,MUTE,True)
 for x,heading,c in [(40,left,RED),(660,right,TEAL)]:
  box(d,x,115,580,410,fill=WHITE);txt(d,x+24,136,heading,22,c,True);d.line((x+24,174,x+556,174),fill=GRAY,width=2)
 txt(d,43,552,lesson,22,INK,True)
 return im,d
def save(im,name):im.save(O/name,optimize=True)
# 1. Abstract names vs observable behaviors
im,d=base('Start with what the model can observe','BEFORE · specifications first','AFTER · behavior first','Rule: introduce observable meaning before dimensionality.')
for i,s in enumerate(['Sequence: N values','Statistics: D features','Context: K fields']):box(d,80,196+i*82,500,62,s,n=22)
for i,(s,c) in enumerate([('Move order',BLUE),('Recurrent patterns',TEAL),('Game conditions',GOLD)]):
 x=690;y=198+i*88;box(d,x,y,300,63,s,'#f3f6f9',GRAY,n=21);arrow(d,(990,y+31),(1054,323),c)
box(d,1054,274,145,98,'Shared\nencoder','#e3f1ed',TEAL,n=20)
txt(d,694,478,'Dimensions may follow in notes or deep view.',17,MUTE)
save(im,'01-function.png')
# 2. Mechanism
im,d=base('Differentiate mechanism roles','BEFORE · untyped pipeline','AFTER · typed relationships','Rule: supervision is not a representation; the model is not its output.')
box(d,80,225,480,70,'Features / labels / embeddings');arrow(d,(320,295),(320,345),RED);box(d,175,345,290,79,'AI system', '#f8e9e6',RED);txt(d,84,456,'What is input, and what is learned?',20,RED)
box(d,690,220,146,74,'Record',n=19);box(d,866,220,150,74,'Encoder','#e3f1ed',TEAL,n=19);box(d,1046,220,160,74,'Vector',n=19)
arrow(d,(836,257),(866,257));arrow(d,(1016,257),(1046,257));box(d,866,372,150,72,'Known ID',n=19);arrow(d,(941,372),(941,295),GOLD);txt(d,1019,359,'learning signal',16,GOLD);txt(d,692,477,'At use time: record → encoder → vector.',18,MUTE)
save(im,'02-mechanism.png')
# 3. Invariant comparison
im,d=base('Keep identity fixed while changing the condition','BEFORE · too many changes','AFTER · one variable changes','Rule: keep the same role and position; change only the meaningful cue.')
for x,y,c,name in [(104,245,BLUE,'ID A'),(402,300,GOLD,'ID B')]:
 d.ellipse((x,y,x+80,y+80),fill=c);txt(d,x,y+88,name,21);txt(d,x,y-36,'Role '+('1' if x==104 else '2'),18,MUTE)
arrow(d,(227,280),(382,334),RED);txt(d,75,456,'Identity, color, position all changed.',20,RED)
for y,role,c in [(226,'Condition 1',BLUE),(352,'Condition 2',GOLD)]:
 d.ellipse((711,y,783,y+72),fill=TEAL);txt(d,799,y+21,'Same ID A',23,INK,True);box(d,1000,y,192,72,role,'#f3f6f9',c,n=18)
txt(d,695,478,'Illustration; vector equality is not asserted.',17,MUTE)
save(im,'03-invariant.png')
# 4. Stateful sequence
im,d=base('One question can take several frames','BEFORE · all states at once','AFTER · stable visual grammar','Rule: each frame must introduce a new judgment, not a new title.')
box(d,74,202,510,284,'', '#f6f8fa');scatter(d,102,239,False);scatter(d,340,239,True,True);txt(d,92,427,'Training + reference + query',21,RED,True)
for i,(lab,cluster,q) in enumerate([('1 · MIXED',False,False),('2 · GROUPED',True,False),('3 · QUERY',True,True)]):
 x=680+i*185;box(d,x,202,176,237,'','#f6f8fa')
 small=Image.new('RGB',(200,175),'#f6f8fa');sd=ImageDraw.Draw(small);scatter(sd,0,0,cluster,q);im.paste(small.resize((166,145)),(x+5,252))
 txt(d,x+8,214,lab,14,INK,True)
txt(d,690,475,'One concept / three meaningful states',19,MUTE)
save(im,'04-sequence.png')
# 5. Prediction
im,d=base('If you ask a question, do not show the answer','BEFORE · answer leaks','AFTER · prediction, then reveal','Rule: reveal the reason only after the audience can make a judgment.')
box(d,74,201,512,72,'Which group? B is closest!', '#f8e9e6',RED,n=21);scatter(d,198,278,True,True)
txt(d,90,455,'Title already answers the question.',20,RED)
box(d,690,194,250,63,'Which group?',n=19);scatter(d,707,267,True,True);box(d,957,194,250,63,'Compare distances',n=18)
scatter(d,973,267,True,True);d.line((973+177,267+86,973+150,267+73),fill=TEAL,width=4)
txt(d,700,450,'PAUSE',18,MUTE,True);txt(d,984,450,'REVEAL BASIS',18,TEAL,True)
save(im,'05-reveal.png')
# 6. Boundary
im,d=base('Never imply an unknown query supplies supervision','BEFORE · ambiguous adaptation','AFTER · separate adaptation and use','Rule: check every data-flow endpoint, not just the object labels.')
box(d,72,208,220,72,'Known reference',n=18);box(d,368,208,220,72,'Unknown query',n=18);box(d,194,354,258,75,'Adapt model','#f8e9e6',RED,n=22)
arrow(d,(182,280),(280,354));arrow(d,(478,280),(365,354),RED);txt(d,89,468,'Unknown can appear to train the model.',20,RED)
txt(d,693,191,'ADAPT',17,TEAL,True);box(d,690,223,196,62,'Known only',n=18);box(d,1013,223,188,62,'Adapt encoder',n=18);arrow(d,(886,254),(1013,254))
d.line((690,315,1200,315),fill=GRAY,width=2);txt(d,693,327,'USE',17,TEAL,True)
box(d,690,361,196,57,'Known + query',n=18);box(d,921,361,123,57,'Encode',n=18);box(d,1077,361,124,57,'Compare',n=18);arrow(d,(886,390),(921,390));arrow(d,(1044,390),(1077,390))
txt(d,692,478,'Same trained encoder; no unknown label.',17,MUTE)
save(im,'06-boundary.png')
# 7. Evidence
im,d=base('Separate evidence contexts and causal claims','BEFORE · one tempting story','AFTER · a bounded judgment','Rule: distinguish selection from validation and bundle from isolated effect.')
txt(d,82,201,'Illustration: mixed evaluation sets',19,MUTE);d.line((100,425,550,425),fill=GRAY,width=3)
for xy in [(140,391),(290,314),(505,228)]:d.ellipse((xy[0]-9,xy[1]-9,xy[0]+9,xy[1]+9),fill=RED)
d.line([(140,391),(290,314),(505,228)],fill=RED,width=4)
txt(d,105,453,'Different tests connected as a trend.',20,RED)
box(d,687,202,243,95,'Selection\nImproves','#e4f1ee',TEAL,n=20);box(d,950,202,243,95,'Holdout\nDeclines','#faece8',RED,n=20)
for i,s in enumerate(['Change A','Change B','Change C']):box(d,688+i*171,333,162,58,s,n=17)
for i in range(3):arrow(d,(769+i*171,391),(944,436),MUTE,3)
box(d,820,436,248,58,'Combined result', '#e4f1ee',TEAL,n=18)
save(im,'07-evidence.png')
# 8. Route
im,d=base('Optimize the decision, not the number of slides','BEFORE · required context scattered','AFTER · complete entry + optional depth','Rule: short and deep visits share one contract; depth answers real questions.')
for i,s in enumerate(['Ask','Evidence 1','UI before','UI after','Risk','Close']):
 x=76+(i%3)*177;y=205+(i//3)*118;box(d,x,y,160,73,s,n=17)
 if i%3<2:arrow(d,(x+160,y+36),(x+177,y+36),RED,3)
arrow(d,(582,279),(582,311),RED,3);txt(d,79,477,'Skipping a page loses required context.',19,RED)
box(d,688,193,514,63,'Decision + essential basis + risk', '#e4f1ee',TEAL,n=20)
for i,s in enumerate(['Value','Effort','Test']):
 x=688+i*174;box(d,x,294,166,62,s,n=19);arrow(d,(x+83,256),(x+83,294),TEAL,3)
 box(d,x,385,166,62,'Optional detail',n=16);arrow(d,(x+83,356),(x+83,385),MUTE,3)
txt(d,688,478,'Every entry can return to the shared decision.',17,MUTE)
save(im,'08-route.png')
# 9. Local scope
im,d=base('Repair the allowed field, not the entire deck','BEFORE · counters stale','AFTER · scoped edit','Rule: compare physical order, notes, targets and unchanged user content.')
for i,label in enumerate(['01 / 03','02 / 03','02 / 03','04 / 03']):
 x=80+(i%2)*250;y=198+(i//2)*135;box(d,x,y,230,100,'', '#f6f8fa');txt(d,x+18,y+16,'Protected content',18);txt(d,x+120,y+65,label,21,RED,True)
for i,label in enumerate(['01 / 04','02 / 04','03 / 04','04 / 04']):
 x=690+(i%2)*250;y=198+(i//2)*135;box(d,x,y,230,100,'','#f6f8fa');txt(d,x+18,y+16,'Protected content',18);txt(d,x+120,y+65,label,21,TEAL,True)
txt(d,696,478,'Only permitted counters change.',18,MUTE)
save(im,'09-local.png')
