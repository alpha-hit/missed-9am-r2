"""Missed the 9 AM Call? Best One-Line Excuse Wins - round 2 polish.

Round 1 entry ("Ready at 8:59, Wrong Waiting Room") ranked 851 of 3,044
(~55.6% judge win rate). Diagnosis: the wrong-link / wrong-room angle was
crowded (neighbours included presenting to oneself and last week's meeting
link), so round 2 needed a fresh mechanism, not a tweak of that line.

Gate (from the competition rules): the program writes one text to
/output/entry.txt, UTF-8, 1 to 120 characters. The judge weighs, in order:
one-line excuse for a missed 9 AM call that someone would actually send,
believable that morning, a fresh laugh landing inside the line, tight
wording, and avoiding alarm clock / traffic / oversleeping standards.

Three ORIGINAL variants drafted in-session:

A (CHOSEN - the toy oven):
   "Sorry - my toddler hid my phone in her toy oven at 8:57; it 'dinged'
   back at 9:14, baked and full of missed calls."
   Two working timestamps, one concrete household object nobody else is
   using, a sendable apology opening, and the twist lands last: the oven
   timer ding becomes the phone returning, baked, with the evidence on it.
   Believable in one breath, no alarm/traffic/oversleeping, no wrong link.

B (rejected - losing to coffee):
   "No excuse: I saw the 9:00 reminder at 8:52, told my coffee 'five more
   minutes,' and lost to it 9-0."
   Honest and tight, and the 9-0 score is a neat sting, but it confesses
   laziness rather than telling a morning story; against a vivid incident
   it reads as a shrug, and coffee-as-opponent is a well-worn gag.

C (rejected - the three dots):
   "At 8:59 I typed 'joining now!', then watched my own three dots until
   9:17, waiting for courage to load."
   Self-incriminating and modern, but the mechanism is muddled (typing
   dots are not a loading screen) and the laugh needs a beat of unpacking,
   which the tightness criterion punishes.

The chosen line is 114 characters, inside the 120-character gate. It is
written verbatim, with a trailing newline, to /output/entry.txt when that
directory exists, and to ./entry.txt beside this file otherwise (for
local testing). The program takes no input and uses no network.
"""

import os

ENTRY = (
    "Sorry \u2014 my toddler hid my phone in her toy oven at 8:57; "
    "it 'dinged' back at 9:14, baked and full of missed calls."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
