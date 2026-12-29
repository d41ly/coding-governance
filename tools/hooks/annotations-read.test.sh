#!/usr/bin/env bash
# Runnable check for annotations-read.js — the PostToolUse hook that pushes a read file's code notes
# under `annotations.grammar = "pushed-at-read"` (TOOL-dLinkedLibrary-7 S3, S5). Run:
# bash annotations-read.test.sh, from any directory   (exit 0 = all pass)
#
# WHAT THIS FILE DOES NOT CHECK: that the hook is WIRED (check-wiring.sh owns that), that the harness
# delivers `additionalContext` to the model (a payload here is built by hand), a `git show` or `cd`
# re-rooting beyond the one arm below, or the 2,048-byte cap's cut.
#
# EVERY ARM RUNS AGAINST A FIXTURE REPOSITORY under the suite's own temp dir, its policy file committed,
# since the policy read is the landed revision's. The arms needing another kit layout run a STAGED copy
# of the hook beside scratch-guard.js, with the memory-tree and policy kits copied or left out.
set -u
HERE=.; [[ $0 == */* ]] && HERE=${0%/*}
HERE="$(cd "$HERE" && pwd)"
HOOK="$HERE/annotations-read.js"
command -v node >/dev/null 2>&1 || { echo "annotations-read.test: node is not on PATH"; exit 2; }
for f in "$HOOK" "$HERE/scratch-guard.js"; do
  [ -f "$f" ] || { echo "annotations-read.test: $f is absent, so no arm could reach its subject"; exit 2; }
done
# <home> <anchor>: the sibling kit's directory, found by the hook's own reader (scratch-guard.js
# resolveKitDir), so no kit path is spelled here; it exits non-zero naming where it looked.
read_kit_dir() {
  node -e 'const [g, h, a, d] = process.argv.slice(1); process.stdout.write(require(g).resolveKitDir(h, a, d).split("\\").join("/"))' "$HERE/scratch-guard.js" "$1" "$2" "$HERE"
}
MT_DIR=$(read_kit_dir memory-tree annotations.sh) || exit 2
POLICY_DIR=$(read_kit_dir policy policy-mirror.js) || exit 2
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
pass=0; fail=0
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR
unset GOV_REMOTE GOV_DEFAULT_BRANCH   # each chooses the landed revision, which every fixture decides for itself

# The native spelling of a directory: `pwd -W` where the shell is MSYS, so a drive letter reaches node.
read_native_dir() { (cd "$1" && { pwd -W 2>/dev/null || pwd; }); }
# Commits, in the repository $1, a policy file setting annotations.grammar to $2.
set_grammar() {
  printf 'annotations.grammar = "%s"\n' "$2" > "$1/.governance/policy.toml"
  git -C "$1" add -A
  git -C "$1" -c user.name=fixture -c user.email=fixture@fixture.invalid -c commit.gpgsign=false commit -qm "$2" --no-verify
}
# A fixture repository at $1 whose committed policy sets annotations.grammar to $2, holding one note. Its
# branch is named, because the landed revision of a clone with no remote is `main` (TOOL-dLightToll-6 S6).
build_fixture() {
  mkdir -p "$1/src" "$1/.governance"
  git -C "$1" init -q -b main
  printf '# gov%snote feature.alpha — the alpha note → layer.memory\ndef alpha():\n    return 1\n' ":" > "$1/src/a.py"
  set_grammar "$1" "$2"
}
# One PostToolUse payload: <tool> <input key> <input value> <cwd> <session id>.
build_payload() {
  node -e 'const [t, k, v, cwd, sid] = process.argv.slice(1); process.stdout.write(JSON.stringify({ tool_name: t, tool_input: { [k]: v }, cwd, session_id: sid, hook_event_name: "PostToolUse" }))' "$@"
}
# Runs <hook> over <payload>, setting OUT, RC and MS, the wall time in milliseconds.
run_hook() {
  local t0; t0=$(date +%s%N)
  OUT=$(printf '%s' "$2" | node "$1" 2>/dev/null); RC=$?
  MS=$(( ($(date +%s%N) - t0) / 1000000 ))
}
check_pushed() { # <name>: OUT holds the note row and the PostToolUse channel, RC 0
  if [ "$RC" = 0 ] && [[ $OUT == *'src/a.py · line 1 · feature.alpha · the alpha note → layer.memory'* ]] \
    && [[ $OUT == *'"hookEventName":"PostToolUse"'* ]]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $1: rc $RC, out '$OUT'"; fi
}
check_silent() { # <name>: OUT empty, RC 0
  if [ "$RC" = 0 ] && [ -z "$OUT" ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $1: rc $RC, out '$OUT'"; fi
}
check_true() { # <name> <command...>
  local name=$1; shift
  if "$@"; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $name"; fi
}

F="$TMP/pushed"; build_fixture "$F" pushed-at-read
FW=$(read_native_dir "$F")
DRIVE=${FW//\//\\}

# ---- AC4: a shell read, a PowerShell read by its drive-letter path and a Read each push once a session.
run_hook "$HOOK" "$(build_payload Bash command 'sed -n 1,40p src/a.py' "$FW" s-bash)"
check_pushed "AC4: a Bash sed -n read of a noted file pushes its note row"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
run_hook "$HOOK" "$(build_payload Bash command 'sed -n 1,40p src/a.py' "$FW" s-bash)"
check_silent "AC4: the same read again in that session pushes nothing"
check_true "AC4 liveness: the session's list names the pushed path" grep -qxF src/a.py "$F/.git/annotations/pushed-s-bash.txt"
run_hook "$HOOK" "$(build_payload PowerShell command "Get-Content $DRIVE\\src\\a.py -TotalCount 5" "$FW" s-ps)"
check_pushed "AC4: a PowerShell Get-Content naming the file by its drive-letter path pushes its note row"
run_hook "$HOOK" "$(build_payload PowerShell command "Get-Content $DRIVE\\src\\a.py -TotalCount 5" "$FW" s-ps)"
check_silent "AC4: the same PowerShell read again pushes nothing"
run_hook "$HOOK" "$(build_payload Read file_path "$FW/src/a.py" "$FW" s-read)"
check_pushed "AC4: a Read of the file pushes its note row"
run_hook "$HOOK" "$(build_payload Read file_path "$FW/src/a.py" "$FW" s-read)"
check_silent "AC4: the same Read again pushes nothing"
run_hook "$HOOK" "$(build_payload Bash command 'cd src && cat a.py' "$FW" s-cd)"
check_pushed "AC4: a cd re-roots the cat after it onto the noted file"
# TOOL-dLinkedLibrary-52 AC23: a Grep with no path reads its working directory, here the repository's toplevel.
run_hook "$HOOK" "$(build_payload Grep pattern alpha "$FW" s-grep)"
check_pushed "AC23: a pathless Grep in the repository pushes the note of the directory it searched"
run_hook "$HOOK" "$(build_payload Bash command 'grep -n alpha README.md src/missing.py' "$FW" s-none)"
check_silent "AC4 liveness: a read naming no existing file under the repository pushes nothing"

# ---- AC5: another value, a launcher past its bound, and no policy kit each push nothing and exit 0.
V="$TMP/voluntary"; build_fixture "$V" voluntary
VW=$(read_native_dir "$V")
run_hook "$HOOK" "$(build_payload Bash command 'sed -n 1,40p src/a.py' "$VW" v-bash)"
check_silent "AC5: under voluntary a Bash read pushes nothing"
run_hook "$HOOK" "$(build_payload Read file_path "$VW/src/a.py" "$VW" v-read)"
check_silent "AC5: under voluntary a Read pushes nothing"

# The staged layout keeps each kit's own directory name, read off its resolved path, never spelled.
S="$TMP/staged"; S_HOOKS="$S/${HERE##*/}"; S_MT="$S/${MT_DIR##*/}"; S_POLICY="$S/${POLICY_DIR##*/}"
mkdir -p "$S_HOOKS"
cp "$HOOK" "$HERE/scratch-guard.js" "$S_HOOKS/"
cp -R "$MT_DIR" "$POLICY_DIR" "$S/"
SHOOK="$S_HOOKS/${HOOK##*/}"
run_hook "$SHOOK" "$(build_payload Read file_path "$FW/src/a.py" "$FW" st-live)"
check_pushed "AC5 liveness: the staged hook beside copied kits pushes, so each staged silence below is its case's"
MARK="$TMP/launcher-reached"
printf '#!/usr/bin/env bash\n: > "%s"\ncd / || exit 1\nsleep 20\necho "[]"\n' "$MARK" > "$S_MT/annotations.sh"
run_hook "$SHOOK" "$(build_payload Read file_path "$FW/src/a.py" "$FW" st-sleep)"
check_silent "AC5: a launcher sleeping past ANNOTATIONS_READ_BOUND_MS pushes nothing"
check_true "AC5: ...and the hook returns before the launcher's 20 s sleep ends (took ${MS} ms)" [ "$MS" -lt 20000 ]
check_true "AC5 liveness: ...the sleeping launcher was reached, so the bound was what cut it" [ -f "$MARK" ]
rm -rf "$S_POLICY"
run_hook "$SHOOK" "$(build_payload Read file_path "$FW/src/a.py" "$FW" st-absent)"
check_silent "AC5: with the policy kit absent the hook pushes nothing"
check_true "AC5: ...and returns inside the bound (took ${MS} ms)" [ "$MS" -lt 20000 ]

# ---- TOOL-dLightToll-6: the kept grammar answer. Labels name that unit's criteria. Each call has a session id of
# its own, since a path is pushed once a session. NOT CHECKED HERE: the config files an include or the system
# names, the policy kit's bytes, a moved HEAD, and the time a kept call takes.
# Runs the hook over a Read of the noted file: <session id> <the fixture's native directory>.
read_noted() { run_hook "$HOOK" "$(build_payload Read file_path "$2/src/a.py" "$2" "$1")"; }
# Prints the first kept grammar file of the repository $1, or nothing where none is kept.
read_kept_path() {
  local f
  for f in "$1"/.git/gov/annotations-grammar-*.json; do [ -f "$f" ] && { printf '%s' "$f"; return 0; }; done
}
K="$TMP/kept"; build_fixture "$K" pushed-at-read
KW=$(read_native_dir "$K")
read_noted k-cold "$KW"
check_pushed "dLightToll-6 AC2: a call with nothing kept reads the policy and pushes"
KEPT=$(read_kept_path "$K")
check_true "dLightToll-6 AC2: ...and keeps the answer" [ -n "$KEPT" ]
[ -n "$KEPT" ] || KEPT="$TMP/nothing-was-kept"
SOUND=$(cat "$KEPT" 2>/dev/null)
OTHER=${SOUND/pushed-at-read/voluntary}
printf '%s\n' "$OTHER" > "$KEPT"
read_noted k-kept "$KW"
check_silent "dLightToll-6 AC2: a kept value rewritten in place under its key is the answer"
i=0
for ITEM in '{"key":"0000000000000000000000000000000000000000",'"${OTHER#*,}" "${OTHER/key/was}" "${SOUND:0:$((${#SOUND} / 2))}"; do
  i=$((i+1)); printf '%s\n' "$ITEM" > "$KEPT"
  read_noted "k-miss-$i" "$KW"
  check_pushed "dLightToll-6 AC3: unsound item $i of another key, no key and a cut item is a miss"
  check_true "dLightToll-6 AC3: ...and unsound item $i is replaced by a sound one" [ "$(cat "$KEPT" 2>/dev/null)" = "$SOUND" ]
done

PUSHED_AT=$(git -C "$K" rev-parse HEAD)
set_grammar "$K" voluntary
QUIET_AT=$(git -C "$K" rev-parse HEAD)
read_noted k-landed "$KW"
check_silent "dLightToll-6 AC4: a landed commit that changes the value is seen on the next call"
git -C "$K" update-ref refs/heads/main "$PUSHED_AT"
read_noted k-back "$KW"
check_pushed "dLightToll-6 AC4: the landed ref moved back is seen on the next call"
git -C "$K" update-ref refs/remotes/origin/main "$QUIET_AT"
git -C "$K" update-ref refs/remotes/origin/other "$QUIET_AT"
read_noted k-refs "$KW"
check_pushed "dLightToll-6 AC4 liveness: refs of a remote nobody configured do not change the answer"
git -C "$K" remote add origin "$KW"
read_noted k-remote "$KW"
check_silent "dLightToll-6 AC4: a remote added is seen on the next call, with no ref moved"
git -C "$K" update-ref refs/remotes/origin/main "$PUSHED_AT"
read_noted k-fetched "$KW"
check_pushed "dLightToll-6 AC4: a remote ref moved, as a fetch moves it, is seen on the next call"
export GOV_DEFAULT_BRANCH=other
read_noted k-branch "$KW"
unset GOV_DEFAULT_BRANCH
check_silent "dLightToll-6 AC4: GOV_DEFAULT_BRANCH naming a branch of another value is seen on the next call"

N="$TMP/trunk"; build_fixture "$N" pushed-at-read
git -C "$N" branch -m trunk
read_noted n-none "$(read_native_dir "$N")"
check_silent "dLightToll-6 AC5: with no landed branch the refused read pushes nothing"
check_true "dLightToll-6 AC5: ...and nothing is kept from it" [ -z "$(read_kept_path "$N")" ]

# Round one keeps `voluntary` for each worktree. Each kept value is then rewritten, so a push in round two can
# only come from the calling worktree's own file.
M="$TMP/main-tree"; build_fixture "$M" voluntary
for W in one two; do
  git -C "$M" worktree add -q -b "$W" "$TMP/$W"
  read_noted "w-$W-1" "$(read_native_dir "$TMP/$W")"
  check_silent "dLightToll-6 AC6: worktree $W, read for the first time, pushes nothing under voluntary"
done
KEPT_FILES=("$M"/.git/gov/annotations-grammar-*.json)
check_true "dLightToll-6 AC6: two worktrees keep two files" [ "${#KEPT_FILES[@]}" = 2 ]
for KEPT in "${KEPT_FILES[@]}"; do
  [ -f "$KEPT" ] || continue
  SOUND=$(cat "$KEPT"); printf '%s\n' "${SOUND/voluntary/pushed-at-read}" > "$KEPT"
done
for W in one two; do
  read_noted "w-$W-2" "$(read_native_dir "$TMP/$W")"
  check_pushed "dLightToll-6 AC6: worktree $W, called in turn with the other, is answered from its own file"
done

# The common dir is shared by every worktree, and a branch's record-kinds reds a top-level entry it homes nothing
# for; `gov/` is homed on every branch, `annotations/` is not, and under `voluntary` no pushed list is written.
V="$TMP/gov-home"; build_fixture "$V" voluntary
read_noted v-one "$(read_native_dir "$V")"
check_silent "dLightToll-6 AC9: one call under voluntary pushes nothing"
check_true "dLightToll-6 AC9: ...keeps its answer in the common dir's gov folder" [ -n "$(read_kept_path "$V")" ]
check_true "dLightToll-6 AC9: ...and creates no annotations entry in the common dir" [ ! -e "$V/.git/annotations" ]

# ---- TOOL-aSparedStart-2: which refs the key holds, and the item a started read leaves. Labels name that unit's
# criteria, M1, M2, M3 and L1 the findings of its build's first diff review, and round 2 M1 the second's. NOT CHECKED
# HERE: a run killed during the config listing, two calls at once but for one that runs whole within the other's read,
# a rename that fails, a reftable clone, and the time a kept call takes.
# Rewrites the kept value of the repository $1 in place to the grammar's other value, so the next call's output
# shows whether the file or the policy answered.
set_other_value() {
  local f s
  f=$(read_kept_path "$1"); s=$(<"$f")
  case "$s" in *pushed-at-read*) s=${s/pushed-at-read/voluntary} ;; *) s=${s/voluntary/pushed-at-read} ;; esac
  printf '%s\n' "$s" > "$f"
}
R="$TMP/refs"; build_fixture "$R" pushed-at-read
RW=$(read_native_dir "$R")
PUSHED_AT=$(git -C "$R" rev-parse HEAD)
set_grammar "$R" voluntary
QUIET_AT=$(git -C "$R" rev-parse HEAD)
git -C "$R" remote add origin "$RW"
git -C "$R" update-ref refs/remotes/origin/main "$PUSHED_AT"
git -C "$R" update-ref refs/remotes/origin/topic "$PUSHED_AT"
read_noted r-cold "$RW"
check_pushed "aSparedStart-2 AC1 liveness: with nothing kept the policy at the remote's main answers"
set_other_value "$R"
git -C "$R" update-ref refs/remotes/origin/topic "$QUIET_AT"
read_noted r-topic "$RW"
check_silent "aSparedStart-2 AC1: a move of another remote branch leaves the kept answer"
git -C "$R" update-ref refs/remotes/origin/other "$QUIET_AT"
read_noted r-other "$RW"
check_silent "aSparedStart-2 AC1: a new remote branch leaves the kept answer"
git -C "$R" update-ref refs/heads/main "$PUSHED_AT"
read_noted r-local "$RW"
check_silent "aSparedStart-2 AC1: a move of the local main beside a remote leaves the kept answer"
git -C "$R" pack-refs --all
read_noted r-pack "$RW"
check_silent "aSparedStart-2 AC1: packing the refs moves no value, so it leaves the kept answer"

