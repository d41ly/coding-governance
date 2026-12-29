#!/usr/bin/env python3
"""codex_targets.py — the hooks an install wires for Codex, and which of them Codex has to be told to trust
(DEPL-dShippedRelease-27 S9).

Codex runs a hook only after its user has trusted it. So `govkit.py apply` prints one line per hook it wired, since none is
trusted yet, and `update` prints one per hook whose bytes it moved and leaves the step as one `codex-retrust` row of the
receipt's `orders`, with its order file. Both read bytes and start nothing of the target's, so an update that runs no target
code says it too.

    python codex_targets.py --fixture --case <case>    # one planted target; exit 0 held, 1 missed

The wired hooks are the dispatcher that `.codex/hooks.json` names and, where it does, the script of each row of the pack table
that dispatcher reads, `.claude/hook-packs.json`, the one table of every harness.

WHAT IT DOES NOT CHECK: what Codex trusts, whose store no capability row of the runtime kit's Codex table measures yet; whether
Codex runs a hook by the command written here, which is `UNVERIFIED` as that table is; and a hook script no receipt row names, whose
bytes the receipt does not hold, so only its first wiring is seen.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib
import io
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
#: The harness, the file its adapter table names for `settings`, the pack table, and the program that asks its user to trust a hook.
CODEX, HOOKS_FILE, PACK_TABLE, TRUST_COMMAND = "codex", ".codex/hooks.json", ".claude/hook-packs.json", "codex"
#: That program as an order's row holds it, split. `attend` runs it, and no row that holds another.
TRUST_ARGV = shlex.split(TRUST_COMMAND)
#: The dispatcher's script, which reads the pack table, and what stands for the target's root in a wired command.
DISPATCHER, ROOT_VAR = "dispatch.js", "${CLAUDE_PROJECT_DIR}/"
#: The kind of an `orders` row of the receipt, that of its order file, and the folder of those files.
ROW_KIND, ORDER_KIND, OUTBOX = "codex-retrust", "attended-codex-retrust", ".governance/outbox"


def read_hook_commands(path) -> list[str]:
    """Every `command` under the `hooks` or `events` of the JSON file `path`, [] where there is none. A file that does not parse is said on
    a line of its own and holds none: the merge refused it already, and a crash here would stop an install halfway."""
    if not path.is_file():
        return []
    found = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"codex — trust step · not read · {path.as_posix()} does not parse: {exc}")
        return []

    def scan_commands(node):
        """Each `command` text at or under `node`, onto `found`."""
        if isinstance(node, dict):
            found.extend([node["command"]] if isinstance(node.get("command"), str) else [])
        for sub in node.values() if isinstance(node, dict) else node if isinstance(node, list) else ():
            scan_commands(sub)
    scan_commands([data.get("hooks"), data.get("events")] if isinstance(data, dict) else [])
    return found


def resolve_hook_file(command, target) -> str | None:
    """The file of `target` that a wired `command` runs, as a path from its root: the first word that names one."""
    for quoted, bare in re.findall(r'"([^"]*)"|(\S+)', command):
        word = (quoted or bare).removeprefix(ROOT_VAR)
        if word and not os.path.isabs(word) and ".." not in word.split("/") and (target / word).is_file():
            return word
    return None


def derive_codex_hooks(target) -> list[str]:
    """The hook files Codex is wired to in `target`, each a path from its root, sorted and once."""
    target = pathlib.Path(target)
    entries = read_hook_commands(target / HOOKS_FILE)
    packs = read_hook_commands(target / PACK_TABLE) if any(DISPATCHER in c for c in entries) else []
    return sorted({hook for hook in (resolve_hook_file(c, target) for c in entries + packs) if hook})


def read_hook_hashes(target, receipt) -> dict:
    """`{hook file: the sha256 its receipt row holds, None where no row names it}` of each hook Codex is wired to."""
    rows = {str(f.get("path")): f.get("sha256") for f in receipt.get("files") or []}
    return {hook: rows.get(hook) for hook in derive_codex_hooks(target)}


def derive_retrust(before, after) -> list[str]:
    """The hooks of `after` that Codex has to be told to trust again, both `read_hook_hashes`' answers: each whose hash moved, and each
    that was not wired before."""
    return [hook for hook in sorted(after) if hook not in before or before[hook] != after[hook]]


def print_trust_steps(hooks) -> None:
    """One line per hook of `hooks`: how many there are, the command that asks for the trust, and the hook."""
    for hook in hooks:
        print(f"codex — trust step · {len(hooks)} hook(s) · {TRUST_COMMAND} · {hook}")


def render_retrust_reason(hooks) -> str:
    """Why the order that a moved hook leaves waits for the owner: which hooks, what they do there, and why the file stays."""
    return (f"Codex has to be told to trust {len(hooks)} hook(s) again. This update changed them, and Codex runs no changed hook until you "
            "trust it. Until then these do nothing under Codex:\n\n" + "".join(f"- `{hook}`\n" for hook in hooks) +
            "\nRun the command below in this repository. It lists the hooks that need a review. Read them, then trust them there.\n\n"
            "Keep this file: the install receipt names it, and `govkit check` looks for it.")


def derive_row_id(hooks) -> str:
    """The id of the one row that these `hooks` leave, which their names alone decide."""
    return f"{ROW_KIND}/{hashlib.sha256(chr(10).join(hooks).encode('utf-8')).hexdigest()[:12]}"


def write_retrust_order(target, hooks, receipt) -> dict:
    """The one `open` row that these `hooks` leave in the `orders` of `receipt`, and its order file in `target`, of the one shape every
    order has (DEPL-dShippedRelease-75) -> that row. A row for the same hooks gives way to it, so a second move of them leaves one
    step and not two, open again. The caller writes the receipt, and nothing is started."""
    import govkit  # noqa: PLC0415  the engine beside this file, which has loaded this module
    target, key = pathlib.Path(target), derive_row_id(hooks)
    path = govkit.write_row_order(target / OUTBOX, ORDER_KIND, key, govkit.render_attended_order(ROW_KIND, TRUST_ARGV, render_retrust_reason(hooks)))
    made = {"kind": ROW_KIND, "id": key, "path": path.relative_to(target).as_posix(), "argv": list(TRUST_ARGV), "hooks": hooks, "state": "open"}
    receipt["orders"] = [row for row in receipt.get("orders") or [] if row.get("id") != key] + [made]
    return made


# ------------------------------------------------------------------------------------------------ the fixture
#: The planted kit: a hook and its fragment, wired on one event. And what a stand-in for the target's own merge leaves when it runs.
FX_HOOK = "// a planted hook, version %d\nprocess.exit(0);\n"
FX_KIT = ('id = "%s"\nhome = "%s"\n%sversion_from = { none = "fixture" }\n\n[check]\nnone = "fixture"\n\n'
          '[[files]]\ninclude = %s\nrole = "engine"\n\n[adopt]\nargv = []\nmutates_index = false\n')
FX_RAN = "import pathlib, sys\npathlib.Path('merge-ran').write_text('ran')\nsys.exit(0)\n"


def build_fixture_gov(top, gk, ft):
    """`(its root, its prefix)`: a gov under `top` holding this deployer, the policy kit and the runtime kit's adapters whole, the
    merge, and one kit with a planted hook."""
    prefix, g = HERE.parent.name, top / "gov"
    ft.build_scratch_gov(g)
    tools = g / prefix
    (tools / HERE.name).mkdir(parents=True)
    for name in ("govkit.py", "upgrade_steps.py", "adopters.toml", pathlib.Path(__file__).name):
        shutil.copy2(HERE / name, tools / HERE.name / name)
    policy, runtime = (gk.resolve_kit_dir(home, anchor, HERE) for home, anchor in (("policy", "policy.py"), ("runtime", "harness.py")))
    skip = shutil.ignore_patterns("__pycache__", "*.test.sh", "selftest.py")
    shutil.copytree(policy, tools / policy.name, ignore=skip)
    shutil.copytree(runtime, tools / runtime.name, ignore=skip)
    kits = {"settings-merge": ("merge", 'requires = ["runtime"]\n', '["settings-merge.py"]'),
            "runtime": (runtime.name, "", '["%s"]' % DISPATCHER), "demo": ("demo", "", '["**"]')}
    for kit, (home, more, include) in kits.items():
        (tools / home).mkdir(exist_ok=True)
        (tools / home / "kit.toml").write_text(FX_KIT % (kit, home, more, include), encoding="utf-8", newline="\n")
    shutil.copy2(HERE.parent / "settings-merge.py", tools / "merge/settings-merge.py")
    (tools / "demo/demo.js").write_text(FX_HOOK % 1, encoding="utf-8", newline="\n")
    (tools / "demo/demo.fragment.json").write_text(json.dumps({
        "name": "demo", "event": "PreToolUse", "matcher": "Bash", "hook_path": "{here}/demo.js", "marker": "demo.js",
        "purpose": "a planted hook that admits every call", "owner": "demo", "class": "record", "failure": "open", "budget-ms": 5000,
        "key": "none"}, indent=2) + "\n", encoding="utf-8", newline="\n")
    (tools / HERE.name / "registry.toml").write_text(
        '[surface]\nglobs = ["{prefix}/*"]\n\n[selection]\ndefault = ["runtime", "settings-merge", "demo"]\n\n' + "".join(
            '[[entry]]\nid = "%s"\ndescriptor = "{prefix}/%s/kit.toml"\n\n' % (kit, home) for kit, (home, _m, _i) in kits.items()),
        encoding="utf-8", newline="\n")
    ft.run_git(g, "add", "-A")
    ft.run_git(g, "commit", "-qm", "A")
    return g, prefix


def read_wired(target, path) -> str:
    """What `target` holds at `path`, "" where nothing."""
    return (target / path).read_text(encoding="utf-8") if (target / path).is_file() else ""


def run_fixture(case) -> int:
    """The case over a scratch gov and a scratch target of its own, each check printed -> 0 where every one held, else 1."""
    sys.path.insert(0, str(HERE))
    import fixture_target as ft
    import govkit as gk
    missed = []

    def check(label, held, got):
        """One check of the case, printed; a miss reds the case."""
        missed.extend([] if held else [label])
        print("codex-targets: %s · %s · %s · %s" % (case, "ok" if held else "MISSED", label, str(got)[-600:]), flush=True)
    with ft.build_scratch_dir("ct-") as made:
        top = pathlib.Path(made).resolve()
        g, prefix = build_fixture_gov(top, gk, ft)

        def run_verb(verb, target, *args, **put):
            """`(exit, output)` of the scratch gov's deployer over `target`, `put` set in its environment."""
            env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV"))}
            p = subprocess.run([sys.executable, str(g / prefix / HERE.name / "govkit.py"), verb, "--target", str(target), *args],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                               env={**env, "GOVKIT_NO_REMOTE_PROBE": "1", "GOVKIT_INSTALL_FROM": "any-commit", **put})
            return p.returncode, p.stdout + p.stderr

        def build_target(name, harnesses, files=()):
            """A scratch target under `name` whose committed policy names `harnesses`, holding `files` too."""
            deploy = 'gov_source = "local"\nprefix = "%s"\nkits = ["runtime", "settings-merge", "demo"]\n' % prefix
            return ft.build_target(top, deploy, name, {".governance/policy.toml": "[runtime]\nharnesses = %s\n" % json.dumps(harnesses),
                                                       **dict(files)})

        def read_steps(said):
            """The trust steps among the lines `said`."""
            return [ln for ln in said.splitlines() if ln.startswith("codex — trust step")]
        hook, dispatcher = "%s/demo/demo.js" % prefix, "%s/runtime/%s" % (prefix, DISPATCHER)
        if case == "install":
            own = json.dumps({"hooks": {"Stop": [{"matcher": "*", "hooks": [{"type": "command", "command": "echo mine"}]}]}, "kept": 1})
            for names in ([CODEX], ["claude-code"], ["claude-code", CODEX]):
                files = {path: own for path in (HOOKS_FILE, ".claude/settings.json") if len(names) > 1}
                t = build_target("-".join(names), names, files)
                rc, said = run_verb("apply", t)
                got = {path: DISPATCHER in read_wired(t, path) for path in (HOOKS_FILE, ".claude/settings.json")}
                want = {HOOKS_FILE: CODEX in names, ".claude/settings.json": "claude-code" in names}
                check("AC10: %s wires %s and no other settings file" % (names, [p for p in want if want[p]]), rc == 0 and got == want and
                      '"demo"' in read_wired(t, PACK_TABLE) and all(want[p] or not (t / p).exists() for p in want), (rc, got, said))
                check("%s prints a trust step for Codex alone" % names, bool(read_steps(said)) == (CODEX in names), read_steps(said))
                rows = json.loads(read_wired(t, ".governance/install.json"))["files"]
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    gk.remove_wired_fragments(t, rows, ["%s/demo/demo.fragment.json" % prefix], "update")
                texts = [read_wired(t, path) for path in (HOOKS_FILE, ".claude/settings.json", PACK_TABLE)]
                check("AC10: a rollback of the kit under %s leaves no file naming it" % names, "demo" not in "".join(texts) and
                      "could NOT" not in out.getvalue() and '"PreToolUse"' not in texts[0] + texts[1], (texts, out.getvalue()))
                check("and what the owner wrote in either file stands", all("echo mine" in text and '"kept": 1' in text for text in texts[:2])
                      if files else True, texts[:2])
        else:
            t = build_target("target", [CODEX])
            rc, said = run_verb("apply", t)
            check("AC11: apply prints one trust step per wired hook, each named", rc == 0 and read_steps(said) == [
                "codex — trust step · 2 hook(s) · codex · %s" % name for name in sorted((hook, dispatcher))], (rc, said[-900:]))
        if case in ("trust-unchanged", "trust-changed", "trust-offer"):
            ft.run_git(t, "add", "-A")
            ft.run_git(t, "commit", "-qm", "the install")
            quiet = {}
            if case == "trust-offer":
                merge = next(t.rglob("settings-merge.py"))
                merge.write_text(FX_RAN, encoding="utf-8", newline="\n")
                ft.run_git(t, "commit", "-qam", "a merge that says it ran")
                (top / "alone" / gk.upgrade_steps.STEP_HOOKS_DIR).mkdir(parents=True)
                quiet = gk.upgrade_steps.build_step_env(top / "alone", t)
            moved = g / hook if case != "trust-unchanged" else g / prefix / "demo/notes.txt"
            moved.write_text(FX_HOOK % 2, encoding="utf-8", newline="\n")
            ft.run_git(g, "add", "-A")
            ft.run_git(g, "commit", "-qm", "B")
            rc, said = run_verb("update", t, "--write", *(["--offer"] if quiet else []), **quiet)
            orders = [o for o in json.loads(read_wired(t, ".governance/install.json")).get("orders") or [] if o.get("kind") == ROW_KIND]
            landed = (t / moved.relative_to(g)).is_file() and read_wired(t, moved.relative_to(g)) == FX_HOOK % 2
            if case == "trust-unchanged":
                check("AC11: an update that moves no hook prints no step and leaves no row", rc == 0 and landed and not read_steps(said) and
                      not orders, (rc, orders, said[-900:]))
            else:
                check("AC12: an update that moves a hook names it and leaves one step", rc == 0 and landed and read_steps(said) == [
                    "codex — trust step · 1 hook(s) · codex · " + hook] and [o["hooks"] for o in orders] == [[hook]], (rc, orders, said[-900:]))
                key = derive_row_id([hook])
                at = f"{OUTBOX}/{gk.render_row_order_key(ORDER_KIND, key)}.md"
                check("the row holds the shape its readers need", orders == [{"kind": ROW_KIND, "id": key, "path": at, "argv": ["codex"], "hooks": [hook],
                                                                              "state": "open"}], orders)
                text = read_wired(t, at)
                check("its order is the one shape, and says which hook, the command and why the file stays", text == gk.render_attended_order(
                    ROW_KIND, ["codex"], render_retrust_reason([hook])) and all(part in text for part in (f"\n- `{hook}`\n", "\n\n    codex\n", "Keep this file: ")), text)
                # The adopter's own grader, over the whole tree, in this process: its program runs its own arms before it reads one.
                sys.path.append(str(gk.resolve_kit_dir("run-gates", "check-receipt.py", HERE)))
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    importlib.import_module("check-receipt").check_tree(t)
                check("the adopter's own bar counts it open", f"order open: {at} · {ROW_KIND} {key}\n" in out.getvalue() and
                      "MALFORMED" not in out.getvalue(), out.getvalue())
            if case == "trust-offer":
                check("AC12: and the target's own merge, planted to leave a file where it runs, did not", FX_RAN == merge.read_text(
                    encoding="utf-8") and not (t / "merge-ran").exists(), said[-300:])
                with mock.patch.object(subprocess, "Popen", side_effect=AssertionError("a process was started")):
                    receipt = json.loads(read_wired(t, ".governance/install.json"))
                    again = derive_retrust({}, read_hook_hashes(t, receipt))
                check("AC12: the check itself starts no process", again == sorted((hook, dispatcher)), again)
            if case == "trust-changed":
                rc, said = run_verb("check", t)
                check("govkit check passes over it", rc == 0, (rc, said[-900:]))
                receipt = {"orders": [dict(o) for o in orders]}
                receipt["orders"][0]["state"] = "applied"
                write_retrust_order(t, [hook], receipt)
                check("a second move of the same hook leaves one row, open again", receipt["orders"] == orders, receipt)
                (t / at).unlink(missing_ok=True)
                rc, said = run_verb("check", t)
                check("with the order's file gone govkit check fails and names it", rc == 1 and
                      f"the receipt records order '{at}' and it is not on disk" in said, (rc, said[-900:]))
                (t / HOOKS_FILE).write_text("{", encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    none = derive_codex_hooks(t)
                check("a settings file that does not parse is said, and stops nothing", none == [] and "· not read · " in out.getvalue(),
                      out.getvalue())
    print("codex-targets: %s · %s" % (case, "MISSED · %d check(s)" % len(missed) if missed else "held"))
    return 1 if missed else 0


CASES = ("install", "trust-install", "trust-unchanged", "trust-changed", "trust-offer")


def main(argv) -> int:
    """The command line: one case of the fixture -> the exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="codex_targets.py", description="The hooks an install wires for Codex, and the trust they need.")
    ap.add_argument("--fixture", action="store_true", required=True)
    ap.add_argument("--case", choices=CASES, required=True)
    return run_fixture(ap.parse_args(argv).case)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
