#!/usr/bin/env bash
# check-testsuite-counts.sh — TOOL-cSettledDocket-5. Every self-test the BAR runs must print an
# executed assertion count, in one agreed shape, against a shrink-only floor.
#
#   bash <prefix>/check-testsuite-counts.sh    # silent + exit 0 = good
#
# WHY. `TOOL-cBriefedPilot-23` gave three suites a runtime count and a floor, after one of them had
# printed a hardcoded `PASS (130 assertions)` for its whole life with no counter behind it. The floor
# is what catches a block of arms stranded past an `exit` — the defect that shipped nine dead arms
# while `check-arms.py` certified all nine as armed, because it grades TEXT and not EXECUTION.
#
# Measured when this leg was written: 27 tracked `*.test.sh`, 12 printing no count at all, four
# different spellings among the 15 that did, and 3 floors. So the floor guarded three suites out of
# twenty-seven and there was no agreed shape for a leg to check. Per-suite editing has no end and no
# ratchet: the twenty-eighth suite lands silent and nobody notices.
#
# THE POPULATION IS DERIVED from `<prefix>/gate-legs.json`, never hand-kept. A hand-maintained second
# list is how the retired kit-versions gate grew a duplicate assertion that printed two messages for one
# defect, and the manifest is already the single source for what the bar runs — `run-gates.test.sh`
# treats it that way. A suite nobody runs has no count worth checking.
#
# IT RUNS NOTHING. Executing 27 suites to read their output would re-run the whole bar inside one
# leg; the shape is asserted by reading the file, which costs milliseconds.
KIT_CHECK_TESTSUITE_COUNTS_VERSION=1.0   # gov:kit check-testsuite-counts@1.0 — the deployer's read
set -u
# The manifest sits BESIDE this gate in every install, so its path is derived from this script's own
# directory (captured before the `cd`) and `GATE_LEGS` outranks it, as it does for the runner. A
# literal spelled gov's prefix and exited 2 at every adopter (TOOL-aRepatriatedFork-2 S1).
_self_dir=$(cd "$(dirname "$0")" 2>/dev/null && pwd) || _self_dir=""
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "testsuite-counts: not a git repo"; exit 2; }
cd "$ROOT" || exit 2
_self_pre=$(unset GIT_DIR GIT_WORK_TREE; git -C "$_self_dir" rev-parse --show-prefix 2>/dev/null) || { echo "testsuite-counts: cannot derive this gate's own directory from '$_self_dir', so the manifest beside it cannot be found"; exit 2; }
MANIFEST="${GATE_LEGS:-${_self_pre}gate-legs.json}"
# The `{prefix}` resolution (TOOL-aRepatriatedFork-47), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_prefix_sh -- canonical copy: kit-rel.sh in the gov lib dir (byte-identical; gated)
resolve_prefix_sh() {
  local _rps_s="$1"
  case "${2:-}" in
    ""|.) _rps_s=${_rps_s//"{prefix}/"/}; _rps_s=${_rps_s//"{prefix}"/.} ;;
    *) _rps_s=${_rps_s//"{prefix}"/"$2"} ;;
  esac
  printf '%s\n' "$_rps_s"
}
# <<< resolve_prefix_sh
WAIVERS=memory/project/testsuite-count-waivers.txt
status=0
fail() { echo "TESTSUITE-COUNTS FAILED — $1"; status=1; }

[ -f "$MANIFEST" ] || { echo "testsuite-counts: no $MANIFEST, so the population would be empty and this leg would pass by finding nothing"; exit 2; }

# Every `*.test.sh` the manifest names, deduplicated, from the argv strings rather than the tree, so
# the leg's population and the bar's are one set. A string opening with `:` is a git PATHSPEC, such
# as `:!*.test.sh`, and never a suite. A `{prefix}` token (TOOL-aRepatriatedFork-29 §8 F1) resolves
# to this gate's own directory, which is the tool root the manifest sits in.
suites=$(grep -oE '"[^":][^"]*\.test\.sh"' "$MANIFEST" | tr -d '"' \
  | while IFS= read -r _s; do resolve_prefix_sh "$_s" "${_self_pre%/}"; done | sort -u)
if [ -z "$suites" ]; then
  fail "the gate manifest names no *.test.sh, so this leg would grade an empty population — the vacuous-selector shape it exists to prevent"
  exit "$status"
fi

# The registry is SHRINK-ONLY: a row leaves when its suite complies. Seeded from a measured
# population so the leg lands green; a leg with twelve silent exceptions checks nothing, a leg with
# twelve NAMED ones ratchets.
waived=""
[ -f "$WAIVERS" ] && waived=$(grep -vE '^[[:space:]]*(#|$)' "$WAIVERS" || true)

