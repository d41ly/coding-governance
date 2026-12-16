#!/usr/bin/env python3
"""node_salt.py — the upgrade step `runtime/node-salt-to-secret-ref` (TOOL-dWellOiledMachine-992 S4).

    python <gov tool root>/govkit/steps/node_salt.py up|down|witness <target> <prefix>
    python <gov tool root>/govkit/steps/node_salt.py --fixture

Its row is the runtime kit descriptor's `[[upgrade]]`. TOOL-dWellOiledMachine-79 S7 moved the node salt from the
store names TOOL-dWellOiledMachine-33 S6 wrote, the Credential Manager target `gov-node-salt` and libsecret's
`service gov key node-salt`, to the secret reference `node_salt`, so a node whose salt sits under the old name
would derive new digests at its first salted use. This step carries the old entry to the new name, additively.
The target's runtime kit is found under `<prefix>` by `resolve_kit_dir`, and its `secret_scan.py` loaded from that
path, the one reader and writer of a secret by reference.

THE UP reads `runtime.secret-home` with the target as the working directory. Under `os-keychain`, where
`read_secret_ref("node_salt")` finds nothing and the old name holds a value, it writes that value through
`write_secret_ref("node_salt", <value>)`, keeps the old entry, and prints `upgrade — node_salt carried from the
old store name`. A new name already holding a value, or an old name holding none, writes nothing, exit 0. Under
`env-injected` nothing is writable: where `GOV_NODE_SALT` is set it prints `upgrade — set GOV_SECRET_NODE_SALT to
GOV_NODE_SALT's value`, exit 0. A home that does not read refuses, exit 1.

THE DOWN writes nothing and exits 0: the up kept the old entry, so unit 33's reader still finds the same salt.

THE WITNESS exits 0 where the new name holds a value or the old name holds none, else 1.

The old name is read by `read_old_node_salt` alone. No value is printed, logged or written to a file.
`--fixture` runs the cases over an in-memory stand-in for `secret_scan`'s store, so no real store is touched, and
prints `node-salt: PASS` or `node-salt: FAIL · <case>`.

Exit 0 done, 1 refused or not applied, naming why, 2 a usage error.
"""

import contextlib
import importlib.util
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import types

STEP_ID = "runtime/node-salt-to-secret-ref"
SAY = "upgrade"
NAME = "node_salt"
OLD_TARGET = "gov-node-salt"                        # unit 33's Credential Manager target
OLD_ATTRS = ("service", "gov", "key", "node-salt")  # unit 33's libsecret attributes
OLD_ENV = "GOV_NODE_SALT"                           # unit 33's env-injected variable
RUNTIME_HOME = "runtime"
STORE_BOUND = 60  # seconds one secret-tool call may take


