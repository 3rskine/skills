"""English adaptation of the original alternative layouts. For comparison only."""
import argparse
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from pptx import Presentation

ROOT=Path(__file__).resolve().parents[1]
series='Event capacity  /  Simulation'
source='Source   Fictional event brief'
TEXT={
    'coast':[['Readings from three tide gauges','Tide gauges    /    Simulation','Timeliness',
        'One batch of 360 readings, deduplicated by site and sequence.','Received','360 before cutoff',
        'On time','300 within 120 seconds','Target','At least 324 on time']],
    'seats':[
        [series,'Keep 120 seats and improve the waitlist','Try the existing capacity before adding seats.',source,
         'registrations','attended out of 120 seats  ·  85%','30 more people signed up than we could seat. Yet 18 seats were empty.\nCheck whether replacements actually attend.'],
        [series,'Turnout after 15 replacements','Roster changes and attendance, in people',source,
         'Original offers','Cancellations','Replacements','Estimated list','102 attended','Gap of 15',
         '117 assumes no other changes. We have no evidence of why people stayed away.'],
        [series,'Test attendance confirmation first','Agree on a process and a trigger for change.',source,
         'Before','Set a response deadline. Offer free seats in order.','After',
         'Track confirmations, replacements and turnout. Review costs if demand exceeds 120 seats.',
         'Decision   Keep 120 seats and test confirmations?']
    ]
}
NOTES={
    'coast':['This alternative gives equal weight to receipt, timeliness and target. The data are fictional.'],
    'seats':['Keep the current room. There were 150 signups but only 102 arrivals. Check the waitlist process before expanding.',
             'The estimated list contains 117 names. Attendance was 15 lower. There is no record explaining the difference.',
             'Test confirmations before expanding. Compare turnout with demand and review capacity costs if needed.']
}

def draft(case,output):
    if output.exists() or output.suffix.lower()!='.pptx':
        raise ValueError('Choose a fresh .pptx filename')
    folder=ROOT/'examples'/case
    with TemporaryDirectory() as tmp:
        original=Path(tmp)/'alternative.pptx'
        args=[folder/'build.py',original,'--alternate-opening'] if case=='coast' else [folder/'first.py',original]
        subprocess.run([sys.executable,*args],check=True)
        deck=Presentation(original)
    deck.core_properties.title='Design comparison   /   '+case
    for i,slide in enumerate(deck.slides):
        labels=[s for s in slide.shapes if s.has_text_frame and re.search('[一-鿿]',s.text)]
        if len(labels)!=len(TEXT[case][i]):
            raise ValueError('Update the English alternative to match the changed draft.')
        for obj,en in zip(labels,TEXT[case][i]):
            paragraphs=obj.text_frame.paragraphs
            lines=en.splitlines()
            if len(lines)!=len(paragraphs):
                raise ValueError('Unexpected paragraph count')
            for line,p in zip(lines,paragraphs):
                if len(p.runs)!=1:
                    raise ValueError('Confirm the original styles before translation')
                p.runs[0].text=line
                p.runs[0].font.name='Arial'
                p.runs[0]._r.get_or_add_rPr().set('lang','en-US')
        slide.notes_slide.notes_text_frame.text=NOTES[case][i]
    deck.save(output)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('case',choices=('coast','seats'))
    cli.add_argument('output',type=Path)
    args=cli.parse_args()
    draft(args.case,args.output)
