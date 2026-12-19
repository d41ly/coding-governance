#!/usr/bin/env python3
"""beat.py — the node beat: the node's capacity, free slots, load, holds and plan allowance, carried on the
supervisor's lease beat to every project the node serves (TOOL-dWellOiledMachine-52).

    python beat.py render                    one `<key>: <value>` line per NODE_BEAT_KEYS member, exit 0;
                                             `beat — refused · <key> · not a node value`, exit 1
    python beat.py members [--repo <root>]   one line per node with a live lease carrying a node beat, exit 0;
                                             `beat — members not read · <why>`, exit 2
    python beat.py fixture [--case <name>] [--plant <break>]
                                             the cases over a scratch node home, `lease-fields` and `members` over a
                                             scratch remote

`render_node_beat` reads the node profile (`profile.read_node_profile`, I6) and the node ledgers
(`ledgers.read_node_ledgers`, I23): `node-capacity` the profile's `capacity`; `node-free-slots` that less every
live reservation's `slots` across the node's projects, floored at 0; `node-load` and `node-load-source`
(`measure_node_load`); one `node-hold` per pool whose `hold-until` lies ahead, `<pool>@<reset utc>`, else `none`;
one `node-plan` per profile harness, `<harness> · <allowance hours or unknown> · <source> · <age seconds or -> ·
<pool>`; and `node-unaccounted`, the profile projects that never charged. With no profile every value is `-`.
`check_node_beat` then refuses a key outside NODE_BEAT_KEYS, a value outside its key's grammar, or a harness or
pool the profile does not declare, and the beat carries no node line at all. No project name, build, unit, act or
path is read into a value. The fleet tag is the lease record's own `fleet-tag`.

THE LOAD is read with the standard library and never a subprocess: `os.getloadavg()`'s one-minute figure over
`os.cpu_count()` where it exists, source `loadavg`; on Windows the busy fraction since the previous beat from
`GetSystemTimes` through `ctypes`, source `system-times`, the previous sample kept as the node facts' `[load]`
(`facts.write_node_fact`), and `-` on a first beat with no sample.

THE WIRING: `unattended.sh`'s `write_claim_beat` runs `render` before it writes, and `write_claim` appends the
lines of an exit 0 to the record of that beat and of no other write. The driver's `--lease fields <key>...` prints
them back per lease, its LEASE_NODE_KEYS the same seven in the same order (TOOL-dWellOiledMachine-1007).

MEMBERSHIP (TOOL-dWellOiledMachine-1012) is read and never stored: `members` joins the driver's `--claims` to its
`--lease fields` on the lease's name, through `discover.py`, and prints `<tag> · capacity <n> · free <m> · load <x> ·
beat <utc>` per fleet tag, or `beat — no live node beat`. An unread fleet is never an empty one: its exit is 2.

WHAT IT DOES NOT CHECK: a node that holds no live lease in this project, which `members` does not list; a lease that
changed hands between its two reads, whose line can carry the old tag with the new holder's values until the next
run; a plan source naming a project, since the source is a lowercase word the node's own plan reader writes; a load
above one CPU's worth, clamped to 1.
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts  # noqa: E402
import ledgers  # noqa: E402
import profile  # noqa: E402

SAY = "beat"
NODE_BEAT_KEYS = ("node-capacity", "node-free-slots", "node-load", "node-load-source", "node-hold", "node-plan",
                  "node-unaccounted")
MEMBER_KEYS = ("node-capacity", "node-free-slots", "node-load", "beat-utc")   # what `members` reads of a lease
DASH = "-"
COUNT_RE = re.compile(r"[0-9]+")
DECIMAL_RE = re.compile(r"[0-9]+(?:\.[0-9]+)?")
UTC_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
WORD_RE = re.compile(r"[a-z][a-z-]*")
LOAD_SOURCES = ("loadavg", "system-times")


# ------------------------------------------------------------------------------------------ the load
def measure_node_load(home=None):
    """S2: -> (load, source), the load a decimal text or `-`. Windows keeps its previous sample in the facts' `[load]`."""
    if hasattr(os, "getloadavg"):
        return f"{min(os.getloadavg()[0] / (os.cpu_count() or 1), 1.0):.2f}", "loadavg"  # ponytail: clamped at 1
    if not sys.platform.startswith("win"):
        return DASH, DASH
    import ctypes
    idle, kernel, user = ctypes.c_ulonglong(), ctypes.c_ulonglong(), ctypes.c_ulonglong()
    if not ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel), ctypes.byref(user)):
        return DASH, DASH
    now = {"idle": idle.value, "kernel": kernel.value, "user": user.value, "read-utc": facts.read_utc_now()}
    try:
        prev = facts.read_node_facts(home).get("load") or {}
    except ValueError:
        prev = {}
    try:
        facts.write_node_fact("load", now, home)
    except (ValueError, OSError):
        pass
    try:
        d_idle, d_total = now["idle"] - int(prev["idle"]), now["kernel"] - int(prev["kernel"]) + now["user"] - int(prev["user"])
    except (KeyError, TypeError, ValueError):
        return DASH, "system-times"
    if d_total <= 0:
        return DASH, "system-times"
    return f"{min(max(1 - d_idle / d_total, 0.0), 1.0):.2f}", "system-times"


