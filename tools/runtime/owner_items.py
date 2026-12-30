#!/usr/bin/env python3
"""owner_items.py — owner items (I28, TOOL-dWellOiledMachine-48): a deadline on every question left to the owner,
the silence rule past it, and the push to an owner with no session open.

    python owner_items.py raise <kind> <build> --option <name>... --recommend <name> [--change <key>=<value>]
                                [--flow-change] [--attended] [--key <text>]
    python owner_items.py ask <kind> <build> --option <name>... --recommend <name> [the raise's flags but --attended]
    python owner_items.py decide [--build <slug>]
    python owner_items.py answer <id> <option>
    python owner_items.py read <kind> <build> [--local]
    python owner_items.py channel
    python owner_items.py notify-dependents <slug> withdrawn|superseded [--by <slug>]
    python owner_items.py stopped <build> <transcript> [--dry-run]

THE ITEM is one mailbox `question` from `<build>` to the recipient `project`, posted through the unattended kit's
`--mail post` with `--item owner.<kind>`, `--default <recommended>` and `--deadline <utc>`, the subject `owner item
<kind> <build> <key>`, its body the `key: value` lines `render_item_body` writes and one line of free text. `<utc>`
is the raise's time in whole seconds plus `run.owner-deadline` hours, rounded as the driver's
`derive_bound_seconds` rounds; the raise prints `owner item — <kind> · <build> · deadline <utc>`. Its states are
the mailbox's: `open`; `acked`, held by a park; `answered`, by the owner or by a decision whose body opens
`decided`; and `expired`, past its own deadline, which `decide` reads as the moment silence decides. A second
raise of one kind, build and key is the mailbox's duplicate: `owner item — already open · <id>`, exit 0.

THE LOOSENING RULE, `check_loosening`: an `approval` whose `--change <key>=<value>` raises a key whose catalogue
row, read by `policy.py get <key> --row`, declares `direction = "raise-loosens"` above its value read by
`policy.py get <key>`, or one raised `--flow-change`, loosens; a refused read loosens too. A loosening item
recommends `decline`, whatever `--recommend` said, and one offering no `decline` is refused.

THE SILENCE TABLE, `decide_owner_items`, run at the node tick by `resume-tick.sh`: each `expired` row of `--mail
read project` whose subject opens `owner item` takes `run.on-owner-silence`. `apply-recommendation` answers an
ordinary or loosening item `decided <the row's default> · witness deadline <utc> · run.on-owner-silence <value>`
and parks an owner-only kind (`OWNER_ONLY_KINDS`) after one reminder; `remind-then-park` reminds and parks every
item; `wait` parks with no reminder. A park is `--park <build> --item <id> --reason parked at deadline <utc>`, the
build lease released by `--lease release build <build>`, and `--mail ack project <id>`, so the item reads `acked`
and is never decided twice; a later owner answer is still taken. A run that is over cannot be parked: where the driver
answers its check 26 the item is acked alone, no lease released, and the line is `owner item — held · <id> · park refused:
run terminal · deadline <utc>` (DEPL-dShippedRelease-5 S11). The deadline is judged by the mailbox's own
reader alone: an `open` row, an unsighted one among them, is left open.

THE PUSH, `push_owner_item`: `secret_scan.py payload adapter` over the text first, a refusal pushing nothing and
printing its line; then each `[[adapter]]` row at `point.notification-adapters` of this kit's `points.toml` that
`notify.channel` names, every non-terminal row where it names `terminal`, its `run` argv given the text on stdin.
`notify.owner-items` says when: `push-when-away` pushes each raised item while `check_owner_present` answers
`no`, `push-items-and-parks` each park too, `turn-end-only` never; a reminder is pushed under every value but
`turn-end-only`. With no row to push to, the run prints `notify — terminal · <value>: no push channel registered at
point.notification-adapters` once. `check_owner_present` answers `yes` when a session binding with `owner: yes`
names a transcript file modified within OWNER_PRESENT_SECONDS.

A kind of `PUSHED_WHILE_PRESENT` is pushed whatever `check_owner_present` answers, under every value but
`turn-end-only`.

A STOPPED SESSION, `run_stopped` (TOOL-aNarrowedTick-2), asked by `resume-tick.sh` of each run it reads LIVE or STALE:
`read_session_stop` reads the last STOP_TAIL_BYTES of the run's transcript, and further back only for the first error
of a stop that fills them, and a stop is a newest main-chain `assistant` record that is an API error of a class in
`STOP_ERRORS`. It prints `session stop — <build> · <error> ·
since <utc>[ · resets <utc>]` and raises the item `session-stopped`, offering `resume` and `withdraw`, `resume`
recommended, keyed by the stamp of the first error of the unbroken run of them, so a later tick over the same stop is a
duplicate. No stop prints nothing; a transcript that shows neither prints `session stop — <build> · not read · <why>`,
exit 0. The answer to the item runs nothing. `--dry-run` prints the line and raises nothing. A node reports nothing
until its owner registers the tick, `gov-resume-tick`, and pushes nothing until a row is at `point.notification-adapters`.

`read` prints each item of `<kind>` that `<build>` raised, one TAB line `<id> <key> <utc> <option>`, oldest first: the
key it was raised under, the UTC time it was posted, and the option it was answered or decided, `-` while it is open. It
is how a program of another kit reads an answer (DEPL-dShippedRelease-3); a mailbox that does not read is exit 2. A reply
that is no answer by `derive_item_answer` reads `-` too, with why on standard error: it orders nothing, and one of them does
not hide the items beside it. `--local` reads the mail this node has fetched already.

`answer` posts `owner <option> · proof <proof>` as the owner's answer only with the terminal proof
`profile.check_terminal_proof` gives; without it it prints the proposal, exit 2. The proof travels with the answer, since
the reader is another program on another day, and the driver's plain `--mail answer` takes no decision on an owner item: the
post carries this kit's mark, `ANSWER_MARK`. `notify-dependents` posts one `withdrawn` or `superseded` mail
to each build `loop_transition.py dependents` lists, the duplicate check making a re-run post nothing.

Exit 0 done; 1 a driver verb's own exit 1 passed on; 2 a refusal, printed on one line.

WHAT IT DOES NOT CHECK: who wrote a reply that holds a proof, which a session that means to can type past this door, in
the open; that the owner read a pushed item; a raiser's clock offset from the deciding node's, which
moves an item's expiry by that offset; a reminder lost between a push and the park's ack, which a later tick
sends again; and, of a stopped session, one that began and ended between two ticks, one inside a sub-agent, and one
with over STOP_TAIL_BYTES of other records behind its newest error, which reads `not read`.
"""
from __future__ import annotations

