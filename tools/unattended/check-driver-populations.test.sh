#!/usr/bin/env bash
# check-driver-populations.test.sh — arms for the driver-populations checker. TOOL-aHoistedArms-1.
#
#   bash <kit>/check-driver-populations.test.sh    # "PASS (…assertions)" + exit 0 = good
#
# EVERY RED IS OBSERVED ON A SEEDED COPY. The checker reads the three files beside itself, so each arm
# copies it and its three tracked inputs into a fresh scratch dir, applies one `sed` edit to one input,
# runs the copy and asserts the exit and the line: each break (a parity row dropped, a matrix verb
# dropped, an init-block default dropped) and each liveness refusal. The tracked tree is run too.
# The last arm replaces the inputs with a revision that predates a parity row, read with `git show`
# from the repository this suite sits in; where that revision is absent it prints SKIP, uncounted.
# NO `<prefix>/<kit>/` LITERAL and no spawn-idiom site: HERE is a parameter expansion.
set -u
case $0 in */*) HERE=${0%/*} ;; *) HERE=. ;; esac
CHK="$HERE/check-driver-populations.sh"
INPUTS="unattended.sh unattended.test.sh .unattended.conf.example"
[ -f "$CHK" ] || { echo "FAIL cannot find check-driver-populations.sh beside this test"; exit 2; }
W=$(mktemp -d) || exit 2
trap 'rm -rf "$W"' EXIT
st=0; n=0; k=0
check_has()   { n=$((n+1)); case "$2" in *"$3"*) echo "ok   $1" ;; *) echo "FAIL $1 -- output did not carry '$3'"; st=1 ;; esac; }
check_lacks() { n=$((n+1)); case "$2" in *"$3"*) echo "FAIL $1 -- output carried '$3' and must not"; st=1 ;; *) echo "ok   $1" ;; esac; }
check_same()  { n=$((n+1)); if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 -- got '$2' want '$3'"; st=1; fi; }
seed_kit() { # <dir> -> the checker and its three tracked inputs copied into <dir>
  mkdir -p "$1" && cp "$CHK" "$1/" || exit 2
  for f in $INPUTS; do cp "$HERE/$f" "$1/" || exit 2; done
}
K="$W/k0"   # each arm seeds the next fresh dir and points K at it
seed_next_kit() { k=$((k+1)); K="$W/k$k"; seed_kit "$K"; }

# ---- the tracked tree: exit 0, and the clean line is the last
o=$(bash "$CHK"); rc=$?
check_same "T0 the tracked tree is clean (AC1)" "$rc" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
check_has  "T0 the last line is the counted clean line (AC1)" "${o##*$'\n'}" "driver-populations: parity "
check_lacks "T0 the tracked tree prints no refusal" "$o" "REFUSED"

# ---- AC2 · parity: the --beat row dropped
seed_next_kit; sed -i '/^beat | /d' "$K/unattended.test.sh"
o=$(bash "$K/check-driver-populations.sh"); rc=$?
check_same "AC2 a dropped parity row exits 1" "$rc" "1"
check_has  "AC2 the miss names the population, the verb and PARITY_ROWS" "$o" "driver-populations: parity: the verb --beat has no row in PARITY_ROWS — add one in "
check_has  "AC2 the miss names the suite to edit" "$o" "unattended.test.sh"

# ---- AC3 · matrix: wake dropped from _rf_matrix
seed_next_kit; sed -i '/^_rf_matrix=/s/ wake / /' "$K/unattended.test.sh"
o=$(bash "$K/check-driver-populations.sh"); rc=$?
check_same "AC3 a free-text verb left out of the matrix exits 1" "$rc" "1"
check_has  "AC3 the miss names the population, the verb and _rf_matrix" "$o" "driver-populations: matrix: the free-text verb --wake is not in _rf_matrix — add it, with its run_hostile_verb case, in "
check_has  "AC3 the miss names the suite to edit" "$o" "unattended.test.sh"

# ---- TOOL-dFurnishedOrders-72 S5 · matrix: a usage line spells a placeholder of neither class, then a verb the
# ---- classes name is left out of the matrix. The first is the passing-over this checker did before the classes.
seed_next_kit; sed -i '/^#   unattended[.]sh --repaired /s/<file>/<return file>/' "$K/unattended.sh"
o=$(bash "$K/check-driver-populations.sh"); rc=$?
check_same "DFO72 a placeholder in neither class exits 1" "$rc" "1"
check_has  "DFO72 the miss names the verb and the placeholder" "$o" "driver-populations: matrix: the usage line of --repaired spells <return file>, a placeholder in neither class — add it to PH_FREE, or to PH_CLOSED where every verb that spells it holds the value to a fixed form, in "
seed_next_kit; sed -i '/^_rf_matrix=/s/ register-task / /' "$K/unattended.test.sh"
o=$(bash "$K/check-driver-populations.sh"); rc=$?
check_same "DFO72 a newly classed free-text verb left out of the matrix exits 1" "$rc" "1"
check_has  "DFO72 the miss names the verb" "$o" "driver-populations: matrix: the free-text verb --register-task is not in _rf_matrix — add it, with its run_hostile_verb case, in "

# ---- AC4 · init block: KEEPALIVE_INTERVAL's default dropped
seed_next_kit; sed -i 's/KEEPALIVE_INTERVAL=""; //' "$K/unattended.sh"
o=$(bash "$K/check-driver-populations.sh"); rc=$?
check_same "AC4 an undefaulted conf key exits 1" "$rc" "1"
check_has  "AC4 the miss names the population, the key and the driver" "$o" "driver-populations: init block: the conf key KEEPALIVE_INTERVAL is read by the driver and not defaulted — add KEEPALIVE_INTERVAL=\"\" to the init block in "
check_has  "AC4 the miss names the driver to edit" "$o" "unattended.sh"

# ---- AC5 · each input read from nothing is a refusal, exit 2, naming the population
check_refusal() { # <label> · <file> · <sed edit> · <expected refusal text>
  seed_next_kit; sed -i "$3" "$K/$2"
  o=$(bash "$K/check-driver-populations.sh"); rc=$?
  check_same "AC5 $1 exits 2" "$rc" "2"
  check_has  "AC5 $1 is named" "$o" "$4"
}
check_refusal "a renamed PARITY_ROWS opening" unattended.test.sh 's/^PARITY_ROWS="/PARITY_ROWZ="/' \
  "driver-populations: REFUSED — parity: no PARITY_ROWS=\" line in "
check_refusal "the usage probe without --attest" unattended.sh '/^#   unattended.sh --attest /d' \
  "driver-populations: REFUSED — matrix: the usage probe matched no --attest line in "
check_refusal "an example under the key floor" .unattended.conf.example '21,$d' \
  "driver-populations: REFUSED — init block: "
check_refusal "a renamed _rf_matrix line" unattended.test.sh 's/^_rf_matrix=/_rf_matriz=/' \
  "driver-populations: REFUSED — matrix: no _rf_matrix=\" line, or no word on it, in "
check_refusal "a renamed init-block opening" unattended.sh 's/^MEMORY_ROOT=memory; /MEMORY_ROOT=memoryx; /' \
  "driver-populations: REFUSED — init block: no line opening MEMORY_ROOT=memory; in "

# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, AC6's arms excluded because they SKIP
# where the revision is absent: every arm above ran, and a block stranded past an exit would lower it.
# 22 -> 26 by TOOL-dFurnishedOrders-72: the two arms of the placeholder classes.
FLOOR_ASSERTIONS=26

# ---- AC6 · the inputs at 78cc7c112, before the --check-specs row: the copy, not the live driver, is read
R=78cc7c112
if pfx=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-prefix 2>/dev/null) && git -C "$HERE" cat-file -e "$R^{commit}" 2>/dev/null; then
  seed_next_kit
  for f in $INPUTS; do git -C "$HERE" show "$R:$pfx$f" > "$K/$f" || exit 2; done
  o=$(bash "$K/check-driver-populations.sh"); rc=$?
  check_same "AC6 the inputs at $R exit 1" "$rc" "1"
  check_has  "AC6 the parity line names --check-specs" "$o" "driver-populations: parity: the verb --check-specs has no row in PARITY_ROWS — add one in "
else
  echo "SKIP AC6 — $R is not in this repository's object database"
fi

[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; st=1; }
# THE TRAILER IS UNCONDITIONAL: a red-but-complete run must still carry one, or the pooled runner
# reads it as untrailed and writes no reading (aBatchedArm closing D4).
echo "  ($n assertions executed)"
[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
