#!/usr/bin/env python3
"""grants.py — the grant on every `[[adapter]]` row of the point registry, and its check (TOOL-dWellOiledMachine-17).

A row carries `grant = { service = "<name>", scopes = [<scope>...], secret = "<ref>" | "anonymous" }`, and
`probe = [<argv>...]` beside them wherever `scopes` is non-empty: an argv printing the scopes the credential
actually grants, one per line, `{kit}` in it standing for the registry file's directory. `check_adapter_grant(row)`
returns why it refuses the row, or None. `run_scope_probe(row, kit)` runs the probe in its own process, its
environment the caller's minus every `GOV_SECRET_*` variable but the row's own, so the secret is resolved into
that process alone, and returns the scopes it printed.

    python grants.py --check [<points file>]                     exit 0 every row holds · 1 a refused row, each printed · 2 unreadable
    python grants.py register <point> <name> [--points <file>]   exit 0 registered · 1 refused · 2 no such row or unreadable

`register` runs the check, then the probe, and refuses a granted scope the row does not declare ("wider than
declared"). A probe that cannot run, exits non-zero or prints nothing is a dead probe, and refuses. A row with
`secret = "anonymous"`, no scopes and no probe registers with no probe.

WHAT IT DOES NOT CHECK: that `service` names a real service or that the probe asks it; a probe's answer is
read as the credential's scopes. A secret reference's value is never read here.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import points  # noqa: E402
import redaction  # noqa: E402
import secret_scan  # noqa: E402

PROBE_BOUND = 60  # seconds a scope probe may take before it is a dead probe


def check_adapter_grant(row) -> str | None:
    """-> why `row`'s grant is refused, or None. Never echoes the `secret` it grades."""
    g = row.get("grant")
    if not isinstance(g, dict):
        return "no grant"
    if not (isinstance(g.get("service"), str) and g["service"].strip()):
        return "grant.service is empty"
    scopes = g.get("scopes")
    if not (isinstance(scopes, list) and all(isinstance(s, str) and s.strip() for s in scopes)):
        return "grant.scopes is not a list of non-empty strings"
    secret = g.get("secret")
    if not isinstance(secret, str) or not (secret == "anonymous" or secret_scan.SECRET_REF_RE.fullmatch(secret)):
        return "grant.secret is neither anonymous nor a reference"
    shapes = sorted({rid for _, _, rid in redaction.scan_secrets(secret)})
    if shapes:
        return f"grant.secret is a value shaped {', '.join(shapes)}, written where a reference belongs"
    probe = g.get("probe")
    if (scopes or probe is not None) and not (
            isinstance(probe, list) and probe and all(isinstance(a, str) and a for a in probe)):
        return "grant.probe is not an argv of non-empty strings, and a row declaring scopes declares one"
    return None


def run_scope_probe(row, kit) -> tuple[list | None, str | None]:
    """-> (the scopes the probe printed, None), or (None, why it is a dead probe)."""
    g = row["grant"]
    argv = [a.replace("{kit}", str(kit)) for a in g["probe"]]
    try:
        p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=PROBE_BOUND, env=secret_scan.derive_child_env(g["secret"]))
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"it could not run ({type(exc).__name__})"
    if p.returncode != 0:
        return None, f"it exited {p.returncode}"
    granted = [s.strip() for s in p.stdout.splitlines() if s.strip()]
    if not granted:
        return None, "it printed nothing"
    return granted, None


def cmd_check(path) -> int:
    try:
        _, adapters = points.read_points(path)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"grants: {path.as_posix()} is unreadable: {exc}", file=sys.stderr)
        return 2
    refused = 0
    for i, row in enumerate(adapters, 1):
        why = check_adapter_grant(row)
        if why:
            refused += 1
            print(f"grants: {path.as_posix()} · [[adapter]] {i} ({row.get('point')}/{row.get('name')}) · {why}")
    print(f"grants: {len(adapters)} adapter(s), {refused} refused")
    return 1 if refused else 0


def cmd_register(point, name, path) -> int:
    try:
        _, adapters = points.read_points(path)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"grant — refused · {point} {name} · {path.as_posix()} is unreadable: {exc}")
        return 2
    row = next((a for a in adapters if a.get("point") == point and a.get("name") == name), None)
    if row is None:
        print(f"grant — refused · {point} {name} · no such [[adapter]] row in {path.as_posix()}")
        return 2
    why = check_adapter_grant(row)
    if why:
        print(f"grant — refused · {point} {name} · {why}")
        return 1
    g = row["grant"]
    if g.get("probe") is not None:
        granted, why = run_scope_probe(row, path.parent)
        if why:
            print(f"grant — refused · {point} {name} · dead probe: {why}")
            return 1
        wider = [s for s in dict.fromkeys(granted) if s not in g["scopes"]]
        if wider:
            print(f"grant — refused · {point} {name} · wider than declared: {', '.join(wider)}")
            return 1
    print(f"grant — {point} {name} · scopes {', '.join(g['scopes']) or 'none'}")
    return 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    default = HERE / "points.toml"
    if argv[:1] == ["--check"] and len(argv) <= 2:
        return cmd_check(pathlib.Path(argv[1]) if len(argv) == 2 else default)
    if argv[:1] == ["register"] and len(argv) in (3, 5) and (len(argv) == 3 or argv[3] == "--points"):
        return cmd_register(argv[1], argv[2], pathlib.Path(argv[4]) if len(argv) == 5 else default)
    print("usage: python grants.py --check [<points file>] | register <point> <name> [--points <file>]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
