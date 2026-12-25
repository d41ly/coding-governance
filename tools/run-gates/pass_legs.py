#!/usr/bin/env python3
"""pass_legs.py — which legs a unit pass runs, DERIVED and never typed. TOOL-aNimbleMend-2.

A leg's row in the leg manifest carries `"pass_leg": true` when this rule selects it, and no hand
writes that field. The rule ranks every leg by recorded reds per evidenced second and fills
PASS_BUDGET_SECONDS:

  1. COST      the leg's maximum in `ceiling-evidence.txt`, the figure the budget gate sums.
  2. EXCLUDED  `check_pass_eligible` gives the first reason that fits, in EXCLUSIONS' order.
  3. SCORE     reds / max(cost, 1.0). The one-second floor keeps a sub-second leg from outranking
               every other by division.
  4. ORDER     score descending, then cost ascending, then name.
  5. FILL      walk the order with a running sum of cost; a leg is `selected` while the sum with its
               cost stays at or under the budget, else `over-budget`, and the walk goes on, so a
               cheaper leg further down still enters.

Every recorded red counts, an inherited one included: the run log does not say whose a red was.
A row carrying `scope_of` is a cheap form of the leg it names, and `--write` credits it that leg's
reds beside its own (`read_scope_reds`, TOOL-aNimbleMend-4).

THE INPUTS. Red history lives in `<git-common-dir>/runlog/gates.log`, one line per bar with its
failing legs as `fail.<n>` fields, and the last seconds in `gate-ledger.tsv`. Both are node-local,
so `--write` distils them into the tracked `pass-leg-evidence.txt` and every other verb reads
tracked files only, the shape `derive-ceilings.py` has. The gate ledger keeps one row per leg and
no history, so a red count read from it would be 0 or 1.

  GOV_NODE=<tag> python pass_legs.py --write   distil this node's run log and ledgers, then apply
  python pass_legs.py --apply                  write the field onto the manifest from tracked files
  python pass_legs.py --check                  exit 1 unless the manifest is what --apply writes
  python pass_legs.py --report                 one line per leg: verdict, reds, cost, score, name
  python pass_legs.py --budget                 exit 1 when the declared legs break the owner's limits
  python pass_legs.py --figures                the budget, the limit and the cap, tab-separated

THE BUDGET GATE (TOOL-aNimbleMend-3) is a second reading of the same tracked files, independent of
the rule: `check_pass_budget` grades every row carrying `pass_leg`, however the field got there,
and `derive-ceilings.py --check` calls it, so the ceiling leg carries it on every bar.

THE SCOPE PROOF (TOOL-aLoweredFloor-6). A row carrying `scope_of` is skipped by a bar whose parent
executes in the same run, only while the pair is PROVEN: its row in `scope-proof.txt` carries the
digest `derive_scope_digest` computes now, over both manifest rows, the pair's entry in
`scope-cases.json` and the bytes of both entry scripts. `read_scope_proofs` is the one reading, and
`derive_key_fields` calls it for the bar runner, beside each leg's path proof and key specs.

  GOV_NODE=<tag> python pass_legs.py --scope-prove <child>   run the pair's cases in scratch clones
                                                             and write its proof row when all hold
  python pass_legs.py --scope-check                          one line per `scope_of` row: proven or why not

WHAT THE PROOF DOES NOT CHECK: any input but the declared cases, an import only one of the two legs
takes, and that a stale proof is ever refreshed. A stale proof costs the saving, never a verdict.

Exit 0 clean, 1 a finding or a DEAD PROBE, 2 a refusal with nothing written.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
try:  # the keys a row's hash leaves out, from the sibling that owns them, as the runner imports them
    from held_halves import DECLARATIVE_LEG_KEYS
except ImportError:  # the kit dir is not on the path: the whole row is hashed, the stricter reading
    DECLARATIVE_LEG_KEYS = ()
SCOPE_CASES = "scope-cases.json"
SCOPE_PROOF = "scope-proof.txt"
# Why a pair is unproven. Closed: the runner prints the word and a reader may match on it. The last is
# the runner's own, for a sibling that raised; py_reads.py's selftest holds the runner to this tuple.
SCOPE_REASONS = ("no parent row", "no case entry", "no proof row", "proof stale", "no entry script",
                 "no proof was read")
EVIDENCE = HERE / "pass-leg-evidence.txt"
CEILINGS = HERE / "ceiling-evidence.txt"
# The leg manifest is this kit dir's SIBLING, and GATE_LEGS outranks it, as in derive-ceilings.py.
LEGS_BESIDE = HERE.parent / "gate-legs.json"

# What one unit pass may spend on its declared legs, in evidenced seconds.
PASS_BUDGET_SECONDS = 600
# No single leg takes more than a fifth of a pass (the spec's F1, resolved at 120).
PASS_LEG_CAP_SECONDS = 120
# Where the budget gate reds. A declared list summing above the budget and at or under this is a
# warning: the band a cost row that rose after the last apply lands in.
PASS_LIMIT_SECONDS = 690
# How long a pass-leg run may go before its first leg starts, else pass-legs.sh ends it. The owner's answer
# of 2026-12-23, five minutes (TOOL-aLeashedReaper-1): two, the first ruling, stopped healthy runs, which had
# needed up to 162 s (PINNED 2026-12-23, node a).
PASS_START_LIMIT_SECONDS = 300

# The unattended kit gate is found by its SCRIPT, so a renamed row stays excluded.
UNATTENDED_GATE = "check-unattended.sh"
EXCLUSIONS = ("selftest", "kit-subject", "e2e", "unattended-gate", "no-red", "unevidenced", "over-cap")

_NAME_LINE = re.compile(r'^    "name": (".*"),\s*$')
_FIELD_LINE = re.compile(r'^\s*"pass_leg"\s*:')
_FAIL_KEY = re.compile(r"^fail\.\d+$")
# What opens the run id of a pass-leg run, which is no bar. The adapter beside this file, pass-legs.sh,
# writes it where it pins `GATE_RUN_ID` (`PL_RUN=pass-<stamp>`). Spelled there and here; nothing
# compares the two (TOOL-aNimbleMend-15).
PASS_RUN_PREFIX = "pass-"


class Refusal(Exception):
    """Exit 2, nothing written."""


def read_declared_runner():
    """The leg manifest `.governance/deploy.toml` names, or None (TOOL-dHomeGraded-1 S6).

    An adopter whose own bar is not gov's runner keeps gov's legs in a manifest of their own, and
    names it in `[gate_runner].file`: adopter ic's sibling `gate-legs.json` is its OWN object-shaped
    manifest, and reading that refused every pass-leg run there. Read from the working directory,
    which is the root for every caller. A kind other than `manifest`, a path that climbs out, or a
    file that does not exist answers None, and the sibling stands as before."""
    import tomllib
    try:
        deploy = tomllib.loads(pathlib.Path(".governance/deploy.toml").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    gr = deploy.get("gate_runner") if isinstance(deploy, dict) else None
    f = gr.get("file") if isinstance(gr, dict) and gr.get("kind") == "manifest" else None
    if not isinstance(f, str) or not f or ".." in f.replace("\\", "/").split("/"):
        return None
    p = pathlib.Path(f)
    return p if p.is_file() else None


def resolve_manifest_path() -> pathlib.Path:
    # ponytail: a relative GATE_LEGS resolves against the working directory, not the repo root as
    # derive-ceilings.py does, because --check spawns nothing; every caller runs from the root.
    return pathlib.Path(os.environ.get("GATE_LEGS") or read_declared_runner() or LEGS_BESIDE)


def read_manifest() -> tuple:
    """(text with LF line ends, parsed rows), or a Refusal when the manifest does not parse."""
    p = resolve_manifest_path()
    try:
        text = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
        legs = json.loads(text)
    except (OSError, ValueError) as e:
        raise Refusal(f"the leg manifest {p} does not read as JSON: {e}")
    if not isinstance(legs, list) or not all(isinstance(l, dict) and "name" in l for l in legs):
        raise Refusal(f"the leg manifest {p} is not an array of named rows")
    return text, legs


def read_ceilings() -> dict:
    """{leg: evidenced maximum seconds} from the tracked ceiling evidence, the largest across its rows:
    one leg carries a row per node that measured it (TOOL-dWitnessedBar-10 S6)."""
    out = {}
    if not CEILINGS.is_file():
        return out
    for line in CEILINGS.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        f = line.split("\t")
        try:
            out[f[0]] = max(out.get(f[0], 0.0), float(f[1]))
        except (IndexError, ValueError):
            continue
    return out


def read_pass_evidence():
    """(window fields, {leg: (reds, last seconds or None)}), or None when no evidence file exists."""
    if not EVIDENCE.is_file():
        return None
    window, rows = [], {}
    for line in EVIDENCE.read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        if f[0] == "# window":
            window = f[1:]
        if not line.strip() or line.startswith("#") or len(f) < 3:
            continue
        try:
            rows[f[0]] = (int(f[1]), None if f[2].strip() == "-" else float(f[2]))
        except ValueError:
            continue
    return window, rows


def read_red_counts(runlog: pathlib.Path, names) -> dict:
    """The bar run log's red history, or {} when the log is absent or holds no bar line.

    A bar is a `p=gates`, `ev=once` line whose `run` value does not open PASS_RUN_PREFIX: a pass-leg
    run writes the same line over a filtered manifest, where only a declared leg can red, so it is
    skipped and adds to neither the bars, the reds nor the window's stamps. A leg named twice on one
    line counts once, and `fail_more` names no leg and adds nothing. `dropped` holds the failing
    names the manifest no longer carries.
    """
    if not runlog.is_file():
        return {}
    bars = red_bars = 0
    started, reds, dropped = [], {}, set()
    for line in runlog.read_text(encoding="utf-8", errors="replace").splitlines():
        kv = dict(f.split("=", 1) for f in line.split("\t") if "=" in f)
        if kv.get("p") != "gates" or kv.get("ev") != "once" or kv.get("run", "").startswith(PASS_RUN_PREFIX):
            continue
        bars += 1
        started.append(kv.get("started") or "-")
        failing = {v for k, v in kv.items() if _FAIL_KEY.match(k) and v}
        red_bars += bool(failing)
        for name in failing:
            if name in names:
                reds[name] = reds.get(name, 0) + 1
            else:
                dropped.add(name)
    if not bars:
        return {}
    return {"bars": bars, "red_bars": red_bars, "first": started[0], "last": started[-1],
            "reds": reds, "dropped": dropped}


def read_scope_reds(legs, reds: dict) -> dict:
    """`reds` with each row carrying `scope_of` credited the count of the leg it names, added to its
    own (TOOL-aNimbleMend-4). A scoped form runs because its parent redded, so the parent's count is
    its reason to run; the credit overstates it by the parent's reds the form does not grade. Every
    credit reads the counts as logged, so a form of a form gains one parent's and no more. A
    `scope_of` naming no manifest row is a Refusal.
    """
    names = {l["name"] for l in legs}
    out = dict(reds)
    for leg in legs:
        parent = leg.get("scope_of")
        if parent is None:
            continue
        if parent not in names:
            raise Refusal(f"`{leg['name']}` carries scope_of `{parent}`, a name no manifest row carries")
        credited = reds.get(leg["name"], 0) + reds.get(parent, 0)
        if credited:
            out[leg["name"]] = credited
    return out


def derive_scope_script(row: dict, troot: str, resolve):
    """The row's entry script, the first argv word carrying a `/` once the prefix token is resolved,
    which is the runner's `derive_leg_script` rule; None when no word carries one."""
    argv = row.get("argv")
    words = [resolve(a, troot) for a in argv] if isinstance(argv, list) else []
    return next((w for w in words if "/" in w), None)


