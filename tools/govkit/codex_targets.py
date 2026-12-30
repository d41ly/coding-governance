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
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import upgrade_steps  # noqa: E402  the step module beside this file, which holds the kinds of a row that waits for the owner
#: The harness, the file its adapter table names for `settings`, the pack table, and the program that asks its user to trust a hook.
CODEX, HOOKS_FILE, PACK_TABLE, TRUST_COMMAND = "codex", ".codex/hooks.json", ".claude/hook-packs.json", "codex"
#: That program as an order's row holds it, split. `attend` runs it, and no row that holds another.
TRUST_ARGV = shlex.split(TRUST_COMMAND)
#: The dispatcher's script, which reads the pack table, and what stands for the target's root in a wired command.
DISPATCHER, ROOT_VAR = "dispatch.js", "${CLAUDE_PROJECT_DIR}/"
#: The kind of an `orders` row of the receipt, that of its order file, and the folder of those files.
ROW_KIND, ORDER_KIND, OUTBOX = upgrade_steps.TRUST_ROW, "attended-codex-retrust", ".governance/outbox"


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


def write_early_order(target, before, receipt) -> dict | None:
    """The trust order of the hooks whose bytes an update's writes moved, `before` being `read_hook_hashes`' answer ahead of them, for a
    caller about to save `receipt` with the new hashes: a run that dies after that save leaves an order, and not hashes over which the next
    run sees no hook move. None where none moved, else what `write_final_order` needs to take it back: the row, the row of the same hooks
    it replaced, and what its file held."""
    hooks = derive_retrust(before, read_hook_hashes(target, receipt))
    if not hooks:
        return None
    was = next((row for row in receipt.get("orders") or [] if isinstance(row, dict) and row.get("id") == derive_row_id(hooks)), None)
    path = pathlib.Path(target) / str((was or {}).get("path"))
    held = path.read_bytes() if was and path.is_file() else None
    return {"row": write_retrust_order(target, hooks, receipt), "was": was, "held": held}


def write_final_order(target, before, receipt, early) -> list[str]:
    """The trust order of an update that ends, over all that moved since `before` -> its hooks, none where none moved. A run that wired
    another hook, or rolled one back, ends over another set than `early` holds, so that row and its file go and what they replaced stands
    again: an order left there would ask for the trust of a hook that is as it was. The row is found by its id, since the walk between the
    two read the receipt again."""
    hooks = derive_retrust(before, read_hook_hashes(target, receipt))
    if early and early["row"]["hooks"] != hooks:
        path = pathlib.Path(target) / early["row"]["path"]
        receipt["orders"] = [row for row in receipt["orders"] if row.get("id") != early["row"]["id"]] + ([early["was"]] if early["was"] else [])
        if early["held"] is None:
            path.unlink(missing_ok=True)
        else:
            path.write_bytes(early["held"])
    if hooks:
        write_retrust_order(target, hooks, receipt)
    return hooks


# ------------------------------------------------------------------------------------------------ the fixture
#: The planted kit: a hook and its fragment, wired on one event. And what a stand-in for the target's own merge leaves when it runs.
FX_HOOK = "// a planted hook, version %d\nprocess.exit(0);\n"
FX_KIT = ('id = "%s"\nhome = "%s"\n%sversion_from = { none = "fixture" }\n\n[check]\nnone = "fixture"\n\n'
          '[[files]]\ninclude = %s\nrole = "engine"\n\n[adopt]\nargv = []\nmutates_index = false\n')
#: The engine in a process that dies as the first upgrade step would start, past the save of the rows its writes moved.
FX_DIES = """import os, sys
sys.path.insert(0, %r)
import govkit
govkit.upgrade_steps.run_step_walk = lambda *a, **k: os._exit(9)
sys.exit(govkit.main(sys.argv[1:]))
"""
#: A check of the planted kit's own, which its second hook fails.
FX_CHECK = """import pathlib, sys
sys.exit("version 2" in pathlib.Path(__file__).with_name("demo.js").read_text(encoding="utf-8"))
"""
FX_RAN = "import pathlib, sys\npathlib.Path('merge-ran').write_text('ran')\nsys.exit(0)\n"


def build_fixture_gov(top, gk, ft):
    """`(its root, its prefix)`: a gov under `top` holding this deployer, the policy kit and the runtime kit's adapters whole, the
    merge, and one kit with a planted hook."""
    prefix, g = HERE.parent.name, top / "gov"
    ft.build_scratch_gov(g)
    tools = g / prefix
    (tools / HERE.name).mkdir(parents=True)
    for source in (*sorted(HERE.glob("*.py")), HERE / "adopters.toml"):   # whole, since an install closes through the siblings
        if source.name not in ("selftest.py", "matrix.py"):
            shutil.copy2(source, tools / HERE.name / source.name)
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


