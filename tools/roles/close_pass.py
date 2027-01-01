#!/usr/bin/env python3
"""close_pass.py — one command closes a builder's pass (TOOL-aStraightErrand-1).

    python close_pass.py <pass file> --build <slug> --unit <id>

The pass file is one JSON object, read as UTF-8: `subject`, one line naming the unit, `body`, and `files`, the
repo-relative paths of the change; and optionally `grown`, why a shell file grew, `acceptance`, a list of ACCEPTANCE_KEYS
entries, and `deviations`, a list of DEVIATION_KEYS entries. It runs in the repository at the working directory. In order:
unstage what an earlier run of this pass file staged and `files` no longer lists; stage `files` by name; take back each
widen an earlier run made and HEAD does not hold, its record and its row; widen the `shell-role` row of each shell file
that grew; write the acceptance ledger; write one deviation record per entry through the record door; remove a record an
earlier run wrote that no entry asks for and HEAD does not hold; stage what was written; run the playbook kit's two checks
over the staged files; and, with no fault, render the codebase map where a file outside the memory tree is staged, stage
its generated folder, and its README where the renderer wrote it, and commit through the hooks. Each act is the owning
kit's program, run as an argument list, and a step after a fault still runs, the render and the commit apart, so one
answer carries every fault. A step whose kit or population is not installed is one `note:` line.

    exit 0  `committed <sha>`, then one line per file of the commit, then the notes, a hook's RELAYED lines among them
    exit 1  `not committed`, then one line per fault, a refusing hook's output cut to its last list
    exit 2  the usage, or every defect of the pass file; nothing was written
    exit 3  `still going: run the same line again`

THE JOIN. Beside the pass file, `.mark` says by its modification time that a run is alive, `.log` holds every child's
command, exit and output, and `.state.json` the records written and the last answer. The state belongs to one repository
root, build and unit, which it names, so the path may be used again: a call for another starts from an empty state, and a
later pass of the same unit writes a ledger of its own. A call that finds a fresh mark starts nothing: it waits up to
JOIN_S for the answer, under the 180 s (PINNED, TOOL-aStraightErrand-1) after which Claude Code moves a sub-agent's
command to the background, and prints it. With no fresh mark a kept commit is printed again while HEAD holds it and its
files are unchanged. A kept fault is printed again only where no call has printed it within JOIN_S of its start, and then
ends in REPLAYED, since the fix may lie in a file neither the pass file nor `files` names. Any other call starts anew.

WHAT IT DOES NOT CHECK: that an observation or a deviation is true; that `files` names every path the change touched; or
that the index held nothing else, since the commit takes the whole index, as a commit by hand does, and the answer lists
what it took. The map is rendered from the work tree, so it may name another agent's file that the commit does not hold.
Two calls that take over one dead run's mark in the same instant can both start. A unit whose state another unit's call
replaced has lost its list, so the records its faulted run wrote stay beside the ones its rerun writes.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys
import threading
import time

sys.dont_write_bytecode = True
KIT_DIR = pathlib.Path(__file__).absolute().parent
sys.path.insert(0, str(KIT_DIR))
import roles_lib as lib  # noqa: E402  (the kit's own library, beside this file)

#: Seconds: between two refreshes of the mark, the age a mark stops being fresh at, a joining call's wait, between two of
#: its looks, and one whole run, so a hung hook cannot hold the mark fresh for ever.
BEAT_S, FRESH_S, JOIN_S, LOOK_S, RUN_S = 5, 30, 150, 1, 45 * 60
STILL_GOING = "still going: run the same line again"
ACCEPTANCE_KEYS = ("criterion", "token", "observed")
#: Each deviation key and the record field it fills, `title` the record's title.
DEVIATION_KEYS = {"title": None, "departs": "Departs from", "before": "Before", "after": "After", "reason": "Reason",
                  "evidence": "Evidence", "risk": "Risk"}
PASS_KEYS = ("subject", "body", "files", "grown", "acceptance", "deviations")
#: A line of the playbook kit's two checks that is a fault, and one saying a list it reads was never seeded.
RED_LINE_RE = re.compile(r"red · |positional · (?:unlisted|stale|listed|pin|symbol|producer(?: stale| listed)?) · |refused")
NO_LIST_RE = re.compile(r"/project/\S+ is absent")
#: A hook's line that says why it refuses, and the most characters of its output an answer carries.
REFUSING_RE = re.compile(r"\b(?:refus(?:ed|es|ing)|fail(?:ed|s))\b", re.I)
REFUSAL_MAX = 6000
#: What gov's pre-commit hook prints: the head of its last list, an entry whose own lines stand above it, its line prefix.
LIST_HEAD, ABOVE_ENTRY, HOOK_PREFIX = "REFUSED", "its own lines are above", "pre-commit: "
#: What opens a line of the commit-msg hook and of the check it runs; the answer of a commit that stands carries each as a
#: note, since such a line says what was let through or never asked, and the log alone would hold it.
RELAYED = ("unattended: --check-commit ", "commit-msg: ")
#: The first line of an extensionless shell file, as the `shell-role` population's own `sh_hygiene.py#SHELL_SHEBANG` has it.
SHELL_SHEBANG = re.compile(rb"\A#![^\n]*?[/ \t](?:ba|da|k|z)?sh(?:[ \t\r]|\Z)")
#: Closes a kept fault that no run of this call or of one it joined has just made.
REPLAYED = "note: nothing was run: this is the answer an earlier run left; the same line run again starts anew"


class RunCut(Exception):
    """The run passed RUN_S; its text names the step it was cut in."""


def read_pass_file(path, unit, risks):
    """`(data, raw, defects)`: the pass file's object and bytes, and every defect it has, one line each. `risks` is the
    deviation kind's closed `Risk` set, which its owner, `build_records.KINDS`, hands over."""
    try:
        raw = path.read_bytes()
        data = json.loads(raw.decode("utf-8-sig"))
    except (OSError, ValueError) as exc:
        return None, b"", ["the pass file does not read as UTF-8 JSON: %s" % exc]
    if not isinstance(data, dict):
        return None, raw, ["the pass file is no JSON object"]
    bad = ["unknown key %r; the keys are %s" % (k, ", ".join(PASS_KEYS)) for k in data if k not in PASS_KEYS]
    for key in ("subject", "body"):
        if not isinstance(data.get(key), str):
            bad.append("%s is missing, or is no text" % key)
    subject = data.get("subject")
    if isinstance(subject, str) and (len(subject.splitlines()) != 1 or not re.search(
            r"(?<![\w-])%s(?![\w-])" % re.escape(unit), subject)):
        bad.append("subject is one line naming the unit %s" % unit)
    if "grown" in data and not (isinstance(data["grown"], str) and data["grown"].strip()):
        bad.append("grown is text that says something")
    files = data.get("files")
    if not isinstance(files, list) or not files:
        bad.append("files is a list of at least one path")
    for f in files if isinstance(files, list) else ():
        if not isinstance(f, str) or not f.strip() or "\\" in f or re.match(r"/|[A-Za-z]:", f) or ".." in f.split("/"):
            bad.append("files holds %r, which is no path relative to the repository root" % (f,))
    for key, wanted in (("acceptance", ACCEPTANCE_KEYS), ("deviations", tuple(DEVIATION_KEYS))):
        entries = data.get(key, [])
        if not isinstance(entries, list):
            bad.append("%s is no list" % key)
            continue
        for n, entry in enumerate(entries, 1):
            if not isinstance(entry, dict):
                bad.append("%s %d is no object" % (key, n))
                continue
            bad += ["%s %d: %s is missing, or is no text" % (key, n, k) for k in wanted
                    if not (isinstance(entry.get(k), str) and entry[k].strip())]
            bad += ["%s %d: unknown key %r" % (key, n, k) for k in entry if k not in wanted]
            risk = entry.get("risk")
            if key == "deviations" and isinstance(risk, str) and risk.strip() and risk not in risks:
                bad.append("%s %d: risk %r is outside %s" % (key, n, risk, ", ".join(risks)))
    return data, raw, bad