def derive_scope_digest(child: dict, parent: dict, cases, troot: str, resolve):
    """The digest a proof row must carry for the pair to read proven, or None when either row has no
    entry script that reads. SHA-1 of a JSON object with sorted keys: both rows less
    DECLARATIVE_LEG_KEYS, the child's case entry, and the SHA-1 of each entry script with every CRLF
    folded to LF. The scripts are read from the working directory, the root for every caller.

    WHAT IT DOES NOT PIN: the two scripts' imports. A helper both legs call cannot change the subset
    relation; an import only one takes can, and it stays unseen until the proof is run again."""
    entries = []
    for row in (child, parent):
        script = derive_scope_script(row, troot, resolve)
        try:
            entries.append(hashlib.sha1(pathlib.Path(script).read_bytes().replace(b"\r\n", b"\n")).hexdigest())
        except (OSError, TypeError):
            return None
    body = {"child": {k: v for k, v in child.items() if k not in DECLARATIVE_LEG_KEYS},
            "parent": {k: v for k, v in parent.items() if k not in DECLARATIVE_LEG_KEYS},
            "cases": cases, "child_entry": entries[0], "parent_entry": entries[1]}
    return hashlib.sha1(json.dumps(body, sort_keys=True).encode()).hexdigest()


def read_scope_cases(home=HERE) -> dict:
    """The authored case list, {child leg name: its entry}; {} when the file is absent or malformed."""
    try:
        cases = json.loads((pathlib.Path(home) / SCOPE_CASES).read_bytes().decode("utf-8"))
    except (OSError, ValueError):
        return {}
    return cases if isinstance(cases, dict) else {}


