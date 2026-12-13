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

# The native spelling of a directory: `pwd -W` where the shell is MSYS, so a drive letter reaches node.
read_native_dir() { (cd "$1" && { pwd -W 2>/dev/null || pwd; }); }
# A fixture repository at $1 whose committed policy sets annotations.grammar to $2, holding one note.
build_fixture() {
  mkdir -p "$1/src" "$1/.governance"
  git -C "$1" init -q
  printf 'annotations.grammar = "%s"\n' "$2" > "$1/.governance/policy.toml"
  printf '# gov%snote feature.alpha — the alpha note → layer.memory\ndef alpha():\n    return 1\n' ":" > "$1/src/a.py"
  git -C "$1" add -A
  git -C "$1" -c user.name=fixture -c user.email=fixture@fixture.invalid -c commit.gpgsign=false commit -qm init --no-verify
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
  if [ "$RC" = 0 ] && printf '%s' "$OUT" | grep -qF 'src/a.py · line 1 · feature.alpha · the alpha note → layer.memory' \
    && printf '%s' "$OUT" | grep -qF '"hookEventName":"PostToolUse"'; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL $1: rc $RC, out '$OUT'"; fi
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

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count. 17 = the suite as TOOL-dLinkedLibrary-7 landed
# it: 9 AC4 assertions and 8 AC5 assertions; 18 with TOOL-dLinkedLibrary-52's AC23 arm.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=18
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