rm -f "$R"/.git/gov/annotations-grammar-*.json
read_noted r-again "$RW"
check_pushed "aSparedStart-2 AC2 liveness: the remote's main answers again once the rewritten item is gone"
git -C "$R" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/topic
read_noted r-head "$RW"
check_silent "aSparedStart-2 AC2: the remote's HEAD pointed at a branch of another value is seen on the next call"
git -C "$R" update-ref refs/remotes/origin/topic "$PUSHED_AT"
read_noted r-target "$RW"
check_pushed "aSparedStart-2 AC2: a move of the branch the remote's HEAD names is seen on the next call"
# Every ref packed but one loose branch of a second remote, whose value never moves: a key that left the packed refs
# out would still hold that one, and would match after the packed landed ref moved.
for W in PUSHED_AT QUIET_AT; do
  git -C "$R" update-ref refs/remotes/origin/topic "${!W}"
  git -C "$R" update-ref refs/remotes/spare/main "$QUIET_AT"
  git -C "$R" pack-refs --all
  git -C "$R" update-ref -d refs/remotes/spare/main
  git -C "$R" update-ref refs/remotes/spare/main "$QUIET_AT"
  read_noted "r-packed-$W" "$RW"
  case "$W" in
    PUSHED_AT) check_pushed "aSparedStart-2 AC2 liveness: the landed ref, packed, answers" ;;
    *) check_silent "aSparedStart-2 AC2: a landed ref moved and packed before the call is seen on the next call" ;;
  esac
