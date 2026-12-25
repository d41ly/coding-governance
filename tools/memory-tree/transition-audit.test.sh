#!/usr/bin/env bash
# transition-audit.test.sh — the arms for hygiene check 26 and its commit-time carrier.
#
#   bash <tool-root>/memory-tree/transition-audit.test.sh   # "PASS (n assertions)" + exit 0 = good — <tool-root> is `tools` here
#
# WHAT IT GRADES. `transition_audit.py` classifies MERGES by lineage, computes the delta of the
# shards-side parent, accounts each entry against a tree, and refuses. Every arm below builds a
# throwaway git repository, seeds this kit into it, writes a history
# whose shape is the question, and runs the real checker inside it. Nothing here re-implements the
# subject: a fixture that graded a re-implementation would grade the fixture.
#
# WHY IT IS A REPO-SUBJECT LEG AND NOT A HELD SELF-TEST. Its subject is this repository as much as
# it is the checker: one arm compares the tracked hook-named files under the hooks directory with
# `GOV_WIRING_HOOKS`, both ways, and that comparison goes stale with nobody editing the kit. So the
# leg's `subject` is `repo` and the suite itself is WITHHELD from adopters — an adopter's hook
# population is theirs, and this arm would red in their tree on arrival.
#
# WHAT IT DOES NOT GRADE, said out loud because a structural check reads as a semantic one. It never
# asserts the hygiene engine's OVERALL exit status over a fixture: a scratch tree is not a conforming
# memory tree and two dozen other checks have opinions about it. Where an arm needs the engine it
# greps for check 26's own line prefix, which is exactly the delegation being asserted. It does not
# grade the module's cost, and it does not reach the classes check 26 itself declares out of scope —
# a rebase or a squash that drops rows leaves no merge, and arm 6 pins that as absence rather than
# closing it.
#
# EVERY PATH IS DERIVED from this script's own location, never spelled: a hardcoded install prefix is
# wrong at every prefix but the one it assumed, which is the class this repo gates repo-wide.
#
# This file deliberately does NOT define `fail() {`: check-arms.py discovers any tracked *.sh that
# does and demands a sibling test for it, and a test-for-the-test is not a thing these arms need.
set -u
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
# ASK GIT for the repo-relative prefix; never subtract one path string from another. Under MSYS one
# directory has two spellings and the strip silently does not strip.
KIT_MT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$(dirname "$0")" rev-parse --show-prefix)"; KIT_MT="${KIT_MT%/}"
[ -n "$KIT_MT" ] || { echo "FAIL cannot derive this kit's own directory"; exit 2; }
TOOL_ROOT="$(dirname "$KIT_MT")"
KIT_LIB="$TOOL_ROOT/lib"
[ -f "$KIT_MT/id_grammar.py" ] || { echo "FAIL the id grammar is not in this kit at $KIT_MT/id_grammar.py, and check 26 keys every row through it — there is nothing to grade"; exit 2; }
# shellcheck source=/dev/null
. "$KIT_LIB/resolve-python.sh"
. "$KIT_LIB/refuse-wrong-shell.sh"
refuse_wrong_shell || exit 2
PY=$(resolve_python) || { echo "FAIL no usable python launcher"; exit 2; }
# THE PYTHON STATE EVERY ARM RUNS UNDER IS DECLARED, never inherited. The hosted runner has neither
# UTF-8 mode nor a bytecode opt-out; a node exporting either hid a red there. Without UTF-8 mode a
# Windows stdout takes the ANSI code page, so the producer's codec is graded by AC11. Bytecode off,
# because a `.pyc` written beside the fixture's kit aborts the F11 checkouts.
export PYTHONUTF8=0 PYTHONDONTWRITEBYTECODE=1
unset PYTHONIOENCODING
case "$("$PY" -c 'import sys; print(sys.stdout.encoding)' | tr -d '\r')" in
  utf-8|utf8|UTF-8) echo "transition-audit: this host's redirected stdout is UTF-8 anyway, so the codec dependency is UNGRADED here" ;;
esac

# RAISED 58 -> 62 with AC9b's four arms: the delta cache keyed by the declared inputs (review F10).
# RAISED 62 -> 64 with F11's two checkout-landed assertions.
# RAISED 64 -> 69 with F12's five red-fix block assertions (TOOL-dEarlyVerdict-1).
# RAISED 69 -> 71 with F12's two driver-refusal assertions (TOOL-dFurnishedOrders-63).
# RAISED 71 -> 82 with F10's blank-cutoff assertion and F12's ten routed-commits ones (TOOL-aLapsedWaiver-2).
# RAISED 82 -> 84 with F12's two for a missing kit and a missing python (TOOL-aLapsedWaiver-2, its closing review).
FLOOR_ASSERTIONS=84

TMP=$(mktemp -d) || exit 2
trap 'rm -rf "$TMP"' EXIT
n=0; st=0
ok()  { n=$((n+1)); }
bad() { echo "FAIL $1"; st=1; n=$((n+1)); }
has() { printf '%s' "$1" | grep -qF -- "$2"; }

# ------------------------------------------------------------------------------ fixture machinery
# ONE seeded template, copied per fixture. A `git init` is one process and a kit copy is fifty file
# writes; doing both per arm is the cost this harness would otherwise be.
SEED="$TMP/seed"
# THE FIXTURE MIRRORS THIS TREE'S OWN PREFIX, derived. A literal `tools/<kit>/` here would be
# a carried install-prefix spelling in a file adopters receive, and it would be wrong in any
# tree that installs the kits somewhere else.
mkdir -p "$SEED/$TOOL_ROOT" "$SEED/memory/backlog" "$SEED/memory/builds/aSeed" "$SEED/memory/project"
cp -r "$KIT_MT" "$SEED/$KIT_MT"
cp -r "$KIT_LIB" "$SEED/$KIT_LIB"
rm -rf "$SEED/$KIT_MT/__pycache__"
# The kit paths INSIDE a fixture, which every arm below runs the real checker through.
MOD="$KIT_MT/transition_audit.py"
ENGINE="$KIT_MT/check-memory-hygiene.sh"
printf '# the seed build\n' > "$SEED/memory/builds/aSeed/README.md"
printf '# decisions\n\n- TOOL-aSeed-9 - a decision\n' > "$SEED/memory/DECISIONS.md"

write_conf() { # $1 = repo dir, $2 = mode, [$3 = FAMILIES, $4 = DISCIPLINES] — default one family
  {
    printf 'MEMORY_ROOT=memory\n'
    printf 'DISCIPLINES="%s"\n' "${4:-tooling}"
    printf 'FAMILIES="%s"\n' "${3:-tooling:TOOL}"
    printf 'ROTATION_MODE="cut"\n'
    printf 'BACKLOG_MODE="%s"\n' "$2"
  } > "$1/.memory-tree.conf"
}

write_shard() { # $1 = repo dir, $2 = the text of row 1
  { printf '# TOOL backlog\n\n'
    printf -- '- TOOL-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 %s\n' "$2"
    printf -- '- TOOL-aSeed-2 \xc2\xb7 filed 2026-01-02 \xc2\xb7 the second ask\n'
  } > "$1/memory/backlog/TOOL.md"
}

write_relocated() { # $1 = repo dir, $2 = slug, $3 = id, $4 = sha
  mkdir -p "$1/memory/builds/$2"
  { printf '# %s\n\n## Asks\n\n' "$2"
    printf '## Dispositions\n\n'
    printf -- '- RELOCATED \xc2\xb7 %s \xc2\xb7 by %s \xc2\xb7 kept: carried forward across the transition\n' "$3" "$4"
  } > "$1/memory/builds/$2/BACKLOG.md"
}

