# **Serves:** research TOOL-aTetheredBrood-1
# **Caused-by:** TOOL-aTetheredBrood-1
"""Counts of each leak idiom in local transcripts and in this repository's scripts. Counts only: no text leaves."""
import glob
import json
import os
import re
import subprocess
from collections import Counter

PATS = {
    "procsub of a non-ending reader `<(tail -f|sleep N|yes|cat)`": r"<\s*<\(\s*(tail\s+-[a-zA-Z]*[fF]|tail\s+--follow|sleep\s|yes\b)",
    "tail follow": r"\btail\s+(-[a-zA-Z0-9]*[fF]\b|--follow)",
    "tail follow piped to a reader that can exit": r"\btail\s+(-[a-zA-Z0-9]*[fF]\b|--follow)[^\n|]*\|[^\n]*(grep\s+(-\w+\s+)*-\w*m\s*\d|head\b|sed\s+-n?\s*['\"]?/[^/]*/q)",
    "`&` child": r"(?<![&>|0-9])&(?![&>])\s*(\n|;|$|\)|[a-zA-Z#])",
    "nohup": r"\bnohup\b", "setsid": r"\bsetsid\b", "disown": r"\bdisown\b", "coproc": r"\bcoproc\b",
    "timeout": r"\btimeout\s+(-\S+\s+)*\d", "read -t with procsub": r"\bread\s+(-\w+\s+)*-t\b[^\n]*<\s*<\(",
    "sleep": r"\bsleep\s+[\d.]+",
}
RX = {k: re.compile(v) for k, v in PATS.items()}
c, t = Counter(), Counter()
fg = Counter()
files = glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True)
ncmd = 0
for f in files:
    try:
        fh = open(f, encoding="utf-8", errors="replace")
    except OSError:
        continue
    with fh:
        for line in fh:
            if '"tool_use"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            for b in ((d.get("message") or {}).get("content") or []):
                if not isinstance(b, dict) or b.get("type") != "tool_use":
                    continue
                n = b.get("name")
                t[n if n in ("Bash", "PowerShell", "Monitor", "TaskStop", "Agent", "Workflow") else "other"] += 1
                i = b.get("input") or {}
                cmd = i.get("command")
                if n not in ("Bash", "Monitor") or not isinstance(cmd, str):
                    continue
                ncmd += 1
                if i.get("run_in_background"):
                    t["Bash in background"] += 1
                for k, r in RX.items():
                    if r.search(cmd):
                        c[k] += 1
print("transcript files", len(files), "commands", ncmd, dict(t))
for k in PATS:
    print("  transcripts %6d  %s" % (c[k], k))
g = Counter()
fl = [x for x in subprocess.run(["git", "ls-files", "tools", "skills", ".githooks"], capture_output=True, text=True).stdout.split()
      if x.endswith((".sh", ".py", ".js")) or x.startswith(".githooks/")]
per = {}
for x in fl:
    for ln in open(x, encoding="utf-8", errors="replace"):
        if ln.lstrip().startswith("#"):
            continue
        for k, r in RX.items():
            if r.search(ln):
                g[k] += 1
                per.setdefault(k, Counter())[x] += 1
print("scripts", len(fl))
for k in PATS:
    print("  scripts %6d  %s  %s" % (g[k], k, dict(per.get(k, Counter()).most_common(4)) if not k.startswith("`&`") and k not in ("sleep", "timeout") else ""))