done

# ---- TOOL-aNamedLanding-1: main declares `land`, so the policy is read at the remote's land while the remote's HEAD
# still names main, whose own value is the other one. Red where the key holds no ref of land: its move then leaves the
# rewritten item standing.
X="$TMP/declared"; build_fixture "$X" pushed-at-read
XW=$(read_native_dir "$X")
printf 'land\n' > "$X/.governance/landing-branch"; set_grammar "$X" pushed-at-read
PUSHED_AT=$(git -C "$X" rev-parse HEAD)
set_grammar "$X" voluntary
QUIET_AT=$(git -C "$X" rev-parse HEAD)
git -C "$X" remote add origin "$XW"
for W in main land topic; do git -C "$X" update-ref "refs/remotes/origin/$W" "$PUSHED_AT"; done
git -C "$X" update-ref refs/remotes/origin/main "$QUIET_AT"
git -C "$X" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
read_noted x-cold "$XW"
check_pushed "aNamedLanding-1 liveness: with nothing kept the policy at the declared branch answers"
set_other_value "$X"
git -C "$X" update-ref refs/remotes/origin/topic "$QUIET_AT"
read_noted x-topic "$XW"
check_silent "aNamedLanding-1: a move of an unrelated branch leaves the kept answer"
git -C "$X" update-ref refs/remotes/origin/land "$PUSHED_AT~1"
read_noted x-land "$XW"
check_pushed "aNamedLanding-1: a move of the declared branch is a fresh read"