import argparse
import calendar
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402  the kit's bash resolver
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import points  # noqa: E402  the point registry's reader
import profile  # noqa: E402  the kit's own module, which shadows the stdlib's from HERE: check_terminal_proof
import session_binding  # noqa: E402  the I17 binding store

SAY = "owner item"
#: The kinds an owner item carries: owner-question's five (roles_lib.OWNER_QUESTION_KINDS), an approval, and a wait
#: past its deadline, which waits.py's `owner-item` outcome raises (TOOL-dWellOiledMachine-18 S6); and the
#: supervisor's three (TOOL-dWellOiledMachine-47 S2, S7, S8): a limit hold past `runtime.hold-ceiling`, restarts
#: past `runtime.restarts` in an hour, and a position answering `invalid-input`; and a cycle of builds waiting on each
#: other, which the wait graph raises (TOOL-dWellOiledMachine-50 S4); and the order of one landing under
#: `landing.order = "owner-orders"`, which the loop kit's landing queue raises (DEPL-dShippedRelease-12 S3); and a landing which that
#: queue neither admitted nor held back, `landing-admission`, and a landing's review that was fired and never disposed,
#: `landing-review-stalled`, which waits.py raises, and the loop kit's `deploy_items.py` where none can run
#: (DEPL-dShippedRelease-106 S11, S49, DEPL-dShippedRelease-125 S31); and the full
#: bar on a landed commit that was refused twice, gave no verdict in its time or could not be published, which the loop
#: kit's `deploy.core` raises (DEPL-dShippedRelease-13 S7); and the four of a commit's promotion into an environment, which
#: the integrations kit's release program raises (DEPL-dShippedRelease-15): its approval, an engine or a verify that gave no
#: answer, a promotion the operator runs by hand, and an environment halted after a failed verify; and the release a landed
#: build waits for, past `build.release-ceiling` or ended without a verified commit, which the loop kit's `deploy_items.py`
#: raises (DEPL-dShippedRelease-5 S6); and the cut of a kit release, which the deployer's `kit_release.py` raises: whether to cut
#: at a commit under `kits.cadence = "owner-cut"`, and what to do about a tag the remote refused (DEPL-dShippedRelease-3); and an
#: install more releases behind than `currency.max-behind` (DEPL-dShippedRelease-7): `currency-behind`, which the run-gates
#: kit's `check_currency.py` raises in the install itself, and `adopter-behind`, which the deployer's `adopter_reading.py`
#: raises in gov for an adopter that is behind or that it could not read; and `offer-undeliverable`, which the deployer's
#: `offer.py` raises in gov for an update it could not put on an adopter's remote (DEPL-dShippedRelease-16).
OWNER_ITEM_KINDS = ("fork", "owner-gate", "ratification", "owner-write", "refusal", "approval", "wait-deadline",
                    "hold-ceiling", "restarts", "invalid-input", "cycle", "session-stopped", "landing-order",
                    "landing-admission", "landing-review-stalled", "core-verdict", "release-approval", "release-retry", "release-operator", "release-halted",
                    "release-hold", "kits-cut", "currency-behind", "adopter-behind", "offer-undeliverable", "step-failed")
