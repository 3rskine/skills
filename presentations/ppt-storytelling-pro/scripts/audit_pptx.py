"""Read-only PPTX triage. Python 3.10+. No network, execution or file extraction."""
import argparse
from collections import defaultdict
from outcomes import crossings
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

def local(s):
    return s.rsplit('}', 1)[-1]

def children(x, name):
    return x.findall('.//{*}'+name)

def text(x):
    return ''.join(e.text or '' for e in children(x, 't')).strip()

def evidence_shapes(slide, title):
    # Names can match even if a heading or a hidden shape was renamed as evidence.
    inventory = defaultdict(list)
    def walk(parent, hidden=False):
        for obj in parent:
            tag = local(obj.tag)
            if tag not in ('sp','pic','grpSp','graphicFrame','cxnSp'):
                continue
            nv = obj.find('./*/{*}cNvPr')
            if nv is None:
                continue
            invisible = hidden or nv.get('hidden') in ('true','1')
            title_box = any(part.get('type') in ('title','ctrTitle') for part in obj.findall('./*/{*}nvPr/{*}ph'))
            exact_title = re.sub(r'\s+', '', text(obj)) == re.sub(r'\s+', '', title)
            heading = tag=='sp' and (title_box or exact_title)
            inventory[nv.get('name')].append((heading,invisible))
            if tag=='grpSp':
                walk(obj,invisible)
    tree = slide.find('./{*}cSld/{*}spTree')
    if tree is not None:
        walk(tree)
    return inventory

def xml(z, name):
    if z.getinfo(name).file_size > 32 * 1024**2:
        raise ValueError('XML too large: '+name)
    raw = z.read(name)
    if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
        raise ValueError('DTD not supported')
    return ET.fromstring(raw)

def relations(z, part):
    folder, base = posixpath.split(part)
    path = posixpath.join(folder, '_rels', base+'.rels')
    if path not in z.namelist():
        return {}
    return {r.get('Id'): (None if r.get('TargetMode') == 'External' else
            posixpath.normpath(posixpath.join(folder, unquote(r.attrib['Target'].split('#')[0]))).lstrip('/'))
            for r in xml(z, path)}

def notes_for(z, rel):
    parts = [p for p in rel.values() if p and p.startswith('ppt/notesSlides/') and p in z.namelist()]
    if not parts:
        return ''
    arr = []
    for sp in children(xml(z, parts[0]), 'sp'):
        ph = sp.find('.//{*}ph')
        if ph is None or ph.get('type') == 'body':
            arr.append(text(sp))
    return '\n'.join(arr).strip()


def footer_numbers(slide, slide_height, steps):
    """Only accept named footers at the bottom. A body fraction is not pagination."""
    found=[]
    if slide_height<=0:
        return found
    for sp in slide.findall('./{*}cSld/{*}spTree/{*}sp'):
        props=sp.find('./{*}nvSpPr/{*}cNvPr')
        if props is None or props.get('hidden') in ('true','1'):
            continue
        pos=sp.find('./{*}spPr/{*}xfrm/{*}off')
        if pos is None:
            continue
        y=int(pos.get('y','0'))
        if not .85*slide_height<=y<slide_height:
            continue
        label=text(sp)
        match=re.fullmatch(r'(.{1,70}?)\s+([0-9]{1,4})\s*[/／]\s*([0-9]{1,4})',label)
        if not match:
            continue
        key=' '.join(match[1].split())
        if key in (steps or {}) or not any(c.isalpha() for c in key):
            continue
        found.append((key,[int(match[2]),int(match[3])]))
    return found


def stable_footers(slides, height, steps):
    """A repeated footer must cover all pages and advance in deck order."""
    rows=[footer_numbers(s,height,steps) for s in slides]
    if len(rows)<2 or any(len(r)!=1 for r in rows) or len({r[0][0] for r in rows})!=1:
        return {}
    return {i:r[0][1] for i,r in enumerate(rows,1)}

