"""Author one short, linear route directly as Presentation Plan v5. Standard library only.

Use the full plan for non-linear navigation, multi-click states, multiple evidence scopes
on one slide or teaching sequences that introduce prerequisites. See examples/seats/author.py.
"""
import json
from pathlib import Path
from validate_plan import validate
from outcomes import cohort


class Briefing:
    def __init__(self, *, audience, intent, scope, takeaway, strategy, acceptance, limit, reserve):
        self.brief=dict(audience=audience,intent=intent,scope=scope,takeaway=takeaway,
                        strategy=strategy,acceptance=acceptance)
        self.limit=limit
        self.reserve=reserve
        self.slides=[]
        self.basis=None

    def set_cohort(self, **kwargs):
        """Bind a fixed-count minimum target to the existing v5 plan."""
        self.basis=cohort(**kwargs)
        return dict(self.basis)

    def add(self, key, *, title, question, source, kind, boundary, visual, token, test,
            say, cue, seconds, example_label='', shape=None, follows=(), slide_id=None):
        """Use a real shape name and a literal evidence token beyond the title."""
        if not token.strip() or token in title:
            raise ValueError('Choose an evidence token outside the title')
        if key in {s['key'] for s in self.slides}:
            raise ValueError('Duplicate slide ID')
        if kind=='illustration' and not example_label.strip():
            raise ValueError('An illustrative slide needs a visible example label')
        if not isinstance(seconds,(int,float)) or seconds<=0:
            raise ValueError('Enter planned speaking seconds')
        if any(k not in {s['key'] for s in self.slides} for k,_,_ in follows):
            raise ValueError('Each dependency must reference an earlier evidence ID')
        self.slides.append(dict(key=key,title=title,question=question,source=source,kind=kind,
                                boundary=boundary,visual=visual,token=token,test=test,say=say,cue=cue,
                                seconds=seconds,example_label=example_label,shape=shape or 'evidence-'+key,
                                follows=follows,slide_id=slide_id))

    def plan(self):
        if not self.slides:
            raise ValueError('Add at least one audience judgment')
        keys=[s['key'] for s in self.slides]
        contract=dict(required_claims=keys,required_evidence=['E-'+k for k in keys],
                      opening_claims=keys[:1],closing_claims=keys[-1:])
        route=dict(id='brief',kind='complete',limit_seconds=self.limit,reserve_seconds=self.reserve,
                   required_claims=[],required_evidence=[],required_pages=keys,visits=[])
        chapter=dict(id='main',pages=keys,entry=keys[0],entry_claims=keys[:1],question=self.brief['intent'])
        p=dict(version=5,brief=self.brief,concepts=[],known_concepts=[],contract=contract,claims=[],
               evidence=[],threads=['decision'],mechanism=dict(nodes=[],edges=[]),visual_vocabulary=[],
               instances=[],segments=[],chapters=[chapter],pages=[],frames=[],hubs=[],navigation=[],routes=[route])
        for i,s in enumerate(self.slides):
            k=s['key']
            last=i==len(keys)-1
            e='E-'+k
            f='frame-'+k
            obj='item-'+k
            title=s['title']
            p['claims'].append(dict(id=k,statement=title,boundary=s['boundary'],evidence=[e],parent=None))
            p['evidence'].append(dict(id=e,source=s['source'],kind=s['kind'],boundary=s['boundary'],scope=self.brief['scope']))
            p['mechanism']['nodes'].append(dict(id=k,type=s['kind'],definition=s['source'],evidence=e))
            for dep,condition,relation in s['follows']:
                p['mechanism']['edges'].append({'id':dep+'-to-'+k,'from':dep,'to':k,'type':'derivation',
                                                 'condition':condition,'meaning':relation,'evidence':e})
            p['visual_vocabulary'].append(dict(id=k,node=k,visual=s['visual'],meaning=s['question'],role='evidence'))
            p['instances'].append(dict(id=obj,semantic=k,page=k,shape=s['shape']))
            p['segments'].append(dict(id=k,thread='decision',question=s['question'],answer=title,test=s['test']))
            page=dict(id=k,chapter='main',role='close' if last else 'required',title=title,clicks=0,
                      visible_tokens=[title,s['token']],note_tokens=[s['say'][:12]])
            if s['slide_id'] is not None:
                page['slide_id']=s['slide_id']
            p['pages'].append(page)
            frame=dict(id=f,page=k,click=0,segment=k,phase='recap' if last else 'show',focus=s['cue'],
                       say=s['say'],delta=title,events=[],visible_instances=[obj],required_clues=[obj],
                       withheld_instances=[],bindings=[dict(instance=obj,semantic=k)],claims=[k],evidence=[e],
                       closes_threads=['decision'] if last else [])
            if s['example_label']:
                frame['example_label']=s['example_label']
            p['frames'].append(frame)
            route['visits'].append(dict(id='visit-'+k,page=k,frames=[f],seconds=s['seconds'],say=s['say'],
                                        cue=s['cue'],action='stop' if last else 'next',
                                        target=None if last else keys[i+1]))
        if self.basis is not None:
            p['cohort']=self.basis
        result=validate(p)
        if result['issues']:
            raise ValueError(json.dumps(result['issues'],ensure_ascii=False))
        return p

    def save(self,dest):
        p=self.plan()
        with Path(dest).open('x',encoding='utf8') as f:
            json.dump(p,f,ensure_ascii=False,indent=2)
            f.write('\n')
        return p