#: The kinds silence never decides (S5).
OWNER_ONLY_KINDS = ("ratification", "owner-write")
#: The kinds pushed while an owner session reads as open (TOOL-aNarrowedTick-2 S3): the stopped run has just written
#: its own transcript, so under an `owner: yes` binding the presence test would skip the one push its item gets.
PUSHED_WHILE_PRESENT = ("session-stopped",)
#: The `error` words of a login or usage-limit stop, a closed set, so the word an item carries is never free text of
#: the transcript. The first and the last were seen on node a (PINNED 2026-12-23); the other three are UNVERIFIED.
STOP_ERRORS = ("authentication_failed", "oauth_org_not_allowed", "account_on_hold", "billing_error", "rate_limit")
#: How much of a transcript's end is read for a stop. An idle wake wrote 295 KB behind one error (PINNED 2026-12-23).
STOP_TAIL_BYTES = 1024 * 1024
#: How recently an owner's transcript moved for the owner to read present: the node tick's period.
OWNER_PRESENT_SECONDS = 600
NOTIFY_POINT = "point.notification-adapters"
POINTS_FILE = HERE / "points.toml"
#: How the driver refuses to park against a run that is over: its check 26, whose words the verb prints whole.
PARK_REFUSED = "check 26 FAILED"
#: The bound on one driver verb, each holding one bounded fetch of the remote.
DRIVER_TIMEOUT_S = 300
#: The bound on one policy read, one scan or one channel run.
READ_TIMEOUT_S = 60
STAMP_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
#: The two answers an item takes, each the whole first line of a reply's body: the owner's with its proof, and the silence rule's.
OWNER_ANSWER, SILENCE_ANSWER = "owner {} · proof {}", "decided {} · witness deadline {} · run.on-owner-silence {}"
OWNER_ANSWER_RE = re.compile(r"owner (\S+) · proof tty-cli")
SILENCE_ANSWER_RE = re.compile(r"decided (\S+) · witness deadline (\S+) · run\.on-owner-silence \S+")
#: The environment name under which this kit posts one, its value the item's id: the driver's `--mail answer` refuses a
#: decision on an owner item without it (DEPL-dShippedRelease-144).
ANSWER_MARK = "GOV_OWNER_ANSWER"
#: Whether this run already printed the no-push-channel line (S9: once per run).
_REPORTED = []


class Refused(Exception):
    """A refusal, printed as one `owner item — refused · <why>` line, exit 2."""


def run_kit_verb(home, anchor, argv, repo, stdin_text=None, timeout=READ_TIMEOUT_S, **put):
    """(exit, stdout, stderr) of `<kit>/<anchor> <argv>` run in `repo`, the kit found by `resolve_kit_dir`, a `.sh`
    under the bash that sees it and a `.py` under this interpreter; every `GIT_` variable removed and `put` set. A timeout
    is exit 124; a kit or bash that does not resolve raises Refused."""
    try:
        tool = launch.resolve_kit_dir(home, anchor, HERE) / anchor
        head = [hosts.resolve_bash(tool.as_posix())] if anchor.endswith(".sh") else [sys.executable]
    except LookupError as exc:
        raise Refused(str(exc)) from None
    env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, **put}
    try:
        p = subprocess.run([*head, tool.as_posix(), *argv], cwd=str(repo), input=stdin_text, capture_output=True,
                           encoding="utf-8", errors="replace", env=env, timeout=timeout,
                           stdin=None if stdin_text is not None else subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 124, "", f"{anchor} {' '.join(argv[:2])} printed nothing within {timeout} s"
    return p.returncode, p.stdout.replace("\r", ""), p.stderr.replace("\r", "")


def run_driver(repo, *argv, **put):
    """(exit, output) of the unattended driver's `argv` in `repo`, `put` set in its environment, stdout then stderr."""
    rc, out, err = run_kit_verb("unattended", "unattended.sh", list(argv), repo, timeout=DRIVER_TIMEOUT_S, **put)
    return rc, out + err


def read_last_line(text, default="no output"):
    lines = [ln for ln in text.splitlines() if ln.strip()]
    return lines[-1] if lines else default


def read_policy_value(key, repo):
    """(the value `policy.py get <key>` prints, None) or (None, its refusal line)."""
    rc, out, err = run_kit_verb("policy", "policy.py", ["get", key], repo)
    return (out.strip(), None) if rc == 0 else (None, read_last_line(err or out))


def read_policy_row(key, repo):
    """The catalogue row `policy.py get <key> --row` prints, or None where it refuses."""
    rc, out, _err = run_kit_verb("policy", "policy.py", ["get", key, "--row"], repo)
    try:
        return json.loads(out) if rc == 0 else None
    except ValueError:
        return None


def read_push_rule(repo):
    """`notify.owner-items` (S8); a refused read prints its line and takes the row's catalogue default."""
    value, why = read_policy_value("notify.owner-items", repo)
    if value is None:
        print(f"notify — notify.owner-items unread, so its catalogue default holds · {why}")
        value = (read_policy_row("notify.owner-items", repo) or {}).get("default", "push-when-away")
    return value


def check_loosening(change, flow_change, repo):
    """What the change loosens, `flow` or the key, or None (S3): a `--flow-change`; else a `<key>=<value>` whose row
    reads `direction = "raise-loosens"` and whose value exceeds the key's. Deny by default: a refused read, or a value
    that is no number, loosens."""
    if flow_change:
        return "flow"
    if not change:
        return None
    key, _sep, value = change.partition("=")
    row = read_policy_row(key, repo)
    if row is None:
        return key
    if row.get("direction") != "raise-loosens":
        return None
    have, _why = read_policy_value(key, repo)
    try:
        return key if have is None or float(value) > float(have) else None
    except ValueError:
        return key


def derive_owner_deadline(hours, now=None):
    """The UTC stamp `hours` after `now` (whole seconds): the hours as `derive_bound_seconds` reads them, the first six
    fraction digits kept and any part of a second dropped. Refused on hours that are no non-negative decimal."""
    m = re.fullmatch(r"([0-9]+)(?:\.([0-9]+))?", str(hours).strip())
    if not m:
        raise Refused(f"run.owner-deadline reads {hours!r}, which is no non-negative number of hours")
    frac = (m[2] or "")[:6]
    secs = int(m[1]) * 3600 + (int(frac) * 3600 // 10 ** len(frac) if frac else 0)
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(now if now is not None else time.time()) + secs))


