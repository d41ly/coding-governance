#!/usr/bin/env python3
"""reap.py — kill a tree and PROVE each member died.

gov:kit process-monitor@0.33

Contract: memory/builds/aReapedSpinner/spec/2026-09-08-spec-TOOL-aReapedSpinner-4.md

THE ONLY IRREVERSIBLE THING THIS KIT DOES. Three measurements shape it and each killed an obvious
design:

  `kill -9 <top>`                left all four descendants of a three-deep tree ALIVE.
  `taskkill /PID <win> /T /F`    printed SUCCESS and killed ONE of four — `/T` walks the WINDOWS
                                 tree, and MSYS parent edges are a different graph.
  a leaves-first walk of the right graph, signalled per row, killed 5 of 5.

And one more that inverts the naive fix: a native process the MSYS shell did NOT spawn answers
`No such process` to both the bash builtin `kill` and `/usr/bin/kill`, and dies only to
`taskkill /PID`. The predicate is not "native" — it is "not an MSYS child", which is every orphan
worth reaping.

SO THE SIGNAL IS CHOSEN PER ROW, and the choice is OPERATIONAL rather than a label: whichever probe
answers decides. A row neither probe can see is reported UNSIGNALABLE and never claimed killed.

`/PID` AND `/F`, ONE SLASH. The `//PID` spelling in this build's records is an MSYS *shell* idiom —
the doubling tells bash not to path-mangle the argument. A list argv through `subprocess` does no
such mangling, and `taskkill //PID` from a non-shell exec returns rc 1 with an invalid-option error.
A bash-issued equivalent needs `//`; this one must not.
"""
import os
import shutil
import subprocess
import sys

# >>> health_log_py — canonical copy: health_log.py in gov's lib dir (byte-identical; gated)
# I3, THE HEALTH LOG (TOOL-aGraftedHelix-8), folded into the journal grammar (TOOL-dWellOiledMachine-34
# S8): `<git-common-dir>/runlog/health.log`, the journal's `health` producer, one LF-terminated UTF-8
# grammar-v1 line per automatic self-heal, TAB-separated: `v=1 t=<epoch> p=health ev=once
# class=<event> source=<source> <key> detail=<detail>`. Source and event are each `^[a-z][a-z0-9-]*$`;
# the key is `act=$GOV_ACT`, else `session=$CLAUDE_CODE_SESSION_ID`, else `session=none`; the detail's
# TAB, CR and LF are each folded to one space, it is cut to 240 characters, and a backslash in it or
# the key is doubled, the grammar's one escape a folded value can need. The appender makes `runlog/`
# (one level, never its parents), and at HEALTH_LOG_CAP_LINES lines it first keeps the newest half,
# through a temp file and a rename, then appends. `derive_health_log(common_dir)` returns the path and
# spawns nothing; `resolve_health_log(repo_dir)` asks git once per process and returns it, or "" when
# git cannot answer; `add_health_event(log, source, event, detail)` is the only writer. A refused
# token, an empty path or a failed write prints ONE `health: NOTE -` line on stderr and returns None:
# it never raises into its caller. WHAT IT DOES NOT DO: serialize concurrent writers (a trim racing an
# append can lose that line; ponytail: one rename, a lock file if a lost line is ever observed);
# validate what a detail means; or tell a repository with no writer installed from one where nothing
# healed.
import os as _hl_os
import re as _hl_re
import subprocess as _hl_subprocess
import sys as _hl_sys
import time as _hl_time

HEALTH_LOG_CAP_LINES = 500
_HL_TOKEN = _hl_re.compile(r"[a-z][a-z0-9-]*\Z")
_HL_CACHE = {}


def derive_health_log(common_dir):
    return "%s/runlog/health.log" % common_dir


