#!/usr/bin/env bash
# check-method-carriers.test.sh — the self-test for the method-carrier gate.
#
#   bash <prefix>/memory-tree/check-method-carriers.test.sh   # "PASS (…assertions)" + exit 0 = good
#
# Every arm runs against a SCRATCH repo, never this tree: the leg reads `git ls-files`, so a fixture
# built in place would either see gov's real population or need this repo mutated to fail. The green
# control comes FIRST — a leg that reds on everything arms every branch and checks nothing.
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
check_suite_grant "${0##*/}" "the method-carriers self-test leg"
unset CLAUDECODE
HERE="$(cd "$(dirname "$0")" && pwd)"
# THIS SUITE'S OWN DIRECTORY, DERIVED (TOOL-aRepatriatedFork-18 S2). It ships beside its gate, so a
# spelled default resolved only at gov's prefix and nothing ever set it (TOOL-dRetiredFork-39). The
# block is byte-identical to the canonical copy named on its marker line, gated by the parity table
# in the resolve-python self-test.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "FAIL this suite is not inside a git repository"; exit 2; }
LEG="$HERE/check-method-carriers.sh"
TMP=$(mktemp -d) || exit 2
trap 'rm -rf "$TMP"' EXIT
n=0; st=0
hit()  { n=$((n+1)); grep -qF -- "$2" <<<"$1" || { echo "FAIL missing: $2"; st=1; }; }
same() { n=$((n+1)); [ "$2" = "$3" ] || { echo "FAIL $1: expected [$3], got [$2]"; st=1; }; }

seed() { # dir -> a git repo with the kit, a conf, a memory tree and ONE declared carrier
  rm -rf "$1"; mkdir -p "$1/$KIT_REL" "$1/memory/project" "$1/memory/guides"
  # The leg reads its registry through the ledger factory beside it (TOOL-dWitnessedBar-16), so the
  # factory and the two modules it imports travel with it, as an install lays them.
  cp "$LEG" "$HERE/legacy_ledger.py" "$HERE/backlog.py" "$HERE/coverage_join.py" "$1/$KIT_REL/"
  ( cd "$1" && git init -q -b main . && git config user.email t@t.test && git config user.name t )
  printf 'MEMORY_ROOT=memory\n' > "$1/.memory-tree.conf"
  printf '# the method\n' > "$1/memory/guides/BUILD-METHOD.md"
  printf 'See memory/guides/BUILD-METHOD.md for the build method.\n' > "$1/POINTER.md"
  printf '# method-carriers\nPOINTER.md\t1\tabcdef12\tseeded\n' > "$1/memory/project/method-carriers.txt"
  ( cd "$1" && git add -A >/dev/null 2>&1 )
}
run() { ( cd "$1" && bash $KIT_REL/check-method-carriers.sh 2>&1 ); }

R="$TMP/r"

# ---- THE GREEN CONTROL. Without it every red arm below proves only that the leg can complain.
seed "$R"
out=$(run "$R"); rc=$?
same "a conforming tree exits 0" "$rc" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
hit "$out" "1 carrier(s), all declared and pointing"

# ---- check 1: an ABSENT registry is a refusal, not an empty set. This is the arm that keeps the
# ---- whole leg from passing vacuously on a tree that never scaffolded one.
seed "$R"; rm -f "$R/memory/project/method-carriers.txt"; ( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "an absent registry exits 1" "$rc" "1"
hit "$out" ", and an absent registry is not an empty one — scaffold it with 'bash"

# ---- check 2: an EMPTY population is a refusal. If nothing points at the method any more it has
# ---- been unwired, which is louder drift than any undeclared carrier — and it is the shape that
# ---- makes every other arm vacuously true.
seed "$R"; rm -f "$R/POINTER.md"
printf '# method-carriers\n' > "$R/memory/project/method-carriers.txt"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "an empty population exits 1" "$rc" "1"
hit "$out" "at all, so either the method has been unwired or this selector is mis-segmented — an empty population is not a clean one"

# ---- check 3: an UNDECLARED carrier. The drift this leg exists to catch.
seed "$R"
printf 'Also see memory/guides/BUILD-METHOD.md here.\n' > "$R/SNEAKY.md"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "an undeclared carrier exits 1" "$rc" "1"
hit "$out" ", so nobody decided whether it points at the method or restates it"
hit "$out" "SNEAKY.md"

# ---- check 4, both directions: a row whose file is GONE, and a row whose file stopped pointing.
seed "$R"
printf '# method-carriers\nPOINTER.md\t1\tabcdef12\tseeded\nVANISHED.md\t1\tabcdef12\tseeded\n' > "$R/memory/project/method-carriers.txt"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "a row for a missing file exits 1" "$rc" "1"
hit "$out" "a declared carrier no longer exists, so its row guards nothing"

seed "$R"
printf 'this file no longer mentions the method\n' > "$R/POINTER.md"
printf 'See memory/guides/BUILD-METHOD.md.\n' > "$R/OTHER.md"
printf '# method-carriers\nPOINTER.md\t1\tabcdef12\tseeded\nOTHER.md\t1\tabcdef12\tseeded\n' > "$R/memory/project/method-carriers.txt"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "a stale row exits 1" "$rc" "1"
hit "$out" ", so its row is stale and would mask the next real one"

# ---- check 5: a carrier that COPIED a section rather than pointing at one.
seed "$R"
printf 'See memory/guides/BUILD-METHOD.md.\n\n## M3 — Forks\n\nRatify the most feature-rich option.\n' > "$R/POINTER.md"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "a copied section exits 1" "$rc" "1"
hit "$out" "a carrier holds a '## M<n>' heading, the method's own section grammar and the shape a COPY takes rather than a pointer"

# ---- The exclusions are real, not decorative: a *.test.sh mentioning the method must NOT red, or
# ---- this very file would red the leg it tests. Same for the memory tree's own records.
seed "$R"
printf 'fixture mentioning memory/guides/BUILD-METHOD.md on purpose\n' > "$R/$KIT_REL/some.test.sh"
printf 'a spec discussing memory/guides/BUILD-METHOD.md at length\n' > "$R/memory/builds-note.md"
( cd "$R" && git add -A >/dev/null 2>&1 )
out=$(run "$R"); rc=$?
same "a test fixture and a memory record are excluded" "$rc" "0"

[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