def read_scope_record(home=HERE) -> dict:
    """The proof record, {child: its TAB fields}; {} when the file is absent or unreadable. A line of
    fewer than three fields is no row."""
    try:
        text = (pathlib.Path(home) / SCOPE_PROOF).read_bytes().decode("utf-8")
    except (OSError, ValueError):
        return {}
    rows = (line.split("\t") for line in text.splitlines() if line.strip() and not line.startswith("#"))
    return {f[0]: f for f in rows if len(f) >= 3}


def read_scope_proofs(legs, troot: str, resolve, home=HERE) -> dict:
    """{child: (True, parent name) | (False, a word of SCOPE_REASONS)} for every row carrying `scope_of`.

    `resolve` is the caller's prefix resolver, `resolve(spelled, troot)`, so no copy of one lives
    here. A pair is proven when its row in the proof record carries the digest `derive_scope_digest`
    computes now. Raises nothing on a missing or malformed record: every pair then reads
    `no proof row`, and its leg runs."""
    by = {l["name"]: l for l in legs}
    cases, record = read_scope_cases(home), read_scope_record(home)
    out = {}
    for leg in legs:
        parent = leg.get("scope_of")
        if parent is None:
            continue
        name = leg["name"]
        if not isinstance(parent, str) or parent not in by:
            out[name] = (False, "no parent row")
            continue
        if name not in cases:
            out[name] = (False, "no case entry")
            continue
        digest = derive_scope_digest(leg, by[parent], cases[name], troot, resolve)
        if digest is None:
            out[name] = (False, "no entry script")
        elif name not in record:
            out[name] = (False, "no proof row")
        elif record[name][2] != digest:
            out[name] = (False, "proof stale")
        else:
            out[name] = (True, parent)
    return out


def derive_key_fields(legs, troot: str, resolve, impure) -> tuple:
    """(rows, scope_error): one (scope, paths, keyspec) per manifest row, in manifest order, for the
    bar runner's manifest program, which appends them as its twelfth to fourteenth fields
    (TOOL-aLoweredFloor-12). `impure` is, by index, whether the runner's class reader read the row's
    `reads` as `impure,remote`, so that rule stays in the runner. `scope_error` is None, or the text
    `read_scope_proofs` raised, when every `scope_of` row reads `no proof was read`.

    scope    "" with no `scope_of`; the parent's index for a proven pair; "!" and a SCOPE_REASONS word
             for an unproven one. A proven child whose parent is itself a proven child gets "", so a
             form of a form runs rather than skip against a parent that may be skipped itself.
    paths    "" with no `reads.paths`, or `reads` read as impure; "!" and a PATHS_REASONS word, or the
             comma-joined resolved paths of a proven unguarded set.
    keyspec  the guard, else a proven set, then each argv word naming a regular file from the working
             directory, not empty and not absolute, joined by US (0x1f); "" when neither source is."""
    scope, scope_error = {}, None
    if any("scope_of" in l for l in legs):
        try:
            at = {l["name"]: i for i, l in enumerate(legs)}
            for child, (proven, said) in read_scope_proofs(legs, troot, resolve).items():
                scope[child] = str(at[said]) if proven else "!" + said
        except Exception as e:  # noqa: BLE001 - any raise reads as no proof, and the child runs
            scope_error = str(e)
            scope = {l["name"]: "!no proof was read" for l in legs if "scope_of" in l}
    scope = {c: "" if v.isdigit() and scope.get(legs[int(v)]["name"], "").isdigit() else v
             for c, v in scope.items()}
    kpaths = {}
    declaring = [l for i, l in enumerate(legs) if isinstance(l.get("reads"), dict)
                 and isinstance(l["reads"].get("paths"), list) and not impure[i]]
    if declaring:
        try:  # py_reads.py is gov's own and withheld from the payload, so an adopter reads no proof
            from py_reads import read_path_proofs  # noqa: PLC0415 - imported only when a row declares paths
            proofs = read_path_proofs(declaring, ".")
        except Exception:  # noqa: BLE001 - absent or raising, every declaring row is unproven
            proofs = {}
        for l in declaring:
            proven, why = proofs.get(l["name"], (False, "no proof reader"))
            if l.get("guard"):
                kpaths[l["name"]] = "!guarded"
            elif not proven:
                kpaths[l["name"]] = "!" + why
            else:
                kpaths[l["name"]] = ",".join(resolve(p, troot) for p in l["reads"]["paths"])
    rows = []
    for l in legs:
        paths = kpaths.get(l["name"], "")
        src = ",".join(resolve(g, troot) for g in l.get("guard", [])) or (paths if paths[:1] != "!" else "")
        words = [resolve(a, troot) for a in l["argv"]] if src else []
        keyspec = "\x1f".join([src.replace(",", "\x1f")] + [w for w in words if w[:1] not in ("", "/")
                                                             and os.path.isfile(w)]) if src else ""
        rows.append((scope.get(l["name"], ""), paths, keyspec))
    return rows, scope_error


