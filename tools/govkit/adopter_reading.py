#!/usr/bin/env python3
"""adopter_reading.py — `kits.adopters`: how far behind each adopter of the register is, read by gov from the receipt that
adopter committed (DEPL-dShippedRelease-7).

    python adopter_reading.py read [--key <key>]     read every row of the register, or one, record each and act on it
    python adopter_reading.py credential <reference> <secret home> <host> <act>
                                                     git's credential helper of one read, spawned by git alone
    python adopter_reading.py --fixture --plant <case> | --all

THE READ. A registered row's branch is fetched, one commit deep, into a bare repository of its own under a scratch folder that
is removed. It runs under `build_step_env`: no config, credential helper or hook of this machine reaches it. Where the
address is https, the fetch alone gets one helper back, this file's `credential`, which answers from the reference `adopter-<key>` of
`runtime.secret-home`, for the host the row names and no other. The value crosses on that helper's stdout alone, never on a
command line, in an environment or in a file, so a home of `env-injected`, which the emptied environment does not hold,
answers nothing. A reference that resolves to nothing leaves the read anonymous: a public remote answers it.

THE RECORD is one commit on `refs/gov/adopters/<key>`, its message a `key: value` line for each of `RECORD_FIELDS`, parented on
the one before, so every node reads one answer. A reading equal to the last writes none, and a branch that moved under one
receipt is the same reading: `receipt-sha` is the first commit it was read at. `behind` counts, for each kit that
moved, the releases between the install and the newest one that moved its version; `releases` counts them all. `orders_open`
counts the rows of that receipt's `orders` that nobody has marked `applied`: what the adopter still owes, by its own record.
`shim_calls` always reads `unread`: that journal is under the adopter's own git directory, and no remote read reaches it.
`reading` is `read`, `unverified` with its cause in `why`, or `unregistered`, a row that names no remote yet. `order` is what
the adopter has to do about an offer that could not be delivered, written by the offer program, and `-` where there is none.

THE ROUTE is `deploy.currency`'s. `pull-and-watch` reports each row and raises the owner item `adopter-behind` for one that is
over `currency.max-behind` or unverified, once per newest release; `push-branches` also starts the offer program, `offer.py run
<key> --release <tag>`, for a row over the bound whose `grant` is `branch-push`, once per release; `pull-only` records and
prints nothing. With no offer program here the row is recorded and the line says `not installed`: no offer is claimed.

Exit 0 every row recorded; 1 a record that was not written, an item that was not raised or an offer that was not made; 2
refused: gov's own releases, its register or its policy did not read, and nothing was recorded.

WHAT IT DOES NOT CHECK: that an adopter runs the kits its receipt names; that a `branch-push` grant is one, which the first
offer finds out; and an https read that needs a secret, which no case here makes: they ask git for the credential instead.
"""
from __future__ import annotations

import argparse
import functools
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import tempfile
import time
import urllib.parse
from unittest import mock

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import govkit  # noqa: E402  the deployer beside this file: the register, the policy, the version and the step readers
import kit_release  # noqa: E402  the release tags, as the remote has them, and the versions that moved between two of them

SAY = "kits.adopters"
RECEIPT = ".governance/install.json"
ADOPTER_REFS, ADOPTER_CACHE = "refs/gov/adopters/", "refs/gov/remote/adopters/"
#: The lines of a record, in order: the registry's `adopters` row lists the same.
RECORD_FIELDS = ("key", "release", "receipt-sha", "behind", "releases", "steps-pending", "orders_open", "reading", "route", "shim_calls",
                 "why", "order")
ROUTES = ("pull-and-watch", "push-branches", "pull-only")
#: What a key may be for a ref and a secret reference to be made of it.
KEY_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
SHA_RE = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")
ITEM_KIND, ITEM_SLUG = "adopter-behind", "kitsAdopters"
#: The offer of an update to one adopter, built by DEPL-dShippedRelease-16: `run <key> --release <tag>`, exit 0 an offer that is
#: on the adopter's remote and any other exit none.
OFFER = KIT / "offer.py"
#: The program git spawns as the helper, a name of its own so a case can put a store of its own behind it.
HELPER = pathlib.Path(__file__).resolve()
#: Seconds one fetch, one write of a ref with its door, and one offer may take.
FETCH_BOUND, WRITE_BOUND, OFFER_BOUND = 120, 900, 3600
#: The writer of a gov ref, gov's own shell factory: its canonical blocks sourced, and the record door named, without which it
#: refuses. $1 the factory's folder, $2 the remote, $3 and $4 the door's python and file, $5 the ref, $6 its tip, $7 the message.
REF_WRITER = """for f in health-log gov-feed gov-ref; do . "$1/$f.sh" || { echo "$f.sh does not load"; exit 2; }; done
run_ref_git() { local out=$1; shift; timeout -k 5s 120 git "$@" >"$out" 2>/dev/null; }
GOVREF_RUNNER=run_ref_git GOVREF_REMOTE=$2 GOVREF_DOOR=("$3" "$4" door)
GOVREF_GITDIR=$(git rev-parse --absolute-git-dir) || { echo "no repository here"; exit 2; }
add_feed_sightings refs/gov/remote/adopters/
commit=$(build_gov_commit "$6" "$7") || { echo "the commit could not be built"; exit 2; }
write_gov_ref "$5" "$6" "$commit" && rc=0 || rc=$?
[ "$rc" = 0 ] || echo "$GOVREF_WHY"
exit "$rc"
"""


class Unread(Exception):
    """An adopter's row that could not be read, its cause in words that spell no address: the reading is `unverified`."""


# --------------------------------------------------------------------------------------------- the credential
def load_secret_scan():
    """The runtime kit's `secret_scan.py`, the one reader of a secret by reference. LookupError where no runtime kit is here."""
    home = str(govkit.resolve_kit_dir("runtime", "secret_scan.py", KIT))
    if home not in sys.path:
        sys.path.insert(0, home)
    import secret_scan
    return secret_scan