new_repo() { # $1 = repo dir — a shards-mode base commit with two rows
  cp -r "$SEED" "$1"
  git init -q -b main "$1"
  git -C "$1" config user.email arms@example.invalid
  git -C "$1" config user.name arms
  git -C "$1" config commit.gpgsign false
  git -C "$1" config core.autocrlf false
  git -C "$1" config core.hooksPath "$1/.nohooks"
  write_conf "$1" shards
  write_shard "$1" "the first ask"
  git -C "$1" add -A >/dev/null 2>&1
  git -C "$1" commit -qm base
}

flip_to_builds() { # $1 = repo dir — the commit that switches the default branch
  write_conf "$1" builds
  mkdir -p "$1/memory/builds/aFlip"
  { printf '# aFlip\n\n## Asks\n\n'
    printf -- '- TOOL-aFlip-1 \xc2\xb7 filed 2026-02-01 \xc2\xb7 an ask filed after the switch\n\n'
    printf '## Dispositions\n'
  } > "$1/memory/builds/aFlip/BACKLOG.md"
  git -C "$1" add -A >/dev/null 2>&1
  git -C "$1" commit -qm "flip to builds"
}

# NEITHER IS LEAF-PURE: each runs the checker in a subshell, so each call still forks once. What they
# no longer pay is the caller's own substitution around them. `audit` captures inside its body, where
# the `cd` stays in that capture's subshell, and leaves the output in `_audit`; `audit_rc` sets
# `_audit_rc` from its subshell's status with no capture at all. Both still print (TOOL-aSparedSpawn-8).
audit() { # $1 = repo dir, rest = argv — the real checker, inside the fixture
  local d="$1"; shift
  _audit=$(cd "$d" && "$PY" "$MOD" "$@" 2>&1)
  printf '%s\n' "$_audit"
}
audit_rc() { # same, but the exit status
  local d="$1"; shift
  ( cd "$d" && "$PY" "$MOD" "$@" >/dev/null 2>&1 ); _audit_rc=$?
  echo "$_audit_rc"
}
engine() { # $1 = repo dir — the hygiene engine, inside the fixture
  ( cd "$1" && bash "$ENGINE" 2>&1 )
}

# ====================================================================== F1 — straggler into builds
# The canonical shape: a branch still editing the authored shard is merged into a default branch
# that has already switched. The straggler's edit lands in a file the default branch no longer
# authors, so the merge resolves without a conflict either way.
F1="$TMP/f1"
new_repo "$F1"
git -C "$F1" checkout -q -b strag
write_shard "$F1" "the first ask, REWORDED by the straggler"
git -C "$F1" commit -qam "the straggler edits a row"
F1_STRAG=$(git -C "$F1" rev-parse HEAD)
git -C "$F1" checkout -q main
flip_to_builds "$F1"
git -C "$F1" merge -q --no-ff -m "merge the straggler" strag
F1_MERGE=$(git -C "$F1" rev-parse HEAD)

audit "$F1" --expect-builds >/dev/null; out=$_audit
audit_rc "$F1" --expect-builds >/dev/null; rc=$_audit_rc
[ "$rc" = 1 ] || bad "AC1: an unaccounted transition did not exit 1 (rc=$rc)"; ok
has "$out" "$F1_MERGE" || bad "AC1: the refusal does not name the merge sha"; ok
has "$out" "TOOL-aSeed-1" || bad "AC1: the refusal does not name the lost id"; ok
has "$out" "$F1_STRAG" || bad "AC1: the refusal does not name the change commit"; ok
has "$out" "transitions examined 1" || bad "AC5: the liveness line does not report one examined transition"; ok

# The ENGINE carries it. Asserted by the check's own line prefix rather than by the engine's exit
# status: a scratch tree is not a conforming memory tree, and grading its overall verdict would
# grade every other check at the same time.
eout=$(engine "$F1")
has "$eout" "memory-hygiene: check 26 UNACCOUNTED" || bad "AC1: the hygiene engine does not carry check 26's refusal"; ok
has "$eout" "$F1_MERGE" || bad "AC1: the engine's check 26 line does not name the merge"; ok

# --- AC2 — accounting is EXACTLY ONE row, keyed on the id AND the sha ----------------------------
write_relocated "$F1" aFlip TOOL-aSeed-1 "$F1_STRAG"
git -C "$F1" add -A >/dev/null 2>&1; git -C "$F1" commit -qm "account for the relocation"
F1_OK=$(git -C "$F1" rev-parse HEAD)
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 0 ] || bad "AC1: one RELOCATED row per entry did not account for it"; ok

write_relocated "$F1" aSecond TOOL-aSeed-1 "$F1_STRAG"
git -C "$F1" add -A >/dev/null 2>&1; git -C "$F1" commit -qm "a second provenance row for one entry"
audit "$F1" --expect-builds >/dev/null; dout=$_audit
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] || bad "AC2: two RELOCATED rows for one entry did not refuse"; ok
{ has "$dout" "aFlip/BACKLOG.md" && has "$dout" "aSecond/BACKLOG.md"; } \
  || bad "AC2: the duplicate verdict does not name both files"; ok
git -C "$F1" rm -rq memory/builds/aSecond; git -C "$F1" commit -qm "drop the duplicate"

write_relocated "$F1" aFlip TOOL-aSeed-1 "0000000"
git -C "$F1" add -A >/dev/null 2>&1; git -C "$F1" commit -qm "a provenance row naming another commit"
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] || bad "AC2: a RELOCATED row whose sha names another commit still accounted"; ok
git -C "$F1" revert --no-edit HEAD >/dev/null 2>&1
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 0 ] || bad "AC2: reverting the mis-keyed provenance row did not restore the accounting"; ok