def render_item_body(kind, build, options, recommended, loosens, change, attended, hours, note=None):
    """The question's body: §4's `key: value` lines, the raiser's own `note` line where it gives one, a blank line and
    the free text."""
    return "".join(f"{k}: {v}\n" for k, v in (
        ("kind", kind), ("build", build), ("options", "+".join(options)), ("recommended", recommended),
        ("loosens", "yes" if loosens else "no"), ("change", change or "none"), ("attended", "yes" if attended else "no"),
        ("deadline-hours", hours))) + (f"{note}\n" if note else "") + \
        f"\nThe owner's choice among {', '.join(options)} for {build}; {recommended} " \
        f"is recommended, and stands as the silence rule says once the deadline passes.\n"


def check_owner_present(repo):
    """`yes` where a session binding reads `owner: yes` and its `transcript` file moved within OWNER_PRESENT_SECONDS,
    else `no` (S8): a binding store that does not read is no owner session."""
    try:
        home = session_binding.resolve_bindings_dir(repo)
        paths = sorted(home.glob("*.md")) if home.is_dir() else []
    except (session_binding.Refused, OSError):
        return "no"
    now = time.time()
    for path in paths:
        try:
            header, _sections = session_binding.parse_binding(path.read_text(encoding="utf-8"))
            moved = pathlib.Path(header.get("transcript", "none")).stat().st_mtime
        except (OSError, ValueError):
            continue
        if header.get("owner") == "yes" and header.get("transcript", "none") != "none" \
                and now - moved <= OWNER_PRESENT_SECONDS:
            return "yes"
    return "no"


def check_push_due(repo, kind=None, park=False):
    """Whether `notify.owner-items` pushes a raised item of `kind`, or with `park` a park, to the owner now."""
    rule = read_push_rule(repo)
    if rule == "turn-end-only" or (park and rule != "push-items-and-parks"):
        return False
    if kind in PUSHED_WHILE_PRESENT:
        return True
    return check_owner_present(repo) == "no"