# ------------------------------------------------------------------------------------------ the payload
def render_node_beat(home=None, repo=None) -> list:
    """S1, S3: the node beat's `key: value` lines, checked; `[refusal line]` where `check_node_beat` refuses them."""
    state, doc, _why = profile.read_node_profile(home, repo)
    if state != "read" or doc is None:
        return [f"{k}: {DASH}" for k in NODE_BEAT_KEYS]
    try:
        led = ledgers.read_node_ledgers(home)
    except ledgers.Refused:
        led = None
    capacity = doc.get("capacity")
    lines = [f"node-capacity: {capacity if capacity else DASH}"]
    if capacity and led is not None:
        held = sum(int(r.get("slots") or 0) for r in led["hardware"]["reservations"])
        lines.append(f"node-free-slots: {max(capacity - held, 0)}")
    else:
        lines.append(f"node-free-slots: {DASH}")
    load, source = measure_node_load(home)
    lines += [f"node-load: {load}", f"node-load-source: {source}"]
    if led is None:
        lines += [f"node-hold: {DASH}", f"node-plan: {DASH}", f"node-unaccounted: {DASH}"]
        return lines
    now = ledgers.read_utc_now()
    holds = [f"node-hold: {pool}@{ledgers.render_utc(at)}" for pool, r in sorted(led["plan"]["pools"].items())
             if isinstance(r, dict) and (at := ledgers.parse_utc(r.get("hold-until"))) is not None and at > now]
    lines += holds or ["node-hold: none"]
    plans = []
    for h in doc.get("harness") or []:
        pool = h.get("pool")
        reading = ledgers.read_pool_reading(led, pool) or {}
        hours = reading.get("allowance-hours")
        read_at = ledgers.parse_utc(reading.get("read-utc"))
        plans.append(f"node-plan: {h['name']} · {DASH if pool is None else ('unknown' if hours is None else f'{float(hours):g}')}"
                     f" · {reading.get('source') or 'none'} · {int((now - read_at).total_seconds()) if read_at else DASH}"
                     f" · {pool or DASH}")
    lines += plans or [f"node-plan: {DASH}"]
    seen = led["hardware"]["projects-seen"]
    lines.append(f"node-unaccounted: {sum(1 for r in doc.get('project') or [] if r.get('name') not in seen)}")
    why = check_node_beat(lines, doc)
    return [why] if why else lines


