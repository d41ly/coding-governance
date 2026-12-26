# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
"""owner-turns.py: the owner's turns in this node's gov sessions, and how file 2 compares (PLAY-aStandingOrder-1).

    python owner-turns.py <owner-turns.tsv>
A turn is a message the owner typed, or a question dialog the owner answered. The wait is the time since the session's
last output before it. Left out: a session's first message, which starts it; the app's own notices, which arrive as user
messages; and, by `own`, the session that ran this. Prints how many rows of the file it found, how many differ by more
than a minute, and the turns the file lacks inside its own window, by project folder. No owner words are printed.
Exit 1 where a row is not found or its wait is off, a class is empty, a stop has no `last-message-asked-for`, a folder
outside LEFT_OUT has a turn the file lacks, or no transcript is read."""
import collections, datetime as D, json, pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")
own = "6b479739"
LEFT_OUT = {"C--projects-coding-governance": "the main folder's sessions, one disk cleanup, built nothing"}
NOTICE = re.compile(r"<(task-notification|side-sessions|ci-monitor|local-command|scheduled-task|command-)|\[Request interrupted"
                    r"|This session is being continued|Caveat:|The session \"|Idle-wake|Keepalive|bash tools/unattended|Unattended")


def read_time(text):
    return D.datetime.fromisoformat(text.replace("Z", "+00:00"))


def extract_text(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def scan_session(path):
    """-> (utc minute, minutes waited) of each owner turn of one transcript."""
    last, asked, first, turns = None, {}, True, []
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("isSidechain") or not o.get("timestamp"):
            continue
        now, content = read_time(o["timestamp"]), (o.get("message") or {}).get("content")
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        if o["type"] == "assistant":
            last = now
            asked.update({b["id"]: now for b in blocks if b.get("type") == "tool_use" and b["name"] == "AskUserQuestion"})
        elif o["type"] == "user":
            for b in blocks:
                if b.get("type") == "tool_result" and b.get("tool_use_id") in asked:
                    turns.append((now, asked.pop(b["tool_use_id"])))
            text = extract_text(content)
            if not text or o.get("isMeta"):
                continue
            text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.S).strip()
            if text and not NOTICE.match(text) and not first:
                turns.append((now, last))
            first = False
    return [(t.strftime("%Y-%m-%d %H:%M"), round((t - a).total_seconds() / 60) if a else 0) for t, a in turns]


def main():
    rows = [ln.split("\t") for ln in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if ln[:1] != "#"][1:]
    lo, hi = min(r[1] for r in rows), max(r[1] for r in rows)
    found, seen = collections.defaultdict(list), set()
    for path in sorted((pathlib.Path.home() / ".claude" / "projects").glob("*coding-governance*/*.jsonl")):
        if path.stem[:8] == own or path.stem in seen:
            continue
        seen.add(path.stem)
        name = path.parent.name.split("worktrees-")[-1]
        for utc, waited in scan_session(path):
            if lo <= utc <= hi:
                found[utc, name].append(waited)
    lost = off = 0
    for r in rows:
        waits = found.get((r[1], r[2]))
        if not waits:
            lost += 1
            continue
        best = min(waits, key=lambda w: abs(w - int(r[4])))
        off += abs(best - int(r[4])) > 1
        waits.remove(best)
    extra = collections.Counter(name for (_, name), waits in found.items() for _ in waits)
    print(f"{len(seen)} transcripts · {len(rows)} rows · {len(rows) - lost} found · {off} off by more than a minute · "
          f"{sum(not r[5] for r in rows)} with no class")
    for name, n in extra.most_common():
        print(f"  not in the file: {n} · {name} · {LEFT_OUT.get(name, 'NOT EXPECTED')}")
    blank = [r[0] for r in rows if not r[5] or (r[5] not in ("owner-steering", "status-while-working") and not r[7])]
    print(f"  rows with no class, or a stop with no evidence: {len(blank)}")
    return 1 if lost or off or blank or not seen or set(extra) - set(LEFT_OUT) else 0


sys.exit(main())