def write_scope_record(rows: dict, home=HERE) -> None:
    """The proof record, rewritten whole: its header, then one TAB row per proven pair, sorted by child."""
    lines = ["# scope-proof.txt — the `scope_of` pairs a differential test has proven. TOOL-aLoweredFloor-6.",
             "#",
             "# GENERATED by `GOV_NODE=<tag> python <prefix>/run-gates/pass_legs.py --scope-prove <child>`.",
             "# Do not hand-edit: a row is fresh only while its digest is the one `derive_scope_digest`",
             "# computes now, and a bar skips the child of a fresh row while its parent executes.",
             "#",
             "# child TAB parent TAB digest TAB cases run TAB rows compared TAB node TAB date"]
    lines += ["\t".join(rows[k]) for k in sorted(rows)]
    (pathlib.Path(home) / SCOPE_PROOF).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path


def derive_scope_root() -> str:
    """The tool root the manifest's prefix token resolves to: this kit dir's parent, relative to the
    working directory, which is the root for every caller; absolute where the two sit on two drives."""
    return derive_rel_path(HERE.parent, pathlib.Path.cwd().resolve())


def check_scope_rows() -> int:
    """`--scope-check`: one line per row carrying `scope_of`, proven or unproven and why. Reads the
    working tree's bytes, so a dirty entry script reads stale; that says nothing about HEAD."""
    from measure_legs import resolve_prefix_token
    _text, legs = read_manifest()
    for child, (proven, said) in read_scope_proofs(legs, derive_scope_root(), resolve_prefix_token).items():
        print(f"scope: {child} · proven under {said}" if proven else f"scope: {child} · unproven · {said}")
    return 0