def check_node_beat(lines, profile_doc) -> str:
    """S3: '' where every line is a NODE_BEAT_KEYS member inside its grammar, its harness and pool the profile's;
    else `beat — refused · <key> · not a node value`."""
    rows = (profile_doc or {}).get("harness") or []
    harnesses, pools = {r.get("name") for r in rows}, {r.get("pool") for r in rows} - {None}

    def check_value(key, v):
        if v == DASH:
            return True
        if key in ("node-capacity", "node-free-slots", "node-unaccounted"):
            return bool(COUNT_RE.fullmatch(v))
        if key == "node-load":
            return bool(DECIMAL_RE.fullmatch(v))
        if key == "node-load-source":
            return v in LOAD_SOURCES
        if key == "node-hold":
            pool, _at, at = v.partition("@")
            return v == "none" or (pool in pools and bool(UTC_RE.fullmatch(at)))
        parts = v.split(" · ")   # node-plan
        return (len(parts) == 5 and parts[0] in harnesses and (parts[1] == "unknown" or parts[1] == DASH
                or bool(DECIMAL_RE.fullmatch(parts[1]))) and bool(WORD_RE.fullmatch(parts[2]))
                and (parts[3] == DASH or bool(COUNT_RE.fullmatch(parts[3]))) and (parts[4] == DASH or parts[4] in pools))
    for line in lines:
        key, sep, value = line.partition(": ")
        if not sep or key not in NODE_BEAT_KEYS or not check_value(key, value):
            return f"{SAY} — refused · {key if sep else line[:40]} · not a node value"
    return ""


# ------------------------------------------------------------------------------------------ the members
def derive_member_rows(claims, fields) -> list:
    """One line per fleet tag of `claims` whose lease reads `live` and holds a node value in `fields`, sorted by tag; a
    tag's newest `beat-utc` wins, its stamps being one node's clock."""
    newest = {}
    for name, tag, _status, _age, verdict in claims:
        values = fields.get(name)
        if verdict == "live" and values and any(v != DASH for v in values[:3]) \
                and (tag not in newest or values[3] > newest[tag][3]):
            newest[tag] = values
    return [f"{tag} · capacity {c} · free {f} · load {x} · beat {at}" for tag, (c, f, x, at) in sorted(newest.items())]


def run_members(repo) -> int:
    """The `members` verb's lines printed; 0, or 2 where either read was refused or not answered."""
    import discover  # lazily: `render` runs on every beat and needs no loop or roles reader
    try:
        lines = derive_member_rows(discover.read_claim_lines(repo), discover.read_lease_fields(repo, *MEMBER_KEYS))
    except (discover.DiscoverRefused, OSError) as exc:   # OSError: a root that is no directory
        print(f"{SAY} — members not read · {exc}")
        return 2
    print("\n".join(lines) or f"{SAY} — no live node beat")
    return 0


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):   # the fixture runs a verb under a captured stdout
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["render"]:
        lines = render_node_beat()
        print("\n".join(lines))
        return 1 if lines[0].startswith(f"{SAY} — refused") else 0
    if argv == ["members"] or (len(argv) == 3 and argv[:2] == ["members", "--repo"]):
        return run_members(pathlib.Path(argv[2] if len(argv) == 3 else ".").absolute())
    if argv[:1] == ["fixture"]:
        opts = dict(zip(argv[1::2], argv[2::2]))
        if len(argv) % 2 and set(opts) <= {"--case", "--plant"} and opts.get("--case") in (None, *CASE_RUNS) \
                and opts.get("--plant") in (None, *PLANTS):
            return run_fixture(opts.get("--case"), opts.get("--plant"))
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
FX_PROJECTS = ("pa-proj", "pb-proj")
FX_ACTS = ("act-pa-build", "act-pb-build")


