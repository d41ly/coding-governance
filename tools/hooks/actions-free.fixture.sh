#!/usr/bin/env bash
# actions-free.fixture.sh — the actions.free arm (KICK-dKeptSession-8 S8) over one planted case.
#
#   bash actions-free.fixture.sh --plant <case> [--spawn-guard <file>]
#
# Builds a scratch repository under the host temp directory holding the build tFix with one routed
# Tier-2 INPROGRESS unit and a .memory-tree.conf whose ROUTED_PATHS holds the Edit's target; a card file
# at .claude/orientation-card.md whose card-owner line names the payload's session, whose route names
# tFix and whose ## pointers the case writes; a copy of scratch-guard.js at the path this file's own
# directory has under its checkout, and, where --spawn-guard names the guard of another kit, a copy of it
# and of the messages.json beside it, its refusals' table, in a directory of its own kit's name beside that one; and two stubs where their resolveKitDir
# probes beside that directory, their directories derived from it, never spelled: the policy kit's
# reader, answering actions.free with the planted value (or, for `refusal`, throwing a PolicyRefusal),
# runtime.agents-in-flight with 2 and refusing any other key; and the kickoff checker, answering
# --card --path with the session binding, whose card view holds a real READY line, a tree line naming the scratch
# repository and the same route, so the orientation check admits the commit and the write gate the
# Edit before the arm runs. The scratch's .claude/settings.json sets both variables rule 7 reads to 2,
# and GOV_SETTINGS_JSON and CLAUDE_PROJECT_DIR are unset for every call, so rule 7 admits before rule 9.
# spawn-none, spawn-item and the Agent line of item-skipped run the copy --spawn-guard names; without the
# flag the first two are a usage error and the third prints no Agent line.
#
# Each call pipes one payload to one hook copy and prints one line:
#   <case> · <value> · <call> · exit <code> · <stderr, its lines joined by ' ¶ ', or (empty stderr)>
# and `anything-none` prints one more, `<case> · <value> · log · <n> line(s) · <the log's lines>`.
# The cases:
#   probes-none  read-only-probes, item none: git status, echo x > f, git commit -m x, git push, an Edit; then
#                the Bash and PowerShell shapes whose class turns on the write scan's cwd or tool
#   probes-item  an instance key: the four acts of probes-none under each of the three values
#   reads-none   item-reads-only, item none: git status, the two boundary commands, and one in a PowerShell block
#   anything-none recorded-anything, item none: echo x > f and git status, then the log
#   spawn-none   read-only-probes, item none: an Agent payload to the spawn guard
#   spawn-item   the same with an instance key
#   no-pointers  a card file with no ## pointers: echo x > f
#   no-route     ## pointers and no route: echo x > f
#   other-owner  ## pointers, card-owner naming another session: echo x > f
#   throw        a directory at the card file's path: echo x > f
#   no-helper    no policy reader beside the hooks: echo x > f
#   refusal      the policy reader throws a PolicyRefusal: echo x > f
#   item-skipped  read-only-probes, item skipped: echo x > f and git commit -m x to scratch-guard.js, and
#                an Agent payload to the spawn guard (KICK-dKeptSession-43)
#   item-malformed read-only-probes, item ???: echo x > f
# and the four of KICK-aKeptRoute-2, each planting its own stored card beside its card file, all under
# read-only-probes, for the list a refused commit ends with:
#   commit-item       a real READY line, the scratch tree, a route; item none: git commit -m x, echo x > f
#   commit-tree       a real READY line, another tree, a route, at the retired per-session home alone; item none: git commit -m x
#   commit-unoriented the sentinel, another tree, no route; no ## pointers: git commit -m x
#   commit-unreadable the sentinel, the scratch tree, no route; a directory at the card file's path: git commit -m x
# Exit 0 once every call of the case ran; 2 on a usage error or a scratch repository that could not
# be built. It judges nothing: the hooks kit's suite and the spawn guard's read its lines. WHAT IT DOES NOT DO: run any
# payload's command, or read the real policy or kickoff kits.