def run_scope_case(case: dict, root: str, head: str, argvs, bounds, rows_re, kill) -> dict:
    """One case in a fresh clone of `root` at `head`: its files planted and committed, the parent argv
    run, then the child's. -> {parent, child (exit statuses, or `timeout` for a leg past its bound),
    rows (the child's lines matching `rows_re`), missing (those no whole line of the parent equals),
    why ('' when the case holds)}.

    Every command it starts, the clone, its git calls and both legs, runs with every `GIT_` and every
    `GATE_` variable removed, so a caller's `GIT_DIR` reaches nothing inside the clone. A leg writes
    to a temporary file outside the clone; past its bound `kill` (the kit's `run_tree_kill`) takes its
    process tree and the file is read, so a descendant holding its output cannot hold the verb. A
    plant or append whose parent directory resolves outside the clone, or into its `.git`, is a
    Refusal before anything is written.

    The clone sits under the system temp directory and is removed either way; a descendant the kill
    missed can keep its files open, and the removal is then best effort."""
    tmp = tempfile.mkdtemp(prefix="scp")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GATE_"))}

    def run_git(*args):
        p = subprocess.run(["git", "-C", tmp, *args], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=env)
        if p.returncode != 0:
            raise Refusal(f"case `{case.get('name')}`: git {args[0]} failed in the scratch clone: "
                          f"{(p.stderr or p.stdout).strip()[:300]}")
        return p.stdout.strip()

    def run_leg(argv, bound):
        # OUTPUT THROUGH A FILE, NEVER A PIPE: regen.py's run_command measured why.
        with tempfile.TemporaryFile() as sink:
            proc = subprocess.Popen(argv, cwd=tmp, env=env, stdin=subprocess.DEVNULL, stdout=sink,
                                    stderr=subprocess.STDOUT,
                                    **({} if os.name == "nt" else {"start_new_session": True}))
            try:
                rc = proc.wait(timeout=bound)
            except subprocess.TimeoutExpired:
                kill(proc)
                rc = "timeout"
            sink.seek(0)
            return rc, sink.read().decode("utf-8", "replace").splitlines()

    def check_contained(rel, path):
        where = os.path.normcase(os.path.realpath(path.parent))
        top = os.path.normcase(os.path.realpath(tmp))
        git = os.path.join(top, os.path.normcase(".git"))
        if not (where == top or where.startswith(top + os.sep)) or where == git or where.startswith(git + os.sep):
            raise Refusal(f"case `{case.get('name')}` writes `{rel}` outside the clone's tracked tree")

    def remove_locked(func, path, _exc):  # git writes its objects read-only, which Windows will not unlink
        os.chmod(path, stat.S_IWRITE)
        func(path)

    try:
        clone = subprocess.run(["git", "clone", "-q", root, tmp], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", env=env)
        if clone.returncode != 0:
            raise Refusal(f"case `{case.get('name')}`: git clone failed: {clone.stderr.strip()[:300]}")
        if run_git("rev-parse", "HEAD") != head:  # a linked work tree's clone may open on another branch
            run_git("checkout", "-q", "-B", "scope-prove", head)
        for rel, text in (case.get("plant") or {}).items():
            path = pathlib.Path(tmp, rel)
            check_contained(rel, path)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(str(text).encode("utf-8"))
        for rel, text in (case.get("append") or {}).items():
            path = pathlib.Path(tmp, rel)
            check_contained(rel, path)
            with open(path, "ab") as fh:
                fh.write(str(text).encode("utf-8"))
        run_git("add", "-A")
        run_git("-c", "user.name=scope-prove", "-c", "user.email=scope-prove@invalid", "-c",
                "commit.gpgsign=false", "commit", "-q", "--no-verify", "--allow-empty", "-m",
                str(case.get("subject") or f"scope case {case.get('name')}"))
        parent_rc, parent_lines = run_leg(argvs[1], bounds[1])
        child_rc, child_lines = run_leg(argvs[0], bounds[0])
    finally:
        try:
            shutil.rmtree(tmp, onexc=remove_locked)
        except OSError as e:
            print(f"scope-prove: note — the scratch clone {tmp} was not removed: {e}", file=sys.stderr)
    rows = [l for l in child_lines if rows_re.search(l)]
    held = set(parent_lines)
    missing = [l for l in rows if l not in held]
    expect = case.get("expect") or []
    unseen = [s for s in expect if not any(s in l for l in rows)]
    why = ""
    if parent_rc == "timeout":
        why = "the parent ran past its ceiling"
    elif child_rc == "timeout":
        why = "the child ran past its ceiling"
    elif unseen:
        why = f"it plants nothing the child reports: no child row carries `{unseen[0]}`"
    elif expect and child_rc == 0:
        why = "the child is green over a planted violation"
    elif child_rc != 0 and parent_rc == 0:
        why = "the parent is green under a red child"
    elif missing:
        why = f"the parent lacks {len(missing)} row(s) the child prints"
    return {"parent": parent_rc, "child": child_rc, "rows": rows, "missing": missing, "why": why}


def run_scope_prove(child: str) -> int:
    """`--scope-prove <child>`: the pair's declared cases, each in a scratch clone at HEAD, and the
    pair's proof row written only when every case holds; a case that fails removes the row.

    A case holds when every `expect` string occurs in a child line matching the entry's `rows`, the
    child exits non-zero where `expect` is not empty, the parent exits non-zero wherever the child
    does, and every child line matching `rows` is a whole line of the parent's output. Both legs, the
    clone and its git calls run with every `GIT_` and every `GATE_` variable removed, and each leg is
    bounded by its row's `ceiling`: a leg past it has its process tree killed and fails the case on
    `the parent ran past its ceiling` or `the child ran past its ceiling`, before any other rule.

    A Refusal, nothing written, when the pair, its cases or `GOV_NODE` is missing, a planted path
    leaves the clone or names a `.git` component in any case or with trailing dots or spaces, or the
    manifest, the case file or either entry script differs from HEAD: the
    digest reads the working tree and the clone reads HEAD, so the two must agree.

    WHAT IT DOES NOT CHECK: any input but the declared cases; `rows` is read as a Python regular
    expression, which a plain ERE is; and a clone reads its own refs, so a check that reads the
    remote or a mainline merge-base may behave there as it does not in a work tree."""
    from measure_legs import derive_leg_argv, resolve_prefix_token
    import profile_bar
    from regen import run_tree_kill
    _text, legs = read_manifest()
    by = {l["name"]: l for l in legs}
    row = by.get(child)
    if row is None or not isinstance(row.get("scope_of"), str):
        raise Refusal(f"`{child}` is no manifest row carrying scope_of")
    parent = by.get(row["scope_of"])
    if parent is None:
        raise Refusal(f"`{child}` carries scope_of `{row['scope_of']}`, a name no manifest row carries")
    entry = read_scope_cases().get(child)
    cases = entry.get("cases") if isinstance(entry, dict) else None
    if not isinstance(cases, list) or not cases or not all(isinstance(c, dict) for c in cases):
        raise Refusal(f"`{child}` has no case entry in {SCOPE_CASES}, so there is nothing to prove it by")
    if not any(c.get("expect") for c in cases):
        raise Refusal(f"no case of `{child}` carries `expect`, so no case shows the child can red")
    try:
        rows_re = re.compile(entry.get("rows") or "")
    except (re.error, TypeError) as e:
        raise Refusal(f"the `rows` pattern of `{child}` does not compile: {e}")
    if not entry.get("rows"):
        raise Refusal(f"the case entry of `{child}` names no `rows` pattern, so every line would be a row")
    for case in cases:
        for rel in [*(case.get("plant") or {}), *(case.get("append") or {})]:
            parts = pathlib.PurePosixPath(str(rel).replace("\\", "/")).parts
            if not parts or str(rel).startswith(("/", "\\")) or ":" in str(rel) or ".." in parts \
                    or any(p.casefold().rstrip(". ") == ".git" for p in parts):
                raise Refusal(f"case `{case.get('name')}` plants `{rel}`, a path outside the clone's tracked tree")
    node = os.environ.get("GOV_NODE")
    if not node:
        raise Refusal("--scope-prove needs GOV_NODE set to the node the proof runs on; it is unset")
    troot = derive_scope_root()
    scripts = [derive_scope_script(r, troot, resolve_prefix_token) for r in (row, parent)]
    if None in scripts:
        raise Refusal(f"`{child}` or its parent names no entry script, so there are no bytes to pin")
    pinned = [str(resolve_manifest_path()), str(HERE / SCOPE_CASES), *scripts]
    top = subprocess.run(["git", "rev-parse", "--show-toplevel", "HEAD"], capture_output=True, text=True,
                         encoding="utf-8")
    dirty = subprocess.run(["git", "status", "--porcelain", "--", *pinned], capture_output=True, text=True,
                           encoding="utf-8")
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", *pinned], capture_output=True,
                             text=True, encoding="utf-8")
    if top.returncode != 0 or dirty.returncode != 0:
        raise Refusal(f"git could not read the tree the proof pins: {(top.stderr or dirty.stderr).strip()[:300]}")
    if dirty.stdout.strip() or tracked.returncode != 0:
        raise Refusal("the manifest, the case file or an entry script differs from HEAD, and the clone reads "
                      "HEAD — commit first: " + " ".join((dirty.stdout or tracked.stderr).split("\n")[:4]).strip())
    root, head = top.stdout.split("\n")[:2]
    digest = derive_scope_digest(row, parent, entry, troot, resolve_prefix_token)
    if digest is None:
        raise Refusal(f"an entry script of `{child}` or its parent does not read")
    bash, tried = profile_bar.resolve_bash("")
    if not bash:
        raise Refusal("no bash runs here, so no leg can start. Tried: " + ", ".join(tried))
    pybin = sys.executable.replace("\\", "/")
    # The runner's worker shape, so a leg resolves `bash` and its interpreter as it does under the bar.
    argvs = [[bash, "-c", 'exec "$@"', "scope-prove"] + derive_leg_argv(r, troot, pybin) for r in (row, parent)]
    bounds = [r["ceiling"] if isinstance(r.get("ceiling"), int) and not isinstance(r.get("ceiling"), bool)
              and r["ceiling"] > 0 else None for r in (row, parent)]
    compared, failed = 0, None
    for case in cases:
        got = run_scope_case(case, root, head, argvs, bounds, rows_re, run_tree_kill)
        compared += len(got["rows"])
        print(f"scope-prove: case {case.get('name')} · parent exit {got['parent']} · child exit {got['child']} · "
              f"{len(got['rows'])} child row(s), {len(got['missing'])} missing from the parent", flush=True)
        if got["why"]:
            failed = (case, got)
            break
    record = read_scope_record()
    if failed:
        if record.pop(child, None) is not None:
            write_scope_record(record)
        print(f"scope-prove: UNPROVEN {child} · case {failed[0].get('name')}: {failed[1]['why']}")
        for line in failed[1]["missing"]:
            print(f"  missing: {line}")
        return 1
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    record[child] = [child, parent["name"], digest, str(len(cases)), str(compared), node, today]
    write_scope_record(record)
    print(f"scope-prove: PROVEN {child} under {parent['name']} · {len(cases)} case(s), {compared} row(s) compared")
    return 0