def derive_input_key(root, raw, files):
    """The hash of the pass file's bytes and of each listed file's, an absent file hashed as absent."""
    said = hashlib.sha256(raw)
    for f in files:
        path = root / f
        said.update(("\0%s\0" % f).encode("utf-8"))
        said.update(hashlib.sha256(path.read_bytes()).digest() if path.is_file() else b"absent")
    return said.hexdigest()


def read_state(path):
    """The state file's object; an empty one where it is absent or does not read, so the run starts anew."""
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def write_state(path, state):
    """Replace the state file whole, so no reader sees half of one."""
    held = path.with_name("%s.%d.tmp" % (path.name, os.getpid()))
    held.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    os.replace(held, path)


def read_mark_age(mark):
    """Seconds since the mark was refreshed; infinite where there is none."""
    try:
        return time.time() - mark.stat().st_mtime
    except OSError:
        return float("inf")


def write_mark(mark):
    """True where this call made the mark, by an exclusive create after a dead run's is taken out."""
    # ponytail: two calls over one dead mark can both win in the same instant; a lock file per takeover if that is ever seen
    if read_mark_age(mark) >= FRESH_S:
        mark.unlink(missing_ok=True)
    try:
        with open(mark, "x", encoding="utf-8") as fh:
            fh.write("%d\n" % os.getpid())
    except FileExistsError:
        return False
    return True


