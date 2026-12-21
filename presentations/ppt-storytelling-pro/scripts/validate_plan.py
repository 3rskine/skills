"""Validate the single v5 presentation plan (declarations only). Python 3.10+."""
import argparse, json, math
from pathlib import Path
from outcomes import check as check_cohort

KINDS={'observed','design','illustration','estimate','reflection','unknown'}
OPS={'introduce','keep','move','transform','exit','reappear'}

def filled(x): return isinstance(x,str) and bool(x.strip())
def finite(x): return type(x) in (int,float) and math.isfinite(x)
def validate(p):
    issues=[]; totals={}
    def fail(c,w): issues.append({'code':c,'message':str(w)})
    def req(ok,c,w):
        if not ok: fail(c,w)
    def index(rows, label):
        if not isinstance(rows,list): raise TypeError(label+' must be an array')
        result={x['id']:x for x in rows}; req(len(result)==len(rows) and all(filled(k) for k in result),'DUPLICATE_ID',label); return result
    def refs(xs,lookup,c,w):
        if not isinstance(xs,list) or any(not filled(x) for x in xs): raise TypeError(f'{w}: expected ID array')
        req(len(xs)==len(set(xs)),'DUPLICATE_REF',w)
        req(set(xs)<=set(lookup),c,w); return set(xs)
    try:
        if 'cohort' in p:
            try:
                check_cohort(p['cohort'])
            except (ValueError,TypeError,KeyError) as err:
                fail('COHORT',err)
        req(p['version']==5,'VERSION',p.get('version'))
        brief=p['brief']; req(all(filled(brief.get(k)) for k in ('audience','intent','scope','takeaway','strategy','acceptance')),'BRIEF','audience/intent/scope/takeaway/strategy/acceptance')
        claims=index(p['claims'],'claims'); ev=index(p['evidence'],'evidence'); pages=index(p['pages'],'pages'); chapters=index(p['chapters'],'chapters'); segments=index(p['segments'],'segments'); frames=index(p['frames'],'frames'); routes=index(p['routes'],'routes'); edges=index(p['navigation'],'navigation')
        req(bool(claims and ev and pages and chapters and segments and frames and routes),'EMPTY_PLAN','core arrays')
        known=set(p['known_concepts']); concepts=set(p['concepts']); req(known<=concepts,'UNKNOWN_CONCEPT','initial')
        contract=p['contract']; required=refs(contract['required_claims'],claims,'UNKNOWN_CLAIM','contract'); opening=refs(contract['opening_claims'],claims,'UNKNOWN_CLAIM','opening'); closing=refs(contract['closing_claims'],claims,'UNKNOWN_CLAIM','closing'); required_ev=refs(contract['required_evidence'],ev,'UNKNOWN_EVIDENCE','contract'); req(bool(required and closing) and opening|closing<=required,'CONTRACT','required/open/close')
        threads=set(p['threads']); req(bool(threads),'THREADS','empty')
        for k,e in ev.items(): req(e['kind'] in KINDS and all(filled(e.get(t)) for t in ('source','scope','boundary')),'EVIDENCE_FIELDS',k)
        for k,c in claims.items():
            req(all(filled(c.get(t)) for t in ('statement','boundary')),'CLAIM_FIELDS',k); req(bool(refs(c['evidence'],ev,'UNKNOWN_EVIDENCE',k)),'CLAIM_NO_EVIDENCE',k)
            if c.get('parent') is not None: req(c['parent'] in claims and c['parent']!=k,'CLAIM_PARENT',k)
        for k in claims:
            seen=set(); n=k
            while n in claims and claims[n].get('parent') is not None:
                if n in seen: fail('CLAIM_CYCLE',k); break
                seen.add(n); n=claims[n]['parent']
        order=list(pages); owners={}; entries={}
        for k,c in chapters.items():
            group=c['pages']; refs(group,pages,'CHAPTER_PAGE',k); req(bool(group) and group==order[order.index(group[0]):order.index(group[0])+len(group)],'CHAPTER_CONTIGUITY',k)
            req(c['entry']==group[0],'ENTRY_PAGE',k); entries[c['entry']]=k
            for i in group: req(i not in owners,'CHAPTER_OVERLAP',i); owners[i]=k
            refs(c['entry_claims'],claims,'UNKNOWN_CLAIM',k)
            req(filled(c['question']),'CHAPTER_QUESTION',k)
        for k,x in pages.items():
            req(x['chapter']==owners.get(k),'CHAPTER_OWNER',k); req(x['role'] in ('required','optional','hub','close','reference'),'PAGE_ROLE',k)
            req(filled(x['title']),'PAGE_TITLE',k); req(type(x['clicks'])==int and x['clicks']>=0,'CLICK_SPEC',k)
            req(bool(x['visible_tokens']) and all(filled(t) for t in x['visible_tokens']) and bool(x['note_tokens']) and all(filled(t) for t in x['note_tokens']),'ARTIFACT_ANCHORS',k)
            if 'slide_id' in x: req(str(x['slide_id']).isdigit(),'SLIDE_ID',k)
        ids=[str(x['slide_id']) for x in pages.values() if 'slide_id' in x]; req(len(ids)==len(set(ids)),'DUPLICATE_SLIDE_ID','pages')
        mech=p['mechanism']; nodes=index(mech['nodes'],'mechanism nodes'); medges=index(mech['edges'],'mechanism edges'); req(bool(nodes) or filled(mech.get('not_applicable')),'MECHANISM_EMPTY','mechanism')
        for k,n in nodes.items(): req(all(filled(n.get(t)) for t in ('type','definition')) and n['evidence'] in ev,'MECHANISM_NODE',k)
        for k,e in medges.items(): req(e['from'] in nodes and e['to'] in nodes,'MECHANISM_ENDPOINT',k); req(all(filled(e.get(t)) for t in ('meaning','condition','type')) and e['evidence'] in ev,'MECHANISM_EDGE',k)
        vocab=index(p['visual_vocabulary'],'vocabulary'); instances=index(p['instances'],'instances')
        for k,x in vocab.items(): req(x['node'] in nodes and all(filled(x.get(t)) for t in ('meaning','visual','role')),'VOCABULARY',k)
        for k,x in instances.items(): req(x['semantic'] in vocab and x['page'] in pages and filled(x['shape']),'INSTANCE',k)
        for k,s in segments.items():
            req(s['thread'] in threads and all(filled(s.get(t)) for t in ('question','answer','test')),'SEGMENT_FIELDS',k)
            if 'revises' in s: req(s['revises'] in segments and s['revises']!=k and filled(s.get('revision')),'REVISION',k)
        pageframes={i:[] for i in pages}
        for k,f in frames.items():
            i=f['page']; req(i in pages and f['segment'] in segments,'FRAME_PAGE_SEGMENT',k); pageframes[i].append(k)
            req(all(filled(f.get(t)) for t in ('focus','say','delta')) and f['phase'] in ('show','predict','reveal','transfer','recap'),'FRAME_FIELDS',k)
            fs=refs(f['claims'],claims,'UNKNOWN_CLAIM',k); es=refs(f['evidence'],ev,'UNKNOWN_EVIDENCE',k)
            for c in fs: req(set(claims[c]['evidence'])<=es,'FRAME_CLAIM_EVIDENCE',k+':'+c)
            if any(ev[e]['kind']=='illustration' for e in es): req(filled(f.get('example_label')),'UNLABELLED_EXAMPLE',k)
            for co in f.get('comparisons',[]):
                es2=refs(co['evidence'],ev,'UNKNOWN_EVIDENCE',k); req(len(es2)>=2 and es2<=es,'COMPARISON_EVIDENCE',k); req(type(co.get('direct',True))==bool,'COMPARISON_FLAG',k)
                if co.get('direct',True):
                    req(len({ev[e]['scope'] for e in es2})==1,'CROSS_SCOPE_COMPARISON',k); req(not {'observed','illustration'}<={ev[e]['kind'] for e in es2},'ILLUSTRATION_MIXES_MEASURED',k)
                if co.get('attribution')=='single': req(len(co.get('changes',[]))==1,'BUNDLED_CAUSE',k)
            visible=refs(f['visible_instances'],instances,'FRAME_INSTANCE',k); clues=refs(f['required_clues'],instances,'FRAME_INSTANCE',k); withheld=refs(f['withheld_instances'],instances,'FRAME_INSTANCE',k)
            req(all(instances[x]['page']==i for x in visible|clues|withheld),'FRAME_INSTANCE_PAGE',k); req(clues<=visible,'MISSING_CLUE',k); req(not visible&withheld,'VISIBLE_ANSWER',k)
            if f['phase']=='predict': req(bool(clues and withheld),'PREDICT_CLUES',k)
            req(not any(instances[x].get('absent') for x in visible),'VISIBLE_ABSENT',k)
            bindings={b['instance']:b['semantic'] for b in f['bindings']}; req(len(bindings)==len(f['bindings']) and set(bindings)==visible,'FRAME_BINDINGS',k)
            req(all(x in instances and instances[x]['semantic']==s for x,s in bindings.items()),'SEMANTIC_DRIFT',k)
            for op in f.get('operations',[]): req(op['action'] in OPS and op['instance'] in instances and instances[op['instance']]['page']==i,'LIFECYCLE_ACTION',k)
            for event in f['events']: req(event['concept'] in concepts and event['action'] in ('define','use'),'CONCEPT_EVENT',k)
            refs(f.get('closes_threads',[]),threads,'UNKNOWN_THREAD',k)
        for i,seq in pageframes.items():
            req([frames[f]['click'] for f in seq]==list(range(pages[i]['clicks']+1)),'FRAME_CLICK_ORDER',i)
        for k,c in chapters.items():
            req(set(c['entry_claims'])<=set().union(*(set(frames[f]['claims']) for f in pageframes[c['entry']])),'ENTRY_COVERAGE',k)
        hubs=index(p['hubs'],'hubs'); hubpages={h['page']:k for k,h in hubs.items()}; req(len(hubpages)==len(hubs),'HUB_DUPLICATE','hubs')
        for k,h in hubs.items():
            req(h['page'] in pages and pages[h['page']]['role']=='hub','HUB_PAGE',k); req(filled(h['mode_label']) and bool(h['anchors']),'HUB_MODE',k)
            req(h['zoom'] in ('slide','section','summary','link'),'HUB_MODE',k)
            req(bool(h.get('visible_cues')) and all(filled(x) for x in h['visible_cues']),'HUB_CUES',k)
            refs([a['chapter'] for a in h['anchors']],chapters,'HUB_ANCHOR',k)
            for a in h['anchors']: req(filled(a['coverage_label']),'HUB_CUES',k)
        for k,h in hubs.items():
            for l,g in hubs.items():
                if k!=l and h.get('family') and h['family']==g.get('family') and h['zoom']!=g['zoom']:
                    req([a['chapter'] for a in h['anchors']]==[a['chapter'] for a in g['anchors']],'HUB_ANCHORS',k)
                    req(h['mode_label']!=g['mode_label'] and [a['coverage_label'] for a in h['anchors']]!=[a['coverage_label'] for a in g['anchors']],'INDISTINGUISHABLE_HUBS',k)
        for k,e in edges.items():
            req(e['from'] in pages and e['to'] in pages and e['kind'] in ('link','slide_zoom','section_zoom','summary_zoom'),'NAV_EDGE',k); req(filled(e['label']),'NAV_LABEL',k)
            if e['kind']!='link':
                req(e['return_to']==e['from'],'NAV_RETURN',k); coverage=e['coverage']; refs(coverage,pages,'NAV_TARGET',k)
                req(bool(coverage) and coverage[0]==e['to'],'ZOOM_TARGET',k)
                if e['kind']=='slide_zoom': req(coverage==[e['to']],'ZOOM_COVERAGE',k)
                if e['kind']=='section_zoom': req(e['to'] in entries and coverage==chapters[entries[e['to']]]['pages'],'ZOOM_COVERAGE',k)
                for i in coverage: req(any(a['kind']=='link' and a['from']==i and a['to']==e['from'] for a in edges.values()),'EARLY_EXIT',i+'->'+e['from'])
            elif pages[e['to']]['role']=='optional' and pages[e['from']]['role']!='hub': req(pages[e['from']]['chapter']==pages[e['to']]['chapter'],'OPTIONAL_OUTSIDE_SECTION',k)
        for k,h in hubs.items():
            for a in h['anchors']:
                chapter=chapters[a['chapter']]
                target=a.get('slide_target',chapter['entry'])
                if 'slide_target' in a:
                    req(h['zoom']=='slide' and target in chapter['pages'],'HUB_SLIDE_TARGET',k)
                kind={'slide':'slide_zoom','section':'section_zoom','summary':'summary_zoom','link':'link'}[h['zoom']]
                req(any(e['from']==h['page'] and e['to']==target and e['kind']==kind for e in edges.values()),'HUB_NAVIGATION',k+':'+target)
        visited_all=set(); visit_ids=set(); complete=0
        for rid,r in routes.items():
            visits=r['visits']; req(bool(visits),'EMPTY_ROUTE',rid); req(r['kind'] in ('complete','followup','recovery'),'ROUTE_KIND',rid)
            c_req=refs(r['required_claims'],claims,'UNKNOWN_CLAIM',rid); e_req=refs(r['required_evidence'],ev,'UNKNOWN_EVIDENCE',rid)
            if r['kind']=='complete': complete+=1; c_req|=required; e_req|=required_ev
            have=set(known)|refs(r.get('initial_concepts',[]),concepts,'UNKNOWN_CONCEPT',rid); covered=set(); evidence=set(); closed=set(); open_questions=set(); first_claims=set(); last_claims=set(); stack=[]; total=0; visited=set(); predicted=set(); visited_segments=set()
            for j,v in enumerate(visits):
                where=f'{rid}:{v["id"]}'; req(filled(v['id']) and v['id'] not in visit_ids,'VISIT_ID',where); visit_ids.add(v['id'])
                i=v['page']; req(i in pages,'ROUTE_UNKNOWN_PAGE',where); req(filled(v['cue']) and filled(v['say']),'VISIT_CUE',where)
                if i in visited: req(filled(v.get('return_reason')),'REPLAY',where)
                visited.add(i); visited_all.add(i)
                req(finite(v['seconds']) and v['seconds']>0,'BAD_TIME',where); total+=v['seconds'] if finite(v['seconds']) else 0
                fs=v['frames']; refs(fs,frames,'ROUTE_FRAME',where); req(bool(fs) and (fs==pageframes[i][:len(fs)] or v.get('resume') is True and fs[0] in pageframes[i] and fs==pageframes[i][pageframes[i].index(fs[0]):pageframes[i].index(fs[0])+len(fs)]),'VISIT_FRAME_ORDER',where)
                if v.get('resume'): req(j>0 and i in {x['page'] for x in visits[:j]},'INVALID_RESUME',where)
                vclaims=set()
                for fid in fs:
                    f=frames[fid]; req(f['page']==i,'VISIT_FRAME_PAGE',where); seg=segments[f['segment']]
                    if seg.get('revises'): req(seg['revises'] in visited_segments,'REVISION_ORDER',where)
                    visited_segments.add(f['segment'])
                    for event in f['events']:
                        c=event['concept']
                        if event['action']=='define':have.add(c)
                        elif event['action']=='use':req(c in have,'EVENT_UNDEFINED',where+':'+c)
                    if f['phase']=='predict':predicted.add(f['segment'])
                    if f['phase']=='reveal':
                        # A reveal can serve a direct demonstration; a prediction-based segment must have presented its clues first.
                        if any(t['segment']==f['segment'] and t['phase']=='predict' for t in frames.values()):req(f['segment'] in predicted,'EARLY_REVEAL',where)
                        predicted.discard(f['segment'])
                    open_questions.update(f.get('opens',[]))
                    for q in f.get('resolves',[]):req(q in open_questions,'QUESTION_ORDER',where);open_questions.discard(q)
                    vclaims.update(f['claims']); evidence.update(f['evidence']); closed.update(f.get('closes_threads',[]))
                if j==0:first_claims=vclaims.copy()
                last_claims=vclaims.copy();covered.update(vclaims)
                # Entry has to be self-sufficient on actual entry visit, not on unplayed clicks.
                if i in entries: req(set(chapters[entries[i]]['entry_claims'])<=vclaims,'ENTRY_VISIT_COVERAGE',where)
                action=v['action']; dest=v.get('target'); nxt=visits[j+1]['page'] if j+1<len(visits) else None; req(dest==nxt,'VISIT_TARGET',where)
                if stack: req(i==stack[-1][1][stack[-1][2]],'STACK_POSITION',where)
                if action in ('zoom','link','abort'):
                    e=edges.get(v.get('edge')); req(e is not None and e['from']==i and e['to']==dest,'NAV_EDGE_USE',where)
                    if e:
                        if action=='zoom':
                            req(e['kind']!='link','NAV_KIND',where); stack.append((i,e['coverage'],0)) if e['kind']!='link' else None
                        elif action=='abort':
                            req(e['kind']=='link' and bool(stack) and dest==stack[-1][0],'ABORT_TARGET',where)
                            if stack:stack.pop()
                        else: req(e['kind']=='link' and not stack,'LINK_ROUTE',where)
                elif action=='next':
                    if stack:
                        h,seq,n=stack[-1];req(n+1<len(seq) and seq[n+1]==dest,'SECTION_NEXT',where)
                        if n+1<len(seq):stack[-1]=(h,seq,n+1)
                    else:req(order.index(i)+1<len(order) and order[order.index(i)+1]==dest,'NAV_NEXT',where)
                elif action=='return':
                    req(bool(stack),'NAV_RETURN',where)
                    if stack:
                        h,seq,n=stack.pop();req(n==len(seq)-1 and dest==h,'NAV_RETURN',where)
                elif action=='stop':req(j==len(visits)-1 and not stack,'NAV_STOP',where)
                else:fail('NAV_ACTION',where)
            req(bool(visits) and visits[-1]['action']=='stop' and not stack,'NAV_STOP',rid)
            req(c_req<=covered,'ROUTE_COVERAGE',rid); req(e_req<=evidence,'REQUIRED_EVIDENCE_MISSING',rid)
            if r['kind']=='complete':
                req(opening<=first_claims,'OPENING_COVERAGE',rid);req(closing<=last_claims,'CLOSING_COVERAGE',rid);req(threads<=closed and not open_questions and not predicted,'UNCLOSED_THREAD',rid)
                req(visits[-1]['page'] in pages and (pages[visits[-1]['page']]['role']=='close' or filled(r.get('end_reason'))),'END_REASON',rid)
            else:req(filled(r.get('purpose')),'FOLLOWUP_PURPOSE',rid)
            if r['kind']=='complete':req(refs(r.get('required_pages',[]),pages,'ROUTE_UNKNOWN_PAGE',rid)<=visited,'REQUIRED_PAGE_MISSING',rid)
            limit=r['limit_seconds']; reserve=r['reserve_seconds'];req(finite(limit) and finite(reserve) and limit>0 and reserve>0,'TIME_BUDGET',rid);req(total+reserve<=limit+1e-7,'TIME_OVER',rid);totals[rid]=total
        req(complete>0,'NO_COMPLETE_ROUTE','routes')
        for k,x in pages.items():
            if x['role']!='reference':req(k in visited_all,'UNREACHABLE_PAGE',k)
    except (TypeError,KeyError,IndexError,ValueError,AttributeError,OverflowError) as e:fail('INVALID_SCHEMA',e)
    return {'structural_status':'FAIL' if issues else 'PASS','route_seconds':totals,'issues':issues,'scope':'v5 declarations; no semantic, visual, human or runtime acceptance implied'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('plan',type=Path);a=ap.parse_args()
    try:r=validate(json.loads(a.plan.read_text(encoding='utf-8')))
    except (OSError,ValueError) as e:r={'structural_status':'FAIL','issues':[{'code':'READ','message':str(e)}]}
    print(json.dumps(r,indent=2,ensure_ascii=False));return int(r['structural_status']!='PASS')
if __name__=='__main__':raise SystemExit(main())