# THE HARNESS SPELLING, and why it is a second FORM rather than a loophole. gov's lib-dir `lib-selftest.sh`
# suites do not print their own count and do not compare their own floor: `run_arms` does both, and it
# REFUSES a suite that declared fewer arms than its pin before running one of them. The property this
# leg asserts is unchanged — an executed count, a non-zero floor, and something that compares them —
# but two of the three now live one file over. What makes that checkable rather than trusted is that
# gov's lib-dir `lib-selftest.test.sh` arms the comparison directly: an arm asserts a suite below its
# floor reds by name, and another asserts an unparseable floor REFUSES instead of defaulting to 0.
#
# All three clauses are required and each is anchored, for the reason the classic form's are: an
# unanchored pattern is satisfied by the string appearing anywhere, including inside a fixture that
# writes a compliant-looking suite for its own arms.
check_harness_form() { # file -> 0 when it sources the harness, pins a real floor, and runs the arms
  grep -qE '^[[:space:]]*\.[[:space:]]+.*lib-selftest\.sh"?[[:space:]]*$' "$1" || return 1
  grep -qE '^SELFTEST_FLOOR=0+$' "$1" && return 1
  grep -qE '^SELFTEST_FLOOR=[0-9]+$' "$1" || return 1
  grep -qE '^[[:space:]]*run_arms([[:space:]]|$)' "$1"
}

compliant() { # file -> 0 when it prints the agreed shape, pins a real floor, and COMPARES the two
  # ANCHORED on the emitting line. Unanchored, the pattern is satisfied by the string appearing
  # anywhere — including inside a fixture generator that writes a compliant-looking suite for its own
  # arms, which certifies a file by the test data it produces rather than by what it prints.
  grep -qE '^[[:space:]]*(\[ "\$[A-Za-z_][A-Za-z0-9_]*" = 0 \][[:space:]]*&&[[:space:]]*)?echo "PASS \(\$[A-Za-z_][A-Za-z0-9_]* assertions\)"' "$1" || return 1
  # A FLOOR OF ZERO IS NOT A FLOOR. `[0-9]+` accepted it, and a pin nothing can fall below is exactly
  # the decoration this leg exists to remove.
  grep -qE '^FLOOR_ASSERTIONS=0+$' "$1" && return 1
  grep -qE '^FLOOR_ASSERTIONS=[0-9]+$' "$1" || return 1
  # AND THE TWO MUST MEET. A suite can print a count, pin a floor, and never compare them — which is
  # what `check-memory-hygiene.test.sh` did for its whole life at a hardcoded 130. A pin nothing
  # reads is the same nothing as no pin at all.
  grep -qE '\$\{?FLOOR_ASSERTIONS\}?' "$1"
}

while IFS= read -r f; do
  [ -n "$f" ] || continue
  is_waived=0
  case "
$waived
" in *"
$f
"*) is_waived=1 ;; esac
  if [ ! -f "$f" ]; then
    fail "the gate manifest names a self-test this leg cannot read, and skipping it silently removes it from the population: $f"
    continue
  fi
  if compliant "$f" || check_harness_form "$f"; then
    # A STALE waiver reds. A row whose suite now complies silently widens the surface it was written
    # to narrow — the same rule the install-prefix gate's old waiver registry carried.
    [ "$is_waived" = 0 ] || fail "a testsuite-count waiver names a suite that now complies, so the list has stopped shrinking and the row hides nothing: $f in $WAIVERS"
  else
    if [ "$is_waived" = 0 ]; then
      if grep -qE '^SELFTEST_FLOOR=0+$' "$f"; then
        fail "a harness self-test pins SELFTEST_FLOOR of ZERO, which nothing can fall below — a pin that cannot bite is the decoration this leg exists to remove: $f"
      elif grep -qE '^SELFTEST_FLOOR=[0-9]+$' "$f"; then
        fail "a harness self-test pins SELFTEST_FLOOR but never reaches run_arms, or does not source the harness, so nothing prints its executed count and nothing reads the pin: $f"
      elif grep -qE '^FLOOR_ASSERTIONS=0+$' "$f"; then
        fail "a self-test pins a floor of ZERO, which nothing can fall below — a pin that cannot bite is the decoration this leg exists to remove: $f"
      elif grep -qE '^FLOOR_ASSERTIONS=[0-9]+$' "$f"; then
        fail "a self-test pins a floor but does not print the agreed count line, or never compares the two, so nothing reads the pin: $f wants echo \"PASS (\$n assertions)\" and a comparison against it"
      else
        fail "a self-test on the bar prints no executed assertion count against a floor, so a block of its arms could be stranded past an exit and the suite would still report success: $f"
      fi
    fi
  fi
done <<EOF
$suites
EOF

# A waiver naming a path the manifest does not run is dead weight pointing at nothing.
if [ -n "$waived" ]; then
  while IFS= read -r w; do
    [ -n "$w" ] || continue
    case "
$suites
" in *"
$w
"*) ;;
      *) fail "a testsuite-count waiver names a suite the gate manifest does not run, so it waives nothing and outlives what it was written for: $w" ;;
    esac
  done <<EOF
$waived
EOF
fi

exit "$status"
