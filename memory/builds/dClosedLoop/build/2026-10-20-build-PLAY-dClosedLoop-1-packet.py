# **Serves:** research PLAY-dClosedLoop-1
"""The packet instrument: one generated packet per chain build, the oriented handoff a session on any node reads
before it specs or builds that build (the execution plan's P0.3 and `[handoffs]`, built from the handoffs return's
probe, IR:197-283). A packet is rendered as `memory/builds/<slug>/prompts/` and `PACKET_NAME`, a local file `.gitignore`
names and no commit holds: each reader renders its own copy (TOOL-aUntrackedPacket-1). It carries `## The prompt` and
`## The brief`, so `tools/roles/handoff.py render --build <slug> --unit <id> --input prompt=<packet>` reads its
`brief:*`: Goal, Items, Acceptance, Gates and Non-goals, then one sub-head per field.

THE PINS live in one tracked file, `PINS`: one `- instrument:` line per instrument, then the record of each re-pin made
inside a live chain run, oldest first and only ever appended. `--repin` below is its only writer, and every packet's
Pins field is read from it.

Its twelve fields, derived and never typed:
  1  Pins: the baseline sha, `deviations.BASELINE` (P0.1 row 5) and never v2's `Baseline:` line, which
     `deviations.py` checks against it; the blobs at HEAD of v2 and of the as-built view; each instrument's pinned blob
     from `PINS` (`carries.py`, `deviations.py`, `asbuilt.py`, this file, the schedule script, the opening script and
     `bare-ids.py`, whose `read_roster` reads field 9's roster), with the last record of a re-pin to that blob; the
     HEAD it was rendered at; and the generator's version, this file's blob at HEAD.
  2  Items: each clause of the row, its id at its baseline hash, its hash now in the as-built view with the record
     behind any change, its tokens as `carries.py`'s token arm reads them (a clause that arm cannot see is flagged),
     and its text.
  3  Owned nodes, from `carries.py`'s `design()`.
  4  Parents: each one's state as the schedule script's `tree_state` reads HEAD, and each parent clause this build's
     clauses name, by a backticked name the two carry.
  5  Children: the chain builds whose Parents cell names this one.
  6  Gaps: each key of the row's Gaps cell, ranges expanded, with its severity, register line and text.
  7  Policy keys: the keys v2's `[policies]` gives this build, and the keys its clauses name that a later build (not
     an ancestor) owns.
  8  Later builds named: every mention of a non-ancestor chain build in a clause, verbatim, flagged when the clause
     matches the probe's stand-in pattern.
  9  Obligations: v2's `[owed]`, `[open]`, `[enforcement]` and `[policies]` lines naming the build; every unit of the
     opened README's `roster:units` pair as `bare-ids.py`'s `read_roster` reads it, `**Derived:**` ones included;
     for a build the schedule script's `EXTRA`
     names, its units beyond v2's row and the decision row they derive from (P0.8 row 1, written `missing:` until
     `memory/DECISIONS.md` holds it); and every open ask in dClosedLoop's `BACKLOG.md` naming a chain build, from the
     index generator's `--asks` (an absent file reads as none, never as an error). A unit or ask line opens with the
     word "id", since a list item led by an id defines it, and hygiene check 13 reds an id two build folders claim.
  10 Non-goals: what the build must not touch.
  11 Coverage: `carries.py --report <slug>`'s output.
  12 Reading order: the cold session's seven steps.

Usage (from the worktree root):
  python packet.py --write <slug>
      render the build's packet from the pins file and HEAD, and write the local copy
  python packet.py --check <slug>
      render it afresh, write the local copy, and grade what was rendered: the completeness arms (every clause id and
      hash of the row, every gap it owns, every parent, every `[owed]` line naming it, every roster unit, every open
      ask) and the pin arm, each pinned instrument's blob against `git rev-parse HEAD:<path>`
  python packet.py --repin <instrument> [--reason "<why>"]
      that instrument's pin set to its blob at HEAD in the pins file. Outside a chain run it moves with no compare.
      Inside one, `run_compare` first runs the instrument's graded commands (`derive_graded_commands`: its own outputs
      and those of every instrument that loads it) in a detached worktree of HEAD, on HEAD's version and then on the
      pinned one, and compares exit code, stdout, stderr and the bytes of each file written, a packet or the as-built
      view. The same output moves the pin and records it. An output that differs, or that nothing measured, moves
      nothing and exits 1 naming it; with --reason it moves, and the record holds the verdict, the outputs and the
      reason. It takes minutes, or half an hour and more for `carries.py`, `deviations.py` and `bare-ids.py`, which
      grade the plain run of `deviations.py`, so a caller runs it in the background. The commit is the caller's.
  python packet.py --fixture [--build <slug>] [--plant <case>] [--control no-pin-arm|repin]
      the checks over a packet rendered in memory from the tree (default dTrueNorth), every arm's population seeded
      where the tree holds none, damaged one way: clause, gap, parent, owed, roster or ask (that item dropped from
      the renderer's input while the arms read the sources whole); pin (carries.py's blob moved by a one-byte edit,
      the packet re-rendered over a new `[owed]` line keeping its pins; the controls drop the pin arm, or re-pin on
      write); run-live and run-landed (a chain build's `RUN.md` at a live and at a terminal phase, read by --repin's
      own reader of live runs); run-pushed, run-unpushed and run-dirty (a `RUN.md` at LANDING in a scratch clone of a
      scratch remote, its close commit pushed to the default branch, committed and never pushed, or pushed and then
      edited, read by that reader's real LANDED derivation); repin-same, repin-different and repin-unmeasured (the
      real `run_compare` over a scratch repository holding a stub instrument in two versions: one that prints the same,
      one that prints another word, and one whose versions both exit 2 with the same text)
A chain run is live while a chain build's `RUN.md` holds a phase that is not terminal. A LANDING
record counts as terminal when `scan_live_run` derives it LANDED as `unattended.sh --landed` does under an in-place
landing, which writes LANDED nowhere: committed as it stands, its close commit on the default branch the remote
advertises (PLAY-dClosedLoop-26).
`render_packet(slug)` returns the path and the text --write would write.
Exit 0 green, 1 on a finding or a refusal, 2 when there is nothing to check.

What it does not check: whether a spec builds what a clause means, which the carries join and the semantic lens
read; a source-reading defect the renderer and the arms share, since both read the same tree; an instrument edited
and not committed, since the pin arm reads HEAD; whether v2's `Baseline:` line agrees with the pin, which
`deviations.py` lists as a member and `asbuilt.py --check` reports; a hand edit of the pins file or of this file, which
the tracked diff shows its reviewer until a chain unit's merge-bar check (the execution plan's `[cannot]`); whether a
--reason is a good one, which that reviewer reads too; a change the graded commands neither print nor write, among them
what only an instrument's --fixture, --plant and --control modes print, what `deviations.py --report <slug>` prints or
writes with --write or --check, what `carries.py` prints without --exit, but for its --report, and what `open.py
--write` writes and stages past the renders and the owed rows graded here; and a compare weakened inside this file,
since the judge is the version at hand.
"""
import argparse
import concurrent.futures
import copy
import functools
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True