def check_push_text(text, repo):
    """None where `secret_scan.py payload adapter` passes `text`, else the line it printed, or one naming its timeout."""
    fd, path = tempfile.mkstemp(prefix="owner-item-", suffix=".txt")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        p = subprocess.run([sys.executable, str(HERE / "secret_scan.py"), "payload", "adapter", path], cwd=str(repo),
                           capture_output=True, encoding="utf-8", errors="replace", timeout=READ_TIMEOUT_S,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return f"scan — refused · adapter · no answer within {READ_TIMEOUT_S} s"
    finally:
        os.unlink(path)
    return None if p.returncode == 0 else read_last_line(p.stdout, f"scan — refused · adapter · exit {p.returncode}")


def read_channel_rows(repo):
    """(notify.channel's value, the `[[adapter]]` rows a push runs): the row it names, or under `terminal` every
    non-terminal row at the point. A refused read prints its line and takes `terminal`."""
    channel, why = read_policy_value("notify.channel", repo)
    if channel is None:
        print(f"notify — notify.channel unread, so terminal holds · {why}")
        channel = "terminal"
    try:
        _points, adapters = points.read_points(POINTS_FILE)
    except (OSError, ValueError):
        adapters = []
    return channel, [a for a in adapters if a.get("point") == NOTIFY_POINT and a.get("name") != "terminal"
                     and (channel == "terminal" or a.get("name") == channel)]


def print_no_channel(rule):
    if not _REPORTED:
        _REPORTED.append(rule)
        print(f"notify — terminal · {rule}: no push channel registered at {NOTIFY_POINT}")


def push_owner_item(item, repo, scanned=False):
    """Push the text `item` through the channel (S7): the adapter scan first, unless the caller `scanned` this text, a
    refusal pushing nothing and printing its line; then each row `read_channel_rows` returns, its `run` argv given the text on stdin. -> how many rows
    took it."""
    why = None if scanned else check_push_text(item, repo)
    if why is not None:
        print(why)
        return 0
    _channel, rows = read_channel_rows(repo)
    if not rows:
        print_no_channel(read_push_rule(repo))
        return 0
    took = 0
    for row in rows:
        argv = [sys.executable if a == "{python}" else str(a) for a in row.get("run") or []]
        try:
            p = subprocess.run(argv, cwd=str(repo), input=item, capture_output=True, encoding="utf-8",
                               errors="replace", timeout=READ_TIMEOUT_S)
            ok = p.returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            ok = False
        took += ok
        print(f"notify — {row.get('name')} · {'pushed' if ok else 'not pushed'}")
    return took


def write_body_file(text):
    fd, path = tempfile.mkstemp(prefix="owner-item-", suffix=".txt")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def raise_owner_item(kind, build, options, recommended, change=None, flow_change=False, attended=False, key="",
                     note=None):
    """S1: one owner item raised in the working directory's repository -> the exit. `note` is one more body line, the
    wait graph's `cycle: <a> → <b> → <a>`."""
    repo = os.getcwd()
    options = list(dict.fromkeys(options or []))
    if kind not in OWNER_ITEM_KINDS:
        raise Refused(f"the kind {kind!r} is none of {', '.join(OWNER_ITEM_KINDS)}")
    if not options:
        raise Refused("an owner item offers at least one --option")
    if recommended not in options:
        raise Refused(f"--recommend {recommended} is none of the options {', '.join(options)}")
    if change is not None and not change.partition("=")[0]:
        raise Refused(f"--change takes <key>=<value>, not {change!r}")
    loosens = check_loosening(change, flow_change, repo)
    if loosens:
        if "decline" not in options:
            raise Refused(f"the item loosens {loosens}, so it offers decline, and its options do not")
        recommended = "decline"
        print(f"recommendation — decline · loosens {loosens}")
    hours, why = read_policy_value("run.owner-deadline", repo)
    if hours is None:
        raise Refused(f"run.owner-deadline is unread · {why}")
    due = check_push_due(repo, kind)
    utc = derive_owner_deadline(hours)   # the raise's time: taken after every read, just before the scan and the post
    line = f"{SAY} — {kind} · {build} · deadline {utc}"
    body = render_item_body(kind, build, options, recommended, loosens, change, attended, hours, note)
    subject = " ".join(w for w in (SAY, kind, build, key) if w)
    text = f"{line}\n{subject}\n\n{body}"   # what a push carries: the I28 line, the subject and the body
    if due:
        why = check_push_text(text, repo)
        if why is not None:
            raise Refused(f"the item is neither pushed nor posted · {why}")
    path = write_body_file(body)
    try:
        rc, out = run_driver(repo, "--mail", "post", build, "--to", "project", "--kind", "question", "--subject",
                             subject, "--item", f"owner.{kind}",
                             "--default", recommended, "--deadline", utc, path)
    finally:
        os.unlink(path)
    dup = re.search(r"^mail — duplicate ([0-9a-f]{12})", out, re.M)
    if rc == 1 and dup:
        print(f"{SAY} — already open · {dup[1]}")
        return 0
    posted = re.search(r"^mail — posted [0-9a-f]{12} .*$", out, re.M)
    if rc != 0 or not posted:
        print(read_last_line(out))
        return 2 if rc in (0, 2) else rc
    print(posted[0])
    print(line)
    if due:
        push_owner_item(text, repo, scanned=True)
    return 0


def read_session_stop(path):
    """(stop, why) of the transcript at `path` (TOOL-aNarrowedTick-2): `stop` is `(error, since, resets or None)` where
    the newest main-chain assistant record in the last STOP_TAIL_BYTES is an API error of a class in STOP_ERRORS, else
    None; `why` says what kept the file from showing either. Where that window holds errors and no normal reply, it reads
    further back, to the reply or the file's start, since `since` is the item's key and may not move. User, queue and untimed records decide nothing, since an
    idle wake keeps writing them behind the error. Refused where the first error of the episode carries no UTC stamp,
    since no key could then tell two episodes apart."""
    size = STOP_TAIL_BYTES
    while True:
        try:
            with open(path, "rb") as fh:
                start = max(0, fh.seek(0, os.SEEK_END) - size)
                fh.seek(start)
                lines = fh.read(size).split(b"\n")
        except OSError as exc:
            return None, f"the transcript does not read: {exc.strerror}"
        newest = oldest = None
        for raw in reversed(lines[1:] if start else lines):   # a cut window opens on a fragment
            try:
                rec = json.loads(raw)
            except (ValueError, RecursionError):
                continue
            if not isinstance(rec, dict) or rec.get("type") != "assistant" or rec.get("isSidechain"):
                continue
            if rec.get("isApiErrorMessage") is not True:
                if newest is None:
                    return None, None
                break
            if newest is None:
                if rec.get("error") not in STOP_ERRORS:
                    return None, None
                newest = rec
            oldest = rec
        else:
            if newest is not None and start:   # errors alone up to the cut: the first of them may lie before it
                size *= 2
                continue
        break
    if newest is None:
        return None, f"no assistant record in its last {STOP_TAIL_BYTES} bytes"
    since = re.sub(r"\.[0-9]+Z$", "Z", str(oldest.get("timestamp")))
    if not STAMP_RE.fullmatch(since):
        raise Refused("the first error record of the session stop carries no UTC timestamp, so no key names it")
    quota = newest.get("quotaLimits")
    at = quota.get("resetsAt") if isinstance(quota, dict) else None
    try:
        resets = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(at)) if type(at) is int else ""
    except (ValueError, OverflowError, OSError):
        resets = ""
    return (newest["error"], since, resets if STAMP_RE.fullmatch(resets) else None), None