def load_steps():
    """The step reader beside this file's directory, imported by its path, as `gov_session.py` loads it."""
    path = pathlib.Path(__file__).resolve().parents[1] / "upgrade_steps.py"
    mod = sys.modules.get("upgrade_steps")
    if mod is not None and getattr(mod, "__file__", None) and pathlib.Path(mod.__file__).resolve() == path:
        return mod
    spec = importlib.util.spec_from_file_location("upgrade_steps", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["upgrade_steps"] = mod
    spec.loader.exec_module(mod)
    return mod


STEPS = load_steps()
Refusal = STEPS.Refusal


def load_scan(target: pathlib.Path, prefix: str):
    """The target's runtime kit's `secret_scan.py`, loaded from its path; it puts its own directory on `sys.path`."""
    try:
        kit = STEPS.resolve_kit_dir(RUNTIME_HOME, "secret_scan.py", target / prefix)
    except LookupError as e:
        raise Refusal(f"no runtime kit under the prefix holds secret_scan.py: {e}")
    spec = importlib.util.spec_from_file_location("secret_scan", kit / "secret_scan.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_secret_tool(scan, *attrs) -> str | None:
    """What `secret-tool lookup <attrs>` prints, or None; the value stays in this process."""
    try:
        p = subprocess.run(["secret-tool", "lookup", *attrs], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=STORE_BOUND, env=scan.derive_child_env())
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (p.stdout.rstrip("\n") or None) if p.returncode == 0 else None


def read_old_node_salt(scan, home) -> str | None:
    """The salt under unit 33's names: `GOV_NODE_SALT` under `env-injected`, else the Credential Manager target
    `gov-node-salt` on Windows and libsecret's `service gov key node-salt` elsewhere; None where none holds one."""
    if home == "env-injected":
        return os.environ.get(OLD_ENV) or None
    if os.name == "nt":
        return scan.read_credential_manager(OLD_TARGET)
    return run_secret_tool(scan, *OLD_ATTRS)


def read_home(scan, target: pathlib.Path) -> str:
    """`runtime.secret-home` read in the target; Refusal where it does not read."""
    with contextlib.chdir(target):
        home, why = scan.read_policy_value("runtime.secret-home")
    if home not in ("os-keychain", "env-injected"):
        raise Refusal(f"runtime.secret-home did not read in the target: {why or home}")
    return home


def cmd_up(target: pathlib.Path, prefix: str, scan=None) -> int:
    scan = scan or load_scan(target, prefix)
    home = read_home(scan, target)
    if home == "env-injected":
        if os.environ.get(OLD_ENV):
            print(f"{SAY} — set GOV_SECRET_NODE_SALT to {OLD_ENV}'s value")
        else:
            print(f"{SAY} — {STEP_ID} · env-injected and no {OLD_ENV}, so there is nothing to carry")
        return 0
    if scan.read_secret_ref(NAME, home):
        print(f"{SAY} — {STEP_ID} · {NAME} already holds a value, so nothing is carried")
        return 0
    old = read_old_node_salt(scan, home)
    if not old:
        print(f"{SAY} — {STEP_ID} · the old store name holds no salt, so there is nothing to carry")
        return 0
    try:
        scan.write_secret_ref(NAME, old, home)
    except OSError as e:
        raise Refusal(f"{NAME} was not written: {e}")
    print(f"{SAY} — {NAME} carried from the old store name")
    return 0


def cmd_down(target: pathlib.Path, prefix: str, scan=None) -> int:
    print(f"{SAY} — {STEP_ID} · down · nothing to restore: the up kept the old entry")
    return 0


def cmd_witness(target: pathlib.Path, prefix: str, scan=None) -> int:
    scan = scan or load_scan(target, prefix)
    home = read_home(scan, target)
    if scan.read_secret_ref(NAME, home) or not read_old_node_salt(scan, home):
        print(f"{SAY} — {STEP_ID} · witness · {NAME} holds the salt, or no old name does: applied")
        return 0
    print(f"{SAY} — {STEP_ID} · witness · the old store name holds a salt {NAME} lacks: not applied")
    return 1


def build_standin(store: dict, home="os-keychain"):
    """An in-memory stand-in for `secret_scan`'s store reads and writes, `store` keyed by target or reference."""
    def write_secret_ref(name, value, h=None):
        store["writes"] = store.get("writes", 0) + 1
        store[f"gov:{name}"] = value
    return types.SimpleNamespace(
        read_policy_value=lambda key: (home, ""),
        read_secret_ref=lambda name, h=None: store.get(f"gov:{name}"),
        write_secret_ref=write_secret_ref,
        read_credential_manager=lambda t: store.get(t),
        derive_child_env=lambda keep_ref=None: {})


def run_fixture() -> int:
    """AC4: an old salt carried byte-equal to `node_salt`, the old entry kept, the witness green, a second up
    writing nothing; a store whose new name holds a value is left alone, and one holding neither writes nothing."""
    global run_secret_tool
    salt = os.urandom(16).hex()
    store = {OLD_TARGET: salt, " ".join(OLD_ATTRS): salt}
    real = run_secret_tool
    run_secret_tool = lambda scan, *attrs: store.get(" ".join(attrs))   # noqa: E731 - the libsecret stand-in
    failed = []
    try:
        with tempfile.TemporaryDirectory(prefix="node-salt-") as d, contextlib.redirect_stdout(io.StringIO()):
            target, scan = pathlib.Path(d), build_standin(store)
            was = cmd_witness(target, "", scan)
            cmd_up(target, "", scan)
            if was != 1:
                failed.append("the witness read the old salt alone as applied")
            if scan.read_secret_ref(NAME) != salt:
                failed.append("the carried value differs from the old one")
            if store.get(OLD_TARGET) != salt:
                failed.append("the old entry was not kept")
            if cmd_witness(target, "", scan) != 0:
                failed.append("the witness after the up")
            writes = store.get("writes")
            cmd_up(target, "", scan)
            if store.get("writes") != writes or writes != 1:
                failed.append("a second up wrote again")
            empty = {}
            cmd_up(target, "", build_standin(empty))
            if empty.get("writes"):
                failed.append("an up over no old salt wrote")
            if cmd_down(target, "") != 0:
                failed.append("the down")
    finally:
        run_secret_tool = real
    print("node-salt: PASS" if not failed else f"node-salt: FAIL · {' · '.join(failed)}")
    return 1 if failed else 0


def main(argv: list[str]) -> int:
    if argv == ["--fixture"]:
        return run_fixture()
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 3 or argv[0] not in verbs:
        sys.stderr.write("usage: python node_salt.py up|down|witness <target> <prefix> | --fixture\n")
        return 2
    prefix = argv[2]
    if prefix not in ("", ".") and STEPS.derive_contained_rel(prefix) is None:
        sys.stderr.write(f"{SAY}: '{prefix}' is not an install prefix inside the target\n")
        return 2
    try:
        return verbs[argv[0]](pathlib.Path(argv[1]).resolve(), prefix)
    except Refusal as e:
        sys.stderr.write(f"{SAY} — {STEP_ID} · {argv[0]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