def print_credential(reference, home, host, act) -> int:
    """git's helper: for the act `get` over https at `host`, and no other host git was sent on to, the user and the password of
    `reference` on stdout; else nothing, which git reads as no answer."""
    asked = dict(ln.split("=", 1) for ln in sys.stdin.read().splitlines() if "=" in ln)
    if act != "get" or asked.get("protocol") != "https" or asked.get("host") != host:
        return 0
    value = load_secret_scan().read_secret_ref(reference, home)
    if value and "\n" not in value:
        sys.stdout.buffer.write(f"username=x-access-token\npassword={value}\n".encode("utf-8"))   # bytes: text mode ends a line in CRLF here
    return 0


def build_grant_env(root, row, scratch) -> dict:
    """The environment of one row's git: `build_step_env`'s, whose folders are made here, and for an https address the one
    helper that may answer for its host."""
    for name in ("home", "tmp", govkit.upgrade_steps.STEP_HOOKS_DIR):
        (pathlib.Path(scratch) / name).mkdir(parents=True, exist_ok=True)
    env, url = govkit.upgrade_steps.build_step_env(scratch), urllib.parse.urlsplit(row["remote"])
    if url.scheme.lower() == "https":
        home, _source, _reason = govkit.read_policy_value("runtime.secret-home", root)
        words = [pathlib.Path(sys.executable).as_posix(), "-I", HELPER.as_posix(), "credential", f"adopter-{row['key']}", home, url.netloc]
        at = int(env["GIT_CONFIG_COUNT"])
        env |= {"GIT_CONFIG_COUNT": str(at + 1), f"GIT_CONFIG_KEY_{at}": "credential.helper",
                f"GIT_CONFIG_VALUE_{at}": "!" + shlex.join(words)}
    return env


# --------------------------------------------------------------------------------------------- the reading
def load_committed_receipt(root, row, scratch) -> tuple[dict, str]:
    """`(the receipt at the row's branch, the commit it was read at)`, by one shallow fetch into a bare repository under
    `scratch`. Unread where the remote or the receipt gives no answer; what git said is never passed on, since it may spell
    the address."""
    # The fetch alone asks the remote, so it alone holds the grant's helper: the calls over the scratch repository have none.
    grant, at = build_grant_env(root, row, scratch), pathlib.Path(scratch) / f"{row['key']}.git"
    plain = govkit.upgrade_steps.build_step_env(scratch)

    def run_read(*args, env=plain):
        status, out, _err = govkit.run_bounded(["git", "-C", str(at), *args], str(scratch), FETCH_BOUND, env=env)
        return status, out
    at.mkdir()
    if run_read("init", "-q", "--bare")[0] != 0:
        raise Unread("no scratch repository could be made to read it in")
    for _attempt in (1, 2):
        status, _out = run_read("fetch", "-q", "--depth=1", "--no-tags", "--", row["remote"], f"refs/heads/{row['branch']}", env=grant)
        if status in (0, 128, "TIMEOUT"):   # git's own answers; any other exit is a git that crashed, seen under load, and is asked once more
            break
    if status != 0:
        raise Unread("the remote did not answer " + (f"within {FETCH_BOUND} s" if status == "TIMEOUT" else f"for its branch, git fetch exited {status}"))
    sha = run_read("rev-parse", "--verify", "-q", "FETCH_HEAD^{commit}")[1].strip()
    status, text = run_read("cat-file", "blob", f"FETCH_HEAD:{RECEIPT}")
    if status != 0:
        raise Unread(f"no receipt is committed at {sha[:8]}")
    try:
        receipt = json.loads(text)
    except ValueError:
        receipt = None
    if not isinstance(receipt, dict):
        raise Unread(f"the receipt at {sha[:8]} does not read")
    return receipt, sha


def derive_release_span(root, receipt, tags) -> tuple[str, list[dict]]:
    """`(the commit the install came from, the releases newer than it, oldest first)`. An install from a release starts at that
    tag; any other at the commit the receipt names, and a release that commit already holds is not newer. Unread where the
    receipt contradicts itself or names a release or a commit this repository does not hold."""
    fields = govkit.load_receipt_fields()
    why = fields.check_release_field(receipt)
    if why:
        raise Unread(f"the receipt contradicts itself: {why}")
    release, _remote, came_from = fields.read_receipt_release(receipt)
    if came_from == "source" or receipt.get("mode") == "source":
        return "", []
    if came_from == "release-tag":
        at = next((n for n, t in enumerate(tags) if t["tag"] == release), None)
        if at is None:
            raise Unread(f"the receipt's release {str(release)[:80]!r} is none of the releases here")
        return tags[at]["sha"], tags[at + 1:]
    commit = receipt.get("gov_commit")
    if not isinstance(commit, str) or not SHA_RE.fullmatch(commit) \
            or kit_release.run_git(root, "cat-file", "-e", commit + "^{commit}")[0] != 0:
        raise Unread("the receipt names no commit this clone holds")
    held = {t["tag"]: kit_release.run_git(root, "merge-base", "--is-ancestor", t["sha"], commit)[0] for t in tags}
    if not set(held.values()) <= {0, 1}:
        raise Unread("the releases do not read against the receipt's commit")
    return commit, [t for t in tags if held[t["tag"]] == 1]


@functools.lru_cache(maxsize=None)
def derive_moved_kits(root, base, head) -> frozenset:
    """The kits whose version moved between two commits, kept, since two adopters share most of a span."""
    return frozenset(kit for kit, _old, _new in kit_release.derive_kit_deltas(base, head, root))