def run_stopped(build, transcript, dry_run):
    """TOOL-aNarrowedTick-2 S1, S2: the stop at the end of `transcript` raised as one item of `build` -> the exit."""
    stop, why = read_session_stop(transcript)
    if why is not None:
        print(f"session stop — {build} · not read · {why}")
        return 0
    if stop is None:
        return 0
    error, since, resets = stop
    facts = f"{error} · since {since}" + (f" · resets {resets}" if resets else "")
    print(f"session stop — {build} · {facts}" + (" · would raise session-stopped (dry-run)" if dry_run else ""))
    if dry_run:
        return 0
    return raise_owner_item("session-stopped", build, ["resume", "withdraw"], "resume", key=since,
                            note=f"stopped: {facts}")


def read_item_rows(repo, state=None, *flags):
    """The owner items `--mail read project` prints, one list of TAB cells each, `flags` more words of that verb; Refused where it
    does not read."""
    rc, out = run_driver(repo, "--mail", "read", "project", *flags)
    if rc != 0:
        raise Refused(f"--mail read project exited {rc} · {read_last_line(out)}")
    rows = [ln.split("\t") for ln in out.splitlines() if ln.count("\t") >= 15]
    return [r for r in rows if r[1] == "question" and r[6].startswith(f"{SAY} ") and (state is None or r[3] == state)]


def write_item_answer(item, line, repo):
    """`line`, an `OWNER_ANSWER` or a `SILENCE_ANSWER`, posted as the answer of `item` under this kit's mark, the driver's last
    line printed -> its exit."""
    path = write_body_file(line + "\n")
    try:
        rc, out = run_driver(repo, "--mail", "answer", "project", item, path, **{ANSWER_MARK: item})
    finally:
        os.unlink(path)
    print(read_last_line(out))
    return rc


def read_offered_options(question):
    """The options the message `question`, an item as it was raised, offers."""
    return next((ln[len("options: "):].split("+") for ln in question.splitlines() if ln.startswith("options: ")), [])


def derive_item_answer(row, question, sender, posted, reply):
    """`(the option, "")` where the message `reply` answers the item of the mailbox row `row`, raised as the message `question`, else
    `(None, why)`: the one test of an answer, asked by every program that acts on one, through `read`. It is sent as `project`, it says
    its answer whole on the first line of its body, and the item offers the option. The owner's word carries the terminal's proof. The
    silence rule's is the item's own default, on a kind silence may decide, `posted`, the epoch second git gives it, and read past the
    item's deadline."""
    parts = reply.split("\n\n", 2)
    line = (parts[2].splitlines() or [""])[0] if len(parts) == 3 else ""
    owner, silence = OWNER_ANSWER_RE.fullmatch(line), SILENCE_ANSWER_RE.fullmatch(line)
    if sender != "project":
        return None, f"{sender or 'nobody'} sent it, not project"
    if not (owner or silence):
        return None, "its first line is neither the owner's word with its proof nor the silence rule's"
    option = (owner or silence)[1]
    if option not in read_offered_options(question):
        return None, f"the item offers no {option}"
    if silence:
        utc, default = row[14], row[15]
        due = calendar.timegm(time.strptime(utc, "%Y-%m-%dT%H:%M:%SZ")) if STAMP_RE.fullmatch(utc) else None
        if row[6].split()[2] in OWNER_ONLY_KINDS or option != default:
            return None, "silence decides no other option than the item's default, and no item that is the owner's alone"
        if due is None or silence[2] != utc or min(posted, time.time()) < due:
            return None, f"silence decides past the item's deadline, {utc}, and not before"
    return option, ""