# --- AC9 — the cache holds the delta, and a foreign epoch is DETECTED ----------------------------
rm -rf "$F1/.git/transition-audit-cache"
audit "$F1" --report --expect-builds >/dev/null
audit "$F1" --report --expect-builds >/dev/null; c2=$_audit
has "$c2" "cache hits 1" || bad "AC9: the second run did not read the cached delta"; ok
cf=$(ls "$F1/.git/transition-audit-cache"/*.json 2>/dev/null | head -1)
[ -n "$cf" ] || bad "AC9: no cache file was written under the git dir"; ok
if [ -n "$cf" ]; then
  "$PY" -c "import json,sys; p=sys.argv[1]; d=json.load(open(p)); d['epoch']='foreign'; json.dump(d,open(p,'w'))" "$cf"
  audit "$F1" --report --expect-builds >/dev/null; c3=$_audit
  has "$c3" "cache recomputed 1 (foreign epoch)" || bad "AC9: a foreign-epoch cache entry was not reported as recomputed"; ok
  has "$c3" "cache hits 0" || bad "AC9: a foreign-epoch cache entry was still counted as a hit"; ok
fi

# --- AC9b — the cache KEY carries the declared inputs that shape the delta (review F10) -----------
# The cache sits in the git COMMON dir every worktree shares, so an entry keyed on the merge alone
# hands one tree's delta to another tree's grammar. Retiring a family is the measured case: a warm
# node graded the cached entry UNACCOUNTED, while a cold run — remote CI's — never produced it.
FK="$TMP/fkey"
new_repo "$FK"
write_conf "$FK" shards "tooling:TOOL playbook:PLAY" "tooling playbook"
printf '# PLAY backlog\n\n- PLAY-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 a playbook ask\n' > "$FK/memory/backlog/PLAY.md"
git -C "$FK" add -A >/dev/null 2>&1; git -C "$FK" commit -qm "a second family"
git -C "$FK" checkout -q -b strag
printf '# PLAY backlog\n\n- PLAY-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 a playbook ask, REWORDED by the straggler\n' > "$FK/memory/backlog/PLAY.md"
git -C "$FK" commit -qam "the straggler edits the playbook row"
git -C "$FK" checkout -q main
write_conf "$FK" builds "tooling:TOOL playbook:PLAY" "tooling playbook"
mkdir -p "$FK/memory/builds/aFlip"
printf '# aFlip\n\n## Asks\n\n## Dispositions\n' > "$FK/memory/builds/aFlip/BACKLOG.md"
git -C "$FK" add -A >/dev/null 2>&1; git -C "$FK" commit -qm "flip to builds"
git -C "$FK" merge -q --no-ff -m "merge the straggler" strag
rm -rf "$FK/.git/transition-audit-cache"
audit "$FK" --expect-builds >/dev/null; kcold=$_audit
has "$kcold" "PLAY-aSeed-1" \
  || bad "AC9b: the fixture's delta does not carry the playbook row, so retiring its family below moves nothing"; ok
# RETIRE THE FAMILY in the working tree's conf, which every reader of the delta resolves. The
# committed conf blobs still read builds, so the mode walk the audit rests on does not move.
write_conf "$FK" builds "tooling:TOOL" "tooling"
audit "$FK" --expect-builds >/dev/null; audit_rc "$FK" --expect-builds >/dev/null; kwarm=$_audit; kwarm_rc=$_audit_rc
has "$kwarm" "cache recomputed 1 (foreign inputs)" \
  || bad "AC9b: a cache entry computed under another FAMILIES was not reported as recomputed"; ok
has "$kwarm" "PLAY-aSeed-1" \
  && bad "AC9b: a warm run graded a retired family's cached entry, which a cold run never produces"; ok
rm -rf "$FK/.git/transition-audit-cache"
audit_rc "$FK" --expect-builds >/dev/null; kcold_rc=$_audit_rc
[ "$kwarm_rc" = "$kcold_rc" ] \
  || bad "AC9b: the warm verdict ($kwarm_rc) differs from a cold run's ($kcold_rc) over one tree"; ok

# --- AC7 — the pinned registry -------------------------------------------------------------------
audit "$F1" --pin --expect-builds >/dev/null; pinout=$_audit
has "$pinout" "$F1_MERGE accounted" || bad "AC7: --pin does not print a row for the unpinned transition"; ok
[ -f "$F1/memory/project/transition-audit.txt" ] && bad "AC7: --pin wrote the registry instead of printing it"; ok
printf '# pins\n0123456789abcdef0123456789abcdef01234567 accounted\n' > "$F1/memory/project/transition-audit.txt"
audit "$F1" --expect-builds >/dev/null; sout=$_audit
{ audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] && has "$sout" "STALE PIN"; } \
  || bad "AC7: a registry row naming a sha this history does not hold was not refused"; ok
printf '# pins\n%s accounted\n' "$F1_MERGE" > "$F1/memory/project/transition-audit.txt"
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 0 ] || bad "AC7: a live pinned transition was refused"; ok
rm -f "$F1/memory/project/transition-audit.txt"

# --- AC13 — the dereference pin: a replace ref and a graft file cannot hide the merge -------------
git -C "$F1" replace --graft "$F1_MERGE" "$(git -C "$F1" rev-parse "$F1_MERGE^1")" >/dev/null
[ -n "$(git -C "$F1" replace -l)" ] || bad "AC13: the replace ref fixture was not created, so the pin went unexercised"; ok
rm -f "$F1/memory/builds/aFlip/BACKLOG.md"; rmdir "$F1/memory/builds/aFlip" 2>/dev/null
git -C "$F1" add -A >/dev/null 2>&1; git -C "$F1" commit -qm "drop the accounting again"
audit "$F1" --expect-builds >/dev/null; rout=$_audit
has "$rout" "$F1_MERGE" || bad "AC13: a replace ref re-parenting the merge hid it from the audit"; ok
printf '%s %s\n' "$F1_MERGE" "$(git -C "$F1" rev-parse "$F1_MERGE^1")" > "$TMP/grafts"
gout=$( cd "$F1" && GIT_GRAFT_FILE="$TMP/grafts" "$PY" "$MOD" --expect-builds 2>&1 )
has "$gout" "$F1_MERGE" || bad "AC13: an inherited GIT_GRAFT_FILE hid the merge from the audit"; ok
# THE POSITIVE CONTROL. A graft file that git ignores makes the arm above pass for the wrong
# reason, and grafts are deprecated, so the fixture proves it still re-parents before the pin
# is credited with resisting it.
greal=$( cd "$F1" && GIT_GRAFT_FILE="$TMP/grafts" git rev-list --parents -n1 "$F1_MERGE" 2>/dev/null | wc -w )
[ "$greal" = 2 ] || bad "AC13: the graft fixture does not re-parent the merge for git itself, so the pin arm asserts nothing (fields=$greal)"; ok
git -C "$F1" replace -d "$F1_MERGE" >/dev/null 2>&1

# --- AC12 — `--at` reads the NAMED tip's history and tree, never HEAD's ---------------------------
# Two commits whose trees differ in exactly their RELOCATED rows. Only that pair can tell an
# implementation bound to HEAD from one bound to the named tip, in either direction.
F1_BAD=$(git -C "$F1" rev-parse HEAD)
audit_rc "$F1" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] \
  || bad "AC12: the fixture checked out at the unaccounted tip passed with no --at"; ok
audit_rc "$F1" --at "$F1_OK" --expect-builds >/dev/null; [ "$_audit_rc" = 0 ] \
  || bad "AC12: --at over a tip whose tree carries the provenance rows still refused"; ok
git -C "$F1" checkout -q "$F1_OK"
audit_rc "$F1" --at "$F1_BAD" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] \
  || bad "AC12: --at over an unaccounted tip passed because HEAD's tree accounted for it"; ok
git -C "$F1" checkout -q main
audit "$F1" --at "$F1_OK" >/dev/null; noflag=$_audit
has "$noflag" "reader cross-check not run" || bad "AC12: --at without --expect-builds does not announce the skipped cross-check"; ok

# --- AC6 — the three DEAD PROBE refusals, each staged ---------------------------------------------
B="$TMP/f1broken"; cp -r "$F1" "$B"
"$PY" - "$B/$MOD" <<'PYEOF'
import io, sys
p = sys.argv[1]
s = io.open(p, encoding="utf-8", newline="").read()
old = "        return backlog.read_conf(conf).mode"
assert s.count(old) == 1
io.open(p, "w", encoding="utf-8", newline="").write(s.replace(old, '        return "shards"', 1))
PYEOF
audit "$B" --expect-builds >/dev/null; cout=$_audit
{ audit_rc "$B" --expect-builds >/dev/null; [ "$_audit_rc" = 2 ] && has "$cout" "DEAD PROBE"; } \
  || bad "AC6: a conf reader that calls every blob shards did not refuse as a DEAD PROBE"; ok

D="$TMP/f1noboundary"; cp -r "$F1" "$D"
"$PY" - "$D/$MOD" <<'PYEOF'
import io, sys
p = sys.argv[1]
s = io.open(p, encoding="utf-8", newline="").read()
old = "    return boundaries, reaches"
assert s.count(old) == 1
io.open(p, "w", encoding="utf-8", newline="").write(s.replace(old, "    return set(), {}", 1))
PYEOF
audit "$D" --expect-builds >/dev/null; bout=$_audit
{ audit_rc "$D" --expect-builds >/dev/null; [ "$_audit_rc" = 2 ] && has "$bout" "no mode boundary"; } \
  || bad "AC6: a boundary detector that answers nothing did not refuse as a DEAD PROBE"; ok

SH="$TMP/f1shallow"
git clone -q --depth 1 "file://$F1" "$SH" 2>/dev/null
if [ -d "$SH" ]; then
  audit "$SH" --expect-builds >/dev/null; shout=$_audit
  { audit_rc "$SH" --expect-builds >/dev/null; [ "$_audit_rc" = 2 ] && has "$shout" "SHALLOW"; } \
    || bad "AC6: a shallow clone did not refuse as a DEAD PROBE"; ok
else
  bad "AC6: the shallow clone fixture could not be built, so the refusal went unexercised"; ok
fi

# --- AC15 — the id grammar is a NAMED prerequisite, never a degraded mode -------------------------
NR="$TMP/f1nogrammar"; cp -r "$F1" "$NR"; rm -f "$NR/$KIT_MT/id_grammar.py"
audit "$NR" --expect-builds >/dev/null; nout=$_audit
{ audit_rc "$NR" --expect-builds >/dev/null; [ "$_audit_rc" = 1 ] && has "$nout" "id_grammar.py" \
  && has "$nout" "reinstall the memory-tree kit" && has "$nout" "${KIT_MT##*/}"; } \
  || bad "AC15: an absent id_grammar.py did not refuse by name with the path and the remedy"; ok