def derive_open_orders(receipt) -> int | str:
    """How many rows of the receipt's `orders` name their file and read no `state` of `applied`, and `-`, never a zero, where that
    is no list. Whether the file is there is not asked: an outbox is seldom committed."""
    rows = receipt.get("orders") or []
    return "-" if not isinstance(rows, list) else sum(isinstance(row, dict) and bool(row.get("path")) and row.get("state") != "applied" for row in rows)


def read_adopter_reading(root, row, tags, scratch) -> dict:
    """S7: the record of one register row, but for its route. A row not registered yet is fetched by nobody; every read that
    failed is `unverified`, its counts `-`, and never a zero."""
    rec = {"key": row["key"], "release": tags[-1]["tag"] if tags else "-", "receipt-sha": "-", "behind": "-", "releases": "-",
           "steps-pending": "-", "orders_open": "-", "reading": "unregistered", "route": "recorded", "shim_calls": "unread", "why": "-", "order": "-"}
    if not row["registered"]:
        return rec
    try:
        receipt, sha = load_committed_receipt(root, row, scratch)
        rec["receipt-sha"] = sha
        if not tags:
            raise Unread("no release of the kits is cut yet, so there is none to count from")
        base, span = derive_release_span(root, receipt, tags)
        kits, ends = receipt.get("kits"), [base, *(t["sha"] for t in span)]
        moved = [kit for old, new in zip(ends, ends[1:]) for kit in derive_moved_kits(root, old, new)]
        steps = govkit.upgrade_steps.derive_pending_steps(root, receipt, tags[-1]["sha"])[0]
        rec |= {"behind": {k: moved.count(k) for k in sorted(set(moved)) if isinstance(kits, list) and k in kits},
                "releases": len(span), "steps-pending": len(steps), "orders_open": derive_open_orders(receipt), "reading": "read"}
    except (Unread, govkit.Refusal) as exc:
        rec |= {"reading": "unverified", "why": " ".join(str(exc).split())[:300]}
    return rec


# --------------------------------------------------------------------------------------------- the route
def derive_adopter_route(reading, value, row, bound) -> tuple[str, bool]:
    """S8's table: `(the route, whether an owner item is raised)` of one reading under `deploy.currency`'s `value`. `offered` is
    the route asked for: it stands only once the offer program said it did."""
    if value == "pull-only" or reading["reading"] == "unregistered":
        return "recorded", False
    if reading["reading"] == "unverified":
        return "reported", True
    if reading["releases"] <= bound:
        return "reported", False
    if value == "push-branches" and row["grant"] == "branch-push":
        return "offered", False
    return "reported", True


def run_offer(root, key, release) -> str:
    """`""` once `kits.offer` has made its offer of `release` to the adopter `key`, else why there is none."""
    if not OFFER.is_file():
        return "kits.offer is not installed"
    status, _out, _err = govkit.run_bounded([sys.executable, str(OFFER), "run", key, "--release", release], str(root), OFFER_BOUND)
    return "" if status == 0 else f"kits.offer made none, exit {status}"


def write_adopter_item(root, key, release, kind=ITEM_KIND, slug=ITEM_SLUG, options=("tell", "leave"), recommend="tell", say=SAY) -> int:
    """One owner item of the adopter `key` at `release`, by default the reading's own; the mailbox opens none a second time -> 0,
    or 1 where it was not raised, which a line of the program `say` tells."""
    try:
        rc, out, err = kit_release.run_kit_verb(root, "runtime", "owner_items.py", "raise", kind, slug,
                                                *(word for option in options for word in ("--option", option)),
                                                "--recommend", recommend, "--key", f"{key} {release}")
    except govkit.Refusal as exc:
        rc, out, err = 2, "", str(exc)
    said = (out.strip() or err.strip() or "it printed nothing").splitlines()
    print("\n".join(said) if rc == 0 else f"{say} — {key} · owner item not raised, exit {rc}: {said[-1][:300]}")
    return 0 if rc == 0 else 1


# --------------------------------------------------------------------------------------------- the record
def read_adopter_tips(root, remote) -> None:
    """Every adopter's ref fetched from `remote` into this clone's cache; a Refusal where it does not answer: a record written
    over a tip nobody read would be lost, or lose another node's."""
    rc, _out, _err = kit_release.run_git(root, "fetch", "-q", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance", "--prune",
                                         remote, f"+{ADOPTER_REFS}*:{ADOPTER_CACHE}*", bound=FETCH_BOUND)
    if rc != 0:
        raise govkit.Refusal(f"{SAY} — refused · dead probe · the adopters' records were not fetched, git fetch exited {rc}")


def read_adopter_records(root, key) -> tuple[str, list[dict]]:
    """`(the cached tip of the adopter's ref, every record on it, newest first)`, each empty where there is none."""
    rc, out, _err = kit_release.run_git(root, "log", "--first-parent", "--format=%x01%H%n%B", ADOPTER_CACHE + key, "--")
    held = [part.partition("\n") for part in out.split("\x01")[1:]] if rc == 0 else []
    return held[0][0].strip() if held else "", [dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln) for _sha, _nl, body in held]


def render_record(rec) -> dict:
    """`rec` as its lines hold it: every value one line of text, the kit counts one JSON object."""
    return {k: json.dumps(v, sort_keys=True) if isinstance(v, dict) else " ".join(str(v).split()) for k, v in
            ((k, rec[k]) for k in RECORD_FIELDS)}


