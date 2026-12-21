#!/usr/bin/env python3
"""spawn_guard_pack.py — the upgrade step `agent-cap/spawn-guard-to-roles-pack-2` (TOOL-dBoundRoles-25,
S7). It stands in for the row that landed without the suffix, whose up and witness predate the pack table
(TOOL-dWellOiledMachine-1019).

    python <gov tool root>/govkit/steps/spawn_guard_pack.py up|down|witness <target> <prefix>

Its row is the hooks kit descriptor's `[[upgrade]]`. The hooks kit's agent limit hook retired, and every rule
it ran moved into the roles kit's spawn guard; this step moves a target's wiring with it. `<prefix>` is the
target's install prefix: the roles kit's `spawn-guard.fragment.json` is found under it by `resolve_kit_dir`,
the receipt first, and the target's own `settings-merge.py` at `<prefix>/settings-merge.py`, else at the path
its receipt row records.

THE UP. No command in the target's `.claude/settings.json` naming `agent-cap.js`: exit 0, nothing written.
A command is read in that file and in the pack table, `.claude/hook-packs.json`, alike. Otherwise it writes
the before-image of both files through the step reader's `write_before_image`, the after-state computed first
by the same two merges run over scratch copies, so a re-run over a killed up converges on the first image.
Then, where the target installs the roles kit, it runs the target's `settings-merge.py --fragment <roles
kit>/spawn-guard.fragment.json`, and only then `settings-merge.py --fragment <tmp> --unwire` once per event
and matcher carrying the old command, `<tmp>` a fragment for that entry
written under `tempfile.mkdtemp`: the marker `agent-cap.js`, the group's event and matcher, and the hook
path the target's receipt records. Wiring first means a killed up leaves both hooks wired, never neither,
the order the hooks kit's descriptor records for a moved security guard. A target with neither the roles
kit nor the policy kit loses the guard, which matches what it had: rule 6 is armed only by a role index and
rule 7 only by the policy kit. A target installing the policy kit and no roles kit is refused before any
write, exit 1, naming the roles kit as rule 7's home and govkit's command installing it, the old hook left
wired, since the move would drop the agent limit (TOOL-dBoundRoles-43 S41). Both files then hold the
image's after-bytes, or the up refuses naming the drift.

THE WITNESS exits 0 when no command naming `agent-cap.js` is wired and, where the roles kit is installed,
a `PreToolUse` group or pack row whose matcher is `Workflow|Agent` carries a command naming `spawn-guard.js`,
in either file; 1 otherwise, the not-applied line naming rule 7's home and its install command where the up
would refuse. It reads the working tree and runs no target code.

THE DOWN restores both files from the before-image (`write_from_before_image`): byte-identical, or a
refusal, exit 1, naming the file where it was edited since the up, nothing restored.

WHAT IT DOES NOT CHECK: a hand-written command naming the old hook by another file name, and the old hook
file itself, which govkit's withdrawn arm removes under `--write-withdrawals` once the command has moved; nor
whether the dispatcher is wired for a pack row's event, which `check-wiring.sh` grades.

Exit 0 done, 1 refused or not applied, naming why, 2 a usage error.
"""

import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

STEP_ID = "agent-cap/spawn-guard-to-roles-pack-2"
SAY = "spawn-guard-pack"
SETTINGS = ".claude/settings.json"
PACKS = ".claude/hook-packs.json"
OLD_MARKER = "agent-cap.js"
# The retired hook's fragment fields: the unwire reads its name alone, and settings-merge grades the rest.
OLD_PACK = {"name": "agent-cap", "owner": "agent-cap", "class": "record", "failure": "open", "budget-ms": 1000,
            "key": "none"}
NEW_MARKER = "spawn-guard.js"
FRAGMENT = "spawn-guard.fragment.json"
ROLES_HOME = "roles"
POLICY_HOME = "policy"
POLICY_ANCHOR = "policy.py"
GOVKIT = pathlib.Path(__file__).resolve().parents[1]  # gov's govkit kit, whose `apply` installs a kit
MERGER = "settings-merge.py"
EVENT = "PreToolUse"
MATCHER = "Workflow|Agent"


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


def read_file(path: pathlib.Path) -> bytes | None:
    """The bytes of `path`, None where no file is there."""
    return path.read_bytes() if path.is_file() else None


def read_settings(data: bytes | None, rel: str = SETTINGS) -> dict:
    """The JSON document `data` of the file `rel`, {} where there is none; text that is no JSON object refuses."""
    if data is None:
        return {}
    try:
        doc = json.loads(data.decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError) as e:
        raise Refusal(f"{rel}: does not parse as JSON ({e}), so its hooks cannot be read") from None
    if not isinstance(doc, dict):
        raise Refusal(f"{rel}: is not a JSON object, so its hooks cannot be read")
    return doc