# ================================================================== F5 — a shards-mode tree is DARK
F5="$TMP/f5"; new_repo "$F5"
e5=$(engine "$F5")
has "$e5" "memory-hygiene: check 26 is DORMANT" || bad "AC5: a shards-mode tree does not announce that check 26 is dormant"; ok
printf '%s\n' "$e5" | grep -F 'memory-hygiene: check 26 ' | grep -qv 'is DORMANT' \
  && bad "AC5: a shards-mode tree printed a check 26 line other than the dormant announcement"; ok
rm -f "$F5/$KIT_MT/id_grammar.py"
audit_rc "$F5" >/dev/null; [ "$_audit_rc" = 0 ] || bad "AC15: a shards-mode tree with no id_grammar.py did not stay dormant at exit 0"; ok

# ============================================================ F2/F3/F4 — what IS and IS NOT a merge
F2="$TMP/f2"; new_repo "$F2"
git -C "$F2" checkout -q -b strag
write_shard "$F2" "the first ask, REWORDED by the straggler"
git -C "$F2" commit -qam "the straggler edits a row"
git -C "$F2" checkout -q main
flip_to_builds "$F2"
git -C "$F2" checkout -q strag
git -C "$F2" merge -q --no-ff -m "merge the default INTO the straggler" main
audit "$F2" --report --expect-builds >/dev/null; r2=$_audit
has "$r2" "transitions examined 1" || bad "AC3: merging the default into the straggler was not classified as a transition"; ok

F3="$TMP/f3"; new_repo "$F3"
git -C "$F3" checkout -q -b strag
write_shard "$F3" "the first ask, REWORDED by the straggler"
git -C "$F3" commit -qam "the straggler edits a row"
git -C "$F3" checkout -q main
flip_to_builds "$F3"
git -C "$F3" merge -q --squash strag >/dev/null 2>&1 || true
git -C "$F3" commit -qam "squash the straggler" >/dev/null 2>&1 || true
audit "$F3" --report --expect-builds >/dev/null; r3=$_audit
has "$r3" "transitions examined 0" || bad "AC3: a squashed straggler was classified as a transition"; ok

F4="$TMP/f4"; new_repo "$F4"
git -C "$F4" checkout -q -b strag
write_shard "$F4" "the first ask, REWORDED by the straggler"
git -C "$F4" commit -qam "the straggler edits a row"
git -C "$F4" checkout -q main
flip_to_builds "$F4"
git -C "$F4" checkout -q strag
git -C "$F4" rebase -q main >/dev/null 2>&1 || true
git -C "$F4" checkout -q main
git -C "$F4" merge -q --ff-only strag >/dev/null 2>&1 || true
audit "$F4" --report --expect-builds >/dev/null; r4=$_audit
has "$r4" "transitions examined 0" || bad "AC3: a rebased straggler was classified as a transition"; ok

# ====================================================== F6 — a LINEAR flip is not a DEAD PROBE
F6="$TMP/f6"; new_repo "$F6"
flip_to_builds "$F6"
audit "$F6" --expect-builds >/dev/null; l6=$_audit
{ audit_rc "$F6" --expect-builds >/dev/null; [ "$_audit_rc" = 0 ] && has "$l6" "transitions examined 0"; } \
  || bad "AC6: a linear flip with no transition merge did not pass with a zero count"; ok

# =========================================== F7 — the criss-cross: EVERY merge base, never the first
# Two merge bases. The row version at `ours` equals one of them, so nobody lost anything and the
# delta must omit it — while a row `ours` changed after both bases is still its own.
F7="$TMP/f7"; new_repo "$F7"
git -C "$F7" checkout -q -b sideA
write_shard "$F7" "the first ask, changed on A"
git -C "$F7" commit -qam "A changes row 1"
git -C "$F7" checkout -q -b sideB main
git -C "$F7" commit -q --allow-empty -m "B changes nothing"
git -C "$F7" checkout -q sideA
git -C "$F7" merge -q --no-ff -m "A takes B" sideB
F7_A=$(git -C "$F7" rev-parse HEAD)
git -C "$F7" checkout -q sideB
git -C "$F7" merge -q --no-ff -m "B takes A" sideA 2>/dev/null || git -C "$F7" merge -q --no-ff -m "B takes A" "$F7_A"
F7_B=$(git -C "$F7" rev-parse HEAD)
xout=$( cd "$F7" && "$PY" - "$F7" "$F7_A" "$F7_B" "$KIT_MT" <<'PYEOF'
import sys
sys.path.insert(0, sys.argv[4])
import transition_audit as TA
root, ours, theirs = sys.argv[1], sys.argv[2], sys.argv[3]
print(" ".join(sorted(e["id"] for e in TA.delta(ours, theirs, root=root))) or "(none)")
PYEOF
)
[ "$xout" = "(none)" ] || bad "AC4: a row equal to ONE merge base was reported as a delta entry ($xout)"; ok

# =========================================== F8 — rotation: the watched set is not the whole archive
# The straggler rotates its DECISION LOG and a FAMILY shard in one commit, and drops a row entirely.
# Only the family half is watched: a routine decision-log rotation must contribute nothing.
F8="$TMP/f8"; new_repo "$F8"
git -C "$F8" checkout -q -b strag
mkdir -p "$F8/memory/archive"
printf '# decisions, rotated\n\n- TOOL-aSeed-9 - a decision\n- TOOL-aSeed-8 - another decision\n' \
  > "$F8/memory/archive/DECISIONS.2026-01-05.md"
printf '# decisions\n' > "$F8/memory/DECISIONS.md"
{ printf '# TOOL backlog, rotated\n\n'
  printf -- '- TOOL-aSeed-2 \xc2\xb7 filed 2026-01-02 \xc2\xb7 the second ask, CLOSED on rotation\n'
} > "$F8/memory/archive/TOOL.2026-01-05.md"
{ printf '# TOOL backlog\n\n'
  printf -- '- TOOL-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 the first ask\n'
} > "$F8/memory/backlog/TOOL.md"
git -C "$F8" add -A >/dev/null 2>&1
git -C "$F8" commit -qm "the straggler rotates its decision log and its shard"
git -C "$F8" checkout -q main
flip_to_builds "$F8"
git -C "$F8" merge -q --no-ff -m "merge the rotating straggler" strag
audit "$F8" --report --expect-builds >/dev/null; r8=$_audit
has "$r8" "TOOL-aSeed-9" && bad "AC4: an id anchored in a ROTATED DECISION LOG was reported as a lost backlog row"; ok
has "$r8" "TOOL-aSeed-2" || bad "AC4: a row rotated into a FAMILY-named archive with its text changed was not reported"; ok

