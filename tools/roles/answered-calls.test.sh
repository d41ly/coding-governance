#!/usr/bin/env bash
# Runnable check for answered-calls.js, the roles kit's PreToolUse hook on Read, Grep and Bash that refuses, warns on
# or records a role agent's call its work order already answers (TOOL-dFurnishedOrders-6). Labels name that unit's
# criteria, an `FO23` label those of TOOL-dFurnishedOrders-23, and an `FO29`, `FO32` or `FO73` one likewise. Run: bash answered-calls.test.sh, from any directory   (exit 0 = all pass)
#
# Every arm pipes one payload to a COPY of the hook in a fixture repository holding copies of the hooks and policy kits
# it reads, since the policy value is the landed revision's of the repository the call is made in. The work order is an
# agent transcript whose first record is the prompt.
#
# WHAT THIS FILE DOES NOT CHECK: that the hook is WIRED (check-wiring.sh's roles arm owns that), that the harness hands
# the hook the payload shape built here, that a rendered work order carries a `### Method slices` block or a git `cmd:`
# fact, that the repository's `.claude/roles.json` is a fresh render, and the range matcher's own case table, which is
# the adopter suite's arm 65.
#
# The staged breaks the close observes RED: `deriveAnswer` with `input:code` taken out of a verifier's subjects, under
# which each verifier's FO73 row, the FO73 floor row and the row with no `subject-reads` red; `handoff.py` keying
# `input:code` as a `record:`, under which each other role's FO73 row, the `keyed` row and that floor row do; `deriveAnswer`
# exempting every member of a group, under which each FO32 refused row reds; and `checkAnsweredRange` answering every read of a handed path,
# under which the AC3 partial row reds; and `checkAnsweredCall` letting the loader's throw through to its catch, under
# which the FO29 row of a tree with no hooks kit reds.
set -u
HERE=.; [[ $0 == */* ]] && HERE=${0%/*}
HERE="$(cd "$HERE" && pwd)"
command -v node >/dev/null 2>&1 || { echo "answered-calls.test: node is not on PATH"; exit 2; }
# >>> resolve_python — canonical copy: resolve-python.sh in gov's lib dir (byte-identical; gated)
resolve_python() {
  # Candidates in order: the caller's own published override, then $GOV_PYTHON, then the three
  # launcher names. Every candidate is ONE WORD — `py -3` cannot work here, because the probe quotes
  # the candidate and every consumer uses "$PY" as a single word (measured: exit 127).
  # THE FLOOR is declared once, in python-floor.txt in gov's lib dir. The literal below is its
  # generated copy, held equal to it by the floor module's `check` and by these blocks' parity rows,
  # because a copy-installed kit has no lib dir to read. A candidate that runs below it is passed
  # over and named, exactly as a candidate that does not run.
  _rp_floor="3.15"
  _rp_fv=$(( ${_rp_floor%%.*} * 1000 + ${_rp_floor#*.} ))
  # THE BAR'S OWN RESOLUTION, taken with no spawn (TOOL-aMeasuredDrag-11). The run-gates runner
  # exports GATE_RESOLVED_PY as four lines: the version, the launcher it resolved, and GOV_PYTHON and
  # PATH as it saw them. With no caller override the loop below is decided by GOV_PYTHON, PATH and the
  # floor, so a memo matching both byte for byte, at or above THIS floor, is what the loop would print.
  # Anything else, malformed or partial included, is ignored and the loop runs. Only an absolute
  # launcher is admitted (TOOL-aMeasuredDrag-12): a relative one names another file once a leg
  # changes directory, and a bare name does too under a PATH holding `.`.
  _rp_re=$'^([0-9]+)\\.([0-9]+)\n(/[^\n]*|[A-Za-z]:/[^\n]*|[A-Za-z]:\\\\[^\n]*)\n([^\n]*)\n(.*)$'
  if [ -z "${1:-}" ] && [[ ${GATE_RESOLVED_PY:-} =~ $_rp_re ]] \
    && [ "${BASH_REMATCH[4]}" = "${GOV_PYTHON:-}" ] && [ "${BASH_REMATCH[5]}" = "$PATH" ] \
    && [ $(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} )) -ge "$_rp_fv" ]; then
    printf '%s\n' "${BASH_REMATCH[3]}"
    return 0
  fi
  _rp_tried=""; _rp_seen=""; _rp_best=""; _rp_bv=0; _rp_bver=""; _rp_o1=""; _rp_og=""; _rp_i=0
  for _rp_c in "${1:-}" "${GOV_PYTHON:-}" python3 python py; do
    _rp_i=$((_rp_i + 1))
    [ -n "$_rp_c" ] || continue
    _rp_tried="$_rp_tried $_rp_c"
    # ONE spawn per candidate, isolated: its major.minor and its own executable, forward-slashed,
    # because a backslashed C:\ path handed to MSYS bash loses its separators.
    _rp_out=$("$_rp_c" -I -c 'import sys; print("%d.%d" % sys.version_info[:2], sys.executable.replace("\\", "/"))' 2>/dev/null) || _rp_out=""
    _rp_out=${_rp_out%$'\r'}
    if [[ ${_rp_out%% *} =~ ^([0-9]+)\.([0-9]+)$ ]]; then
      _rp_cv=$(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} ))
      if [ "$_rp_cv" -ge "$_rp_fv" ]; then
        # An override, the caller's or GOV_PYTHON, names the command a consumer spawns, a wrapper
        # or a venv launcher included, and is echoed as given. Only the three launcher names give
        # way to the direct executable where the probe named a file; the launcher's own name
        # otherwise. The `[ -f ]` HOLDS on a Windows App Execution Alias, so a Store Python whose
        # own sys.executable is an alias is echoed as printed: a gap the run-gates kit's
        # check_app_alias closes for the legs it measures, and this block does not.
        _rp_exe=${_rp_out#* }
        if [ "$_rp_i" -gt 2 ] && [ "$_rp_exe" != "$_rp_out" ] && [ -f "$_rp_exe" ]; then printf '%s\n' "$_rp_exe"; else printf '%s\n' "$_rp_c"; fi
        return 0
      fi
      _rp_why="ran ${_rp_out%% *}, below the floor $_rp_floor"
      if [ "$_rp_cv" -gt "$_rp_bv" ]; then _rp_best=$_rp_c; _rp_bv=$_rp_cv; _rp_bver=${_rp_out%% *}; fi
    else
      _rp_why="did not run"
    fi
    _rp_seen="${_rp_seen}resolve_python:   $_rp_c: $_rp_why"$'\n'
    [ "$_rp_i" != 1 ] || _rp_o1=$_rp_why
    [ "$_rp_i" != 2 ] || _rp_og=$_rp_why
  done
  {
    echo "resolve_python: no usable python launcher at the floor $_rp_floor (python-floor.txt in gov's lib dir)."
    echo "resolve_python: Each candidate was RUN with -I -c — being on PATH is not evidence (the Microsoft Store"
    echo "resolve_python: python3 stub answers \`command -v\` and exits 9009 without running anything)."
    printf '%s' "$_rp_seen"
    if [ -n "${1:-}" ]; then
      echo "resolve_python: the caller's override '$1' was tried FIRST and $_rp_o1."
    fi
    if [ -n "${GOV_PYTHON:-}" ]; then
      echo "resolve_python: GOV_PYTHON is set to '$GOV_PYTHON' and $_rp_og. An override that is"
      echo "resolve_python: set and unusable is THIS failure, never a silent fall-through — the"
      echo "resolve_python: operator believes they chose, and would not have."
    fi
    # THE INSTALL COMMAND, as platforms.provision says. The policy kit's own reader answers it at the
    # landed revision, run by the newest candidate that ran, since its tomllib needs 3.11, and never
    # through the policy shim, which resolves a launcher itself and would re-enter this refusal.
    _rp_prov=name; _rp_pwhy=""
    if [ -z "$_rp_best" ]; then
      _rp_pwhy="no reader ran, because no candidate ran"
    elif [ "$_rp_bv" -lt 3011 ]; then
      _rp_pwhy="no reader ran, because the newest candidate that ran, $_rp_best, is $_rp_bver, below the 3.11 the reader needs"
    else
      IFS= read -r -d '' _rp_rkd <<'RKD' || :
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir
RKD
      case "${BASH_SOURCE[0]:-}" in */*) _rp_here=${BASH_SOURCE[0]%/*} ;; *) _rp_here=. ;; esac
      _rp_kit=$("$_rp_best" -I -c "${_rp_rkd%$'\n'}"'
import sys
try:
    print(resolve_kit_dir("policy", "policy.py", sys.argv[1]).as_posix())
except LookupError as e:
    sys.exit(str(e))' "$_rp_here" 2>&1) || _rp_pwhy="no reader ran, because ${_rp_kit%$'\r'}"
      if [ -z "$_rp_pwhy" ]; then
        _rp_kit=${_rp_kit%$'\r'}
        _rp_val=$("$_rp_best" "$_rp_kit/policy.py" get platforms.provision 2>/dev/null) || _rp_pwhy="the reader, policy.py get, exited $?"
        _rp_val=${_rp_val%$'\r'}
        case "$_rp_pwhy:$_rp_val" in
          :name|:uv|:off) _rp_prov=$_rp_val ;;
          :*) _rp_pwhy="the reader, policy.py get, printed '$_rp_val', which is no value of the key" ;;
        esac
      fi
    fi
    [ -z "$_rp_pwhy" ] || echo "resolve_python: platforms.provision reads its catalogue default, name: $_rp_pwhy."
    if [ "$_rp_prov" = uv ]; then
      if [ ! -t 2 ]; then _rp_no="not offered, because stderr is not a terminal"
      elif ! uv --version >/dev/null 2>&1; then _rp_no="not offered, because uv does not run"
      else
        printf 'resolve_python: platforms.provision is uv. Run `uv python install %s` now? [y/N] ' "$_rp_floor"
        _rp_a=""; read -r _rp_a </dev/tty || :
        if [ "$_rp_a" = y ]; then
          uv python install "$_rp_floor" || :
          echo "resolve_python: re-run once the floor is on PATH, or name it in GOV_PYTHON."
          _rp_prov=offered
        else
          _rp_no="declined at the prompt"
        fi
      fi
      [ "$_rp_prov" = offered ] || echo "resolve_python: platforms.provision is uv, and the install was $_rp_no."
    fi
    case "$_rp_prov" in
      off) echo "resolve_python: platforms.provision is off, so this refusal names no install command." ;;
      name|uv)
        echo "resolve_python: install the floor with: uv python install $_rp_floor"
        case "${OSTYPE:-}" in msys*|cygwin*|win*) echo "resolve_python: or, on Windows: py install $_rp_floor" ;; esac ;;
    esac
    # LAST, verbatim: the first line names the refusal and this one the candidates, and the lines
    # between them carry the outcomes, the overrides and the install (TOOL-dSafePassage-26 S20).
    echo "resolve_python: tried:$_rp_tried"
  } >&2
  return 1
}
# <<< resolve_python
PY=$(resolve_python) || { echo "answered-calls.test: no usable python"; exit 2; }
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR CLAUDE_PROJECT_DIR
unset GOV_REMOTE GOV_DEFAULT_BRANCH   # each chooses the landed revision, which the fixture decides for itself
# <home> <anchor>: the sibling kit's directory, found by the hook's own loader, so no kit path is spelled here.
read_kit_dir() {
  node -e 'const [g, h, a, d] = process.argv.slice(1); process.stdout.write(require(g).loadScratchGuard().resolveKitDir(h, a, d).split("\\").join("/"))' "$HERE/spawn-guard.js" "$1" "$2" "$HERE"
}
HOOKS_DIR=$(read_kit_dir hooks scratch-guard.js) || exit 2
POLICY_DIR=$(read_kit_dir policy policy-mirror.js) || exit 2
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
# The native spelling of a directory: `pwd -W` where the shell is MSYS, so a drive letter reaches node.
read_native_dir() { (cd "$1" && { pwd -W 2>/dev/null || pwd; }); }
pass=0; fail=0

R="$TMP/r"; RK="$R/kits/roles"; PK="$R/kits/policy"; mkdir -p "$R/.claude" "$R/.governance" "$RK" "$R/kits/hooks" "$TMP/s/subagents"
cp "$HERE/answered-calls.js" "$HERE/spawn-guard.js" "$HERE/messages.json" "$RK/"
cp "$HOOKS_DIR/scratch-guard.js" "$HOOKS_DIR/render-message.js" "$HOOKS_DIR/messages.json" "$R/kits/hooks/"
cp -R "$POLICY_DIR" "$PK"
HOOK="$RK/answered-calls.js"
RW=$(read_native_dir "$R"); SW=$(read_native_dir "$TMP")
LOG="$R/.git/gov/answered-calls/s1.jsonl"
git -C "$R" init -q -b main
printf 'l%s\n' 1 2 3 4 5 6 7 8 9 > "$R/a.txt"; cp "$R/a.txt" "$R/b.txt"
seq 1 30 > "$R/GUIDE.md"
INDEX='{"harnesses": [], "roles": {"gov-builder": {"writes": "product", "agent": true, "verifies": []}}}'
printf '%s\n' "$INDEX" > "$R/.claude/roles.json"
# Commits everything in the fixture under the message $1.
write_commit() {
  git -C "$R" add -A
  git -C "$R" -c user.name=fixture -c user.email=fixture@fixture.invalid -c commit.gpgsign=false commit -qm "$1" --no-verify --allow-empty
}
# Commits the policy file holding roles.answered-calls = $1, or none with no $1, then the policy kit's mirror of that
# commit. Without the mirror each policy read asks the kit's python three times, too near the hook's bound on a busy node.
write_policy() {
  rm -f "$R/.governance/policy.toml"
  [ -z "${1:-}" ] || printf 'roles.answered-calls = "%s"\n' "$1" > "$R/.governance/policy.toml"
  write_commit "policy ${1:-default}"
  (cd "$R" && "$PY" -B "$PK/policy.py" mirror --write) > /dev/null || { echo "answered-calls.test: the policy mirror was not written"; exit 2; }
  write_commit mirror
}
write_policy
# The agent transcript whose first record is a work order for role $1 with the body $2; $3 = bare leaves its marker out.
write_order() {
  node -e '
const [file, role, body, bare] = process.argv.slice(1)
const mark = `<!-- gov:handoff role=${role} build=bFix unit=TOOL-bFix-1 item=item.build.unit-pass path=memory/x.md role-sha=0123456789ab task-sha=0123456789ab -->\n\n`
require("fs").writeFileSync(file, JSON.stringify({ type: "user", message: { role: "user", content: (bare ? "" : mark) + "## Task\n\n" + body } }) + "\n")' \
    "$SW/s/subagents/agent-a1.jsonl" "$1" "$2" "${3:-}"
}
render_block() { printf '### input:%s\n\n<!-- gov:fact key=%s class=witnessed -->\n\n```\nx\n```\n' "$1" "$2"; }
# Pipes a payload of <agent_type> <tool> <input json> to the hook under AI_AGENT=$CLI, over a cleared record, setting
# RC, ERR and REC, the record file's text.
CLI=claude-code_2-1-292_agent
run_call() {
  rm -f "$LOG"
  node -e '
const [tp, cwd, type, tool, input] = process.argv.slice(1)
const d = { session_id: "s1", agent_id: "a1", transcript_path: tp, cwd, hook_event_name: "PreToolUse", tool_name: tool, tool_input: JSON.parse(input) }
if (type) d.agent_type = type
process.stdout.write(JSON.stringify(d))' "$SW/s.jsonl" "$RW" "$1" "$2" "$3" > "$TMP/payload"
  AI_AGENT=$CLI node "$HOOK" < "$TMP/payload" 2> "$TMP/err" > /dev/null; RC=$?
  ERR=$(<"$TMP/err"); REC=""; [ ! -f "$LOG" ] || REC=$(<"$LOG")
}
# <name> <exit> <verdict recorded, or - for no record> [<a text stderr holds, or - for an empty stderr>]
check_call() {
  local ok=1
  [ "$RC" = "$2" ] || ok=0
  if [ "$3" = - ]; then [ -z "$REC" ] || ok=0; else [[ $REC == *"\"verdict\":\"$3\""* && $REC != *$'\n'* ]] || ok=0; fi
  case "${4:-}" in '') ;; -) [ -z "$ERR" ] || ok=0 ;; *) [[ $ERR == *"$4"* ]] || ok=0 ;; esac
  if [ "$ok" = 1 ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $1: rc $RC, stderr '$ERR', record '$REC'"; fi
}

BLOB=$(git -C "$R" hash-object a.txt); KEY="blob:a.txt@${BLOB:0:12}:1-5"
READ23="{\"file_path\": \"$RW/a.txt\", \"offset\": 2, \"limit\": 2}"

# ---- AC1: a read inside a handed range is refused, naming the block and the key, and recorded.
write_order gov-builder "$(render_block spec "$KEY")"
run_call gov-builder Read "$READ23"
check_call "AC1: a read inside a handed range is refused naming its block" 2 refused '### input:spec'
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "$fail" = 0 ] && echo "PASS ($pass assertions)" || echo "FAIL ($pass assertions)"; [ "$fail" = 0 ] && exit 0; exit 1; fi
check_call "AC1: ...and its key, under the declared rule" 2 refused "$KEY"$'\n''rule — answered-call'
# ---- AC8: the library reads that record, counts a line that is none, and refuses an id that leaves the folder.
OUT=$("$PY" -B -c '
import sys
sys.path.insert(0, sys.argv[1])
import roles_lib as lib
rows, bad = lib.read_answered_calls(sys.argv[2], "s1")
print(len(rows), sorted(rows[0]) == sorted(lib.ANSWERED_CALL_FIELDS), bad, lib.read_answered_calls(sys.argv[2], "none"))
with open(sys.argv[3], "a", encoding="utf-8") as fh:
    fh.write("no json\n")
print(lib.read_answered_calls(sys.argv[2], "s1")[1])
try:
    lib.read_answered_calls(sys.argv[2], "../x")
except lib.RolesError as e:
    print("refused" if "{1,64}" in str(e) else e)' "$(read_native_dir "$HERE")" "$RW" "$RW/.git/gov/answered-calls/s1.jsonl" 2>&1); OUT=${OUT//$'\r'/}
if [ "$OUT" = $'1 True 0 None\n1\nrefused' ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL AC8: read_answered_calls printed '$OUT'"; fi
run_call gov-builder Bash '{"command": "sed -n 1,3p a.txt"}'
check_call "AC1: a one-command shell read of the range is refused too" 2 refused "$KEY"

# ---- AC3: a read the order does not cover, the main loop, an unnamed type and an order with no marker each run.
run_call gov-builder Read "{\"file_path\": \"$RW/a.txt\", \"offset\": 4, \"limit\": 6}"
check_call "AC3: a partial overlap runs" 0 - -
run_call gov-builder Read "{\"file_path\": \"$RW/b.txt\", \"offset\": 2, \"limit\": 2}"
check_call "AC3: another file runs" 0 - -
run_call "" Read "$READ23"
check_call "AC3: a payload with no agent_type runs" 0 - -
run_call general-purpose Read "$READ23"
check_call "AC3: a type the index does not name runs" 0 - -
write_order gov-builder "$(render_block spec "$KEY")" bare
run_call gov-builder Read "$READ23"
check_call "AC3: an order with no marker runs" 0 - -

# ---- FO73 S2, over FO23 and FO32: one work order whose blocks `handoff.py facts` cut in the fixture, one call for every
# `input:` slot a shipped role reads that an `--input` supplies, which `input:work-order` is not, and `input:code`. Under
# the repository's own rendered index each role then reads its `input:code` range: a verifier's read runs unrecorded, any
# other role's is refused. Each row of $TMP/pairs is one of three: `<slot> keyed -`, a slot the renderer keyed `blob:`;
# `<role> verifier -` or `<role> other -`; and `<role> group <entry>`, a group entry of its `subject-reads`.
SHIPPED="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/.claude/roles.json"
cp "$SHIPPED" "$R/.claude/roles.json"
mkdir -p "$R/memory/builds/bFix"; printf 'MEMORY_ROOT=memory\n' > "$R/.memory-tree.conf"
"$PY" -B -c '
import json, subprocess, sys
kit, repo, order = sys.argv[1:4]
sys.path.insert(0, kit)
import handoff, roles_lib as lib
sys.stdout.reconfigure(newline="\n")
roles = lib.load_roles(kit)
with open(repo + "/.claude/roles.json", encoding="utf-8") as fh:
    index = json.load(fh)["roles"]
read = {lib.parse_read_key(e)[0] for name in index for e in roles[name]["keys"]["reads"].split(",")}
argv = [sys.executable, "-B", kit + "/handoff.py", "facts", "--build", "bFix"]
for name in handoff.INPUT_NAMES:
    if name == handoff.CODE_INPUT or "input:" + name in read:
        argv += ["--input", "%s=%s" % (name, "a.txt" if name in handoff.PATH_INPUTS else "a typed value")]
facts = json.loads(subprocess.run(argv, cwd=repo, stdout=subprocess.PIPE, encoding="utf-8").stdout)
with open(order, "w", encoding="utf-8", newline="\n") as fh:
    for f in facts:
        fh.write("### %(name)s\n\n<!-- gov:fact key=%(key)s class=%(class)s -->\n\n%(text)s\n\n" % f)
for f in facts:
    if f["key"].startswith("blob:"):
        print(f["name"], "keyed -")
for name, entry in index.items():
    for group in (e for e in entry["subject-reads"] if "|" in e):
        print(name, "group", group)
    print(name, "verifier" if entry["verifies"] else "other", "-")' \
  "$(read_native_dir "$HERE")" "$RW" "$SW/order" > "$TMP/pairs" || : > "$TMP/pairs"
ORDER=""; [ ! -f "$TMP/order" ] || ORDER=$(<"$TMP/order")
keyed=""; ran=0; refused=0; groups=0; S_ROLE=""
while read -r -u 3 role kind slot; do
  if [ "$kind" = keyed ]; then keyed+="$role "; continue; fi
  if [ "$kind" = group ]; then
    # PLANTED, and no writer makes this state: `handoff.py` keys no `subject-reads` slot by lines, so these orders hold
    # the group rule until a renderer does, which the FO73 `keyed` row reds on. FO32 AC3: the order hands every member,
    # each its own line of a.txt and the first member last, so the entry's order and not the order's decides; and one
    # more hands the first member as text alone.
    groups=$((groups+1)); body=""
    IFS='|' read -r -a members <<< "$slot"
    for i in "${!members[@]}"; do
      block=$(render_block "${members[i]#input:}" "blob:a.txt@${BLOB:0:12}:$((i+1))-$((i+1))"); body="$block"$'\n\n'"$body"
    done
    write_order "$role" "$body"
    for i in "${!members[@]}"; do
      run_call "$role" Read "{\"file_path\": \"$RW/a.txt\", \"offset\": $((i+1)), \"limit\": 1}"
      if [ "$i" = 0 ]; then check_call "FO32: $role runs its read under ${members[i]}, the first of $slot handed" 0 - -
      else check_call "FO32: $role is refused its read under ${members[i]}, a later member of $slot" 2 refused "### ${members[i]}"$'\n'; fi
    done
    write_order "$role" "### ${members[0]}"$'\n\ntext\n\n'"$block"
    run_call "$role" Read "{\"file_path\": \"$RW/a.txt\", \"offset\": ${#members[@]}, \"limit\": 1}"
    check_call "FO32: $role is refused it too where ${members[0]} is handed as text" 2 refused "### ${members[i]}"$'\n'
    continue
  fi
  write_order "$role" "$ORDER"
  run_call "$role" Read "$READ23"
  if [ "$kind" = verifier ]; then
    check_call "FO73: $role, a verifier, runs its read of the code its order hands" 0 - -
    [ "$RC" != 0 ] || ran=$((ran+1))
    S_ROLE=$role
  else
    check_call "FO73: $role, which verifies nothing, is refused it" 2 refused '### input:code'$'\n'
    [ "$RC" != 2 ] || refused=$((refused+1))
  fi
done 3< "$TMP/pairs"
# ---- The one slot the renderer keys by lines. RED once a second one is, when the `subject-reads` half of the exemption
# ---- has its producer and the planted group rows above give way to that renderer's own orders.
if [ "$keyed" = 'input:code ' ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL FO73: the renderer keyed '$keyed' by lines, not input:code alone"; fi
# The arm's own floor: a verifier that ran, a role that was refused, a `blob:` key on `input:code` and a group.
if [ "$ran" -gt 0 ] && [ "$refused" -gt 0 ] && [[ $ORDER == *$'### input:code\n\n<!-- gov:fact key=blob:'* ]] && [ "$groups" -gt 0 ]; then pass=$((pass+1)); else
  fail=$((fail+1)); echo "FAIL FO73: $ran verifiers ran, $refused roles were refused and $groups groups were planted, over the order '$ORDER'"; fi
# ---- FO23 AC3: a verifier's entry with no `subject-reads` still reads its code again, and one whose `verifies` is
# ---- emptied is refused it (FO73). A `subject-reads` that is no list of strings is a broken index, the loader's to
# ---- name (TOOL-dFurnishedOrders-37 S35), so it is a recorded failure as AC5's are and the call is admitted below
# ---- 2.1.295.
write_order "$S_ROLE" "$ORDER"
for shape in absent unverified string mixed; do
  node -e '
const [from, to, role, shape] = process.argv.slice(1)
const fs = require("fs")
const d = JSON.parse(fs.readFileSync(from, "utf8"))
if (shape === "unverified") d.roles[role].verifies = []
else d.roles[role]["subject-reads"] = { absent: undefined, string: "input:diff", mixed: ["input:diff", 1] }[shape]
fs.writeFileSync(to, JSON.stringify(d) + "\n")' "$SHIPPED" "$RW/.claude/roles.json" "$S_ROLE" "$shape"
  run_call "$S_ROLE" Read "$READ23"
  case "$shape" in
    absent) check_call "FO23 AC3: $S_ROLE with its subject-reads absent runs its read of the code" 0 - - ;;
    unverified) check_call "FO73: $S_ROLE with its verifies emptied is refused the code" 2 refused '### input:code'$'\n' ;;
    *) check_call "FO37 AC14: $S_ROLE with its subject-reads $shape is a broken index naming the key" 0 hook-failed "$S_ROLE's subject-reads is not a list of strings" ;;
  esac
done
printf '%s\n' "$INDEX" > "$R/.claude/roles.json"

# ---- AC4: the two other values of the key.
write_order gov-builder "$(render_block spec "$KEY")"
write_policy warn
run_call gov-builder Read "$READ23"
check_call "AC4: warn runs the call, naming the key on stderr" 0 warned "$KEY"
write_policy record
run_call gov-builder Read "$READ23"
check_call "AC4: record runs the call and says nothing" 0 recorded -
write_policy

# ---- AC5: a broken role index is a recorded failure, open below 2.1.295 and exit 1 from it, in both spellings.
printf '{' > "$R/.claude/roles.json"
CLI=claude-code_2.1.292_x; run_call gov-builder Read "$READ23"
check_call "AC5: a broken index below 2.1.295 admits the call on record" 0 hook-failed 'is not JSON'
CLI=claude-code_2.1.308_x; run_call gov-builder Read "$READ23"
check_call "AC5: ...and at 2.1.308 exits 1 on record" 1 hook-failed 'is not JSON'
CLI=claude-code_2-1-295_agent; run_call gov-builder Read "$READ23"
check_call "AC5: ...and at 2.1.295, dashes as AI_AGENT spells it, too" 1 hook-failed
CLI=""; run_call gov-builder Read "$READ23"
check_call "AC5: ...and with no version readable admits the call on record" 0 hook-failed
CLI=claude-code_2-1-292_agent
printf '%s\n' "$INDEX" > "$R/.claude/roles.json"

# ---- AC6: a handed state value is refused while it holds, and the command runs once it moved.
HEAD_KEY=$(node -e '
const h = (v) => require("crypto").createHash("sha256").update(v).digest("hex").slice(0, 12)
const out = require("child_process").execFileSync("git", ["rev-parse", "HEAD"], { cwd: process.argv[1] })
process.stdout.write(`cmd:${h("git\0rev-parse\0HEAD")}:${h(out)}`)' "$RW")
write_order gov-builder "$(render_block question "$HEAD_KEY")"
run_call gov-builder Bash '{"command": "git rev-parse HEAD"}'
check_call "AC6: a state command whose handed value holds is refused" 2 refused "$HEAD_KEY"
run_call gov-builder Bash '{"command": "GIT_DIR=other git rev-parse HEAD"}'
check_call "AC6: ...one run under an assignment is another command, and runs" 0 - -
write_commit moved
run_call gov-builder Bash '{"command": "git rev-parse HEAD"}'
check_call "AC6: ...and it runs once a commit moved HEAD" 0 - -

# ---- AC7: a whole method document whose slice is handed.
GUIDE="{\"file_path\": \"$RW/GUIDE.md\"}"
write_order gov-builder $'### Method slices\n\n#### doc.guide#ten — GUIDE.md:10-20\n\ntext\n'
run_call gov-builder Read "$GUIDE"
check_call "AC7: a whole read of a document whose slice is handed is refused naming its tag" 2 refused 'doc.guide#ten'
run_call gov-builder Read "{\"file_path\": \"$RW/GUIDE.md\", \"offset\": 1, \"limit\": 5}"
check_call "AC7: ...and a read of a range of it runs" 0 - -
write_order gov-builder $'### Method slices\n\n- `doc.guide#ten` — `GUIDE.md` lines 10-20\n'
run_call gov-builder Read "$GUIDE"
check_call "AC7: ...and the pointer form answers nothing" 0 - -

# ---- FO29 AC15: with no hooks kit in the tree the read runs under a version that fails closed, one stderr line naming
# the kit; a guard that is there and throws on load is still a failure, exit 1. Last, since it takes the kit away.
CLI=claude-code_2-1-308_agent
HK="$R/kits/hooks"
printf 'throw new Error("planted")\n' > "$HK/scratch-guard.js"
run_call gov-builder Read "$READ23"
check_call "FO29 AC15: a scratch-guard.js that throws on load is a hook failure" 1 - 'hook-failed — planted'
rm -rf "$HK"
run_call gov-builder Read "$READ23"
[[ $ERR != *$'\n'* ]] || ERR="more than one line"
check_call "FO29 AC15: a tree with no hooks kit judges nothing and names it" 0 - 'answered-calls: no hooks kit'

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count: one per typed check_call, the four FO23 AC3 shapes, AC8's,
# the FO73 `keyed` row's and the FO73 floor's. The FO73 roles and FO32 groups are not in it: the index sets their count,
# and that floor row holds them.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=29
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
