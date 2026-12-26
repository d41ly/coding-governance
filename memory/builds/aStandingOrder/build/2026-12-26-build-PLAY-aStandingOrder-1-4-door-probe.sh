#!/usr/bin/env bash
# **Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
# **Caused-by:** PLAY-aStandingOrder-1
# door-probe.sh: could a build that ran ATTENDED have been opened as a run on the day it opened? (PLAY-aStandingOrder-1)
# For each `<slug>:<opening commit>`: a scratch bare remote whose default branch is that commit's parent, and a clone in
# which that day's own driver is asked to `--preflight` twice: `as-opened`, the opening commit as it was made, and
# `door`, a commit carrying the build folder alone with the indexes rendered. The two guards are then asked about a turn
# end, with and without a background task, and about a question, by a payload naming the session that holds the run, with no run record and with one.
# STUBBED in the scratch base: the wiring check, since a clone's hooks are not this node's, and the run claims, since the
# payload's session is invented and holds no binding.
# Nothing leaves the scratch folder: the clone's origin is the scratch bare.
#   door-probe.sh <repo> <scratch dir> <slug>:<sha>...
set -u
repo=$1; x=$2; shift 2
sid=11111111-2222-4333-8444-555555555555
read_decision() { # hook, payload -> the hook's decision in one word
  out=$(printf '%s' "$2" | CLAUDE_PROJECT_DIR="$w" node "$1" 2>&1); rc=$?
  case "$rc:$out" in *'"block"'*|*'"deny"'*|2:*) echo refused ;; 0:*) echo allowed ;; *) echo "rc $rc" ;; esac; }
for pair in "$@"; do
  slug=${pair%%:*}; sha=$(git -C "$repo" rev-parse "${pair#*:}"); d=$x/$slug; w=$d/work
  mkdir -p "$d" && git init -q --bare "$d/remote.git" &&
    git -C "$repo" rev-parse --path-format=absolute --git-common-dir | sed 's,$,/objects,' > "$d/remote.git/objects/info/alternates" &&
    git clone -q --shared --no-checkout "$repo" "$w" 2>/dev/null
  cd "$w" || continue
  git config user.name probe; git config user.email probe@example.invalid; git config core.hooksPath /dev/null
  git remote set-url origin "$d/remote.git"; git remote set-head origin -d; git for-each-ref --format='delete %(refname)' refs/remotes | git update-ref --stdin
  git checkout -q -B main "$sha^" && sed -i 's/^WIRING_CHECK=.*/WIRING_CHECK="true"/; s/^RUN_CLAIMS=.*/RUN_CLAIMS="off"/' .unattended.conf
  git commit -qam "scratch: the wiring check and the claims stubbed" && git push -q origin main && git -C "$d/remote.git" symbolic-ref HEAD refs/heads/main
  git remote set-head origin main >/dev/null; win=$(cygpath -m "$w")
  stop="{\"hook_event_name\":\"Stop\",\"session_id\":\"$sid\",\"cwd\":\"$win\",\"stop_hook_active\":false,\"background_tasks\":[],\"session_crons\":[]}"
  busy=${stop/\"background_tasks\":[]/\"background_tasks\":[\{\"id\":\"t1\"\}]}; busy=${busy//\\/}
  q="{\"hook_event_name\":\"PreToolUse\",\"tool_name\":\"AskUserQuestion\",\"session_id\":\"$sid\",\"cwd\":\"$win\",\"tool_input\":{\"questions\":[{\"question\":\"Merge it?\",\"options\":[{\"label\":\"Yes\"},{\"label\":\"No\"}]}]}}"
  echo "$slug"
  for how in as-opened door; do
    git checkout -q -B "probe/$how" main
    if [ "$how" = as-opened ]; then git cherry-pick "$sha" >/dev/null 2>&1 || { echo "  $how: cherry-pick failed"; git cherry-pick --abort; continue; }
    else git checkout -q "$sha" -- "memory/builds/$slug" && git commit -qm open && PYTHONUTF8=1 python tools/memory-tree/gen_build_index.py --write >"$d/render.log" 2>&1
      git add -A memory && git commit -qm render >/dev/null; fi
    [ "$how" = as-opened ] && echo "  no run record: turn end $(read_decision tools/runtime/stop-guard.js "$stop") · question $(read_decision tools/runtime/gate-guard.js "$q")"
    t0=$SECONDS
    CLAUDE_CODE_SESSION_ID=$sid bash tools/unattended/unattended.sh --preflight "$slug" --keepalive-id probe1 > "$d/$how.log" 2>&1; rc=$?
    echo "  $how: --preflight exit $rc in $((SECONDS - t0)) s$(grep -oE 'check [0-9]+ FAILED' "$d/$how.log" | sort -u | sed 's/^/ · /' | tr -d '\n')"
    [ "$rc" = 0 ] && echo "  $how: run record: turn end $(read_decision tools/runtime/stop-guard.js "$stop"), with a background task $(read_decision tools/runtime/stop-guard.js "$busy") · question $(read_decision tools/runtime/gate-guard.js "$q")"
    git reset -q --hard; git clean -qfd
  done
  cd "$x" || exit 1
done
echo done