F8B="$TMP/f8b"; new_repo "$F8B"
git -C "$F8B" checkout -q -b strag
{ printf '# TOOL backlog\n\n'
  printf -- '- TOOL-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 the first ask\n'
} > "$F8B/memory/backlog/TOOL.md"
git -C "$F8B" commit -qam "the straggler deletes a row outright"
git -C "$F8B" checkout -q main
flip_to_builds "$F8B"
git -C "$F8B" merge -q --no-ff -m "merge the deleting straggler" strag
audit "$F8B" --report --expect-builds >/dev/null; r8b=$_audit
has "$r8b" "TOOL-aSeed-2 \xc2\xb7 removed" || has "$r8b" "TOOL-aSeed-2" \
  || bad "AC4: a row removed from the shard and absent from any archive was not reported"; ok
printf '%s' "$r8b" | grep -q "removed" || bad "AC4: the removal was not reported with the REMOVED kind"; ok

# ================================= F9 — A6: a version the OTHER side already held is not ours to own
# The straggler takes the default branch's own row change across by cherry-pick, so the merge base
# does NOT carry it and only the A6 clause can tell whose change it is. A fixture that MERGED the
# commit cannot arm this: the merge base would then be that commit and the version would match it.
F9="$TMP/f9"; new_repo "$F9"
F9_BASE=$(git -C "$F9" rev-parse HEAD)
write_shard "$F9" "the first ask, changed on the DEFAULT branch"
git -C "$F9" commit -qam "the default branch changes row 1"
F9_CX=$(git -C "$F9" rev-parse HEAD)
git -C "$F9" checkout -q -b strag "$F9_BASE"
git -C "$F9" cherry-pick -q "$F9_CX" >/dev/null 2>&1
{ printf '# TOOL backlog\n\n'
  printf -- '- TOOL-aSeed-1 \xc2\xb7 filed 2026-01-01 \xc2\xb7 the first ask, changed on the DEFAULT branch\n'
  printf -- '- TOOL-aSeed-2 \xc2\xb7 filed 2026-01-02 \xc2\xb7 the second ask, REWORDED by the straggler\n'
} > "$F9/memory/backlog/TOOL.md"
git -C "$F9" commit -qam "the straggler changes a row of its own"
git -C "$F9" checkout -q main
flip_to_builds "$F9"
git -C "$F9" merge -q --no-ff -m "merge the straggler" strag 2>/dev/null || {
  git -C "$F9" checkout -q --theirs memory/backlog/TOOL.md 2>/dev/null
  git -C "$F9" add -A >/dev/null 2>&1; git -C "$F9" commit -qm "merge the straggler" >/dev/null 2>&1; }
audit "$F9" --report --expect-builds >/dev/null; r9=$_audit
has "$r9" "TOOL-aSeed-2" || bad "AC14: the straggler's OWN row change was not reported"; ok
has "$r9" "TOOL-aSeed-1" && bad "AC14: a row whose version the default side already held was reported as the straggler's change"; ok

# ========================== F11 — the CALLABLES units 12 and 13 consume, before any merge exists
# `delta(ours, theirs)` must answer over two TIPS with no merge between them, because the relocation
# tools run before the merge is made and the pre-push body runs over a branch that may never be
# merged at all. Its answer must be the one `--report` gives for the merge of the same two commits
# once that merge exists, or the two callers are grading different things.
F11="$TMP/f11"; new_repo "$F11"
git -C "$F11" checkout -q -b strag
write_shard "$F11" "the first ask, REWORDED by the straggler"
git -C "$F11" commit -qam "the straggler edits a row"
F11_STRAG=$(git -C "$F11" rev-parse HEAD)
git -C "$F11" checkout -q main
flip_to_builds "$F11"
F11_FLIP=$(git -C "$F11" rev-parse HEAD)
before=$( cd "$F11" && "$PY" - "$F11" "$F11_STRAG" "$F11_FLIP" "$KIT_MT" <<'PYEOF'
import sys
sys.path.insert(0, sys.argv[4])
import transition_audit as TA
root, ours, theirs = sys.argv[1], sys.argv[2], sys.argv[3]
for e in sorted(TA.delta(ours, theirs, root=root), key=lambda e: e["id"]):
    print(f"{e['id']}|{e['kind']}|{e['change']}")
PYEOF
)
[ -n "$before" ] || bad "AC11: delta() over two tips with no merge between them returned nothing"; ok
git -C "$F11" merge -q --no-ff -m "merge the straggler" strag
audit "$F11" --report --expect-builds >/dev/null; after=$(printf '%s\n' "$_audit" | sed -n 's/^entry [0-9a-f]* \xc2\xb7 \([^ ]*\) \xc2\xb7 \([^ ]*\) \xc2\xb7 \([0-9a-f]*\) .*/\1|\2|\3/p' | LC_ALL=C sort)
[ "$before" = "$after" ] \
  || bad "AC11: delta() before the merge and --report after it disagree (before='$before' after='$after')"; ok

write_relocated "$F11" aFlip TOOL-aSeed-1 "$F11_STRAG"
git -C "$F11" add -A >/dev/null 2>&1; git -C "$F11" commit -qm "account for the relocation"
F11_OK=$(git -C "$F11" rev-parse HEAD)
F11_BAD=$(git -C "$F11" rev-parse HEAD^1)
acct() { # $1 = the tip to account against, read with whatever HEAD the caller checked out
  ( cd "$F11" && "$PY" - "$F11" "$F11_STRAG" "$F11_FLIP" "$1" "$KIT_MT" <<'PYEOF'
import sys
sys.path.insert(0, sys.argv[5])
import transition_audit as TA
root, ours, theirs, tip = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
entries = TA.delta(ours, theirs, root=root)
verdicts = TA.accounted(entries, tip, root=root)
print("all" if entries and all(v == "ok" for v in verdicts.values()) else "not-all")
PYEOF
)
}
# Each checkout is asserted HERE, outside `$(acct ...)`: a `bad` in that subshell sets a lost `st`,
# and an aborted checkout leaves HEAD on the tip the arm passes, disarming the HEAD-vs-tip question.
git -C "$F11" checkout -q "$F11_BAD"
[ "$(git -C "$F11" rev-parse HEAD)" = "$F11_BAD" ] \
  || bad "AC11: the checkout of $F11_BAD did not land, so the accounted() arm after it reads the wrong HEAD"; ok
[ "$(acct "$F11_OK")" = all ] \
  || bad "AC11: accounted() over a tip carrying one RELOCATED row per entry did not account for them while HEAD lacked the rows"; ok
git -C "$F11" checkout -q "$F11_OK"
[ "$(git -C "$F11" rev-parse HEAD)" = "$F11_OK" ] \
  || bad "AC11: the checkout of $F11_OK did not land, so the accounted() arm after it reads the wrong HEAD"; ok
[ "$(acct "$F11_BAD")" = not-all ] \
  || bad "AC11: accounted() read HEAD's tree instead of the tip's — HEAD carried the rows and the tip did not"; ok
git -C "$F11" checkout -q main

# ================================================= F10 — the commit-msg carrier, both merge shapes
HOOK="$ROOT/.githooks/commit-msg"
if [ ! -f "$HOOK" ]; then
  bad "AC8: the tracked commit-msg hook is absent, so its arms went unexercised"; ok