def read_groups(doc: dict, marker: str) -> list[tuple[str, str]]:
    """Each `(event, matcher)` of a group in `doc` holding a command that names `marker`, in file order, once."""
    out = []
    hooks = doc.get("hooks") if isinstance(doc.get("hooks"), dict) else {}
    for event, groups in hooks.items():
        for g in groups if isinstance(groups, list) else []:
            inner = g.get("hooks") if isinstance(g, dict) else None
            if any(isinstance(h, dict) and marker in str(h.get("command", "")) for h in inner or []):
                key = (event, g.get("matcher") if isinstance(g.get("matcher"), str) else "")
                if key not in out:
                    out.append(key)
    return out


def read_wired(target: pathlib.Path, marker: str) -> list[tuple[str, str]]:
    """Each `(event, matcher)` under which a command naming `marker` is wired in `target`: by a group of the
    settings file, or by a row of the pack table, read as a group holding its one command."""
    out = read_groups(read_settings(read_file(target / SETTINGS)), marker)
    events = read_settings(read_file(target / PACKS), PACKS).get("events")
    rows = {ev: [{"matcher": r.get("matcher"), "hooks": [r]} for r in rs if isinstance(r, dict)]
            for ev, rs in (events if isinstance(events, dict) else {}).items() if isinstance(rs, list)}
    return out + [k for k in read_groups({"hooks": rows}, marker) if k not in out]


def read_receipt_path(target: pathlib.Path, name: str) -> str | None:
    """The `path` of the target receipt's row whose `path` or `source` ends in `name`, None where none does."""
    try:
        rows = json.loads((target / ".governance" / "install.json").read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        return None
    for row in rows:
        if isinstance(row, dict) and row.get("path") and any(
                str(row.get(k) or "").split("/")[-1] == name for k in ("path", "source")):
            return str(row["path"])
    return None


def read_fragment(target: pathlib.Path, prefix: str) -> pathlib.Path | None:
    """The roles kit's spawn-guard fragment in `target` under `prefix`, None where no roles kit holds one."""
    try:
        kit = STEPS.resolve_kit_dir(ROLES_HOME, FRAGMENT, target / prefix)
    except LookupError:
        return None
    return kit / FRAGMENT if target in kit.parents else None


def read_merger(target: pathlib.Path, prefix: str) -> pathlib.Path:
    """The target's own settings-merge.py: at `<prefix>/`, else where its receipt row says; a refusal where neither is."""
    for rel in (f"{prefix}/{MERGER}" if prefix not in ("", ".") else MERGER, read_receipt_path(target, MERGER)):
        if rel and STEPS.derive_contained_rel(rel) and (target / rel).is_file():
            return target / rel
    raise Refusal(f"{MERGER}: the target holds none at {prefix or '.'}/ nor where its receipt records one, so "
                  f"its settings cannot be merged; remedy: install the settings-merge entry, then re-run the step")


def build_env() -> dict:
    """The caller's environment less every `GIT_` name, so a merge answers for the target alone."""
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def run_merges(target: pathlib.Path, merger: pathlib.Path, settings: pathlib.Path, fragment: pathlib.Path | None,
               groups: list[tuple[str, str]], scratch: pathlib.Path, old_path: str) -> None:
    """The up's merges over `settings`, run from the target root: the pack's fragment wired FIRST, then one
    `--unwire` per group still carrying the old command, each through a fragment written under `scratch`."""
    calls = []
    if fragment is not None:
        calls.append([str(fragment.relative_to(target).as_posix())])
    for n, (event, matcher) in enumerate(groups):
        frag = scratch / f"old-{n}.fragment.json"
        frag.write_text(json.dumps({**OLD_PACK, "event": event, "matcher": matcher,
                                    "marker": OLD_MARKER, "hook_path": old_path}) + "\n", encoding="utf-8")
        calls.append([str(frag), "--unwire"])
    for extra in calls:
        argv = STEPS.build_merge_argv(merger, settings, settings != target / SETTINGS)
        p = subprocess.run([*argv, "--fragment", *extra],
                           cwd=str(target), env=build_env(), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace")
        if p.returncode != 0:
            tail = " / ".join((p.stderr or p.stdout).strip().splitlines()[-3:]) or f"exit {p.returncode}"
            raise Refusal(f"{merger.relative_to(target).as_posix()} --fragment {' '.join(extra)} exited "
                          f"{p.returncode}: {tail}")


def read_policy_kit(target: pathlib.Path, prefix: str) -> pathlib.Path | None:
    """The policy kit's directory in `target` under `prefix`, None where none is: the kit that arms rule 7."""
    try:
        kit = STEPS.resolve_kit_dir(POLICY_HOME, POLICY_ANCHOR, target / prefix)
    except LookupError:
        return None
    return kit if target in kit.parents else None


def check_rule_home(target: pathlib.Path, prefix: str) -> str | None:
    """None where the move keeps every rule the retired hook ran, else why it would drop one (TOOL-dBoundRoles-43
    S41): a target installing the policy kit, which arms rule 7, the agent limit, and no roles kit, rule 7's
    home after the move, would lose the rule, so the line names that home and its install command."""
    if read_policy_kit(target, prefix) is None or read_fragment(target, prefix) is not None:
        return None
    install = GOVKIT / "govkit.py"
    return (f"the target installs the {POLICY_HOME} kit, which arms rule 7, the agent limit, and no {ROLES_HOME} kit, "
            f"rule 7's home once the retired hook goes, so the move would drop the rule; remedy: install the "
            f"{ROLES_HOME} kit, `python {install.as_posix()} apply --target {target.as_posix()} --kits {ROLES_HOME}`, "
            f"then re-run the step")


def cmd_up(target: pathlib.Path, prefix: str) -> int:
    if not read_wired(target, OLD_MARKER):
        print(f"{SAY}: up · no command in {SETTINGS} or {PACKS} names {OLD_MARKER}, so there is nothing to move")
        return 0
    why = check_rule_home(target, prefix)
    if why:
        raise Refusal(f"{SETTINGS}: left as it is, the retired hook still wired: {why}")
    merger = read_merger(target, prefix)
    fragment = read_fragment(target, prefix)
    old_path = read_receipt_path(target, OLD_MARKER) or OLD_MARKER
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="spawn-guard-pack-"))
    try:
        def derive_after(before):
            (scratch / SETTINGS).parent.mkdir()
            for rel in (SETTINGS, PACKS):
                data = read_file(target / rel) if before is None else before.get(rel)
                if data is not None:
                    (scratch / rel).write_bytes(data)
            run_merges(target, merger, scratch / SETTINGS, fragment, read_wired(scratch, OLD_MARKER), scratch, old_path)
            return {rel: read_file(scratch / rel) for rel in (SETTINGS, PACKS)}

        after = STEPS.write_before_image(target, STEP_ID, derive_after)
        run_merges(target, merger, target / SETTINGS, fragment, read_wired(target, OLD_MARKER), scratch, old_path)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    for rel in (SETTINGS, PACKS):
        if read_file(target / rel) != after[rel]:
            raise Refusal(f"{rel}: the merges wrote other bytes than the before-image records; remedy: run the "
                          f"step's down, which restores the file or names why it cannot")
    print(f"{SAY}: up · {SETTINGS} and {PACKS} " + (
        f"wire {NEW_MARKER} from {fragment.relative_to(target).as_posix()} and " if fragment is not None
        else "hold no roles kit's pack to wire, and ") + f"no longer wire {OLD_MARKER}")
    return 0


