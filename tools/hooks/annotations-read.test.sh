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

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count. 17 = the suite as TOOL-dLinkedLibrary-7 landed
# it: 9 AC4 assertions and 8 AC5 assertions; 18 with TOOL-dLinkedLibrary-52's AC23 arm; 40 with the 22 of
# TOOL-dLightToll-6's kept-answer arms; 43 with its 3 AC9 assertions, the answer kept under `gov/`.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=43
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
