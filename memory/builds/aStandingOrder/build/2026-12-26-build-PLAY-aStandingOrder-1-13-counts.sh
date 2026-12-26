#!/usr/bin/env bash
# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
# counts.sh: the report's figures that no other file here prints (PLAY-aStandingOrder-1).
#   counts.sh <rev>      run in a checkout of gov on node a; the revision is required, since main moves
set -u
rev=$(git rev-parse --verify --quiet "${1:?usage: counts.sh <rev>}^{commit}") || { echo "counts: no such revision $1" >&2; exit 2; }
common=$(git rev-parse --path-format=absolute --git-common-dir)
echo "read at $rev"
for scan in 'a 2026-12-15' 'd 2026-12-23'; do
  node=${scan%% *}; from=${scan#* }; n=0; run=0; auth=0
  while IFS=: read -r _ path _ opened; do
    [[ ${opened# } < $from ]] && continue
    n=$((n + 1)); git cat-file -e "$rev:${path%README.md}RUN.md" 2>/dev/null && run=$((run + 1))
    git show "$rev:$path" | grep -q '^authorized-by:' && auth=$((auth + 1))
  done < <(git grep -E '^opened: 2026-12' "$rev" -- "memory/builds/$node*/README.md")
  echo "node $node, opened from $from: $n builds · $run with a run record · $auth with an authorization line"
done
words='(merg|push|land)[^.]{0,80}(owner.s (explicit )?ask|stays yours|owner decides|owner.s explicit)|no merge'
n=0
while IFS=: read -r _ path _ opened; do
  [[ ${opened# } < 2026-12-23 ]] && continue
  dir=${path%README.md}; git cat-file -e "$rev:${dir}RUN.md" 2>/dev/null && continue
  git grep -h '' "$rev" -- "$path" "${dir}prompts/*brief*" | tr '\n' ' ' | grep -qiE "$words" && n=$((n + 1))
done < <(git grep -E '^opened: 2026-12' "$rev" -- "memory/builds/d*/README.md")
echo "of node d's builds with no run record, folders saying the landing waits for the owner: $n"
for b in dLinkedLibrary dWellOiledMachine dFurnishedOrders; do
  echo "units of $b, opened as a run: $(git show "$rev:memory/builds/$b/README.md" | grep -cE '^\| \[[A-Z]+-')"
done
most=0
while IFS=: read -r _ path _ opened; do
  [[ ${opened# } < 2026-12-15 ]] && continue
  k=$(git show "$rev:$path" | grep -cE '^\| \[[A-Z]+-'); [ "$k" -gt "$most" ] && most=$k
done < <(git grep -E '^opened: 2026-12' "$rev" -- "memory/builds/a*/README.md")
echo "units of the largest build node a opened from 2026-12-15: $most"
total=0
for b in dRankedPlan dIndexedDesign dTendedCadence dScopedBuild dShippedRelease dCalibratedLens dMindYourWords; do
  total=$((total + $(git show "$rev:memory/builds/$b/README.md" | grep -c '| DEFERRED |')))
done
echo "units deferred in the seven builds before dConvergedCharter: $total"
echo "act-launch lines in the runtime journal: $(grep -c 'class=act-launch' "$common/runlog/runtime.log")"
python - "$common" <<'E'
import collections, datetime as D, glob, json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
for path in sorted(glob.glob(sys.argv[1] + "/worktrees/*/unattended/stop.*.log")):
    rows = [json.loads(ln) for ln in open(path, encoding="utf-8") if ln.strip()]
    if len(rows) < 100:
        continue
    n = collections.Counter((r["decision"], r["reason"]) for r in rows)
    when = [D.datetime.fromisoformat(r["utc"].replace("Z", "+00:00")) for r in rows]
    gaps = [(when[i + 1] - when[i]).total_seconds() / 60 for i, r in enumerate(rows[:-1]) if r["reason"] == "blocks-exhausted"]
    blocks = [r["utc"][:16] for r in rows if r["decision"] == "block"]
    print(f"stops of {pathlib.Path(path).name.split('.')[1]}, {len(set(r['session'] for r in rows))} session: "
          + " · ".join(f"{d} {w} {c}" for (d, w), c in n.most_common()))
    print(f"  session from {rows[0]['utc'][:16]} to {rows[-1]['utc'][:16]}")
    print(f"  refused from {blocks[0]} to {blocks[-1]}" + (f" · once used up, {sum(gaps) / 60:.1f} h from an allowed stop to the next stop, work included, longest {max(gaps):.0f} min" if gaps else ""))
E
for sid in a0aa0907-f6ff-46c6-9278-55f9fa2d2160 05c6d9b7-85ad-490e-8e43-808b7607394e 3590dc8b-dbe1-4ae6-a729-bd2101afed30; do
  python tools/runlog/runlog.py turns --session "$sid" | tr -d '\r' | awk '$2 == "owner" { print $1 }' | python -c '
import glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
sid, stamps = sys.argv[1], set(sys.stdin.read().split())
said = {}
for line in open(glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))[0], encoding="utf-8"):
    o = json.loads(line)
    if o.get("type") != "user" or o.get("isSidechain") or not o.get("timestamp"): continue
    c = (o.get("message") or {}).get("content")
    t = c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c or [] if b.get("type") == "text")
    said.setdefault(o["timestamp"][:19] + "Z", re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S).strip())
notice = sum(1 for s in stamps if s in said and (not said[s] or re.match(r"The session \"|<side-sessions|<task-|<ci-", said[s])))
print(f"session {sid[:8]}: {len(stamps)} owner turns read · {notice} of them app notices")' "$sid"
done