B = "memory/builds/dClosedLoop/build/"
SELF = B + "2026-10-20-build-PLAY-dClosedLoop-1-packet.py"
SERVES = "PLAY-dClosedLoop-1"     # the id a packet's Serves line lists, and so the id its file name claims
PACKET_NAME = f"2026-10-21-prompt-{SERVES}-packet.md"     # the one name `.gitignore` holds, under each prompts/
PINS = B + f"2026-12-23-build-{SERVES}-instrument-pins.md"
INSTRUMENTS = (B + "2026-10-19-build-PLAY-dClosedLoop-1-carries.py",
               B + "2026-10-19-build-PLAY-dClosedLoop-1-deviations.py",
               B + "2026-10-19-build-PLAY-dClosedLoop-1-asbuilt.py", SELF,
               B + "2026-10-20-build-PLAY-dClosedLoop-1-schedule.py", B + "2026-10-20-build-PLAY-dClosedLoop-1-open.py",
               B + "2026-10-20-build-PLAY-dClosedLoop-1-bare-ids.py")
GR = B + "2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md"
DECISIONS = "memory/DECISIONS.md"
# P0.8 row 1's id, fixed for Phase 0 (dispatch 236's brief): the decision an EXTRA unit derives from. Written
# `missing:` here so the build-index generator joins nothing; a packet prints it bare once DECISIONS.md holds the row.
EXTRA_DECISION = "missing:PLAY-dClosedLoop-2"
TERMINAL = ("LANDED", "ABORTED")      # the run-state phases UNATTENDED-PROTOCOL §3 calls terminal
SECTIONS = ("owed", "open", "enforcement", "policies")
ROW = re.compile(r"^\| (d[A-Z]\w+) \| ([^|]+) \| ([^|]+) \| (.+) \| ([^|]+) \|$")
STANDIN = r"stand(s|ing)?[- ]in|until {o}|before {o}|{o}'s [\w-]+ (lands|land)"     # the probe's pattern
PIN = re.compile(r"^- instrument: `([^`]+)` blob `([0-9a-f]{40,64})`$", re.M)
REPIN = re.compile(r"^- repinned inside a live chain run: `([^`]+)` blob `([0-9a-f]{40,64})` at `[0-9a-f]{40,64}` "
                   r"by (?:an owner at a console|the output compare), over .+$", re.M)
# One graded command's limit: twice the slowest of those that end, the plain run of `deviations.py`, which took 850 s
# alone on node a (MEASURED 2026-12-25). A run of `bare-ids.py` over the whole tree does not end inside it, so it reads
# as unmeasured.
COMPARE_SECONDS = 1800
COMPARE_WORKERS = 4        # graded commands at once
VIEW_COPY = "../as-built.md"       # the graded as-built view, beside the scratch tree a graded command runs in
# The head of each driver below, which loads the instrument its first argument names as `module`.
DRIVER_HEAD = """import functools, importlib.util, sys
spec = importlib.util.spec_from_file_location("module", sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
"""
# `open.py`'s renders whole, since its --check prints only the first line where an opened file differs from its render,
# then the rows only its --write adds to the owed backlog. They are added to the rendered backlog with a line the
# opening never wrote in place of its last row of each kind: `add_owed_rows` keeps every such line, adds nothing to a
# backlog that holds all the opening's rows, and refuses the committed one once an older opening row in it is edited.
OPENING_DRIVER = DRIVER_HEAD + """date = module.read_opening_date(module.derive_chain())
chain, files, contract = module.derive_opening(date)
later = dict(zip([rows[-1] for rows in module.render_owed_rows(chain, date)], ("- a later ask", "- a later SEV row")))
held = [later.get(line, line) for line in module.render_owed_backlog(chain, date).split("\\n")]
print(f"open: renders of the opening of {date}")
for path, text in files.items():
    print(path, text, sep="\\n")
print("owed backlog, its last rows added", module.add_owed_rows("\\n".join(held), chain, date), sep="\\n")
print("contract rows", *contract, sep="\\n")
"""
# `deviations.py` run plain under both policies, the slow read of the population made once. Its exit is the higher of
# the two, so a run that measured nothing, exit 2, is no answer. The decision rows it reads at `origin/main` are read at
# HEAD, which the compare's detached tree fixes, since a fetch by another session moves that ref between the two sides.
POPULATION_DRIVER = DRIVER_HEAD + """module.read_population = functools.lru_cache(module.read_population)
read_rows = module.read_decision_rows
module.read_decision_rows = lambda root, ref, conf: read_rows(root, "HEAD" if ref == "origin/main" else ref, conf)
codes = []
for argv in ([], ["--policy", "refuse"]):
    codes.append(module.main(argv))
    print("exit", codes[-1])
sys.exit(max(codes))
"""
DRIVERS = {"derive_opening": OPENING_DRIVER, "print_population": POPULATION_DRIVER}     # by the function each prints
PLANTS = ("clause", "gap", "parent", "owed", "roster", "ask", "pin", "run-live", "run-landed", "run-pushed",
          "run-unpushed", "run-dirty", "repin-same", "repin-different", "repin-unmeasured")
CONTROLS = ("no-pin-arm", "repin")
UTF8 = dict(os.environ, PYTHONIOENCODING="utf-8")


class Refusal(Exception):
    """A refusal: exit 1, nothing written."""


class Unmeasured(Exception):
    """Nothing to check: exit 2."""


def load_instrument(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


carries = load_instrument("carries", INSTRUMENTS[0])
asbuilt = load_instrument("asbuilt", INSTRUMENTS[2])
deviations = asbuilt.deviations     # the module asbuilt.py loads: BASELINE, the pin the view and the packet render from
bareids = deviations.bareids        # the module deviations.py loads: `read_roster`, the roster:units pair's one reader
schedule = load_instrument("schedule", INSTRUMENTS[4])
handoff = load_instrument("handoff", "tools/roles/handoff.py")             # the reader `render` takes brief:* with
genindex = load_instrument("gen_build_index", "tools/memory-tree/gen_build_index.py")   # the conf and roster id grammar
tree_lib = load_instrument("tree_lib", "tools/memory-tree/tree_lib.py")    # GIT_ENV_LEAKS, kept from a graded command
tree_kill = load_instrument("run_tree_kill", "tools/lib/run_tree_kill.py")
SCRATCH_ENV = {k: v for k, v in UTF8.items() if k not in tree_lib.GIT_ENV_LEAKS}     # git acts on its own folder alone


def run_git(*args):
    done = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise Refusal(f"git {' '.join(args)} failed: {done.stderr.strip()[:200]}")
    return done.stdout


def read_head_blob(path):
    done = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"HEAD:{path}"], capture_output=True, text=True,
                          encoding="utf-8")
    return done.stdout.strip() if done.returncode == 0 else None


def derive_blob(data):
    """The git blob id of some bytes, as `git hash-object` gives it."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def read_file(path):
    return Path(path).read_text(encoding="utf-8") if Path(path).is_file() else None


def read_chain(v2):
    """{build: {stage, parents, gaps}} from v2's `[chain]` rows, the parents and gaps cells as written."""
    body = v2.split("\n## [chain]", 1)[1].split("\n## ", 1)[0]
    rows = {}
    for ln in body.split("\n"):
        m = ROW.match(ln)
        if m:
            rows[m.group(1)] = {"stage": m.group(2).strip(), "gaps": m.group(5).strip(),
                                "parents": [p.strip() for p in m.group(3).split(",") if p.strip()]}
    return rows


def read_section_lines(v2, tag):
    """[(line number, line)] of v2's `## [<tag>]` section."""
    lines = v2.split("\n")
    start = next((i for i, ln in enumerate(lines) if ln.startswith(f"## [{tag}]")), None)
    out = []
    for i in range(start + 1 if start is not None else len(lines), len(lines)):
        if lines[i].startswith("## "):
            break
        out.append((i + 1, lines[i]))
    return out


