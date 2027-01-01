#!/usr/bin/env bash
# dispatch.test.sh — the dispatcher's fixture (TOOL-dWellOiledMachine-10 AC2, AC6, AC8).
#
# A scratch repository under the temp dir, a short name so a Windows path stays short, holding this
# kit, the policy kit beside it, five planted packs (a refusing one, a
# context one, a third that marks having run, a warning one and a configurable failing one) and a
# rendered pack table; payloads are fed on stdin to `node dispatch.js <Event>`. The policy is planted by
# a commit of `.governance/policy.toml`, read in process through the policy kit's readPolicy.
#
# WHAT THIS DOES NOT CHECK: the render of the table (settings-merge's selftest), a real harness reading
# the dispatcher's output, and `onFailure` on a binary (the conformance fixture's capability row).
# Run: bash <prefix>/runtime/dispatch.test.sh   (exit 0 = pass)
set -u
HERE=${0//\\//}; [[ $HERE == */* ]] || HERE=./; HERE=${HERE%/*}; HERE=$(cd "$HERE" && pwd)
FX=$(mktemp -d "${TEMP:-${TMPDIR:-/tmp}}/dsp.XXXXXX") || exit 2
trap 'rm -rf "$FX"' EXIT
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
unset GOV_SESSION_KIND GOV_ACT CLAUDE_CODE_SESSION_ID GIT_DIR GIT_WORK_TREE
pass=0; fail=0
check_case() { if [ "$2" = 1 ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }

RT_KIT=${HERE##*/}; POLICY_KIT=policy  # the fixture lays both kits out under its own tool root
[ -f "$HERE/../$POLICY_KIT/policy-mirror.js" ] || { echo "dispatch.test: no policy kit beside $HERE, so no policy can be planted"; exit 2; }
mkdir -p "$FX/tools/$RT_KIT" "$FX/.claude" "$FX/.governance" "$FX/packs" || exit 2
# The whole kit, its fixtures aside: a refusal runs breaker.py beside the dispatcher, and it imports its siblings.
cp -r "$HERE/." "$FX/tools/$RT_KIT/" && rm -rf "$FX/tools/$RT_KIT/fixtures" "$FX/tools/$RT_KIT/__pycache__" || exit 2
cp -r "$HERE/../$POLICY_KIT" "$FX/tools/$POLICY_KIT" && rm -rf "$FX/tools/$POLICY_KIT/__pycache__" || exit 2
git -C "$FX" init -q -b main || exit 2

# The refusing pack closes its reason with the rule line, `scratch-root` unless the file `rule-name` names
# another (TOOL-dWellOiledMachine-31 S3); block.js refuses a stop by the JSON shape, under rule run-open.
printf '%s\n' 'const f = require("path").join(process.env.CLAUDE_PROJECT_DIR, "rule-name"); const r = require("fs").existsSync(f) ? require("fs").readFileSync(f, "utf8").trim() : "scratch-root"' \
  'process.stdin.resume(); process.stdin.on("end", () => { process.stderr.write("BLOCKED by refuse: refused by refuse.js\nrule — " + r + "\n"); process.exit(2) })' > "$FX/packs/refuse.js"
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stdout.write(JSON.stringify({ decision: "block", reason: "block: run open\nrule — run-open" })) })' > "$FX/packs/block.js"
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: "PreToolUse", additionalContext: "ctx-one" } })) })' > "$FX/packs/context.js"
printf '%s\n' 'require("fs").writeFileSync(require("path").join(process.env.CLAUDE_PROJECT_DIR, "ran-third"), "x")' > "$FX/packs/third.js"
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stderr.write("warned by warn.js\n"); process.exit(2) })' > "$FX/packs/warn.js"
printf '%s\n' 'const m = require("fs").readFileSync(require("path").join(process.env.CLAUDE_PROJECT_DIR, "fail-mode"), "utf8").trim()' \
  'if (m === "exit1") process.exit(1)' 'if (m === "sleep") setTimeout(() => {}, 8000)' 'if (m === "brace") process.stdout.write("{")' > "$FX/packs/fail.js"