else
  F10="$TMP/f10"; new_repo "$F10"
  mkdir -p "$F10/.ghooks"; cp "$HOOK" "$F10/.ghooks/commit-msg"; chmod +x "$F10/.ghooks/commit-msg"
  git -C "$F10" config core.hooksPath "$F10/.ghooks"
  git -C "$F10" checkout -q -b strag
  write_shard "$F10" "the first ask, REWORDED by the straggler"
  git -C "$F10" commit -qam "the straggler edits a row"
  git -C "$F10" checkout -q main
  flip_to_builds "$F10"
  # A NON-MERGE commit passes with no output at all. Git's own advice is not the hook's output: the
  # unattended driver exports `GIT_GRAFT_FILE=/dev/null` to the bar a `--close` runs, and git then
  # prints a graft-deprecation hint for every commit it parses, which this arm read as the hook
  # speaking. The advice is switched off for this call and every git the hook runs under it
  # (`-c` travels to child gits). The graft is SET here rather than inherited, so the hook is
  # measured under it on every bar and not only on the one a `--close` runs.
  printf 'a note\n' > "$F10/memory/builds/aSeed/README.md"
  hout=$( cd "$F10" && GIT_GRAFT_FILE=/dev/null git -c advice.graftFileDeprecated=false \
    commit -qam "an ordinary commit" 2>&1 )
  [ -z "$hout" ] || bad "AC8: the hook printed something on an ordinary non-merge commit: $hout"; ok
  # The same demand under a conf that names a product path and leaves the cutoff blank (TOOL-aLapsedWaiver-2 AC12):
  # the commit changes that path with no unit id. Red with the verb's exit for a blank key cut.
  cp "$F10/.memory-tree.conf" "$TMP/f10-conf"
  printf 'ROUTED_PATHS="memory/builds/aSeed/README.md"\nROUTED_COMMIT_CUTOFF=""\n' >> "$F10/.memory-tree.conf"
  printf 'another note\n' > "$F10/memory/builds/aSeed/README.md"
  hout=$( cd "$F10" && GIT_GRAFT_FILE=/dev/null git -c advice.graftFileDeprecated=false \
    commit -qm "an ordinary commit" -- memory/builds/aSeed/README.md 2>&1 )
  [ -z "$hout" ] || bad "TOOL-aLapsedWaiver-2 AC12: the hook printed something under a blank ROUTED_COMMIT_CUTOFF: $hout"; ok
  cp "$TMP/f10-conf" "$F10/.memory-tree.conf"
  # The CLEAN merge, which fires pre-merge-commit with no MERGE_HEAD and then this hook with one.
  mout=$( cd "$F10" && git merge --no-ff -m "merge the straggler" strag 2>&1 ); mrc=$?
  { [ "$mrc" != 0 ] && has "$mout" "refuses this merge"; } \
    || bad "AC8: the commit-msg hook did not refuse a clean merge carrying an unaccounted row"; ok
  git -C "$F10" merge -q --abort 2>/dev/null || true
  # The CONFLICTED merge, concluded by `git commit`.
  write_shard "$F10" "the first ask, changed on the DEFAULT branch too"
  git -C "$F10" commit -qam "the default branch touches the same row"
  git -C "$F10" merge --no-ff -m "merge the straggler" strag >/dev/null 2>&1
  git -C "$F10" checkout -q --theirs memory/backlog/TOOL.md 2>/dev/null || true
  git -C "$F10" add memory/backlog/TOOL.md >/dev/null 2>&1
  cout2=$( cd "$F10" && git commit -m "conclude the conflicted merge" 2>&1 ); crc=$?
  { [ "$crc" != 0 ] && has "$cout2" "refuses this merge"; } \
    || bad "AC8: the commit-msg hook did not refuse a conflicted merge concluded by git commit"; ok
fi