class Fixture:
    """A scratch node home, GOV_NODE_HOME, holding a planted profile of capacity 6 and one harness on pool
    `personal`, and the two projects' reservations of 3 and 1 slots."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="bt-"))
        self.saved = os.environ.get("GOV_NODE_HOME")
        os.environ["GOV_NODE_HOME"] = str(self.top)
        rows = "".join(f'\n[[project]]\nname = "{n}"\n' for n in FX_PROJECTS)
        (self.top / profile.PROFILE_NAME).write_text(
            f'schema = "1.0"\ncapacity = 6\n\n[[harness]]\nname = "claude-code"\npool = "personal"\n{rows}',
            encoding="utf-8", newline="\n")
        now = ledgers.read_utc_now()
        later = ledgers.render_utc(now + ledgers.datetime.timedelta(hours=1))
        res = [{"id": f"r-{i}", "project": p, "slots": n, "kind": "item.build.unit", "act": a,
                "charged-utc": ledgers.render_utc(now), "expires-utc": later}
               for i, (p, n, a) in enumerate(zip(FX_PROJECTS, (3, 1), FX_ACTS))]
        self.led = {"hardware": {"schema": "1.0", "reservations": res, "waiting": [],
                                 "projects-seen": {p: ledgers.render_utc(now) for p in FX_PROJECTS}},
                    "plan": {"schema": "1.0", "pools": {}, "reservations": [
                        {"id": r["id"], "project": r["project"], "pool": "personal", "hours": 1.0} for r in res]}}
        self.write()

    def write(self):
        ledgers.write_ledger_files(ledgers.resolve_ledgers_dir(), self.led)

    def run_verb(self, *argv):
        """`beat.py <argv>` in this process, so a plant reaches it -> (exit, stdout)."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = main(list(argv))
        return rc, out.getvalue()

    def remove(self):
        if self.saved is None:
            os.environ.pop("GOV_NODE_HOME", None)
        else:
            os.environ["GOV_NODE_HOME"] = self.saved
        from bindings import remove_tree  # lazily, as `render` needs none of it; git's objects are read-only on Windows
        remove_tree(self.top)


def run_case_render():
    """AC1: capacity 6, reservations of 3 and 1, pool `personal` with no reading."""
    fx = Fixture()
    try:
        rc, out = fx.run_verb("render")
        names = [n for n in (*FX_PROJECTS, *FX_ACTS, "item.build.unit") if n in out]
        return [("AC1 render prints node-capacity: 6 and node-free-slots: 2", rc == 0 and "node-capacity: 6\n" in out
                 and "node-free-slots: 2\n" in out, (rc, out)),
                ("AC1 render prints the plan line with no reading",
                 "node-plan: claude-code · unknown · none · - · personal\n" in out, out),
                ("AC1 no line names either project, its build or its act", not names, names)]
    finally:
        fx.remove()


def run_case_load():
    """AC2: two renders a second apart; the first with no `[load]` sample, no render spawning a subprocess."""
    fx = Fixture()
    spawned, real = [], subprocess.Popen

    class CountedPopen(real):
        def __init__(self, *a, **k):
            spawned.append(a[:1])
            super().__init__(*a, **k)
    subprocess.Popen = CountedPopen
    try:
        rc1, first = fx.run_verb("render")
        time.sleep(1)
        rc2, second = fx.run_verb("render")
    finally:
        subprocess.Popen = real
        fx.remove()
    want = "system-times" if sys.platform.startswith("win") else "loadavg"
    load = next((ln.split(": ", 1)[1] for ln in second.splitlines() if ln.startswith("node-load: ")), "")
    posix = hasattr(os, "getloadavg")
    return [("AC2 the first render, no sample planted, prints node-load: -", rc1 == 0 and (posix or "node-load: -\n" in first),
             first),
            ("AC2 the second prints a node-load between 0 and 1 and its source", rc2 == 0
             and bool(DECIMAL_RE.fullmatch(load)) and 0 <= float(load or -1) <= 1 and f"node-load-source: {want}\n" in second,
             second),
            ("AC2 no render spawned a subprocess", not spawned, spawned)]


