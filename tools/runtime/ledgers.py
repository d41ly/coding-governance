#!/usr/bin/env python3
"""ledgers.py — the node's plan and hardware ledgers (I23, TOOL-dWellOiledMachine-53): every project the node
serves charges both before each launch, whatever its `runtime.admission-scope`, which narrows only what that
project's own admission checks.

    python ledgers.py status                  the pools, the reservations by project, the waiting projects and one
                                              `unaccounted — <project>` per profile project that never charged
    python ledgers.py checks --scope <value>  `admission-scope — <value> · checks <list>`
    python ledgers.py charge --project <name> [--slots <n>] [--kind <k>] [--hours <h>] [--pool <label>]
    python ledgers.py release <id>            each exit 2 printing `ledgers — refused · forged · …` for a project
                                              that is not this repository's
    python ledgers.py fixture [--case <name>] [--plant <break>]
                                              AC1 to AC7 over a scratch node home and two scratch repositories

THE LEDGERS sit at the node home (`profile.resolve_node_home`, I5), outside every repository:
`<home>/ledgers/hardware.json` (`reservations`, `waiting`, `projects-seen`) and `<home>/ledgers/plan.json`
(`pools`, `reservations`), each `schema = "<major>.<minor>"`. A reader refuses a file whose major passes
LEDGER_SCHEMA_MAJOR, `ledgers — refused · <file> · schema <v> is newer than <major>`, and the admission that read
it admits nothing and journals `ledger-refused`. A reservation past its `expires-utc` reads as released. Every write
holds `<home>/ledgers/.lock` (`locks.hold_lock`), reads both files whole, keeps every key it does not know, and
replaces each through a temp file. The project is never trusted from a caller: `derive_project_name` reads the
basename of the main worktree, the parent of the git common dir, and a charge or release in another project's
name is refused `forged`.

THE CHARGE (S4, S5). `admission.admit` asks `check_ledgers_admission` before it reserves a slot and charges the
reservation id `slots.add_reservation` returned through `write_admitted_charge`; `slots.remove_reservation` releases it.
The scope and `runtime.act-ceiling` are read at each admission through the policy kit's `get`, found from the
call's kit directory as the limit is; a refused read admits nothing and prints `ledgers — refused · <key> ·
<why>`. A reservation's hours are its slots times `derive_estimate_hours`: the nearest-rank p90 of the act records'
`Wall` for its item kind once P90_MIN_ROWS rows exist, the ceiling until then. The scope's checks are cumulative:
`session` none past I24's room; `project` this project's slots against its share of the profile's `capacity`;
`node` every project's slots against `capacity`; `pool` the hours drawn on the act harness's pool against its
`allowance-hours`, and nothing while its `hold-until` lies ahead. A pool whose hold has passed, or with no reading,
is checked against nothing and witnessed `plan-source none`.

A ROW OF THIS PROJECT WHOSE RESERVATION NO LONGER HOLDS A SLOT in this clone's slot ledger is dropped at each
admission (`remove_dead_rows`), since a session's slots end through the in-flight ledger's sweep and its
SubagentStop as well as through `remove_reservation`; the `expires-utc` backstop covers a holder that dies.

WHAT IT DOES NOT CHECK: two projects whose checks both pass before either charges, since the check and the charge
take the lock apart, so a node may run one reservation past its capacity or allowance; two clones of one repository
name on one node, which charge as one project and drop each other's rows as dead; a `waiting` row a dead waiter
left, which stands until its project's next admission empties its queue; and an act record `find` that does not
return within RECORD_BOUND, whose estimate stays at the ceiling.
"""
from __future__ import annotations

import contextlib
import datetime
import fnmatch
import io
import json
import math
import os
import pathlib
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import journal  # noqa: E402
import launch  # noqa: E402
import locks  # noqa: E402
import profile  # noqa: E402
import slots  # noqa: E402

SAY = "ledgers"
LEDGER_SCHEMA_MAJOR = 1
P90_MIN_ROWS = 10          # §8 F2: the act records a kind needs before its p90 replaces the ceiling
SCOPES = ("session", "project", "node", "pool")
SCOPE_KEY, CEILING_KEY, HARNESS_KEY = "runtime.admission-scope", "runtime.act-ceiling", "runtime.act-harness"
HARDWARE, PLAN = "hardware.json", "plan.json"
NONE = "none"
LOCK_WAIT_SECONDS = 10     # how long a writer waits for the ledgers' lock, a bound and not a measure
POLICY_BOUND = 60          # seconds one `policy.py get` may take
RECORD_BOUND = 30          # seconds every `find` and `show` of one act record read may take together, a bound
ACT_HEX_DIGITS = 12        # the act id's hex digits (TOOL-dWellOiledMachine-32 S1), where the `find` split ends
TOTAL_RE = re.compile(r"^[0-9]+ rows match")
FIELD_RE = re.compile(r"^- \*\*([A-Za-z-]+):\*\* (.*)$")
WALL_RE = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")
ACT_FIELDS = ("Item", "Wall", "Tokens-in", "Tokens-out")
# ponytail: one process's p90 per (repository, kind), kept ESTIMATE_TTL_SECONDS, since one `find` of a large tree
# takes many seconds and a supervisor or a waiting call asks again at every beat or poll
ESTIMATE_TTL_SECONDS = 600
ESTIMATES = {}


class Refused(Exception):
    """A refusal by its line; `file` names the ledger file a refused read was of."""

    def __init__(self, line, file=None):
        super().__init__(line)
        self.file = file


