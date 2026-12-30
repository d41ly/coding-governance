#!/usr/bin/env python3
"""check_currency.py — `kits.currency`: how many releases of the kits this install is behind, with no gov checkout beside
it (DEPL-dShippedRelease-7).

    python check_currency.py measure [--now <UTC instant>] [--record-only]
                                                             ask the kits' repository, record the answer, act on it
    python check_currency.py tick [--now <UTC instant>]      the same, as the cadence row `kits-currency` runs it
    python check_currency.py adopters                        what the cadence row `kits-adopters` runs: `kits.adopters`,
                                                             the deployer's `adopter_reading.py read`, where one is installed
    python check_currency.py --leg                           grade the record under `currency.on-behind = "red"`, offline
    python check_currency.py --fixture --plant <case>        one planted case · --selftest runs every one

THE COUNT. The receipt says which release the kits came from and at which address. `measure` asks that address for its
release tags in one bounded `git ls-remote` and counts the ones newer than that release. An install that came from no
release counts the tags dated after the day the receipt was last committed (UTC): it may miss a release of that same day,
and never counts one it already has.

THE VERDICTS. `level`, nothing newer; `within`, at or under `currency.max-behind`; `over`, above it; `source`, the kits' own
repository, which asks nobody; and `unverified`, with its reason: a receipt that names no address or contradicts itself, a
remote that did not answer or lists no release, a release that remote does not list, a day nothing here can say. A read that
failed is never `level`.

THE RECORD is `<git common dir>/govkit/currency/<HEAD sha>.json`, whole or absent: never in the work tree, never committed.
It holds the figures, the two cadence keys it ran under, the calls the forwarders journaled in this work tree and the
receipt's upgrade steps that are not applied, both of which only this clone can read. A clone made for one bar holds none, so
`measure --record-only` leaves the bar's leg one to grade: it asks, records and prints, and raises nothing under any value.

PAST THE BOUND, `currency.on-behind`: `note` prints its line; `owner-item` raises one owner item, `currency-behind`, keyed by
the newest tag, so a second run at that tag opens none; `red` raises nothing and leaves the record to `--leg`, which reads
HEAD's or else its nearest ancestor's, and fails on a count over the bound, on an `unverified` record, on none at all and on
one older than `currency.max-age-days`, naming its age: a machine that stopped measuring keeps an old answer for ever.

Exit 0 measured, whatever the verdict, or nothing to measure; 1 a red leg, a record that was not written or an owner item
that was not raised; 2 a call of another shape, or no repository.

WHAT IT DOES NOT CHECK: which kit a release moved, which an advertisement does not say
and `kits.adopters` does; that a listed tag is on the kits' default branch; and that the receipt is true of the files, which
`check-receipt.py` beside this file grades.
"""
import argparse
import concurrent.futures
import contextlib
import datetime
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
from unittest import mock

HERE = pathlib.Path(os.path.abspath(__file__)).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import receipt_fields  # noqa: E402  the one reader of what a receipt says of its source
from held_halves import write_replace  # noqa: E402  the kit's one temp-then-replace writer
from regen import run_bounded  # noqa: E402  the kit's one bounded runner
from verdict_backends import (build_scratch_dir, read_common_dir, read_policy_value,  # noqa: E402
                              resolve_kit_dir, run_git)

# >>> remote_probe_py -- canonical copy: remote_probe.py in the gov lib dir (byte-identical; gated)
#: A release tag of the kits, `gov/v<ISO date>.<number>`, the date in UTC.
RELEASE_TAG_RE = re.compile(r"gov/v(\d{4}-\d{2}-\d{2})\.(\d+)")