def decide_owner_items(repo, build=None):
    """S4: each owner item past its deadline decided or parked as `run.on-owner-silence` says -> the exit."""
    silence, why = read_policy_value("run.on-owner-silence", repo)
    if silence is None:
        print(f"{SAY} — none decided · run.on-owner-silence is unread · {why}")
        return 2
    decided = parked = 0
    for row in read_item_rows(repo, "expired"):
        item, owner_build, utc, default = row[0], row[5], row[14], row[15]
        kind = (row[6].split() + ["", "", ""])[2]
        if build and owner_build != build:
            continue
        if silence == "apply-recommendation" and kind not in OWNER_ONLY_KINDS:
            if write_item_answer(item, SILENCE_ANSWER.format(default, utc, silence), repo) == 0:
                decided += 1
                print(f"{SAY} — decided · {item} · {default}")
            continue
        if silence != "wait" and read_push_rule(repo) != "turn-end-only":
            push_owner_item(f"{SAY} — reminder · {item} · parked at deadline", repo)
        rc, out = run_driver(repo, "--park", owner_build, "--item", item, "--reason", f"parked at deadline {utc}")
        print(read_last_line(out, f"--park exited {rc}"))
        over = PARK_REFUSED in out   # nothing to park, and the lease of a run that is over is not this item's to end
        for argv in (*(() if over else (("--lease", "release", "build", owner_build),)), ("--mail", "ack", "project", item)):
            rc, out = run_driver(repo, *argv)
            print(read_last_line(out, f"{argv[0]} exited {rc}"))
        if over:
            print(f"{SAY} — held · {item} · park refused: run terminal · deadline {utc}")
            continue
        parked += 1
        print(f"{SAY} — parked · {item} · parked at deadline {utc}")
        if check_push_due(repo, park=True):
            push_owner_item(f"{SAY} — parked · {item} · parked at deadline {utc}", repo)
    print(f"{SAY}s — decided {decided} · parked {parked}")
    return 0


def print_item_rows(kind, build, repo, *flags):
    """`read`: one line per item of `kind` that `build` raised, oldest first -> 0, `flags` as `read_item_rows` takes them. The option
    is `derive_item_answer`'s; where that takes none, the item prints as open and why on standard error. An item or a reply that git does
    not read raises Refused, since it would print as open."""
    if kind not in OWNER_ITEM_KINDS:
        raise Refused(f"the kind {kind!r} is none of {', '.join(OWNER_ITEM_KINDS)}")
    items = [r for r in read_item_rows(repo, None, *flags) if r[5] == build and r[6].split()[2:4] == [kind, build]]
    replies, found = {}, []
    if any(r[3] == "answered" for r in items):
        rc, out = run_driver(repo, "--mail", "read", build, "--local")
        if rc != 0:
            raise Refused(f"--mail read {build} exited {rc} · {read_last_line(out)}")
        replies = {r[0]: (r[5], r[9]) for r in (ln.split("\t") for ln in out.splitlines()) if len(r) > 9}

    def read_commit(at):
        p = subprocess.run(["git", "log", "-1", "--format=%ct%n%B", at or "-", "--"], cwd=str(repo), capture_output=True,
                           encoding="utf-8", errors="replace", timeout=READ_TIMEOUT_S, stdin=subprocess.DEVNULL,
                           env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
        return p.stdout.partition("\n") if p.returncode == 0 else ("", "", "")
    for row in items:
        option, (stamp, _nl, question) = "-", read_commit(row[9])
        if not stamp:
            raise Refused(f"the item {row[0]} does not read")
        if row[3] == "answered":
            sender, at = replies.get(row[10], ("", ""))
            posted, _nl, reply = read_commit(at)
            if not posted:
                raise Refused(f"the answer of {row[0]} does not read")
            said, why = derive_item_answer(row, question, sender, int(posted), reply)
            option = said or "-"
            if why:
                print(f"{SAY} — {row[0]} · its reply is no answer: {why}", file=sys.stderr)
        found.append((int(stamp), row[0], " ".join(row[6].split()[4:]) or "-", option))
    for stamp, item, key, option in sorted(found):
        print("\t".join((item, key, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(stamp)), option)))
    return 0


