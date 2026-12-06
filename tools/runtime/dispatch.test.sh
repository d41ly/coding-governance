#!/usr/bin/env bash
# dispatch.test.sh — the dispatcher's fixture (TOOL-dWellOiledMachine-10 AC2, AC6, AC8).
#
# A scratch repository under the temp dir, a short name so a Windows path stays short, holding this
# kit's dispatch.js and journal.py, the policy kit beside it, five planted packs (a refusing one, a
# context one, a third that marks having run, a warning one and a configurable failing one) and a
# rendered pack table; payloads are fed on stdin to `node dispatch.js <Event>`. The policy is planted by
# a commit of `.governance/policy.toml`, read in process through the policy kit's readPolicy.
#
# WHAT THIS DOES NOT CHECK: the render of the table (settings-merge's selftest), a real harness reading
# the dispatcher's output, and `onFailure` on a binary (the conformance fixture's capability row).
# Run: bash <prefix>/runtime/dispatch.test.sh   (exit 0 = pass)
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
FX=$(mktemp -d "${TEMP:-${TMPDIR:-/tmp}}/dsp.XXXXXX") || exit 2
trap 'rm -rf "$FX"' EXIT
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
unset GOV_SESSION_KIND GIT_DIR GIT_WORK_TREE
pass=0; fail=0
check_case() { if [ "$2" = 1 ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }

RT_KIT=${HERE##*/}; POLICY_KIT=policy  # the fixture lays both kits out under its own tool root
[ -f "$HERE/../$POLICY_KIT/policy-mirror.js" ] || { echo "dispatch.test: no policy kit beside $HERE, so no policy can be planted"; exit 2; }
mkdir -p "$FX/tools/$RT_KIT" "$FX/.claude" "$FX/.governance" "$FX/packs" || exit 2
cp "$HERE/dispatch.js" "$HERE/journal.py" "$FX/tools/$RT_KIT/" || exit 2
cp -r "$HERE/../$POLICY_KIT" "$FX/tools/$POLICY_KIT" && rm -rf "$FX/tools/$POLICY_KIT/__pycache__" || exit 2
git -C "$FX" init -q -b main || exit 2

printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stderr.write("refused by refuse.js\n"); process.exit(2) })' > "$FX/packs/refuse.js"
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: "PreToolUse", additionalContext: "ctx-one" } })) })' > "$FX/packs/context.js"
printf '%s\n' 'require("fs").writeFileSync(require("path").join(process.env.CLAUDE_PROJECT_DIR, "ran-third"), "x")' > "$FX/packs/third.js"
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stderr.write("warned by warn.js\n"); process.exit(2) })' > "$FX/packs/warn.js"
printf '%s\n' 'const m = require("fs").readFileSync(require("path").join(process.env.CLAUDE_PROJECT_DIR, "fail-mode"), "utf8").trim()' \
  'if (m === "exit1") process.exit(1)' 'if (m === "sleep") setTimeout(() => {}, 8000)' 'if (m === "brace") process.stdout.write("{")' > "$FX/packs/fail.js"

render_row() { # name class failure budget -> one pack row on Bash
  printf '{"name": "%s", "matcher": "Bash", "command": "node \\"${CLAUDE_PROJECT_DIR}/packs/%s.js\\"", "owner": "fixture", "class": "%s", "failure": "%s", "budget-ms": %s, "key": "none"}' "$1" "$1" "$2" "$3" "$4"
}
write_table() { # event, then rows joined -> the rendered pack table
  local ev=$1; shift
  local IFS=,
  printf '{"schema": 1, "events": {"%s": [%s]}}\n' "$ev" "$*" > "$FX/.claude/hook-packs.json"
}
seed_policy() { # the whole [runtime] table body -> committed
  printf '[runtime]\n%s\n' "$1" > "$FX/.governance/policy.toml"
  git -C "$FX" add -A && git -C "$FX" commit -qm policy --no-verify --allow-empty
}
run_dispatch() { # event payload -> OUT ERR RC
  local o e
  o=$(mktemp) e=$(mktemp)
  printf '%s' "$2" | CLAUDE_PROJECT_DIR=$FX node "$FX/tools/$RT_KIT/dispatch.js" "$1" >"$o" 2>"$e"; RC=$?
  OUT=$(cat "$o"); ERR=$(cat "$e"); rm -f "$o" "$e"
}
measure_failures() { grep -c 'hook-failure' "$FX/.git/runlog/runtime.log" 2>/dev/null || echo 0; }
BASH_CALL='{"session_id":"s1","tool_name":"Bash","tool_input":{"command":"ls"}}'