def read_last_seconds(git_dirs) -> dict:
    """{leg: last seconds} over every `gate-ledger.tsv`; the row with the later ended-at wins.

    A linked worktree has run no bar of its own, and the common directory's ledger is the primary
    checkout's, so both are read.
    """
    best = {}
    for d in git_dirs:
        p = pathlib.Path(d) / "gate-ledger.tsv"
        if not p.is_file():
            continue
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            f = line.split("\t")
            try:
                seconds, ended = float(f[1]), int(f[4])
            except (IndexError, ValueError):
                continue
            if f[0] not in best or ended > best[f[0]][0]:
                best[f[0]] = (ended, seconds)
    return {name: v[1] for name, v in best.items()}


def resolve_git_dirs() -> list:
    out = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--path-format=absolute",
                          "--git-dir", "--git-common-dir"],
                         capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise Refusal("not a git work tree, so there is no run log to read")
    return [pathlib.Path(p) for p in out.stdout.split("\n") if p.strip()]


def check_pass_eligible(leg: dict, reds: dict, ceilings: dict) -> str:
    """The first reason `leg` is excluded from a pass, in EXCLUSIONS' order, or '' when none fits.

    `reds` is the evidence file's rows, {leg: (reds, last seconds or None)}, and `ceilings` the
    ceiling evidence, {leg: seconds}. The last-seconds half of `over-cap` exists because ceiling
    evidence can be stale low.
    """
    name = leg.get("name")
    if leg.get("chunk") == "selftests":
        return "selftest"
    if leg.get("subject") == "kit":
        return "kit-subject"
    if leg.get("chunk") == "e2e":
        return "e2e"
    if any(str(a).endswith(UNATTENDED_GATE) for a in leg.get("argv") or []):
        return "unattended-gate"
    if name not in reds:
        return "no-red"
    if name not in ceilings:
        return "unevidenced"
    last = reds[name][1]
    if ceilings[name] > PASS_LEG_CAP_SECONDS or (last is not None and last > PASS_LEG_CAP_SECONDS):
        return "over-cap"
    return ""


def check_pass_budget(legs, ceilings: dict) -> tuple:
    """(failures, lines) for the rows of `legs` carrying `pass_leg`, graded against the figures.

    `legs` is the manifest's rows and `ceilings` the cost rows, {leg: seconds}. `failures` are the
    findings, for stderr, and `lines` the warning and the summary, for stdout; a run with a failure
    prints no summary. One finding per leg, the first that fits: an excluded class, a leg the runner
    would hold, no cost row, over the cap. The cost is asked DIRECTLY, because the predicate answers
    `no-red` ahead of both cost reasons; its `over-cap` is kept for the last-seconds reading. The
    sum is every declared leg that has a cost row. Figures that contradict each other are a Refusal.

    WHAT IT DOES NOT CHECK: whether the list is the rule's own output, which is `--check`; and a
    cost row is the worst reading on record, on one node, with the legs run one after another.
    """
    budget, limit, cap = PASS_BUDGET_SECONDS, PASS_LIMIT_SECONDS, PASS_LEG_CAP_SECONDS
    if limit < budget or cap > budget:
        raise Refusal(f"the figures contradict each other: budget {budget}s, limit {limit}s, cap "
                      f"{cap}s — the limit may not be under the budget, nor the cap over it")
    declared = [l for l in legs if "pass_leg" in l]
    if not declared:
        return [], ["pass-budget: 0 leg(s) declared"]
    evidence = read_pass_evidence()
    reds = evidence[1] if evidence else {}
    failures, total = [], 0.0
    for leg in declared:
        name = leg["name"]
        cost = ceilings.get(name)
        total += cost or 0.0
        reason = check_pass_eligible(leg, reds, ceilings)
        if reason in ("selftest", "e2e", "unattended-gate"):
            why = f"it is of an excluded class, `{reason}`, which no pass runs"
        elif reason == "kit-subject":
            why = "the pass-leg runner would hold it, its subject being `kit`, and run nothing"
        elif cost is None:
            why = "it has no cost row in the ceiling evidence, so its seconds are unknown"
        elif cost > cap:
            why = f"its cost row, {cost:.1f}s, is over the {cap}s cap"
        elif reason == "over-cap":
            why = f"its last seconds are over the {cap}s cap, above its {cost:.1f}s cost row"
        else:
            continue
        failures.append(f"{name}: {why}")
    n = len(declared)
    if total > limit:
        failures.append(f"{n} declared leg(s) sum to {total:.1f}s, over the {limit}s limit "
                        f"(budget {budget}s)")
    if failures:
        return failures, []
    lines = []
    if total > budget:
        lines.append(f"pass-budget: WARN — {n} declared leg(s) sum to {total:.1f}s, over the "
                     f"{budget}s budget, inside the {limit}s limit")
    lines.append(f"pass-budget: {n} leg(s) declared, {total:.1f}s against a {budget}s budget and a "
                 f"{limit}s limit, cap {cap}s")
    return failures, lines