def read_remote_refs(remote, *patterns, symref=False, cwd=None, timeout=20):
    """`(rows, "")`, what `remote` advertises under `patterns` as `(sha, ref)` pairs, or `(None, why)` where it did not
    answer: a remote that holds none of them answers `[]`, so the two are never one reading. With `symref` a symbolic ref
    adds its own pair, `("ref: <the ref it names>", ref)`. One `git ls-remote` from `cwd`, at most `timeout` seconds, that
    fetches nothing and asks nobody for a credential. `why` completes a sentence whose subject is the remote and never
    spells the remote nor what git said of it, since either may hold a secret."""
    held = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY")
    env = {**{k: v for k, v in os.environ.items() if k not in held}, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    argv = ["git", "ls-remote", *(["--symref"] if symref else []), "--", str(remote), *patterns]
    try:
        status, out, _err = run_bounded(argv, None if cwd is None else str(cwd), timeout, env=env)
    except OSError as exc:
        return None, f"did not answer ({type(exc).__name__})"
    if status != 0:
        return None, f"did not answer ({f'nothing within {timeout} s' if status == 'TIMEOUT' else f'exit {status}'})"
    pairs = (ln.split("\t") for ln in out.splitlines())
    return [(p[0], p[1].strip()) for p in pairs if len(p) == 2 and re.fullmatch(r"[0-9a-f]{40,64}|ref: \S+", p[0])], ""


def derive_release_rows(rows):
    """The release tags among `read_remote_refs`' `rows` as `{tag, sha, date, n}`, `sha` the commit each tags, by date and
    then number. A lightweight tag advertises no peeled `<ref>^{}` pair and is left out, and so is one with no real date."""
    import datetime
    found = []
    for sha, ref in rows:
        hit = RELEASE_TAG_RE.fullmatch(ref.removeprefix("refs/tags/").removesuffix("^{}")) if ref.endswith("^{}") else None
        try:
            if hit and datetime.date.fromisoformat(hit[1]):
                found.append({"tag": hit[0], "sha": sha, "date": hit[1], "n": int(hit[2])})
        except ValueError:
            continue
    return sorted(found, key=lambda r: (r["date"], r["n"]))
# <<< remote_probe_py


SAY = "currency"
RECEIPT = ".governance/install.json"
TAG_GLOB = "refs/tags/gov/v*"
#: Where the records sit under the git common directory, the deployer's own state folder there.
RECORD_HOME = ("govkit", "currency")
JOURNAL = "govkit/shim-calls.jsonl"
RECORD_SCHEMA = 1
VERDICTS = ("level", "within", "over", "source", "unverified")
# The keys, passed by name so the policy check's reader scan sees each read, and the catalogue's default of each, read only
# where no policy kit resolves or the reader refuses; `--plant defaults` holds them equal to the catalogue.
MAX_BEHIND_KEY = "currency.max-behind"
MAX_AGE_KEY = "currency.max-age-days"
ON_BEHIND_KEY = "currency.on-behind"
HOST_KEY = "kits.host"
WATCH_KEY = "kits.watch-cadence"
POLICY_DEFAULTS = {MAX_BEHIND_KEY: "2", MAX_AGE_KEY: "14", ON_BEHIND_KEY: "owner-item", HOST_KEY: "session-start", WATCH_KEY: "daily"}
#: What `resolve_key` has said of a default already, by key and reason.
SAID_DEFAULTS: set = set()
ITEM_KIND, ITEM_SLUG = "currency-behind", "kitsCurrency"
#: Seconds the raise of an owner item, which reads and writes the remote, may take.
ITEM_BOUND = 600
#: How long a record another process holds open is waited for, in seconds, one try after each.
HELD_WAITS = (0, 0.05, 0.1, 0.2, 0.4, 0.8)


# ------------------------------------------------------------------------------------------ what is read
def resolve_key(key, read):
    """The value `read_policy_value` answered for `key`, or its catalogue default with a line on stderr saying why, once a process for
    each key (DEPL-dShippedRelease-106 S60). A key this file holds no default of raises, naming it."""
    value, refused = read
    if value is not None:
        return value
    if key not in POLICY_DEFAULTS:
        raise KeyError(f"{key} has no default here, so no install without a policy kit may ask for it")
    if (key, refused) not in SAID_DEFAULTS:
        SAID_DEFAULTS.add((key, refused))
        print(f"{SAY} — {key} reads its default, {POLICY_DEFAULTS[key]}: {refused or 'no policy kit resolves beside this kit'}",
              file=sys.stderr)
    return POLICY_DEFAULTS[key]


def read_bound(root) -> int:
    """`currency.max-behind`, the releases an install may be behind."""
    return int(resolve_key(MAX_BEHIND_KEY, read_policy_value(root, MAX_BEHIND_KEY)))


def read_receipt(root):
    """`(receipt, "")`, `(None, "")` where this tree holds none, or `(None, why)` where it holds one that does not read."""
    path = pathlib.Path(root, RECEIPT)
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, ""
    except (OSError, ValueError) as exc:
        return None, f"the receipt does not read: {type(exc).__name__}"
    return (receipt, "") if isinstance(receipt, dict) else (None, "the receipt is no object")


def test_source_receipt(receipt) -> bool:
    """Whether `receipt` is the kits' own repository's: it says `source`, or, below the schema that says so, is in source mode."""
    return receipt_fields.read_receipt_release(receipt)[2] == "source" or receipt.get("mode") == "source"


def read_install_day(root):
    """`(the ISO day, "")` in UTC of the commit that last wrote the receipt, or `(None, why)`. A shallow clone's oldest commit
    seems to write every file, so its date is no answer: it would hide the releases before it."""
    rc, out = run_git(root, "log", "-1", "--format=%ct %P", "--", RECEIPT)
    if rc != 0 or not out:
        return None, "the receipt is in no commit, so the day of the install is unknown"
    stamp, _sep, parents = out.partition(" ")
    if not parents and run_git(root, "rev-parse", "--is-shallow-repository")[1] == "true":
        return None, "this clone is shallow and does not hold the commit of the install"
    return datetime.datetime.fromtimestamp(int(stamp), datetime.timezone.utc).date().isoformat(), ""


def read_shim_calls(root):
    """How many calls the forwarders journaled in this work tree, or None where the journal does not read."""
    rc, rel = run_git(root, "rev-parse", "--git-path", JOURNAL)
    if rc != 0:
        return None
    try:
        return pathlib.Path(root, rel).read_bytes().count(b"\n")
    except FileNotFoundError:
        return 0
    except OSError:
        return None


# ------------------------------------------------------------------------------------------ the measure
def derive_behind(root, receipt):
    """`(behind, newest, "")`, the releases newer than the install `receipt` records and the newest tag, or `(None, newest or
    None, why)`. No line of `why` spells the address: a receipt may hold a secret in it."""
    why = receipt_fields.check_release_field(receipt)
    if why:
        return None, None, f"the receipt contradicts itself: {why}"
    release, remote, came_from = receipt_fields.read_receipt_release(receipt)
    if not remote:
        return None, None, "the receipt names no address of the kits' repository"
    rows, why = read_remote_refs(remote, TAG_GLOB, cwd=root)
    if rows is None:
        return None, None, f"the kits' repository {why}"
    tags = derive_release_rows(rows)
    if not tags:
        return None, None, "the kits' repository lists no release"
    names, newest = [t["tag"] for t in tags], tags[-1]["tag"]
    if came_from == "release-tag":
        if release not in names:
            return None, newest, f"the kits' repository does not list the receipt's release {release}"
        return len(names) - 1 - names.index(release), newest, ""
    day, why = read_install_day(root)
    return (None, newest, why) if day is None else (sum(t["date"] > day for t in tags), newest, "")


def measure_currency(root, now=None):
    """S2: the record of this tree at `now`, or None where it holds no receipt. Every read that failed is `unverified`."""
    receipt, why = read_receipt(root)
    if receipt is None and not why:
        return None
    held, behind, newest = receipt or {}, None, None
    if why:
        verdict = "unverified"
    elif test_source_receipt(held):
        verdict = "source"
    else:
        behind, newest, why = derive_behind(root, held)
        verdict = "unverified" if behind is None else derive_verdict(behind, read_bound(root))
    steps, kits = held.get("steps", []), held.get("kits")
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return {"schema": RECORD_SCHEMA, "head": run_git(root, "rev-parse", "--verify", "-q", "HEAD")[1],
            "at": now.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "host": resolve_key(HOST_KEY, read_policy_value(root, HOST_KEY)),
            "watch": resolve_key(WATCH_KEY, read_policy_value(root, WATCH_KEY)),
            "verdict": verdict, "behind": behind, "release": receipt_fields.read_receipt_release(held)[0], "newest": newest,
            "install_from": "source" if verdict == "source" else receipt_fields.read_receipt_release(held)[2],
            "kits": [k for k in kits if isinstance(k, str)] if isinstance(kits, list) else [],
            "shim_calls": read_shim_calls(root),
            "steps_unapplied": (sum(not (isinstance(s, dict) and s.get("state") == "applied") for s in steps)
                                if isinstance(steps, list) else None),
            "reason": why}


def derive_verdict(behind, bound) -> str:
    """The verdict of `behind` releases under `bound`."""
    return "level" if behind == 0 else "within" if behind <= bound else "over"


def render_currency_line(rec) -> str:
    """The one line `measure` prints of `rec`."""
    if rec["verdict"] == "source":
        return f"{SAY} — source, 0 behind"
    if rec["verdict"] == "unverified":
        return f"{SAY} — unverified · {rec['reason']}"
    return f"{SAY} — {rec['verdict']} · behind {rec['behind']} · from {rec['release'] or 'no release'} · newest {rec['newest']}"


# ------------------------------------------------------------------------------------------ the record
def run_unheld(act):
    """`act()`, tried again while another process of this host holds the file: Windows refuses a replace of an open file and
    a read of one being replaced, for as long as the other call lasts."""
    for wait in HELD_WAITS:
        time.sleep(wait)
        try:
            return act()
        except PermissionError as exc:
            held = exc
    raise held


def write_currency_record(root, rec) -> pathlib.Path:
    """S3: `rec` written at `<git common dir>/govkit/currency/<its head>.json`, whole or not at all -> its path; an OSError
    where it could not be. ponytail: one small file per measured commit and none is removed; prune where a clone holds many."""
    common = read_common_dir(root)
    if common is None or not rec["head"]:
        raise OSError("this tree has no commit to record it for")
    path = common.joinpath(*RECORD_HOME, f"{rec['head']}.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(rec, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    run_unheld(lambda: write_replace(str(path), data))
    return path


def read_currency_record(root):
    """`(record, "")` of HEAD, or of its nearest ancestor that has one; `(None, why)` where there is none or it does not read."""
    common = read_common_dir(root)
    names = {p.stem for p in common.joinpath(*RECORD_HOME).glob("*.json")} if common else set()
    if not names:
        return None, "no record on this clone, so nothing measured it"
    rc, out = run_git(root, "rev-list", "HEAD")
    if rc != 0:
        return None, f"the history of HEAD does not read, git rev-list exited {rc}"
    sha = next((s for s in out.split() if s in names), None)
    if sha is None:
        return None, "no record of HEAD nor of any ancestor of it"
    path = common.joinpath(*RECORD_HOME, f"{sha}.json")
    try:
        rec = json.loads(run_unheld(lambda: path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        return None, f"the record of {sha[:8]} does not read: {type(exc).__name__}"
    whole = (isinstance(rec, dict) and rec.get("schema") == RECORD_SCHEMA and rec.get("head") == sha and rec.get("verdict") in VERDICTS
             and (rec["verdict"] in ("source", "unverified") or type(rec.get("behind")) is int))
    return (rec, "") if whole else (None, f"the record of {sha[:8]} is none this program wrote")


def check_record_age(rec, root, now=None) -> str:
    """Why the record `rec` of the install at `root` is past `currency.max-age-days` at `now`, or "". A date that does not read is no age,
    so it is too old as well."""
    try:
        at = datetime.datetime.strptime(str(rec.get("at")), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return f"the record of {rec['head'][:8]} says no day it was measured on"
    days = ((now or datetime.datetime.now(datetime.timezone.utc)) - at).days
    bound = int(resolve_key(MAX_AGE_KEY, read_policy_value(root, MAX_AGE_KEY)))
    return f"the record of {rec['head'][:8]} is {days} days old, past {MAX_AGE_KEY} {bound}" if days > bound else ""


# ------------------------------------------------------------------------------------------ what is done about it
def derive_on_behind_route(verdict, root) -> str:
    """S4: `none` within the bound and where the count is not known; over it, the value of `currency.on-behind`."""
    return resolve_key(ON_BEHIND_KEY, read_policy_value(root, ON_BEHIND_KEY)) if verdict == "over" else "none"


def write_behind_item(root, newest) -> int:
    """One owner item for the newest release `newest`, by the runtime kit's `owner_items.py raise`, whose own duplicate check
    opens none a second time -> 0, and 1 where it was not raised."""
    try:
        script = resolve_kit_dir("runtime", "owner_items.py", HERE) / "owner_items.py"
    except LookupError:
        print(f"{SAY} — owner item not raised: no runtime kit")
        return 0
    argv = [sys.executable, str(script), "raise", ITEM_KIND, ITEM_SLUG, "--option", "update", "--option", "wait",
            "--recommend", "update", "--key", newest]
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    status, out, err = run_bounded(argv, str(root), ITEM_BOUND, env=env)
    said = [ln for ln in (out + err).splitlines() if ln.strip()] or ["it printed nothing"]
    print("\n".join(said) if status == 0 else f"{SAY} — owner item not raised, exit {status}: {said[-1][:300]}")
    return 0 if status == 0 else 1


def run_measure(root, now=None, record_only=False) -> int:
    """`measure`: the record written, its line printed, and what the route asks done, which `record_only` leaves out."""
    rec = measure_currency(root, now)
    if rec is None:
        print(f"{SAY} — not installed: no receipt, currency unmeasured")
        return 0
    try:
        write_currency_record(root, rec)
    except OSError as exc:
        print(f"{render_currency_line(rec)} · not recorded: {exc.strerror or exc}")
        return 1
    print(render_currency_line(rec))
    if record_only or derive_on_behind_route(rec["verdict"], root) != "owner-item":
        return 0
    return write_behind_item(root, rec["newest"])


def check_currency_leg(root) -> int:
    """S5: the record graded, with no remote asked. Armed under `currency.on-behind = "red"` alone. The count is held to the
    bound as it is now, not to the verdict of the day it was measured."""
    receipt, why = read_receipt(root)
    if receipt is None and not why:
        print(f"{SAY} — not installed: no receipt, currency unmeasured")
        return 0
    value, refused = read_policy_value(root, ON_BEHIND_KEY)
    if refused:   # a gate whose own arming does not read has not passed
        print(f"{SAY} — RED · dead probe · {ON_BEHIND_KEY} is unread: {refused}")
        return 1
    value = resolve_key(ON_BEHIND_KEY, (value, refused))
    if value != "red":
        print(f"{SAY} — not armed: {ON_BEHIND_KEY} is {value}")
        return 0
    rec, why = read_currency_record(root)
    if rec is None or rec["verdict"] == "unverified":
        print(f"{SAY} — RED · dead probe · {why or 'the record of ' + rec['head'][:8] + ' is unverified: ' + str(rec.get('reason'))} "
              "· measure first: python check_currency.py measure")
        return 1
    if rec["verdict"] == "source":
        print(render_currency_line(rec))
        return 0
    if old := check_record_age(rec, root):
        print(f"{SAY} — RED · dead probe · {old} · measure again: python check_currency.py measure")
        return 1
    rec["verdict"] = derive_verdict(rec["behind"], bound := read_bound(root))
    over = rec["verdict"] == "over"
    print(f"{SAY} — RED · behind {rec['behind']}, over {MAX_BEHIND_KEY} {bound} · from {rec.get('release') or 'no release'} · "
          f"newest {rec.get('newest')}" if over else render_currency_line({"release": None, "newest": None, **rec}))
    return 1 if over else 0


def run_adopters() -> int:
    """What the row `kits-adopters` runs: the deployer's own program in this directory -> its exit. The row ships to every
    adopter and the deployer to none."""
    try:
        script = resolve_kit_dir("govkit", "adopter_reading.py", HERE) / "adopter_reading.py"
    except LookupError:
        print("kits.adopters — not installed: no adopter register here")
        return 0
    return subprocess.run([sys.executable, str(script), "read"], stdin=subprocess.DEVNULL).returncode


# ------------------------------------------------------------------------------------------ the fixture
#: The address a planted receipt names, sent to a bare repository of the case's own, and a second one no case serves.
FX_ADDRESS, FX_REMOTE = "https://kits.invalid/gov.git", "fx-hub"
#: The day the planted receipt is committed, and the releases of the planted remote: one the day before, one that same day.
FX_DAY = "2026-10-20"
FX_TAGS = tuple(f"gov/v{t}" for t in ("2026-10-19.1", "2026-10-20.1", "2026-10-21.1", "2026-10-22.1", "2026-10-22.2",
                                      "2026-10-22.10"))
FX_SECRET = "fx-planted-token"
#: The config every git call of a case reads, and the machine's own none of.
FX_CONFIG = (("user.email", "currency@fixture.invalid"), ("user.name", "currency fixture"), ("core.autocrlf", "false"),
             ("commit.gpgsign", "false"))
FX_CONF = 'MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n'
#: The mailbox of the owner-item cases: it keeps each call and answers a key it has seen as the real one answers a duplicate.
FX_MAILBOX = """import pathlib, sys
log = pathlib.Path(__file__).with_name("posted.txt")
held = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
call = " ".join(sys.argv[1:])
print("owner item - already open" if call in held else "mail - posted")
if call not in held:
    log.write_text("\\n".join([*held, call]) + "\\n", encoding="utf-8")
"""
#: The cadence program over a lease store that is one file: a real lease is a write to the remote, and seconds of the bar each.
FX_TICK = """import json, pathlib, sys
sys.path.insert(0, sys.argv[1])
import cadence
store = pathlib.Path(sys.argv[2])
def read(name, period):
    return (json.loads(store.read_text()) if store.is_file() else {}).get(name + "/" + period), "a"
def lease(act, name, period, *ended):
    if act == "release" and ended:
        held = json.loads(store.read_text()) if store.is_file() else {}
        store.write_text(json.dumps({**held, name + "/" + period: ended[1]}))
    return "lease \u2014 run/" + name + "/" + period + " \u00b7 epoch 1"
cadence.read_cadence_witness, cadence.run_lease, cadence.read_parent_status = read, lease, lambda _tail: (None, "")
sys.exit(cadence.main(sys.argv[3:]))
"""


class CurrencyWorld:
    """One case's kits' repository, a bare one, and the install that names it, with what the case checks."""

    def __init__(self, case, top):
        self.case, self.top, self.misses, self.out = case, pathlib.Path(top), [], ""
        self.hub, self.origin, self.root = self.top / "g.git", self.top / "o.git", self.top / "c"
        for path in (self.hub, self.origin):
            run_git(self.top, "init", "-q", "--bare", "-b", "main", str(path))
        run_git(self.top, "init", "-q", "-b", "main", str(self.root))
        run_git(self.root, "remote", "add", FX_REMOTE, str(self.origin))
        self.config = (self.root / ".git" / "config").read_text(encoding="utf-8")
        self.write_hub_address(self.hub)

    def write_hub_address(self, path):
        """The planted address sent to `path`: a clone's own config says which repository answers at it."""
        (self.root / ".git" / "config").write_text(f'{self.config}[url "{path.as_posix()}"]\n\tinsteadOf = {FX_ADDRESS}\n',
                                                   encoding="utf-8", newline="\n")

    def write_tags(self, names=FX_TAGS):
        """An annotated tag of each of `names` on the kits' repository, and beside them a lightweight one no count reads."""
        who = "fx <fx@fixture.invalid> 1760000000 +0000"
        run_git(self.hub, "fast-import", "--quiet", data=f"commit refs/tags/gov/v2026-12-01.1\nmark :1\ncommitter {who}\ndata 0\n\n"
                + "".join(f"tag {name}\nfrom :1\ntagger {who}\ndata 0\n\n" for name in names))

    def write_receipt(self, **fields):
        """The install's receipt in the work tree, at schema 5 and from the first release where `fields` say nothing else."""
        receipt = {"schema": 5, "kits": ["demo", "run-gates"], "files": [], "steps": [], "install_from": "release-tag",
                   "release": FX_TAGS[0], "source_remote": FX_ADDRESS, **fields}
        path = self.root / RECEIPT
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps({k: v for k, v in receipt.items() if v is not Ellipsis}), encoding="utf-8", newline="\n")

    def write_commit(self, policy="", message="an install"):
        """What the work tree holds, committed on the fixture's day and pushed, with `policy` as the landed policy file."""
        if policy:
            (self.root / RECEIPT).parent.mkdir(exist_ok=True)
            (self.root / RECEIPT).with_name("policy.toml").write_text(policy, encoding="utf-8", newline="\n")
        run_git(self.root, "add", "-A")
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_DATE": FX_DAY + "T23:30:00Z", "GIT_AUTHOR_DATE": FX_DAY + "T23:30:00Z"}):
            run_git(self.root, "commit", "-q", "--allow-empty", "--no-verify", "-m", message)
        run_git(self.root, "push", "-q", FX_REMOTE, "main")
        run_git(self.root, "remote", "set-head", FX_REMOTE, "main")
        return run_git(self.root, "rev-parse", "HEAD")[1]

    def write_install(self, policy="", **fields):
        """An install committed over the planted releases."""
        self.write_tags()
        self.write_receipt(**fields)
        return self.write_commit(policy)

    def run_caught(self, act):
        """`(what act returned, what it printed)`, both streams, printed under the case as it goes."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said), mock.patch.object(sys, "stderr", said):
            got = act()
        self.out += said.getvalue()
        print("".join(f"    {ln}\n" for ln in said.getvalue().splitlines()), end="")
        return got, said.getvalue()

    def run_measure(self, record_only=False):
        """`measure` in this install -> (its exit, what it said, the record of HEAD or None)."""
        rc, said = self.run_caught(lambda: run_measure(self.root, None, record_only))
        rec, _why = read_currency_record(self.root)
        self.out += json.dumps(rec)
        return rc, said, rec if rec and rec["head"] == run_git(self.root, "rev-parse", "HEAD")[1] else None

    def run_leg(self):
        return self.run_caught(lambda: check_currency_leg(self.root))

    def check(self, what, ok, seen=""):
        """One observation, printed; a miss is kept."""
        print(f"  {'ok' if ok else 'MISSED'} · {what}" + ("" if ok else f" · {seen}"))
        if not ok:
            self.misses.append(what)


def check_behind_case(w):
    """AC1: the oldest of four releases, and a tree the measure leaves clean."""
    w.write_tags(FX_TAGS[:4])
    w.write_receipt()
    head = w.write_commit()
    with mock.patch.object(sys.modules[__name__], "resolve_kit_dir", side_effect=LookupError("none here")):
        rc, said, rec = w.run_measure()
    w.check("three behind, printed and recorded for HEAD", rc == 0 and "over · behind 3 ·" in said and rec
            and (rec["verdict"], rec["behind"], rec["newest"], rec["head"]) == ("over", 3, FX_TAGS[3], head), (rc, said, rec))
    w.check("with no runtime kit the item is named as not raised", "currency — owner item not raised: no runtime kit" in said, said)
    w.check("git status prints nothing", run_git(w.root, "status", "--porcelain") == (0, ""), run_git(w.root, "status", "--porcelain"))


def check_bound_case(w, value):
    """AC2: an install one release behind and one five behind, under one bound; '' plants no policy file."""
    w.write_install(f"[currency]\nmax-behind = {value}\n" if value else "")
    bound, seen = read_bound(w.root), []
    for release in (FX_TAGS[4], FX_TAGS[0], FX_TAGS[5]):
        w.write_receipt(release=release)
        behind = derive_behind(w.root, read_receipt(w.root)[0])[0]
        seen.append((behind, derive_verdict(behind, bound)))
    want = [(1, "over" if value == "0" else "within"), (5, "over"), (0, "level")]
    w.check(f"one, five and none behind under {value or 'the default'}", seen == want, seen)
    w.check("the bound read is the policy's, 2 where none is set", bound == int(value or 2), bound)


def check_route_case(w, value):
    """AC3: what each value of `currency.on-behind` does over the bound, twice at one newest release."""
    w.write_install(f'[currency]\non-behind = "{value}"\n')
    box = w.top / "box"
    box.mkdir()
    (box / "owner_items.py").write_text(FX_MAILBOX, encoding="utf-8", newline="\n")
    with mock.patch.object(sys.modules[__name__], "resolve_kit_dir", lambda *_a: box):
        got = [w.run_measure() for _n in (1, 2)]
    posted = (box / "posted.txt").read_text(encoding="utf-8").splitlines() if (box / "posted.txt").is_file() else []
    if value == "owner-item":
        w.check("one item for the newest release, and a second run posts none", [g[0] for g in got] == [0, 0] and posted == [
            f"raise currency-behind kitsCurrency --option update --option wait --recommend update --key {FX_TAGS[5]}"], posted)
        (box / "owner_items.py").write_text("raise SystemExit('no mailbox')\n", encoding="utf-8", newline="\n")
        with mock.patch.object(sys.modules[__name__], "resolve_kit_dir", lambda *_a: box):
            rc, said, _rec = w.run_measure()
        w.check("an item that was not raised is no clean run", rc == 1 and "owner item not raised, exit 1: no mailbox" in said, (rc, said))
    else:
        w.check("one line, and nothing raised", all(g[0] == 0 and g[1].count("\n") == 1 for g in got) and not posted, (got, posted))
    rc, said = w.run_leg()
    if value == "red":
        w.check("the leg reds, naming the count", rc == 1 and "RED · behind 5, over currency.max-behind 2" in said, (rc, said))
    else:
        w.check("the leg is not armed", rc == 0 and f"currency — not armed: currency.on-behind is {value}" in said, (rc, said))


def check_record_only_case(w):
    """`--record-only` over the bound under `owner-item`: the record and the line of a plain `measure`, and no item raised."""
    w.write_install('[currency]\non-behind = "owner-item"\n')
    box = w.top / "box"
    box.mkdir()
    (box / "owner_items.py").write_text(FX_MAILBOX, encoding="utf-8", newline="\n")
    with mock.patch.object(sys.modules[__name__], "resolve_kit_dir", lambda *_a: box):
        rc, said, rec = w.run_measure(record_only=True)
        w.check("it records and prints the count", rc == 0 and said.startswith("currency — over · behind 5 · ") and said.count("\n") == 1 and
                rec and rec["verdict"] == "over", (rc, said, rec))
        w.check("and raises nothing", not (box / "posted.txt").exists(), said)
        w.run_measure()
    w.check("which a plain measure does", (box / "posted.txt").is_file(), "nothing posted")


def check_unread_case(w):
    """AC4: each is `unverified` with its reason, and the armed leg reads none as a pass."""
    fields, reason = {"dead-remote": ({}, "the kits' repository did not answer (exit 128)"),
                      "no-tags": ({}, "the kits' repository lists no release"),
                      "unknown-release": ({"release": "gov/v2026-01-01.1"}, "does not list the receipt's release gov/v2026-01-01.1")}[w.case]
    if w.case != "no-tags":
        w.write_tags()
    w.write_receipt(**fields)
    w.write_commit('[currency]\non-behind = "red"\n')
    if w.case == "dead-remote":
        w.write_hub_address(w.top / "gone.git")
    rc, said, rec = w.run_measure()
    w.check("unverified, with its reason and no count", rc == 0 and rec and (rec["verdict"], rec["behind"]) == ("unverified", None)
            and reason in rec["reason"] and reason in said, (rc, rec))
    rc, said = w.run_leg()
    w.check("the armed leg reads it as a dead probe", rc == 1 and "RED · dead probe" in said and reason in said, (rc, said))
    w.check("no line spells the address", "kits.invalid" not in w.out, w.out)


def check_receipt_case(w):
    """A receipt nothing can be counted from is `unverified`, and a secret in its address is in no line and no record."""
    w.write_install()
    secret = "holds a user name, a token or a password ahead of a host"   # the one sentence both spellings are refused by
    for label, fields, reason in (
            ("one that names no source", {"schema": 4, "install_from": ..., "release": ..., "source_remote": ...}, "names no address"),
            ("one with no address", {"source_remote": None}, "names no address"),
            ("one that names a path", {"source_remote": str(w.hub)}, "no https, ssh or scp address"),
            ("one that opens on a dash", {"source_remote": "--upload-pack=x"}, "no https, ssh or scp address"),
            ("one with a password", {"source_remote": f"https://user:{FX_SECRET}@kits.invalid/gov.git"}, secret),
            ("one with a token", {"source_remote": f"https://{FX_SECRET}@kits.invalid/gov.git"}, secret),
            ("one cut short", None, "the receipt does not read: JSONDecodeError")):
        w.write_receipt(**(fields or {}))
        if fields is None:
            (w.root / RECEIPT).write_text('{"schema": 5, "kits": [', encoding="utf-8", newline="\n")
        rc, said, rec = w.run_measure()
        w.check(f"{label} is unverified, with its reason", rc == 0 and rec and (rec["verdict"], rec["behind"]) == ("unverified", None)
                and reason in rec["reason"] and reason in said, (rc, rec))
    w.check("no line and no record holds the secret or the address", FX_SECRET not in w.out and "kits.invalid" not in w.out
            and w.hub.name not in w.out, w.out)


def read_trace(w, act):
    """`(what act returned, every git command it ran)`, by git's own trace, which each child inherits."""
    log = w.top / "trace.txt"
    log.unlink(missing_ok=True)
    with mock.patch.dict(os.environ, {"GIT_TRACE": str(log)}):
        got = act()
    return got, log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""


def check_hung_case(w):
    """DEPL-dShippedRelease-78 AC54: a remote that never answers is read as unverified once the read's own bound is over."""
    w.write_install()
    with mock.patch.object(sys.modules[__name__], "run_bounded", lambda _argv, _cwd, bound, **_k: ("TIMEOUT", "", f"cut at {bound}")):
        rc, said, rec = w.run_measure()
    w.check("a remote that hangs is unverified, inside its timeout", rc == 0 and rec and rec["verdict"] == "unverified" and
            "nothing within 20 s" in rec["reason"], (rc, said, rec))


def check_source_case(w):
    """AC5: the kits' own repository asks nobody, at the schema that says so and below it, and the armed leg passes it."""
    w.write_receipt(install_from="source", release=None, source_remote=".")
    w.write_commit('[currency]\non-behind = "red"\n')
    w.write_hub_address(w.top / "gone.git")
    for label, fields in (("a receipt that says source", {"install_from": "source", "release": None, "source_remote": "."}),
                          ("an older one in source mode", {"schema": 4, "mode": "source", "install_from": ..., "release": ...})):
        w.write_receipt(**fields)
        (rc, said, rec), trace = read_trace(w, w.run_measure)
        w.check(f"{label} reads source", rc == 0 and "currency — source, 0 behind" in said and rec
                and (rec["verdict"], rec["install_from"]) == ("source", "source"), (rc, said, rec))
        w.check("and no remote was asked", "rev-parse" in trace and "ls-remote" not in trace, trace[-400:])
    rc, said = w.run_leg()
    w.check("the armed leg passes it", rc == 0 and "currency — source, 0 behind" in said, (rc, said))


def check_any_commit_case(w):
    """AC6: only the releases dated after the day of the install count, and a clone that cannot say that day says so."""
    w.write_install(install_from="any-commit", release=None)
    _rc, _said, rec = w.run_measure()
    w.check("four of six releases are dated after the install's day", rec and rec["behind"] == 4 and rec["release"] is None, rec)
    w.write_commit(message="a later commit that writes no receipt")
    run_git(w.top, "clone", "-q", "--depth", "1", w.origin.as_uri(), str(w.top / "s"))
    run_git(w.top / "s", "config", f"url.{w.hub.as_posix()}.insteadOf", FX_ADDRESS)
    rec = measure_currency(w.top / "s")
    w.check("a shallow clone reads unverified, never level", (rec["verdict"], rec["behind"]) == ("unverified", None)
            and "shallow" in rec["reason"], rec)


def check_leg_case(w):
    """AC7: no record, the parent's record and a bound that moved, each graded with no remote asked; then no receipt at all."""
    w.write_install('[currency]\non-behind = "red"\n', release=FX_TAGS[4])
    (rc, said), trace = read_trace(w, w.run_leg)
    w.check("no record is a dead probe", rc == 1 and "RED · dead probe · no record on this clone" in said, (rc, said))
    w.run_measure()
    w.write_commit(message="a later commit")
    (rc, said), more = read_trace(w, w.run_leg)
    w.check("the parent's record is graded", rc == 0 and "within · behind 1 ·" in said, (rc, said))
    w.check("the leg asked no remote", "rev-list" in more and "ls-remote" not in trace + more, more[-400:])
    w.write_commit('[currency]\non-behind = "red"\nmax-behind = 0\n')
    rc, said = w.run_leg()
    w.check("the bound is the one that stands now", rc == 1 and "RED · behind 1, over currency.max-behind 0" in said, (rc, said))
    path = next(read_common_dir(w.root).joinpath(*RECORD_HOME).glob("*.json"))
    held, now = json.loads(path.read_text(encoding="utf-8")), datetime.datetime.now(datetime.timezone.utc)
    bound = int(POLICY_DEFAULTS[MAX_AGE_KEY])
    for days, want in ((bound, "RED · behind 1, over"), (bound + 1, f"is {bound + 1} days old, past {MAX_AGE_KEY} {bound} · measure again")):
        path.write_text(json.dumps({**held, "at": (now - datetime.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")}), encoding="utf-8")
        rc, said = w.run_leg()
        w.check(f"DEPL-dShippedRelease-78 AC54: a record {days} days old reads {want.split(' · ')[-1]!r}", rc == 1 and want in said, (rc, said))
    w.write_commit('[currency]\non-behind = "red"\nmax-age-days = 7\n')
    path.write_text(json.dumps({**held, "at": (now - datetime.timedelta(days=8)).strftime("%Y-%m-%dT%H:%M:%SZ")}), encoding="utf-8")
    rc, said = w.run_leg()
    w.check("DEPL-dShippedRelease-106 AC32: and the bound on its age is the policy's", rc == 1 and f"is 8 days old, past {MAX_AGE_KEY} 7 · " in said, (rc, said))
    path.write_text(json.dumps({**held, "at": "lately"}), encoding="utf-8")
    rc, said = w.run_leg()
    w.check("and one with no date is a dead probe", rc == 1 and "says no day it was measured on" in said, (rc, said))
    path.write_text('{"schema": 1, "verd', encoding="utf-8")
    rc, said = w.run_leg()
    w.check("a record that does not read is a dead probe", rc == 1 and "does not read: JSONDecodeError" in said, (rc, said))
    path.write_text(json.dumps({"schema": 1, "head": path.stem, "verdict": "level"}), encoding="utf-8")
    rc, said = w.run_leg()
    w.check("and so is one with no count", rc == 1 and "is none this program wrote" in said, (rc, said))
    (w.root / RECEIPT).unlink()
    for label, (rc, said) in (("the leg", w.run_leg()), ("measure", w.run_caught(lambda: run_measure(w.root)))):
        w.check(f"with no receipt {label} skips, and says so", (rc, said) == (0, "currency — not installed: no receipt, currency unmeasured\n"),
                (rc, said))


def check_shims_case(w):
    """AC11, its half here: what only this clone can read."""
    w.write_install(steps=[{"id": "a", "state": "applied"}, {"id": "b", "state": "failed"}])
    rec = measure_currency(w.root)
    w.check("no journal is no call", (rec["shim_calls"], rec["steps_unapplied"]) == (0, 1), rec)
    path = w.root / run_git(w.root, "rev-parse", "--git-path", JOURNAL)[1]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b'{"path": "a"}\n{"path": "b"}\n')
    rec = measure_currency(w.root)
    w.check("two calls and one step not applied", (rec["shim_calls"], rec["steps_unapplied"]) == (2, 1), rec)


def check_record_case(w):
    """The record is whole or absent: two writers and a reader of one HEAD at once, and a writer killed before its rename."""
    w.write_install(release=FX_TAGS[5])
    rec, bad, ended = measure_currency(w.root), [], threading.Event()
    path = write_currency_record(w.root, rec)

    def run_writer(at):
        for _n in range(40):
            try:
                write_currency_record(w.root, {**rec, "at": at * 400})
            except OSError as exc:
                bad.append(repr(exc))

    def run_reader():
        while not ended.is_set():
            got, why = read_currency_record(w.root)
            if got is None:
                bad.append(why)
    writers = [threading.Thread(target=run_writer, args=(at,)) for at in "ab"]
    reader = threading.Thread(target=run_reader)
    for t in (*writers, reader):
        t.start()
    for t in writers:
        t.join()
    ended.set()
    reader.join()
    w.check("two writers at one HEAD leave a whole record at every read", not bad and read_currency_record(w.root)[0]["at"][:1] in "ab", bad[:3])
    killed = ("import json, os, sys; sys.path.insert(0, sys.argv[1]); import check_currency as c, held_halves; "
              "held_halves.os.replace = lambda *_a: os._exit(9); "
              "c.write_currency_record(sys.argv[2], json.loads(sys.argv[3]))")
    for label, before in (("over an older record leaves it", path.read_bytes()), ("over none leaves none", None)):
        if before is None:
            path.unlink()
        p = subprocess.run([sys.executable, "-c", killed, str(HERE), str(w.root), json.dumps(rec)], capture_output=True)
        w.check(f"a writer killed before its rename, {label}", p.returncode == 9
                and (path.read_bytes() if path.is_file() else None) == before, (p.returncode, p.stderr[-300:]))
    w.check("and the reader says there is none", read_currency_record(w.root)[0] is None)


def check_defaults_case(w):
    """The defaults this file holds for an install with no policy kit are the catalogue's, and it names each one it falls to."""
    import tomllib
    catalogue = tomllib.loads((resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml").read_text(encoding="utf-8"))
    rows = {r["name"]: str(r["default"]) for r in catalogue["key"] if r["name"] in POLICY_DEFAULTS}
    w.check("each default is the catalogue's", rows == POLICY_DEFAULTS, rows)
    w.write_install()
    with mock.patch.object(sys.modules[__name__], "read_policy_value", lambda _root, _key: (None, "")):
        rec, said = w.run_caught(lambda: measure_currency(w.root))
        rc, leg = w.run_leg()
    w.check("with no policy kit the count holds and each default is named", (rec["verdict"], rec["host"]) == ("over", "session-start")
            and said.count("no policy kit resolves") == 3, (rec, said))
    w.check("and the leg is not armed", rc == 0 and "not armed: currency.on-behind is owner-item" in leg, (rc, leg))
    with mock.patch.object(sys.modules[__name__], "read_policy_value", lambda _root, _key: (None, "a torn policy")):
        rc, leg = w.run_leg()
    w.check("a policy that does not read is no pass", rc == 1 and "dead probe · currency.on-behind is unread: a torn policy" in leg, (rc, leg))
    with mock.patch.object(sys.modules[__name__], "resolve_kit_dir", side_effect=LookupError("none here")):
        rc, said = w.run_caught(run_adopters)
    w.check("with no deployer the row kits-adopters says so", (rc, said) == (0, "kits.adopters — not installed: no adopter register here\n"),
            (rc, said))


def check_call_case(w):
    """What the command refuses before anything is read, each with its own line and exit 2."""
    w.write_commit()
    for label, at, argv, want in (("no repository", w.top, ["--leg"], "currency — refused · no repository here\n"),
                                  ("an instant that is none", w.root, ["measure", "--now", "soon"],
                                   "currency — refused · --now: Invalid isoformat string: 'soon'\n")):
        with contextlib.chdir(at):
            rc, said = w.run_caught(lambda argv=argv: main(argv))
        w.check(f"{label} is refused by its line", (rc, said) == (2, want), (rc, said))
    for argv in ([], ["measure", "--leg"], ["--fixture"], ["--leg", "--now", "2026-10-27"], ["tick", "--record-only"]):
        p = subprocess.run([sys.executable, os.path.abspath(__file__), *argv], cwd=w.root, capture_output=True, encoding="utf-8", errors="replace")
        w.check(f"{argv} is no call of it", p.returncode == 2 and "give one of measure, tick, adopters, --leg" in p.stderr, (p.returncode, p.stderr))


def run_tick(w, now, *flags, session="s-1"):
    """`cadence.py tick` in the install over the shipped row `kits-currency` alone, in the host a session's start is, its lease
    store stood in for by `FX_TICK`: what a lease does is graded by the cadence program's own cases."""
    kit = resolve_kit_dir("runtime", "cadence.py", HERE)
    row = next(b for b in re.split(r"(?m)^(?=\[\[)", (kit / "points.toml").read_text(encoding="utf-8")) if '\nname = "kits-currency"\n' in b)
    points = w.top / "points.toml"
    points.write_text(row, encoding="utf-8", newline="\n")
    env = {**os.environ, "GOV_CADENCE_POINTS": str(points), "GOV_TICK_HOST": "session-start", "GOV_SESSION_ID": session}
    p = subprocess.run([sys.executable, "-c", FX_TICK, str(kit), str(w.top / "leases.json"), "tick", "--now", now, *flags], cwd=w.root,
                       env=env, capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    print("".join(f"    {ln}\n" for ln in p.stdout.splitlines()), end="")
    return p.stdout + p.stderr


def check_watch_case(w, value):
    """AC8: how often one value of `kits.watch-cadence` measures over two ticks, and the value on the record."""
    (w.root / ".unattended.conf").write_text(FX_CONF, encoding="utf-8", newline="\n")
    w.write_install(f'[kits]\nwatch-cadence = "{value}"\n', release=FX_TAGS[5])
    ticks = {"daily": (("2026-10-27", "s-1"), ("2026-10-28", "s-1")), "weekly": (("2026-10-27", "s-1"), ("2026-10-28", "s-1")),
             "every-session": (("2026-10-27", "s-1"), ("2026-10-27", "s-2"))}[value]
    said = [run_tick(w, f"{day}T12:00:00Z", session=sid) for day, sid in ticks]
    runs = sum("ran · exit 0 · landed" in s for s in said)
    w.check(f"it measures {1 if value == 'weekly' else 2} time(s)", runs == (1 if value == "weekly" else 2), said)
    rec, why = read_currency_record(w.root)
    w.check("the record names the value", rec and (rec["watch"], rec["verdict"]) == (value, "level"), rec or why)


def check_host_case(w, value):
    """AC9: the record names the host of `kits.host`, and a host with no row runs nothing."""
    (w.root / ".unattended.conf").write_text(FX_CONF, encoding="utf-8", newline="\n")
    w.write_install(f'[kits]\nhost = "{value}"\n', release=FX_TAGS[5])
    admitted = value != "requesting-node"   # a host the catalogue's row does not list yet: refused by name, then stood in for
    if not admitted:
        rc, said, rec = w.run_measure()
        w.check("a host the row does not admit is named, and the default holds", rc == 0 and f'kits.host: "{value}"' in said
                and rec["host"] == "session-start", (said, rec))
    with contextlib.nullcontext() if admitted else mock.patch.object(
            sys.modules[__name__], "read_policy_value", lambda _root, key: (value if key == HOST_KEY else None, "")):
        rc, _said, rec = w.run_measure()
    w.check("the record names the host", rc == 0 and rec and rec["host"] == value, rec)
    if value == "cloud-routine":
        said = run_tick(w, "2026-10-27T12:00:00Z", "--dry-run")
        w.check("the host has no row, so the tick runs nothing", "cadence — kits-currency · host cloud-routine not ready" in said, said)


PLANTS = {
    "behind-3": check_behind_case,
    **{f"max-behind-{v or 'default'}": (lambda w, v=v: check_bound_case(w, v)) for v in ("0", "1", "2", "4", "")},
    **{f"on-behind-{v}": (lambda w, v=v: check_route_case(w, v)) for v in ("note", "owner-item", "red")},
    "record-only": check_record_only_case,
    **{case: check_unread_case for case in ("dead-remote", "no-tags", "unknown-release")},
    "receipt": check_receipt_case,
    "hung-remote": check_hung_case,
    "source-mode": check_source_case, "any-commit": check_any_commit_case, "leg": check_leg_case, "shim-calls": check_shims_case,
    "record": check_record_case, "defaults": check_defaults_case, "call": check_call_case,
    **{f"watch-{v}": (lambda w, v=v: check_watch_case(w, v)) for v in ("daily", "weekly", "every-session")},
    **{f"host-{k}": (lambda w, v=v: check_host_case(w, v)) for k, v in (
        ("session-start", "session-start"), ("os-scheduler", "os-scheduler"), ("cloud-routine", "cloud-routine"),
        ("registered", "requesting-node"))}}


def run_plant(case) -> int:
    """One planted case in a world of its own -> 0 where every check held, else 1; its last line says how long it took."""
    began = time.monotonic()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_")) or k in ("GOV_BASH", "GOV_PYTHON")}
    env |= {"USERNAME": "daily-agent", "USER": "daily-agent", "GOV_RUNLOG": "0",
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_COUNT": str(len(FX_CONFIG)),
            **{f"GIT_CONFIG_{part}_{n}": pair[at] for n, pair in enumerate(FX_CONFIG) for at, part in enumerate(("KEY", "VALUE"))}}
    print(f"{SAY}: plant {case}")
    with build_scratch_dir(prefix="cu-") as top, mock.patch.dict(os.environ, env, clear=True):
        w = CurrencyWorld(case, top)
        PLANTS[case](w)
    print(f"{SAY}: plant {case} · {len(w.misses)} missed · {time.monotonic() - began:.0f} s")
    return 1 if w.misses else 0


def run_plants() -> int:
    """Every plant, each in a process and a world of its own and four at a time -> 0 where each held, else 1. A plant that printed
    no `ok` line checked nothing, and is a miss."""
    def run_one(case):
        return case, subprocess.run([sys.executable, os.path.abspath(__file__), "--fixture", "--plant", case], capture_output=True,
                                    encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for case, p in pool.map(run_one, PLANTS):
            print(p.stdout + p.stderr, end="")
            if p.returncode != 0 or "  ok · " not in p.stdout:
                failed.append(case)
    print(f"{SAY}: selftest · {len(PLANTS) - len(failed)} of {len(PLANTS)} plants held" + (f" · failed: {' '.join(failed)}" if failed else ""))
    return 1 if failed else 0


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a case calls this under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="check_currency.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    ap.add_argument("verb", nargs="?", choices=("measure", "tick", "adopters"))
    ap.add_argument("--now", help="the UTC instant the record is stamped with; now where absent")
    ap.add_argument("--record-only", action="store_true", help="with measure: record and print, and raise no owner item")
    ap.add_argument("--leg", action="store_true", help="grade the record, offline")
    ap.add_argument("--fixture", action="store_true", help="with --plant, one planted case")
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--selftest", action="store_true", help="every planted case")
    a = ap.parse_args(argv)
    if (a.verb is None) == (not (a.leg or a.fixture or a.selftest)) or a.leg + a.fixture + a.selftest > 1 \
            or a.fixture != bool(a.plant) or (a.now and a.verb not in ("measure", "tick")) or (a.record_only and a.verb != "measure"):
        ap.error("give one of measure, tick, adopters, --leg, --fixture --plant <case> or --selftest, --now with a measure alone, and "
                 "--record-only with measure")
    if a.fixture:
        return run_plant(a.plant)
    if a.selftest:
        return run_plants()
    if a.verb == "adopters":
        return run_adopters()
    rc, top = run_git(".", "rev-parse", "--show-toplevel")
    if rc != 0:
        print(f"{SAY} — refused · no repository here")
        return 2
    if a.leg:
        return check_currency_leg(top)
    try:
        now = datetime.datetime.fromisoformat(a.now) if a.now else None
    except ValueError as exc:
        print(f"{SAY} — refused · --now: {exc}")
        return 2
    return run_measure(top, now, a.record_only)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