# ------------------------------------------------------------------------------------------ reads
def read_utc_now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


def render_utc(at) -> str:
    return at.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(text):
    try:
        return datetime.datetime.strptime(str(text), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None


def resolve_ledgers_dir(home=None) -> pathlib.Path:
    try:
        return pathlib.Path(profile.resolve_node_home() if home is None else home) / "ledgers"
    except ValueError as exc:
        raise Refused(f"{SAY} — refused · node home · {exc}") from None


def read_ledger_file(path) -> dict:
    """One ledger file whole, its sections defaulted; an absent file reads empty. Refused on a newer major."""
    path = pathlib.Path(path)
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        doc = {"schema": f"{LEDGER_SCHEMA_MAJOR}.0"}
    except (OSError, ValueError) as exc:
        raise Refused(f"{SAY} — refused · {path.name} · unreadable: {type(exc).__name__}", path.name) from None
    m = re.fullmatch(r"([0-9]+)\.([0-9]+)", str(doc.get("schema", ""))) if isinstance(doc, dict) else None
    if not m:
        raise Refused(f"{SAY} — refused · {path.name} · no `schema` of `<major>.<minor>`", path.name)
    if int(m.group(1)) > LEDGER_SCHEMA_MAJOR:
        raise Refused(f"{SAY} — refused · {path.name} · schema {doc['schema']} is newer than {LEDGER_SCHEMA_MAJOR}",
                      path.name)
    sections = {"reservations": list, "waiting": list, "projects-seen": dict} if path.name == HARDWARE \
        else {"pools": dict, "reservations": list}
    for key, kind in sections.items():
        if not isinstance(doc.get(key), kind):
            doc[key] = kind()
    return doc


def read_node_ledgers(home=None) -> dict:
    """S3: `{"hardware": doc, "plan": doc}`, a reservation past its `expires-utc` dropped as released."""
    d = resolve_ledgers_dir(home)
    hw, plan = read_ledger_file(d / HARDWARE), read_ledger_file(d / PLAN)
    now = read_utc_now()
    gone = {r.get("id") for r in hw["reservations"] if (parse_utc(r.get("expires-utc")) or now) < now}
    hw["reservations"] = [r for r in hw["reservations"] if r.get("id") not in gone]
    plan["reservations"] = [r for r in plan["reservations"] if r.get("id") not in gone]
    return {"hardware": hw, "plan": plan}


def read_live_reservations(ledger) -> set:
    """The reservation ids holding a slot in this clone's slot ledger."""
    return {slots.read_slot_file(d, "res") for _k, d in slots.read_slot_dirs(ledger)} - {""}


def derive_project_name(repo=None) -> str:
    """F1: the basename of the repository's main worktree, the parent of its git common dir."""
    p = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=str(repo or "."),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                       timeout=POLICY_BOUND)
    if p.returncode or not p.stdout.strip():
        raise Refused(f"{SAY} — refused · {repo or os.getcwd()} is not a git repository")
    return pathlib.Path(p.stdout.strip()).parent.name


def check_project_forged(given, repo=None) -> str:
    """-> the derived project; Refused `forged` where `given` is another."""
    derived = derive_project_name(repo)
    if given != derived:
        raise Refused(f"{SAY} — refused · forged · project {given} is not this repository's {derived}")
    return derived


def read_policy_text(key, repo, here=HERE) -> str:
    """`key` as the policy kit's `get` prints it in `repo`, the kit found from `here` as the slot limit's is."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", here)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", key], cwd=str(repo or "."),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=POLICY_BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        raise Refused(f"{SAY} — refused · {key} · {type(exc).__name__}: {exc}"[:400]) from None
    if p.returncode:
        why = (p.stderr.strip().splitlines() or [f"get exited {p.returncode}"])[-1]
        raise Refused(f"{SAY} — refused · {key} · {why}"[:400])
    return p.stdout.strip()


def read_admission_scope(repo, here=HERE) -> str:
    value = read_policy_text(SCOPE_KEY, repo, here)
    if value not in SCOPES:
        raise Refused(f"{SAY} — refused · {SCOPE_KEY} · {value[:40]!r} is not one of {', '.join(SCOPES)}")
    return value


def read_act_ceiling(repo, here=HERE) -> float:
    value = read_policy_text(CEILING_KEY, repo, here)
    try:
        return float(value)
    except ValueError:
        raise Refused(f"{SAY} — refused · {CEILING_KEY} · {value[:40]!r} is no number of hours") from None


def read_profile_doc(home=None) -> dict:
    """The node profile, `{}` where absent; Refused where invalid, which never degrades to a default."""
    state, doc, reason = profile.read_node_profile(None if home is None else home)
    if state == "invalid":
        raise Refused(f"{SAY} — refused · {profile.PROFILE_NAME} · {reason}"[:400])
    return doc or {}


def resolve_act_pool(repo, here=HERE, doc=None):
    """The pool the act harness's `[[harness]]` row names in the profile; None where no row does."""
    rows = (doc if doc is not None else read_profile_doc()).get("harness") or []
    if not rows:
        return None
    try:
        name = read_policy_text(HARNESS_KEY, repo, here)
    except Refused:   # ponytail: an unread harness weighs against no pool, as a profile without one does
        return None
    return next((r.get("pool") for r in rows if r.get("name") == name), None)


