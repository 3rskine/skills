"""Independent actual-OOXML mutation checks for the unified scanner."""
import copy,json,sys,re
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from xml.etree import ElementTree as E
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from audit_pptx import inspect_deck,compare
lesson=json.loads((ROOT/'examples/lesson/plan.json').read_text(encoding='utf-8'));product=json.loads((ROOT/'examples/product-proposal/plan.json').read_text(encoding='utf-8'));ld=ROOT/'examples/lesson/lesson.pptx';pd=ROOT/'examples/product-proposal/Fieldwork_Multi_Depth_Proposal.pptx';n=0
def ok(condition,label):
    global n
    assert condition,label; n+=1;print('PASS',label)
def codes(deck,p=None):return {x['code'] for x in inspect_deck(deck,True,plan=p)['issues']}
ok(not codes(ld,lesson),'actual lesson matches v5');ok(not codes(pd,product),'actual product matches v5')
a=inspect_deck(pd,True,plan=product);ok(len(a['zooms'])==6 and {x['kind'] for x in a['zooms']}=={'slide','section'},'actual six native zooms');ok(len(a['sections'])==5,'five native sections')
for code,key,val in [('SLIDE_TEXT','visible_tokens',['fake']),('NOTE_TEXT','note_tokens',['fake']),('CLICK_COUNT','clicks',1),('SLIDE_ID','slide_id',9999)]:
 q=copy.deepcopy(lesson);q['pages'][0][key]=val;ok(code in codes(ld,q),code)
q=copy.deepcopy(lesson);q['frames'][0]['say']='Missing actual script.';ok('SCRIPT_DRIFT' in codes(ld,q),'script drift')
q=copy.deepcopy(lesson);q['frames'][0]['example_label']='Missing actual label';ok('MISSING_EXAMPLE_LABEL' in codes(ld,q),'label drift')
q=copy.deepcopy(lesson);q['instances'][0]['shape']='Not a real shape';ok('MISSING_VISIBLE_OBJECT' in codes(ld,q),'object anchor drift')
for token in ('which reference is closer','choose using distance'):
 q=copy.deepcopy(lesson);q['frames'][0]['withheld_text']=[token];ok('ANSWER_TEXT' in codes(ld,q),'forbidden phrase in actual title/notes')
q=copy.deepcopy(lesson);q['frames'][0]['withheld_text']=['secret answer'];q['routes'][0]['visits'][0]['say']='secret answer';ok('ANSWER_TEXT' in codes(ld,q),'forbidden phrase in visit speech')
with TemporaryDirectory() as tmp:
 out=Path(tmp)/'changed.pptx'
 def rewrite(deck,fn):
  with ZipFile(deck) as a,ZipFile(out,'w') as b:
   for info in a.infolist():b.writestr(info,fn(info.filename,a.read(info)))
 def broken(n,b):
  if n=='ppt/slides/slide1.xml':b=b.replace(b'01 / 06',b'01 / 27')
  if n=='ppt/slides/slide2.xml':b=b.replace(b'02 / 06',b'')
  if n=='ppt/slides/slide3.xml':b=b.replace(b'</p:sld>',b'<p:timing><p:spTgt spid="88888888"/></p:timing><p:sldZmObj sldId="99999"/></p:sld>')
  return b
 rewrite(ld,broken);a=inspect_deck(out,True)
 for c in ('PHYSICAL_NUMBER','MISSING_NUMBER','ANIMATION_TARGET','ZOOM_TARGET'):ok(c in {x['code'] for x in a['issues']},c)
 diff=compare(ld,out,a);ok(diff['changed_xml_same_notes']==[1,2,3] and len(diff['parts_changed'])==3,'local edit comparison')
 rewrite(pd,lambda n,b:b.replace('Closeouts · funnel · upside'.encode(),b'Missing scope') if n=='ppt/slides/slide2.xml' else b);ok('HUB_CUE_MISSING' in codes(out,product),'actual deep cue removed')
 def remove_return(n,b):
  if n=='ppt/slides/slide8.xml':b=re.sub(rb'<a:hlinkClick\b[^>]*/>',b'',b)
  return b
 rewrite(pd,remove_return);ok('MISSING_LINK' in codes(out,product),'actual intermediate return removed')
 rewrite(pd,lambda n,b:b.replace(b'returnToParent="1"',b'returnToParent="0"') if n=='ppt/slides/slide2.xml' else b);ok('NATIVE_ZOOM_MISMATCH' in codes(out,product),'actual native return flag changed')
print(n,'artifact checks passed')