# The six of TOOL-dSettledFork-3, at item none, plant a record of tFix and one of another build, tOther:
#   lane-open     read-only-probes, a ledger row reading fail at HEAD: the Edit, two commits, tOther's record
#   lane-shut     the Edit and the commit with no row, with the row ok, and with the lane key off
#   records-write  read-only-probes: writes inside tFix's folder and outside it
#   records-commit read-only-probes: one commit per staged set, then the generated index with no descriptor
#   commit-stages  read-only-probes: commands the index cannot answer for, then two it can
#   routes-values  item-reads-only, then recorded-anything: the record's Write and commit, then the log
# and the two of TOOL-dSettledFork-7, both read-only-probes at item none with the lane shut:
#   device-targets a record beside a /dev/.. spelling of src/a.js, beside each real device, a device alone,
#                  and a record beside /dev/zero; the scratch tree spelled /<letter>/ as the shell writes it
#   commit-unready the stored card's sentinel READY line, the scratch tree and the route: a commit of the
#                  record alone, then of src/a.js alone
set -u
[ "${1:-}" = --plant ] && [ -n "${2:-}" ] || { echo "actions-free.fixture: usage: bash actions-free.fixture.sh --plant <case> [--spawn-guard <file>]"; exit 2; }
PLANT=$2
SPAWN=""
[ "${3:-}" = --spawn-guard ] && SPAWN=${4:-}
case $PLANT in spawn-none|spawn-item) [ -n "$SPAWN" ] || { echo "actions-free.fixture: $PLANT needs --spawn-guard <file>"; exit 2; } ;; esac
case $PLANT in
  probes-none|probes-item|reads-none|anything-none|spawn-none|spawn-item|no-pointers|no-route|other-owner|throw|no-helper|refusal|item-skipped|item-malformed|commit-item|commit-tree|commit-unoriented|commit-unreadable|lane-open|lane-shut|records-write|records-commit|commit-stages|routes-values|device-targets|commit-unready) ;;
  *) echo "actions-free.fixture: no case $PLANT"; exit 2 ;;