def write_adopter_record(root, remote, key, rec) -> str:
    """`rec` as one commit on the adopter's ref over the tip it was read at -> `""`, or why it is not on the remote. The reading
    the tip already holds writes none, and a write another node won is tried once more over that node's."""
    lines = render_record(rec)
    message = f"gov-adopter {key}\n\n" + "".join(f"{k}: {v}\n" for k, v in lines.items())
    door = pathlib.Path(govkit.resolve_kit_dir("memory-tree", "gov_record.py", KIT)) / "gov_record.py"
    factory = pathlib.Path(govkit.resolve_kit_dir("lib", "gov-ref.sh", KIT))
    env, why = {**kit_release.read_clean_env(), "GCM_INTERACTIVE": "never"}, ""
    for _attempt in (1, 2):
        tip, held = read_adopter_records(root, key)
        if held and all(held[0].get(k) == lines[k] for k in RECORD_FIELDS if k != "receipt-sha"):
            return ""
        argv = [govkit.resolve_bash(), "-c", REF_WRITER, "adopter-ref", factory.as_posix(), remote,
                pathlib.Path(sys.executable).as_posix(), door.as_posix(), ADOPTER_REFS + key, tip, message]
        status, out, _err = govkit.run_bounded(argv, str(root), WRITE_BOUND, env=env)
        if status == 0:
            return ""
        why = (out.strip().splitlines() or [f"the writer exited {status}"])[-1][:300]
        if status != 1:
            break
        read_adopter_tips(root, remote)
    return why


# --------------------------------------------------------------------------------------------- the run
def run_adopter_row(root, remote, row, tags, value, bound, scratch) -> tuple[dict, int]:
    """One row read, routed and recorded -> `(its record, 1 where something asked for was not done)`."""
    rec = read_adopter_reading(root, row, tags, scratch)
    rec["route"], raises = derive_adopter_route(rec, value, row, bound)
    failed, held = 0, read_adopter_records(root, row["key"])[1]
    # An offer of this release on any record of the ref was made: neither a tick a day nor one failed read between two pushes a
    # branch twice.
    if rec["route"] == "offered" and not any((r.get("route"), r.get("release")) == ("offered", rec["release"]) for r in held):
        why = run_offer(root, row["key"], rec["release"])
        if why:
            rec |= {"route": "recorded", "why": why}
            failed = int(OFFER.is_file())
        if failed:   # the offer recorded why it was not delivered and what the adopter has to do: this reading keeps both
            read_adopter_tips(root, remote)
            top = (read_adopter_records(root, row["key"])[1] or [{}])[0]
            if top.get("release") == rec["release"] and top.get("order", "-") != "-":
                rec |= {k: top[k] for k in ("why", "order")}
    if value == "push-branches" and raises and rec["reading"] == "read":
        rec["why"] = "read grant"
    if value != "pull-only" and rec["reading"] != "unregistered":
        what = rec["why"] if rec["reading"] == "unverified" else f"releases {rec['releases']} · steps-pending {rec['steps-pending']}" + (
            f" · {rec['why']}" if rec["why"] != "-" else "")
        print(f"{SAY} — {row['key']} · {rec['reading']} · {what} · {rec['route']}")
    why = write_adopter_record(root, remote, row["key"], rec)
    if why:
        print(f"{SAY} — {row['key']} · not recorded · {why}")
        failed = 1
    if raises:
        failed |= write_adopter_item(root, row["key"], rec["release"] if tags else "no-release")
    return rec, failed


def run_read(root, key=None) -> int:
    """`read`: gov's releases as its remote has them, then every row of the register, or the one `key` names -> the exit."""
    rows = [r for r in govkit.read_adopter_rows(root) if key is None or r["key"] == key]
    if not rows:
        raise govkit.Refusal(f"{SAY} — refused · " + ("the register holds no row" if key is None else f"no row of the register has the key {key}"))
    bad = [r["key"] for r in rows if not KEY_RE.fullmatch(r["key"])]
    if bad:
        raise govkit.Refusal(f"{SAY} — refused · no ref can be named after the key {', '.join(map(repr, bad))}")
    try:
        value = govkit.read_policy_value("deploy.currency", root)[0]
        bound = int(govkit.read_policy_value("currency.max-behind", root)[0])
    except LookupError as exc:
        raise govkit.Refusal(f"{SAY} — refused · its policy is unread: {exc}") from None
    try:
        state = kit_release.read_remote_state(root)
        tags = kit_release.read_published_tags(root, state)
    except govkit.Refusal as exc:
        raise govkit.Refusal(f"{SAY} — refused · gov's own releases do not read: {str(exc).removeprefix(f'{kit_release.SAY} — refused · ')}") from None
    read_adopter_tips(root, state["remote"])
    with govkit.upgrade_steps.build_scratch_dir(prefix="ar-") as scratch:
        done = [run_adopter_row(root, state["remote"], row, tags, value, bound, scratch) for row in rows]
    if value != "pull-only":
        waits = sum(rec["reading"] == "unregistered" for rec, _failed in done)
        print(f"{SAY} — {len(done)} row(s) against {tags[-1]['tag'] if tags else 'no release'}" + (f" · {waits} not registered" if waits else ""))
    return max(failed for _rec, failed in done)


# --------------------------------------------------------------------------------------------- the fixture
FX_SECRET = "fx-planted-token"
#: The demo kit of `ReleaseWorld`, with one upgrade step every install that claims the kit owes.
FX_STEP = """[[upgrade]]
id = "demo/move"
up = ["python", "{gov}/demo/demo.py", "up"]
down = ["python", "{gov}/demo/demo.py", "down"]
witness = ["python", "{gov}/demo/demo.py", "witness"]
surfaces = []
needs-target = false
"""
#: A program that keeps each call and answers with the exit its neighbour file names, 0 where there is none.
FX_PROGRAM = """import pathlib, sys
here = pathlib.Path(__file__)
with here.with_suffix(".log").open("a", encoding="utf-8") as fh:
    fh.write(" ".join(sys.argv[1:]) + "\\n")
sys.exit(int(here.with_suffix(".exit").read_text()) if here.with_suffix(".exit").is_file() else 0)
"""
#: The helper of the credential case: this program over a store that holds one planted secret, whatever home it is told.
FX_STORE = """import sys, types
sys.path.insert(0, %r)
import adopter_reading
adopter_reading.load_secret_scan = lambda: types.SimpleNamespace(read_secret_ref=lambda ref, _home: {"adopter-pushes": %r}.get(ref))
sys.exit(adopter_reading.main(sys.argv[1:]))
"""