def cmd_down(target: pathlib.Path, prefix: str) -> int:
    restored = STEPS.write_from_before_image(target, STEP_ID)
    print(f"{SAY}: down · restored {', '.join(restored) or 'nothing: no before-image, no up applied'}")
    return 0


def cmd_witness(target: pathlib.Path, prefix: str) -> int:
    if read_wired(target, OLD_MARKER):
        why = check_rule_home(target, prefix)
        print(f"{SAY}: witness · {SETTINGS} or {PACKS} still wires {OLD_MARKER}: not applied" + (f" — {why}" if why else ""))
        return 1
    if read_fragment(target, prefix) is not None and (EVENT, MATCHER) not in read_wired(target, NEW_MARKER):
        print(f"{SAY}: witness · the roles kit is installed and no {EVENT} {MATCHER} group of {SETTINGS} or row of "
              f"{PACKS} carries a {NEW_MARKER} command: not applied")
        return 1
    print(f"{SAY}: witness · no command of {SETTINGS} or {PACKS} names {OLD_MARKER}, and the pack is wired wherever "
          f"the roles kit is: applied")
    return 0


def main(argv: list[str]) -> int:
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 3 or argv[0] not in verbs:
        sys.stderr.write("usage: python spawn_guard_pack.py up|down|witness <target> <prefix>\n")
        return 2
    prefix = argv[2]
    if prefix not in ("", ".") and STEPS.derive_contained_rel(prefix) is None:
        sys.stderr.write(f"{SAY}: '{prefix}' is not an install prefix inside the target\n")
        return 2
    try:
        return verbs[argv[0]](pathlib.Path(argv[1]).resolve(), prefix)
    except Refusal as e:
        sys.stderr.write(f"{SAY}: {argv[0]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