def read_pool_reading(ledgers, pool):
    """The pool's reading, or None where it has none or its `hold-until` has passed."""
    reading = ledgers["plan"]["pools"].get(pool) if pool else None
    if not isinstance(reading, dict):
        return None
    hold = parse_utc(reading.get("hold-until"))
    return None if hold is not None and hold <= read_utc_now() else reading


# ------------------------------------------------------------------------------------------ the estimate
def run_record_cli(repo, args, timeout) -> str:
    """The memory-tree kit's `gov_record.py <args>` in `repo` -> its stdout; ValueError naming a failure."""
    kit = launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE)
    p = subprocess.run([sys.executable, str(kit / "gov_record.py"), *args], cwd=str(repo or "."), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=timeout)
    if p.returncode:
        raise ValueError(f"record {args[0]} exited {p.returncode}: " + (p.stderr.strip().splitlines() or [""])[-1])
    return p.stdout


def read_act_records(repo, build=None) -> list:
    """S4: `{key, Item, Wall, Tokens-in, Tokens-out}` of every act record `record find --kind act` lists, a query
    printing its total line split by a `--paths` glob one hex digit longer until none does, each row's fields
    read through `record show`. ValueError, LookupError or TimeoutExpired where a read fails or passes RECORD_BOUND."""
    end = time.monotonic() + RECORD_BOUND

    def read_left():
        left = end - time.monotonic()
        if left <= 0:
            raise ValueError(f"the act records were not read within {RECORD_BOUND}s")
        return left
    base = ["find", "--kind", "act"] + (["--build", build] if build else [])
    keys, todo = [], [None]
    while todo:
        p = todo.pop(0)
        lines = [ln for ln in run_record_cli(repo, base + ([] if p is None else ["--paths", f"*-act-{p}*.md"]),
                                             read_left()).splitlines() if ln.strip()]
        if lines and TOTAL_RE.match(lines[-1]) and len(p or "") < ACT_HEX_DIGITS:
            todo += [(p or "") + h for h in "0123456789abcdef"]
            continue
        keys += [ln.split(" · ")[0].strip() for ln in lines if not TOTAL_RE.match(ln)]
    rows = []
    for key in dict.fromkeys(keys):   # a record two globs match is read once
        fields = {"key": key}
        for ln in run_record_cli(repo, ["show", key], read_left()).splitlines():
            m = FIELD_RE.match(ln.strip())
            if m and m.group(1) in ACT_FIELDS:
                fields.setdefault(m.group(1), m.group(2).strip())
        rows.append(fields)
    return rows


def parse_wall_seconds(text):
    """`45s`, `7m47s` or `1h02m` as seconds; None for `withheld` or anything else."""
    m = WALL_RE.fullmatch(str(text or "").strip())
    if not m or not any(m.groups()):
        return None
    h, mi, s = (int(g or 0) for g in m.groups())
    return h * 3600 + mi * 60 + s


def derive_estimate_hours(kind, repo, ceiling) -> float:
    """S4: the nearest-rank p90 of the `Wall` of the act records whose `Item` is `kind`, in hours, once
    P90_MIN_ROWS exist; `ceiling` until then, and where the read fails."""
    if not str(kind).startswith("item."):   # ponytail: only an item kind has act records, so no read is run
        return ceiling
    held = ESTIMATES.get((str(repo), kind))
    if held is not None and time.monotonic() - held[0] < ESTIMATE_TTL_SECONDS:
        p90 = held[1]
    else:
        try:
            rows = read_act_records(repo)
        except (ValueError, LookupError, OSError, subprocess.TimeoutExpired):
            rows = []
        walls = sorted(w for r in rows if r.get("Item") == kind and (w := parse_wall_seconds(r.get("Wall"))) is not None)
        p90 = round(walls[math.ceil(0.9 * len(walls)) - 1] / 3600, 6) if len(walls) >= P90_MIN_ROWS else None
        ESTIMATES[(str(repo), kind)] = (time.monotonic(), p90)
    return ceiling if p90 is None else p90


# ------------------------------------------------------------------------------------------ the checks
def derive_scope_checks(scope) -> list:
    return list(SCOPES[:SCOPES.index(scope) + 1])