class AdopterWorld(kit_release.ReleaseWorld):
    """`ReleaseWorld`, gov's remote and its clone, and beside them one bare repository per adopter of its register."""

    def __init__(self, case, top):
        super().__init__(case, top)
        self.said, self.registered = "", []
        desc = f"{kit_release.FX_PREFIX}/{kit_release.FX_KIT}/kit.toml"
        self.write_files({desc: (self.root / desc).read_text(encoding="utf-8") + FX_STEP})
        self.shas = [self.write_commit("1.1"), self.write_commit("1.2"), self.write_commit(), self.write_commit("1.3")]
        self.names = [f"gov/v2026-10-{20 + n}.1" for n in range(len(self.shas))]
        for name, sha in zip(self.names, self.shas):
            self.write_tag(name, sha)
        kit_release.run_git(self.root, "push", "-q", kit_release.FX_REMOTE, "refs/tags/gov/*:refs/tags/gov/*")
        self.stubs = self.top / "stubs"
        self.stubs.mkdir()
        for name in ("offer", "owner_items"):
            (self.stubs / f"{name}.py").write_text(FX_PROGRAM, encoding="utf-8", newline="\n")

    def write_adopter(self, key, grant="read", receipt=None, **fields):
        """An adopter's bare repository whose branch holds one receipt, at the first release where `fields` say nothing else, and
        its row; `receipt` is the file's own text where it is not one. A second call moves the branch."""
        bare = self.top / f"{key}.git"
        if not bare.is_dir():
            kit_release.run_git(self.top, "init", "-q", "--bare", "-b", "main", str(bare))
            self.registered.append({"key": key, "names": [f"Brand{key}"], "remote": bare.as_posix(), "branch": "main", "grant": grant})
        held = {"schema": 5, "kits": [kit_release.FX_KIT], "steps": [], "files": [], "install_from": "release-tag",
                "release": self.names[0], "source_remote": "https://kits.invalid/gov.git", **fields}
        text = json.dumps(held) if receipt is None else receipt
        who = "fx <fx@fixture.invalid> 1760000000 +0000"
        kit_release.run_git(bare, "fast-import", "--quiet", "--force", text=(
            f"commit refs/heads/main\ncommitter {who}\ndata 0\n" + (f"M 100644 inline {RECEIPT}\ndata {len(text.encode())}\n{text}\n" if text else "\n")))
        return bare

    def write_register(self):
        """The register of the rows planted so far, in gov's work tree, where its one reader looks."""
        text = "".join("[[adopter]]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in row.items()) + "\n" for row in self.registered)
        self.write_files({f"{kit_release.FX_PREFIX}/{KIT.name}/{govkit.ADOPTERS_FILE}": text})

    def run_adopters(self, *argv):
        """`(exit, what it said)` of `read`, the offer program and the mailbox stood in for."""
        real = govkit.resolve_kit_dir

        def resolve_stub(home, anchor, here):
            return self.stubs if anchor == "owner_items.py" else real(home, anchor, here)
        with mock.patch.object(govkit, "resolve_kit_dir", resolve_stub), mock.patch.object(sys.modules[__name__], "OFFER", self.stubs / "offer.py"), \
                mock.patch.object(govkit, "repo_root", lambda: self.root):
            rc, said = self.run_caught(lambda: main(["read", *argv]))
        self.said += said
        return rc, said

    def read_calls(self, name):
        """The calls one stand-in program was given, oldest first."""
        log = self.stubs / f"{name}.log"
        return log.read_text(encoding="utf-8").splitlines() if log.is_file() else []

    def read_hub_records(self):
        """`{key: [each record on the remote's ref, newest first]}`."""
        refs = kit_release.run_git(self.hub, "for-each-ref", "--format=%(refname)", ADOPTER_REFS)[1].split()
        return {ref.removeprefix(ADOPTER_REFS): [dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln) for body in
                kit_release.run_git(self.hub, "log", "--format=%x01%B", ref)[1].split("\x01")[1:]] for ref in refs}


def write_four_rows(w):
    """AC10's register: two adopters three releases behind, one of them granting a push, one whose remote is gone, one waiting."""
    w.write_adopter("pushes", "branch-push")
    w.write_adopter("reads")
    w.write_adopter("gone", "branch-push").rename(w.top / "away.git")
    w.registered.append({"key": "waits", "names": ["Brandwaits"]})
    w.write_register()