def derive_kept_answer(root, state, raw, files, joined):
    """The last run's `[exit, lines]` where it still answers this call, else None: a commit HEAD still holds, the pass file
    unchanged and no listed file differing from it; or a fault, the input key unchanged, that this call `joined` the run of,
    or that no call has printed, which then ends in REPLAYED."""
    held = state.get("answer")
    if not held:
        return None
    if held["exit"] == 0:
        same = state["pass"] == hashlib.sha256(raw).hexdigest() and all(
            lib.run_bounded(["git", "--literal-pathspecs", *argv], str(root), lib.CODE_BOUND_S)[0] == 0
            for argv in (("merge-base", "--is-ancestor", held["sha"], "HEAD"), ("diff", "--quiet", held["sha"], "--", *files)))
    else:
        same = (joined or not held["shown"]) and held["key"] == derive_input_key(root, raw, files)
    return [held["exit"], held["lines"] + ([] if joined or held["exit"] == 0 else [REPLAYED])] if same else None


def check_shell_source(path):
    """True for a file the `shell-role` population counts: a `.sh`, or an extensionless one opening with a shell shebang."""
    if not path.is_file() or "." in path.name:
        return path.is_file() and path.name.endswith(".sh")
    with open(path, "rb") as fh:
        return bool(SHELL_SHEBANG.match(fh.readline().rstrip(b"\n")))


def check_state_record(path, memory_root, build, unit):
    """True where `path`, taken from a state file, is a record of this unit in this build's `build/` folder, read as text:
    the name holds no separator, so neither a `..` nor another folder passes."""
    folder, _, name = path.rpartition("/") if isinstance(path, str) else ("", "", "")
    return folder == "%s/builds/%s/build" % (memory_root, build) and bool(
        re.fullmatch(r"\d{4}-\d\d-\d\d-build-%s-[\w.-]+\.md" % re.escape(unit), name))


def derive_ledger_path(root, memory_root, build, unit):
    """The repo-relative path of the unit's next acceptance ledger, `<n>` the next number none of its records holds."""
    folder = "%s/builds/%s/build" % (memory_root, build)
    taken = [re.match(r"\d{4}-\d\d-\d\d-build-%s-(\d+)-" % re.escape(unit), p.name) for p in (root / folder).glob("*.md")]
    return "%s/%s-build-%s-%d-acceptance-ledger.md" % (
        folder, datetime.date.today().isoformat(), unit, 1 + max([int(m.group(1)) for m in taken if m], default=0))


def write_ledger(path, unit, entries):
    """The acceptance ledger at `path`, in the grammar of HYGIENE's "Acceptance ledger", each value on one line."""
    lines = ["# %s — acceptance ledger" % unit, "", "**Serves:** log %s" % unit, "**Caused-by:** %s" % unit, "",
             "**Evidences:** %s" % unit]
    lines += ["- %s — `%s` — %s" % tuple(" ".join(e[k].replace("`", "" if k == "token" else "`").split())
                                         for k in ACCEPTANCE_KEYS) for e in entries]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def render_message(subject, body, unit, trailer):
    """The commit message: the subject, the body, then one trailer block, the charter's line last where there is one."""
    block = "\n".join(ln for ln in ("Pass: %s" % unit, trailer) if ln)
    return "\n\n".join(part for part in (subject.strip(), body.strip(), block) if part) + "\n"