def derive_project_caps(capacity, ledgers, doc, project=None) -> dict:
    """S6: each contending project's cap, `project` counted as contending: the capacity alone, else
    `floor(capacity * share / sum of the contending shares)`, at least 1."""
    hw = ledgers["hardware"]
    contending = {r.get("project") for r in hw["reservations"]} | {w.get("project") for w in hw["waiting"]}
    contending = (contending | ({project} if project else set())) - {None}
    shares = {r.get("name"): r.get("share", 1) for r in (doc or {}).get("project") or []}
    if len(contending) <= 1:
        return {p: capacity for p in contending}
    total = sum(shares.get(p, 1) for p in contending)
    return {p: max(1, capacity * shares.get(p, 1) // total) for p in contending}


def check_admission_scope(scope, ledgers, reservation, project, doc=None):
    """S5: None where `reservation` fits every check `scope` names, else the line saying what it waits for."""
    names, doc = derive_scope_checks(scope), doc or {}
    capacity, rows, size = doc.get("capacity"), ledgers["hardware"]["reservations"], int(reservation["slots"])
    if "project" in names and capacity:
        cap = derive_project_caps(capacity, ledgers, doc, project)[project]
        held = sum(int(r.get("slots") or 0) for r in rows if r.get("project") == project)
        if held + size > cap:
            return f"{SAY} — waiting · project {project} · {held} + {size} slots past its cap {cap}"
    if "node" in names and capacity:
        held = sum(int(r.get("slots") or 0) for r in rows)
        if held + size > capacity:
            return f"{SAY} — waiting · node · {held} + {size} slots past its capacity {capacity}"
    pool = reservation.get("pool")
    reading = read_pool_reading(ledgers, pool) if "pool" in names else None
    if reading:
        if parse_utc(reading.get("hold-until")):
            return f"{SAY} — waiting · pool {pool} · held until {reading['hold-until']}"
        drawn = round(sum(float(r.get("hours") or 0) for r in ledgers["plan"]["reservations"] if r.get("pool") == pool), 6)
        allowance = float(reading.get("allowance-hours") or 0)
        if drawn + float(reservation["hours"]) > allowance:
            return f"{SAY} — waiting · pool {pool} · {drawn} + {reservation['hours']} hours past its allowance {allowance}"
    return None


# ------------------------------------------------------------------------------------------ the writer
def write_ledger_files(d, ledgers) -> None:
    d.mkdir(parents=True, exist_ok=True)
    for name, doc in ((HARDWARE, ledgers["hardware"]), (PLAN, ledgers["plan"])):
        tmp = d / f".{name}.{secrets.token_hex(4)}.tmp"
        tmp.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, d / name)


@contextlib.contextmanager
def write_ledgers(home=None):
    """The ledgers read whole under their lock, written back at the body's end unless it set `keep`."""
    d = resolve_ledgers_dir(home)
    with locks.hold_lock(d / ".lock", wait_s=LOCK_WAIT_SECONDS):
        led = read_node_ledgers(home)
        yield led
        if not led.pop("keep", False):
            write_ledger_files(d, led)


def remove_dead_rows(ledgers, project, live) -> int:
    """Drop `project`'s rows whose reservation holds no slot in `live` -> the rows dropped."""
    dead = {r.get("id") for r in ledgers["hardware"]["reservations"] if r.get("project") == project
            and r.get("id") not in live}
    ledgers["hardware"]["reservations"] = [r for r in ledgers["hardware"]["reservations"] if r.get("id") not in dead]
    ledgers["plan"]["reservations"] = [r for r in ledgers["plan"]["reservations"] if r.get("id") not in dead]
    return len(dead)


def charge_reservation(reservation, repo=None, home=None, live=None) -> str:
    """S2, S4: one reservation charged to both ledgers under one id -> the id. `reservation` holds `id`,
    `project`, `slots`, `kind`, `act`, `hours`, `pool`, `plan-source` and `plan-age-seconds`."""
    project = check_project_forged(reservation["project"], repo)
    now = read_utc_now()
    hours = float(reservation.get("hours") or 0)
    with write_ledgers(home) as led:
        if live is not None:
            remove_dead_rows(led, project, set(live) | {reservation["id"]})
        led["hardware"]["reservations"].append({
            "id": reservation["id"], "project": project, "slots": int(reservation["slots"]),
            "kind": reservation.get("kind") or NONE, "act": reservation.get("act") or NONE,
            "charged-utc": render_utc(now), "expires-utc": render_utc(now + datetime.timedelta(hours=hours)),
            "plan-source": reservation.get("plan-source") or NONE,
            "plan-age-seconds": reservation.get("plan-age-seconds")})
        led["plan"]["reservations"].append({"id": reservation["id"], "project": project,
                                            "pool": reservation.get("pool") or NONE, "hours": hours})
        led["hardware"]["projects-seen"][project] = render_utc(now)
    return reservation["id"]


def release_reservation(rid, repo=None, home=None) -> int:
    """S2, S4: both rows of `rid` removed -> the hardware rows removed; 0, nothing written, where none holds it."""
    if not any(r.get("id") == rid for r in read_node_ledgers(home)["hardware"]["reservations"]):
        return 0
    project = derive_project_name(repo)
    with write_ledgers(home) as led:
        rows = [r for r in led["hardware"]["reservations"] + led["plan"]["reservations"] if r.get("id") == rid]
        other = next((r.get("project") for r in rows if r.get("project") != project), None)
        if other is not None:   # raised inside the hold, so nothing is written
            raise Refused(f"{SAY} — refused · forged · project {other} is not this repository's {project}")
        n = sum(1 for r in led["hardware"]["reservations"] if r.get("id") == rid)
        for doc in (led["hardware"], led["plan"]):
            doc["reservations"] = [r for r in doc["reservations"] if r.get("id") != rid]
    return n


def write_plan_reading(pool, allowance_hours, source, reset_utc=None, home=None) -> None:
    """S8: the pool's reading; `reset_utc`, an instant or its UTC text, is the `hold-until` no admission passes."""
    hold = render_utc(reset_utc) if isinstance(reset_utc, datetime.datetime) else str(reset_utc or "")
    with write_ledgers(home) as led:
        led["plan"]["pools"][pool] = {"allowance-hours": allowance_hours, "source": source,
                                      "read-utc": render_utc(read_utc_now()), "hold-until": hold}


def write_waiting_row(repo=None, home=None) -> None:
    """S6: this project waits, so it contends for its share."""
    project = derive_project_name(repo)
    with write_ledgers(home) as led:
        if any(w.get("project") == project for w in led["hardware"]["waiting"]):
            led["keep"] = True
        else:
            led["hardware"]["waiting"].append({"project": project, "since-utc": render_utc(read_utc_now())})


def remove_waiting_row(repo=None, home=None) -> None:
    rows = read_node_ledgers(home)["hardware"]["waiting"]
    if not rows:   # read before the project, so an admission with nothing waiting runs no git
        return
    project = derive_project_name(repo)
    if not any(w.get("project") == project for w in rows):
        return
    with write_ledgers(home) as led:
        led["hardware"]["waiting"] = [w for w in led["hardware"]["waiting"] if w.get("project") != project]


# ------------------------------------------------------------------------------------------ admission's calls
def print_refusal(line, call, seen, file=None) -> None:
    """A line `admit` waits on, printed once per admission; a refused ledger file journaled `ledger-refused`."""
    if line in seen:
        return
    seen.add(line)
    print(line, file=sys.stderr, flush=True)
    if file:
        kind, _sep, who = str(call.get("owner") or "act:pending").partition(":")
        try:
            journal.write_journal_line("ledger-refused", {"session" if kind == "session" else "act": who or "pending",
                                                          "file": file}, root=call.get("repo"))
        except (ValueError, OSError):
            pass


def check_ledgers_admission(call, size, ledger, seen):
    """S4-S6, before `admit` reserves: -> `(draft, None)`, the reservation to charge once its id is known, or
    `(None, why)`, the line it waits on, printed once per admission."""
    repo, here = call.get("repo") or os.getcwd(), call.get("here") or HERE
    try:
        scope, ceiling = read_admission_scope(repo, here), read_act_ceiling(repo, here)
        project, led, doc = derive_project_name(repo), read_node_ledgers(), read_profile_doc()
    except Refused as exc:
        print_refusal(str(exc), call, seen, exc.file)
        return None, str(exc)
    remove_dead_rows(led, project, read_live_reservations(ledger))
    pool = resolve_act_pool(repo, here, doc)
    reading = read_pool_reading(led, pool)
    read_at = parse_utc((reading or {}).get("read-utc"))
    kind = call.get("item") or call.get("kind") or "agent"
    owner = str(call.get("owner") or "")
    draft = {"project": project, "slots": int(size), "kind": kind,
             "act": call.get("act") or (owner[4:] if owner.startswith("act:") else NONE),
             "hours": round(int(size) * derive_estimate_hours(kind, repo, ceiling), 6), "pool": pool or NONE,
             "plan-source": reading.get("source") if reading else NONE,
             "plan-age-seconds": int((read_utc_now() - read_at).total_seconds()) if read_at else None, "scope": scope}
    why = check_admission_scope(scope, led, draft, project, doc)
    if why:
        print_refusal(why, call, seen)
        return None, why
    return draft, None


def write_admitted_charge(draft, res, call, ledger, seen):
    """S4: the draft charged under `res`, under every scope -> None, or the line it waits on where it failed."""
    try:
        charge_reservation(dict({k: v for k, v in draft.items() if k != "scope"}, id=res), call.get("repo"),
                           live=read_live_reservations(ledger))
    except (Refused, TimeoutError, OSError) as exc:
        line = str(exc) if isinstance(exc, Refused) else f"{SAY} — refused · charge · {type(exc).__name__}: {exc}"
        print_refusal(line[:400], call, seen)
        return line
    return None


# ------------------------------------------------------------------------------------------ the CLI
def render_ledger_status(home=None) -> list:
    """S7's lines."""
    d = resolve_ledgers_dir(home)
    led, doc = read_node_ledgers(home), read_profile_doc(home)
    lines = [f"{SAY} — {d.as_posix()}"]
    for label, r in sorted(led["plan"]["pools"].items()):
        lines.append(f"pool {label} · allowance {r.get('allowance-hours')} hours · source {r.get('source')} · read "
                     f"{r.get('read-utc')} · hold-until {r.get('hold-until') or NONE}")
    by = {}
    hours = {r.get("id"): float(r.get("hours") or 0) for r in led["plan"]["reservations"]}
    for r in led["hardware"]["reservations"]:
        n, s, h = by.get(r.get("project"), (0, 0, 0.0))
        by[r.get("project")] = (n + 1, s + int(r.get("slots") or 0), h + hours.get(r.get("id"), 0.0))
    lines += [f"project {p} · {n} reservations · {s} slots · {round(h, 6)} hours" for p, (n, s, h) in sorted(by.items())]
    lines += [f"waiting — {w.get('project')} · since {w.get('since-utc')}" for w in led["hardware"]["waiting"]]
    seen = led["hardware"]["projects-seen"]
    lines += [f"unaccounted — {r['name']}" for r in doc.get("project") or [] if r.get("name") not in seen]
    return lines


def run_charge_cli(argv) -> int:
    opts = dict(zip(argv[::2], argv[1::2]))
    if len(argv) % 2 or not set(opts) <= {"--project", "--slots", "--kind", "--hours", "--pool"} or "--project" not in opts:
        return -1
    reservation = {"id": "r-" + secrets.token_hex(4), "project": opts["--project"], "slots": int(opts.get("--slots", 1)),
                   "kind": opts.get("--kind", NONE), "hours": float(opts.get("--hours", 0)),
                   "pool": opts.get("--pool", NONE), "plan-source": NONE, "plan-age-seconds": None}
    rid = charge_reservation(reservation, os.getcwd())
    print(f"{SAY} — charged · {rid} · {reservation['project']} · {reservation['slots']} slots · "
          f"{reservation['hours']} hours")
    return 0


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):   # the fixture runs a verb under a captured stdout
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        if argv == ["status"]:
            print("\n".join(render_ledger_status()))
            return 0
        if len(argv) == 3 and argv[:2] == ["checks", "--scope"] and argv[2] in SCOPES:
            print(f"admission-scope — {argv[2]} · checks {' '.join(derive_scope_checks(argv[2]))}")
            return 0
        if argv[:1] == ["charge"] and (rc := run_charge_cli(argv[1:])) >= 0:
            return rc
        if argv[:1] == ["release"] and len(argv) == 2:
            print(f"{SAY} — released · {argv[1]} · {release_reservation(argv[1], os.getcwd())}")
            return 0
        if argv[:1] == ["fixture"]:
            opts = dict(zip(argv[1::2], argv[2::2]))
            if len(argv) % 2 and set(opts) <= {"--case", "--plant"} and opts.get("--case") in (None, *CASES) \
                    and opts.get("--plant") in (None, *PLANTS):
                return run_fixture(opts.get("--case"), opts.get("--plant"))
    except Refused as exc:
        print(str(exc))
        return 2
    except (TimeoutError, ValueError) as exc:
        print(f"{SAY} — refused · {exc}")
        return 2
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
FX_ITEM = "fx"   # no item kind, so its estimate is the ceiling with no act record read
FX_KIND = "item.build.unit"