def write_fixture_kit(tools, files, check=None) -> None:
    """`files` into the planted kit of the gov at `tools`, and `check`, where given, as the argv its descriptor grades it by."""
    for name, text in files.items():
        (tools / "demo" / name).write_text(text, encoding="utf-8", newline="\n")
    if check:
        text = (FX_KIT % ("demo", "demo", "", '["**"]')).replace('[check]\nnone = "fixture"', "[check]\nargv = %s" % json.dumps(check))
        (tools / "demo/kit.toml").write_text(text, encoding="utf-8", newline="\n")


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
        elif case in RUN_CASES:
            RUN_CASES[case](top, g, prefix, run_verb, build_target, check)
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


def read_trust_rows(target) -> list:
    """The trust rows of the receipt of `target`, in its order."""
    return [row for row in json.loads(read_wired(target, ".governance/install.json")).get("orders") or [] if row.get("kind") == ROW_KIND]


def read_trust_files(target) -> list:
    """The trust orders on disk in `target`, each a path from its root."""
    return sorted(path.relative_to(target).as_posix() for path in (target / OUTBOX).glob(f"update-{ORDER_KIND}-*.md"))


def write_fixture_commit(repo, message) -> None:
    """The whole tree of `repo` committed under `message`."""
    import fixture_target as ft  # noqa: PLC0415  beside this file, as `run_fixture` loads it
    ft.run_git(repo, "add", "-A")
    ft.run_git(repo, "commit", "-qm", message)


