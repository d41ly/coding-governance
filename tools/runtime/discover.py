#!/usr/bin/env python3
"""discover.py — a project's claimable ready set, and what each row's work needs (TOOL-dWellOiledMachine-54 S1, S2).

`derive_claimable_set(repo)` makes one read per call, each a bounded process of a sibling kit's verb run in `repo`
through `owner_items.run_kit_verb`, since a kit imports no sibling kit:

- the leases, the unattended driver's `--claims`, its five fields: name, fleet tag, status, beat-age, verdict. A
  name holding no `/` is a build lease, `<slug>/unit/<unit>` a unit lease; every other lease names no build's work.
  Where some verdict is `released`, the one state an offer is written in, the driver's `--lease fields offer` is a
  second read and a released row's `offer` is its lease's own; on every other row it is `-`;
- the builds' units, the memory-tree kit's `gen_build_index.py --units`: each unit's derived status and `order`,
  each build's `opened:` and its newest stream plan's units (§8 F5);
- per build holding a candidate unit, the loop kit's `position.py <slug> --json` through
  `progress.run_loop_verb`, bounded by `progress.LOOP_TIMEOUT_S`: its `state` and its `dependency` interrupts. A
  non-zero exit, a timeout or output that does not parse contributes no row for that build.

A row is claimable when it is (a) a unit whose status is `SPECCED` or `INPROGRESS` with no lease but a released or
expired one, in a build whose state is not `parked` and whose `dependency` interrupts hold none; a released unit
lease is that unit's row as `released`, an expired one (verdict `stale`) as `expired`, else it is `fresh`; or (b) a
build lease released or expired in a build with an (a) row. A lease whose status is `landed`, `aborted` or
`withdrawn` is never a row and leaves its unit none; a live, held or unknown one leaves its unit none.

`read_unit_needs(repo)` is what the row's work needs, the same for every unit of the project: the roles of
every workflow the roles kit's `handoff.py stage-rows <harness>` prints, over every harness script the workflows kit
holds, whose `driver` is `workflow` and whose loop `order` is 0 or at or after the `build` workflow's (§8 F6); per
role its harnesses (`roles_lib.py act`), whether each has a model (`roles_lib.py model`, exit 0) and its hardware
(`roles_lib.py hardware`).

WHAT THIS DOES NOT CHECK: another project's leases; whether a released lease's holder will come back; whether an
offer's window has passed, which the claim judges; a lease that changed between the two lease reads, which can only
reorder the list; a stream plan's grade beyond the one `--units` applies.
"""
from __future__ import annotations

import functools
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch  # noqa: E402 - the inline resolve_kit_dir
import owner_items  # noqa: E402 - the one bounded kit-verb runner
import progress  # noqa: E402 - the loop kit's position verb, bounded

CANDIDATE = ("SPECCED", "INPROGRESS")
SETTLED = ("CLOSED", "WONTDO", "SUPERSEDED")   # a unit no stream waits on again
TERMINAL_LEASE = ("landed", "aborted", "withdrawn")
VERB_BOUND = 600   # seconds one sibling verb may take, as progress.LOOP_TIMEOUT_S bounds the loop's
SLUG_RE = re.compile(r"[A-Za-z0-9]+")
CLAIMS_OFF = "RUN_CLAIMS is off, so no lease is read and none is taken"
NO_OFFER = "-"   # the offer of a row whose unit holds no lease, as the driver prints a lease with none


class DiscoverRefused(Exception):
    """A read discovery cannot make, so it answers nothing rather than an empty set."""


def run_sibling_verb(home, anchor, argv, repo):
    """stdout of `<kit>/<anchor> <argv>` in `repo`; otherwise DiscoverRefused naming the exit and its last line that is
    not the driver's `unattended: NOTE`, which follows the reason where a conf leaves a bound undeclared."""
    try:
        rc, out, err = owner_items.run_kit_verb(home, anchor, argv, repo, timeout=VERB_BOUND)
    except owner_items.Refused as exc:
        raise DiscoverRefused(str(exc)) from None
    if rc != 0:
        said = "\n".join(ln for ln in (out + err).splitlines() if not ln.startswith("unattended: NOTE"))
        raise DiscoverRefused(f"{anchor} {' '.join(argv)} exited {rc}: {owner_items.read_last_line(said)}")
    return out