def inspect_deck(path, physical=False, steps=None, plan=None):
    issues, pages, all_zoom, actual_links = [], [], [], {}
    def flag(code, p, detail, level='error'):
        issues.append(dict(code=code, page=p, detail=detail, level=level))
    signatures, steps_found = defaultdict(list), defaultdict(list)
    with ZipFile(path) as z:
        names = set(z.namelist())
        if len(names) != len(z.namelist()):
            raise ValueError('Duplicate ZIP member')
        part = 'ppt/presentation.xml'
        pres, links = xml(z, part), relations(z, part)
        order = [(s.attrib['id'], links[next(v for k,v in s.attrib.items() if k.endswith('}id'))])
                 for s in pres.find('{*}sldIdLst')]
        if not order:
            raise ValueError('No slides')
        numbers = {sid: i for i,(sid,_) in enumerate(order,1)}
        if len(numbers)!=len(order) or len(set(p for _,p in order))!=len(order):
            flag('DUPLICATE_SLIDE',0,'Slide IDs or targets repeat')
        sz=pres.find('{*}sldSz')
        footer=stable_footers([xml(z,f) for _,f in order],int(sz.get('cy','0')),steps) if physical and sz is not None else {}
        sections = {}
        for s in children(pres,'section'):
            ids = [numbers.get(e.get('id')) for e in children(s,'sldId')]
            if None in ids or (ids and ids != list(range(ids[0],ids[0]+len(ids)))):
                flag('SECTION_ORDER',0,s.get('name'))
            sections[s.get('id')] = {'label':s.get('name'),'pages':ids}
        if sections and sorted(n for sec in sections.values() for n in sec['pages'] if n) != list(range(1,len(order)+1)):
            flag('SECTION_COVERAGE',0,'Check slides without exactly one section','review')
        if plan is not None and len(plan['pages'])!=len(order):
            flag('PLAN_LENGTH',0,len(plan['pages']))
        for i,(sid,f) in enumerate(order,1):
            slide, rel = xml(z,f), relations(z,f)
            for rid,target in rel.items():
                if target and target not in names:
                    flag('MISSING_PART',i,[rid,target])
            for node in slide.iter():
                for key,val in node.attrib.items():
                    if '/relationships}' in key and val and val not in rel:
                        flag('UNBOUND_REL',i,val)
            actual_links[i] = {target for node in children(slide,'hlinkClick') for rid in [next((v for k,v in node.attrib.items() if k.endswith('}id')),None)] for target in [rel.get(rid)] if target}
            for hit in crossings(slide):
                flag('TARGET_INSIDE_STACK',i,hit,'review')
            notes = notes_for(z,rel)
            if not notes:
                flag('NO_NOTES',i,'No local body text','review')
            else:
                signatures[re.sub(r'\s+', '',notes)].append(i)
            t = re.search(r'(\d+(?:\.\d+)?)\s*(?:s\b|seconds?\b|秒)',notes[:48])
            seconds = float(t[1]) if t else None
            shapes = children(slide,'sp')
            labels = [text(sp) for sp in shapes]
            nums = []
            for label in labels:
                match = re.fullmatch(r'(\d+)\s*[/／]\s*(\d+)',label)
                if match:
                    nums.append([int(match[1]),int(match[2])])
                step = re.match(r'^(.{1,32}?)\s+(\d+)\s*[/／]\s*(\d+)(?:\s|[·•｜|]|$)',label)
                if step:
                    key = step[1].strip()
                    steps_found[key].append([i,int(step[2]),int(step[3])])
                    if steps and key in steps and (int(step[3])!=steps[key] or not 1<=int(step[2])<=steps[key]):
                        flag('STEP_NUMBER',i,label)
            if physical:
                if i in footer:
                    nums.append(footer[i])
                if not nums:
                    flag('MISSING_NUMBER',i,'Expected literal physical n/N')
                elif len(nums)>1:
                    flag('AMBIGUOUS_NUMBER',i,nums,'review')
                elif nums[0]!=[i,len(order)]:
                    flag('PHYSICAL_NUMBER',i,nums)
            shape_ids = {x.get('id') for x in children(slide,'cNvPr')}
            for x in children(slide,'spTgt'):
                if x.get('spid') not in shape_ids:
                    flag('ANIMATION_TARGET',i,x.get('spid'))
            clicks = sum(x.get('nodeType')=='clickEffect' for x in children(slide,'cTn'))
            zooms = []
            for x in slide.iter():
                tag = local(x.tag)
                if tag not in ('sectionZmObj','sldZmObj'):
                    continue
                kind = 'section' if tag=='sectionZmObj' else 'slide'
                dest = (sections.get(x.get('sectionId'),{}).get('pages',[]) if kind=='section'
                        else [numbers.get(x.get('sldId'))])
                pr = x.find('.//{*}zmPr')
                ret = pr.get('returnToParent') if pr is not None else None
                zooms.append({'from':i,'kind':kind,'to':dest,'return_attr':ret})
                if not dest or None in dest:
                    flag('ZOOM_TARGET',i,x.attrib)
                elif kind=='slide' and dest[0]==i+1 and ret not in ('false','0'):
                    flag('RETURN_THEN_NEXT',i,'Verify replay of page '+str(i+1),'review')
            all_zoom.extend(zooms)
            if plan is not None and i<=len(plan['pages']):
                expected = plan['pages'][i-1]
                content = '\n'.join(labels)
                for token in expected.get('visible_tokens',[expected['title']]):
                    if token not in content:
                        flag('SLIDE_TEXT',i,token)
                if expected.get('example_label') and expected['example_label'] not in content:
                    flag('MISSING_EXAMPLE_LABEL',i,expected['example_label'])
                for token in expected.get('note_tokens',[]):
                    if token not in notes:
                        flag('NOTE_TEXT',i,token)
                if plan.get('version')!=5:
                    flag('PLAN_VERSION',i,'Only canonical v5 is supported')
                if 'slide_id' in expected and str(expected['slide_id'])!=sid:
                    flag('SLIDE_ID',i,expected['slide_id'])
                compact=lambda v: re.sub(r'\s+','',v)
                shape_names={x.get('name') for x in children(slide,'cNvPr')}
                instances={x['id']:x for x in plan.get('instances',[])}
                evidence_ids={v['id'] for v in plan.get('visual_vocabulary',[]) if v.get('role')=='evidence'}
                objects=evidence_shapes(slide,expected['title'])
                for frame in plan.get('frames',[]):
                    if frame['page']!=expected['id']:continue
                    if plan.get('check_script',True) and compact(frame['say']) not in compact(notes):
                        flag('SCRIPT_DRIFT',i,frame['id'])
                    if frame.get('example_label') and frame['example_label'] not in content:
                        flag('MISSING_EXAMPLE_LABEL',i,frame['example_label'])
                    for k in frame['visible_instances']:
                        if instances[k]['shape'] not in shape_names or instances[k].get('absent'):
                            flag('MISSING_VISIBLE_OBJECT',i,k)
                        elif instances[k]['semantic'] in evidence_ids:
                            named=objects.get(instances[k]['shape'],[])
                            if len(named)!=1:
                                flag('AMBIGUOUS_EVIDENCE_BINDING',i,k,'review')
                            elif named[0][0]:
                                flag('EVIDENCE_IS_TITLE',i,k)
                            elif named[0][1]:
                                flag('HIDDEN_EVIDENCE',i,k)
                    if frame['phase']=='predict':
                        # This does not infer temporal visibility of animated text.
                        speech=' '.join(v['say'] for r in plan['routes'] for v in r['visits'] if frame['id'] in v['frames'] and len(v['frames'])==1)
                        for token in frame.get('withheld_text',[]):
                            if token.casefold() in (frame['say']+' '+speech).casefold() or expected['clicks']==0 and token.casefold() in (content+' '+notes).casefold():
                                flag('ANSWER_TEXT',i,token)
                if 'clicks' in expected and clicks!=expected['clicks']:
                    flag('CLICK_COUNT',i,[expected['clicks'],clicks])
            pages.append(dict(page=i,slide_id=sid,part=f,hidden=slide.get('show') in ('0','false'),
                numbers=nums,notes=bool(notes),seconds_hint=seconds,click_groups=clicks,
                text_shapes=sum(bool(x) for x in labels),pictures=len(children(slide,'pic')),
                xml_hash=sha256(z.read(f)).hexdigest(),notes_hash=sha256(notes.encode()).hexdigest()))
        if plan is not None and plan.get('version')==5 and len(plan['pages'])==len(order):
            byid={p['id']:j for j,p in enumerate(plan['pages'],1)}
            for edge in plan['navigation']:
                src=byid[edge['from']]; dst=byid[edge['to']]
                if edge['kind']=='link':
                    if order[dst-1][1] not in actual_links[src]:flag('MISSING_LINK',src,edge['id'])
                elif edge['kind'] in ('slide_zoom','section_zoom'):
                    kind=edge['kind'].split('_')[0]; targets=[byid[x] for x in edge['coverage']]
                    if not any(z['from']==src and z['kind']==kind and z['to']==targets and z['return_attr'] in ('1','true') for z in all_zoom):flag('NATIVE_ZOOM_MISMATCH',src,edge['id'])
                else:flag('SUMMARY_RUNTIME_REVIEW',src,'Confirm actual Summary Zoom object and behavior manually','review')
            for h in plan['hubs']:
                src=byid[h['page']];part=order[src-1][1];content=text(xml(z,part))
                # Explicit literals from the artifact, rather than inferred scope from a mode name.
                for cue in h.get('visible_cues',[]):
                    if cue not in content:flag('HUB_CUE_MISSING',src,cue)
    for k in (steps or {}):
        if k not in steps_found:
            flag('NO_STEP_LABEL',0,k,'review')
    for ids in signatures.values():
        if len(ids)>1:
            flag('SAME_NOTES',ids,'Compare the actual spoken increment','review')
    return dict(physical_count=len(order),pages=pages,sections=list(sections.values()),
        step_labels=dict(steps_found),zooms=all_zoom,issues=issues,
        clicks=sum(x['click_groups'] for x in pages),notes_count=sum(x['notes'] for x in pages),
        seconds_hint_sum=sum(x['seconds_hint'] or 0 for x in pages),
        limitations='OOXML only. Text may be covered or in fallback branches. No visual, meaning, timing, native playback or human test.')