class Fixture:
    """A scratch node home holding a planted profile, and two scratch repositories `pa` and `pb`, each with a
    committed policy of its scope and a limit of 8, under one short temp directory."""

    def __init__(self, scopes=("pool", "pool"), capacity=8, shares=(1, 1), extra=()):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="lg-"))
        self.home = self.top / "node"
        self.home.mkdir()
        self.saved = os.environ.get("GOV_NODE_HOME")
        os.environ["GOV_NODE_HOME"] = str(self.home)
        rows = "".join(f'\n[[project]]\nname = "{n}"\nshare = {s}\n' for n, s in (*zip(("pa", "pb"), shares), *extra))
        (self.home / profile.PROFILE_NAME).write_text(
            f'schema = "1.0"\ncapacity = {capacity}\n\n[[harness]]\nname = "claude-code"\npool = "personal"\n{rows}',
            encoding="utf-8", newline="\n")
        self.repos = {}
        for name, scope in zip(("pa", "pb"), scopes):
            repo = self.top / name
            repo.mkdir()
            for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
                self.run_git(repo, *args)
            (repo / ".governance").mkdir()
            (repo / ".governance" / "policy.toml").write_text(
                f'[runtime]\nagents-in-flight = 8\nadmission-scope = "{scope}"\n', encoding="utf-8", newline="\n")
            self.run_git(repo, "add", ".governance/policy.toml")
            self.run_git(repo, "commit", "-q", "--no-verify", "-m", "fixture")
            self.repos[name] = repo

    def run_git(self, repo, *args):
        return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args],
                              cwd=str(repo), capture_output=True, text=True, encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL, timeout=POLICY_BOUND)

    def run_admit(self, name, size, item=FX_ITEM):
        """One driver call of `size` in repository `name`, asked once -> (outcome, id or ticket, stderr); a held
        call's ticket is given up, so the next call is asked on its own."""
        import admission   # here: admission imports this module
        repo = self.repos[name]
        call = {"kind": "workflow", "owner": "act:pending", "run": "act:pending", "ttl": 600, "origin": "driver",
                "repo": repo, "here": HERE, "pid": os.getpid(), "item": item}
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            outcome, got = admission.admit(call, size, wait_s=0)
        if outcome == "held":
            slots.remove_ticket(slots.resolve_ledger(repo), got)
        return outcome, got, err.getvalue()

    def read_files(self):
        d = resolve_ledgers_dir()
        return {n: json.loads((d / n).read_text(encoding="utf-8")) if (d / n).is_file() else None for n in (HARDWARE, PLAN)}

    def read_bytes(self):
        d = resolve_ledgers_dir()
        return {n: (d / n).read_bytes() if (d / n).is_file() else None for n in (HARDWARE, PLAN)}

    def run_cli(self, name, argv):
        """`ledgers.py <argv>` run in-process from repository `name` -> (exit, stdout)."""
        out, here = io.StringIO(), os.getcwd()
        os.chdir(self.repos[name])
        try:
            with contextlib.redirect_stdout(out):
                rc = main(argv)
        finally:
            os.chdir(here)
        return rc, out.getvalue()

    def remove(self):
        for repo in self.repos.values():
            ledger = slots.resolve_ledger(repo)
            for res in read_live_reservations(ledger):
                slots.remove_reservation(ledger, res)
        if self.saved is None:
            os.environ.pop("GOV_NODE_HOME", None)
        else:
            os.environ["GOV_NODE_HOME"] = self.saved
        shutil.rmtree(self.top, ignore_errors=True)


