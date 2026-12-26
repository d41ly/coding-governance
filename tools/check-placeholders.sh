#!/usr/bin/env bash
# check-placeholders.sh — the playbook's survival predicate over two FILLED files.
#
#   bash <prefix>/check-placeholders.sh --check A B  # assert no placeholder SURVIVED in two FILLED files
#
# SCOPE. This gate landed asserting the version marker of the shipped template as well; that half is one of
# the claims gov's `govkit.py version` grades (DEPL-dShippedRelease-10 S9), and the placeholders themselves
# are filled by `<prefix>/playbook/`. What remains is the half nothing else checks.
#
# THE SUBJECT SPLIT, which is why the predicate takes explicit targets. In gov the shipped template carries
# placeholders permanently and by design, so an assertion that none survives over it could never go green.
# It is exercised by fixtures in the sibling test, never over the tracked source. The RENDER-side owner of
# survival is the renderer's own `--check`, which reports a placeholder that survives into the DEPLOYED
# charter. It takes TWO operands: an adopter whose charter renders beside a second filled file has two
# subjects, and one operand could not express that.
KIT_CHECK_PLACEHOLDERS_VERSION=1.0   # gov:kit check-placeholders@1.0 — the deployer's read
set -u
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "check-placeholders: not a git repo"; exit 2; }
cd "$ROOT" || exit 2

[ "${1:-}" = "--check" ] && [ $# -eq 3 ] || { echo "usage: $(basename "$0") --check <filled-a> <filled-b>"; exit 2; }
rc=0
for f in "$2" "$3"; do
  [ -f "$f" ] || { echo "check-placeholders: no such file: $f"; exit 2; }
  while IFS= read -r hit; do
    echo "check-placeholders: SURVIVING PLACEHOLDER in $f — ${hit}"
    rc=1
  done < <(grep -noE '\{\{[A-Z][A-Z0-9_]*\}\}' -- "$f" || true)
done
[ "$rc" -eq 0 ] && echo "check-placeholders OK — no placeholder survived in the two filled files"
exit "$rc"
