#!/usr/bin/env bash
# check-dead-paths.test.sh — self-test for <prefix>/check-dead-paths.sh.
#
#   bash <prefix>/check-dead-paths.test.sh
#
# Exit 0 = every arm held · 1 = an arm failed · 2 = the harness could not set up.
#
# EVERY ARM IS A RED PROOF OR A NAMED GREEN. The gate under test is a scanner, and a scanner whose
# needle set silently empties passes by matching nothing — so the arms that matter most are the ones
# proving it REFUSES to be vacuous, not the ones proving it finds a planted hit.
#
# EVERY ARM ASSERTS A MESSAGE, never an exit code alone. Several different faults all exit 1 here —
# an unwaived hit, a stale waiver, an empty needle set, a missing sentinel — and an arm reading only
# `$?` cannot tell them apart, so it would report success while the gate failed for the wrong reason.
#
# THE FIXTURES ARE REAL GIT REPOS WITH REAL DELETION AND RENAME HISTORY, because the needle set is
# derived from `git log --diff-filter=D` and `--diff-filter=R`. A fixture that only writes files
# exercises nothing: there is no such thing as a dead path in a repo that has never deleted or
# renamed one. Each fixture therefore commits a file, deletes or `git mv`s it in a LATER commit, and
# only then plants the carrier. The two halves are separate commits, so git's rename pairing can never
# match a deleted file to a renamed one's destination.
#
# NOTHING HERE TOUCHES THE REAL TREE. The gate `cd`s to its own git toplevel, so every arm runs it
# from inside the scratch repo it was built for.
set -u
# THE OWNER'S OPT-IN (TOOL-aWarnedSuite-2), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test. Under an agent this suite starts
# only on the owner's typed grant, and an admitted run clears CLAUDECODE so what it nests runs too.
# >>> check_suite_grant — canonical copy: suite-grant.sh in gov's lib dir (byte-identical; gated)
check_suite_grant() { # <suite name> <what it covers>
  [ -n "${CLAUDECODE:-}" ] || return 0
  local _csg_life=43200 _csg_sid=${CLAUDE_CODE_SESSION_ID:-} _csg_now=${EPOCHSECONDS:-}
  local _csg_here=$PWD _csg_d=. _csg_g="" _csg_c="" _csg_l="" _csg_at="" _csg_s="" _csg_n=""
  # 1. the session id must be id-shaped and the clock must read; otherwise refuse
  case $_csg_sid in ''|[!A-Za-z0-9]*|*[!A-Za-z0-9._-]*) _csg_sid="" ;; esac
  case $_csg_now in ''|*[!0-9]*) _csg_now="" ;; esac
  # 2. the suite's own directory, from $0, made absolute with the builtin cd and back
  case $0 in */*) _csg_d=${0%/*} ;; esac
  if [ -n "$_csg_sid" ] && [ -n "$_csg_now" ] && CDPATH= cd -- "${_csg_d:-/}" 2>/dev/null; then
    _csg_d=$PWD
    CDPATH= cd -- "$_csg_here" 2>/dev/null || :
    # 3. walk up to the nearest .git; a FILE means a linked worktree: read its gitdir line,
    #    then the commondir file beside it; relative paths resolve against the file's directory
    while :; do
      if [ -d "$_csg_d/.git" ]; then _csg_c=$_csg_d/.git; break; fi
      if [ -f "$_csg_d/.git" ]; then
        { read -r _csg_l || :; } 2>/dev/null < "$_csg_d/.git" || :
        _csg_l=${_csg_l%$'\r'}
        case $_csg_l in "gitdir: "?*) _csg_g=${_csg_l#gitdir: } ;; *) break ;; esac
        case $_csg_g in /*|[A-Za-z]:*) ;; *) _csg_g=$_csg_d/$_csg_g ;; esac
        _csg_l=""
        { read -r _csg_l || :; } 2>/dev/null < "$_csg_g/commondir" || :
        _csg_l=${_csg_l%$'\r'}
        case $_csg_l in '') _csg_c=$_csg_g ;; /*|[A-Za-z]:*) _csg_c=$_csg_l ;; *) _csg_c=$_csg_g/$_csg_l ;; esac
        break
      fi
      [ "${_csg_d%/*}" != "$_csg_d" ] || break
      _csg_d=${_csg_d%/*}
    done
  fi
  # 4. one read of <common>/suite-grants/<sid>.tsv; a live line naming "$1" or all returns 0
  if [ -n "$_csg_c" ]; then
    while IFS=$'\t' read -r _csg_at _csg_s _csg_n || [ -n "$_csg_at" ]; do
      _csg_n=${_csg_n%$'\r'}
      case $_csg_at in ''|*[!0-9]*) continue ;; esac
      if [ "$_csg_s" = "$_csg_sid" ] && [ $((_csg_now - 10#$_csg_at)) -ge 0 ] && [ $((_csg_now - 10#$_csg_at)) -le "$_csg_life" ]; then
        case " $_csg_n " in *" ${1:-} "*|*" all "*) return 0 ;; esac
      fi
    done 2>/dev/null < "$_csg_c/suite-grants/$_csg_sid.tsv" || :
  fi
  printf 'skipped — %s · owner opt-in absent\n' "${1:-}"
  printf '  %s covers %s. To let an agent run it in this session, the owner types this line in chat: slow suites: %s\n' "${1:-}" "${2:-}" "${1:-}"
  exit 77
}
# <<< check_suite_grant
check_suite_grant "${0##*/}" "the dead-path carriers self-test leg"
unset CLAUDECODE
HERE="$(cd "$(dirname "$0")" && pwd)"
# >>> derive_self_rel — canonical copy: kit-rel.sh in gov's lib dir (byte-identical; gated)
derive_self_rel() {
  local _dsr_p _dsr_rel=""
  _dsr_p=$(cd "$1" 2>/dev/null && pwd) || return 1
  while [ ! -e "$_dsr_p/.git" ]; do
    [ "$(dirname "$_dsr_p")" = "$_dsr_p" ] && return 1
    _dsr_rel="$(basename "$_dsr_p")${_dsr_rel:+/$_dsr_rel}"
    _dsr_p=$(dirname "$_dsr_p")
  done
  printf '%s\n' "$_dsr_rel"
}
# <<< derive_self_rel
KIT_REL=$(derive_self_rel "$HERE") || { echo "dead-paths.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
PFX="${KIT_REL:+$KIT_REL/}"
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
GATE_SRC="$ROOT/${PFX}check-dead-paths.sh"
LIB_SRC="$ROOT/${PFX}lib"
[ -f "$GATE_SRC" ] || { echo "dead-paths.test: no gate at $GATE_SRC"; exit 2; }

FLOOR_ASSERTIONS=24
PASS=0
FAIL=0
ok()  { PASS=$((PASS+1)); }
bad() { FAIL=$((FAIL+1)); echo "  FAIL: $1"; }

TMPROOT=$(mktemp -d) || exit 2
trap 'rm -rf "$TMPROOT"' EXIT

# arm <label> <want-rc> <needle> -- <cmd...>
arm() {
  local label="$1" want="$2" needle="$3"; shift 4
  local out rc
  out=$("$@" 2>&1); rc=$?
  if [ "$rc" -ne "$want" ]; then
    bad "$label — wanted rc=$want got $rc: $(printf '%s' "$out" | head -3)"; return
  fi
  case "$out" in *"$needle"*) ok ;; *) bad "$label — rc was right but the message was not: $(printf '%s' "$out" | head -3)" ;; esac
}

