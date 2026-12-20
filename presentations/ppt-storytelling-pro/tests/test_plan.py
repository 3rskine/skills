"""Regression tests for the unified v5 plan, independent of deck rendering."""
from pathlib import Path
import sys,json,copy
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from validate_plan import validate
from presenter_playbook import render
lesson=json.loads((ROOT/'examples/lesson/plan.json').read_text(encoding='utf-8')); product=json.loads((ROOT/'examples/product-proposal/plan.json').read_text(encoding='utf-8'))
count=0
def ok(condition,label):
    global count
    assert condition,label;count+=1;print('PASS',label)
def bad(base,code,change):
    q=copy.deepcopy(base);change(q);r=validate(q);ok(code in {x['code'] for x in r['issues']},(code,r['issues']))
def f(q,i=0):return q['frames'][i]
def r(q,i=0):return q['routes'][i]
def v(q,i=0,j=0):return r(q,i)['visits'][j]
for name,plan in [('lesson',lesson),('product',product),('starter',json.loads((ROOT/'templates/presentation-plan.json').read_text(encoding='utf-8')))]:
    ok(validate(plan)['structural_status']=='PASS',name)
ok(validate(product)['route_seconds']=={'30s':27,'2min':111,'5min':251},'route arithmetic')
ok((ROOT/'examples/product-proposal/speaker-notes.md').read_text(encoding='utf8').split('\n\n',1)[1]==render(product),'generated presenter playbook matches plan')
for code,mutation in [
 ('VERSION',lambda q:q.update(version=4)),
 ('BRIEF',lambda q:q['brief'].update(audience='')),
 ('DUPLICATE_ID',lambda q:q['claims'].append(q['claims'][0])),
 ('CLAIM_CYCLE',lambda q:q['claims'][0].update(parent='value')),
 ('CLAIM_NO_EVIDENCE',lambda q:q['claims'][0].update(evidence=[])),
 ('EVIDENCE_FIELDS',lambda q:q['evidence'][0].update(boundary='')),
 ('CONTRACT',lambda q:q['contract'].update(closing_claims=[])),
 ('CHAPTER_CONTIGUITY',lambda q:q['chapters'][1]['pages'].reverse()),
 ('CHAPTER_OWNER',lambda q:q['pages'][4].update(chapter='value')),
 ('ENTRY_COVERAGE',lambda q:f(q,2).update(claims=['value'])),
 ('OPENING_COVERAGE',lambda q:f(q).update(claims=['ask'])),
 ('CLOSING_COVERAGE',lambda q:f(q,9).update(claims=[])),
 ('FRAME_CLAIM_EVIDENCE',lambda q:f(q)['evidence'].remove('E01')),
 ('ROUTE_COVERAGE',lambda q:r(q)['required_claims'].append('upside')),
 ('REQUIRED_EVIDENCE_MISSING',lambda q:r(q)['required_evidence'].append('E09')),
 ('HUB_CUES',lambda q:q['hubs'][1]['anchors'][0].update(coverage_label='')),
 ('INDISTINGUISHABLE_HUBS',lambda q:q['hubs'][1].update(mode_label=q['hubs'][0]['mode_label'])),
 ('HUB_ANCHORS',lambda q:q['hubs'][1]['anchors'].reverse()),
 ('EARLY_EXIT',lambda q:q['navigation'].__setitem__(slice(None),[e for e in q['navigation'] if e['id']!='S08-link-S02'])),
 ('ZOOM_COVERAGE',lambda q:q['navigation'][3].update(coverage=['S03'])),
 ('NAV_EDGE_USE',lambda q:v(q,1).update(edge='bad')),
 ('VISIT_TARGET',lambda q:v(q).update(target='S99')),
 ('NAV_STOP',lambda q:v(q,1,1).update(action='stop')),
 ('SECTION_NEXT',lambda q:v(q,2,2).update(target='S05')),
 ('TIME_OVER',lambda q:v(q).update(seconds=200)),
 ('TIME_BUDGET',lambda q:r(q).update(reserve_seconds=0)),
 ('REPLAY',lambda q:v(q,1,2).pop('return_reason')),
 ('REQUIRED_PAGE_MISSING',lambda q:r(q).update(required_pages=['S04'])),
 ('VISIT_FRAME_PAGE',lambda q:v(q,1,1).update(frames=['FS04'],resume=True)),
 ('MECHANISM_ENDPOINT',lambda q:q['mechanism']['edges'][0].update(to='missing')),
 ('SEMANTIC_DRIFT',lambda q:f(q)['bindings'][0].update(semantic='decision')),
 ('FRAME_BINDINGS',lambda q:f(q)['bindings'].pop()),
 ('INSTANCE',lambda q:q['instances'][0].update(semantic='invalid')),
 ('FRAME_CLICK_ORDER',lambda q:f(q).update(click=1)),
 ('LIFECYCLE_ACTION',lambda q:f(q).update(operations=[{'action':'replace','instance':f(q)['visible_instances'][0]}])),
 ('UNKNOWN_CLAIM',lambda q:f(q).update(claims=['invalid'])),
 ('UNREACHABLE_PAGE',lambda q:q['routes'].pop()),
 ('VISIT_ID',lambda q:v(q,1).update(id=v(q)['id'])),
 ('NAV_STOP',lambda q:v(q,0,1).update(action='next')),
]:bad(product,code,mutation)
for code,mutation in [
 ('EVENT_UNDEFINED',lambda q:f(q)['events'].insert(0,{'action':'use','concept':'Absolute difference'})),
 ('MISSING_CLUE',lambda q:f(q)['visible_instances'].clear()),
 ('VISIBLE_ANSWER',lambda q:f(q)['visible_instances'].append(f(q)['withheld_instances'][0])),
 ('UNCLOSED_THREAD',lambda q:f(q,5).pop('closes_threads')),
 ('UNLABELLED_EXAMPLE',lambda q:f(q).pop('example_label')),
 ('FRAME_INSTANCE_PAGE',lambda q:f(q)['visible_instances'].append(q['instances'][-1]['id'])),
 ('PREDICT_CLUES',lambda q:f(q)['required_clues'].clear()),
 ('NAV_NEXT',lambda q:v(q).update(target='close')),
 ('CROSS_SCOPE_COMPARISON',lambda q:(q['evidence'][1].update(scope='different scope'),f(q,2).update(comparisons=[{'evidence':['E1','E2'],'direct':True}]))),
 ('ILLUSTRATION_MIXES_MEASURED',lambda q:(q['evidence'][1].update(kind='observed'),f(q,2).update(comparisons=[{'evidence':['E1','E2'],'direct':True}]))),
 ('BUNDLED_CAUSE',lambda q:f(q,2).update(comparisons=[{'evidence':['E1','E2'],'direct':False,'attribution':'single','changes':['a','b']}])),
 ('QUESTION_ORDER',lambda q:f(q).update(resolves=['unopened'])),
]:bad(lesson,code,mutation)
# A separate short route cannot rely on a concept taught only in the full route.
bad(product,'EVENT_UNDEFINED',lambda q:f(q,0).update(events=[{'action':'use','concept':'on-time closeout'},{'action':'define','concept':'test'}]))
# Explicit abort from an intermediate state is valid as a declaration (not runtime).
q=copy.deepcopy(product); rr=copy.deepcopy(q['routes'][2]);rr['id']='interruption';rr['kind']='recovery';rr['purpose']='Abort evidence chapter and disclose missing detail';rr['required_claims']=[];rr['required_evidence']=[];rr['visits']=rr['visits'][:10]+rr['visits'][-2:];rr['visits'][9].update(action='abort',target='S02',edge='S08-link-S02');rr['visits'][9]['cue']='Manual early exit';
for i,x in enumerate(rr['visits']):x['id']=f'interruption-{i}'
q['routes'].append(rr);ok(validate(q)['structural_status']=='PASS',('declared abort',validate(q)))
print(f'{count} unified plan checks passed')