def extract_gaps(cell):
    """(keys, unparsed parts) of a Gaps cell, `gap-x-04 to gap-x-10` expanded (the probe's rule)."""
    keys, bad = [], []
    for part in [p.strip() for p in cell.split(",") if p.strip()]:
        m = re.fullmatch(r"(gap-[a-z]+-)(\d+) to (gap-[a-z]+-)(\d+)", part)
        if m and m.group(1) == m.group(3):
            keys += [f"{m.group(1)}{n:0{len(m.group(2))}d}" for n in range(int(m.group(2)), int(m.group(4)) + 1)]
        elif re.fullmatch(r"gap-[a-z]+-\d+", part):
            keys.append(part)
        else:
            bad.append(part)
    return keys, bad


def read_register():
    """{key: (line number, severity, gap)} from the gap register's rows."""
    out = {}
    for n, ln in enumerate(Path(GR).read_text(encoding="utf-8").split("\n"), 1):
        m = re.match(r"^\| (gap-[a-z]+-\d+) \| [^|]* \| ([^|]*) \| ([^|]*) \|", ln)
        if m:
            out[m.group(1)] = (n, m.group(2).strip(), m.group(3).strip())
    return out


def read_policy_owners(v2):
    """{key: owner} from v2's `[policies]` table, in its order."""
    out = {}
    for _, ln in read_section_lines(v2, "policies"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if ln.startswith("| `") and len(cells) >= 5:
            out[cells[0].strip("`")] = cells[-1]
    return out


def derive_ancestors(slug, rows):
    seen, stack = set(), [p for p in rows[slug]["parents"] if p in rows]
    while stack:
        p = stack.pop()
        if p not in seen:
            seen.add(p)
            stack += [q for q in rows[p]["parents"] if q in rows]
    return seen


def read_roster(text, slug):
    """[(unit id, line number, row)] of the README's authored `roster:units` pair, in its order, the units of `slug`
    alone: `bareids.read_roster` over the tree's declared families. The opening imports this."""
    families = {p.split(":")[1] for p in genindex.load_conf(".")["FAMILIES"].split() if ":" in p}
    return bareids.read_roster(text, genindex.build_roster_id_re(families), slug)


@functools.lru_cache(maxsize=None)
def read_asks(chain):
    """The open asks dClosedLoop's BACKLOG.md files that name a chain build, from the index generator's `--asks`."""
    done = subprocess.run([sys.executable, "tools/memory-tree/gen_build_index.py", "--asks", "--build", "dClosedLoop",
                           "--json"], capture_output=True, text=True, encoding="utf-8", env=UTF8)
    if done.returncode:
        raise Refusal(f"gen_build_index.py --asks exited {done.returncode}, so the open asks cannot be read: "
                      f"{(done.stderr.strip().split(chr(10)) or [''])[-1][:200]}")
    out = []
    for a in json.loads(done.stdout)["asks"]:
        line = Path(a["file"]).read_text(encoding="utf-8").split("\n")[a["line"] - 1].strip()
        if any(re.search(r"\b" + b + r"\b", line) for b in chain):
            out.append({"id": a["id"], "status": a["status"], "where": f"{a['file']}:{a['line']}", "line": line})
    return tuple(out)


def derive_decision_id(marked):
    """The id bare once `memory/DECISIONS.md` holds its row, else in its `missing:` form."""
    bare = marked.split(":", 1)[1]
    return bare if re.search(r"^- " + re.escape(bare) + " · ", read_file(DECISIONS) or "", re.M) else marked


@functools.lru_cache(maxsize=None)
def read_tree():
    """The tree-wide reads every packet shares, read once."""
    builds, nodes, _retired = carries.design()
    v2 = Path(carries.V2).read_text(encoding="utf-8")
    rows = read_chain(v2)
    if list(rows) != list(builds):
        raise Refusal("v2's [chain] rows and carries.py's design() name different chain builds")
    sha = deviations.BASELINE
    base ={cid: h for _b, cid, _t, h in asbuilt.baseline_clauses(run_git("show", f"{sha}:{carries.V2}"))}
    view = {}
    for ln in (read_file(asbuilt.OUT) or "").split("\n"):
        r = asbuilt.ROW.match(ln)
        if r:
            view[r.group(2)] = (r.group(3), r.group(5))
    return {"builds": builds, "nodes": nodes, "rows": rows, "baseline": sha, "base": base, "view": view,
            "register": read_register(), "owners": read_policy_owners(v2),
            "lines": {tag: read_section_lines(v2, tag) for tag in SECTIONS},
            "v2_blob": read_head_blob(carries.V2), "view_blob": read_head_blob(asbuilt.OUT),
            "version": read_head_blob(SELF)}


def extract_excerpt(text, start, end):
    """A mention with up to 90 characters before and 60 after, cut at spaces."""
    a, b = max(0, start - 90), min(len(text), end + 60)
    if a:
        a = text.find(" ", a, start) + 1 or a
    if b < len(text):
        k = text.rfind(" ", end, b)
        b = k if k > end else b
    return ("…" if a else "") + text[a:b] + ("…" if b < len(text) else "")


def derive_sources(slug):
    """Everything one build's packet carries, from the tree."""
    t = read_tree()
    builds, rows = t["builds"], t["rows"]
    if slug not in rows:
        raise Unmeasured(f"{slug} is no build of v2's [chain]")
    chain = list(rows)
    anc = derive_ancestors(slug, rows)
    clauses = []
    for cid, (text, h, tokens) in builds[slug].items():
        vtext, rid = t["view"].get(cid, (None, None))
        clauses.append({"id": cid, "pin": t["base"].get(cid, h), "base": t["base"].get(cid), "row": h,
                        "now": carries.clause_hash(vtext) if vtext is not None else h, "record": rid,
                        "in_view": vtext is not None, "text": text if vtext is None else vtext, "tokens": tokens})
    mine = {tok for c in clauses for tok in c["tokens"]}
    states = schedule.tree_state("HEAD", {p: list(builds[p]) for p in rows[slug]["parents"] if p in builds})
    parents = []
    for p in rows[slug]["parents"]:
        named = [(y, h, sorted(set(toks) & mine)) for y, (_t, h, toks) in builds[p].items() if set(toks) & mine] \
            if p in builds else []
        parents.append({"name": p, "state": states.get(p), "named": named})
    keys, bad = extract_gaps(rows[slug]["gaps"])
    mentions = []
    for c in clauses:
        for o in chain:
            if o != slug and o not in anc:
                standin = bool(re.search(STANDIN.format(o=o), c["text"]))
                mentions += [(c["id"], o, standin, extract_excerpt(c["text"], m.start(), m.end()))
                             for m in re.finditer(r"\b" + o + r"\b", c["text"])]
    readme = read_file(f"memory/builds/{slug}/README.md")
    report = subprocess.run([sys.executable, INSTRUMENTS[0], "--report", slug], capture_output=True, text=True,
                            encoding="utf-8", env=UTF8)
    if report.returncode:
        raise Refusal(f"carries.py --report {slug} exited {report.returncode}: {report.stderr.strip()[:200]}")
    return {"slug": slug, "stage": rows[slug]["stage"], "chain": chain, "clauses": clauses,
            "nodes": sorted(t["nodes"][slug]), "parents": parents,
            "children": [b for b in chain if slug in rows[b]["parents"]],
            "gaps": [(k, t["register"].get(k)) for k in keys], "gaps_unparsed": bad,
            "owns": [k for k, o in t["owners"].items() if o == slug],
            "reads": [(k, o) for k, o in t["owners"].items() if k in mine and o in rows and o != slug and o not in anc],
            "mentions": mentions,
            "lines": [(tag, n, ln) for tag in SECTIONS for n, ln in t["lines"][tag]
                      if re.search(r"\b" + slug + r"\b", ln)],
            "roster": None if readme is None else read_roster(readme, slug),
            "extra": schedule.EXTRA.get(slug, 0), "decision": derive_decision_id(EXTRA_DECISION),
            "asks": [dict(a) for a in read_asks(tuple(chain))], "coverage": report.stdout.strip(),
            "others": sum(len(builds[b]) for b in chain if b != slug), "baseline": t["baseline"],
            "v2_blob": t["v2_blob"], "view_blob": t["view_blob"], "version": t["version"]}


def render_text(src, pins, at, repins=()):
    """The packet's bytes, from its sources, the instrument pins, the HEAD it is rendered at, and the re-pin records
    `[(instrument, blob, line)]`, of which each instrument shows the last one to its pin."""
    s, stage = src["slug"], src["stage"]
    ticks = lambda xs: ", ".join(f"`{x}`" for x in xs)   # noqa: E731
    out = [f"# Packet — {s}: the {stage} build of the dClosedLoop chain", "",
           f"**Serves:** research {SERVES}", "",
           f"Generated by `{SELF}`, never typed (the execution plan's P0.3 and `[handoffs]`), and held by no commit: "
           f"`packet.py --check {s}` renders this local copy afresh, reads it for every clause, gap, parent, `[owed]` "
           "line, roster unit and open ask it must carry, and compares each instrument pin with that instrument's "
           "blob at HEAD. Only `packet.py --repin <instrument>` moves a pin.", "",
           "## The prompt", "",
           f"Spec and build {s}, the {stage} build of the dClosedLoop chain, from its row of v2's `[chain]` at the "
           "baseline in Pins, under its README's build-level rules. Read this packet in the order Reading order gives.",
           "", "## The brief", "", "### Goal", "",
           f"Every unit of {s} specced and built, so that each of the {len(src['clauses'])} clauses of its row in v2's "
           f"`[chain]` (Items) is carried by a spec pinned to its hash and built, each of its {len(src['nodes'])} "
           f"owned nodes (Owned nodes) is built, and each of its {len(src['gaps'])} owned gaps (Gaps) is closed"
           + (f", with its {src['extra']} unit beyond the row (Obligations)." if src["extra"] else "."), "",
           "### Items", "",
           "Each clause of the row, in its order: its id at its baseline hash, its hash now in the as-built view with "
           "the record behind any change, its tokens as `carries.py`'s token arm reads them, and its text.", ""]
    for i, c in enumerate(src["clauses"], 1):
        now = f"now `{c['now']}`" + (", absent from the as-built view" if not c["in_view"] else
                                      f" by deviation `{c['record']}`" if c["record"] else
                                      ", as at the baseline" if c["now"] == c["pin"] else "")
        now += ", added since the baseline" if c["base"] is None else (
            f"; v2's text now hashes `{c['row']}`, a departure from the frozen design" if c["row"] != c["base"] else "")
        toks = ticks(c["tokens"]) or "none, so the token arm cannot see this clause"
        out.append(f"{i}. `{c['id']}@{c['pin']}` · {now} · tokens: {toks} — {c['text']}")
    standins = sorted({o for _c, o, si, _e in src["mentions"] if si}, key=src["chain"].index)
    out += ["", "### Acceptance", "",
            f"- At the Design exit, `carries.py --build {s} --exit` exits 0 over the build's specs: each clause in "
            "Items carried whole, or in parts 1/n to n/n, at its hash; each owned node named by a spec; each clause's "
            "tokens in its carriers.",
            "- Each clause's own seen-red cases, stated in its text, observed as it states them.",
            "- Every departure from a clause, or from a spec after its first pass, is a deviation record that "
            "`deviations.py` joins, and the build's departures report lists it (README rule 4).", "",
            "### Gates", "",
            f"- `packet.py --check {s}` green before the first pass. A red on a moved instrument blob is a stop, never "
            "re-rendered away (README rule 2).",
            f"- `carries.py --build {s} --exit` at the Design exit while it is in service (the execution plan's "
            "`[phase-1]` retirement table).",
            "- The close sequence of README rule 4, then the bar the driver owes at `--close`.", "",
            "### Non-goals", "",
            f"- v2, `{carries.V2}`: frozen at the baseline, so a change to a clause is a deviation record approved by "
            "its risk.",
            f"- The {src['others']} clauses of the other {len(src['chain']) - 1} chain builds' rows: carrying one "
            f"needs a `**Moved:** <clause id> to {s} by <decision>` line.",
            f"- Any path outside `memory/builds/{s}/`, but the product paths a build run's units record with "
            "`--dispatch --writes`, an ask row in another build's `BACKLOG.md`, and the shared renders a landing "
            "re-renders (README rule 7).",
            f"- Another build's packet, the instruments under `{B}*.py`, and this packet's pin lines: only "
            "`packet.py --repin <instrument>` moves a pin."]
    if standins:
        out.append(f"- The surfaces of {', '.join(standins)}, which this build's clauses use as stand-ins only "
                   "(Later builds named).")
    order = {p: i for i, p in enumerate(INSTRUMENTS)}
    out += ["", "### Pins", "", f"- baseline: `{src['baseline']}`, the pin `deviations.py` carries (P0.1 row 5)",
            f"- v2: `{carries.V2}` " + (f"blob `{src['v2_blob']}`" if src["v2_blob"] else "absent at HEAD"),
            f"- as-built view: `{asbuilt.OUT}` "
            + (f"blob `{src['view_blob']}`" if src["view_blob"] else "absent at HEAD")]
    out += [f"- instrument: `{p}` blob `{pins[p]}`" for p in sorted(pins, key=lambda p: (order.get(p, len(order)), p))]
    for p in INSTRUMENTS:
        out += [line for inst, blob, line in repins if inst == p and blob == pins.get(p)][-1:]
    out += [f"- rendered at: `{at}`", f"- generator: `{SELF}` " + (f"version `{src['version']}`, its blob at HEAD"
                                                                    if src["version"] else "untracked at HEAD"), "",
            "### Owned nodes", ""] + ([f"- `{n}`" for n in src["nodes"]] or ["- none"]) + ["", "### Parents", ""]
    for p in src["parents"]:
        if p["state"] is None:
            out.append(f"- {p['name']}: no chain build, so the schedule script derives no state for it, and it has no "
                       "clause in v2's `[chain]`")
            continue
        named = "; ".join(f"`{y}@{h}` ({ticks(toks)})" for y, h, toks in p["named"]) or "none"
        out.append(f"- {p['name']}: specs done {'yes' if p['state'][0] else 'no'}, build done "
                   f"{'yes' if p['state'][1] else 'no'}, as the schedule script's `tree_state` reads HEAD. Its clauses "
                   f"this build's clauses name, by a backticked name both carry: {named}")
    out += ["", "### Children", ""] + ([f"- {c}" for c in src["children"]] or ["- none"]) + ["", "### Gaps", ""]
    out += [f"- `{k}` · {reg[1]} · `{GR}:{reg[0]}` · {reg[2]}" if reg else f"- `{k}` · not in the gap register"
            for k, reg in src["gaps"]] or ["- none"]
    out += [f"- unparsed in the row's Gaps cell: {part}" for part in src["gaps_unparsed"]]
    out += ["", "### Policy keys", "", "- owns: " + (ticks(src["owns"]) or "none"),
            "- reads, owned by a later build: " + (", ".join(f"`{k}` ({o})" for k, o in src["reads"]) or "none"),
            "", "### Later builds named", ""]
    out += [f"- `{cid}` names {o}" + (", a stand-in" if si else "") + f': "{ex}"'
            for cid, o, si, ex in src["mentions"]] or ["- none"]
    out += ["", "### Obligations", "",
            f"v2's `[owed]`, `[open]`, `[enforcement]` and `[policies]` lines naming {s}:", ""]
    out += [f"- v2:{n} `[{tag}]` {ln.strip()}" for tag, n, ln in src["lines"]] or ["- none"]
    out += ["", "The opened README's roster, every unit with its row:", ""]
    if src["roster"] is None:
        out.append(f"- no opened README: `memory/builds/{s}/README.md` does not exist")
    else:
        out += [f"- unit id `{u}` · README:{n} {row}" for u, n, row in src["roster"]] or \
            ["- none: the opened README's `roster:units` pair names no unit"]
    if src["extra"]:
        out += ["", f"- {src['extra']} unit beyond v2's row, the schedule script's `EXTRA`, `**Derived:**` from "
                    f"`{src['decision']}`: the execution plan's P0.8 row 1, which approves it as a departure from v2. "
                    "The opening mints its id."]
    out += ["", "Open asks in dClosedLoop's `BACKLOG.md` naming a chain build:", ""]
    out += [f"- ask id `{a['id']}` · {a['status']} · `{a['where']}` · {a['line']}" for a in src["asks"]] or \
        ["- none: `memory/builds/dClosedLoop/BACKLOG.md` files no open ask naming one"]
    out += ["", "### Coverage", "", f"`carries.py --report {s}`:", "", src["coverage"], "", "### Reading order", "",
            f"1. Under a mandate, `bash tools/unattended/unattended.sh --status {s}`; otherwise "
            "`git log --oneline -5`.",
            f"2. `memory/builds/{s}/RUN.md` whole, when it exists.",
            "3. The README: its roster mapped to clause ids, its build-level rules, `parents:`, `may:` and "
            "`spec-audit:`.",
            f"4. This packet, with `packet.py --check {s}` green.",
            "5. `memory/guides/BUILD-METHOD.md` whole.",
            "6. The current spec whole.",
            "7. The recall probe, with the terms in that spec's §10."]
    return "\n".join(out) + "\n"


def read_pins():
    """({instrument: blob}, [(instrument, blob, record line)]) of the pins file, its records oldest first."""
    text = read_file(PINS)
    pins = dict(PIN.findall(text or ""))
    if not pins:
        raise Refusal(f"the pins file {PINS} " + ("does not exist" if text is None else "holds no instrument pin")
                      + ", so nothing says which instruments grade this chain")
    return pins, [(m.group(1), m.group(2), m.group(0)) for m in REPIN.finditer(text)]


def write_pins(inst, blob, record=None):
    """One write of the pins file: `inst` pinned at `blob`, every other line kept, and `record` appended."""
    pins = dict(read_pins()[0], **{inst: blob})
    lines = read_file(PINS).rstrip("\n").split("\n")
    first = next(i for i, ln in enumerate(lines) if PIN.match(ln))
    order = {p: i for i, p in enumerate(INSTRUMENTS)}
    lines = (lines[:first]
             + [f"- instrument: `{p}` blob `{pins[p]}`" for p in sorted(pins, key=lambda p: order.get(p, len(order)))]
             + [ln for ln in lines[first:] if not PIN.match(ln)] + ([record] if record else []))
    with open(PINS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def check_complete(text, src):
    """The completeness arms: each item the sources hold, looked for in its own section of the packet."""
    sec = {h: handoff.extract_brief_section(text, h) or "" for h in ("items", "gaps", "parents", "obligations")}
    s = src["slug"]
    out = [f"clause arm: `{c['id']}@{c['pin']}` of {s}'s row is not in Items" for c in src["clauses"]
           if f"`{c['id']}@{c['pin']}`" not in sec["items"]]
    out += [f"gap arm: `{k}`, which {s} owns, is not in Gaps" for k, _ in src["gaps"] if f"`{k}`" not in sec["gaps"]]
    out += [f"parent arm: {p['name']} is not in Parents" for p in src["parents"]
            if not re.search(r"^- " + re.escape(p["name"]) + ":", sec["parents"], re.M)]
    out += [f"owed arm: v2:{n} `[owed]`, naming {s}, is not in Obligations" for tag, n, ln in src["lines"]
            if tag == "owed" and f"- v2:{n} `[owed]` {ln.strip()}" not in sec["obligations"]]
    out += [f"roster arm: `{u}` of the opened README is not in Obligations" for u, _n, _r in src["roster"] or []
            if f"`{u}`" not in sec["obligations"]]
    out += [f"ask arm: `{a['id']}` ({a['where']}) is not in Obligations" for a in src["asks"]
            if f"`{a['id']}`" not in sec["obligations"]]
    return out


def check_pins(pins, blob_of):
    """The pin arm: each pinned instrument against its blob now."""
    if not pins:
        return ["pin arm: the packet pins no instrument, so the arm would read nothing"]
    return [f"pin arm: instrument {p} moved: pinned {b[:12]}, HEAD holds {(now or 'nothing')[:12]}"
            for p, b in pins.items() if (now := blob_of(p)) != b]


def check_text(text, src, blob_of, pin_arm=True):
    """(findings, summary): the completeness arms and the pin arm over one packet."""
    arms = check_complete(text, src)
    pins = dict(PIN.findall(handoff.extract_brief_section(text, "pins") or ""))
    moved = check_pins(pins, blob_of) if pin_arm else []
    roster = "none (no README)" if src["roster"] is None else len(src["roster"])
    summary = (f"completeness {len(arms)} findings over "
               f"clauses {len(src['clauses'])}, gaps {len(src['gaps'])}, parents {len(src['parents'])}, owed "
               f"{sum(1 for x in src['lines'] if x[0] == 'owed')}, roster {roster}, asks {len(src['asks'])} · "
               + (f"pin arm {len(pins)} instruments, {len(moved)} findings" if pin_arm else "pin arm removed"))
    return arms + moved, summary


def run_git_in(root, *args, timeout=None, env=None):
    """(exit code, stdout) of git in `root`; a timeout reads as exit 124, an unanswered observation. A caller over a
    scratch repository passes `SCRATCH_ENV`, or an exported `GIT_DIR` would name the repository git acts on."""
    try:
        done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8",
                              timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return 124, ""
    return done.returncode, done.stdout


def read_landed_derivation(path, root=".", env=None):
    """(True, why) when the run record at `path` is an in-place landing's terminal, else (False, why). It is the
    derivation `unattended.sh --landed` prints under in-place, `read_derived_phase` (`unattended.sh:1440`) over
    `read_landing_commit` (`lib-unattended.sh:1688`): the record reads LANDING, is committed as it stands, and the
    commit that last wrote it, the run's close commit, is an ancestor of the default branch the first remote
    advertises. Stricter in one place: a working-tree change of any kind refuses, where the driver admits a
    lease-only diff. An unanswered remote, or an advertised tip this clone lacks, is no derivation."""
    git = functools.partial(run_git_in, root, env=env)
    if git("diff", "--quiet", "HEAD", "--", path)[0]:
        return False, "the LANDING record is not committed as it stands, so no commit carries it to any remote"
    rc, landing = git("log", "-1", "--format=%H", "HEAD", "--", path)
    landing = landing.strip()
    if rc or not landing:
        return False, "no commit at HEAD carries the LANDING record"
    remote = (git("remote")[1].split() or [""])[0]
    if not remote:
        return False, "this clone declares no remote to observe"
    rc, adv = git("ls-remote", "--symref", "--exit-code", remote, "HEAD", timeout=60)
    rows = [ln.split("\t") for ln in adv.split("\n") if ln.endswith("\tHEAD")]
    ref = next((r[0][5:] for r in rows if r[0].startswith("ref: ")), "")
    tip = next((r[0] for r in rows if re.match(r"^[0-9a-f]{40,64}$", r[0])), "")
    if rc or not ref or not tip:
        return False, f"the remote {remote} advertised no default branch (exit {rc}), so the tip is unknown"
    if git("cat-file", "-e", f"{tip}^{{commit}}")[0]:
        return False, f"the advertised tip {tip[:8]} of {ref} is not in this clone, an unanswered observation"
    if git("merge-base", "--is-ancestor", landing, tip)[0]:
        return False, f"its landing commit {landing[:8]} is not on {ref} at {tip[:8]}"
    return True, f"derived LANDED: {landing[:8]} on {ref} at {tip[:8]}"


def scan_live_run(chain, read, landed=read_landed_derivation):
    """Each chain build's RUN.md whose phase is not terminal: a chain run in this tree. A LANDING record is terminal
    when `landed` derives it LANDED, as `unattended.sh --landed` does under in-place, where no verb ever writes
    LANDED into the record the push carried."""
    live = []
    for b in chain:
        path = f"memory/builds/{b}/RUN.md"
        text = read(path)
        if text is not None:
            phases = re.findall(r"^phase: (\S+)", text, re.M)
            if phases and phases[-1] == "LANDING":
                derived, why = landed(path)
                live += [] if derived else [f"{path} (phase LANDING: {why})"]
            elif not phases or phases[-1] not in TERMINAL:
                live.append(f"{path} (phase {phases[-1] if phases else 'unreadable'})")
    return live


def derive_graded_commands(inst, live):
    """[(label, argv, written, codes, head)] of the commands whose output a re-pin of `inst` compares, over the live
    builds: `packet.py --check`, then the outputs of `inst` and of every instrument that loads it, directly, through
    another or through a helper module. `written` is the path, from the tree the command runs in, of the file it writes,
    a packet or the as-built view, whose bytes are compared too: a `--check` of a stale file prints only the first line
    that differs. `codes` are the exits that measured something, and `head` matches the start of what such a run prints,
    so a refusal printed on stdout is no answer. Arguments that name a key of `DRIVERS` run that driver over the
    instrument."""
    carries_py, deviations_py, asbuilt_py, _self, schedule_py, open_py, bare_ids_py = INSTRUMENTS
    outputs = {
        carries_py: [row for s in live for row in (
            (["--report", s], None, (0,), rb"Coverage of "),
            (["--build", s, "--exit"], None, (0, 1), rb"carries: chain builds "))],
        deviations_py: [*((["--report", s], None, (0, 1), rb"# Departures: ") for s in live),
                        (["print_population"], None, (0, 1), rb"deviations: baseline ")],
        asbuilt_py: [(["--check"], None, (0, 1), rb"asbuilt: findings "),
                     (["--write", "--out", VIEW_COPY], VIEW_COPY, (0, 1), rb"asbuilt: wrote ")],
        schedule_py: [([], None, (0,), rb"read at ")],
        open_py: [(["--check"], None, (0, 1), rb"open: check of "), (["--summary"], None, (0,), rb"open: summary of "),
                  (["derive_opening"], None, (0,), rb"open: renders of "),
                  (["--families"], None, (0,), rb"\| Build \| Stage \| "),
                  (["--driver-builds"], None, (0,), rb"The predicate "),
                  (["--carriers"], None, (0,), rb"Governance carriers at "),
                  (["--carriers", "--check"], None, (0, 1), rb"open: carriers at HEAD ")],
        bare_ids_py: [(args, None, (0, 1), rb"memory/|\Z") for args in ([], ["--opened"])]}     # no hit prints nothing
    # `schedule.py` loads `deviations.py`, and so the two it loads, inside a function of its build-state helper.
    loaders = {carries_py: (deviations_py, asbuilt_py, schedule_py, open_py),
               deviations_py: (asbuilt_py, schedule_py, open_py), asbuilt_py: (open_py,), SELF: (open_py,),
               schedule_py: (open_py,), open_py: (), bare_ids_py: (deviations_py, asbuilt_py, schedule_py, open_py)}
    return ([(f"packet.py --check {s}", [sys.executable, SELF, "--check", s],
              f"memory/builds/{s}/prompts/{PACKET_NAME}", (0, 1), rb"packet: " + re.escape(s.encode()) + rb" ")
             for s in live]
            + [(" ".join([path.split(f"{SERVES}-")[1], *args]),
                [sys.executable, *(["-c", DRIVERS[args[0]], path] if DRIVERS.keys() & args else [path, *args])],
                written, codes, head)
               for path in (inst, *loaders[inst]) for args, written, codes, head in outputs.get(path, [])])


def run_graded(tree, commands):
    """[{code, stdout, stderr, file}] of each command run in `tree`, `code` None at the time limit. Output goes to
    files beside the tree and never to a pipe, which a grandchild could hold open past the limit. The commands that
    write a file run first, and their files go once all of them have ended, so no other command reads a folder a packet
    comes to or leaves."""
    env = dict(SCRATCH_ENV, PYTHONDONTWRITEBYTECODE="1", GIT_OPTIONAL_LOCKS="0")
    files = {written: Path(tree, written) for _label, _argv, written, *_answer in commands if written}

    def run(job):
        """One command's outcome, with the bytes of the file it wrote."""
        n, (_label, argv, written, *_answer) = job
        outs = [Path(tree).with_name(f"{n}.{kind}") for kind in ("out", "err")]
        with open(outs[0], "wb") as out, open(outs[1], "wb") as err:
            child = subprocess.Popen(argv, cwd=tree, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                     **({} if os.name == "nt" else {"start_new_session": True}))
            try:
                code = child.wait(timeout=COMPARE_SECONDS)
            except subprocess.TimeoutExpired:
                code = None
                tree_kill.run_tree_kill(child)
        file = files.get(written)
        return {"code": code, "stdout": outs[0].read_bytes(), "stderr": outs[1].read_bytes(),
                "file": file.read_bytes() if file and file.is_file() else None}

    jobs, outcomes = list(enumerate(commands)), {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=COMPARE_WORKERS) as pool:
        for batch in ([j for j in jobs if j[1][2]], [j for j in jobs if not j[1][2]]):
            outcomes.update(zip((n for n, _c in batch), pool.map(run, batch)))      # drains the pool
            for file in files.values():
                file.unlink(missing_ok=True)
    return [outcomes[n] for n, _c in jobs]


def check_outcomes(commands, new, old):
    """(verdict, [(label, what differs)], [(label, why unmeasured)]) of HEAD's outcomes against the pinned version's. A
    pair either side of which measured nothing is unmeasured, whatever its bytes, so two equal failures never match."""
    def derive_no_answer(o, written, codes, head):
        """Why an outcome measured nothing, or None: only an exit and an opening its command declares is an answer."""
        return ("the time limit was reached" if o["code"] is None else
                "a traceback" if b"Traceback (most recent call last)" in o["stderr"] else
                f"exit {o['code']}, nothing measured" if o["code"] not in codes else
                f"exit {o['code']} with an empty stdout" if o["code"] and not o["stdout"].strip() else
                f"exit {o['code']} without the opening of a report" if not re.match(head, o["stdout"]) else
                "no file written" if written and o["file"] is None else None)

    differs, unmeasured = [], []
    for (label, _argv, *answer), a, b in zip(commands, new, old):
        why = [f"{side}: {w}" for side, o in (("HEAD", a), ("pinned", b)) if (w := derive_no_answer(o, *answer))]
        if why:
            unmeasured.append((label, "; ".join(why)))
        elif a["code"] != b["code"]:
            differs.append((label, f"HEAD exits {a['code']}, pinned exits {b['code']}"))
        elif a != b:
            stream = next(k for k in ("stdout", "stderr", "file") if a[k] != b[k])
            x, y = a[stream].split(b"\n"), b[stream].split(b"\n")
            n = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
            cut = [side[n].decode("utf-8", "backslashreplace")[:90] if n < len(side) else "EOF" for side in (x, y)]
            differs.append((label, f"{stream} line {n + 1}: HEAD '{cut[0]}', pinned '{cut[1]}'"))
    return "different" if differs else "unmeasured" if unmeasured or not commands else "same", differs, unmeasured


def run_compare(inst, pinned, head, commands, root=".", env=None):
    """`check_outcomes` over `commands` run in one detached worktree of `head`: first as it stands, then with the
    bytes of the blob `pinned` written over `inst`. One tree serves both, so a path an output prints is equal."""
    done = subprocess.run(["git", "cat-file", "blob", pinned or "none"], cwd=root, capture_output=True, env=env)
    if done.returncode:
        return "unmeasured", [], [(label, "the pinned blob is not in this clone") for label, *_ in commands]
    with tempfile.TemporaryDirectory(prefix="rp-", ignore_cleanup_errors=True) as tmp:
        tree = str(Path(tmp, "tree"))
        try:
            if run_git_in(root, "worktree", "add", "-q", "--detach", tree, head, env=env)[0]:
                return "unmeasured", [], [(label, "the worktree could not be added") for label, *_ in commands]
            new = run_graded(tree, commands)
            Path(tree, inst).write_bytes(done.stdout)
            return check_outcomes(commands, new, run_graded(tree, commands))
        finally:
            if run_git_in(root, "worktree", "remove", "--force", tree, env=env)[0]:
                shutil.rmtree(tree, ignore_errors=True)     # git left it, so its folder goes first and then its entry
                run_git_in(root, "worktree", "prune", env=env)


def render_repin(inst, blob, old, head, live, commands, result, reason):
    """The record line of a re-pin made inside a live chain run. Each text it takes from an output or a caller is folded
    to one line with no backtick, so none of them can forge a pin line."""
    def render_folded(text):
        """The text on one line, with no backtick."""
        return " ".join(text.replace("`", "").split())

    verdict, differs, unmeasured = result
    line = (f"- repinned inside a live chain run: `{inst}` blob `{blob}` at `{head}` by the output compare, over "
            f"{'; '.join(live)}; verdict {verdict}; was `{old or 'nothing'}`; compared "
            + ", ".join(label for label, *_ in commands))
    for name, rows in (("differs", differs), ("unmeasured", unmeasured)):
        line += f"; {name}: " + ", ".join(f"{label} ({render_folded(what)})" for label, what in rows) if rows else ""
    return line + (f"; reason: {render_folded(reason)}" if reason else "")


def run_landing_fixture(slug, plant):
    """A LANDING record in a scratch clone of a scratch remote, read by the real derivation: its close commit pushed
    to the default branch (run-pushed), committed after the pushed tip and never pushed (run-unpushed), or pushed and
    then edited in the working tree (run-dirty)."""
    path = f"memory/builds/{slug}/RUN.md"
    who = ("-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false")
    with tempfile.TemporaryDirectory(prefix="packet-landing-", ignore_cleanup_errors=True) as tmp:
        origin, clone = str(Path(tmp, "origin.git")), str(Path(tmp, "clone"))
        steps = [(tmp, ("init", "-q", "--bare", origin)), (tmp, ("clone", "-q", origin, clone)),
                 (clone, (*who, "commit", "-q", "--allow-empty", "-m", "base")),
                 (clone, ("push", "-q", "origin", "HEAD:refs/heads/main")),
                 (origin, ("symbolic-ref", "HEAD", "refs/heads/main"))]
        for where, args in steps:
            if run_git_in(where, *args, env=SCRATCH_ENV)[0]:
                raise Refusal(f"git {' '.join(args[:3])} failed in the landing fixture")
        Path(clone, path).parent.mkdir(parents=True)
        Path(clone, path).write_text(f"# {slug} - run state\n\n## Run facts\nphase: LANDING\n", encoding="utf-8")
        steps = [("add", path), (*who, "commit", "-q", "-m", f"records({slug}): close — LANDING")]
        steps += [] if plant == "run-unpushed" else [("push", "-q", "origin", "HEAD:refs/heads/main")]
        for args in steps:
            if run_git_in(clone, *args, env=SCRATCH_ENV)[0]:
                raise Refusal(f"git {' '.join(args[:3])} failed in the landing fixture")
        if plant == "run-dirty":
            with open(Path(clone, path), "a", encoding="utf-8", newline="\n") as fh:
                fh.write("a working-tree edit\n")
        return scan_live_run([slug], lambda p: Path(clone, p).read_text(encoding="utf-8")
                             if Path(clone, p).is_file() else None,
                             lambda p: read_landed_derivation(p, clone, SCRATCH_ENV))


def resolve_instrument(name):
    hits = [p for p in INSTRUMENTS if name in (p, Path(p).name) or p.endswith("-" + name)]
    if len(hits) != 1:
        raise Refusal(f"--repin {name} names {len(hits)} of the instruments: {', '.join(INSTRUMENTS)}")
    return hits[0]


def render_packet(slug, src=None):
    """(path, text) of the build's packet as --write would write it, from the pins file and HEAD."""
    pins, repins = read_pins()
    text = render_text(src or derive_sources(slug), pins, run_git("rev-parse", "HEAD").strip(), repins)
    return f"memory/builds/{slug}/prompts/{PACKET_NAME}", text


def write_packet(path, text):
    """True when the local copy was written, False when it already held these bytes."""
    if Path(path).is_file() and Path(path).read_bytes() == text.encode("utf-8"):
        return False
    folder = Path(path).parent
    if not folder.parent.is_dir():
        raise Refusal(f"{folder.parent.as_posix()} does not exist: the opening writes a chain build's folder")
    folder.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return True


def cmd_write(slug):
    path, text = render_packet(slug)
    print(f"packet: wrote {path}" if write_packet(path, text) else f"packet: {path} is current, nothing written")
    return 0


def cmd_check(slug):
    src = derive_sources(slug)
    path, text = render_packet(slug, src)
    write_packet(path, text)
    findings, summary = check_text(text, src, read_head_blob)
    print(f"packet: {slug} · {path} · {summary}")
    for f in findings:
        print(f"  {f}")
    return 1 if findings else 0


def cmd_repin(name, reason=None):
    if reason is not None and not reason.replace("`", "").strip():
        raise Refusal("--reason is empty, and a pin moved over an unproven output says why")
    inst = resolve_instrument(name)
    head = run_git("rev-parse", "HEAD").strip()
    blob = read_head_blob(inst)
    if not blob:
        raise Refusal(f"{inst} is not tracked at HEAD, so it has no blob to pin")
    old = read_pins()[0].get(inst)
    if old == blob:
        print(f"packet: {inst} is already pinned at HEAD's blob {blob[:12]}, nothing written")
        return 0
    move = f"{inst} pinned {(old or 'nothing')[:12]} -> {blob[:12]} · {PINS}"
    live = scan_live_run(list(read_tree()["rows"]), read_file)
    if not live:
        write_pins(inst, blob)
        print(f"packet: {move} · no live chain run, so nothing was compared or recorded")
        return 0
    commands = derive_graded_commands(inst, [path.split("/")[2] for path in live])
    print(f"packet: re-pin inside a live chain run, so the outputs are compared: {'; '.join(live)}", flush=True)
    result = verdict, differs, unmeasured = run_compare(inst, old, head, commands)
    said = {**{label: f"differs · {what}" for label, what in differs},
            **{label: f"unmeasured · {why}" for label, why in unmeasured}}
    print(f"packet: verdict {verdict} · {len(commands)} outputs compared")
    for label, *_ in commands:
        print(f"  {label}: {said.get(label, 'same')}")
    if verdict != "same" and reason is None:
        print(f"packet: refused: {inst} stays pinned at {(old or 'nothing')[:12]}, HEAD holds {blob[:12]}, and "
              f"{PINS} is unmoved. Pass --reason \"<why>\" to move the pin and record what is above")
        return 1
    write_pins(inst, blob, render_repin(inst, blob, old, head, live, commands, result, reason))
    print(f"packet: {move} · recorded")
    return 0


def seed_fixture(src):
    """The sources with every arm's population made non-empty: a population the tree leaves empty is seeded, with
    FIXTURE ids no family declares, so no arm reads an empty population as covered."""
    s, slug = copy.deepcopy(src), src["slug"]
    if not any(x[0] == "owed" for x in s["lines"]):
        s["lines"].append(("owed", "fixture",
                           f"- a fixture line owed to {slug}, seeded because v2's `[owed]` names none"))
    if not s["roster"]:
        s["roster"] = [(f"FIXTURE-{slug}-{i}", i, f"| {i} | `FIXTURE-{slug}-{i}` | `{c['id']}@{c['pin']}` |")
                       for i, c in enumerate(s["clauses"], 1)]
    if not s["asks"]:
        s["asks"] = [{"id": "FIXTURE-dClosedLoop-1", "status": "OPEN", "where": "fixture",
                      "line": f"- FIXTURE-dClosedLoop-1 · filed 2026-10-20 · a fixture ask naming {slug}"}]
    return s


def run_stub_compare(first, second, commands, pinned=None, head=None):
    """The real `run_compare` over a scratch repository holding `stub.py` in two commits, pinned at the `first`. A
    `pinned` blob or a `head` given stands in for the repository's own."""
    with tempfile.TemporaryDirectory(prefix="packet-repin-", ignore_cleanup_errors=True) as tmp:
        git = functools.partial(run_git_in, tmp, env=SCRATCH_ENV)
        for args in (("init", "-q"), ("config", "user.name", "fixture"),
                     ("config", "user.email", "fixture@example.invalid"), ("config", "core.autocrlf", "false"),
                     ("config", "commit.gpgsign", "false")):
            if git(*args)[0]:
                raise Refusal(f"git {' '.join(args[:2])} failed in the re-pin fixture")
        blobs = []
        for text in (first, second):
            Path(tmp, "stub.py").write_bytes(text.encode("utf-8"))
            if git("add", "stub.py")[0] or git("commit", "-q", "--no-verify", "-m", "stub")[0]:
                raise Refusal("git commit failed in the re-pin fixture")
            blobs.append(git("rev-parse", "HEAD:stub.py")[1].strip())
        head = head or git("rev-parse", "HEAD")[1].strip()
        return run_compare("stub.py", pinned or blobs[0], head, commands, tmp, SCRATCH_ENV)


def run_repin_fixture(plant):
    """One `repin-*` plant: a stub instrument in two versions, judged by `run_stub_compare`."""
    first, second = {"repin-same": ("print('one')\n", "print('one')  # a comment\n"),
                     "repin-different": ("print('one')\n", "print('two')\n"),
                     "repin-unmeasured": ("print('nothing')\nraise SystemExit(2)\n",
                                          "print('nothing')\nraise SystemExit(2)  # a comment\n")}[plant]
    return run_stub_compare(first, second, [("stub.py", [sys.executable, "stub.py"], None, (0,), rb"one|two")])


def run_fixture(slug, plant, control):
    label = (f"packet: fixture {slug}" + (f" · plant {plant}" if plant else "")
             + (f" · control {control}" if control else ""))
    if plant and plant.startswith("repin-"):
        verdict, differs, unmeasured = run_repin_fixture(plant)
        print(f"{label} · verdict {verdict}" + "".join(f" · {name}: {what}" for name, what in differs + unmeasured))
        return 0 if verdict == "same" else 1
    full = seed_fixture(derive_sources(slug))
    if plant and plant.startswith("run-"):
        if plant in ("run-pushed", "run-unpushed", "run-dirty"):
            live = run_landing_fixture(slug, plant)
        else:
            phase = "LANDED" if plant == "run-landed" else "BUILDING"
            tree = {f"memory/builds/{slug}/RUN.md": f"# {slug} - run state\n\n## Run facts\nphase: {phase}\n"}
            live = scan_live_run(full["chain"], tree.get)
        print(f"{label} · --repin " + (f"compares outputs first: {'; '.join(live)}" if live
                                       else "moves the pin with no compare: no live chain run"))
        return 1 if live else 0
    head = run_git("rev-parse", "HEAD").strip()
    pins = {p: b for p in INSTRUMENTS if (b := read_head_blob(p))}
    blob_of = read_head_blob
    stub = copy.deepcopy(full)
    if plant == "clause":
        stub["clauses"].pop(len(stub["clauses"]) // 2)
    elif plant in ("gap", "parent", "roster", "ask"):
        stub[{"gap": "gaps", "parent": "parents", "roster": "roster", "ask": "asks"}[plant]].pop()
    elif plant == "owed":
        stub["lines"].remove(next(x for x in stub["lines"] if x[0] == "owed"))
    written = render_text(stub, pins, head)
    if plant == "pin":
        head_bytes = subprocess.run(["git", "show", f"HEAD:{INSTRUMENTS[0]}"], capture_output=True).stdout
        moved = derive_blob(head_bytes + b"#")          # carries.py with one byte added, as a commit would hold it
        blob_of = lambda p: moved if p == INSTRUMENTS[0] else read_head_blob(p)   # noqa: E731
        stub = copy.deepcopy(full)
        stub["lines"].append(("owed", "fixture-2", f"- a second fixture line owed to {slug}, landed after the render"))
        kept = {p: blob_of(p) for p in pins} if control == "repin" else pins
        written, full = render_text(stub, kept, head), stub     # the re-render --write makes
    findings, summary = check_text(written, full, blob_of, control != "no-pin-arm")
    print(f"{label} · {summary}")
    for f in findings:
        print(f"  {f}")
    return 1 if findings else 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="packet.py", description="Render and check each chain build's packet.")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", metavar="SLUG")
    mode.add_argument("--check", metavar="SLUG")
    mode.add_argument("--repin", metavar="INSTRUMENT")
    mode.add_argument("--fixture", action="store_true")
    ap.add_argument("--reason", metavar="WHY")
    ap.add_argument("--build", default="dTrueNorth")
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--control", choices=CONTROLS)
    a = ap.parse_args(argv)
    if (a.plant or a.control or a.build != "dTrueNorth") and not a.fixture:
        ap.error("--build, --plant and --control go with --fixture")
    if a.control and a.plant != "pin":
        ap.error("--control is a control of the pin plant: pass --plant pin")
    if a.reason is not None and a.repin is None:
        ap.error("--reason goes with --repin")
    try:
        if a.write:
            return cmd_write(a.write)
        if a.check:
            return cmd_check(a.check)
        if a.repin is not None:
            return cmd_repin(a.repin, a.reason)
        return run_fixture(a.build, a.plant, a.control)
    except Refusal as e:
        print(f"packet: refused: {e}")
        return 1
    except Unmeasured as e:
        print(f"packet: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