# A replaced landed commit moves no ref the key holds but its own under refs/replace. The second replacement is packed
# before the next call, so only the packed read can show it.
for W in loose packed; do
  git -C "$R" replace "$QUIET_AT" "$PUSHED_AT"
  [ "$W" = loose ] || git -C "$R" pack-refs --all
  read_noted "r-replace-$W" "$RW"
  check_pushed "aSparedStart-2 M3: a landed commit replaced by one of another value, $W, is seen on the next call"
  git -C "$R" replace -d "$QUIET_AT" >/dev/null
  read_noted "r-restored-$W" "$RW"
  check_silent "aSparedStart-2 M3: ...and so is that replacement, $W, taken away"
done

# The policy kit of this stage counts each read outside itself, then answers or throws where CUT_END says so, and
# else kills its own process, as the dispatcher kills a run at its budget. So every started item below is one a killed
# or refused run left; only its age is altered. Before that end it moves refs/heads/main to CUT_MOVE where that is
# set, and runs the hook once more, whole and with an answer, over the payload CUT_SECOND where that is.
C="$TMP/cut"; CHOOK="$C/${HERE##*/}/${HOOK##*/}"; C_POLICY="$C/${POLICY_DIR##*/}"
mkdir -p "${CHOOK%/*}" "$C_POLICY"
cp "$HOOK" "$HERE/scratch-guard.js" "${CHOOK%/*}/"
printf '%s\n' 'exports.readPolicy = (key, { repo }) => {' \
  '  const { execFileSync } = require("child_process"), { CUT_MOVE, CUT_SECOND } = process.env' \
  '  require("fs").appendFileSync(process.env.CUT_READS, "read\n")' \
  '  if (CUT_MOVE) execFileSync("git", ["update-ref", "refs/heads/main", CUT_MOVE], { cwd: repo })' \
  '  if (CUT_SECOND) execFileSync(process.execPath, [process.argv[1]], { input: CUT_SECOND, env: { ...process.env, CUT_MOVE: "", CUT_SECOND: "" } })' \
  '  if (process.env.CUT_END === "answer") return { value: "voluntary" }' \
  '  if (process.env.CUT_END === "refuse") throw new Error("policy: refused")' \
  '  process.kill(process.pid, "SIGKILL")' \
  '}' > "$C_POLICY/policy-mirror.js"
