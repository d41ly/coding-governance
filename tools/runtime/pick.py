#!/usr/bin/env python3
"""pick.py — the pick: what this node claims next of a project's claimable ready set (TOOL-dWellOiledMachine-54 S3, S4).

    python pick.py next --repo <root>          the ordered rows, one `pick — set aside` line per row set aside
    python pick.py fixture [--case offer] [--plant <plant>]
                                               AC1-AC5, pure cases and a bare remote with two clones, then the offer
                                               case over its own; `--case offer` runs that case alone

THE PICK (S3), `derive_pick(rows, needs, profile, plans, fleet_tag)`: pure, reading nothing and writing nothing, the
function the built-in `node-pick` adapter at `point.offer-sources` names, so another adapter row replaces it. It
returns `(ordered, aside)`, `aside` a list of `(row, why)`. In order:

1. a row is set aside when some role of its work has no harness among the profile's `[[harness]]` names
   (`harness`), no model on a harness kept (`model`), or needs more `cpus` or `memory-gb` than the profile's
   `[hardware]` holds (`hardware`), the first of those, role by role;
2. the rest are ordered by plan priority, `PLAN_PRIORITY_STAND_IN` for every build until Plan's ranking lands, then
   the oldest released or expired lease first, then the fresh units by their build's `opened:` date and their
   `order`;
3. a unit a recorded stream plan names is kept only once every lower-`order` unit of its stream is closed or
   leased;
4. the fresh units sharing the head's priority rotate by `derive_spread_start(fleet_tag, n)`, the first eight hex
   digits of the SHA-256 of the fleet tag modulo `n`, so two nodes start at different units;
5. a row whose `offer` names this node, or this node and a session, moves to the front: an offer only reorders, and
   never restores a row set aside. The offer is the released lease's own, read by `discover.py`, and a row offered
   to another node stays listed: the claim refuses it `offered`.

THE CLAIM (S4). `next` reads the profile through `profile.read_node_profile` at `resolve_node_home`, refusing
`pick — refused · profile <state>` unless it reads, and `pick — refused · claims · <why>` where discovery cannot
read; then prints `pick — plan priority: stand-in`, one `pick — set aside · <slug>/<unit> · <why>` per row set aside,
and one `pick — <slug>/<unit> · <class> · offer <offer>` per ordered row, or `pick — none`. The unattended kit's
`resume-tick.sh` claims the first row it can: `--lease acquire` for a fresh or released row, `--lease take-over`
for an expired one, a lost compare-and-swap moving to the next.

WHAT IT DOES NOT CHECK: a node's capacity or ledgers, admission's (TOOL-dWellOiledMachine-45, -53); the plan's own
ranking; whether a claim it lists will win the lease.
"""
from __future__ import annotations

import contextlib
import functools
import hashlib
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import discover  # noqa: E402
import profile  # noqa: E402

SAY = "pick"
#: Plan priority before Plan's ranking lands: one tier for every build, so age alone orders (§8 F2).
PLAN_PRIORITY_STAND_IN = 0
LEASED = ("released", "expired")


def derive_spread_start(fleet_tag, n):
    """S3 item 4: the first eight hex digits of the SHA-256 of `fleet_tag`, modulo `n`; 0 for no unit."""
    return int(hashlib.sha256(fleet_tag.encode("utf-8")).hexdigest()[:8], 16) % n if n else 0


def derive_aside_why(need, profile_doc):
    """`harness`, `model` or `hardware` for the first role of `need` the profile cannot run, None where it runs all."""
    names = {h.get("name") for h in profile_doc.get("harness") or [] if isinstance(h, dict)}
    hardware = profile_doc.get("hardware") or {}
    for role in sorted(need):
        kept = [h for h in need[role]["harnesses"] if h in names]
        if not kept:
            return "harness"
        if not any(need[role]["harnesses"][h] for h in kept):
            return "model"
        if any(n > (hardware.get(k) or 0) for k, n in need[role]["hardware"].items()):
            return "hardware"
    return None


def check_stream_turn(row, plans):
    """S3 item 3: True unless a stream of the row's build names its unit after a lower-`order` unit not settled."""
    for stream in plans.get(row["slug"], []):
        mine = next((u for u in stream if u["id"] == row["unit"]), None)
        if mine and any(u["order"] < mine["order"] and not u["settled"] for u in stream):
            return False
    return True


