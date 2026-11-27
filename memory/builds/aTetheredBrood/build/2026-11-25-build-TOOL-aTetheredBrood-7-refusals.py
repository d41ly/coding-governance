# **Serves:** journal TOOL-aTetheredBrood-7
# **Caused-by:** TOOL-aTetheredBrood-7
"""refusals.py — T7: what unit 4's predicate refuses over every local transcript command and every
tracked script, in counts per row and sub-shape (TOOL-aTetheredBrood-7 S10, AC11).

    python <this file>

EXIT 0 · 1 the predicate refused a command no sub-shape names, a row's total is over its textual bound,
or the planted file was not refused · 2 a dead probe: no transcript, or no refusal over them.

THE POPULATIONS ARE `counts.py`'s of the research record: every Bash and Monitor `command` of every
`~/.claude/projects/**/*.jsonl`, and every tracked `.sh`, `.py` and `.js` under `tools`, `skills` and
`.githooks` plus the hooks themselves. Each command goes to `leak-rows.js#checkLeak` and each script's
text to `scanLeaks`, the `--scan` predicate, in ONE node process over stdin. The answers are joined in
memory and no command text is printed or written: counts only.

THE BOUND. The research record's textual counts are upper bounds, since a regular expression counts
mentions. They are printed again over the same files, by `counts.py`'s own expressions read out of it
and never run, and each row's refused total is held at or under its bound: R1 under the process
substitutions, R2 under the following tails.

THE JUDGEMENT is mechanical, since no command may be read out: a refused Bash command that also holds
a `kill`, `pkill` or `taskkill` word is counted ORDINARY, ended by its own author, and every other one
LEAKING. ponytail: a text heuristic; a judge that reads each command needs a reader allowed to see them.
The hook refuses Bash alone, so Monitor commands are counted apart and refuse nothing at a session.
"""
import ast
import collections
import glob
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
COUNTS = pathlib.Path(__file__).with_name("2026-11-25-build-TOOL-aTetheredBrood-1-counts.py")
LEAK_ROWS = REPO / "tools" / "hooks" / "leak-rows.js"
ORDINARY = re.compile(r"\b(?:kill|pkill|taskkill)\b")
PLANT = "x=$(cat <(tail -f /dev/null))\ntail -f build.log | grep -m1 done\n"
ASK = ("const L=require(process.argv[1]);const a=JSON.parse(require('fs').readFileSync(0,'utf8'));"
       "process.stdout.write(JSON.stringify({cmds:a.cmds.map((c)=>{const h=L.checkLeak(c);"
       "return h&&{row:h.row,text:h.text}}),files:a.files.map((t)=>L.scanLeaks(t).map((h)=>({row:h.row,text:h.text})))}))")


def read_bounds():
    """`counts.py`'s expressions, read out of its source and never run: {name: compiled}."""
    tree = ast.parse(COUNTS.read_text(encoding="utf-8"))
    node = next(n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == "PATS")
    return {k: re.compile(v) for k, v in ast.literal_eval(node).items()}


def read_transcripts():
    """`[(tool, command)]` of every Bash and Monitor call, as `counts.py` reads them."""
    out, files = [], glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True)
    for path in files:
        try:
            fh = open(path, encoding="utf-8", errors="replace")
        except OSError:
            continue
        with fh:
            for line in fh:
                if '"tool_use"' not in line:
                    continue
                try:
                    blocks = (json.loads(line).get("message") or {}).get("content") or []
                except (ValueError, AttributeError):
                    continue
                for b in blocks if isinstance(blocks, list) else ():
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Bash", "Monitor"):
                        cmd = (b.get("input") or {}).get("command")
                        if isinstance(cmd, str):
                            out.append((b["name"], cmd))
    return len(files), out


def read_scripts():
    """`{path: text}` of the scripts `counts.py` reads."""
    names = subprocess.run(["git", "ls-files", "tools", "skills", ".githooks"], cwd=REPO, capture_output=True,
                           text=True, encoding="utf-8").stdout.split()
    return {n: (REPO / n).read_text(encoding="utf-8", errors="replace") for n in names
            if n.endswith((".sh", ".py", ".js")) or n.startswith(".githooks/")}


