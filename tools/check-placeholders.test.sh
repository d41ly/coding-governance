#!/usr/bin/env bash
# check-placeholders.test.sh — the arms for <prefix>/check-placeholders.sh.
#
# EVERY ARM ASSERTS A MESSAGE, never an exit code alone. These fixtures are deliberately broken in
# several ways at once is exactly the trap: a fixture that reds for the wrong reason scores a pass
# for the arm that was supposed to prove the right one. So each negative arm greps for the sentence
# it is about.
#
# The `--check A B` arms are the ONLY place the survival predicate runs. It is never pointed at the
# tracked sources, which carry placeholders permanently and by design.
set -u
# ROOT stays: the tracked charter template the survival arm reads sits at the REPO root, which no
# install prefix moves. Dropping it with the gate's prefix left that arm on an unbound variable.
ROOT="$(git rev-parse --show-toplevel)" || exit 2
# The gate sits BESIDE this suite at every prefix, so it is found from here (TOOL-aRepatriatedFork-24
# S5). It was spelled under gov's prefix, which at any other install named a gate that is not there.
GATE="$(cd "$(dirname "$0")" && pwd)/check-placeholders.sh"
PASS=0; FAIL=0
ok() { PASS=$((PASS+1)); }
bad() { FAIL=$((FAIL+1)); echo "  FAIL: $1"; }

# `arm <label> <want-rc> <want-substring> -- <command...>`
arm() {
  local label="$1" want="$2" needle="$3"; shift 4
  local out rc
  out=$("$@" 2>&1); rc=$?
  if [ "$rc" -ne "$want" ]; then bad "$label — wanted rc=$want got $rc: $out"; return; fi
  case "$out" in *"$needle"*) ok ;; *) bad "$label — rc was right but the message was not: $out" ;; esac
}

TMPROOT=$(mktemp -d)
trap 'rm -rf "$TMPROOT"' EXIT

# ---- AC10 — the survival predicate, fixtures ONLY ------------------------------------------------
printf 'all filled in here\n' > "$TMPROOT/filled-a.md"
printf 'and here too\n'       > "$TMPROOT/filled-b.md"
arm "green: --check over two FILLED files" 0 "no placeholder survived" -- \
  bash "$GATE" --check "$TMPROOT/filled-a.md" "$TMPROOT/filled-b.md"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${FAIL:-0}" = 0 ] && echo "PASS (${PASS:-1} assertions)" || echo "FAIL (${PASS:-1} assertions)"; [ "${FAIL:-0}" = 0 ] && exit 0; exit 1; fi

printf 'this one still says {{MEMORY_ROOT}}\n' > "$TMPROOT/unfilled-b.md"
arm "red: --check names a SURVIVING placeholder" 1 "SURVIVING PLACEHOLDER" -- \
  bash "$GATE" --check "$TMPROOT/filled-a.md" "$TMPROOT/unfilled-b.md"
arm "red: --check names the placeholder itself" 1 "{{MEMORY_ROOT}}" -- \
  bash "$GATE" --check "$TMPROOT/filled-a.md" "$TMPROOT/unfilled-b.md"

# The predicate must never be pointed at the tracked source, and this arm PROVES why: the real template
# carries placeholders by design, so it fails --check.
# The SECOND operand is the clean fixture, not the template again: passing one path twice would pass
# identically if the loop read only `$2`, leaving the first-position iteration unproven.
arm "the tracked source FAILS --check, which is why no leg runs it there" 1 "SURVIVING PLACEHOLDER" -- \
  bash "$GATE" --check "$ROOT/coding-governance-agents.template.md" "$TMPROOT/filled-a.md"

# ---- usage refusals ------------------------------------------------------------------------------
arm "--check with one path is a usage refusal" 2 "usage:" -- bash "$GATE" --check "$TMPROOT/filled-a.md"
arm "an unknown verb is a usage refusal" 2 "usage:" -- bash "$GATE" --frobnicate
arm "no verb is a usage refusal, since the bare marker mode left" 2 "usage:" -- bash "$GATE"

if [ "$FAIL" -ne 0 ]; then
  echo "check-placeholders.test FAILED — $FAIL of $((PASS+FAIL)) arm(s)"
  exit 1
fi
echo "check-placeholders.test OK — $PASS arm(s)"