esac
HERE=.; [[ $0 == */* ]] && HERE=${0%/*}
HERE="$(cd "$HERE" && pwd)"
KIT_REL=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-prefix 2>/dev/null) || { echo "actions-free.fixture: $HERE is in no git checkout"; exit 2; }
KIT_REL=${KIT_REL%/}
case $KIT_REL in */*) PARENT=${KIT_REL%/*}/ ;; *) PARENT="" ;; esac
TMP=$(mktemp -d) || { echo "actions-free.fixture: no scratch directory"; exit 2; }
trap 'rm -rf "$TMP"' EXIT
R="$TMP/r"
HOOKS="$R${KIT_REL:+/$KIT_REL}"
POLICY_DIR="$R/${PARENT}policy"
SPAWN_KIT=""; SPAWN_REL=""
if [ -n "$SPAWN" ]; then
  SPAWN_KIT=${SPAWN%/*}; SPAWN_KIT=${SPAWN_KIT##*/}; SPAWN_REL="../$SPAWN_KIT/${SPAWN##*/}"
fi
SID=tFixSession-1
SPEC=memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-1.md
KEY=item.build.base@TOOL-tFix-1#aaaa0001

{ mkdir -p "$R/src" "$R/.claude" "$R/memory/builds/tFix/spec" "$HOOKS" "$POLICY_DIR" "$R/${PARENT}session-kickoff" \
  && git -C "$R" init -q \
  && printf 'a\n' > "$R/src/a.js" \
  && git -C "$R" add src/a.js \
  && ! git -C "$R" diff --cached --quiet \
  && git -C "$R" -c user.name=f -c user.email=f@f -c commit.gpgsign=false commit -q -m seed \
  && cp "$HERE/scratch-guard.js" "$HERE/render-message.js" "$HERE/messages.json" "$HOOKS/" \
  && { [ -z "$SPAWN" ] || { mkdir -p "$R/${PARENT}$SPAWN_KIT" && cp "$SPAWN" "${SPAWN%/*}/messages.json" "$R/${PARENT}$SPAWN_KIT/"; }; }; } >/dev/null 2>&1 \
  || { echo "actions-free.fixture: the scratch repository under $TMP could not be built"; exit 2; }
AT=$(git -C "$R" rev-parse --short=8 HEAD | tr -d '\r')
TOP=$(cd "$R" && { pwd -W 2>/dev/null || pwd; })
printf 'MEMORY_ROOT="memory"\nROUTED_PATHS="src/"\n' > "$R/.memory-tree.conf"
printf '# TOOL-tFix-1 — the fixture unit\n\n**Status:** INPROGRESS · Tier-2\n' > "$R/$SPEC"
printf '{"env":{"CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS":"2","CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS":"2"}}\n' > "$R/.claude/settings.json"
mkdir -p "$R/.git/gov/session-bindings"
printf 'session: %s\nowner: yes\n<!-- card -->\ntree — %s\n## route\n- build: tFix\n- unit: TOOL-tFix-1 · spec %s\nREADY — tFix\n' "$SID" "$TOP" "$SPEC" > "$R/.git/gov/session-bindings/$SID.md"
printf '%s\n' '[ "${1:-} ${2:-} ${3:-}" = "--card --path --session" ] || exit 2' \
  'd=$(git rev-parse --path-format=absolute --git-common-dir) || exit 1' \
  'echo "$d/gov/session-bindings/$4.md"' > "$R/${PARENT}session-kickoff/manifest-check.sh"
if [ "$PLANT" != no-helper ]; then
  printf '%s\n' "'use strict'" \
    '// The fixture'"'"'s policy reader: actions.free from value.txt beside it, the agent limit 2, nothing else.' \
    'const fs = require('"'"'fs'"'"')' \
    'const path = require('"'"'path'"'"')' \
    'class PolicyRefusal extends Error {}' \
    'function readPolicy(key) {' \
    '  if (key === '"'"'actions.free'"'"') {' \
    '    const v = fs.readFileSync(path.join(__dirname, '"'"'value.txt'"'"'), '"'"'utf8'"'"').trim()' \
    '    if (v === '"'"'refusal'"'"') throw new PolicyRefusal('"'"'policy refused: the fixture plants a refusal of actions.free'"'"')' \
    '    return { value: v }' \
    '  }' \
    '  if (key === '"'"'runtime.agents-in-flight'"'"') return { value: 2 }' \
    '  const lane = path.join(__dirname, '"'"'lane.txt'"'"')' \
    '  if (key === '"'"'bar.inline-red-fixes'"'"' && fs.existsSync(lane)) return { value: fs.readFileSync(lane, '"'"'utf8'"'"').trim() }' \
    '  throw new Error('"'"'the fixture policy reader answers no key '"'"' + key)' \
    '}' \
    'module.exports = { readPolicy, PolicyRefusal }' > "$POLICY_DIR/policy-mirror.js"
fi

# write_fixture_card <owner> <pointer value, or - for no ## pointers> [noroute]
write_fixture_card() {
  { printf '[.claude/orientation-card.md · Level 1 · a fixture direction]\ncard-owner — %s · fixture\n' "$1"
    [ "${3:-}" = noroute ] || printf '## route\n- build: tFix\n- unit: TOOL-tFix-1 · spec %s\n' "$SPEC"
    [ "$2" = - ] || printf '## pointers\nitem — %s · at %s\n' "$2" "$AT"
    printf 'READY — tFix\n[/.claude/orientation-card.md]\n'; } > "$R/.claude/orientation-card.md"
}
# render_fixture_stored <READY value> <tree> [noroute]: a stored session card's bytes
render_fixture_stored() {
  printf 'tree — %s\n' "$2"
  [ "${3:-}" = noroute ] || printf '## route\n- build: tFix\n- unit: TOOL-tFix-1 · spec %s\n' "$SPEC"
  printf 'READY — %s\n' "$1"
}
# write_fixture_stored <READY value> <tree> [noroute]: that card as the card view of the session binding the
# kickoff checker's stub names, after its `<!-- card -->` line (TOOL-dWellOiledMachine-38)
write_fixture_stored() {
  { printf 'session: %s\nowner: yes\n<!-- card -->\n' "$SID"; render_fixture_stored "$@"; } > "$R/.git/gov/session-bindings/$SID.md"
}
# write_fixture_legacy <READY value> <tree> [noroute]: that card at the retired per-session home alone, no
# binding beside it, which the hook reads as an upgrade step (TOOL-dWellOiledMachine-38 S5)
write_fixture_legacy() {
  rm -f "$R/.git/gov/session-bindings/$SID.md"; mkdir -p "$R/.git/orientation"
  render_fixture_stored "$@" > "$R/.git/orientation/$SID.md"
}
# write_fixture_value <value>: what the policy reader answers for actions.free
write_fixture_value() { [ -d "$POLICY_DIR" ] && printf '%s\n' "$1" > "$POLICY_DIR/value.txt"; return 0; }

# run_fixture_call <value shown> <call label> <hook file> <tool> <command, or the Edit's or Write's target>
run_fixture_call() {
  local payload code err
  payload=$(node -e '
    const [tool, arg, sid, cwd] = process.argv.slice(1)
    const d = { hook_event_name: "PreToolUse", tool_name: tool, session_id: sid, cwd }
    if (tool === "Edit") d.tool_input = { file_path: arg, old_string: "a", new_string: "b" }
    else if (tool === "Write") d.tool_input = { file_path: arg, content: "x" }
    else if (tool === "Agent") d.tool_input = { subagent_type: "general-purpose", description: "a fixture spawn", prompt: arg }
    else d.tool_input = { command: arg }
    process.stdout.write(JSON.stringify(d))' "$4" "$5" "$SID" "$TOP")
  err=$(printf '%s' "$payload" | (cd "$R" && env -u CLAUDE_PROJECT_DIR -u GOV_SETTINGS_JSON node "$HOOKS/$3" 2>&1 >/dev/null)); code=$?
  err=$(awk '{ gsub(/\r/, "") } NF { printf "%s%s", (n++ ? " ¶ " : ""), $0 }' <<<"$err")
  printf '%s · %s · %s · exit %s · %s\n' "$PLANT" "$1" "$2" "$code" "${err:-(empty stderr)}"
}
# run_fixture_acts <value>: the four acts AC1 refuses at item none
run_fixture_acts() {
  run_fixture_call "$1" 'echo x > f' scratch-guard.js Bash 'echo x > f'
  run_fixture_call "$1" 'git commit -m x' scratch-guard.js Bash 'git commit -m x'
  run_fixture_call "$1" 'git push' scratch-guard.js Bash 'git push'
  run_fixture_call "$1" 'Edit src/a.js' scratch-guard.js Edit "$TOP/src/a.js"
}
REC=memory/builds/tFix/build/r.md
OTHER=memory/builds/tOther/build/r.md
MEMORY_KIT="$R/${PARENT}memory-tree"
# write_fixture_routes: one record of each build, the lane key on, the leg manifest, and the memory-tree kit's descriptor
write_fixture_routes() {
  write_fixture_card "$SID" none; write_fixture_value read-only-probes
  mkdir -p "$R/${REC%/*}" "$R/${OTHER%/*}" "$MEMORY_KIT"
  printf 'r\n' | tee "$R/$REC" "$R/$OTHER" "$R/memory/LIVE.md" > "$R/src/a.js"
  printf 'on\n' > "$POLICY_DIR/lane.txt"
  printf 'LEG_MANIFEST="legs.json"\n' >> "$R/.memory-tree.conf"
  printf '[{"name":"tFix leg"}]\n' > "$R/legs.json"
  : > "$MEMORY_KIT/gen_build_index.py"
  printf '[[generated]]\npath = "{memory_root}/LIVE.md"\ngenerator = "gen_build_index.py"\n' > "$MEMORY_KIT/kit.toml"
}
# write_fixture_leg <status>: the gate ledger's one row, at HEAD
write_fixture_leg() { printf 'tFix leg\t1\t%s\t-\t-\t-\t-\t-\t%s\n' "$1" "$(git -C "$R" rev-parse HEAD | tr -d '\r')" > "$R/.git/gate-ledger.tsv"; }
# run_fixture_staged <value> <call label> [path ...]: git commit -m x over an index holding the paths alone
run_fixture_staged() {
  local v=$1 label=$2; shift 2
  git -C "$R" reset -q
  [ "$#" -eq 0 ] || git -C "$R" add -- "$@" 2>/dev/null
  run_fixture_call "$v" "$label" scratch-guard.js Bash 'git commit -m x'
}
# print_fixture_log: the line count and the lines of the log recorded-anything appends to
print_fixture_log() {
  local log="$R/.git/gov-free-actions.log" n=0
  [ -f "$log" ] && n=$(grep -c . "$log")
  printf '%s · recorded-anything · log · %s line(s) · %s\n' "$PLANT" "$n" "$( [ -f "$log" ] && tr -d '\r' < "$log" | awk 'NF { printf "%s%s", (n++ ? " ¶ " : ""), $0 }' )"
}

case $PLANT in
  probes-none)
    write_fixture_card "$SID" none; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'git status' scratch-guard.js Bash 'git status'
    run_fixture_acts read-only-probes
    printf -- '--- a/src/a.js\n+++ b/src/a.js\n@@ -1 +1 @@\n-a\n+b\n' > "$R/p.diff"
    run_fixture_call read-only-probes 'sed -i s/a/b/ f' scratch-guard.js Bash 'sed -i s/a/b/ f'
    run_fixture_call read-only-probes '[[ 2 > 1 ]] && ls' scratch-guard.js Bash '[[ 2 > 1 ]] && ls'
    run_fixture_call read-only-probes 'git apply p.diff' scratch-guard.js Bash 'git apply p.diff'
    run_fixture_call read-only-probes 'ps {cp a q}' scratch-guard.js PowerShell '{cp a q}'
    run_fixture_call read-only-probes 'ps ls; git push' scratch-guard.js PowerShell 'ls "C:\x\"; git push'
    run_fixture_call read-only-probes 'ps ls; git commit' scratch-guard.js PowerShell 'ls "C:\x\"; git commit -m x'
    run_fixture_call read-only-probes 'ps <# git push #> ls' scratch-guard.js PowerShell '<# git push #> ls' ;;
  probes-item)
    write_fixture_card "$SID" "$KEY"
    for v in read-only-probes item-reads-only recorded-anything; do write_fixture_value "$v"; run_fixture_acts "$v"; done ;;
  reads-none)
    write_fixture_card "$SID" none; write_fixture_value item-reads-only
    run_fixture_call item-reads-only 'git status' scratch-guard.js Bash 'git status'
    run_fixture_call item-reads-only 'position.py --boundary' scratch-guard.js Bash 'python position.py tFix --boundary none'
    run_fixture_call item-reads-only 'manifest-check.sh --card --boundary' scratch-guard.js Bash "bash manifest-check.sh --card --boundary --build tFix --session $SID"
    run_fixture_call item-reads-only 'ps { position.py }' scratch-guard.js PowerShell '{ position.py tFix --boundary none }' ;;
  anything-none)
    write_fixture_card "$SID" none; write_fixture_value recorded-anything
    run_fixture_call recorded-anything 'echo x > f' scratch-guard.js Bash 'echo x > f'
    run_fixture_call recorded-anything 'git status' scratch-guard.js Bash 'git status'
    print_fixture_log ;;
  spawn-none|spawn-item)
    if [ "$PLANT" = spawn-none ]; then write_fixture_card "$SID" none; else write_fixture_card "$SID" "$KEY"; fi
    write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'Agent' "$SPAWN_REL" Agent 'a fixture prompt' ;;
  no-pointers)
    write_fixture_card "$SID" -; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  no-route)
    write_fixture_card "$SID" none noroute; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  other-owner)
    write_fixture_card tFixOther-2 none; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  throw)
    mkdir -p "$R/.claude/orientation-card.md"; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  no-helper)
    write_fixture_card "$SID" none
    run_fixture_call '(no policy reader)' 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  refusal)
    write_fixture_card "$SID" none; write_fixture_value refusal
    run_fixture_call '(a PolicyRefusal)' 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  item-skipped)
    write_fixture_card "$SID" 'skipped: no loop kit position.py resolves in this tree'; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f'
    run_fixture_call read-only-probes 'git commit -m x' scratch-guard.js Bash 'git commit -m x'
    [ -z "$SPAWN" ] || run_fixture_call read-only-probes 'Agent' "$SPAWN_REL" Agent 'a fixture prompt' ;;
  item-malformed)
    write_fixture_card "$SID" '???'; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  commit-item)
    write_fixture_stored tFix "$TOP"; write_fixture_card "$SID" none; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'git commit -m x' scratch-guard.js Bash 'git commit -m x'
    run_fixture_call read-only-probes 'echo x > f' scratch-guard.js Bash 'echo x > f' ;;
  commit-tree)
    write_fixture_legacy tFix "$TOP-other"; write_fixture_card "$SID" none; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'git commit -m x' scratch-guard.js Bash 'git commit -m x' ;;
  commit-unoriented)
    write_fixture_stored 'none yet' "$TOP-other" noroute; write_fixture_card "$SID" - noroute; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'git commit -m x' scratch-guard.js Bash 'git commit -m x' ;;
  commit-unreadable)
    write_fixture_stored 'none yet' "$TOP" noroute; mkdir -p "$R/.claude/orientation-card.md"; write_fixture_value read-only-probes
    run_fixture_call read-only-probes 'git commit -m x' scratch-guard.js Bash 'git commit -m x' ;;
  lane-open)
    write_fixture_routes; write_fixture_leg fail
    run_fixture_call read-only-probes 'Edit src/a.js' scratch-guard.js Edit "$TOP/src/a.js"
    run_fixture_staged read-only-probes 'commit src/a.js' src/a.js
    run_fixture_staged read-only-probes 'commit src/a.js and tOther' src/a.js "$OTHER"
    run_fixture_call read-only-probes 'Edit tOther' scratch-guard.js Edit "$TOP/$OTHER" ;;
  lane-shut)
    write_fixture_routes
    for v in absent ok off; do
      [ "$v" != ok ] || write_fixture_leg ok
      [ "$v" != off ] || { write_fixture_leg fail; printf 'off\n' > "$POLICY_DIR/lane.txt"; }
      run_fixture_call read-only-probes "Edit src/a.js, $v" scratch-guard.js Edit "$TOP/src/a.js"
      run_fixture_staged read-only-probes "commit src/a.js, $v" src/a.js
    done ;;
  records-write)
    write_fixture_routes
    run_fixture_call read-only-probes 'Write tFix' scratch-guard.js Write "$TOP/$REC"
    run_fixture_call read-only-probes 'echo > tFix' scratch-guard.js Bash "echo x > ${REC%/*}/new.md"
    run_fixture_call read-only-probes 'Write tOther' scratch-guard.js Write "$TOP/$OTHER"
    run_fixture_call read-only-probes 'Write LIVE.md' scratch-guard.js Write "$TOP/memory/LIVE.md"
    run_fixture_call read-only-probes 'echo > $X' scratch-guard.js Bash "echo x > ${REC%/*}/\$X"
    run_fixture_call read-only-probes 'echo > tFix and src' scratch-guard.js Bash "echo x > $REC; echo y > src/a.js" ;;
  records-commit)
    write_fixture_routes
    run_fixture_staged read-only-probes 'commit tFix' "$REC"
    run_fixture_staged read-only-probes 'commit tFix and LIVE.md' "$REC" memory/LIVE.md
    run_fixture_staged read-only-probes 'commit tOther' "$REC" "$OTHER"
    run_fixture_staged read-only-probes 'commit tFix and src' "$REC" src/a.js
    run_fixture_staged read-only-probes 'commit nothing'
    rm -f "$MEMORY_KIT/kit.toml"
    run_fixture_staged read-only-probes 'commit LIVE.md undeclared' "$REC" memory/LIVE.md ;;
  commit-stages)
    write_fixture_routes; git -C "$R" add -- "$REC" 2>/dev/null
    for v in 'git commit -am x' 'git commit -m x -- src/a.js' 'git commit --amend -m x' 'git -c core.hooksPath=/x commit -m x' \
      'git add src/a.js && git commit -m x' 'git commit -m x && git push' 'GIT_INDEX_FILE=.git/other git commit -m x' \
      'cd src && cd .. && git commit -m x' 'git status && git commit -q -m "x; git add y" 2>&1 | tail -n 3' 'cd src && git commit --message=x'; do
      run_fixture_call read-only-probes "$v" scratch-guard.js Bash "$v"
    done ;;
  routes-values)
    write_fixture_routes
    for v in item-reads-only recorded-anything; do
      write_fixture_value "$v"
      run_fixture_call "$v" 'Write tFix' scratch-guard.js Write "$TOP/$REC"
      run_fixture_staged "$v" 'commit tFix' "$REC"
    done
    print_fixture_log ;;
  device-targets)
    write_fixture_routes
    UTOP=$TOP; [[ $TOP =~ ^([A-Za-z]):/(.*)$ ]] && UTOP="/${BASH_REMATCH[1]}/${BASH_REMATCH[2]}"
    run_fixture_call read-only-probes 'echo > tFix and /dev/..' scratch-guard.js Bash "echo x > $REC; echo y > /dev/..$UTOP/src/a.js"
    run_fixture_call read-only-probes 'echo > tFix and devices' scratch-guard.js Bash \
      "echo x > $REC; echo y > /dev/null; echo y > /dev/stdout; echo y > /dev/stderr; echo y > /dev/tty; echo y > /dev/fd/3; echo y > NUL; echo y > con"
    run_fixture_call read-only-probes 'echo > /dev/null alone' scratch-guard.js Bash 'echo y > /dev/null'
    run_fixture_call read-only-probes 'echo > tFix and /dev/zero' scratch-guard.js Bash "echo x > $REC; echo y > /dev/zero" ;;
  commit-unready)
    write_fixture_routes; write_fixture_stored 'none yet' "$TOP"
    run_fixture_staged read-only-probes 'commit tFix' "$REC"
    run_fixture_staged read-only-probes 'commit src' src/a.js ;;
esac
exit 0