# mkrepo <dir> [norename] — a repo whose HISTORY contains a deletion of the gate's frozen sentinel
# basename and a rename away of its frozen RENAME sentinel. Both are gov's own v3.0 names, so a
# fixture must retire those exact names for the derivation to anchor. It also renames a file from
# under `memory/` to another `memory/` path, the re-filed record the rename half must NOT turn into a
# needle. `norename` stops after the deletion, for the arm proving the rename sentinel refuses. The
# fixtures that exercise the other anti-vacuity refusals are built inline, because they must NOT
# satisfy the deletion sentinel.
mkrepo() {
  local d="$1"
  mkdir -p "$d/${PFX}" "$d/memory"
  ( cd "$d" && git init -q && git config core.autocrlf false \
      && git config user.email t@t && git config user.name t ) || return 1
  cp "$GATE_SRC" "$d/${PFX}check-dead-paths.sh"
  # The gate reads its waivers through gov's ledger factory (TOOL-dWitnessedBar-16), so the factory and
  # the three modules it imports travel beside it, as they sit in gov's lib dir; the launcher is inline.
  mkdir -p "$d/${PFX}lib"
  cp "$LIB_SRC/legacy_ledger.py" "$LIB_SRC/coverage_join.py" \
    "$LIB_SRC/compare_base.py" "$LIB_SRC/resolve_kit_dir.py" "$d/${PFX}lib/"
  printf 'placeholder catalogue\n' > "$d/parallel-coding-governance.domain-rules.md"
  printf 'the old product template\n' > "$d/parallel-coding-governance.template.md"
  printf 'an old backlog\n' > "$d/memory/BACKLOG.md"
  printf 'a live file\n' > "$d/README.md"
  ( cd "$d" && git add -A && git commit -qm seed )
  ( cd "$d" && git rm -q parallel-coding-governance.domain-rules.md && git commit -qm delete )
  [ "${2:-}" = norename ] && return 0
  mkdir -p "$d/memory/backlog"
  ( cd "$d" && git mv parallel-coding-governance.template.md coding-governance-agents.template.md \
      && git mv memory/BACKLOG.md memory/backlog/TOOL.md && git commit -qm rename )
}

