"""Render a human-readable presenter playbook from the canonical v5 plan."""
import argparse,json
from pathlib import Path

def render(p):
    lines=['# Presenter playbook','',p['brief']['takeaway'],'','Planned timings include speaking, pauses and navigation. Not a measured human rehearsal. Native playback is unverified unless separately documented.','', '| Route | Physical slide visits | Planned / limit | Reserve |','|---|---|---:|---:|']
    for r in p['routes']:
        total=sum(v['seconds'] for v in r['visits']);lines.append(f"| {r['id']} | {' → '.join(v['page'] for v in r['visits'])} | {total:g}s / {r['limit_seconds']}s | {r['reserve_seconds']}s |")
    lines+=['','## Physical inventory','','| Page | Actual OOXML ID | Title |','|---|---:|---|']
    for page in p['pages']:lines.append(f"| {page['id']} | {page.get('slide_id','TBD')} | {page['title'].replace('|','/')} |")
    for r in p['routes']:
        lines+=['',f"## {r['id']}",'','| Visit | Slide | Spoken increment | Operation | Seconds |','|---|---|---|---|---:|']
        for v in r['visits']:
            clean=lambda s:s.replace('|','/').replace('\n',' ')
            lines.append(f"| {v['id']} | {v['page']} | {clean(v['say'])} | {clean(v['cue'])}; {v['action']} {v.get('target') or ''} | {v['seconds']} |")
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('plan',type=Path);args=a.parse_args();print(render(json.loads(args.plan.read_text(encoding='utf-8'))),end='')