def run_case_foreign_build():
    """AC3: a plan-ledger pool named for another project's build, `fy-TOOL-fy-1`, with a hold ahead."""
    fx = Fixture()
    try:
        ahead = ledgers.read_utc_now() + ledgers.datetime.timedelta(hours=1)
        fx.led["plan"]["pools"]["fy-TOOL-fy-1"] = {"allowance-hours": 0, "source": "limit-hold",
                                                   "read-utc": ledgers.render_utc(ledgers.read_utc_now()),
                                                   "hold-until": ledgers.render_utc(ahead)}
        fx.write()
        rc, out = fx.run_verb("render")
        return [("AC3 render refuses the hold, exit 1", rc == 1 and out == "beat — refused · node-hold · not a node value\n",
                 (rc, out)),
                ("AC3 no node- line and no `fy` is printed", not any(ln.startswith("node-") for ln in out.splitlines()) and "fy" not in out,
                 out)]
    finally:
        fx.remove()


def build_lease_world(top):
    """A bare remote `o.git` and its clone `a` under `top`, claims on -> (origin, repo, run_git, write_conf,
    write_lease); `write_lease` plants one `live` build lease and returns its commit."""
    origin, repo = top / "o.git", top / "a"

    def run_git(*args, text=None):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        p = subprocess.run(["git", *args], cwd=top, env=env, input=text if text is not None else "",
                           capture_output=True, encoding="utf-8", errors="replace", timeout=60, check=True)
        return p.stdout.strip()

    def write_conf(claims):
        (repo / ".unattended.conf").write_text(f'MEMORY_ROOT=memory\nRUN_CLAIMS="{claims}"\n', encoding="utf-8",
                                               newline="\n")

    def write_commit(ref, msg):
        tree = run_git("--git-dir", str(origin), "mktree")
        c = run_git("--git-dir", str(origin), "-c", "user.name=t", "-c", "user.email=t@t", "commit-tree", tree, text=msg)
        run_git("--git-dir", str(origin), "update-ref", ref, c)
        return c

    def write_lease(slug, offer=DASH, node_lines="", tag="z", hours=0):
        at = ledgers.render_utc(ledgers.read_utc_now() - ledgers.datetime.timedelta(hours=hours))
        msg = (f"gov-claim {slug}/build\n\nslug: {slug}\nnode: other\nhost: h\nsession: s9\nkeepalive: k\n"
               f"status: live\nlease-utc: {at}\nbeat-utc: {at}\nepoch: 1\nkind: build\nfleet-tag: {tag}\nrenews: yes\n"
               f"witness: -\noffer: {offer}\noffer-deadline: -\nlast-fetch: -\nclock-offset: -\n" + node_lines)
        return write_commit(f"refs/gov/leases/{slug}/build", msg)

    run_git("init", "-q", "--bare", "-b", "main", str(origin))
    write_commit("refs/heads/main", "base\n")   # with no default branch no policy reads, and every verdict is `unknown`
    run_git("clone", "-q", str(origin), str(repo))
    write_conf("on")
    return origin, repo, run_git, write_conf, write_lease