def derive_pick(rows, needs, profile_doc, plans, fleet_tag):
    """S3: `(ordered, aside)` over `rows`, `needs` keyed by `(slug, unit)`; pure."""
    aside, kept = [], []
    for row in rows:
        why = derive_aside_why(needs.get((row["slug"], row["unit"]), {}), profile_doc)
        if why:
            aside.append((row, why))
        else:
            kept.append(row)
    kept = [r for r in kept if check_stream_turn(r, plans)]
    ordered = sorted(kept, key=lambda r: (
        PLAN_PRIORITY_STAND_IN, r["class"] not in LEASED,
        -(r["age"] or 0) if r["class"] in LEASED else 0,
        "" if r["class"] in LEASED else str(r["opened"]),
        r["order"] if isinstance(r["order"], int) else float("inf"), r["slug"], r["unit"]))
    fresh = [i for i, r in enumerate(ordered) if r["class"] == "fresh"]   # one tier until plan priority lands
    start = derive_spread_start(fleet_tag, len(fresh))
    turned = [ordered[i] for i in fresh[start:] + fresh[:start]]
    for i, r in zip(fresh, turned):
        ordered[i] = r
    offered = [r for r in ordered if r["offer"] == fleet_tag or str(r["offer"]).startswith(fleet_tag + "/")]
    return offered + [r for r in ordered if r not in offered], aside


def run_pick_next(repo):
    """S4: the `next` verb's lines printed; 0, or 2 refused."""
    state, doc, why = profile.read_node_profile(repo=str(repo))
    if state != "read":
        print(f"{SAY} — refused · profile {state}")
        print(f"{SAY}: {why}", file=sys.stderr)
        return 2
    tag = doc.get("fleet-tag") or profile.resolve_repo_fleet_tag(str(repo))
    discover.read_stage_roles.cache_clear()
    discover.read_role_need.cache_clear()
    try:
        rows, plans = discover.derive_claimable_set(repo)
        needs = {(r["slug"], r["unit"]): discover.read_unit_needs(repo) for r in rows}
    except discover.DiscoverRefused as exc:
        print(f"{SAY} — refused · claims · {exc}")
        return 2
    print(f"{SAY} — plan priority: stand-in")
    ordered, aside = derive_pick(rows, needs, doc, plans, tag)
    for row, why in aside:
        print(f"{SAY} — set aside · {row['slug']}/{row['unit']} · {why}")
    for row in ordered:
        print(f"{SAY} — {row['slug']}/{row['unit']} · {row['class']} · offer {row['offer']}")
    if not ordered:
        print(f"{SAY} — none")
    return 0


# ---- the fixture (§7's arm) -------------------------------------------------------------------------------------
PLANTS = ("no-aside", "no-stream", "no-spread", "no-offer")
CASE_BOUND = 600   # seconds one world case may take, its driver calls included
FX, GY, HZ = "fxPick", "gyPick", "hzPick"   # the slug grammar refuses the spec's two-letter `fx` and `gy`
NODES = {"na": ("sA", "daily-agent", "a"), "nb": ("sB", "agent5", "b")}   # the users the fleet gives tags a and b


def derive_fixture_row(slug, unit, cls="fresh", age=None, opened="2026-01-01", order=1, offer="-"):
    return {"slug": slug, "unit": unit, "kind": "build" if unit == "build" else "unit", "class": cls, "age": age,
            "opened": opened, "order": order, "offer": offer}


FX_NEED = {"gov-builder": {"harnesses": {"claude-code": True}, "hardware": {}}}
FX_PROFILE = {"schema": "1.0", "fleet-tag": "b", "harness": [{"name": "claude-code"}],
              "hardware": {"cpus": 8, "memory-gb": 16}}