def check_died(_top, g, prefix, run_verb, build_target, check):
    """The closing review's M3: an update killed past the save of the rows its writes moved has left its trust order too, and the run after it,
    over which no hook moves any more, keeps that step for the owner."""
    hook, t = "%s/demo/demo.js" % prefix, build_target("died", [CODEX])
    check("the install", run_verb("apply", t)[0] == 0, "")
    write_fixture_commit(t, "the install")
    write_fixture_kit(g / prefix, {"demo.js": FX_HOOK % 2})
    write_fixture_commit(g, "B")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV"))} | {"GOVKIT_NO_REMOTE_PROBE": "1", "GOVKIT_INSTALL_FROM": "any-commit"}
    p = subprocess.run([sys.executable, "-c", FX_DIES % str(g / prefix / HERE.name), "update", "--target", str(t), "--write"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, env=env)
    rows, receipt = read_trust_rows(t), json.loads(read_wired(t, ".governance/install.json"))
    check("LIVENESS: it died with the new hash saved", p.returncode == 9 and next(f["sha256"] for f in receipt["files"] if f["path"] == hook) ==
          hashlib.sha256((FX_HOOK % 2).encode()).hexdigest(), (p.returncode, p.stdout[-600:] + p.stderr[-600:]))
    check("the order for the hook went with it", [(row["hooks"], row["state"]) for row in rows] == [([hook], "open")] and
          read_trust_files(t) == [row["path"] for row in rows], (rows, read_trust_files(t)))
    for lock in (t / OUTBOX).glob(".update.lock*"):   # by hand, as its own refusal says: no census in this gov proves the holder gone
        lock.unlink()
    write_fixture_commit(t, "what the dead run left")
    rc, said = run_verb("update", t, "--write")
    check("the next run ends clean and the step still waits", rc == 0 and [(row["hooks"], row["state"]) for row in read_trust_rows(t)] == [([hook], "open")]
          and said.splitlines()[-1].startswith("govkit update — outcome: attended"), (rc, read_trust_rows(t), said[-900:]))


def check_rolled_back(_top, g, prefix, run_verb, build_target, check):
    """A hook that moved and went back with its kit leaves no order, though one was written ahead of the steps; and where that one had taken the
    place of an older row of the same hook, the older row stands again as it was."""
    hook = "%s/demo/demo.js" % prefix
    write_fixture_kit(g / prefix, {"check.py": FX_CHECK}, ["python", "{kit}/check.py"])
    write_fixture_commit(g, "a check of its own")
    targets, older = {name: build_target(name, [CODEX]) for name in ("fresh", "older")}, {}
    for name, t in targets.items():
        check(f"the install of {name}", run_verb("apply", t)[0] == 0, "")
        if name == "older":
            receipt = json.loads(read_wired(t, ".governance/install.json"))
            row = write_retrust_order(t, [hook], receipt)
            older = {"kind": ROW_KIND, "id": row["id"], "path": row["path"], "command": TRUST_COMMAND, "hooks": [hook], "state": "open"}
            receipt["orders"] = [*receipt["orders"][:-1], older]
            (t / row["path"]).write_text("an older order\n", encoding="utf-8", newline="\n")
            (t / ".governance/install.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
        write_fixture_commit(t, "the install")
    write_fixture_kit(g / prefix, {"demo.js": FX_HOOK % 2})
    write_fixture_commit(g, "B")
    for name, t in targets.items():
        rc, said = run_verb("update", t, "--write")
        want = [older] if name == "older" else []
        check(f"LIVENESS: the kit of {name} went back", rc == 1 and "ROLLED BACK" in said and read_wired(t, hook) == FX_HOOK % 1, (rc, said[-900:]))
        check(f"{name}: no trust step is said, and the receipt holds " + ("the older row as it stood" if want else "no trust row"),
              "codex — trust step" not in said and read_trust_rows(t) == want, (read_trust_rows(t), said[-600:]))
        check(f"{name}: and the outbox agrees", [read_wired(t, path) for path in read_trust_files(t)] == ["an older order\n"] * len(want), read_trust_files(t))


def check_wired_late(_top, g, prefix, run_verb, build_target, check):
    """A hook that the update wires past the early order ends in the one row with the hook that moved, and the early one is gone."""
    t = build_target("late", [CODEX])
    check("the install", run_verb("apply", t)[0] == 0, "")
    write_fixture_commit(t, "the install")
    fragment = json.loads((g / prefix / "demo/demo.fragment.json").read_text(encoding="utf-8"))
    late = {**fragment, "name": "late", "hook_path": "{here}/late.js", "marker": "late.js"}
    write_fixture_kit(g / prefix, {"demo.js": FX_HOOK % 2, "late.js": FX_HOOK % 1, "late.fragment.json": json.dumps(late, indent=2) + "\n"})
    write_fixture_commit(g, "B")
    rc, said = run_verb("update", t, "--write")
    want = ["%s/demo/%s.js" % (prefix, name) for name in ("demo", "late")]
    check("one row holds both hooks, and one file", rc == 0 and [row["hooks"] for row in read_trust_rows(t)] == [want] and
          read_trust_files(t) == [row["path"] for row in read_trust_rows(t)], (rc, read_trust_rows(t), read_trust_files(t), said[-900:]))


def check_unwired(top, g, prefix, run_verb, build_target, check):
    """The closing review's H6: a hook that a run could not wire reaches the end of the run, for the first harness and for a later one, under
    each verb. `apply` and `update` exit 1 with a finding for each, `install` leaves each on its order and closes on `attended`; the settings
    file that did not parse keeps its bytes, and a harness whose file does is wired."""
    fragment, claude, torn = "%s/demo/demo.fragment.json" % prefix, ".claude/settings.json", "{"
    both = ["claude-code", CODEX]
    sets = {"codex-alone": ([CODEX], CODEX), "codex-later": (both, CODEX), "claude-first": (both, "claude-code")}
    held = {name: build_target(f"update-{name}", names) for name, (names, _broken) in sets.items()}
    for name, t in held.items():
        check(f"the install of {name}", run_verb("apply", t)[0] == 0, "")
    moved = json.loads((g / fragment).read_text(encoding="utf-8")) | {"budget-ms": 6000}
    write_fixture_kit(g / prefix, {"demo.fragment.json": json.dumps(moved, indent=2) + "\n"})
    write_fixture_commit(g, "B")
    for name, (names, broken) in sets.items():
        path, first = HOOKS_FILE if broken == CODEX else claude, names[0] == broken
        for verb in ("apply", "install", "update"):
            t = held[name] if verb == "update" else build_target(f"{verb}-{name}", names)
            (t / path).parent.mkdir(exist_ok=True)
            (t / path).write_text(torn, encoding="utf-8", newline="\n")
            write_fixture_commit(t, "a settings file that does not parse")
            rc, said = run_verb(verb, t, *(["--write"] if verb == "update" else []))
            line = f"hooks: {fragment} REFUSED by settings-merge (exit 2)" if first else f"hooks: {path} REFUSED for {CODEX} by settings-merge (exit 2)"
            check(f"{name}, {verb}: the refusal is said and the file keeps its bytes", line in said and read_wired(t, path) == torn, (rc, said[-1500:]))
            order = "".join(at.read_text(encoding="utf-8") for at in (t / OUTBOX).glob("update-attended-install-*.md"))
            opening = "- `" if verb == "install" else "govkit: the hook "
            told = [ln for ln in (order if verb == "install" else said).splitlines() if ln.startswith(opening) and fragment in ln and path in ln]
            lost = names if first else [broken]
            check(f"{name}, {verb}: it reaches the end of the run, for {' and '.join(lost)}", len(told) == len(lost) and
                  all(f"for {harness}" in ln for harness, ln in zip(lost, told)), (told, order, said[-900:]))
            last = said.splitlines()[-1]
            check(f"{name}, {verb}: which reads no clean word", rc == 0 and last.startswith("govkit install — outcome: attended") if verb == "install" else
                  rc == 1 and "outcome: applied" not in said, (rc, last))
            if not first:
                check(f"{name}, {verb}: the first harness is wired", DISPATCHER in read_wired(t, claude) and '"demo"' in read_wired(t, PACK_TABLE), read_wired(t, claude)[:300])
    check_unwired_exits(top, prefix, held["codex-later"], fragment, run_verb, check)


def check_unwired_exits(top, prefix, t, fragment, run_verb, check):
    """In process over the target `t`, the two ways out that ask no merger: no settings file, and none to ask. And a target that took no
    settings-merge kit, whose fragments land unwired by its own choice: an `apply` of it ends as it always did, an `install` says so."""
    import fixture_target as ft  # noqa: PLC0415  beside this file, as `run_fixture` loads it
    import govkit as gk  # noqa: PLC0415
    row, both = {"path": fragment, "kit": "demo"}, ["claude-code", CODEX]
    held = gk.resolve_target_merger(json.loads(read_wired(t, ".governance/install.json"))["files"])
    merger, gone = ({"path": at, "kit": "settings-merge"} for at in (held, "gone/settings-merge.py"))
    for what, given, targets, why, want in (
            ("no settings file", [row, merger], ([], "no harness declares one"), "no harness declares one", [("each harness", False)]),
            ("a merger that is in the receipt and not in the tree", [row, gone], None, "names no settings-merge.py", [(harness, False) for harness in both]),
            ("no settings-merge kit", [row], None, "names no settings-merge.py", [(harness, True) for harness in both])):
        unwired, patch = [], mock.patch.object(gk, "derive_settings_targets", lambda _t, targets=targets: targets) if targets else contextlib.nullcontext()
        with contextlib.redirect_stdout(io.StringIO()) as out, patch:
            gk.run_fragment_merges(t, given, {fragment}, set(), "update", unwired)
        check(f"{what} is a row a harness, and one line", [(u.fragment, u.harness, u.chosen) for u in unwired] == [(fragment, *w) for w in want] and
              all(why in u.reason for u in unwired) and f"{fragment} landed UNWIRED" in out.getvalue(), (unwired, out.getvalue()))
    (t / "away.fragment.json").write_text(json.dumps(json.loads(read_wired(t, fragment)) | {"hook_path": "{here}/opt-in.js"}), encoding="utf-8")
    unwired = []
    with contextlib.redirect_stdout(io.StringIO()):
        gk.run_fragment_merges(t, [{"path": "away.fragment.json", "kit": "demo"}], {"away.fragment.json"}, set(), "update", unwired)
    check("a hook this target does not hold is no such row", unwired == [], unwired)
    for verb, last in (("apply", "govkit apply — [11/RECEIPT]"), ("install", "govkit install — outcome: attended")):
        t = ft.build_target(top, 'gov_source = "local"\nprefix = "%s"\nkits = ["runtime", "demo"]\n' % prefix, f"no-merger-{verb}")
        rc, said = run_verb(verb, t)
        check(f"a target that took no settings-merge kit: {verb} exits 0 and says it", rc == 0 and said.splitlines()[-1].startswith(last) and
              f"{fragment} landed UNWIRED" in said, (rc, said[-900:]))


#: The cases that build their own targets and drive every run of theirs.
RUN_CASES = {"trust-died": check_died, "trust-rolled-back": check_rolled_back, "trust-wired-late": check_wired_late, "unwired": check_unwired}
CASES = ("install", "trust-install", "trust-unchanged", "trust-changed", "trust-offer", *RUN_CASES)


def main(argv) -> int:
    """The command line: one case of the fixture -> the exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="codex_targets.py", description="The hooks an install wires for Codex, and the trust they need.")
    ap.add_argument("--fixture", action="store_true", required=True)
    ap.add_argument("--case", choices=CASES, required=True)
    return run_fixture(ap.parse_args(argv).case)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
