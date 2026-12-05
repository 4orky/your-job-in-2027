"""Your-job-in-2027 entry for make.fun.

Fourteen hand-written one-line predictions/roasts compete, and the
best one is written to /output/entry.txt.

What the house judge rewards, in order of importance:
  1. a one-line prediction or roast about what AI does to a
     specific kind of work by 2027, not a general shrug
  2. the twist pinned to one real job, with a detail only someone
     who does that work would think of
  3. it hits in a single beat: funny, chilling or both, and clear
     on first read with no explanation
  4. the language is tight, with no padding, no setup and no
     second joke crowding the first
  5. its claim feels true to how that work is really done, so the
     roast has teeth and the forecast sounds earned

Every candidate is scored 0-5 on each of the five points, in the
judge's order. The weights are 5, 4, 3, 2, 1, and the highest
weighted total wins; the earliest candidate wins any exact tie, so
the result is fully deterministic.

Revision pass on the winner (junior lawyer): the first draft said
"the 400-page contract AI summarised in three bullets, then
billing the client for the full 400 pages". That draft is 149
characters, over the gate's 140, and "summarised in" is flabby.
The revised line says "the 400-page contract AI cut to three
bullets, then billing the client for all 400 pages": 137
characters, "cut to" is a sharper verb, and "all 400 pages" lands
the billable-hours joke harder than "the full 400 pages". Nothing
else changed.

Offline and self-contained: no network calls, no outside input, no
randomness. The program checks its own output the way the sealed
scorer does (UTF-8, 1-140 characters, a single line, not only
whitespace) before writing the file, then reads the file back and
refuses to report success unless the bytes on disk are exactly the
chosen entry."""

import argparse, hashlib, sys
from pathlib import Path

WEIGHTS = [5, 4, 3, 2, 1]
OK = 0
FAIL = 1

# Candidates, one per line: the line, then its five 0-5 ratings in
# the judge's order, separated by "|".
CANDIDATE_BLOCK = """\
By 2027 the junior lawyer's job will be reading the 400-page contract AI cut to three bullets, then billing the client for all 400 pages. | 5 5 5 5 5
By 2027 the copywriter's job will be typing 'make it punchier' into the box that already wrote the ad. | 5 5 4 5 5
By 2027 the designer will spend her day typing 'warmer, but not that warm' at a logo the client already approved from a robot. | 5 5 4 4 5
By 2027 the call-centre agent's job will be saying 'I understand your frustration' to customers the chatbot already frustrated. | 5 5 4 4 5
By 2027 the programmer's job will be reading code AI wrote at 2 a.m. and nodding like he understands why it works. | 5 4 4 5 5
By 2027 the truck will drive itself to Ohio while the driver stays on payroll just to wave at the weigh station. | 5 4 4 5 4
By 2027 the recruiter's job will be rejecting AI-written CVs that AI already ranked, then asking candidates to be more human. | 5 4 4 5 4
By 2027 the translator's job will be fixing the one word AI got wrong in the contract, then getting blamed for the rest. | 5 4 4 5 4
By 2027 the radiologist's job will be initialling the AI's report and hoping nobody asks why he paused on that shadow. | 5 4 4 4 5
By 2027 your accountant will charge $300 an hour to press approve on the return AI filed while he hunted for the receipt. | 5 4 4 4 4
By 2027 the pilot's job will be sitting in the cockpit so passengers feel better, holding a yoke that hasn't moved since takeoff. | 5 4 4 4 4
By 2027 the pharmacist's job will be initialling the label AI printed, then explaining to you why the robot misspelled your name. | 5 4 3 5 4
By 2027 the teacher's job will be grading essays AI wrote for students AI also graded, then emailing parents about the robot's handwriting. | 5 4 4 3 4
By 2027 your dentist will let AI read the X-ray, then charge you for the five minutes it spent agreeing with the robot. | 4 3 4 5 4"""


def parse(block):
    entries = []
    for raw in block.strip().splitlines():
        text, tail = raw.rsplit("|", 1)
        marks = [int(piece) for piece in tail.split()]
        entries.append((text.strip(), marks))
    return entries


def score(marks):
    points = 0
    for weight, mark in zip(WEIGHTS, marks):
        points += weight * mark
    return points


def choose(entries):
    best_index = 0
    best_points = -1
    for index, (text, marks) in enumerate(entries):
        points = score(marks)
        if points > best_points:
            best_points = points
            best_index = index
    return best_index, entries[best_index][0], best_points


def valid(text):
    if text != text.strip():
        return False
    if len(text) < 1 or len(text) > 140:
        return False
    return "\n" not in text and "\r" not in text


def run():
    parser = argparse.ArgumentParser(
        description="Pick the best your-job-in-2027 one-liner.")
    parser.add_argument(
        "--list", action="store_true",
        help="print every candidate with its weighted score and exit")
    args = parser.parse_args()

    entries = parse(CANDIDATE_BLOCK)
    if args.list:
        for text, marks in entries:
            print(f"{score(marks):3d}  {text}")
        return OK

    index, text, points = choose(entries)
    if not valid(text):
        print("self-check failed: entry is not a valid one-liner",
              file=sys.stderr)
        return FAIL

    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if path.read_text(encoding="utf-8") != text:
        print("self-check failed: written file differs from entry",
              file=sys.stderr)
        return FAIL
    digest = hashlib.sha256(bytes(text, "utf-8")).hexdigest()
    # Only the winning line goes to stdout; the audit trail goes to
    # stderr, keeping the printed output exactly the entry itself.
    sys.stderr.write(
        f"picked candidate {index + 1} of {len(entries)}, "
        f"weighted score {points}\n")
    sys.stderr.write(f"sha256: {digest}\n")
    sys.stdout.write(text + "\n")
    return OK


if __name__ == "__main__":
    raise SystemExit(run())