def run_pure_cases():
    """(name, held, detail) of the cases over planted rows: AC2's offer half, AC3, AC5."""
    codex = {"gov-builder": {"harnesses": {"codex": True}, "hardware": {}}}
    rows = [derive_fixture_row(FX, f"TOOL-{FX}-2", offer="b"), derive_fixture_row(GY, f"TOOL-{GY}-5", offer="b"),
            derive_fixture_row(GY, "build", "released", age=600)]
    needs = {(r["slug"], r["unit"]): FX_NEED for r in rows}
    needs[(FX, f"TOOL-{FX}-2")] = codex
    ordered, aside = derive_pick(rows, needs, FX_PROFILE, {}, "b")
    got = [f"{r['slug']}/{r['unit']}" for r in ordered]
    yield ("AC2 offer", got[:1] == [f"{GY}/TOOL-{GY}-5"] and f"{FX}/TOOL-{FX}-2" not in got
           and [w for _r, w in aside] == ["harness"], f"ordered {got} · aside {[w for _r, w in aside]}")
    big = {"gov-builder": {"harnesses": {"claude-code": True}, "hardware": {"cpus": 32}}}
    _o, aside = derive_pick(rows[:1], {(FX, f"TOOL-{FX}-2"): big}, FX_PROFILE, {}, "b")
    yield "AC2 hardware", [w for _r, w in aside] == ["hardware"], f"aside {[w for _r, w in aside]}"

    plan = {FX: [[{"id": f"TOOL-{FX}-3", "order": 1, "settled": False},
                  {"id": f"TOOL-{FX}-4", "order": 2, "settled": False}]]}
    rows = [derive_fixture_row(FX, f"TOOL-{FX}-3", order=3), derive_fixture_row(FX, f"TOOL-{FX}-4", order=4)]
    needs = {(r["slug"], r["unit"]): FX_NEED for r in rows}
    before = [r["unit"] for r in derive_pick(rows, needs, FX_PROFILE, plan, "b")[0]]
    plan[FX][0][0]["settled"] = True
    after = [r["unit"] for r in derive_pick(rows[1:], needs, FX_PROFILE, plan, "b")[0]]
    yield ("AC3 stream", before == [f"TOOL-{FX}-3"] and after == [f"TOOL-{FX}-4"],
           f"unleased {before} · TOOL-{FX}-3 leased {after}")

    rows = [derive_fixture_row(FX, f"TOOL-{FX}-{n}", order=n) for n in (1, 2, 3)]
    needs = {(r["slug"], r["unit"]): FX_NEED for r in rows}
    frozen = repr(rows)
    one, two = (derive_pick(rows, needs, FX_PROFILE, {}, "a") for _ in range(2))
    heads = {t: derive_pick(rows, needs, FX_PROFILE, {}, t)[0][0]["unit"] for t in "ab"}
    want = {t: f"TOOL-{FX}-{derive_spread_start(t, 3) + 1}" for t in "ab"}
    yield ("AC5 pure and spread", one == two and repr(rows) == frozen and heads == want and len(set(heads.values())) == 2,
           f"twice equal {one == two} · input untouched {repr(rows) == frozen} · heads {heads}, owed {want}")