def derive_pass_legs(legs, reds: dict, ceilings: dict) -> list:
    """Every leg's verdict, ranked legs first in fill order, then the excluded in manifest order.

    Each entry is {name, verdict, reds, cost, score}; `cost` and `score` are None where unknown.
    Reads the manifest rows, the evidence rows and the ceiling evidence, and nothing else.
    """
    ranked, excluded = [], []
    for leg in legs:
        name = leg["name"]
        row = {"name": name, "verdict": check_pass_eligible(leg, reds, ceilings),
               "reds": reds[name][0] if name in reds else 0, "cost": ceilings.get(name),
               "score": None}
        if row["verdict"]:
            excluded.append(row)
        else:
            row["score"] = row["reds"] / max(row["cost"], 1.0)
            ranked.append(row)
    ranked.sort(key=lambda r: (-r["score"], r["cost"], r["name"]))
    spent = 0.0
    for row in ranked:
        if spent + row["cost"] <= PASS_BUDGET_SECONDS:
            spent += row["cost"]
            row["verdict"] = "selected"
        else:
            row["verdict"] = "over-budget"
    return ranked + excluded


def render_pass_field(text: str, selected) -> str:
    """The manifest's text with `"pass_leg": true` on exactly the `selected` rows, edited as TEXT.

    The file is hand-formatted and a JSON re-dump would rewrite every row. Every `pass_leg` line is
    dropped, and a selected row gains one directly after its `"name"` line, which opens every row.
    A Refusal unless the result parses to the old rows with only `pass_leg` keys differing.
    """
    out = []
    for line in text.split("\n"):
        if _FIELD_LINE.match(line):
            continue
        out.append(line)
        m = _NAME_LINE.match(line)
        if m and json.loads(m.group(1)) in selected:
            out.append('    "pass_leg": true,')
    new = "\n".join(out)
    try:
        after = json.loads(new)
    except ValueError as e:
        raise Refusal(f"the edited manifest would not parse ({e}); a `pass_leg` line typed as a "
                      f"row's last key leaves a trailing comma, so remove it by hand")

    def remove_pass_field(rows):
        return [{k: v for k, v in r.items() if k != "pass_leg"} for r in rows]

    before = json.loads(text)
    declared = {r["name"] for r in after if r.get("pass_leg") is True}
    if remove_pass_field(after) != remove_pass_field(before) or declared != {r["name"] for r in before} & set(selected) \
            or any("pass_leg" in r and r["pass_leg"] is not True for r in after):
        raise Refusal("the edit would change more than the `pass_leg` field of the selected rows")
    return new


def derive_state() -> tuple:
    """(manifest text, verdict rows, selected names, evidence-or-None) from tracked files alone."""
    text, legs = read_manifest()
    evidence = read_pass_evidence()
    reds = evidence[1] if evidence else {}
    names = {l["name"] for l in legs}
    for stale in sorted(set(reds) - names):
        print(f"pass-legs: note — the evidence names `{stale}`, which the manifest no longer "
              f"carries", file=sys.stderr)
    rows = derive_pass_legs(legs, reds, read_ceilings())
    return text, legs, rows, [r["name"] for r in rows if r["verdict"] == "selected"], evidence


def render_summary(rows) -> str:
    chosen = [r for r in rows if r["verdict"] == "selected"]
    return (f"pass-legs: {len(chosen)} declared, {sum(r['cost'] for r in chosen):.1f}s of "
            f"{PASS_BUDGET_SECONDS}s")


def cmd_apply() -> int:
    # Like is compared with like (TOOL-aNimbleMend-15): `text` is the manifest with LF line ends, so a
    # CRLF checkout is no difference, and a real one is written back in the file's own line ending.
    text, _legs, rows, selected, evidence = derive_state()
    new = render_pass_field(text, selected)
    if new != text:
        p = resolve_manifest_path()
        if b"\r\n" in p.read_bytes():
            new = new.replace("\n", "\r\n")
        p.write_bytes(new.encode("utf-8"))
    print(render_summary(rows) if evidence else "pass-legs: not derived, no evidence file")
    return 0


def cmd_check() -> int:
    text, legs, rows, selected, evidence = derive_state()
    declared = [l["name"] for l in legs if "pass_leg" in l]
    bad = [f"`{n}` carries a pass_leg field the rule does not give it"
           for n in declared if n not in selected]
    bad += [f"`{n}` is selected and carries no pass_leg field" for n in selected if n not in declared]
    if not bad and render_pass_field(text, selected) != text:
        bad.append("the manifest's bytes differ from what --apply writes")
    if bad:
        for b in bad:
            print(f"pass-legs: {b}")
        print("pass-legs: the field is derived, never typed — run `pass_legs.py --apply`")
        return 1
    print(render_summary(rows) if evidence else "pass-legs: not derived, no evidence file")
    return 0