REMEDY='write under the session scratchpad'
render_row() { # name class failure budget [matcher, Bash by default] -> one pack row; a refuse row declares scratch-root and run-open
  local refusal=''
  [ "$2" = refuse ] && refusal=", \"refusal\": [{\"rule\": \"scratch-root\", \"remedy\": \"$REMEDY\", \"actor\": \"self\"}, {\"rule\": \"run-open\", \"remedy\": \"plan the next unit\", \"actor\": \"driver\"}]"
  printf '{"name": "%s", "matcher": "%s", "command": "node \\"${CLAUDE_PROJECT_DIR}/packs/%s.js\\"", "owner": "fixture", "class": "%s", "failure": "%s", "budget-ms": %s, "key": "none"%s}' "$1" "${5:-Bash}" "$1" "$2" "$3" "$4" "$refusal"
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
  OUT=$(<"$o"); ERR=$(<"$e"); rm -f "$o" "$e"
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

# ---- TOOL-aSparedStart-1 AC1, AC2: a row naming a `needs-env` variable is not started where it is unset or empty.
# ---- The pack leaves a mark, then refuses or exits 1; each skip is paired with the same row run with the variable
# ---- set, so a pack that never ran for another reason is seen. RED against a dispatcher with no skip line.
printf '%s\n' 'require("fs").writeFileSync(require("path").join(process.env.CLAUDE_PROJECT_DIR, "ran-need"), "x")' \
  'if (process.env.FX_NEED_EXIT === "1") process.exit(1)' \
  'process.stderr.write("BLOCKED by need\nrule — scratch-root\n"); process.exit(2)' > "$FX/packs/need.js"
NEED_ROW=$(render_row need refuse closed 20000)
run_need() { rm -f "$FX/ran-need"; run_dispatch PreToolUse "$BASH_CALL"; [ -f "$FX/ran-need" ] && RAN=1 || RAN=0; }
write_table PreToolUse "${NEED_ROW%\}}, \"needs-env\": \"GOV_ACT\"}"
for code in 2 1; do
  before=$(measure_failures)
  FX_NEED_EXIT=$code run_need
  check_case "AS1 AC1 GOV_ACT unset: a needs-env pack that would exit $code never starts and the call is admitted" "$([ "$RC $RAN" = "0 0" ] && echo 1 || echo 0)"
  GOV_ACT='' FX_NEED_EXIT=$code run_need
  check_case "AS1 AC1 GOV_ACT empty: a needs-env pack that would exit $code never starts and the call is admitted" "$([ "$RC $RAN" = "0 0" ] && [ "$(measure_failures)" = "$before" ] && echo 1 || echo 0)"
  GOV_ACT=act-000000000000 FX_NEED_EXIT=$code run_need
  check_case "AS1 AC2 GOV_ACT set: the same pack exiting $code runs and the call is refused" "$([ "$RC $RAN" = "2 1" ] && echo 1 || echo 0)"
done
write_table PreToolUse "$NEED_ROW"
run_need
check_case "AS1 AC2 a row without needs-env runs with GOV_ACT unset" "$([ "$RC $RAN" = "2 1" ] && echo 1 || echo 0)"

# ---- TOOL-dWellOiledMachine-31 AC2: the refusal line. RED against a dispatcher that passes the pack's reason
# ---- through: the declared line is missing there, and an undeclared rule's refusal passes as the pack's own.
write_table PreToolUse "$(render_row refuse refuse closed 5000)"
run_dispatch PreToolUse "$BASH_CALL"
check_case "DW31 AC2 a declared rule: the reason keeps its first line and ends with the refusal line" \
  "$([ "$RC" = 2 ] && [ "${ERR%%$'\n'*}" = "BLOCKED by refuse: refused by refuse.js" ] \
     && [ "$(printf '%s\n' "$ERR" | tail -1)" = "refusal — refuse · rule scratch-root · actor self · remedy $REMEDY" ] \
     && ! grep -q '^rule — ' <<<"$ERR" && echo 1 || echo 0)"
printf 'nope\n' > "$FX/rule-name"
run_dispatch PreToolUse "$BASH_CALL"
check_case "DW31 AC2 an undeclared rule is a failed pack: refused by the dispatcher's own line under closed" \
  "$([ "$RC" = 2 ] && [[ $ERR == "BLOCKED by dispatch: pack refuse failed (its refusal names rule nope, which the pack does not declare)"* ]] && echo 1 || echo 0)"
rm -f "$FX/rule-name"
write_table Stop "$(render_row block refuse open 5000)"
run_dispatch Stop "$BASH_CALL"  # the fixture rows match Bash, so the stop payload names it
check_case "DW31 AC2 a JSON block's reason ends with the refusal line, its first line kept" \
  "$([ "$RC" = 0 ] && [ "$(printf '%s' "$OUT" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>process.stdout.write(JSON.parse(s).reason))')" \
     = $'block: run open\nrefusal — block · rule run-open · actor driver · remedy plan the next unit' ] && echo 1 || echo 0)"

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
render_payload() { printf -v PAYLOAD '{"session_id":"s1","tool_name":"%s","tool_input":{"command":"%s"}}' "${2:-Bash}" "$1"; }  # command, tool -> PAYLOAD
render_payload 'git status'; GOV_SESSION_KIND=act run_dispatch PermissionRequest "$PAYLOAD"
check_case "AC8 an act session's unapproved gated call is denied" "$([ "$(read_decision)" = deny ] && echo 1 || echo 0)"
seed_policy $'"attended-judge" = "allowance"\n"attended-allowance" = ["Bash(git status*)"]'
render_payload 'git status'; run_dispatch PermissionRequest "$PAYLOAD"
check_case "AC8 allowance: a call inside the allowance is allowed" "$([ "$(read_decision)" = allow ] && echo 1 || echo 0)"
render_payload 'rm -rf build'; run_dispatch PermissionRequest "$PAYLOAD"
check_case "AC8 allowance: a planted call outside it gets no decision" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"
render_payload 'git status; rm -rf build'; run_dispatch PermissionRequest "$PAYLOAD"
check_case "AC8 allowance: a compound call behind an allowed prefix gets no decision" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"
# TOOL-dWellOiledMachine-994 AC1: a PowerShell call is judged by PowerShell's operators, and `:*` ends at a word.
seed_policy $'"attended-judge" = "allowance"\n"attended-allowance" = ["PowerShell(git log:*)", "Bash(git log:*)"]'
for probe in 'PowerShell git log (Remove-Item x)' 'PowerShell git log @(iex x)' 'PowerShell git log {Remove-Item x}' 'Bash git log-tree'; do
  render_payload "${probe#* }" "${probe%% *}"; run_dispatch PermissionRequest "$PAYLOAD"
  check_case "DW994 AC1 allowance: $probe gets no decision" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"
done
render_payload 'git log --oneline' PowerShell; run_dispatch PermissionRequest "$PAYLOAD"
check_case "DW994 AC1 allowance: PowerShell git log --oneline is allowed" "$([ "$(read_decision)" = allow ] && echo 1 || echo 0)"
seed_policy $'"attended-judge" = "person"\n"attended-allowance" = ["Bash(git status*)"]'
render_payload 'git status'; run_dispatch PermissionRequest "$PAYLOAD"
check_case "AC8 person: no call is allowed" "$([ "$(read_decision)" = none ] && echo 1 || echo 0)"

# ---- TOOL-dWellOiledMachine-75 AC2, AC3: a record pack's exit 2 never blocks, so an intake that cannot be
# ---- written exits 1, a failed pack. RED against a hook that exits 2 on a write error: the prompt passes.
# The intake pack is this kit's own intake.py behind its pyrun.sh, run in place through a shim so its
# sibling kits resolve; the dispatcher runs it from the fixture, so its record lands under the fixture's
# git common dir, bound to an owner session. The budget is wide: this observes the exit, not the budget.
seed_policy '"hook-failure" = "closed"'
printf '%s\n' 'exec "$BASH" "$DSP_PYRUN" intake.py hook' > "$FX/packs/intake.sh"
mkdir -p "$FX/.git/gov/session-bindings"
printf 'session: s1\nowner: yes\nbuild: none\nact: none\nnode: fx\n' > "$FX/.git/gov/session-bindings/s1.md"
printf '{"schema": 1, "events": {"UserPromptSubmit": [{"name": "intake", "matcher": "*", "command": "bash \\"${CLAUDE_PROJECT_DIR}/packs/intake.sh\\"", "owner": "fixture", "class": "record", "failure": "closed", "budget-ms": 20000, "key": "none"}]}}\n' > "$FX/.claude/hook-packs.json"
PROMPT='{"session_id":"s1","prompt":"please land dFoo","hook_event_name":"UserPromptSubmit"}'
DSP_PYRUN="$HERE/pyrun.sh" run_dispatch UserPromptSubmit "$PROMPT"
check_case "DW75 AC2 the intake pack runs: a writable requests/ admits the prompt and holds its receipt" \
  "$([ "$RC" = 0 ] && ls "$FX/.git/requests/"*.intake >/dev/null 2>&1 && echo 1 || echo 0)"
rm -rf "$FX/.git/requests"
printf 'a file, not the directory\n' > "$FX/.git/requests"
DSP_PYRUN="$HERE/pyrun.sh" run_dispatch UserPromptSubmit "$PROMPT"
check_case "DW75 AC2 closed: an unwritable intake exits 1 and the prompt is refused" \
  "$([ "$RC" = 2 ] && [[ $ERR == "BLOCKED by dispatch: pack intake failed (exited 1) · hook-failure closed"* ]] && echo 1 || echo 0)"
seed_policy '"hook-failure" = "open"'
before=$(measure_failures)
DSP_PYRUN="$HERE/pyrun.sh" run_dispatch UserPromptSubmit "$PROMPT"
after=$(measure_failures)
check_case "DW75 S1 open: an unwritable intake admits the prompt and journals one hook-failure line" \
  "$([ "$RC" = 0 ] && [ "$after" = $((before + 1)) ] && echo 1 || echo 0)"
seed_policy '"hook-failure" = "closed"'
write_table UserPromptSubmit "$(render_row warn record closed 5000 '*')"
before=$(measure_failures)
run_dispatch UserPromptSubmit "$PROMPT"
after=$(measure_failures)
check_case "DW75 AC3 a record pack answering exit 2 on UserPromptSubmit is said, admitted, and journals nothing" \
  "$([ "$RC" = 0 ] && [[ $ERR == *"warned by warn.js"* ]] && [ "$after" = "$before" ] && echo 1 || echo 0)"

# ---- TOOL-dWellOiledMachine-49 AC6: a remedy another registered guard refuses is refused at registration. A
# ---- scratch target holding the merger, beside this dispatcher and run by this kit's pyrun.sh, renders a planted pair: fx-a refuses a write to a.txt
# ---- with the remedy a write to b.txt, fx-b the reverse. RED against a render that skips --probe-remedies: the
# ---- pair registers and the renders change.
SM=$FX/sm
mkdir -p "$SM/tools/$RT_KIT" "$SM/packs" || exit 2
cp "$HERE/../settings-merge.py" "$HERE/dispatch.js" "$HERE/pyrun.sh" "$SM/tools/$RT_KIT/" || exit 2
git -C "$SM" init -q -b main || exit 2
write_guard_pack() { # name · the file it refuses · its rule · the file its remedy writes [· bare: no remedy-call]
  printf '%s\n' 'let s = ""; process.stdin.on("data", (d) => (s += d)).on("end", () => {' \
    "  const f = String((JSON.parse(s).tool_input || {}).file_path || \"\").split(/[\\\\/]/).pop();" \
    "  if (f === \"$2\") { process.stderr.write(\"BLOCKED by $1\\nrule — $3\\n\"); process.exit(2); } });" > "$SM/packs/$1.js"
  local call=", \"remedy-call\": {\"tool\": \"Write\", \"input\": {\"file_path\": \"$4\"}}"
  [ "${5:-}" = bare ] && call=""
  printf '{"name": "%s", "event": "PreToolUse", "matcher": "Write", "marker": "%s.js", "hook_path": "packs/%s.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 10000, "key": "none", "refusal": [{"rule": "%s", "remedy": "write %s instead", "actor": "self"%s}]}\n' \
    "$1" "$1" "$1" "$3" "$4" "$call" > "$SM/$1.fragment.json"
}
run_merge() { # fragment names -> OUT ERR RC of one render in the scratch target
  local o e a=()
  for n in "$@"; do a+=(--fragment "$n.fragment.json"); done
  o=$(mktemp) e=$(mktemp)
  (cd "$SM" && bash "tools/$RT_KIT/pyrun.sh" settings-merge.py "${a[@]}") >"$o" 2>"$e"; RC=$?
  OUT=$(<"$o"); ERR=$(<"$e"); rm -f "$o" "$e"
}
write_guard_pack fx-c c.txt c-file d.txt
run_merge fx-c
check_case "DW49 AC6 a lone guard registers, its remedy probed" \
  "$([ "$RC" = 0 ] && [[ $OUT == *"remedy probe — 1 probed · 0 none · 0 refused"* ]] && echo 1 || echo 0)"
cp "$SM/.claude/settings.json" "$SM/settings.before" && cp "$SM/.claude/hook-packs.json" "$SM/packs.before" || exit 2
write_guard_pack fx-a a.txt a-file b.txt
write_guard_pack fx-b b.txt b-file a.txt
run_merge fx-a fx-b
check_case "DW49 AC6 the planted pair exits 2 with two remedy — refused lines, both renders unchanged" \
  "$([ "$RC" = 2 ] && [ "$(grep -c '^remedy — refused · ' <<<"$OUT")" = 2 ] \
     && [[ $OUT == *"remedy — refused · fx-a/a-file remedy refused by fx-b/b-file"* ]] \
     && cmp -s "$SM/.claude/settings.json" "$SM/settings.before" && cmp -s "$SM/.claude/hook-packs.json" "$SM/packs.before" \
     && echo 1 || echo 0)"
write_guard_pack fx-e e.txt e-file f.txt bare
run_merge fx-e
check_case "DW49 AC6 a self row without remedy-call exits 2 naming the field" \
  "$([ "$RC" = 2 ] && [[ $ERR == *"field remedy-call"* ]] && echo 1 || echo 0)"

# ---- TOOL-dWellOiledMachine-79 AC8: a SubagentStop hold reaches the harness as a stdout block. The pack prints
# ---- the hold returns.py prints on an oversized return, under a row declaring return-unusable; the oversized
# ---- return itself is returns.py's own fixture. RED against a dispatcher that exits 2 on a JSON refusal.
printf '%s\n' 'process.stdin.resume(); process.stdin.on("end", () => { process.stdout.write(JSON.stringify({ decision: "block", reason: "the return is past RETURN_CAP_BYTES\nrule — return-unusable" })) })' > "$FX/packs/hold.js"
printf '{"schema": 1, "events": {"SubagentStop": [{"name": "hold", "matcher": "*", "command": "node \\"${CLAUDE_PROJECT_DIR}/packs/hold.js\\"", "owner": "fixture", "class": "refuse", "failure": "open", "budget-ms": 5000, "key": "none", "refusal": [{"rule": "return-unusable", "remedy": "end with one StructuredOutput within the return cap", "actor": "self", "remedy-call": "none"}]}]}}\n' > "$FX/.claude/hook-packs.json"
run_dispatch SubagentStop '{"session_id":"s1","agent_id":"a1"}'
check_case "DW79 AC8 a returns hold leaves the dispatcher as a stdout block naming rule return-unusable, exit 0" \
  "$([ "$RC" = 0 ] && [[ $OUT == '{"decision":"block"'* ]] && [[ $OUT == *"rule return-unusable"* ]] && echo 1 || echo 0)"

# ---- TOOL-dWellOiledMachine-79 AC46: the decision table's rows for UserPromptSubmit, PostToolUse, StopFailure and
# ---- SessionEnd. RED against a dispatcher with no row for an event: the PostToolUse context is dropped, or a
# ---- record-only event's refusal or context leaves it.
write_table UserPromptSubmit "$(render_row block refuse closed 5000 '*')"
run_dispatch UserPromptSubmit "$PROMPT"
check_case "DW79 AC46 a UserPromptSubmit refusal is emitted unchanged, its rule line the declared one" \
  "$([ "$RC" = 0 ] && [[ $OUT == '{"decision":"block","reason":"block: run open\nrefusal — block · rule run-open'* ]] && echo 1 || echo 0)"
write_table PostToolUse "$(render_row context record closed 5000)"
run_dispatch PostToolUse "$BASH_CALL"
check_case "DW79 AC46 a PostToolUse context is joined into the event's additionalContext" \
  "$([ "$RC" = 0 ] && [[ $OUT == *'"hookEventName":"PostToolUse","additionalContext":"ctx-one"'* ]] && echo 1 || echo 0)"
for ev in StopFailure SessionEnd; do
  write_table "$ev" "$(render_row refuse refuse closed 5000 '*'),$(render_row context record closed 5000 '*')"
  run_dispatch "$ev" '{"session_id":"s1"}'
  check_case "DW79 AC46 $ev only records: its refusal is said, not obeyed, and nothing is emitted" \
    "$([ "$RC" = 0 ] && [ -z "$OUT" ] && echo 1 || echo 0)"
done

# ---- TOOL-dWellOiledMachine-79 AC31: a hook-failure line is written through pyrun.sh, so a `python` on PATH that
# ---- is the Store stub, exiting 9009, does not lose it. RED against a dispatcher whose launcher stops at the
# ---- first `python` it finds. WHAT THIS DOES NOT CHECK: which launcher ran; the dispatcher before 79 also
# ---- passed over 9009, so this arm holds the behaviour, and AC31's grep holds the one launcher.
mkdir -p "$FX/stubpy"
printf '#!/bin/sh\nexit 9009\n' > "$FX/stubpy/python"; chmod +x "$FX/stubpy/python"
seed_policy '"hook-failure" = "open"'
write_table PreToolUse "$(render_row fail refuse closed 5000)"
printf 'exit1\n' > "$FX/fail-mode"
before=$(measure_failures)
PATH="$FX/stubpy:$PATH" run_dispatch PreToolUse "$BASH_CALL"
after=$(measure_failures)
check_case "DW79 AC31 with a 9009 python first on PATH a failed pack still journals one hook-failure line" \
  "$([ "$RC" = 0 ] && [ "$after" = $((before + 1)) ] && echo 1 || echo 0)"

echo "dispatch.test: $pass passed, $fail failed"
[ "$fail" = 0 ]
