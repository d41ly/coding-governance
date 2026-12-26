# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
"""score.py: the designs scored over the owner's recorded turns (PLAY-aStandingOrder-1).

Reads the classed turns beside it and prints, for each design, the turns and the idle hours a mechanism of the design
answers. An `after-landing` stop came once the build was on main, where both guards allow it, so nothing answers it. ANSWERS is the whole model: each entry pairs a class with the mechanism that answers it, and an entry with no
mechanism text ends the run with exit 1. Classes in NOT_A_STOP asked the owner for nothing. A `landing-and-red` stop
awaited the owner's word while a check stood red: a design that supplies the word answers half of it, so those turns are
printed apart. Hours include nights: they rank, they are no saving.
    python score.py [<turns.tsv>]
"""
import collections, datetime as D, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
NOT_A_STOP = {"owner-steering", "status-while-working", "nothing-asked"}
RUN, ATT = "run", "attended"
TICK = "the node tick restarts a stopped run from outside its session"
DOOR = {(ATT, "landing"): "the opened run holds the mandate to land",
        (ATT, "next-step"): "a run picks and goes on; the ask-guard refuses the question",
        (ATT, "design-question"): "a run records its pick with --park --pick",
        (ATT, "slow-suites"): "a run with no typed line lands and names the suite OWED"}
IN_PART = {(ATT, "landing-and-red"): "the opened run holds the mandate; the red still has to clear"}
ANSWERS = {  # design -> (opened-as, class) -> the mechanism
    "A switch on": {(RUN, "restart"): TICK},
    "B run at the door": DOOR,
    "C guard on the claim": {k: "the guard refuses the question" for k in list(DOOR)[1:3]},
    "D finish the chain": {},          # neither unit opens a run
    "E ask with a deadline": {},       # by hours, below: only a wait past the deadline
    "F1 door, first build": DOOR | {(RUN, "opening-refused"): "unit 1 admits a hook table equal to its render"},
}
ANSWERS["F2 then the driver"] = ANSWERS["F1 door, first build"] | {(RUN, "restart"): TICK, (ATT, "restart"): TICK}
HAS_DOOR = {"B run at the door", "F1 door, first build", "F2 then the driver"}
DEADLINE_MIN = 24 * 60


def print_designs(stops, weight, struck):
    """One line per design; `struck` is an attended class counted at `weight`, the test of a wrong hand classing."""
    held = [(h, m, c, weight if (h, c) == (ATT, struck) else 1) for h, m, c in stops]
    turns, total = sum(w for *_, w in held), sum(m * w for _, m, _, w in held)
    for name, answers in ANSWERS.items():
        if name.startswith("E"):
            hit = [(h, m - DEADLINE_MIN, c, w) for h, m, c, w in held if m > DEADLINE_MIN]
        else:
            hit = [r for r in held if (r[0], r[2]) in answers]
        n, mins = sum(r[3] for r in hit), sum(r[1] * r[3] for r in hit)
        line = f"  {name:22} {n:5.1f} of {turns:5.1f} stops {100 * n / turns:3.0f}%  {mins / 60:6.1f} h {100 * mins / total:3.0f}%"
        part = [r for r in held if (r[0], r[2]) in IN_PART] if name in HAS_DOOR else []
        print(line + (f"  · and in part {len(part)} stops, {sum(r[1] for r in part) / 60:.1f} h" if part and not struck else ""))


def main():
    if any(not why.strip() for entry in ANSWERS.values() for why in entry.values()):
        print("score: an answer names no mechanism")
        return 1
    here = pathlib.Path(__file__).resolve().parent
    path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else next(here.glob("*owner-turns.tsv"))
    rows = [ln.split("\t") for ln in path.read_text(encoding="utf-8").splitlines() if ln[:1] != "#"][1:]
    print("# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5\n# **Caused-by:** PLAY-aStandingOrder-1")
    clock = [(r[1], int(r[4]), r[5]) for r in rows]
    names = {r[2]: r[3] for r in rows}
    rows = [(r[3], int(r[4]), r[5]) for r in rows]
    print(f"{len(rows)} owner turns")
    by = collections.defaultdict(lambda: [0, 0])
    for how, mins, cls in rows:
        by[how, cls][0] += 1
        by[how, cls][1] += mins
    for (how, cls), (n, m) in sorted(by.items(), key=lambda kv: -kv[1][1]):
        print(f"  {how:9} {cls:22} {n:4} turns {m / 60:7.1f} h")
    stops = [r for r in rows if r[2] not in NOT_A_STOP]
    total = sum(r[1] for r in stops)
    print(f"stops: {len(stops)} turns, {total / 60:.1f} h summed over sessions that ran side by side")
    spans = sorted((D.datetime.fromisoformat(u) - D.timedelta(minutes=m), D.datetime.fromisoformat(u)) for u, m, c in clock
                   if c not in NOT_A_STOP)
    union, end = D.timedelta(), None
    for a, b in spans:
        a = max(a, end) if end else a
        union += max(b - a, D.timedelta())
        end = max(b, end) if end else b
    print(f"clock time with at least one session stopped: {union.total_seconds() / 3600:.1f} h of "
          f"{(spans[-1][1] - spans[0][0]).total_seconds() / 3600:.1f} h")
    for how in (RUN, ATT):
        k = sum(v == how for v in names.values())
        mine = [m for h, m, _ in stops if h == how]
        print(f"opened as {how}: {k} sessions · {len(mine)} stops · {len(mine) / k:.1f} stops a session · {sum(mine) / 60 / k:.1f} h a session")
    print_designs(stops, 1, None)
    for cls in ("landing", "next-step"):
        print(f"with half of the attended {cls} stops struck out:")
        print_designs(stops, 0.5, cls)
    return 0


sys.exit(main())