def run_case_charge(plant):
    """AC1: a fan-three call in `pa` charges one reservation to both files under one id; `release` empties both."""
    fx = Fixture()
    try:
        outcome, res, err = fx.run_admit("pa", 3)
        got = fx.read_files()
        hw, plan = (got[HARDWARE] or {}).get("reservations", []), (got[PLAN] or {}).get("reservations", [])
        inside = any(str(resolve_ledgers_dir()).startswith(str(r)) for r in fx.repos.values())
        slots.remove_reservation(slots.resolve_ledger(fx.repos["pa"]), res)
        after = fx.read_files()
        return [("AC1 the fan-three call is admitted and charged to both files under one id, outside every repository",
                 outcome == "admitted" and not inside and len(hw) == 1 and len(plan) == 1 and hw[0]["id"] == res
                 and plan[0]["id"] == res and hw[0]["slots"] == 3 and hw[0]["project"] == "pa"
                 and plan[0]["hours"] == 4.5, (outcome, err, got)),
                ("AC1 the hardware row carries its plan witness", bool(hw) and "plan-source" in hw[0]
                 and "plan-age-seconds" in hw[0], hw),
                ("AC1 the release empties both", after[HARDWARE]["reservations"] == [] and after[PLAN]["reservations"] == [],
                 after)]
    finally:
        fx.remove()