def compare(before, after, report):
    old = {p['slide_id']:p for p in inspect_deck(before)['pages']}
    unchanged, changed = [], []
    for p in report['pages']:
        prev = old.get(p['slide_id'])
        if prev and prev['xml_hash']!=p['xml_hash']:
            changed.append(p['page'])
            if p['notes_hash']==prev['notes_hash'] and p['notes']:
                unchanged.append(p['page'])
    with ZipFile(before) as a, ZipFile(after) as b:
        common = set(a.namelist()) & set(b.namelist())
        parts = sorted((set(a.namelist()) ^ set(b.namelist())) |
                       {n for n in common if a.read(n)!=b.read(n)})
    return dict(parts_changed=parts,changed_pages_by_id=changed,changed_xml_same_notes=unchanged,
                warning='Only compare related versions. XML changes include formatting and counters.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pptx',type=Path)
    parser.add_argument('--physical',action='store_true',help='Require literal n/N on ALL physical pages')
    parser.add_argument('--steps',default='{}',help='JSON object e.g. {"Model":4}')
    parser.add_argument('--before',type=Path)
    parser.add_argument('--plan',type=Path)
    parser.add_argument('--compact',action='store_true')
    args=parser.parse_args()
    try:
        steps=json.loads(args.steps)
        if not isinstance(steps,dict) or any(type(v)!=int or v<=0 for v in steps.values()):
            raise ValueError('steps requires a map of positive totals')
        p=json.loads(args.plan.read_text(encoding='utf-8')) if args.plan else None
        r=inspect_deck(args.pptx,args.physical,steps,p)
        if args.before:
            r['comparison']=compare(args.before,args.pptx,r)
        r['zoom_count']=len(r['zooms'])
        if args.compact:
            for key in ('pages','zooms','step_labels'):
                del r[key]
        r['scan']='FAIL' if any(x['level']=='error' for x in r['issues']) else ('REVIEW' if r['issues'] else 'CLEAN')
    except (OSError,BadZipFile,ValueError,ET.ParseError,TypeError,KeyError,AttributeError,StopIteration,RuntimeError) as e:
        print(json.dumps({'scan':'ERROR','error':str(e)},ensure_ascii=False))
        return 2
    print(json.dumps(r,ensure_ascii=False,indent=None if args.compact else 2))
    return int(r['scan']=='FAIL')

if __name__=='__main__':
    raise SystemExit(main())
