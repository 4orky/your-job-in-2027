import hashlib, os, sys
LINES = [("By 2027 the junior lawyer's job will be reading the 400-page contract AI cut to three bullets, then billing the client for all 400 pages.", 5, 5, 5, 5, 5),
    ("By 2027 the copywriter will spend her day telling the box 'make it punchier' about the ad it already wrote.", 5, 5, 4, 5, 4),
    ("By 2027 the designer will type 'warmer, but less warm' at a logo the robot drew and the client already approved.", 5, 5, 4, 4, 4),
    ("By 2027 the call-centre agent will apologise to customers the chatbot already upset, then read them the script the chatbot already tried.", 5, 5, 4, 4, 4),
    ("By 2027 the programmer will review code AI wrote at 2 a.m. and nod like he knows why it works.", 5, 4, 4, 5, 4),
    ("By 2027 the truck will drive itself to Ohio while the driver stays on payroll to wave at the weigh station.", 5, 4, 4, 5, 4),
    ("By 2027 the recruiter will bin AI-written CVs that AI already ranked, then ask candidates to sound more human.", 5, 4, 4, 4, 5),
    ("By 2027 the translator will fix the one word AI got wrong in the contract, then take the blame for the rest.", 5, 4, 4, 4, 5),
    ("By 2027 the radiologist will initial the AI's report and hope nobody asks why he paused on that shadow.", 5, 4, 4, 4, 4),
    ("By 2027 your accountant will bill $300 an hour to approve the return AI filed while he looked for the receipt.", 5, 4, 4, 4, 4),
    ("By 2027 the pilot will sit in the cockpit so passengers feel calmer, holding a yoke that has not moved since takeoff.", 5, 4, 4, 4, 4),
    ("By 2027 the pharmacist will initial the label AI printed, then explain why the robot misspelled your name.", 5, 4, 3, 5, 4),
    ("By 2027 the teacher will mark essays AI wrote for students AI also marked, then email parents about the robot's handwriting.", 5, 4, 4, 3, 4),
    ("By 2027 your dentist will let AI read the X-ray, then charge you for five minutes of agreeing with the robot.", 4, 3, 4, 5, 4)]
def tally(row):
    return sum(weight * mark for weight, mark in zip((5, 4, 3, 2, 1), row[1:]))
def ranked(entries):
    return sorted(((tally(row), row[0]) for row in entries), key=lambda pair: -pair[0])
def select(entries):
    table = ranked(entries)
    if table[0][0] == table[1][0]:
        raise SystemExit("self-check failed: no outright winner")
    return table[0][1]
def holds(text):
    return "2027" in text and 1 <= len(text) <= 140 and text == text.strip() and "\n" not in text and "\r" not in text
def run():
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        for total, text in ranked(LINES):
            print(f"{total:3d}  {text}")
        return
    best = select(LINES)
    if not holds(best):
        raise SystemExit("self-check failed: best line fails the one-liner gate")
    if not os.path.isdir("/output"):
        os.makedirs("/output")
    blob = best.encode("utf-8")
    with open("/output/entry.txt", "wb") as handle:
        handle.write(blob)
    with open("/output/entry.txt", "rb") as handle:
        if handle.read() != blob:
            raise SystemExit("self-check failed: file differs from best line")
    sys.stderr.write(f"sha256: {hashlib.sha256(blob).hexdigest()}\n")
    sys.stdout.write(best + "\n")
raise SystemExit(run())
