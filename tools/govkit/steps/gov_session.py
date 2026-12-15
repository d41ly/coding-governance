#!/usr/bin/env python3
"""gov_session.py — the upgrade step `roles/gov-session-to-intake` (TOOL-dWellOiledMachine-42 S5).

    python <gov tool root>/govkit/steps/gov_session.py up|down|witness <target> <prefix>

Its row is the roles kit descriptor's `[[upgrade]]`. TOOL-dWellOiledMachine-42 retired the role `gov-session`: a
hand-off to another session is now an `intake` message, `handoff.py send`, or a unit offered at placement, and the
role's agent file left the kit. `<prefix>` is the target's install prefix, the roles kit found under it by
`resolve_kit_dir`, so a kit homed under another name is found through the receipt.

THE UP removes the retired role file an update leaves, `ROLE_FILE` under the roles kit, and the role's
row from the roles index, `.claude/roles.json`, written back in the form `render_agents.py` writes it, so the index
is what the target's own render gives over the kit without the file and no target code runs. Neither present:
exit 0, nothing written. An index that does not parse as a JSON object holding `roles` refuses, exit 1, nothing
written. The seeded house text `house/gov-session.md` is gone before this step runs, moved by
`roles/house-overlays-to-instructions`: an adopter's edited one became the overlay unit `repo.house.gov-session`,
which this step keeps, printing `upgrade — kept repo.house.gov-session: edited by the adopter` (§8 F3), since it
is the adopter's own text. The before-image is written first and the role file removed last.

THE DOWN restores both paths from the before-image (`write_from_before_image`): a path edited since the up
refuses the whole down, exit 1, naming it, and nothing is restored.

THE WITNESS exits 0 when the roles kit holds no `ROLE_FILE` and the index, where there is one,
names no `gov-session` role; 1 otherwise. It reads the working tree and runs no target code.

WHAT IT DOES NOT CHECK: an adopter's own reference to the role in a file of its own, which the dead-path check
names; and an overlay unit selecting `role.gov-session` under another tag.

Exit 0 done, 1 refused or not applied, naming why, 2 a usage error.
"""

import importlib.util
import json
import pathlib
import sys

STEP_ID = "roles/gov-session-to-intake"
SAY = "upgrade"
ROLE = "gov-session"
ROLE_FILE = f"agents/{ROLE}.agent.md"  # spelled from ROLE: the dead-path check reads the literal
INDEX = ".claude/roles.json"
OVERLAY = ".governance/instructions.toml"
HOUSE_TAG = "repo.house.gov-session"
ROLES_HOME = "roles"


def load_steps():
    """The step reader beside this file's directory, imported by its path: the runner's `-I` drops
    this file's own directory from `sys.path`, and the before-image helpers live there."""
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


def read_role_file(target: pathlib.Path, prefix: str) -> str | None:
    """The target-relative path of the retired role file where the roles kit under `prefix` still holds it."""
    try:
        kit = STEPS.resolve_kit_dir(ROLES_HOME, "roles_lib.py", target / prefix)
    except LookupError:
        return None
    path = kit / ROLE_FILE
    return path.relative_to(target).as_posix() if target in kit.parents and path.is_file() else None


def read_index(data: bytes | None) -> dict | None:
    """The roles index `data` parses to, None where there is none; Refusal where it is no object holding `roles`."""
    if data is None:
        return None
    try:
        index = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as e:
        raise Refusal(f"{INDEX} does not parse as JSON ({e}); remedy: re-render it with render_agents.py --write")
    if not isinstance(index, dict) or not isinstance(index.get("roles"), dict):
        raise Refusal(f"{INDEX} holds no `roles` object; remedy: re-render it with render_agents.py --write")
    return index


def cmd_up(target: pathlib.Path, prefix: str) -> int:
    overlay = target / OVERLAY
    if overlay.is_file() and f'"{HOUSE_TAG}"' in overlay.read_text(encoding="utf-8", errors="replace"):
        print(f"{SAY} — kept {HOUSE_TAG}: edited by the adopter")
    role_file = read_role_file(target, prefix)
    index_path = target / INDEX
    index = read_index(index_path.read_bytes() if index_path.is_file() else None)
    if role_file is None and (index is None or ROLE not in index["roles"]):
        print(f"{SAY} — {STEP_ID} · no {ROLE} role file or index row, so there is nothing to retire")
        return 0

    def derive_after(before):
        # with an image held, its paths and before bytes, so a re-run over a killed up converges on the first image
        if before is None:
            after = {} if role_file is None else {role_file: None}
            data = index_path.read_bytes() if index_path.is_file() else None
        else:
            after, data = dict.fromkeys(rel for rel in before if rel != INDEX), before.get(INDEX)
        held = read_index(data)
        if held is not None and ROLE in held["roles"]:
            del held["roles"][ROLE]   # the form render_agents.py's index writer writes
            after[INDEX] = (json.dumps(held, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("utf-8")
        return after

    after = STEPS.write_before_image(target, STEP_ID, derive_after)
    if after.get(INDEX) is not None:
        index_path.write_bytes(after[INDEX])
    for rel in [rel for rel, v in after.items() if v is None]:  # LAST: the witness reads the file's absence
        (target / rel).unlink(missing_ok=True)
    print(f"{SAY} — {STEP_ID} · retired {', '.join(sorted(after))}")
    return 0


def cmd_down(target: pathlib.Path, prefix: str) -> int:
    restored = STEPS.write_from_before_image(target, STEP_ID)
    print(f"{SAY} — {STEP_ID} · down · restored {', '.join(restored) or 'nothing: no before-image, no up applied'}")
    return 0


def cmd_witness(target: pathlib.Path, prefix: str) -> int:
    role_file = read_role_file(target, prefix)
    index_path = target / INDEX
    index = read_index(index_path.read_bytes() if index_path.is_file() else None)
    if role_file is not None or (index is not None and ROLE in index["roles"]):
        print(f"{SAY} — {STEP_ID} · witness · {role_file or INDEX} still names {ROLE}: not applied")
        return 1
    print(f"{SAY} — {STEP_ID} · witness · no {ROLE} role file or index row: applied")
    return 0


def main(argv: list[str]) -> int:
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 3 or argv[0] not in verbs:
        sys.stderr.write("usage: python gov_session.py up|down|witness <target> <prefix>\n")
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