def run_case_one_plan(plant):
    """AC2: `pa` under `session` and `pb` under `pool` on one six-hour pool: `pa`'s charge holds `pb` back; a limit
    hold stops `pb` until its reset."""
    fx = Fixture(scopes=("session", "pool"))
    try:
        write_plan_reading("personal", 6, "fixture")
        a, res, _ = fx.run_admit("pa", 3)
        b, _, berr = fx.run_admit("pb", 2)
        got = fx.read_files()
        stands = [r["id"] for r in got[HARDWARE]["reservations"]] == [res] and [r["id"] for r in got[PLAN]["reservations"]] == [res]
        slots.remove_reservation(slots.resolve_ledger(fx.repos["pa"]), res)
        ahead = read_utc_now() + datetime.timedelta(hours=1)
        write_plan_reading("personal", 0, "limit-hold", ahead)
        held, _, herr = fx.run_admit("pb", 1)
        write_plan_reading("personal", 0, "limit-hold", read_utc_now() - datetime.timedelta(minutes=1))
        after, _, aerr = fx.run_admit("pb", 1)
        return [("AC2 pa's fan-three call under session is admitted and stands in both files", a == "admitted" and stands,
                 (a, got)),
                ("AC2 pb's fan-two call waits, 4.5 and 3 hours past 6", b == "held" and "past its allowance 6" in berr,
                 (b, berr)),
                ("AC2 under a limit hold pb admits nothing on the pool until its reset", held == "held"
                 and f"held until {render_utc(ahead)}" in herr and after == "admitted", (held, herr, after, aerr))]
    finally:
        fx.remove()


def run_case_shares(plant):
    """AC3: capacity 8, shares 3 and 1, both contending for eight slots: `pa` admitted 6, `pb` 2; and the four
    `checks` lines."""
    fx = Fixture(scopes=("project", "project"), shares=(3, 1))
    try:
        write_waiting_row(fx.repos["pb"])
        na = sum(fx.run_admit("pa", 1)[0] == "admitted" for _i in range(8))
        nb = sum(fx.run_admit("pb", 1)[0] == "admitted" for _i in range(8))
        lines = [fx.run_cli("pa", ["checks", "--scope", s])[1].strip() for s in SCOPES]
        want = [f"admission-scope — {s} · checks {' '.join(SCOPES[:i + 1])}" for i, s in enumerate(SCOPES)]
        return [("AC3 pa is admitted 6 and pb 2 by their shares", (na, nb) == (6, 2), (na, nb)),
                ("AC3 checks prints each scope's cumulative list", lines == want, lines)]
    finally:
        fx.remove()


def run_case_forged(plant):
    """AC4: a charge naming `pb` run from `pa`, and a release from `pa` of `pb`'s reservation, each exit 2 `forged`,
    both files unchanged."""
    fx = Fixture()
    try:
        rc0, out0 = fx.run_cli("pb", ["charge", "--project", "pb", "--slots", "2", "--hours", "1"])
        rid = out0.split(" · ")[1] if " · " in out0 else ""
        before = fx.read_bytes()
        rc1, out1 = fx.run_cli("pa", ["charge", "--project", "pb"])
        rc2, out2 = fx.run_cli("pa", ["release", rid])
        return [("AC4 pb's own charge lands", rc0 == 0 and bool(rid), (rc0, out0)),
                ("AC4 a charge naming pb from pa exits 2 printing forged", rc1 == 2 and "forged" in out1, (rc1, out1)),
                ("AC4 a release of pb's reservation from pa exits 2 printing forged", rc2 == 2 and "forged" in out2,
                 (rc2, out2)),
                ("AC4 both files are unchanged", fx.read_bytes() == before, "changed")]
    finally:
        fx.remove()


def run_case_schema(plant):
    """AC5: `hardware.json` at schema 2.0: a call from `pa` prints the refusal, admits nothing, and journals one
    `ledger-refused` line."""
    fx = Fixture()
    try:
        d = resolve_ledgers_dir()
        d.mkdir(parents=True)
        (d / HARDWARE).write_text('{"schema": "2.0"}\n', encoding="utf-8", newline="\n")
        outcome, _, err = fx.run_admit("pa", 1)
        log = journal.resolve_journal_root(fx.repos["pa"]) / journal.PRODUCER_FILES[journal.PRODUCER]
        lines = [ln for ln in (log.read_text(encoding="utf-8").splitlines() if log.is_file() else [])
                 if "class=ledger-refused" in ln]
        return [("AC5 the newer schema is refused by its line and nothing is admitted", outcome == "held"
                 and "ledgers — refused · hardware.json · schema 2.0 is newer than 1" in err, (outcome, err)),
                ("AC5 runtime.log gains one class=ledger-refused line", len(lines) == 1, lines)]
    finally:
        fx.remove()