run() { ( cd "$1" && bash ${PFX}check-dead-paths.sh "${2:---check}" ); }

# ONE repo carries every arm that needs the same HISTORY. `git init` costs seconds on Windows and
# eleven of them made this suite the slowest leg on the bar; the arms below differ in WORKING TREE,
# not in history, so they share one. `git add` (no commit) is enough — `git grep` with no rev reads
# the index and worktree, which is exactly the state the gate grades.
BASE="$TMPROOT/base"
# The registry is the ledger population at memory/project/, not beside the gate (TOOL-dWitnessedBar-16 S14).
WAIVED="$BASE/memory/project/dead-path-waivers.txt"
mkrepo "$BASE" || exit 2
# reset_base <carrier-lines...> — restore the fixture to seeded state, then plant the given README
# body. Clears the waiver registry too, so no arm inherits the previous one's.
reset_base() {
  printf 'a live file\n' > "$BASE/README.md"
  rm -rf "$BASE/memory"
  mkdir -p "$BASE/memory/project"
  [ $# -gt 0 ] && printf '%s\n' "$@" >> "$BASE/README.md"
  ( cd "$BASE" && git add -A )
}

# ---- 1. the derivation ---------------------------------------------------------------------------
reset_base
arm "green: a repo with a deletion and no carrier is clean" 0 "no undeclared carrier" -- run "$BASE"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${FAIL:-0}" = 0 ] && echo "PASS (${PASS:-1} assertions)" || echo "FAIL (${PASS:-1} assertions)"; [ "${FAIL:-0}" = 0 ] && exit 0; exit 1; fi
arm "the needle set names the deleted basename" 0 "parallel-coding-governance.domain-rules.md" -- run "$BASE" --needles
# THE TAIL IS THE HALF A FULL-BASENAME SCAN MISSES. Four of the eleven real carriers spelled only
# the tail, so this is not a refinement — it is most of the gate.
arm "the needle set also derives the distinctive TAIL" 0 "domain-rules.md" -- run "$BASE" --needles

# ---- 2. the hit branch ---------------------------------------------------------------------------
reset_base 'see parallel-coding-governance.domain-rules.md for the checklists'
arm "red: a carrier naming the deleted file in full" 1 "names a path this repo DELETED" -- run "$BASE"
arm "red: the message points at the carrier's own line" 1 "README.md:2" -- run "$BASE"

# The ABBREVIATED spelling — the form that defeated the first draft of this gate.
reset_base 'the checklists live in `.domain-rules.md` alongside'
arm "red: a carrier spelling only the TAIL" 1 "names a path this repo DELETED" -- run "$BASE"

# ---- 3. memory/ is out of scope ------------------------------------------------------------------
# A record naming a file deleted AFTER the record was written is correct, not stale.
reset_base
mkdir -p "$BASE/memory/builds/x"
printf 'the spec cited parallel-coding-governance.domain-rules.md at the time\n' > "$BASE/memory/builds/x/spec.md"
( cd "$BASE" && git add -A )
arm "green: an append-only record under memory/ is not a carrier" 0 "no undeclared carrier" -- run "$BASE"

# ---- 3c. ...except a map dossier (closing review round 1 L1, TOOL-aRepatriatedFork-30 S9) --------
# A dossier is live inventory, rewritten on touch, and not a record: one describing a deleted file as
# current is exactly what a reader follows. The record planted above stays out of scope beside it.
mkdir -p "$BASE/memory/map/features"
printf 'the checklists live in parallel-coding-governance.domain-rules.md\n' > "$BASE/memory/map/features/x.md"
( cd "$BASE" && git add -A )
arm "red: a map dossier naming the deleted file is a carrier" 1 "memory/map/features/x.md:1" -- run "$BASE"

# ---- 3d. ...and a gotcha page (closing review round 2 L2, TOOL-aRepatriatedFork-30 S10) ------------
# `gotchas.py` serves each page under memory/gotchas/ as a live checklist item, so one telling the
# reader to edit a deleted file is the dossier case again. The class is "served as live", not a folder.
reset_base
mkdir -p "$BASE/memory/gotchas"
printf 'hand-write a row in parallel-coding-governance.domain-rules.md\n' > "$BASE/memory/gotchas/x.md"
( cd "$BASE" && git add -A )
arm "red: a gotcha page naming the deleted file is a carrier" 1 "memory/gotchas/x.md:1" -- run "$BASE"

# ---- 3b. the rename half (TOOL-aRepatriatedFork-45) ----------------------------------------------
# A `git mv` is recorded as R, never D, so before this half existed a carrier naming the OLD name of
# a renamed file passed. Measured on the real tree: a planted citation of a renamed-away fixture exited 0.
reset_base 'the charter template is parallel-coding-governance.template.md'
arm "red: a carrier naming a basename RENAMED away outside memory/" 1 "DELETED or renamed away" -- run "$BASE"
# A source under memory/ is a record re-filed, and `BACKLOG.md` is an adopter's live name: without
# the exclusion this carrier reds, which is the fourteen false hits the spec measured.
reset_base 'the adopter keeps its backlog in BACKLOG.md'
arm "green: a basename renamed away from under memory/ is not a needle" 0 "no undeclared carrier" -- run "$BASE"

# ---- 4. waivers — keyed by TEXT, a COUNT of identical lines (TOOL-dHonouredPark-3, TOOL-dWitnessedBar-16)
# A row is the ledger's `<path>\t<line-text>\t<count>\t<sha>\t<disposition>`; its reason, the helper's
# fourth argument, is the record's and never the row's. Tab-separated rows are unreadable written
# inline, so one helper writes them and the arms below read as what they assert.
wrow() { printf '%s\t%s\t%s\tabcdef12\tseeded\n' "$1" "$3" "$2"; }
CARRIER='see parallel-coding-governance.domain-rules.md for the checklists'

reset_base "$CARRIER"
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'deliberate, migration prose'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "green: a declared waiver silences its own hit" 0 "1 declared waiver(s)" -- run "$BASE"

# THE ARM THE WHOLE RE-KEY EXISTS FOR. Under line keying this redded, twice in one build, for a
# change that had nothing to do with the waiver.
reset_base 'an unrelated line inserted above the carrier' "$CARRIER"
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'deliberate, migration prose'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "green: a DIFFERENT line above the carrier does not unpin the waiver" 0 "1 declared waiver(s)" -- run "$BASE"

# A waiver whose carrier is gone must red, or the list stops shrinking.
reset_base
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'the carrier this excuses was already removed'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: a waiver whose carrier is gone is stale" 1 "stale waiver(s)" -- run "$BASE"

# REWORDING is the one drift the text key does NOT survive, and that is intended: a reworded line is
# a line whose waiver should be re-read. The message is the UNWAIVED one, not the stale one, because
# the unwaived report comes first and exits — asserted as it behaves rather than as it reads better.
reset_base 'see parallel-coding-governance.domain-rules.md for the checklist'
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'deliberate, migration prose'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: a REWORDED carrier is no longer waived" 1 "names a path this repo DELETED" -- run "$BASE"

# A waiver must not silence a DIFFERENT line in the same file.
reset_base 'filler' 'see parallel-coding-governance.domain-rules.md here'
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'waives text that is not here'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: a waiver whose text names no line does not cover this hit" 1 "names a path this repo DELETED" -- run "$BASE"

# N IDENTICAL CARRIERS NEED N ROWS. Waiving one occurrence leaves the others unwaived, and an
# unwaived hit reds. This is the case the ordinal exists for and the case rev-2 of the spec got
# wrong, asserting that one ordinal-bearing row could clear it.
reset_base "$CARRIER" "$CARRIER"
{ printf '# waivers\n'; wrow README.md 1 "$CARRIER" 'first occurrence only'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: two identical carriers, one row — the second is unwaived" 1 "names a path this repo DELETED" -- run "$BASE"

reset_base "$CARRIER" "$CARRIER"
{ printf '# waivers\n'; wrow README.md 2 "$CARRIER" 'both occurrences'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "green: two identical carriers, one row of count 2" 0 "2 declared waiver(s)" -- run "$BASE"

# A count above the identical lines present is a row that waives more than is there, and reds as an
# occurrence that resolves to nothing rather than as a silent slack.
reset_base "$CARRIER"
{ printf '# waivers\n'; wrow README.md 2 "$CARRIER" 'one more than is there'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: a count above the identical lines present is stale" 1 "no occurrence 2 of that text" -- run "$BASE"

# A MALFORMED count is its own refusal, distinct from a stale row: the factory refuses a count that is
# not a positive integer, and the gate names the row rather than reading it as absent.
for bad in 0 zero '' -1; do
  reset_base "$CARRIER"
  { printf '# waivers\n'; wrow README.md "$bad" "$CARRIER" 'count is not a positive integer'; } > "$WAIVED"
  ( cd "$BASE" && git add -A )
  arm "red: count [$bad] is MALFORMED, not stale" 1 "MALFORMED waiver row" -- run "$BASE"
done

# A row naming a file that is not there resolves to nothing and is stale BY THAT REASON. Without this
# the branch is unreachable in the ordinary case, because a gone file usually leaves its carrier
# behind as an unwaived hit and that report exits first.
reset_base
{ printf '# waivers\n'; wrow NO-SUCH-FILE.md 1 'text that is not a carrier anywhere' 'names a file that is gone'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "red: a row naming an absent file is stale, with its own reason" 1 "file is gone" -- run "$BASE"

# THE `awk -v` TRAP, armed on the shape that bit the real registry. A -v assignment expands backslash
# sequences, so a carrier holding a literal \n compares unequal to itself and the row reads stale for
# a reason nobody can see. ENVIRON does not expand, and this arm is what proves it.
BSLASH='printf "# ARCH \\n" and parallel-coding-governance.domain-rules.md'
reset_base "$BSLASH"
{ printf '# waivers\n'; wrow README.md 1 "$BSLASH" 'carrier text holds a literal backslash-n'; } > "$WAIVED"
( cd "$BASE" && git add -A )
arm "green: a carrier holding a literal backslash-n still resolves" 0 "1 declared waiver(s)" -- run "$BASE"

# ---- 5. anti-vacuity — the arms that matter ------------------------------------------------------
# A repo that has never deleted anything must REFUSE, not report clean. This is the shape the gate
# exists to avoid being: a selector matching nothing prints nothing, and nothing is what a pass
# prints (memory/gotchas/vacuous-selector-empty-population.md).
NODEL="$TMPROOT/nodel"
mkdir -p "$NODEL/${PFX}"
( cd "$NODEL" && git init -q && git config core.autocrlf false \
    && git config user.email t@t && git config user.name t )
cp "$GATE_SRC" "$NODEL/${PFX}check-dead-paths.sh"
printf 'nothing was ever deleted here\n' > "$NODEL/README.md"
( cd "$NODEL" && git add -A && git commit -qm seed )
arm "refuse: a repo with no deletion history is not a clean verdict" 2 "the derivation is broken, not the tree clean" -- run "$NODEL"

# A repo that HAS deleted things, but not the frozen sentinel, must red on the sentinel — this is the
# arm that catches a derivation which silently stops finding gov's own deleted companions.
SENT="$TMPROOT/sentinel"
mkdir -p "$SENT/${PFX}"
( cd "$SENT" && git init -q && git config core.autocrlf false \
    && git config user.email t@t && git config user.name t )
cp "$GATE_SRC" "$SENT/${PFX}check-dead-paths.sh"
printf 'x\n' > "$SENT/unrelated.md"; printf 'y\n' > "$SENT/README.md"
( cd "$SENT" && git add -A && git commit -qm seed )
( cd "$SENT" && git rm -q unrelated.md && git commit -qm del )
arm "red: the frozen sentinel missing from the derived set" 1 "frozen sentinel" -- run "$SENT"
arm "red: and it says the derivation broke, not that the tree is clean" 1 "DERIVATION is broken" -- run "$SENT"

# The RENAME half has its own sentinel, read against that half alone: a repo that deleted the
# deletion sentinel but never renamed the rename one must red on it, or an empty rename read — a
# config with rename detection off, a broken `--diff-filter=R` — would pass unseen.
mkrepo "$TMPROOT/norename" norename || exit 2
arm "red: the frozen RENAME sentinel missing from the rename half" 1 "frozen rename sentinel" -- run "$TMPROOT/norename"

# A repo that HAS deletions but where every deleted basename was re-added leaves the needle set empty
# AFTER filtering, which is a different branch from "git reports no deletion at all". It fired by
# accident while this suite was being written and nothing pinned it, which is how a branch goes quiet.
# Exit 1 (the gate ran and found its own inputs wrong), not 2 (this repo cannot be graded at all).
EMPTY="$TMPROOT/emptyneedles"
mkdir -p "$EMPTY/${PFX}sub"
( cd "$EMPTY" && git init -q && git config core.autocrlf false \
    && git config user.email t@t && git config user.name t )
cp "$GATE_SRC" "$EMPTY/${PFX}check-dead-paths.sh"
printf 'x\n' > "$EMPTY/moved.md"; printf 'y\n' > "$EMPTY/README.md"
( cd "$EMPTY" && git add -A && git commit -qm seed )
( cd "$EMPTY" && git rm -q moved.md && git commit -qm remove )
printf 'x\n' > "$EMPTY/${PFX}sub/moved.md"
( cd "$EMPTY" && git add -A && git commit -qm readd )
arm "red: every deleted basename re-added leaves an EMPTY needle set" 1 "needle set is EMPTY" -- run "$EMPTY"

# ---- 6. a MOVED name is NOT dead -----------------------------------------------------------------
# Deleting a file from one directory and re-adding it in another leaves the NAME resolvable, and a
# gate that reds on it would forbid every move. Asserted POSITIVELY — a carrier naming the moved file
# is planted and the gate must still return its named clean verdict — because an arm that merely
# checks the name is absent from `--needles` passes just as well when the whole derivation is broken.
#
# The moved file is deliberately NOT the frozen sentinel: re-adding that name anywhere would make the
# sentinel resolve again and red the derivation arm, which is the gate working as designed. So the
# fixture keeps the sentinel deleted and moves a third file.
#
# DELETED AND RE-ADDED IN SEPARATE COMMITS, not a `git mv` in one. Before the rename half existed a
# rename was invisible to the derivation, so a `git mv` fixture exercised NOTHING here — it passed
# whether or not the tracked-suffix filter existed. Measured: the first draft of this arm used one
# and was green against a gate whose filter had never run. This arm grades the deletion half.
mkrepo "$TMPROOT/readd" || exit 2
mkdir -p "$TMPROOT/readd/docs"
printf 'moved, not deleted\n' > "$TMPROOT/readd/moved-note.md"
( cd "$TMPROOT/readd" && git add -A && git commit -qm addmoved )
( cd "$TMPROOT/readd" && git rm -q moved-note.md && git commit -qm removemoved )
printf 'moved, not deleted\n' > "$TMPROOT/readd/docs/moved-note.md"
( cd "$TMPROOT/readd" && git add -A && git commit -qm readdelsewhere )
printf 'see moved-note.md for the note\n' >> "$TMPROOT/readd/README.md"
( cd "$TMPROOT/readd" && git add -A && git commit -qm carrier )
arm "green: a deleted name re-added elsewhere still resolves" 0 "no undeclared carrier" -- run "$TMPROOT/readd"
arm "and the sentinel still anchors that repo's derivation" 0 "parallel-coding-governance.domain-rules.md" -- run "$TMPROOT/readd" --needles

# ---- 6b. the GENERIC TAIL, which is the only thing the suffix filter actually guards -------------
# The `gone` step already drops a deleted BASENAME the tree still carries, so that filter is not what
# the awk suffix pass is for. Its job is the derived TAIL: deleting `legacy.kit.toml` yields the tail
# `kit.toml`, and this tree carries a dozen live files by that name — unfiltered, every one of their
# mentions becomes a violation and the gate is unusable. Verified by disabling the pass: this arm is
# the one that reds, and the re-add arm above stays green either way.
mkrepo "$TMPROOT/gentail" || exit 2
mkdir -p "$TMPROOT/gentail/${PFX}live"
printf 'a live descriptor\n' > "$TMPROOT/gentail/${PFX}live/kit.toml"
printf 'a legacy descriptor\n' > "$TMPROOT/gentail/legacy.kit.toml"
( cd "$TMPROOT/gentail" && git add -A && git commit -qm seedtail )
( cd "$TMPROOT/gentail" && git rm -q legacy.kit.toml && git commit -qm droplegacy )
printf 'every entry declares a kit.toml beside it\n' >> "$TMPROOT/gentail/README.md"
( cd "$TMPROOT/gentail" && git add -A && git commit -qm mention )
arm "green: a derived tail that still names a tracked file is NOT a needle" 0 "no undeclared carrier" -- run "$TMPROOT/gentail"
arm "and the full deleted basename is still derived alongside it" 0 "legacy.kit.toml" -- run "$TMPROOT/gentail" --needles

# ---- 7. usage ------------------------------------------------------------------------------------
arm "an unknown verb is a usage refusal" 2 "usage:" -- run "$BASE" --frobnicate

if [ "$FAIL" -ne 0 ]; then
  echo "check-dead-paths.test FAILED — $FAIL of $((PASS+FAIL)) arm(s)"
  exit 1
fi
if [ "$PASS" -lt "$FLOOR_ASSERTIONS" ]; then
  echo "check-dead-paths.test FAILED — $PASS arm(s) executed, below the floor of $FLOOR_ASSERTIONS;"
  echo "check-dead-paths.test a block of arms is stranded past an exit rather than passing"
  exit 1
fi
echo "PASS ($PASS assertions)"