def run_case_lease_fields():
    """TOOL-dWellOiledMachine-1007 AC1, AC2: the driver's `--lease fields` over a bare remote holding two planted build
    leases, `fx` with every node beat key and no offer, `gy` with an offer and no node beat key."""
    import owner_items  # lazily: `render` runs on every beat and needs no driver
    fx = Fixture()
    try:
        origin, repo, run_git, write_conf, write_lease = build_lease_world(fx.top)

        def run_driver(*args):
            rc, out = owner_items.run_driver(repo, *args)   # stderr's conf-default notes are not the answer
            return rc, [ln for ln in out.splitlines() if not ln.startswith("unattended: NOTE")]

        planted = {k: [f"v{i}"] for i, k in enumerate(NODE_BEAT_KEYS)}
        planted.update({"node-capacity": ["6"], "node-hold": ["pa@2026-12-19T00:00:00Z", "pb@2026-12-20T00:00:00Z"]})
        write_lease("fx", node_lines="".join(f"{k}: {v}\n" for k, vals in planted.items() for v in vals))
        write_lease("gy", offer="b/s1")
        two = run_driver("--lease", "fields", "node-capacity", "offer")
        seven = run_driver("--lease", "fields", *NODE_BEAT_KEYS)
        claims = run_driver("--claims")
        host = run_driver("--lease", "fields", "host")
        bare = run_driver("--lease", "fields")
        write_conf("off")
        off = run_driver("--lease", "fields", "offer")
        write_conf("on")
        for slug in ("fx", "gy"):
            run_git("--git-dir", str(origin), "update-ref", "-d", f"refs/gov/leases/{slug}/build")
        none = run_driver("--lease", "fields", "offer")
        origin.rename(fx.top / "gone.git")
        gone = run_driver("--lease", "fields", "offer")
        want = "\t".join(["fx", *("; ".join(v) for v in planted.values())])
        return [("AC1 node-capacity and offer print per lease", two == (0, ["fx\t6\t-", "gy\t-\tb/s1"]), two),
                ("AC1 all seven node beat keys print in order, both node-hold values joined",
                 seven == (0, [want, "\t".join(["gy"] + [DASH] * len(NODE_BEAT_KEYS))]), seven),
                ("AC1 --claims keeps its five fields per row", claims[0] == 0 and [ln.split("\t")[0] for ln in claims[1]]
                 == ["fx", "gy"] and all(len(ln.split("\t")) == 5 for ln in claims[1]), claims),
                ("AC2 a key outside the list is refused by name, exit 2", host[0] == 2 and len(host[1]) == 1
                 and host[1][0].startswith("lease not written — ") and "'host'" in host[1][0], host),
                ("AC2 no key is refused, exit 2",
                 bare == (2, ["lease not written — --lease fields takes <key>... and nothing else"]), bare),
                ("AC2 RUN_CLAIMS off prints lease — off, exit 0", off == (0, ["lease — off"]), off),
                ("AC2 a remote holding no lease prints lease — none, exit 0", none == (0, ["lease — none"]), none),
                ("AC2 a remote that does not answer is lease not written, exit 2",
                 gone[0] == 2 and len(gone[1]) == 1 and gone[1][0].startswith("lease not written — "), gone)]
    finally:
        fx.remove()