def check_route_case(w, value):
    """AC10: the four rows under one value of `deploy.currency`, then the same tick again, which records and offers nothing more."""
    write_four_rows(w)
    w.write_commit(policy=f'[deploy]\ncurrency = "{value}"\n')
    rc, said = w.run_adopters()
    records, items, offers = w.read_hub_records(), w.read_calls("owner_items"), w.read_calls("offer")
    raised = [c.split(" --key ")[1] for c in items]
    w.check("four commits, one a row", rc == 0 and {k: len(v) for k, v in records.items()} == dict.fromkeys(("pushes", "reads", "gone", "waits"), 1),
            (rc, records))
    top = {k: v[0] for k, v in records.items()}
    w.check("each holds what was read, and the shim calls unread", [(top[k]["reading"], top[k]["releases"], top[k]["behind"], top[k]["steps-pending"])
            for k in ("pushes", "gone", "waits")] == [("read", "3", '{"demo": 2}', "1"), ("unverified", "-", "-", "-"), ("unregistered", "-", "-", "-")]
            and all(r["shim_calls"] == "unread" and r["release"] == w.names[-1] for r in top.values()), top)
    want = {"pull-and-watch": (("reported", "reported", "reported"), ["pushes", "reads", "gone"], []),
            "push-branches": (("offered", "reported", "reported"), ["reads", "gone"], [f"run pushes --release {w.names[-1]}"]),
            "pull-only": (("recorded", "recorded", "recorded"), [], [])}[value]
    w.check("each row has its route, and the one waiting is recorded", (tuple(top[k]["route"] for k in ("pushes", "reads", "gone")), top["waits"]["route"])
            == (want[0], "recorded"), top)
    w.check("the items raised and the offers made", (raised, offers) == ([f"{k} {w.names[-1]}" for k in want[1]], want[2]), (items, offers))
    w.check("three rows are named, or none and nothing printed", said.count(f"\n{SAY} — ") + said.startswith(f"{SAY} — ") == (0 if value == "pull-only" else 4)
            and ("1 not registered" in said) == (value != "pull-only") and (value != "pull-only" or said == ""), said)
    if value != "push-branches":
        return
    w.write_adopter("reads", files=[{"path": "a file more"}])   # its branch moved, and what is counted did not
    rc, said = w.run_adopters()
    w.check("a second tick writes no commit and offers nothing", rc == 0 and w.read_hub_records() == records and w.read_calls("offer") == offers,
            (rc, said, w.read_hub_records()))
    away = (w.top / "pushes.git").rename(w.top / "hidden.git")
    w.run_adopters("--key", "pushes")
    away.rename(w.top / "pushes.git")
    rc, said = w.run_adopters("--key", "pushes")
    w.check("a read that failed between two is recorded, and the one after it offers nothing", rc == 0 and w.read_calls("offer") == offers
            and [r["route"] for r in w.read_hub_records()["pushes"]] == ["offered", "reported", "offered"], (rc, said, w.read_calls("offer")))


def check_offer_case(w):
    """The offer program absent, and one that made none: the row is recorded with the cause and is offered by no word of it."""
    w.write_adopter("pushes", "branch-push")
    w.write_register()
    w.write_commit(policy='[deploy]\ncurrency = "push-branches"\n')
    (w.stubs / "offer.py").rename(w.stubs / "away.py")
    rc, said = w.run_adopters()
    top = w.read_hub_records()["pushes"][0]
    w.check("with no offer program the line and the record say not installed", rc == 0 and "kits.offer is not installed · recorded" in said
            and (top["route"], top["why"]) == ("recorded", "kits.offer is not installed"), (rc, said, top))
    (w.stubs / "away.py").rename(w.stubs / "offer.py")
    (w.stubs / "offer.exit").write_text("1", encoding="utf-8")
    rc, said = w.run_adopters()
    w.check("an offer that was not made is no clean run", rc == 1 and "kits.offer made none, exit 1 · recorded" in said, (rc, said))
    remote = govkit.resolve_remote(w.root)[0]

    def run_told(root, key, release):
        """An offer that recorded why it was not delivered, as `offer.py` does."""
        rec = {**dict.fromkeys(RECORD_FIELDS, "-"), "key": key, "release": release, "why": "grant wider than declared", "order": "narrow the grant"}
        write_adopter_record(root, remote, key, rec)
        return "kits.offer made none, exit 1"
    with mock.patch.object(sys.modules[__name__], "run_offer", run_told):
        rc, said = w.run_adopters()
    top = w.read_hub_records()["pushes"][0]
    w.check("what the offer recorded of itself stands in the reading", rc == 1 and (top["reading"], top["route"], top["why"], top["order"])
            == ("read", "recorded", "grant wider than declared", "narrow the grant"), (rc, said, top))
    (w.stubs / "offer.exit").unlink()
    rc, said = w.run_adopters()
    w.check("and is asked for again", rc == 0 and w.read_hub_records()["pushes"][0]["route"] == "offered" and len(w.read_calls("offer")) == 2, (rc, said))


def check_reading_case(w):
    """AC11, its half here, and each receipt a count may start from: a release, a commit of no release, an old one, gov's own."""
    head = w.write_commit()
    for key, fields in (("tagged", {"release": w.names[2], "steps": [{"id": "demo/move", "introduced": None, "state": "applied"}]}),
                        ("commit", {"install_from": "any-commit", "release": None, "gov_commit": w.shas[1]}),
                        ("older", {"schema": 4, "gov_commit": w.commits[0]}), ("level", {"release": w.names[3], "gov_commit": head}),
                        ("source", {"install_from": "source", "release": None, "source_remote": "."})):
        w.write_adopter(key, **fields)
    w.write_register()
    rc, said = w.run_adopters()
    got = {k: (v[0]["reading"], v[0]["releases"], v[0]["behind"], v[0]["steps-pending"], v[0]["shim_calls"]) for k, v in w.read_hub_records().items()}
    w.check("each receipt is counted from where its install came", rc == 0 and got == {
        "tagged": ("read", "1", '{"demo": 1}', "0", "unread"), "commit": ("read", "2", '{"demo": 1}', "1", "unread"),
        "older": ("read", "4", '{"demo": 3}', "1", "unread"), "level": ("read", "0", "{}", "1", "unread"),
        "source": ("read", "0", "{}", "1", "unread")}, (rc, got))
    w.check("only the one over the bound raises an item", [c.split(" --key ")[1] for c in w.read_calls("owner_items")] == [f"older {w.names[-1]}"],
            w.read_calls("owner_items"))
    w.write_adopter("older", release=w.names[3])
    real, crashed = govkit.run_bounded, []

    def run_crashing(argv, *args, **kwargs):
        if "fetch" in argv and not crashed:
            crashed.append(argv)
            return 4294967295, "", ""
        return real(argv, *args, **kwargs)
    with mock.patch.object(govkit, "run_bounded", run_crashing):
        rc, said = w.run_adopters("--key", "older")
    chain = w.read_hub_records()["older"]
    w.check("an adopter that updated is a second commit over the first, though the first fetch of it crashed", crashed and rc == 0 and [r["releases"] for r in chain] == ["0", "4"], (rc, chain))