def run_answer(item, option, repo):
    """S6: the owner's answer, posted only with the terminal proof -> the exit."""
    row = next((r for r in read_item_rows(repo) if r[0] == item), None)
    if row is None:
        raise Refused(f"{item} is no owner item addressed to project")
    p = subprocess.run(["git", "log", "-1", "--format=%B", row[9]], cwd=str(repo), capture_output=True,
                       encoding="utf-8", errors="replace", timeout=READ_TIMEOUT_S, stdin=subprocess.DEVNULL,
                       env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
    offered = read_offered_options(p.stdout)
    if option not in offered:
        raise Refused(f"{item} offers {', '.join(offered) or 'no option'}, not {option}")
    proof = profile.check_terminal_proof()
    if proof is None:
        print(f"{SAY} — proposal · {item} · {option}: the owner answers at a terminal, so run "
              f"`python owner_items.py answer {item} {option}` there")
        return 2
    return write_item_answer(item, OWNER_ANSWER.format(option, proof), repo)


def run_ask(args, repo):
    """S2: `handoff.py owner-question`, its line `<answer> · <source>`, then an item for every answer but `resolve`,
    its body's `attended` read off the source, which opens `away` for an owner who does not attend -> the exit."""
    rc, out, err = run_kit_verb("roles", "handoff.py", ["owner-question", "--kind", args.kind, f"--build={args.build}"], repo)
    if rc != 0:
        print(read_last_line(err or out, f"handoff: owner-question: exit {rc}"))
        return 2
    answer, _sep, source = out.strip().partition(" · ")
    if answer == "resolve":
        print(f"{SAY} — not raised · {args.kind} · {args.build} · owner-question resolve")
        return 0
    return raise_owner_item(args.kind, args.build, args.option, args.recommend, args.change, args.flow_change,
                            not source.startswith("away"), args.key)


def print_channel(repo):
    """S9: `notify — <channel> · <owner-items value>`, then the no-push-channel line where a push has nowhere to go."""
    channel, rows = read_channel_rows(repo)
    rule = read_push_rule(repo)
    print(f"notify — {channel} · {rule}")
    if rule != "turn-end-only" and not rows:
        print_no_channel(rule)
    return 0


def notify_dependents(slug, verb, by):
    """S12, `life.notify`: one `withdrawn` or `superseded` mail to each dependent of `slug` -> the exit."""
    repo = os.getcwd()
    if verb not in ("withdrawn", "superseded"):
        raise Refused(f"the notice is withdrawn or superseded, not {verb}")
    if (verb == "superseded") != bool(by):
        raise Refused("superseded names its successor with --by <slug>, and withdrawn names none")
    rc, out, err = run_kit_verb("loop", "loop_transition.py", ["dependents", "--build", slug], repo)
    if rc != 0:
        raise Refused(f"the dependents of {slug} did not read · {read_last_line(err or out)}")
    deps = [d for d in out.split() if d]
    path = write_body_file(f"by: {by}\n" if by else "")
    worst = 0
    try:
        for dep in deps:
            rc, said = run_driver(repo, "--mail", "post", slug, "--to", f"build:{dep}", "--kind", verb, "--subject",
                                  slug, path)
            print(read_last_line(said))
            worst = max(worst, 0 if rc in (0, 1) and re.search(r"^mail — (posted|duplicate) ", said, re.M) else 2)
    finally:
        os.unlink(path)
    print(f"notify — {slug} · {verb} · {len(deps)} dependent(s)")
    return worst


def build_parser():
    ap = argparse.ArgumentParser(prog="owner_items.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    for name in ("raise", "ask"):
        p = sub.add_parser(name)
        p.add_argument("kind")
        p.add_argument("build")
        p.add_argument("--option", action="extend", nargs="+", default=[])
        p.add_argument("--recommend", required=True)
        p.add_argument("--change")
        p.add_argument("--flow-change", action="store_true")
        if name == "raise":   # ask takes it from the door, so typing it there is a usage error
            p.add_argument("--attended", action="store_true")
        p.add_argument("--key", default="")
    sub.add_parser("decide").add_argument("--build")
    p = sub.add_parser("answer")
    p.add_argument("item")
    p.add_argument("option")
    p = sub.add_parser("read")
    p.add_argument("kind")
    p.add_argument("build")
    p.add_argument("--local", action="store_true")
    sub.add_parser("channel")
    p = sub.add_parser("notify-dependents")
    p.add_argument("slug")
    p.add_argument("notice")
    p.add_argument("--by")
    p = sub.add_parser("stopped")
    p.add_argument("build")
    p.add_argument("transcript")
    p.add_argument("--dry-run", action="store_true")
    return ap


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # the fixture runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", newline="\n")
    _REPORTED.clear()
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code else 0
    repo = os.getcwd()
    try:
        if args.verb == "raise":
            return raise_owner_item(args.kind, args.build, args.option, args.recommend, args.change, args.flow_change,
                                    args.attended, args.key)
        if args.verb == "ask":
            return run_ask(args, repo)
        if args.verb == "decide":
            return decide_owner_items(repo, args.build)
        if args.verb == "answer":
            return run_answer(args.item, args.option, repo)
        if args.verb == "read":
            return print_item_rows(args.kind, args.build, repo, *(["--local"] if args.local else []))
        if args.verb == "channel":
            return print_channel(repo)
        if args.verb == "stopped":
            return run_stopped(args.build, args.transcript, args.dry_run)
        return notify_dependents(args.slug, args.notice, args.by)
    except Refused as exc:
        print(f"{SAY} — refused · {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
