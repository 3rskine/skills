"""Short authoring example in English. Save to a fresh JSON path."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from briefing import Briefing


def brief():
    b = Briefing(
        audience='Department event coordinator',
        intent='Should we add seats at the next event?',
        scope='One fictional event',
        takeaway='Keep 120 seats for now and compare waitlist interest with attendance.',
        strategy='Distinguish capacity, the roster and unmet demand.',
        acceptance='Explain how 30 waitlisted people could coexist with 18 empty seats.',
        limit=60, reserve=5,
    )
    b.add(
        'empty',
        title='150 signed up. 18 seats were empty.',
        question='Did we run out of seats?',
        source='Of 150 registrants, 120 received an offer and 30 joined the waiting list. On the day, 102 people attended a 120-seat event.',
        kind='illustration',
        example_label='Simulation',
        boundary='One event cannot predict demand for the next.',
        visual='One mark per seat. 102 solid circles and 18 open squares.',
        token='85%',
        test='What is the denominator of seat use?',
        say='We had 150 signups, 30 more than the room could hold. But only 102 people attended, leaving 18 empty seats. I recommend keeping 120 seats for the next event.',
        cue='Point to the outlined squares. These are actual empty seats.',
        seconds=17,
    )
    b.add(
        'list',
        title='Roster estimate 117. Actual turnout 102.',
        question='How did cancellations and replacements change the list?',
        source='From 120 initial names, remove 18 cancellations and add 15 replacements from the waiting list. If nothing else changed, 117 names remained, 15 more than attended.',
        kind='illustration',
        example_label='Simulation',
        boundary='The gap cannot identify who stayed away or why.',
        visual='Show roster changes in sequence and attendance separately.',
        token='−18',
        test='Are the two groups of 15 necessarily the same people?',
        say='We started with 120 names. Eighteen people cancelled and 15 moved up from the waiting list. Assuming no other changes, that leaves 117 names, 15 more than attended. Without individual records, we cannot identify who stayed home.',
        cue='Read the equation. Separate the roster estimate from observed attendance.',
        seconds=22,
        follows=[('empty', 'No other roster changes', 'Reconstruct the expected list, then compare it with attendance.')],
    )
    b.add(
        'next',
        title='Keep 120 seats and test confirmations',
        question='When should we reconsider capacity?',
        source='Ask confirmed and waitlisted people about attendance before the event. Compare their responses with attendance. Cost extra capacity only if demand still exceeds supply.',
        kind='design',
        example_label='Simulation',
        boundary='This is an untested proposal.',
        visual='Two actions before and after the event, with the expansion criterion below.',
        token='waitlist interest',
        test='What else matters if all seats are filled?',
        say='Ask both groups to confirm before the event. Offer released places in order. Afterwards compare attendance with unmet demand. Consider a larger room only if every seat was taken and willing people still had no place.',
        cue='Pause at the expansion rule and ask the coordinator to confirm it.',
        seconds=16,
    )
    return b


if __name__ == '__main__':
    import argparse
    cli = argparse.ArgumentParser()
    cli.add_argument('output',type=Path)
    brief().save(cli.parse_args().output)