def check_orders_case(w):
    """DEPL-dShippedRelease-20 AC7: the orders an adopter's committed receipt holds and nobody marked `applied`, read over an https
    address, whose fetch alone holds the grant's helper; and a receipt whose `orders` is no list has no count of them."""
    address, real, seen = "https://adopter.invalid/their/tree.git", govkit.run_bounded, []
    rows = [{"kind": "hole", "id": "a", "path": ".governance/outbox/a.md"},
            {"kind": "attended", "id": "b", "path": ".governance/outbox/b.md", "state": "open"},
            {"kind": "attended", "id": "c", "path": ".governance/outbox/c.md", "state": "applied"}, {"kind": "hole", "id": "lost"}]
    bare = w.write_adopter("pushes", orders=rows)
    w.registered[-1]["remote"] = address
    w.write_adopter("torn", orders="two")
    w.write_register()

    def run_seen(argv, cwd, bound, env=None, **more):
        """The real call, the bare repository standing in for the https address, and which command of git's held the helper."""
        if argv[0] == "git" and pathlib.Path(argv[2]).name == bare.name:
            seen.append((argv[3], "credential adopter-pushes" in repr(env)))
        return real([bare.as_posix() if a == address else a for a in argv], cwd, bound, env=env, **more)
    with mock.patch.object(govkit, "run_bounded", run_seen):
        rc, said = w.run_adopters()
    top = {k: v[0] for k, v in w.read_hub_records().items()}
    w.check("two rows are open, and the applied one and the one with no path are not", rc == 0 and top["pushes"]["reading"] == "read"
            and top["pushes"]["orders_open"] == "2", (rc, said, top))
    w.check("a receipt whose orders are no list has no count of them, and keeps the others",
            (top["torn"]["releases"], top["torn"]["orders_open"]) == ("3", "-"), top["torn"])
    w.check("the fetch holds the grant's helper, and no other call over the scratch repository does", seen == [
        ("init", False), ("fetch", True), ("rev-parse", False), ("cat-file", False)], seen)


def check_unread_case(w):
    """A row nothing can be counted for is `unverified` with its cause, and neither an address nor a secret is printed or kept."""
    for key, text, fields, why in (
            ("bare", "", {}, "no receipt is committed at"), ("torn", '{"schema": 5, "ki', {}, "does not read"),
            ("listed", "[]", {}, "does not read"), ("other", None, {"release": "gov/v2020-01-01.1"}, "is none of the releases here"),
            ("lost", None, {"install_from": "any-commit", "release": None, "gov_commit": "0" * 40}, "names no commit this clone holds"),
            ("secret", None, {"source_remote": f"https://user:{FX_SECRET}@kits.invalid/gov.git"}, "holds a password"),
            ("steps", None, {"steps": "none"}, "schema 4 requires a list")):
        w.write_adopter(key, receipt=text, **fields)
    w.write_register()
    rc, said = w.run_adopters()
    records = {k: v[0] for k, v in w.read_hub_records().items()}
    for key, why in (("bare", "no receipt is committed at"), ("torn", "does not read"), ("listed", "does not read"), ("other", "is none of the releases here"),
                     ("lost", "names no commit this clone holds"), ("secret", "holds a password"), ("steps", "schema 4 requires a list")):
        rec = records.get(key, {})
        w.check(f"{key} is unverified: {why}", (rec.get("reading"), rec.get("releases")) == ("unverified", "-") and why in rec.get("why", ""), rec)
    held = kit_release.run_git(w.hub, "log", "--all", "--format=%B")[1]
    w.check("no secret and no address in any line or record", rc == 0 and not [x for x in (FX_SECRET, "kits.invalid", w.top.as_posix(), w.top.name)
            if x in said + held], (rc, said))
    for label, argv, plant, want in (("a key that is in no row", ("--key", "nobody"), lambda: None, "no row of the register has the key nobody"),
                                     ("a key no ref can hold", (), lambda: w.registered.append({"key": "a b", "names": ["Brandab"]}), "no ref can be named"),
                                     ("gov's own remote gone", ("--key", "bare"), lambda: (w.registered.pop(), w.hub.rename(w.top / "hidden.git")),
                                      "dead probe"), ("a register with no row", (), w.registered.clear, "the register holds no row")):
        plant()
        w.write_register()
        rc, said = w.run_adopters(*argv)
        w.check(f"{label} is refused, and nothing is recorded", rc == 2 and want in said, (rc, said))


def check_unreleased_case(w):
    """With no release cut a registered row is `unverified`, never level."""
    kit_release.run_git(w.hub, "for-each-ref", "refs/tags/gov")
    for name in w.names:
        kit_release.run_git(w.hub, "update-ref", "-d", f"refs/tags/{name}")
    w.write_adopter("reads")
    w.write_register()
    rc, said = w.run_adopters()
    rec = w.read_hub_records()["reads"][0]
    w.check("no release is no count", rc == 0 and (rec["reading"], rec["release"], rec["releases"]) == ("unverified", "-", "-")
            and "no release of the kits is cut yet" in rec["why"] and "against no release" in said, (rc, rec, said))