def read_claim_lines(repo):
    """[[name, fleet tag, status, beat-age, verdict]] of this repository's leases, `--claims`'s five fields;
    DiscoverRefused where claims are off or the remote does not answer."""
    out = run_sibling_verb("unattended", "unattended.sh", ["--claims"], repo)
    if out.strip() == "claims: off":
        raise DiscoverRefused(CLAIMS_OFF)
    return [f[:5] for f in (line.split("\t") for line in out.splitlines()) if len(f) >= 5]


def read_lease_fields(repo, *keys):
    """{lease name: [each key's value, `-` for none]} of one `--lease fields <key>...`; DiscoverRefused where a key is
    refused, claims are off or the remote does not answer."""
    out = run_sibling_verb("unattended", "unattended.sh", ["--lease", "fields", *keys], repo)
    if out.strip() == "lease — off":
        raise DiscoverRefused(CLAIMS_OFF)
    return {f[0]: f[1:] for f in (line.split("\t") for line in out.splitlines()) if len(f) == len(keys) + 1}


def read_claim_rows(repo):
    """{(slug, unit or "build"): (status, verdict, beat-age or None, offer)} of this repository's leases, the offers
    read only where some verdict is `released`; DiscoverRefused as its two reads are."""
    lines = read_claim_lines(repo)
    offers = read_lease_fields(repo, "offer") if any(f[4] == "released" for f in lines) else {}
    rows = {}
    for name, _tag, status, age, verdict in lines:
        parts = name.split("/")
        if len(parts) == 1 and SLUG_RE.fullmatch(name):
            key = (name, "build")
        elif len(parts) == 3 and parts[1] == "unit" and SLUG_RE.fullmatch(parts[0]):
            key = (parts[0], parts[2])
        else:
            continue
        rows[key] = (status, verdict, int(age) if age.isdigit() else None, offers.get(name, [NO_OFFER])[0])
    return rows


def read_build_units(repo):
    """({slug: {"opened": date, "units": [(id, status, order)]}}, {slug: {stream: [(id, order)]}}) from
    `gen_build_index.py --units`."""
    builds, streams = {}, {}
    for line in run_sibling_verb("memory-tree", "gen_build_index.py", ["--units"], repo).splitlines():
        f = line.split(" · ")
        if not SLUG_RE.fullmatch(f[0]):
            continue
        b = builds.setdefault(f[0], {"opened": "-", "units": []})
        if len(f) == 3 and f[1] == "opened":
            b["opened"] = f[2]
        elif len(f) == 5 and f[1] == "stream":
            streams.setdefault(f[0], {}).setdefault(f[2], []).append((f[3], int(f[4]) if f[4].isdigit() else 0))
        elif len(f) == 4:
            b["units"].append((f[1], f[2], int(f[3]) if f[3].isdigit() else None))
    return builds, streams


def check_build_open(repo, slug):
    """True where `position.py <slug> --json` exits 0 with JSON whose `state` is not `parked` and whose
    `dependency` interrupts hold none; False on anything else, so the build contributes no row."""
    rc, out, _err = progress.run_loop_verb("position.py", [slug, "--json"], repo)
    if rc != 0:
        return False
    try:
        pos = json.loads(out)
    except ValueError:
        return False
    if not isinstance(pos, dict) or pos.get("state") == "parked":
        return False
    return not any(isinstance(i, dict) and i.get("kind") == "dependency" and i.get("holds")
                   for i in pos.get("interrupts") or [])


def derive_lease_class(lease):
    """`fresh` for no lease, `released` or `expired` for one a claimant may take, None for any other."""
    if lease is None:
        return "fresh"
    status, verdict = lease[:2]
    if status in TERMINAL_LEASE:
        return None
    if verdict == "released":
        return "released"
    return "expired" if verdict == "stale" else None