class World:
    """A bare remote `o.git` and two clones, `na` on node a and `nb` on node b, each with a node home, under the
    host temp directory, short-named; the kits are this tree's, found as unit_holder's fixture finds them."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="pk", dir=os.environ.get("TEMP") or None)).absolute()

    def run_git(self, cwd, *args):
        import commit_queue
        rc, out, err = commit_queue.run_git(cwd, *args)
        if rc:
            raise OSError(f"git {' '.join(args[:3])} exited {rc}: {err or out}")
        return out

    def write_file(self, path, text):
        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def set_node(self, name):
        """This process's identity set to node `name`; -> its clone."""
        sid, user, _tag = NODES[name]
        os.environ.update(CLAUDE_CODE_SESSION_ID=sid, USERNAME=user, USER=user,
                          GOV_NODE_HOME=str(self.top / ("h" + name)))
        return self.top / name

    def run_driver(self, name, *args):
        import owner_items
        repo = self.set_node(name)
        rc, out = owner_items.run_driver(repo, *args)
        return rc, [ln for ln in out.split("\n") if ln and not ln.startswith("unattended: NOTE")]

    def write_main_commit(self, message):
        na = self.top / "na"
        self.run_git(na, "add", "-A")
        self.run_git(na, "commit", "-q", "--no-verify", "--allow-empty", "-m", message)
        self.run_git(na, "push", "-q", "--no-verify", FX_REMOTE, "HEAD:refs/heads/main")
        for name in NODES:
            if name != "na":
                self.run_git(self.top / name, "pull", "-q", "--no-rebase", FX_REMOTE, "main")

    def write_build(self, slug, units, opened):
        na = self.top / "na"
        ids = " ".join(u for u, _o in units)
        rows = "".join(f"| [{u} — u](spec/2026-01-01-spec-{u}.md) | INPROGRESS | rev-1 | 2026-01-01 |\n" for u, _o in units)
        self.write_file(na / "memory" / "builds" / slug / "README.md",
                        f"---\nslug: {slug}\nnode: a\nopened: {opened}\nstreams: tooling\nroster: TOOL\nids: {ids}\n---\n\n"
                        f"# {slug}\n\n<!-- gen:build-index -->\n**Build status:** OPEN · {len(units)} unit(s)\n\n"
                        f"<!-- gen:build-units -->\n| Unit | Status | Rev | Last change |\n|---|---|---|---|\n{rows}"
                        "<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n")
        for uid, order in units:
            self.write_file(na / "memory" / "builds" / slug / "spec" / f"2026-01-01-spec-{uid}.md",
                            f"# {uid} — u\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · node a · Tier-2 · base "
                            f"abcdef12 · streams tooling · order {order}\n\n"
                            "## 1. Goal\ng\n## 2. Scope (IN)\n- **S1** — s\n## 3. Non-goals (OUT)\nn\n## 4. Design\nd\n"
                            "## 5. Production-readiness checklist\nc\n## 6. Acceptance criteria\n- AC1 it works\n"
                            "## 7. Gates\nthe bar\n## 8. Open questions\nnone\n## 9. Revision log\n- rev-1\n"
                            "## 10. Reuse audit\nr\n")

    def build(self):
        hooks = self.top / "hk"
        hooks.mkdir()
        origin = self.top / "o.git"
        self.run_git(self.top, "init", "-q", "--bare", "-b", "main", str(origin))
        na = self.top / "na"
        self.run_git(self.top, "init", "-q", "-b", "main", str(na))
        self.write_file(na / ".unattended.conf", 'MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n')
        self.write_file(na / ".memory-tree.conf", 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n')
        self.write_file(na / "memory" / "project" / "stale-header-waiver.txt", "")   # the index requires it, empty
        self.write_build(FX, [(f"TOOL-{FX}-{n}", n) for n in (1, 2, 3, 4)], "2026-01-02")
        self.write_build(GY, [(f"TOOL-{GY}-{n}", n) for n in (4, 5)], "2026-01-01")
        self.write_build(HZ, [(f"TOOL-{HZ}-1", 1)], "2026-01-01")
        self.write_file(na / "memory" / "builds" / FX / "build" / f"2026-01-05-build-TOOL-{FX}-3-stream-plan-1.md",
                        f"**Serves:** stream-plan TOOL-{FX}-3 TOOL-{FX}-4\n\n# TOOL-{FX}-3 stream-plan 1\n\n```toml\n"  # census: kept cause-writer fixture: a record head its fixture plants
                        f'[[stream]]\nname = "tooling"\nunits = [{{ id = "TOOL-{FX}-3", order = 1 }}, '
                        f'{{ id = "TOOL-{FX}-4", order = 2 }}]\n```\n')
        for name, (sid, _user, tag) in NODES.items():
            clone = self.top / name
            if name != "na":
                self.run_git(self.top, "clone", "-q", "--template=", str(origin), name)
            for k, v in (("user.email", "fx@example.invalid"), ("user.name", "fx"), ("core.autocrlf", "false"),
                         ("core.hooksPath", hooks.as_posix())):
                self.run_git(clone, "config", k, v)
            if name == "na":
                self.run_git(na, "add", "-A")
                self.run_git(na, "commit", "-q", "--no-verify", "-m", "the pick fixture's base")
                head = self.run_git(na, "rev-parse", "HEAD")[:8]   # AC4: hzPick parked by the E2 row's recorded move
                self.run_git(na, "commit", "-q", "--no-verify", "--allow-empty", "-m", f"park {HZ}\n\nGov-Transition: "
                             f"building -> parked · build={HZ} · item=@any · sha={head}")
                self.run_git(na, "remote", "add", FX_REMOTE, str(origin))
                self.run_git(na, "push", "-q", "--no-verify", FX_REMOTE, "main")
            self.run_git(clone, "remote", "set-head", FX_REMOTE, "-a")
            self.write_file(self.top / ("h" + name) / profile.PROFILE_NAME, profile.render_profile(
                dict(FX_PROFILE, **{"fleet-tag": tag})))
            self.set_node(name)
            binder = HERE / "session_binding.py"
            subprocess.run([sys.executable, str(binder), "set", sid, "node", tag], cwd=str(clone), capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=120)

    def run_next(self, name):
        """(exit, the `next` lines) of node `name`, run in this process so a plant reaches it."""
        repo = self.set_node(name)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = run_pick_next(repo)
        return rc, out.getvalue().splitlines()


def run_world_cases(w):
    """(name, held, detail) of the cases over the two clones, in order: AC4, AC2, AC3, AC1."""
    na, nb = w.top / "na", w.top / "nb"
    rc, said = w.run_driver("na", "--lease", "acquire", "build", FX)
    yield "na drives fxPick", rc == 0, f"exit {rc} · {said[-1:]}"
    for uid in (f"TOOL-{FX}-1",):
        w.run_driver("na", "--lease", "acquire", "unit", FX, uid)
        rc, said = w.run_driver("na", "--lease", "release", "unit", FX, uid, "--as", "landed")
    w.set_node("nb")
    rows, _plans = discover.derive_claimable_set(nb)
    names = [f"{r['slug']}/{r['unit']}" for r in rows]
    prc, pout, _perr = discover.progress.run_loop_verb("position.py", [HZ, "--json"], nb)
    try:   # the parked build's own position, read whatever its exit: the move holds, and the state is its
        state = json.loads(pout).get("state")
    except ValueError:
        state = f"unread, exit {prc}"
    ok = (rc == 0 and f"{FX}/TOOL-{FX}-1" not in names and f"{FX}/TOOL-{FX}-2" in names and state == "parked"
          and not any(r["slug"] == HZ for r in rows) and all(r["offer"] == "-" for r in rows))
    yield "AC4", ok, (f"tombstone exit {rc} · {HZ} state {state}, position exit {prc} · rows {names} · "
                      f"offers {sorted({r['offer'] for r in rows})}")

    import discover as d   # AC2's world half: the builder set to codex alone, then a role needing 32 cpus
    w.write_file(na / ".governance" / "policy.toml",   # with its model, which S6 owes a harness the set names
                 'roles.harness.gov-builder = ["codex"]\nroles.model.gov-builder.codex = "gpt-5"\n')
    w.write_main_commit("policy: the builder on codex alone")
    rc, lines = w.run_next("nb")
    ok = rc == 0 and f"{SAY} — set aside · {FX}/TOOL-{FX}-2 · harness" in lines \
        and not any(ln.startswith(f"{SAY} — {FX}/TOOL-{FX}-2 ") for ln in lines)
    yield "AC2 harness", ok, f"exit {rc} · {lines[-6:]}"
    (na / ".governance" / "policy.toml").unlink()
    w.write_main_commit("policy: back to the default harness")
    held = d.read_role_need   # the role file is this tree's, so the need is planted at its one reader
    held.cache_clear()
    d.read_role_need = functools.lru_cache(maxsize=None)(
        lambda repo, role: dict(held(repo, role), hardware={"cpus": 32}) if role == "gov-builder" else held(repo, role))
    try:
        rc, lines = w.run_next("nb")
    finally:
        d.read_role_need = held
    ok = rc == 0 and f"{SAY} — set aside · {FX}/TOOL-{FX}-2 · hardware" in lines
    yield "AC2 hardware", ok, f"exit {rc} · {lines[-6:]}"

    rc, lines = w.run_next("nb")
    listed = [ln.split(" · ")[0].split(" — ")[-1] for ln in lines if ln.startswith(f"{SAY} — {FX}/")]
    w.run_driver("na", "--lease", "acquire", "unit", FX, f"TOOL-{FX}-3")
    rc2, lines2 = w.run_next("nb")
    listed2 = [ln.split(" · ")[0].split(" — ")[-1] for ln in lines2 if ln.startswith(f"{SAY} — {FX}/")]
    ok = (f"{FX}/TOOL-{FX}-3" in listed and f"{FX}/TOOL-{FX}-4" not in listed
          and f"{FX}/TOOL-{FX}-4" in listed2 and f"{FX}/TOOL-{FX}-3" not in listed2)
    yield "AC3", ok, f"unleased {listed} · TOOL-{FX}-3 leased {listed2}"

    rc, said = w.run_driver("na", "--lease", "acquire", "build", GY)
    rc, said = w.run_driver("na", "--lease", "release", "build", GY)
    w.set_node("nb")
    tick = resolve_tick()
    p = subprocess.run([discover.owner_items.hosts.resolve_bash(str(tick)), str(tick), "--repo", str(nb)], cwd=str(nb),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                       timeout=CASE_BOUND)
    out = p.stdout.replace("\r", "")
    rc3, claims = w.run_driver("nb", "--claims")
    holder = next((ln.split("\t")[1] for ln in claims if ln.split("\t")[0] == GY), "-")
    remote = w.run_git(nb, "ls-remote", FX_REMOTE, f"refs/gov/leases/{GY}/build")
    ok = (f"{SAY} — {GY}/build · released" in out and f"lease — {GY}/build" in out and holder == "b" and remote)
    yield "AC1", ok, (f"release exit {rc} · tick exit {p.returncode} · holder {holder} · remote {remote[:8] or 'none'} · "
                      f"{[ln for ln in out.splitlines() if ln.startswith(('pick', 'lease'))][-6:]}")


def run_offer_case(w):
    """(name, held, detail) of TOOL-dWellOiledMachine-1012 AC4: na, driving fxPick, offers its second unit to b."""
    uid = f"TOOL-{FX}-2"
    rc, said = w.run_driver("na", "--lease", "acquire", "build", FX)
    rc2, said2 = w.run_driver("na", "--lease", "offer", "unit", FX, uid, "--to", "b")
    rc3, lines = w.run_next("nb")
    fresh = [ln for ln in lines if " · fresh · " in ln]
    ok = (rc == rc2 == rc3 == 0 and f"{SAY} — {FX}/{uid} · released · offer b" in lines and bool(fresh)
          and all(ln.endswith(" · offer -") for ln in fresh))
    yield "offer", ok, f"acquire exit {rc} {said[-1:]} · offer exit {rc2} {said2[-1:]} · next exit {rc3} · {lines[-8:]}"


def resolve_tick():
    return discover.launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"


def run_pick_fixture(case=None, plant=None) -> int:
    """Every case, the pure ones, the world's, then the offer's in a world of its own, or the offer's alone under `case`;
    each world case bounded by CASE_BOUND; 0 when each holds."""
    if plant == "no-aside":
        globals()["derive_aside_why"] = lambda *_a: None
    if plant == "no-stream":
        globals()["check_stream_turn"] = lambda *_a: True
    if plant == "no-spread":
        globals()["derive_spread_start"] = lambda *_a: 0
    if plant == "no-offer":
        discover.read_lease_fields = lambda *_a: {}
    import commit_queue
    for name in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH", "GOV_NODE", "GOV_DOOR_VERB", "GOV_SESSION_KIND", "GOV_ACT",
                 *commit_queue.GIT_ENV_LEAKS):
        os.environ.pop(name, None)
    os.environ.update(GIT_AUTHOR_NAME="fx", GIT_AUTHOR_EMAIL="fx@example.invalid", GIT_COMMITTER_NAME="fx",
                      GIT_COMMITTER_EMAIL="fx@example.invalid", GIT_TERMINAL_PROMPT="0", GOV_RUNLOG="0",
                      PYTHONIOENCODING="utf-8")
    failed = n = 0
    for name, ok, detail in () if case else run_pure_cases():
        print(f"{'PASS' if ok else 'FAIL'} {name} — {detail}", flush=True)
        failed, n = failed + (not ok), n + 1
    for run_cases in (run_offer_case,) if case else (run_world_cases, run_offer_case):
        w = World()
        try:
            w.build()
            cases = run_cases(w)
            while True:
                start = time.monotonic()
                try:
                    name, ok, detail = next(cases)
                except StopIteration:
                    break
                except (OSError, ValueError, LookupError, TimeoutError, subprocess.SubprocessError,
                        discover.DiscoverRefused) as exc:
                    name, ok, detail = "a case", False, f"it did not complete: {exc}"
                took = time.monotonic() - start
                ok = ok and took <= CASE_BOUND
                print(f"{'PASS' if ok else 'FAIL'} {name} — {detail} · {took:.0f}s", flush=True)
                failed, n = failed + (not ok), n + 1
                if name == "a case":
                    break
        finally:
            remove_tree(w.top)   # git's objects are read-only on Windows
    print(f"{SAY}: fixture · {n - failed} of {n} case(s) held{f' · plant {plant}' if plant else ''}")
    return 1 if failed or not n else 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) == 3 and args[:2] == ["next", "--repo"]:
        return run_pick_next(pathlib.Path(args[2]).absolute())
    opts = dict(zip(args[1::2], args[2::2]))
    if args[:1] == ["fixture"] and len(args) % 2 and set(opts) <= {"--case", "--plant"} \
            and opts.get("--case") in (None, "offer") and opts.get("--plant") in (None, *PLANTS):
        return run_pick_fixture(opts.get("--case"), opts.get("--plant"))
    print(f"{SAY}: usage: next --repo <root> | fixture [--case offer] [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