D="$TMP/held"; build_fixture "$D" pushed-at-read
DW=$(read_native_dir "$D")
# Runs the stage's hook over a Read of the noted file, under the session id $1.
read_cut() { CUT_READS="$TMP/cut-reads" run_hook "$CHOOK" "$(build_payload Read file_path "$DW/src/a.py" "$DW" "$1")"; }
# Asserts, under the name $1, that the stage's policy was read $2 times in all.
check_reads() {
  local lines=()
  [ -f "$TMP/cut-reads" ] && mapfile -t lines < "$TMP/cut-reads"
  if [ "${#lines[@]}" = "$2" ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $1: ${#lines[@]} policy reads, expected $2"; fi
}
# Adds $1 milliseconds to the start time in the item the killed run left.
set_started() {
  local f s
  f=$(read_kept_path "$D"); s=$(<"$f")
  [[ $s =~ \"started\":([0-9]+) ]] && printf '%s\n' "${s/${BASH_REMATCH[1]}/$((BASH_REMATCH[1] + $1))}" > "$f"
}
read_cut c-killed
check_reads "aSparedStart-2 AC3 liveness: the first call reaches the policy, which kills it" 1
read_cut c-held
check_silent "aSparedStart-2 AC3: a call inside the hold is silent"
check_reads "aSparedStart-2 AC3: ...and reads no policy" 1
set_started -200000
read_cut c-young
check_reads "aSparedStart-2 AC4: an item 200 s old still holds" 1
set_started -100001
read_cut c-expired
check_reads "aSparedStart-2 AC4: an item 300001 ms old is a miss" 2
set_started 3600000
read_cut c-ahead
check_reads "aSparedStart-2 AC4: an item started an hour ahead is a miss" 3
set_grammar "$D" voluntary
read_cut c-landed
check_reads "aSparedStart-2 AC4: a landed commit ends the hold" 4

# Starts the stage again with nothing kept and no read counted.
remove_cut() { rm -f "$TMP/cut-reads" "$D"/.git/gov/annotations-grammar-*.json; }
remove_cut
CUT_END=refuse read_cut l-refused
check_silent "aSparedStart-2 L1: a refused read ends in silence with exit 0"
CUT_END=refuse read_cut l-held
check_reads "aSparedStart-2 L1: a second call inside the hold of a refused read reads no policy" 1
set_started -300001
CUT_END=refuse read_cut l-expired
check_reads "aSparedStart-2 L1: a call past that hold reads it again" 2

# Two environments of one worktree: the answer of the first, then a read killed under another GOV_ variable.
remove_cut
CUT_END=answer read_cut m-first
GOV_FIXTURE=other read_cut m-killed
check_reads "aSparedStart-2 M2 liveness: a call under another environment reads the policy, which kills it" 2
check_true "aSparedStart-2 M2: ...and the answer kept under the first is still there" grep -qF '"value":"voluntary"' "$D"/.git/gov/annotations-grammar-*.json
read_cut m-again
check_reads "aSparedStart-2 M2: ...so the first environment's next call reads no policy" 2
GOV_FIXTURE=other read_cut m-held
check_reads "aSparedStart-2 M2: ...and a second call under the other is inside its own hold" 2

# The landed ref moves during a read that answers, so that call keeps nothing. In the first arm another call then runs
# whole within the same read and keeps its own answer; in the second arm there is none.
TIP=$(git -C "$D" rev-parse main)
BEFORE=$(git -C "$D" rev-parse main~1)
remove_cut
CUT_END=answer CUT_MOVE=$BEFORE CUT_SECOND=$(build_payload Read file_path "$DW/src/a.py" "$DW" o-second) read_cut o-first
check_reads "aSparedStart-2 round 2 M1 liveness: the ref moved, so the second call is outside the first one's hold" 2
check_true "aSparedStart-2 round 2 M1: ...and the answer it kept outlives the end of the first" grep -qF '"value":"voluntary"' "$D"/.git/gov/annotations-grammar-*.json
read_cut o-third
check_reads "aSparedStart-2 round 2 M1: ...so a third call reads no policy" 2
remove_cut
CUT_END=answer CUT_MOVE=$TIP read_cut o-alone
check_reads "aSparedStart-2 round 2 M1 liveness: a call with no other beside it reads the policy" 1
check_true "aSparedStart-2 round 2 M1: ...and its own started item goes where the ref moved" [ -z "$(read_kept_path "$D")" ]

# git's config listing fails and nothing else does, by a preload, since node starts no script as git on Windows.
printf '%s\n' 'const cp = require("child_process"), run = cp.spawnSync' \
  'cp.spawnSync = (cmd, args, options) => (cmd === "git" && args[0] === "config" && args.includes("--list") ? { status: 1, stdout: "" } : run(cmd, args, options))' > "$TMP/no-listing.js"
L="$TMP/unlisted"; build_fixture "$L" pushed-at-read
LW=$(read_native_dir "$L")
export NODE_OPTIONS="--require \"$(read_native_dir "$TMP")/no-listing.js\""
for W in first second; do
  read_noted "u-$W" "$LW"
  check_pushed "aSparedStart-2 M1: with no config listing and a policy that answers, the $W call pushes"
done
unset NODE_OPTIONS
check_true "aSparedStart-2 M1: ...and neither an answer nor a started item is left" [ -z "$(read_kept_path "$L")" ]

# Two states git can resolve and the key cannot name: the policy answers, and neither item is kept.
Y="$TMP/symbolic"; build_fixture "$Y" pushed-at-read
git -C "$Y" branch -m trunk
git -C "$Y" symbolic-ref refs/heads/main refs/heads/trunk
read_noted y-symbolic "$(read_native_dir "$Y")"
check_pushed "aSparedStart-2 AC5: a landed branch that is a symbolic ref is read through the policy"
check_true "aSparedStart-2 AC5: ...and nothing is kept from it" [ -z "$(read_kept_path "$Y")" ]
Z="$TMP/revision"; build_fixture "$Z" pushed-at-read
set_grammar "$Z" voluntary
export GOV_DEFAULT_BRANCH=main~1
read_noted z-revision "$(read_native_dir "$Z")"
unset GOV_DEFAULT_BRANCH
check_pushed "aSparedStart-2 AC5: a GOV_DEFAULT_BRANCH naming a revision and no ref is read through the policy"
check_true "aSparedStart-2 AC5: ...and nothing is kept from it" [ -z "$(read_kept_path "$Z")" ]

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count. 17 = the suite as TOOL-dLinkedLibrary-7 landed
# it: 9 AC4 assertions and 8 AC5 assertions; 18 with TOOL-dLinkedLibrary-52's AC23 arm; 40 with the 22 of
# TOOL-dLightToll-6's kept-answer arms; 43 with its 3 AC9 assertions, the answer kept under `gov/`.
# 64 with the 21 of TOOL-aSparedStart-2: 5 AC1, 5 AC2, 7 AC3 and AC4, and 4 AC5; 78 with the 14 of its fix pass:
# 4 M3, 3 L1, 4 M2 and 3 M1; 83 with the 5 of its second fix pass, round 2 M1. 86 with the 3 of
# TOOL-aNamedLanding-1's declared branch, counted off the block.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=86
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