def check_race_case(w):
    """Another node's record between this one's read of the ref and its write: this one is written over it, and both stand."""
    w.write_adopter("reads")
    w.write_register()
    ref, real = ADOPTER_REFS + "reads", read_adopter_records
    other = kit_release.run_git(w.root, "commit-tree", kit_release.FX_EMPTY_TREE, text="gov-adopter reads\n\nkey: reads\nreading: another node\n")[1].strip()
    raced = []

    def read_and_lose(root, key):
        got = real(root, key)
        if len(raced) == 1:   # the write's own read of the tip, after the route's
            kit_release.run_git(w.root, "push", "-q", kit_release.FX_REMOTE, f"{other}:{ref}")
        raced.append(got[0])
        return got
    with mock.patch.object(sys.modules[__name__], "read_adopter_records", read_and_lose):
        rc, said = w.run_adopters()
    chain = w.read_hub_records()["reads"]
    w.check("the lost write is made again over the other node's", rc == 0 and [r["reading"] for r in chain] == ["read", "another node"], (rc, said, chain))
    hook = w.hub / kit_release.run_git(w.hub, "rev-parse", "--git-path", "hooks")[1].strip() / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    w.write_adopter("reads", release=w.names[3])
    rc, said = w.run_adopters()
    w.check("a remote that refuses the record is no clean run", rc == 1 and "reads · not recorded · the push was refused" in said
            and w.read_hub_records()["reads"] == chain, (rc, said))


def check_credential_case(w):
    """The helper as git itself calls it, over a planted store: it answers for the row's host alone, and the value is on no command
    line, in no environment and in no line of git's trace."""
    store = w.top / "a store" / "store.py"
    store.parent.mkdir()
    store.write_text(FX_STORE % (KIT.as_posix(), FX_SECRET), encoding="utf-8", newline="\n")
    row = {"key": "pushes", "remote": "https://adopter.invalid/their/tree.git", "branch": "main"}
    with mock.patch.object(sys.modules[__name__], "HELPER", store):
        env = build_grant_env(w.root, row, w.top / "scratch")
        plain = build_grant_env(w.root, {**row, "remote": w.hub.as_posix()}, w.top / "scratch")
        other = build_grant_env(w.root, {**row, "key": "reads"}, w.top / "scratch")
    trace = w.top / "trace.txt"
    env["GIT_TRACE"] = str(trace)

    def run_fill(env, host="adopter.invalid", scheme="https"):
        p = subprocess.run(["git", "credential", "fill"], input=f"protocol={scheme}\nhost={host}\n\n", env=env, cwd=str(w.top), capture_output=True,
                           encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, f"password={FX_SECRET}" in p.stdout.splitlines(), p.stdout + p.stderr
    w.check("git gets the secret of the row's host", run_fill(env)[:2] == (0, True), run_fill(env))
    for label, got in (("another host", run_fill(env, "elsewhere.invalid")), ("the same host over http", run_fill(env, scheme="http")),
                       ("a row whose reference resolves to nothing", run_fill(other)), ("an address that is no https one", run_fill(plain))):
        w.check(f"{label} gets none", got[0] != 0 and not got[1] and FX_SECRET not in got[2], got)
    said = trace.read_text(encoding="utf-8", errors="replace")
    w.check("the value is in no command line and no environment", "credential adopter-pushes" in said and FX_SECRET not in said + repr(env), said[-600:])
    w.check("the emptied environment holds no secret of the parent's", not [k for k in env if k.startswith("GOV_SECRET_")], sorted(env))


CASES = {**{f"currency-{v}": (lambda w, v=v: check_route_case(w, v)) for v in ROUTES}, "offer": check_offer_case, "reading": check_reading_case,
         "unread": check_unread_case, "unreleased": check_unreleased_case, "race": check_race_case,
         "credential": lambda w: (check_credential_case(w), check_orders_case(w))}
#: And the name under which one half of a case is asked for alone.
PLANTS = {**CASES, "orders-open": check_orders_case}


def run_adopter_case(case) -> int:
    """One case in a world of its own -> 0 where every check held, else 1; its closing line says how long it took."""
    began = time.monotonic()
    env = {k: v for k, v in kit_release.read_clean_env().items() if not k.startswith("GOV_") or k in ("GOV_BASH", "GOV_PYTHON")}
    env |= {"CLAUDE_CODE_SESSION_ID": "s-fx", "GOV_RUNLOG": "0", "GOV_SECRET_ADOPTER_PUSHES": FX_SECRET}
    top = tempfile.mkdtemp(prefix="ar-")
    print(f"adopter-reading: case {case}")
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            w = AdopterWorld(case, top)
            PLANTS[case](w)
            w.check("no line holds the planted secret", FX_SECRET not in w.said, w.said)
    finally:
        govkit.upgrade_steps.remove_tree(top)
    print(f"adopter-reading: case {case} · {len(w.misses)} missed · {time.monotonic() - began:.0f} s")
    return 1 if w.misses else 0


def main(argv) -> int:
    ap = argparse.ArgumentParser(prog="adopter_reading.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    ap.add_argument("--fixture", action="store_true", help="with --plant, one planted case, or --all of them")
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--all", action="store_true")
    sub = ap.add_subparsers(dest="verb")
    sub.add_parser("read", help="read the register's adopters").add_argument("--key", help="the one row to read")
    helper = sub.add_parser("credential", help="git's credential helper of one read")
    for word in ("reference", "home", "host", "act"):
        helper.add_argument(word)
    a = ap.parse_args(argv)
    if a.verb == "credential":
        return print_credential(a.reference, a.home, a.host, a.act)
    if (a.verb is None) == (not a.fixture) or a.fixture != (bool(a.plant) != a.all):
        ap.error("give read, or --fixture with --plant <case> or --all")
    if a.fixture:
        return max(run_adopter_case(case) for case in (CASES if a.all else [a.plant]))
    try:
        return run_read(govkit.repo_root(), a.key)
    except govkit.Refusal as exc:
        print(exc)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.modules["adopter_reading"] = sys.modules["__main__"]
    sys.exit(main(sys.argv[1:]))