def derive_refusal(out):
    """A refused commit's output cut to its last list of faults. Where an entry of that list says only that its own
    lines are above, the refusing lines above it come first, each with the three after it. With no list the pre-commit
    hook passed, so the refusing lines after its last line are the answer, else the tail."""
    lines = out.splitlines()
    listed = max((i for i, ln in enumerate(lines) if LIST_HEAD in ln), default=None)
    if listed is None:
        above, cut = lines[max((i + 1 for i, ln in enumerate(lines) if ln.startswith(HOOK_PREFIX)), default=0):], []
    else:
        above, cut = lines[:listed], lines[listed:]
    held = []
    if listed is None or any(ABOVE_ENTRY in ln for ln in cut):
        for i, line in enumerate(above):
            if REFUSING_RE.search(line):
                held += [k for k in range(i, min(i + 4, len(above))) if k not in held]
    return "\n".join([above[k] for k in held] + cut or lines)[-REFUSAL_MAX:]


def run_pass(root, data, build, unit, state, log, save):
    """`(exit, lines, sha)` of one run of the acts the module's docstring lists. `state["records"]` holds what this unit's
    runs of the pass file wrote and HEAD does not yet hold, and `save` keeps it after each write, so a run that dies leaves
    its successor the list."""
    import commit_trailers  # the memory-tree kit, on the path `main` put it on
    import legacy_ledger
    trees = lib.resolve_kit_dir("memory-tree", "gov_record.py", KIT_DIR)
    memory_root = lib.read_conf_key(root / ".memory-tree.conf", "MEMORY_ROOT")
    records = state["records"]
    faults, notes, ends = [], [], time.monotonic() + RUN_S
    git = ("git", "--literal-pathspecs")

    def run_step(*argv, sent=None):
        """`(status, output)` of one child, logged whole; RunCut where the run's bound falls inside it."""
        began = time.monotonic()
        status, out, _err = lib.run_bounded([str(a) for a in argv], str(root), max(ends - began, 0.01), merge=True, stdin=sent,
                                            env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        log.write("$ %s\nexit %s · %.1f s\n%s\n" % (" ".join(map(str, argv)), status, time.monotonic() - began, out))
        log.flush()
        if status == "TIMEOUT":
            raise RunCut("the run passed its %d s and was cut in the step `%s`" % (
                RUN_S, " ".join(pathlib.Path(str(a)).name for a in argv if a not in (git[1], sys.executable))[:80]))
        return status, out.strip()

    def write_stage(paths):
        rc, out = run_step(*git, "add", "--", *paths) if paths else (0, "")
        if rc:
            faults.append("git add did not stage %s: %s" % (", ".join(paths), out))

    def read_staged():
        """`(names, why)`: every path the index holds a change of, a rename as both of its paths."""
        rc, out = run_step(*git, "diff", "--cached", "--name-only", "--no-renames", "-z")
        return ([], "git diff --cached: %s" % out) if rc else ([p for p in out.split("\0") if p], "")

    def check_in_head(path):
        return run_step(*git, "cat-file", "-e", "HEAD:" + path)[0] == 0

    def remove_record(path):
        """True once `path`, a record an earlier run wrote, is out of the index and the disk, or where HEAD holds it."""
        if not check_in_head(path):
            rc, out = run_step(*git, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", path)
            if rc:
                faults.append("%s, which no entry asks for now, could not be unstaged: %s" % (path, out))
                return False
            (root / path).unlink(missing_ok=True)
        return True

    def write_row_back(home, key):
        """Put the row of `key` in `home` back to HEAD's, or take it out where HEAD has none; every other row stays."""
        rc, out = run_step(*git, "show", "HEAD:" + home)
        rows = (root / home).read_text(encoding="utf-8").rstrip("\n").split("\n")
        at = next((i for i, ln in enumerate(rows) if ln.startswith(key + "\t")), len(rows))
        rows[at:at + 1] = [ln for ln in out.split("\n") if ln.startswith(key + "\t")] if rc == 0 else []
        (root / home).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")

    files, held = list(dict.fromkeys(data["files"])), []
    dropped = [p for p in records["staged"] if p not in files]
    if dropped:   # an earlier run of this pass file staged them, and it lists them no more
        rc, out = run_step(*git, "reset", "-q", "--", *dropped)
        if rc:
            faults.append("git reset did not unstage %s: %s" % (", ".join(dropped), out))
        else:
            records["staged"] = [p for p in records["staged"] if p in files]
            save()
    for f in files:
        if (root / f).is_dir():
            faults.append("%s is a folder; list its files" % f)
        elif os.path.lexists(root / f) or run_step(*git, "ls-files", "--error-unmatch", "--", f)[0] == 0:
            held.append(f)
        elif not check_in_head(f):
            faults.append("%s does not exist, and is no deletion git knows" % f)
    before = read_staged()[0]
    records["staged"] = list(dict.fromkeys([*records["staged"], *(f for f in held if f not in before)]))
    save()
    write_stage(held)

    shells, home, raised = [f for f in files if check_shell_source(root / f)], None, []
    if shells or records["widened"]:
        try:
            home = next((r.home for r in legacy_ledger.read_registrations(str(root)) if r.population == "shell-role"), None)
        except ValueError as exc:
            shells = []
            faults.append("the ledger registrations do not read: %s" % exc)
        if home is None or legacy_ledger.read_home_state(root / home) != "armed":
            home = None
            if shells:
                notes.append("no shell-role population is seeded here, so no row was widened")
    if home:   # each widen of an earlier run is taken back and made anew, so a dropped file or a mended reason leaves none
        for f, record in list(records["widened"]):
            if not check_in_head(record):
                write_row_back(home, f)
                write_stage([home])   # at once, so a run that dies here leaves no raised row in the index
            if remove_record(record):
                records["widened"].remove([f, record])
                save()
    for f in shells if home else ():
        rc, out = run_step(sys.executable, trees / "ratchet.py", "widen", "shell-role", "--key", f, "--reason",
                           " ".join(data.get("grown", data["subject"]).split()), "--unit", unit)
        wrote = re.search(r"^widened · shell-role · (.+) · \d+ keys$", out, re.M)
        if wrote:
            records["widened"].append([f, wrote.group(1)])
            raised += [wrote.group(1), home]
            save()
        elif rc == 0 or not re.search(r", at or below its row's |measures no row for ", out):
            faults.append("widen %s: %s" % (f, out))

    kept = []
    if data.get("acceptance"):
        records["ledger"] = records["ledger"] or derive_ledger_path(root, memory_root, build, unit)
        save()
        write_ledger(root / records["ledger"], unit, data["acceptance"])
        kept.append(records["ledger"])
    for entry in data.get("deviations", ()):
        said = {k: " ".join(v.split()) for k, v in entry.items()}
        fields = {**{field: said[k] for k, field in DEVIATION_KEYS.items() if field},
                  "Hand-off": "spec-to-code", "Cause": "builder discovery", "Follow-through": "usage spec-revised",
                  "Approver": "author, the gov-builder pass of %s under build.divergence proceed-recorded" % build}
        rc, out = run_step(sys.executable, trees / "gov_record.py", "new", "deviation", "--build", build, "--unit", unit,
                           "--caused-by", unit, "--title=" + said["title"],
                           *("--field=%s=%s" % kv for kv in fields.items()))
        wrote = re.search(r"^(wrote|exists) (.+) key \S+$", out, re.M)
        if rc or not wrote:
            faults.append("deviation %r: %s" % (said["title"], out))
            continue
        kept.append(wrote.group(2))
        if wrote.group(1) == "wrote":
            records["deviations"].append(wrote.group(2))
            save()

    for old in [p for p in [*records["deviations"], records["ledger"]] if p and p not in kept]:
        if remove_record(old):
            records["deviations"] = [p for p in records["deviations"] if p != old]
            records["ledger"] = None if records["ledger"] == old else records["ledger"]
            save()
    write_stage(list(dict.fromkeys([*kept, *raised])))

    staged, why = read_staged()
    if not staged:
        faults.append(why or "nothing is staged: the listed files match HEAD, which is `%s`"
                      % run_step("git", "log", "-1", "--format=%h %s")[1])
    graded, missing = [p for p in staged if (root / p).is_file()], []
    for script, verb in (("positional.py", ("check",)), ("writing_practice.py", ("check", "pinned-facts"))):
        try:
            path = lib.resolve_kit_dir("playbook", script, KIT_DIR) / script
        except LookupError:
            missing.append(script)
            continue
        for i in range(0, len(graded), 100):   # a command line is bounded on Windows
            rc, out = run_step(sys.executable, path, *verb, *graded[i:i + 100])
            if rc and NO_LIST_RE.search(out):
                notes.append("%s %s was left out: its list is not seeded here" % (script, " ".join(verb)))
                break
            if rc:
                lines = [ln for ln in out.splitlines() if ln.strip()]
                faults += [ln for ln in lines if RED_LINE_RE.search(ln)] or lines[-5:] or ["%s exited %s" % (script, rc)]
    if missing:
        notes.append("no playbook kit holds %s, so its checks were left out" % " or ".join(missing))

    if not faults and any(not p.startswith(memory_root + "/") for p in staged):
        conf = root / ".codebase-map.conf"
        base = conf.is_file() and lib.read_conf_key(conf, "MAP_ROOT") or "memory/map"   # `map_lib.load_conf`'s own default
        try:
            renderer = lib.resolve_kit_dir("codebase-map", "gen_map.py", KIT_DIR) / "gen_map.py"
        except LookupError:
            renderer = None
        if renderer is None or not (root / base / "generated").is_dir():
            notes.append("no codebase map is installed here, so none was rendered")
        else:   # the commit hook renders it only where the work tree holds nothing the commit does not
            rc, out = run_step(sys.executable, renderer, "--write")
            if rc:
                faults.append("gen_map.py --write exited %s: %s" % (rc, " · ".join(out.splitlines()[-5:])))
            else:   # the README by the renderer's own word: a rerun finds it rendered already, and an authored one is not ours
                made = [base + "/generated"]
                made += [base + "/README.md" for ln in out.splitlines() if re.match(r"wrote .*[\\/]README\.md$", ln)]
                records["staged"] += made
                save()
                write_stage(made)

    if not faults:
        try:
            trailer, why = commit_trailers.read_charter_trailer(lib.resolve_charter_path(root))
        except lib.RolesError as exc:
            trailer, why = "", str(exc)
        if why:
            notes.append("the message carries no charter trailer: %s" % why)
        rc, out = run_step("git", "commit", "-q", "-F", "-", sent=render_message(data["subject"], data["body"], unit, trailer))
        if rc:
            faults.append(derive_refusal(out) or "git commit exited %s and said nothing" % rc)
        else:
            notes += [ln for ln in out.splitlines() if ln.startswith(RELAYED)]
    tail = ["note: %s" % n for n in notes]
    if faults:
        return 1, ["not committed", *("- " + f for f in faults), *tail], None
    sha = run_step("git", "rev-parse", "HEAD")[1]
    # HEAD holds them now, and a changed pass file's run drops the ledger. `widened` stays: the next run drops each entry
    # HEAD holds, and after a reset it is the only word of the rows to take back.
    records.update(deviations=[], staged=[])
    names = run_step("git", "show", "--name-only", "--format=", "-z", sha)[1]
    return 0, ["committed %s" % sha, *(p for p in names.split("\0") if p), *tail], sha


def main(argv=None):
    ap = argparse.ArgumentParser(prog="close_pass.py", description="Close one build pass: records, checks and commit.")
    ap.add_argument("pass_file", help="the pass file, one JSON object")
    ap.add_argument("--build", required=True, help="the build's slug")
    ap.add_argument("--unit", required=True, help="the unit's id")
    a = ap.parse_args(argv)
    top, why = lib.run_slot_reader(["rev-parse", "--show-toplevel"], os.getcwd(), lib.CODE_BOUND_S, program="git")
    if why:
        ap.error("the working directory is in no git repository: %s" % why)
    root, path = pathlib.Path(top.strip()), pathlib.Path(a.pass_file).absolute()
    try:
        sys.path.insert(1, str(lib.resolve_kit_dir("memory-tree", "gov_record.py", KIT_DIR)))
        import build_records
        import commit_trailers
    except LookupError as exc:
        ap.error(str(exc))
    for name in commit_trailers.GIT_ENV_LEAKS:   # `root` was read without them; one kept would stage and commit elsewhere
        os.environ.pop(name, None)
    memory_root = lib.read_conf_key(root / ".memory-tree.conf", "MEMORY_ROOT") if (root / ".memory-tree.conf").is_file() else None
    if not memory_root:
        ap.error("the .memory-tree.conf at %s names no MEMORY_ROOT" % root.as_posix())
    if not lib.SLUG_RE.match(a.build) or not (root / memory_root / "builds" / a.build).is_dir():
        ap.error("--build %s names no folder under %s/builds/" % (a.build, memory_root))
    if not build_records.ID.fullmatch(a.unit):
        ap.error("--unit %s is no unit id" % a.unit)
    data, raw, bad = read_pass_file(path, a.unit, dict(build_records.KINDS["deviation"]["closed"])["Risk"])
    if bad:
        print("\n".join(["the pass file has %d defect(s), and nothing was written" % len(bad), *("- " + b for b in bad)]))
        return 2

    mark, log_path, state_path = (path.with_name(path.name + end) for end in (".mark", ".log", ".state.json"))
    owner = {"form": 2, "root": root.as_posix(), "build": a.build, "unit": a.unit}
    until, joined = time.monotonic() + JOIN_S, False
    while True:
        while read_mark_age(mark) < FRESH_S:
            joined = True
            if time.monotonic() >= until:
                print(STILL_GOING)
                return 3
            time.sleep(LOOK_S)
        state = read_state(state_path)
        if any(state.get(k) != v for k, v in owner.items()):
            state = {}   # another unit's, or one of an older form
        kept = derive_kept_answer(root, state, raw, data["files"], joined)
        if kept:
            state["answer"]["shown"] = True
            write_state(state_path, state)
            print("\n".join(kept[1]))
            return kept[0]
        if write_mark(mark):
            break

    stop = threading.Event()

    def write_beat():
        while not stop.wait(BEAT_S):
            try:
                os.utime(mark)
            except OSError:
                pass   # the next beat tries again; a mark that stays unrefreshed reads as a dead run

    beat = threading.Thread(target=write_beat, daemon=True)
    beat.start()
    try:
        said, key = hashlib.sha256(raw).hexdigest(), derive_input_key(root, raw, data["files"])
        records = state.setdefault("records", {"ledger": None, "deviations": [], "widened": [], "staged": []})
        strays = [p for p in [records["ledger"], *records["deviations"], *(r for _f, r in records["widened"])]
                  if p and not check_state_record(p, memory_root, a.build, a.unit)]
        records["deviations"] = [p for p in records["deviations"] if p not in strays]
        records["widened"] = [[f, r] for f, r in records["widened"] if r not in strays]
        if records["ledger"] in strays or (records["ledger"] and state.get("pass") != said and lib.run_bounded(
                ["git", "cat-file", "-e", "HEAD:" + records["ledger"]], str(root), lib.CODE_BOUND_S)[0] == 0):
            records["ledger"] = None   # a stray, or an earlier pass's, committed: this pass's ledger takes the next number
        state.update(owner, answer=None, **{"pass": said})
        write_state(state_path, state)
        with open(log_path, "a", encoding="utf-8", newline="\n") as log:
            try:
                code, lines, sha = run_pass(root, data, a.build, a.unit, state, log, lambda: write_state(state_path, state))
            except RunCut as exc:
                code, lines, sha = 1, ["not committed", "- %s" % exc], None
            except Exception as exc:   # the caller may be gone, so the answer has to reach the state file
                code, lines, sha = 1, ["not committed", "- close_pass.py failed: %s: %s" % (type(exc).__name__, exc)], None
        lines += ["note: the state file names %s, which is no record of %s in %s, so it was left alone" % (p, a.unit, a.build)
                  for p in strays]
        state["answer"] = {"exit": code, "lines": lines, "sha": sha, "key": key, "shown": False}
        write_state(state_path, state)
        print("\n".join(lines), flush=True)
        if time.monotonic() < until:   # past it the caller may be gone, its command in the background: a next call prints it
            state["answer"]["shown"] = True
            write_state(state_path, state)
    finally:
        stop.set()
        beat.join()
        mark.unlink(missing_ok=True)
    return code


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