def derive_shape(hit):
    """The closed sub-shape of one refusal, or `other`."""
    if hit["row"] == "R2":
        return "R2 following tail, neither bound"
    if re.search(r"\btail\b", hit["text"]):
        return "R1 following tail in a substitution"
    if re.search(r"\bsleep\b", hit["text"]):
        return "R1 lone sleep in a substitution"
    if re.search(r"\b(?:while|until)\b|\b(?:true|false)\b|:", hit["text"]):
        return "R1 endless loop in a substitution"
    return "other"


def run_predicate(cmds, files):
    node = shutil.which("node")
    if not node:
        raise SystemExit("refusals: NOT MEASURED: node is not on PATH")
    done = subprocess.run([node, "-e", ASK, str(LEAK_ROWS)], input=json.dumps({"cmds": cmds, "files": files}),
                          capture_output=True, text=True, encoding="utf-8", timeout=600)
    if done.returncode:
        raise SystemExit("refusals: NOT MEASURED: the predicate did not run (exit %d)" % done.returncode)
    return json.loads(done.stdout)


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    nfiles, calls = read_transcripts()
    scripts = read_scripts()
    scripts["<planted>"] = PLANT  # held in memory and scanned with the rest, never written
    answer = run_predicate([c for _t, c in calls], list(scripts.values()))
    bounds = read_bounds()
    text = collections.Counter()
    for tool, cmd in calls:
        for name, rx in bounds.items():
            text[name] += bool(rx.search(cmd))
    rows, shapes, judged, monitor = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
    for (tool, cmd), hit in zip(calls, answer["cmds"]):
        if not hit:
            continue
        if tool == "Monitor":
            monitor[hit["row"]] += 1
            continue
        shape = derive_shape(hit)
        rows[hit["row"]] += 1
        shapes[shape] += 1
        judged[(shape, "ordinary" if ORDINARY.search(cmd) else "leaking")] += 1
    script_hits = collections.Counter()
    for path, hits in zip(scripts, answer["files"]):
        for hit in hits:
            script_hits[("planted" if path == "<planted>" else "tracked", derive_shape(hit))] += 1
    print("transcripts: %d file(s), %d Bash and Monitor command(s), %d Bash" % (
        nfiles, len(calls), sum(t == "Bash" for t, _c in calls)))
    for row in ("R1", "R2"):
        print("  refused %-3s %6d" % (row, rows[row]))
    for shape, n in sorted(shapes.items()):
        print("  sub-shape %6d  %s · leaking %d · ordinary %d" % (n, shape, judged[(shape, "leaking")],
                                                               judged[(shape, "ordinary")]))
    print("  Monitor commands the predicate would refuse, which the hook does not read: R1 %d · R2 %d" % (
        monitor["R1"], monitor["R2"]))
    print("textual bounds over the same commands (counts.py's expressions):")
    for name in bounds:
        print("  %6d  %s" % (text[name], name))
    tracked = sum(n for (where, _s), n in script_hits.items() if where == "tracked")
    planted = sum(n for (where, _s), n in script_hits.items() if where == "planted")
    print("scripts: %d tracked file(s) · %d hit(s) · planted file %d hit(s)" % (len(scripts) - 1, tracked, planted))
    for (where, shape), n in sorted(script_hits.items()):
        print("  %s %6d  %s" % (where, n, shape))
    reds = []
    if shapes["other"]:
        reds.append("%d refusal(s) name no sub-shape" % shapes["other"])
    procsub = next(k for k in bounds if k.startswith("procsub"))
    for row, name in (("R1", procsub), ("R2", "tail follow")):
        if rows[row] > text[name]:
            reds.append("%s refused %d, over its textual bound %d" % (row, rows[row], text[name]))
    if planted < 2:
        reds.append("the planted file gave %d hit(s), not 2" % planted)
    for red in reds:
        print("RED: " + red)
    if not calls or not sum(rows.values()):
        print("refusals: NOT MEASURED: the transcripts gave %d command(s) and %d refusal(s), a dead probe"
              % (len(calls), sum(rows.values())))
        return 2
    print("refusals: %s" % ("RED" if reds else "ok"))
    return 1 if reds else 0


if __name__ == "__main__":
    sys.exit(main())