FX_FIND_CAP = 4   # the stub `find`'s cap, below ten so the split past the total line is exercised


def build_record_stub(walls):
    """A `run_record_cli` stand-in over act records of FX_KIND whose `Wall` is each of `walls` minutes, its `find`
    capped at FX_FIND_CAP rows with the total line past it, as the real one is at 40."""
    recs = {}
    for w in walls:
        act = secrets.token_hex(6)
        path = f"memory/builds/fx/build/2026-12-14-build-TOOL-fx-1-act-{act}.md"
        recs[pathlib.Path(path).stem] = (path, f"# act act-{act}\n\n- **Act:** act-{act}\n- **Item:** {FX_KIND}\n"
                                               f"- **Tokens-in:** 10\n- **Tokens-out:** 5\n- **Wall:** {w}m00s\n")

    def run_stub(repo, args, timeout):
        if args[0] == "show":
            return recs[args[1]][1]
        glob = args[args.index("--paths") + 1] if "--paths" in args else "*"
        hits = sorted((k, p) for k, (p, _t) in recs.items() if fnmatch.fnmatchcase(p, glob))
        lines = [f"{k} · act · fx · 100 · {p}:1" for k, p in hits[:FX_FIND_CAP]]
        return "\n".join(lines + ([f"{len(hits)} rows match; narrow with --kind, --build or --paths"]
                                  if len(hits) > FX_FIND_CAP else [])) + "\n"
    return run_stub


def run_case_estimate(plant):
    """AC6: ten act records of `item.build.unit` walling 1 to 10 minutes size a fan-one reservation at 0.15 hours;
    nine leave it at the ceiling, 1.5."""
    fx = Fixture()
    saved = globals()["run_record_cli"]
    try:
        hours = []
        for walls in (range(1, 11), range(1, 10)):
            globals()["run_record_cli"] = build_record_stub(walls)
            ESTIMATES.clear()
            outcome, res, err = fx.run_admit("pa", 1, FX_KIND)
            plan = fx.read_files()[PLAN] or {}
            hours.append(next((r["hours"] for r in plan.get("reservations", []) if r["id"] == res), (outcome, err)))
            slots.remove_reservation(slots.resolve_ledger(fx.repos["pa"]), res)
        return [("AC6 ten rows size the reservation at their p90, 0.15 hours", hours[0] == 0.15, hours),
                ("AC6 nine rows leave it at the ceiling, 1.5 hours", hours[1] == 1.5, hours)]
    finally:
        globals()["run_record_cli"] = saved
        fx.remove()


def run_case_unaccounted(plant):
    """AC7: a profile naming a third project that never charges: `status` prints `unaccounted — pc`."""
    fx = Fixture(extra=(("pc", 1),))
    try:
        fx.run_admit("pa", 1)
        fx.run_admit("pb", 1)
        rc, out = fx.run_cli("pa", ["status"])
        return [("AC7 status reports pc unaccounted, and no project that charged", rc == 0 and "unaccounted — pc" in out
                 and "unaccounted — pa" not in out and "unaccounted — pb" not in out, (rc, out))]
    finally:
        fx.remove()


CASE_RUNS = {"charge": run_case_charge, "one-plan": run_case_one_plan, "shares": run_case_shares,
             "forged": run_case_forged, "schema": run_case_schema, "estimate": run_case_estimate,
             "unaccounted": run_case_unaccounted}
CASES = set(CASE_RUNS)
# Each case's planted break, the arm's red: a charge skipped under `session`, equal caps, a forged project
# admitted, a newer major read, the estimate ignoring the rows.
PLANTS = {"skip-charge-session": "one-plan", "equal-caps": "shares", "forged-admitted": "forged",
          "newer-read": "schema", "ignore-rows": "estimate"}


@contextlib.contextmanager
def set_plant(plant):
    names = ("write_admitted_charge", "derive_project_caps", "check_project_forged", "LEDGER_SCHEMA_MAJOR",
             "derive_estimate_hours")
    saved = {n: globals()[n] for n in names}
    g = globals()
    if plant == "skip-charge-session":
        g["write_admitted_charge"] = lambda draft, res, call, ledger, seen: (
            None if draft["scope"] == "session" else saved["write_admitted_charge"](draft, res, call, ledger, seen))
    elif plant == "equal-caps":
        g["derive_project_caps"] = lambda capacity, ledgers, doc, project=None: saved["derive_project_caps"](
            capacity, ledgers, {}, project)
    elif plant == "forged-admitted":
        g["check_project_forged"] = lambda given, repo=None: given
    elif plant == "newer-read":
        g["LEDGER_SCHEMA_MAJOR"] = 2
    elif plant == "ignore-rows":
        g["derive_estimate_hours"] = lambda kind, repo, ceiling: ceiling
    try:
        yield
    finally:
        g.update(saved)


def run_fixture(name=None, plant=None) -> int:
    """Each case over a fresh scratch node home: one `ledgers: ok|FAIL · <case> · <check>` line per check."""
    bad = 0
    for case_name in [name] if name else list(CASE_RUNS):
        try:
            with set_plant(plant):
                results = CASE_RUNS[case_name](plant)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case_name} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    import ledgers   # the importable module, the one admission and slots call, so a plant reaches them
    sys.exit(ledgers.main(sys.argv[1:]))