# ================================= F12 — the commit-msg routed-commits check, at the commit and at a merge
# TOOL-dEarlyVerdict-1 AC7. A routed fixture whose conf names a one-leg manifest, this kit and
# the lib copied in UNTRACKED, the hook copied beside it. A `Red-fix:` value with a parenthesised
# detail is refused at the commit and leaves HEAD where it was; a bare leg name commits. Against the hook with
# the block deleted, the first arm reads RED.
# TOOL-aLapsedWaiver-2 AC2 AC4 AC5 AC8 AC12: a message with no `Red-fix:` line is graded too, and with a merge pending
# the commits it brings in are, and not its message. Red with either of the two old conditions back on the block.
# A crash is let through at both, red with a refusal on exit 1 alone. Each of the three amends the hook cannot
# see passes it and is refused by `--grade-commits`; red with HEAD's own change read for every commit.
if [ -f "$HOOK" ]; then
  F12="$TMP/f12"; mkdir -p "$F12/src" "$F12/.ghooks" "$F12/$TOOL_ROOT"
  git init -q -b main "$F12"
  git -C "$F12" config user.email arms@example.invalid
  git -C "$F12" config user.name arms
  git -C "$F12" config commit.gpgsign false
  git -C "$F12" config core.autocrlf false
  git -C "$F12" config core.hooksPath "$F12/.nohooks"
  printf 'MEMORY_ROOT="memory"\nROUTED_PATHS="src/"\nROUTED_COMMIT_CUTOFF="2001-01-01"\nFAMILIES="tooling:TOOL"\nLEG_MANIFEST="legs.json"\n' \
    > "$F12/.memory-tree.conf"
  printf '[{"name": "leg one"}]\n' > "$F12/legs.json"
  printf 'a\n' > "$F12/src/a.txt"
  git -C "$F12" add -A >/dev/null 2>&1
  git -C "$F12" commit -q --no-verify -m base
  cp -r "$KIT_MT" "$F12/$KIT_MT"; cp -r "$KIT_LIB" "$F12/$KIT_LIB"; rm -rf "$F12/$KIT_MT/__pycache__"
  cp "$HOOK" "$F12/.ghooks/commit-msg"; chmod +x "$F12/.ghooks/commit-msg"
  git -C "$F12" config core.hooksPath "$F12/.ghooks"
  printf 'fix: a\n' > "$TMP/f12-m0"
  printf 'fix: a\n\nRed-fix: leg one (the detail)\n' > "$TMP/f12-m1"
  printf 'fix: a\n\nRed-fix: leg one\n' > "$TMP/f12-m2"
  printf 'b\n' > "$F12/src/a.txt"; git -C "$F12" add src/a.txt
  was=$(git -C "$F12" rev-parse HEAD)
  rout=$( cd "$F12" && git commit -F "$TMP/f12-m1" 2>&1 ); rrc=$?
  { [ "$rrc" != 0 ] && has "$rout" "leg one (the detail)" && [ "$(git -C "$F12" rev-parse HEAD)" = "$was" ]; } \
    || bad "TOOL-dEarlyVerdict-1 AC7: the hook did not refuse a Red-fix: value naming no leg (rc $rrc): $rout"; ok
  gout=$( cd "$F12" && git commit -F "$TMP/f12-m2" 2>&1 ); grc=$?
  { [ "$grc" = 0 ] && [ "$(git -C "$F12" rev-parse HEAD)" != "$was" ]; } \
    || bad "TOOL-dEarlyVerdict-1 AC7: the hook did not admit a Red-fix: value naming a leg (rc $grc): $gout"; ok
  printf 'c\n' > "$F12/src/a.txt"; git -C "$F12" add src/a.txt
  tr0=$( cd "$F12" && bash -x .ghooks/commit-msg "$TMP/f12-m0" 2>&1 ); trc=$?
  { [ "$trc" = 1 ] && has "$tr0" "--red-fix-message" && has "$tr0" "no unit id — names no unit"; } \
    || bad "TOOL-aLapsedWaiver-2 AC2: a message with no Red-fix: line was not graded (rc $trc): $tr0"; ok
  tr2=$( cd "$F12" && bash -x .ghooks/commit-msg "$TMP/f12-m2" 2>&1 )
  has "$tr2" "--red-fix-message" || bad "TOOL-dEarlyVerdict-1 AC8: a Red-fix: line did not reach the verb: $tr2"; ok
  f12_git=$(git -C "$F12" rev-parse --absolute-git-dir)
  git -C "$F12" rev-parse HEAD > "$f12_git/MERGE_HEAD"
  trm=$( cd "$F12" && bash -x .ghooks/commit-msg "$TMP/f12-m1" 2>&1 )
  rm -f "$f12_git/MERGE_HEAD"
  { has "$trm" "routed-commits: merge · 0 commit(s) not on refs/heads/main" && ! has "$trm" "names no leg"; } \
    || bad "TOOL-aLapsedWaiver-2 AC4: a merge was not graded by its commits, or its message was: $trm"; ok
  # The commits a merge brings in, over a spec that landed. `run_f12` runs one git command in the fixture and
  # leaves its output, its status and whether HEAD moved; `check_f12` is the push's own question of HEAD alone.
  run_f12() { was=$(git -C "$F12" rev-parse HEAD); fout=$( cd "$F12" && git "$@" 2>&1 ); frc=$?; [ "$(git -C "$F12" rev-parse HEAD)" = "$was" ] && fmv=stayed || fmv=moved; }
  check_f12() { gout=$( cd "$F12" && git rev-parse HEAD | "$PY" "$KIT_MT/routed_commits.py" --grade-commits HEAD 2>&1 ); grc=$?; }
  write_f12() { printf '%s\n' "$1" > "$F12/src/a.txt"; git -C "$F12" add src/a.txt; }
  f12_spec=memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix; mkdir -p "$F12/${f12_spec%/*}"
  printf '# TOOL-tFix-1 — one\n' > "$F12/$f12_spec-1.md"
  git -C "$F12" reset -q --hard; git -C "$F12" add memory; git -C "$F12" commit -q --no-verify -m "spec TOOL-tFix-1"
  f12_base=$(git -C "$F12" rev-parse HEAD)
  write_f12 1; run_f12 commit -m "fix: a"
  { [ "$frc$fmv" = 1stayed ] && has "$fout" "no unit id — names no unit" && has "$fout" "gov_record.py new spec"; } \
    || bad "TOOL-aLapsedWaiver-2 AC2: a commit naming no unit was not refused with its way out ($frc $fmv): $fout"; ok
  run_f12 commit -m "#12 TOOL-tFix-1: a"
  [ "$frc$fmv" = 0moved ] || bad "TOOL-aLapsedWaiver-2 AC12: a -m subject opening with # lost its unit id ($frc $fmv): $fout"; ok
  git -C "$F12" checkout -q -b bad "$f12_base"; write_f12 2; git -C "$F12" commit -q --no-verify -m "fix: a"
  f12_bad=$(git -C "$F12" rev-parse HEAD); write_f12 3; git -C "$F12" commit -q --no-verify -m "TOOL-tFix-1: a good tip"
  git -C "$F12" checkout -q -b work "$f12_base"; git -C "$F12" commit -q --no-verify --allow-empty -m work
  run_f12 merge --no-ff -m "take it in" bad; git -C "$F12" merge --abort 2>/dev/null
  { [ "$frc$fmv" = 1stayed ] && has "$fout" "${f12_bad:0:8} fix: a — no unit id — names no unit" && has "$fout" 'git merge --abort'; } \
    || bad "TOOL-aLapsedWaiver-2 AC4: a merge bringing in a bad commit below a good tip was not refused ($frc $fmv): $fout"; ok
  git -C "$F12" branch -q -f main bad; run_f12 merge --no-ff -m "take main in" main
  { [ "$frc$fmv" = 0moved ] && ! has "$fout" "${f12_bad:0:8}"; } \
    || bad "TOOL-aLapsedWaiver-2 AC5: a merge of what landed was refused ($frc $fmv): $fout"; ok
  git -C "$F12" reset -q --hard HEAD~1; git -C "$F12" branch -q -D main; run_f12 merge --no-ff -m "take it in" bad
  { [ "$frc$fmv" = 0moved ] && has "$fout" "routed-commits check did NOT run (exit 2)" && has "$fout" "GOV_DEFAULT_BRANCH=<branch>"; } \
    || bad "TOOL-aLapsedWaiver-2 AC5: a merge where no landed tip can be told did not go on with a line ($frc $fmv): $fout"; ok
  git -C "$F12" branch -q main "$f12_base"; git -C "$F12" reset -q --hard HEAD~1
  cp "$F12/$KIT_MT/routed_commits.py" "$TMP/f12-kit"; printf "raise ImportError('x')\n" > "$F12/$KIT_MT/routed_commits.py"
  write_f12 4; run_f12 commit -m "TOOL-tFix-1: a"
  { [ "$frc$fmv" = 0moved ] && has "$fout" "routed-commits check did NOT run (exit 1)" && ! has "$fout" FAILED; } \
    || bad "TOOL-aLapsedWaiver-2 AC8: a crash at a commit was not one line ($frc $fmv): $fout"; ok
  run_f12 merge --no-ff -s ours -m "take it in" bad
  { [ "$frc$fmv" = 0moved ] && has "$fout" "routed-commits check did NOT run (exit 1)" && ! has "$fout" FAILED; } \
    || bad "TOOL-aLapsedWaiver-2 AC8: a crash at a merge was not one line ($frc $fmv): $fout"; ok
  cp "$TMP/f12-kit" "$F12/$KIT_MT/routed_commits.py"; git -C "$F12" reset -q --hard "$f12_base"
  write_f12 5; git -C "$F12" commit -q -m "TOOL-tFix-1: a" >/dev/null 2>&1; run_f12 commit --amend -m "fix: a"; check_f12
  { [ "$frc$fmv$grc" = 0moved1 ] && has "$gout" "names no unit"; } \
    || bad "TOOL-aLapsedWaiver-2 AC12: an amend of the message alone was not passed here and refused at the push ($frc $fmv $grc): $fout $gout"; ok
  git -C "$F12" reset -q --hard "$f12_base"; printf '# TOOL-tFix-2 — two\n' > "$F12/$f12_spec-2.md"
  git -C "$F12" add memory; git -C "$F12" commit -q --no-verify -m "TOOL-tFix-2: spec"; write_f12 6; run_f12 commit --amend -m "TOOL-tFix-2: a"; check_f12
  { [ "$frc$fmv$grc" = 0moved1 ] && has "$gout" "no spec at its first parent"; } \
    || bad "TOOL-aLapsedWaiver-2 AC12: an amend adding code to its spec's commit was not passed here and refused at the push ($frc $fmv $grc): $fout $gout"; ok
  git -C "$F12" reset -q --hard "$f12_base"; write_f12 "$(seq 1 59)"; git -C "$F12" commit -q -F "$TMP/f12-m2" >/dev/null 2>&1
  write_f12 "$(seq 1 79)"; run_f12 commit --amend --no-edit; check_f12
  { [ "$frc$fmv$grc" = 0moved1 ] && has "$gout" "L1 size: 80 line(s)"; } \
    || bad "TOOL-aLapsedWaiver-2 AC12: an amend growing a red fix past the bound was not passed here and refused at the push ($frc $fmv $grc): $fout $gout"; ok
  # A tree with no kit, then one where no launcher runs: one line each, and the commit is made. Red with an `exit 1` in
  # the branch, which every commit of such an adopter meets.
  git -C "$F12" reset -q --hard "$f12_base"; mv "$F12/$KIT_MT/routed_commits.py" "$TMP/f12-kit"
  write_f12 7; run_f12 commit -m "fix: a"; mv "$TMP/f12-kit" "$F12/$KIT_MT/routed_commits.py"
  { [ "$frc$fmv" = 0moved ] && [ "$(grep -c "the memory-tree kit is not under" <<<"$fout")" = 1 ]; } \
    || bad "TOOL-aLapsedWaiver-2 AC8: a commit with no memory-tree kit was not let through with one line ($frc $fmv): $fout"; ok
  mkdir -p "$TMP/f12-nopy"; for f12_py in python3 python py; do printf '#!/bin/sh\nexit 1\n' > "$TMP/f12-nopy/$f12_py"; done
  chmod +x "$TMP/f12-nopy"/*; write_f12 8; PATH="$TMP/f12-nopy:$PATH" GOV_PYTHON='' run_f12 commit -m "fix: a"
  { [ "$frc$fmv" = 0moved ] && [ "$(grep -c "no python launcher resolves" <<<"$fout")" = 1 ]; } \
    || bad "TOOL-aLapsedWaiver-2 AC8: a commit with no python was not let through with one line ($frc $fmv): $fout"; ok
  git -C "$F12" reset -q --hard "$f12_base"; git -C "$F12" checkout -q main
  # A REFUSAL BY THE DRIVER'S CHECK, the hook's first refusing exit, reaches the refusal journal
  # (TOOL-dFurnishedOrders-63). Both kits are stand-ins: the driver only exits 1, and `breaker.py` writes its
  # arguments beside itself. Against the hook with `load_python` defined below that check, the last
  # assertion reads RED. NOT CHECKED: the real driver, or the journal line the real breaker writes.
  un=unattended; rk=runtime
  mkdir -p "$F12/$TOOL_ROOT/$un" "$F12/$TOOL_ROOT/$rk" "$F12/memory/builds/aRun"
  : > "$F12/.unattended.conf"
  printf 'echo "the stand-in driver refuses"\nexit 1\n' > "$F12/$TOOL_ROOT/$un/unattended.sh"
  printf 'import sys\nopen(sys.argv[0] + ".args", "a").write(" ".join(sys.argv[1:]))\n' > "$F12/$TOOL_ROOT/$rk/breaker.py"
  printf 'run-branch: refs/heads/main\n' > "$F12/memory/builds/aRun/RUN.md"
  git -C "$F12" add memory/builds/aRun/RUN.md; was=$(git -C "$F12" rev-parse HEAD)
  dout=$( cd "$F12" && CLAUDE_CODE_SESSION_ID=arms git commit -F "$TMP/f12-m0" 2>&1 ); drc=$?
  { [ "$drc" != 0 ] && has "$dout" "the stand-in driver refuses" && [ "$(git -C "$F12" rev-parse HEAD)" = "$was" ]; } \
    || bad "TOOL-dFurnishedOrders-63 AC1: the hook did not refuse a commit the driver refuses (rc $drc): $dout"; ok
  grep -qsF -- "--pack git:commit-msg --rule check-commit" "$F12/$TOOL_ROOT/$rk/breaker.py.args" \
    || bad "TOOL-dFurnishedOrders-63 AC1: the driver's refusal did not reach the refusal journal: $dout"; ok
fi

# ==================================================== the REAL tree: this repo's own declarations
# AC16 — the tracked hook-named files and GOV_WIRING_HOOKS agree BOTH WAYS. A name left in the list
# after its file is deleted passes a one-directional comparison, and so does a hook added to the
# tree that nobody listed — which is the state check H was in before this unit.
WIRING=""
for c in "$ROOT/$TOOL_ROOT/check-wiring.sh" "$ROOT/check-wiring.sh"; do
  [ -f "$c" ] && { WIRING="$c"; break; }
done
if [ -z "$WIRING" ]; then
  bad "AC16: the wiring checker is not resolvable, so the hook-list comparison went unexercised"; ok
else
  # The CLOSED list of git hook names, from githooks(5). A tracked file under the hooks directory
  # whose name is not one of these is not a hook and is none of check H's business.
  HOOKNAMES="applypatch-msg pre-applypatch post-applypatch pre-commit pre-merge-commit prepare-commit-msg commit-msg post-commit pre-rebase post-checkout post-merge pre-push pre-receive update proc-receive post-receive post-update reference-transaction push-to-checkout pre-auto-gc post-rewrite sendemail-validate fsmonitor-watchman p4-changelist p4-prepare-changelist p4-post-changelist p4-pre-submit post-index-change"
  declared=$(sed -n 's/^GOV_WIRING_HOOKS="\(.*\)"$/\1/p' "$WIRING" | head -1)
  [ -n "$declared" ] || bad "AC16: GOV_WIRING_HOOKS is not readable from the wiring checker"; ok
  tracked=$(git ls-files -- '.githooks/*' | while IFS= read -r p; do
      b=${p##*/}
      case " $HOOKNAMES " in *" $b "*) printf '%s\n' "$b" ;; esac
    done | LC_ALL=C sort -u)
  [ -n "$tracked" ] || bad "AC16: no tracked file under the hooks directory carries a git hook name, so this comparison would pass by finding nothing"; ok
  missing=""
  for b in $tracked; do
    case " $declared " in *" $b "*) ;; *) missing="$missing $b" ;; esac
  done
  [ -z "$missing" ] || bad "AC16: a tracked git hook is absent from GOV_WIRING_HOOKS, so check H will never report it diverged:$missing"; ok
  extra=""
  for b in $declared; do
    printf '%s\n' "$tracked" | grep -qx "$b" || extra="$extra $b"
  done
  [ -z "$extra" ] || bad "AC16: GOV_WIRING_HOOKS names a hook this tree does not track, so the list outlived its file:$extra"; ok