def derive_claimable_set(repo, check_open=check_build_open):
    """(rows, plans) of the claimable ready set at `repo` (S1): each row a dict of `slug`, `unit` (a unit id or
    `build`), `kind` (`unit` or `build`), `class` (`fresh`, `released` or `expired`), `age` (the lease's beat-age,
    None for a fresh unit), `opened`, `order` and `offer`, a released lease's own and `-` on every other row; `plans`
    `{slug: [[{id, order, settled}]]}`, one list per stream, `settled` true for a unit closed or under a live or held
    lease."""
    leases = read_claim_rows(repo)
    builds, streams = read_build_units(repo)
    rows, plans = [], {}
    for slug, b in builds.items():
        units = []
        for uid, status, order in b["units"]:
            lease = leases.get((slug, uid))
            cls = derive_lease_class(lease)
            if status in CANDIDATE and cls:
                units.append({"slug": slug, "unit": uid, "kind": "unit", "class": cls,
                              "age": lease[2] if lease else None, "opened": b["opened"],
                              "order": order, "offer": lease[3] if lease else NO_OFFER})
        if not units or not check_open(repo, slug):
            continue
        rows += units
        lease = leases.get((slug, "build"))
        cls = derive_lease_class(lease) if lease else None
        if cls in ("released", "expired"):
            rows.append({"slug": slug, "unit": "build", "kind": "build", "class": cls, "age": lease[2],
                         "opened": b["opened"], "order": None, "offer": lease[3]})
        status_of = {uid: status for uid, status, _o in b["units"]}
        for members in streams.get(slug, {}).values():
            plans.setdefault(slug, []).append([
                {"id": uid, "order": order, "settled": status_of.get(uid) in SETTLED
                 or (leases.get((slug, uid)) or ("", "", None))[1] in ("live", "held")}
                for uid, order in members])
    return rows, plans


def read_harness_names():
    """Every harness script the workflows kit holds, by file stem: the names `stage-rows` selects workflows by."""
    try:
        kit = launch.resolve_kit_dir("workflows", "unattended-unit.js", HERE)
    except LookupError as exc:
        raise DiscoverRefused(str(exc)) from None
    return sorted(p.name[:-3] for p in kit.glob("*.js") if not p.name.endswith(".template.js"))


@functools.lru_cache(maxsize=None)
def read_stage_roles(repo):
    """The roles of every workflow from `build`'s place on whose `driver` is `workflow` (S2, §8 F6), sorted."""
    entries = {}
    for harness in read_harness_names():
        try:
            rc, out, _err = owner_items.run_kit_verb("roles", "handoff.py", ["stage-rows", harness], repo,
                                                     timeout=VERB_BOUND)
        except owner_items.Refused as exc:
            raise DiscoverRefused(str(exc)) from None
        if rc == 0:
            entries.update(json.loads(out))
    if "build" not in entries or not isinstance(entries["build"].get("order"), int):
        raise DiscoverRefused("no harness's stage-rows prints the build workflow with its loop order")
    floor = entries["build"]["order"]
    return tuple(sorted({k["role"] for e in entries.values() if e.get("driver") == "workflow"
                         and isinstance(e.get("order"), int) and (e["order"] == 0 or e["order"] >= floor)
                         for k in (e.get("keys") or {}).values() if isinstance(k.get("role"), str)}))


@functools.lru_cache(maxsize=None)
def read_role_need(repo, role):
    """{"harnesses": {name: has a model}, "hardware": {} or {cpus, memory-gb}} of one role at `repo`."""
    names = [ln.split(" ", 1)[1] for ln in run_sibling_verb("roles", "roles_lib.py", ["act", role], repo).splitlines()
             if ln.startswith("harness ")]
    harnesses = {}
    for name in names:
        rc, _out, _err = owner_items.run_kit_verb("roles", "roles_lib.py", ["model", role, name], repo,
                                                  timeout=VERB_BOUND)
        harnesses[name] = rc == 0
    hw = run_sibling_verb("roles", "roles_lib.py", ["hardware", role], repo).strip()
    m = re.fullmatch(r"cpus=([0-9]+), memory-gb=([0-9]+)", hw)
    return {"harnesses": harnesses, "hardware": {"cpus": int(m[1]), "memory-gb": int(m[2])} if m else {}}


def read_unit_needs(repo):
    """{role: need} of a claimable row's work (S2): the same for every unit of the project, read once per process."""
    return {role: read_role_need(str(repo), role) for role in read_stage_roles(str(repo))}
