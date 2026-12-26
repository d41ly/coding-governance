# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
"""driver-probe.py: what stands between `run.py <slug>` and one act of work, one lock at a time (PLAY-aStandingOrder-1).

    python driver-probe.py <a scratch clone of gov>     the clone's capability table is edited; nothing is launched
Each round mints an act launch as the supervisor does (`act.build_act_launch`). A refusal is printed, the row it names is
set to `yes` in the clone, and the round repeats. When a launch is minted, its command line and the whole text the act
would be handed are printed. No process is started and no login is read here."""
import pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")
clone = pathlib.Path(sys.argv[1]).resolve()
kit = clone / "tools" / "runtime"
sys.path.insert(0, str(kit))
import act, launch  # noqa: E402
import os  # noqa: E402
os.chdir(clone)
table = kit / "harnesses" / "claude-code.toml"
slug, unit, item, role = "aProbe", "TOOL-aProbe-1", "item.build.unit-pass", "gov-builder"
text = f"Act on {item} of build {slug} for unit {unit}, as the role {role}."   # supervise.write_act_binding's sentence
assert text.split("{")[0][:7] in (kit / "supervise.py").read_text(encoding="utf-8")
for n in range(1, 8):
    try:
        argv, _env, backend, _act = act.build_act_launch(item, {"role": role, "fan": 1, "text": text, "key": "k", "task-sha": "0"},
                                                         "claude-code", dict(os.environ), repo=str(clone))
    except Exception as exc:  # noqa: BLE001 - the refusal is the reading
        said = " ".join(str(exc).split())
        print(f"round {n}: refused · {type(exc).__name__} · {said[:260]}")
        m = re.search(r"refused · ([a-z-]+) unmeasured", said)
        if not m:
            break
        body = table.read_text(encoding="utf-8")
        new = re.sub(r'(name = "%s"\nvalue = )"unmeasured"' % m[1], r'\1"yes"\nmeasured-on = "2026-12-26"\nbinary-version = "2.1.332"', body)
        if new == body:
            new = body + f'\n[[capability]]\nname = "{m[1]}"\nvalue = "yes"\nmeasured-on = "2026-12-26"\nbinary-version = "2.1.332"\n'
        table.write_text(new, encoding="utf-8", newline="\n")
        continue
    print(f"round {n}: minted · backend {backend}")
    print("  argv:", " ".join(a if len(a) < 160 else a[:157] + "..." for a in argv))
    print(f"  the act's whole task, {len(text)} characters: {text}")
    break