fi

# AC10 — the edge is GONE. Check 26's grammar is this kit's own `id_grammar.py` since
# PLAY-dOrderedCharter-18, so a `requires_if` row naming memory-recall on BACKLOG_MODE would declare
# an edge that no longer exists; this arm reds the row's return.
DESC="$ROOT/$KIT_MT/kit.toml"
if [ ! -f "$DESC" ]; then
  bad "AC10: this kit's own descriptor is not beside it, so the edge-presence arm went unexercised"; ok
else
  edgeout=$("$PY" - "$DESC" <<'PYEOF'
import sys, tomllib
d = tomllib.load(open(sys.argv[1], "rb"))
rows = [r for r in d.get("requires_if", [])
        if r.get("kit") == "memory-recall" and "BACKLOG_MODE" in (r.get("when_any_key_set") or [])]
print("absent" if not rows else f"present ({len(rows)})")
PYEOF
)
  [ "$edgeout" = absent ] \
    || bad "AC10: this kit's descriptor still declares a requires_if edge to memory-recall on BACKLOG_MODE, an edge the grammar's move into this kit removed ($edgeout)"; ok
fi

# ---------------------------------------------------------------------------------------- verdict
if [ "$n" -lt "$FLOOR_ASSERTIONS" ]; then
  echo "FAIL executed $n assertions, below the declared floor of $FLOOR_ASSERTIONS — a block of arms"
  echo "     is stranded past an exit, and a suite that reports success over half of itself is the"
  echo "     green-by-absence shape this floor exists to catch."
  st=1
fi
[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