def run_case_members():
    """TOOL-dWellOiledMachine-1012 AC1, AC2: `members` over four planted leases, tag `a` beating now and an hour ago,
    tag `b` beating last 25 hours ago and tag `c` with no node line; then claims off, a key the act refuses, the
    remote moved away and every lease deleted."""
    from bindings import EMPTY_TREE
    fx = Fixture()
    g = globals()
    saved = g["MEMBER_KEYS"]
    try:
        origin, repo, run_git, write_conf, write_lease = build_lease_world(fx.top)
        node = "node-capacity: {}\nnode-free-slots: {}\nnode-load: {}\n".format
        write_lease("fx", tag="a", node_lines=node(6, 2, "0.25"))
        write_lease("gy", tag="a", node_lines=node(5, 5, "0.75"), hours=1)
        stale = write_lease("hz", tag="b", node_lines=node(4, 4, "0.50"), hours=25)
        write_lease("jw", tag="c")
        sighted = ledgers.render_utc(ledgers.read_utc_now() - ledgers.datetime.timedelta(hours=25))
        with open(repo / ".git" / "gov-feed.log", "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"900\trefs/gov/leases/hz/build\tleases\t{EMPTY_TREE}\t{stale}\t{sighted}\n")

        def run_list():
            return fx.run_verb("members", "--repo", str(repo))
        four = run_list()
        write_conf("off")
        off = run_list()
        write_conf("on")
        g["MEMBER_KEYS"] = (*saved, "host")
        host = run_list()
        g["MEMBER_KEYS"] = saved
        origin.rename(fx.top / "gone.git")
        gone = run_list()
        (fx.top / "gone.git").rename(origin)
        for slug in ("fx", "gy", "hz", "jw"):
            run_git("--git-dir", str(origin), "update-ref", "-d", f"refs/gov/leases/{slug}/build")
        none = run_list()
        unread = f"{SAY} — members not read · "
        return [("AC1 one line, the newest live beat of tag a; not the older, the stale b or c with no node line",
                 four[0] == 0 and len(four[1].splitlines()) == 1
                 and four[1].startswith("a · capacity 6 · free 2 · load 0.25 · beat "), four),
                ("AC2 RUN_CLAIMS off is not read, exit 2", off[0] == 2 and off[1].startswith(f"{unread}RUN_CLAIMS is off"),
                 off),
                ("AC2 a key the act refuses is not read and names it, exit 2",
                 host[0] == 2 and host[1].startswith(unread) and "'host'" in host[1], host),
                ("AC2 a remote that does not answer is not read and says so, exit 2",
                 gone[0] == 2 and gone[1].startswith(unread) and "the remote did not answer" in gone[1], gone),
                ("AC2 no lease at all is no live node beat, exit 0", none == (0, f"{SAY} — no live node beat\n"), none)]
    finally:
        g["MEMBER_KEYS"] = saved
        fx.remove()


CASE_RUNS = {"render": run_case_render, "load": run_case_load, "foreign-build": run_case_foreign_build,
             "lease-fields": run_case_lease_fields, "members": run_case_members}
# Each case's planted break, the arm's red: a project name read into the payload, a subprocess load read, a foreign
# build passed by the check, a lease reader handed no node beat key, a stale lease handed on as live.
PLANTS = {"project-name": "render", "subprocess-load": "load", "pass-check": "foreign-build",
          "blind-reader": "lease-fields", "count-stale": "members"}


@contextlib.contextmanager
def set_blind_reader():
    """A scratch copy of the driver, its KIT_DIR the real kit, whose lease reader is handed no node beat key, found by
    `launch.resolve_kit_dir` in place of the real driver."""
    import launch
    real, anchor = launch.resolve_kit_dir, "unattended.sh"
    kit = real("unattended", anchor, HERE)
    text = (kit / anchor).read_text(encoding="utf-8")
    for old, new in (('KIT_DIR="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"', f'KIT_DIR="{kit.as_posix()}"'),
                     ('-v nks="$LEASE_NODE_KEYS"', '-v nks=""')):
        if text.count(old) != 1:
            raise ValueError(f"the driver holds {text.count(old)} of `{old}`, so blind-reader plants nothing")
        text = text.replace(old, new)
    with tempfile.TemporaryDirectory(prefix="br-", ignore_cleanup_errors=True) as tmp:
        (pathlib.Path(tmp) / anchor).write_text(text, encoding="utf-8", newline="\n")
        launch.resolve_kit_dir = lambda home, name, here: pathlib.Path(tmp) if name == anchor else real(home, name, here)
        try:
            yield
        finally:
            launch.resolve_kit_dir = real


@contextlib.contextmanager
def set_plant(plant):
    if plant == "blind-reader":
        with set_blind_reader():
            yield
        return
    g = globals()
    saved = {n: g[n] for n in ("render_node_beat", "measure_node_load", "check_node_beat", "derive_member_rows")}
    if plant == "project-name":
        g["render_node_beat"] = lambda home=None, repo=None: saved["render_node_beat"](home, repo) + [
            f"node-unaccounted: {r.get('project')}" for r in ledgers.read_node_ledgers(home)["hardware"]["reservations"]]
    elif plant == "subprocess-load":
        def measure_spawned(home=None):
            subprocess.run([sys.executable, "-c", "pass"], stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
            return saved["measure_node_load"](home)
        g["measure_node_load"] = measure_spawned
    elif plant == "pass-check":
        g["check_node_beat"] = lambda lines, profile_doc: ""
    elif plant == "count-stale":
        g["derive_member_rows"] = lambda claims, fields: saved["derive_member_rows"](
            [[*f[:4], "live"] for f in claims], fields)
    try:
        yield
    finally:
        g.update(saved)


def run_fixture(name=None, plant=None) -> int:
    """Each case over a fresh scratch node home: one `beat: ok|FAIL · <case> · <check>` line per check."""
    bad = 0
    for case_name in [name] if name else list(CASE_RUNS):
        try:
            with set_plant(plant):
                results = CASE_RUNS[case_name]()
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case_name} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