def resolve_health_log(repo_dir):
    key = str(repo_dir)
    if key not in _HL_CACHE:
        common = ""
        try:
            done = _hl_subprocess.run(
                ["git", "-C", key, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                capture_output=True, timeout=60)
            if done.returncode == 0:
                common = done.stdout.decode("utf-8", "replace").strip()
        except (OSError, _hl_subprocess.SubprocessError):
            common = ""
        _HL_CACHE[key] = derive_health_log(common) if common else ""
    return _HL_CACHE[key]


def add_health_event(log, source, event, detail):
    why = ""
    if not _HL_TOKEN.match(str(source)):
        why = "source %r is not a lowercase token" % (source,)
    if not _HL_TOKEN.match(str(event)):
        why = "event %r is not a lowercase token" % (event,)
    if not log:
        why = "no log path resolved"
    if not why:
        try:
            act = _hl_os.environ.get("GOV_ACT", "")
            sid = _hl_os.environ.get("CLAUDE_CODE_SESSION_ID", "")
            key = "act=%s" % act if act else "session=%s" % (sid or "none")
            key = _hl_re.sub(r"[\t\r\n]", " ", key).replace("\\", "\\\\")
            text = _hl_re.sub(r"[\t\r\n]", " ", str(detail))[:240].replace("\\", "\\\\")
            line = ("v=1\tt=%d\tp=health\tev=once\tclass=%s\tsource=%s\t%s\tdetail=%s\n" % (
                int(_hl_time.time()), event, source, key, text)).encode("utf-8")
            try:
                _hl_os.mkdir(_hl_os.path.dirname(log))
            except FileExistsError:
                pass
            try:
                with open(log, "rb") as fh:
                    held = fh.readlines()
            except FileNotFoundError:
                held = []
            if len(held) >= HEALTH_LOG_CAP_LINES:
                trim = "%s.trim.%d" % (log, _hl_os.getpid())
                with open(trim, "wb") as fh:
                    fh.writelines(held[-(HEALTH_LOG_CAP_LINES // 2):])
                _hl_os.replace(trim, log)
            with open(log, "ab") as fh:
                fh.write(line)
            return None
        except Exception as exc:  # never into the caller: a completed heal must not become a traceback
            why = "the write failed: %s" % exc
    _hl_sys.stderr.write("health: NOTE - %s: %s; nothing written\n" % (log or "(no path)", why))
    return None
# <<< health_log_py


SIGNAL_TIMEOUT_S = 20
# How long verification waits for a dying member to leave the census. PINNED as a bound, not a
# measurement: the census suite's held bound is 160 s and its live arm already stages for 3.
SETTLE_S = 10


class ReapRefused(RuntimeError):
    """The call may not proceed. Nothing was signalled."""


def resolve_signal_binaries():
    """The two signal paths, RESOLVED. An absent one is reported, never silently substituted."""
    return {"msys": shutil.which("kill"), "native": shutil.which("taskkill")}


def check_msys_addressable(row, binaries):
    """Can MSYS see this row? The probe ANSWERS the question; `kind` only predicts it."""
    if row.get("msys_pid") is None or not binaries.get("msys"):
        return False
    done = subprocess.run([binaries["msys"], "-0", str(row["msys_pid"])],
                          capture_output=True, timeout=SIGNAL_TIMEOUT_S)
    return done.returncode == 0


def build_walk(rows, target):
    """The descendant set of `target`, DEPTH-DESCENDING, target last.

    Leaves first, because killing a parent first is what CREATES the orphans this kit reaps —
    measured, and one test descendant reparented in front of the probe while it happened.

    Over the UNION of both parent graphs, with msys ids translated first, under a VISITED-SET: at
    least one cycle was measured in this union over 337 live rows, so termination is a guarantee
    this walk carries rather than an assumption.
    """
    import scope
    edges, _dropped, _unmapped = scope.build_edges(rows)
    children = {}
    for winpid, parents in edges.items():
        for p in parents:
            children.setdefault(p, set()).add(winpid)

    depth = {target: 0}
    frontier, visited = [target], set()
    while frontier:
        cur = frontier.pop()
        if cur in visited:
            continue
        visited.add(cur)
        for kid in children.get(cur, ()):
            if kid not in depth:
                depth[kid] = depth[cur] + 1
                frontier.append(kid)
    return [w for w, _d in sorted(depth.items(), key=lambda kv: -kv[1])]


def read_signal_blob(done):
    """A signal command's message: stderr, else stdout, decoded and stripped."""
    return (done.stderr or done.stdout or b"").decode("utf-8", "replace").strip()


def check_gone_blob(done):
    """Did the signal fail because the process is already gone? Both binaries' wordings."""
    blob = read_signal_blob(done).lower()
    return "not found" in blob or "no such process" in blob


def run_kill(target, rows, scope, dry_run=False):
    """Kill `target` and its descendants. Returns a report dict; NEVER a bare success.

    `scope` is the MAPPING `derive_scope` returns — winpid -> {"root", "killable"} — and it must
    stay a mapping the whole way down. It used to be flattened to `set(scope)` at both call sites,
    which threw the `killable` flag away and made a SELF-CHAIN row an acceptable walk root and kill
    target: reproduced live, four self-chain rows accepted and the caller's own winpid inside the
    kill set. The fence computed the property correctly and the boundary discarded it, which is the
    shape four of this build's closing findings share.

    The membership test is therefore against that mapping, not a set of its keys. There is no
    per-member re-derivation here: an earlier revision had one whose inheritance clause admitted
    every member unconditionally, so the refusal it retained had no reachable failing case.
    """
    if not hasattr(scope, "get"):
        raise ReapRefused(
            "run_kill was handed a %s, not the scope MAPPING derive_scope returns. The `killable` "
            "flag lives in that mapping, and flattening it to a set of keys silently makes the "
            "caller's own session an acceptable kill target." % type(scope).__name__)
    by_win = {r["winpid"]: r for r in rows}
    if target not in by_win:
        raise ReapRefused("winpid %s is not in this census — wrong namespace? `run_kill` is keyed "
                          "on winpid, and an MSYS id here resolves to nothing." % target)
    if target not in scope:
        raise ReapRefused("winpid %s is not in scope. The walk ROOT is graded before anything is "
                          "walked, so an out-of-scope root refuses the whole call." % target)
    if not scope[target].get("killable"):
        raise ReapRefused(
            "winpid %s is IN SCOPE but NOT KILLABLE — it is this session's own process or one of "
            "its ancestors. Being ours and being a kill target are two questions, and the fence "
            "answers them separately." % target)

    binaries = resolve_signal_binaries()
    walked = build_walk(rows, target)
    dropped = [w for w in walked if w not in scope]
    # A walked member that is in scope but NOT killable is withheld and REPORTED, never signalled:
    # a descendant reached only through the caller's own chain is ours and is not a target.
    withheld = [w for w in walked if w in scope and not scope[w].get("killable")]
    kill_set = [w for w in walked if w in scope and scope[w].get("killable")]

    signalled, unsignalable, errors, already_gone, backstopped = [], [], [], [], []
    if not dry_run:
        for winpid in kill_set:
            row = by_win[winpid]
            if check_msys_addressable(row, binaries):
                argv = [binaries["msys"], "-9", str(row["msys_pid"])]
            elif binaries.get("native"):
                # SINGLE-PID, never /T. One slash: a list argv is not shell-mangled.
                argv = [binaries["native"], "/PID", str(winpid), "/F"]
            else:
                unsignalable.append(winpid)
                continue
            done = subprocess.run(argv, capture_output=True, timeout=SIGNAL_TIMEOUT_S)
            also = ""
            if argv[0] == binaries["msys"] and binaries.get("native"):
                # THE WINPID BACKSTOP (TOOL-dSweptBranches-21). An MSYS id does not always address
                # the process the census paired it with. Measured on a live tree: a native
                # python.exe that bash spawned answers `kill -0` on its MSYS id, then either refuses
                # `kill -9` with `Permission denied` or accepts it and runs on past the whole settle,
                # `kill -f` included; 2 runs in 6, and 2 in 10. The winpid is the address the census
                # read, so every MSYS signal is followed by a single-pid taskkill on it. Either
                # signal landing is a delivered signal; whether anything DIED is still the census's
                # answer, never these exit statuses.
                backstopped.append(winpid)
                backstop = subprocess.run([binaries["native"], "/PID", str(winpid), "/F"],
                                          capture_output=True, timeout=SIGNAL_TIMEOUT_S)
                if done.returncode != 0 and (backstop.returncode == 0
                                             or check_gone_blob(backstop)):
                    done = backstop
                elif done.returncode != 0:
                    # Both refused: the error carries both messages, never only the first.
                    also = " · taskkill: " + read_signal_blob(backstop)[:120]
            if done.returncode != 0:
                # CLASSIFIED, not collapsed. invalid-argument, access-denied and no-such-process
                # are three outcomes and reporting all three the same way is how a wrong-namespace
                # signal hides among ordinary noise.
                #
                # NO-SUCH-PROCESS IS NOT AN ERROR HERE, and measuring the reaper against a real
                # tree is what showed it: killing leaves-first still cascades, so by the time the
                # walk reaches an ancestor its remaining descendants are already gone. A clean
                # 8-of-8 kill reported four "signal errors" until this branch existed, which would
                # have trained an operator to ignore the field that matters.
                if check_gone_blob(done):
                    already_gone.append(winpid)
                else:
                    errors.append((winpid, done.returncode, read_signal_blob(done)[:120] + also))
            signalled.append(winpid)

    return {
        "target": target,
        "walked": walked,
        "kill_set": kill_set,
        "dropped": dropped,
        "withheld": withheld,
        "signalled": signalled,
        "unsignalable": unsignalable,
        "errors": errors,
        "already_gone": already_gone,
        "backstopped": backstopped,
        "dry_run": dry_run,
    }


def check_survivors(report, rescan):
    """VERIFICATION, from a SECOND census. Never from a signal command's exit status.

    `kill -9` returns success for a signal DELIVERED, and `taskkill /T` printed SUCCESS over one
    death of four. The only honest answer to "did it die" is to look again.
    """
    still = {r["winpid"] for r in rescan}
    report["survivors"] = [w for w in report["kill_set"] if w in still]
    report["killed"] = [w for w in report["kill_set"] if w not in still]
    return report


def check_settled_survivors(report, backend="", deadline_s=None):
    """`check_survivors` over REPEATED census reads, until the kill set is gone or the deadline.

    Measured (TOOL-aMendedFleet-105): leaves-first still cascades, so a shell whose foreground
    child just died is exiting on its own when the walk reaches it. MSYS refuses the signal to an
    exiting process (`Permission denied`), and ONE immediate re-read still lists it — a survivor
    and a signal error for a member that died. Red twice in three remote runs, once in six on node a.

    It only WAITS: the verdict is still a census read, never a signal's exit status. After the last
    read, a refused signal on a member that read shows gone is the cascade case and joins
    `already_gone`; one still present stays an error AND a survivor. `deadline_s=None` reads
    `SETTLE_S` at call time; 0 is the old single-read behaviour. `rereads` is the settle's liveness.
    """
    import time
    import census
    limit = time.monotonic() + (SETTLE_S if deadline_s is None else deadline_s)
    reads = 0
    while True:
        rescan, _c = census.scan_processes(backend)
        reads += 1
        report = check_survivors(report, rescan)
        if not report["survivors"] or time.monotonic() >= limit:
            break
        time.sleep(0.25)
    report["rereads"] = reads
    gone = set(report["killed"])
    report["already_gone"] = list(report.get("already_gone", ())) + [
        e[0] for e in report["errors"] if e[0] in gone]
    report["errors"] = [e for e in report["errors"] if e[0] not in gone]
    return report


def render_kill(report):
    out = ["reap: %s target %d · walked %d · in scope %d · dropped %d · withheld %d"
           % ("DRY RUN" if report["dry_run"] else "kill", report["target"],
              len(report["walked"]), len(report["kill_set"]), len(report["dropped"]),
              len(report.get("withheld", ())))]
    if "killed" in report:
        out.append("reap: killed %d · survivors %d · already gone %d · unsignalable %d "
                   "· signal errors %d · backstopped %d · census reads %d"
                   % (len(report["killed"]), len(report["survivors"]),
                      len(report.get("already_gone", ())), len(report["unsignalable"]),
                      len(report["errors"]), len(report.get("backstopped", ())),
                      report.get("rereads", 1)))
    for winpid, rc, msg in report["errors"]:
        out.append("reap:   signal error on %d (rc %d): %s" % (winpid, rc, msg))
    for winpid in report["unsignalable"]:
        out.append("reap:   UNSIGNALABLE %d — neither probe can address it; not claimed killed"
                   % winpid)
    return "\n".join(out)


def run_sweep(root_dir, mode, dry_run, backend=""):
    """The whole chain: census -> fence -> classify -> kill per mode. This unit owns it."""
    import census
    import classify
    import scope as scope_mod

    with open(os.path.join(root_dir, ".process-monitor.conf"), "r",
              encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    ceiling, rate = 14400.0, 0.5
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("PROCMON_AGE_CEILING="):
            ceiling = float(line.split("=", 1)[1].strip().strip("\"'"))
        elif line.startswith("PROCMON_SPIN_RATE="):
            rate = float(line.split("=", 1)[1].strip().strip("\"'"))

    rows, _c = census.scan_processes(backend)
    chain = scope_mod.build_self_chain(rows, os.getpid())
    scope, scope_counts = scope_mod.derive_scope(rows, scope_mod.read_roots(text), chain)
    graded, verdict_counts = classify.scan_verdicts(rows, scope, ceiling, rate)

    wanted = {"report": (), "reap-orphans": ("ORPHAN",),
              "reap-all": ("ORPHAN", "SPIN", "IDLE", "UNKNOWN")}[mode]
    # A self-chain row is in scope and is NOT a kill target.
    targets = [r["winpid"] for r, v in graded
               if v in wanted and scope.get(r["winpid"], {}).get("killable")]

    reports = []
    for winpid in targets:
        try:
            rep = run_kill(winpid, rows, scope, dry_run=dry_run)
        except ReapRefused as exc:
            reports.append({"target": winpid, "refused": str(exc)})
            continue
        if not dry_run:
            rep = check_settled_survivors(rep, backend)
            # ONE I3 LINE PER KILL TARGET, after the read-back, so the count is the census's.
            add_health_event(resolve_health_log(root_dir), "reap", "tree-killed",
                             "target %d killed %d survivors %d unsignalable %d"
                             % (winpid, len(rep["killed"]), len(rep["survivors"]),
                                len(rep["unsignalable"])))
        else:
            rep["survivors"] = list(rep["kill_set"])
            rep["killed"] = []
        reports.append(rep)

    counts = {
        "census": len(rows), "scoped": len(scope), "flagged": len(graded),
        "targets": len(targets),
        "killed": sum(len(r.get("killed", ())) for r in reports),
        "survivors": sum(len(r.get("survivors", ())) for r in reports),
        "mode": mode, "dry_run": dry_run,
        "unattributable": scope_counts["unattributable"],
    }
    return graded, reports, counts


def render_sweep(graded, reports, counts):
    out = [classify.render_report(graded, {
        "census": counts["census"], "scoped": counts["scoped"], "flagged": counts["flagged"],
        "orphan": sum(1 for _r, v in graded if v == "ORPHAN"),
        "spin": sum(1 for _r, v in graded if v == "SPIN"),
        "idle": sum(1 for _r, v in graded if v == "IDLE"),
        "unknown": sum(1 for _r, v in graded if v == "UNKNOWN"),
        "ok": 0,
    })]
    for rep in reports:
        out.append(rep["refused"] if "refused" in rep else render_kill(rep))
    out.append("reap: mode %(mode)s%(dry)s · %(targets)d target(s) · %(killed)d killed · "
               "%(survivors)d survivor(s) · %(unattributable)d unattributable row(s), in no declared "
               "root's tree and with no live parent" % dict(counts, dry=" (DRY RUN)" if counts["dry_run"] else ""))
    return "\n".join(out)


def main(argv):
    import census
    import classify as _classify  # noqa: F401  (render_sweep uses the module-level import)
    global classify
    classify = _classify
    root_dir = os.environ.get("PROCMON_ROOT", os.getcwd())
    backend = os.environ.get("PROCMON_BACKEND", "")
    dry_run = "--dry-run" in argv
    mode = os.environ.get("PROCMON_REAP_MODE", "")
    if not mode:
        try:
            with open(os.path.join(root_dir, ".process-monitor.conf"), "r",
                      encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if line.strip().startswith("PROCMON_REAP_MODE="):
                        mode = line.split("=", 1)[1].strip().strip("\"'")
        except OSError as exc:
            sys.stderr.write("reap: REFUSED — %s\n" % exc)
            return 1
    if mode not in ("report", "reap-orphans", "reap-all"):
        sys.stderr.write("reap: REFUSED — PROCMON_REAP_MODE=%r is outside the closed set\n" % mode)
        return 1

    try:
        if "--kill-msys" in argv or "--kill" in argv:
            flag = "--kill-msys" if "--kill-msys" in argv else "--kill"
            raw = argv[argv.index(flag) + 1] if len(argv) > argv.index(flag) + 1 else ""
            if not raw.isdigit():
                sys.stderr.write("reap: REFUSED — %s takes an id, got %r\n" % (flag, raw))
                return 1
            target = int(raw)
            rows, _c = census.scan_processes(backend)
            if flag == "--kill-msys":
                # THE TRANSLATION LIVES HERE, not in the caller. A bash-recorded leg pid is an MSYS
                # id by construction, and `run_kill` is keyed on winpid — passing one through
                # unchanged resolves to nothing or, worse, to an unrelated row. The kit owns the
                # namespace question, so the shell asks it rather than answering it.
                hit = next((r["winpid"] for r in rows if r.get("msys_pid") == target), None)
                if hit is None:
                    sys.stderr.write("reap: REFUSED — msys pid %d resolves to no census row; it "
                                     "may already have exited\n" % target)
                    return 1
                target = hit
            import scope as scope_mod
            with open(os.path.join(root_dir, ".process-monitor.conf"), "r",
                      encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            chain = scope_mod.build_self_chain(rows, os.getpid())
            scope, _sc = scope_mod.derive_scope(rows, scope_mod.read_roots(text), chain)
            # The explicit path bypasses the MODE, never the FENCE.
            rep = run_kill(target, rows, scope, dry_run=dry_run)
            if not dry_run:
                rep = check_settled_survivors(rep, backend)
                add_health_event(resolve_health_log(root_dir), "reap", "tree-killed",
                                 "target %d killed %d survivors %d unsignalable %d"
                                 % (target, len(rep["killed"]), len(rep["survivors"]),
                                    len(rep["unsignalable"])))
            print(render_kill(rep))
            return 1 if rep.get("survivors") else 0
        graded, reports, counts = run_sweep(root_dir, mode, dry_run, backend)
    except (ReapRefused, OSError, ValueError) as exc:
        sys.stderr.write("reap: REFUSED — %s\n" % exc)
        return 1
    except Exception as exc:  # a census or scope refusal
        sys.stderr.write("reap: REFUSED — %s\n" % exc)
        return 1
    print(render_sweep(graded, reports, counts))
    # A survivor is precisely the state a human must see, and the state this build was opened over.
    return 1 if counts["survivors"] else 0


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.exit(main(sys.argv[1:]))