# ---- AC2: the refusing pack registered second ends the run; a warn pack never blocks ----------------
seed_policy '"hook-failure" = "closed"'
write_table PreToolUse "$(render_row context record open 5000)" "$(render_row refuse refuse closed 5000)" "$(render_row third refuse closed 5000)"
run_dispatch PreToolUse "$BASH_CALL"
check_case "AC2 the refusing pack's exit 2 is the dispatcher's, with its reason" "$([ "$RC" = 2 ] && [[ $ERR == *"refused by refuse.js"* ]] && echo 1 || echo 0)"
check_case "AC2 the third pack never runs after a refusal" "$([ ! -f "$FX/ran-third" ] && echo 1 || echo 0)"
write_table PreToolUse "$(render_row warn warn open 5000)" "$(render_row context record open 5000)"
run_dispatch PreToolUse "$BASH_CALL"
check_case "AC2 a warn pack answering exit 2 admits the call, contexts joined" "$([ "$RC" = 0 ] && [[ $OUT == *ctx-one* ]] && echo 1 || echo 0)"
run_dispatch PreToolUse '{"session_id":"s1","tool_name":"Read","tool_input":{}}'
check_case "AC2 a call no pack's matcher takes runs nothing" "$([ "$RC" = 0 ] && [ -z "$OUT" ] && echo 1 || echo 0)"

# ---- AC6: each failure mode under each runtime.hook-failure value -----------------------------------
write_table PreToolUse "$(render_row fail refuse closed 500)"
for mode in exit1 sleep brace; do
  printf '%s\n' "$mode" > "$FX/fail-mode"
  run_dispatch PreToolUse "$BASH_CALL"
  check_case "AC6 closed: a pack that fails by $mode is refused" "$([ "$RC" = 2 ] && [[ $ERR == *"BLOCKED by dispatch: pack fail failed"* ]] && echo 1 || echo 0)"
done
seed_policy '"hook-failure" = "open"'
for mode in exit1 sleep brace; do
  printf '%s\n' "$mode" > "$FX/fail-mode"
  before=$(measure_failures)
  run_dispatch PreToolUse "$BASH_CALL"
  after=$(measure_failures)
  check_case "AC6 open: a pack that fails by $mode is admitted and journals one hook-failure line" "$([ "$RC" = 0 ] && [ "$after" = $((before + 1)) ] && echo 1 || echo 0)"
done
printf 'not json' > "$FX/.claude/hook-packs.json"
seed_policy '"hook-failure" = "closed"'
run_dispatch PreToolUse "$BASH_CALL"
check_case "AC6 an unreadable pack table refuses under closed" "$([ "$RC" = 2 ] && [[ $ERR == *"BLOCKED by dispatch"* ]] && echo 1 || echo 0)"

# ---- AC8: the PermissionRequest decision with no approving pack ---------------------------------------
write_table PermissionRequest
read_decision() { printf '%s' "$OUT" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{process.stdout.write(JSON.parse(s).hookSpecificOutput.decision.behavior)}catch{process.stdout.write("none")}})'; }
render_payload() { printf '{"session_id":"s1","tool_name":"Bash","tool_input":{"command":"%s"}}' "$1"; }
GOV_SESSION_KIND=act run_dispatch PermissionRequest "$(render_payload 'git status')"
check_case "AC8 an act session's unapproved gated call is denied" "$([ "$(read_decision)" = deny ] && echo 1 || echo 0)"
seed_policy "$(printf '%s\n%s' '"attended-judge" = "allowance"' '"attended-allowance" = ["Bash(git status*)"]')"
run_dispatch PermissionRequest "$(render_payload 'git status')"
check_case "AC8 allowance: a call inside the allowance is allowed" "$([ "$(read_decision)" = allow ] && echo 1 || echo 0)"
run_dispatch PermissionRequest "$(render_payload 'rm -rf build')"
check_case "AC8 allowance: a planted call outside it gets no decision" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"
run_dispatch PermissionRequest "$(render_payload 'git status; rm -rf build')"
check_case "AC8 allowance: a compound call behind an allowed prefix gets no decision" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"
seed_policy "$(printf '%s\n%s' '"attended-judge" = "person"' '"attended-allowance" = ["Bash(git status*)"]')"
run_dispatch PermissionRequest "$(render_payload 'git status')"
check_case "AC8 person: no call is allowed" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"

echo "dispatch.test: $pass passed, $fail failed"
[ "$fail" = 0 ]