def cmd_report() -> int:
    _text, _legs, rows, _selected, evidence = derive_state()
    if not evidence:
        print("pass-legs: not derived, no evidence file")
    elif evidence[0]:
        print("# window\t" + "\t".join(evidence[0]))
    print("verdict\treds\tcost\tscore\tleg")
    for r in rows:
        cost = "-" if r["cost"] is None else f"{r['cost']:.1f}"
        score = "-" if r["score"] is None else f"{r['score']:.4f}"
        print(f"{r['verdict']}\t{r['reds']}\t{cost}\t{score}\t{r['name']}")
    return 0


def cmd_budget() -> int:
    _text, legs = read_manifest()
    failures, lines = check_pass_budget(legs, read_ceilings())
    for f in failures:
        print(f"PASS-BUDGET FAILED — {f}", file=sys.stderr)
    for line in lines:
        print(line)
    return 1 if failures else 0


def cmd_figures() -> int:
    sys.stdout.reconfigure(newline="\n")  # a shell `read` would keep a CR on the last field
    print(f"{PASS_BUDGET_SECONDS:d}\t{PASS_LIMIT_SECONDS:d}\t{PASS_LEG_CAP_SECONDS:d}")
    return 0


def cmd_write() -> int:
    node = os.environ.get("GOV_NODE")
    if not node:
        raise Refusal("--write needs GOV_NODE set to the node whose run log is read; it is unset, "
                      "and a default would attribute this window to a machine that did not run it")
    _text, legs = read_manifest()
    read_scope_reds(legs, {})  # an unknown scope_of refuses before the log is read or a byte written
    git_dir, common = resolve_git_dirs()
    runlog = common / "runlog" / "gates.log"
    log = read_red_counts(runlog, {l["name"] for l in legs})
    if not log:
        print(f"pass-legs: DEAD PROBE — {runlog} is absent or holds no bar line, so there is no "
              f"red history to rank by. Nothing was written.", file=sys.stderr)
        return 1
    log["reds"] = read_scope_reds(legs, log["reds"])
    last = read_last_seconds([git_dir, common])
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    lines = ["# pass-leg-evidence.txt — recorded reds per gate leg, TRACKED so the pass-leg rule can read it.",
             "#",
             "# GENERATED by `GOV_NODE=<tag> python <prefix>/run-gates/pass_legs.py --write` from this",
             "# node's bar run log and gate ledgers. Do not hand-edit. A write replaces every row: the",
             "# file is one node's window and is not monotone.",
             "#",
             "# window TAB bars read TAB first bar's started TAB last bar's started TAB node TAB date",
             "# leg TAB reds TAB last seconds, or -",
             "# A row carrying `scope_of` holds its own reds plus those of the leg it names.",
             "\t".join(["# window", str(log["bars"]), log["first"], log["last"], node, today])]
    for name in sorted(log["reds"]):
        lines.append(f"{name}\t{log['reds'][name]}\t{last[name]:.1f}" if name in last
                     else f"{name}\t{log['reds'][name]}\t-")
    EVIDENCE.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"pass-legs: wrote {len(log['reds'])} row(s) from {log['bars']} bar(s), {log['red_bars']} "
          f"of them red; {len(log['dropped'])} failing name(s) the manifest no longer carries "
          f"were dropped")
    return cmd_apply()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="The pass-leg declaration, derived from recorded reds.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_const", dest="verb", const=cmd_write,
                   help="distil this node's run log and ledgers into the evidence file, then apply")
    g.add_argument("--apply", action="store_const", dest="verb", const=cmd_apply,
                   help="write the pass_leg field onto the manifest from tracked files")
    g.add_argument("--check", action="store_const", dest="verb", const=cmd_check,
                   help="exit 1 unless the manifest is what --apply would write")
    g.add_argument("--report", action="store_const", dest="verb", const=cmd_report,
                   help="one line per leg: verdict, reds, cost, score, name")
    g.add_argument("--budget", action="store_const", dest="verb", const=cmd_budget,
                   help="exit 1 when the declared legs break the budget gate's limits")
    g.add_argument("--figures", action="store_const", dest="verb", const=cmd_figures,
                   help="the budget, the limit and the cap as one tab-separated line")
    g.add_argument("--scope-check", action="store_const", dest="verb", const=check_scope_rows,
                   help="one line per scope_of row: proven under its parent, or unproven and why")
    g.add_argument("--scope-prove", metavar="CHILD",
                   help="run the pair's cases in scratch clones and write its proof row when all hold")
    try:
        args = ap.parse_args()
        if args.scope_prove is not None:
            return run_scope_prove(args.scope_prove)
        verb = args.verb
        # NO MANIFEST BESIDE THE KIT IS THE NOT-DERIVED STATE, green and said (TOOL-aNimbleMend-15). A
        # fresh install holds none until its first leg is wired, and the staged row of this kit's
        # descriptor runs --check in every bar's preflight, so a refusal here stopped an adopter's bar
        # from starting. A path GATE_LEGS names is the caller's claim, and its absence still refuses.
        # WHAT THIS DOES NOT CHECK: that a manifest SHOULD exist; the bar runner refuses one it cannot read.
        if verb in (cmd_apply, cmd_check) and not os.environ.get("GATE_LEGS")                 and not resolve_manifest_path().exists():
            print(f"pass-legs: not derived, no leg manifest at {resolve_manifest_path().as_posix()}")
            return 0
        return verb()
    except Refusal as e:
        print(f"pass-legs: REFUSED — {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
