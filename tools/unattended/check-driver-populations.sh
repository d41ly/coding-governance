#!/usr/bin/env bash
# check-driver-populations.sh — the driver's three derived populations, read as text. TOOL-aHoistedArms-1.
#
#   bash <kit>/check-driver-populations.sh   # 0 clean · 1 a miss, every one printed · 2 an input read from nothing
#
# It reads the three files beside itself and never sources or runs any of them:
#   parity      every verb on the driver's VERBS_SLUG= and VERBS_INLINE= lines has a row in the
#               suite's PARITY_ROWS block;
#   matrix      every `<...>` placeholder of a usage line's command part, the text before its ` # `
#               description, is in PH_FREE or PH_CLOSED below, and every verb that takes a free one is
#               a word of the suite's _rf_matrix= line. One in neither class is a miss naming the verb
#               and the placeholder (TOOL-dFurnishedOrders-72);
#   init block  every key the example declares and the driver reads outside a comment is assigned in
#               the driver's init block, the contiguous assignment lines from `MEMORY_ROOT=memory; `.
# These were three text arms of unattended.test.sh, moved here so a miss reds in seconds and not at
# the end of an hours-long suite. The suite keeps every behavioural arm; this is the only reader of
# the three populations.
#
# EACH INPUT IS A PROBE. A verb line, the PARITY_ROWS opening or its closing line, the usage probe's
# --attest line, the _rf_matrix= line, the init-block opening and a floor of 8 keys checked: any of
# them read from nothing exits 2 naming the population and the file, never a run of misses or a pass.
#
# WHAT IT DOES NOT CHECK:
#   - whether a parity row EXERCISES its verb: the match is the verb after a `|` anywhere in the row,
#     setup column included. The suite's table run grades the behaviour.
#   - whether a matrix verb has a run_hostile_verb case: the suite's one-line-form arm reds a verb that
#     recorded no exit status.
#   - that a closed-form value is really held by the driver: PH_CLOSED is a declaration, and so is a
#     placeholder that spells its own choices with a `|`. A spelling in both lists reads as closed.
#   - a verb with no usage line, or a value the line describes in words only.
#   - a key the driver reads that the example does not declare, and a key matched inside a longer name
#     on its right side. The match is the suite's, carried as written.
#   - a default that sits below a comment line inside the block: the block ends at the first line that
#     is not an assignment, and the key then reads undefaulted, which is a red and not a pass.
#   - a verb the dispatch runs that is on neither verb line: the dispatch reads those two lines, so
#     such a verb does not run.
#
# NO PROCESS PER MEMBER: every membership test is a `case` over text read once (a probe that spawned
# per member took 6.9 s to 15.4 s on node a). No `$(printf`, `$(dirname` or other spawn-idiom site,
# so HERE is a parameter expansion.
set -u
set -f
export LC_ALL=C
case $0 in */*) HERE=${0%/*} ;; *) HERE=. ;; esac
D="$HERE/unattended.sh"; T="$HERE/unattended.test.sh"; E="$HERE/.unattended.conf.example"
for f in "$D" "$T" "$E"; do
  [ -f "$f" ] || { echo "driver-populations: REFUSED — an input is missing beside the checker: $f"; exit 2; }
done
status=0

# THE PLACEHOLDER CLASSES. Closed where every verb spelling it holds the value to a fixed grammar or a
# closed set, or only looks something up by it; free otherwise, so a doubtful spelling costs a matrix case.
# `leg name` is compared with the legs the run's red-fix records name, and `message file` is git's own
# argument to the commit-msg hook. A placeholder that spells its own choices with a `|` is closed too.
PH_CLOSED="slug|unit|F-id|sha|landed sha|tip|rev|spec|phase|c|cause|class|kind|v|content key|leg name|message file|held-at|seq|utc|epoch"
PH_FREE="text|id|path|p|file|item|n|s"
PH_FREE="$PH_FREE|ids|name|absolute path|a|m|r|b|h|N|body file|build|cond|dir|fleet tag|fork|hashes|instance key|key|node|pass|question id|recipient|red|ref|resolution|row|runId|session|status|sub|subject|tag|who"

# ---- the reads, each with its liveness refusal, before any member is graded
slug=$(sed -n 's/^VERBS_SLUG="\(.*\)"$/\1/p' "$D")
inline=$(sed -n 's/^VERBS_INLINE="\(.*\)"$/\1/p' "$D")
[ -n "${slug// /}" ] && [ -n "${inline// /}" ] || {
  echo "driver-populations: REFUSED — parity: no VERBS_SLUG= or VERBS_INLINE= line, or no word on them, in $D"; exit 2; }
# The block from `PARITY_ROWS="` to the first later line ending in an unescaped `"`, with every
# `|` followed by one space and every line by one, so `| <verb> ` is the suite's `\| *<verb>( |$)`.
rows=$(awk '
  /^PARITY_ROWS="/ && !f { f = 1; line = $0; gsub(/\| */, "| ", line); print line " "; next }
  f { line = $0; gsub(/\| */, "| ", line); print line " "; if ($0 ~ /"$/ && $0 !~ /\\"$/) { c = 1; exit } }
  END { exit (!f ? 3 : (!c ? 4 : 0)) }' "$T")
case $? in
  0) ;;
  3) echo "driver-populations: REFUSED — parity: no PARITY_ROWS=\" line in $T"; exit 2 ;;
  *) echo "driver-populations: REFUSED — parity: the PARITY_ROWS block has no closing line in $T"; exit 2 ;;
esac
usage=""; unknown=""
while read -r v rest; do
  while case $rest in *"<"*">"*) ;; *) false ;; esac; do
    rest=${rest#*<}; ph=${rest%%>*}; rest=${rest#*>}
    case $ph in *"|"*) continue ;; esac
    case "|$PH_CLOSED|" in *"|$ph|"*) continue ;; esac
    case "|$PH_FREE|" in
      *"|$ph|"*) case " $usage " in *" $v "*) ;; *) usage="$usage $v" ;; esac ;;
      *) unknown="$unknown--$v spells <$ph>"$'\n' ;;
    esac
  done
done < <(sed -n '/^#   unattended[.]sh --/{s///;s/ # .*$//;p;}' "$D")
case " $usage " in *" attest "*) ;; *)
  echo "driver-populations: REFUSED — matrix: the usage probe matched no --attest line in $D"; exit 2 ;; esac
matrix=$(sed -n 's/^_rf_matrix="\(.*\)"$/\1/p' "$T")
[ -n "${matrix// /}" ] || {
  echo "driver-populations: REFUSED — matrix: no _rf_matrix=\" line, or no word on it, in $T"; exit 2; }
initblock=$(awk '/^MEMORY_ROOT=memory; /{f=1} f{ if ($0 ~ /^[A-Za-z_][A-Za-z_0-9]*=/) print; else exit } END { exit !f }' "$D") || {
  echo "driver-populations: REFUSED — init block: no line opening MEMORY_ROOT=memory; in $D"; exit 2; }
keys=$(sed -n 's/^\([A-Z_][A-Z_]*\)=.*/\1/p' "$E")
# COMMENTS ARE NOT READS. The suite's `grep "[^A-Z_]<key>"` per key, computed once: every run of
# [A-Z_] the stripped driver holds after a character outside that set, one per line, so a key is read
# exactly when it opens one of those runs.
names=$(sed 's/[[:space:]]#.*$//; /^[[:space:]]*#/d' "$D" | grep -oE '[^A-Z_][A-Z_]+' | cut -c2- | sort -u)
names=$'\n'$names
undefaulted=""; nkey=0
for k in $keys; do
  case $names in *$'\n'"$k"*) ;; *) continue ;; esac
  nkey=$((nkey + 1))
  case $initblock in *"$k="*) ;; *) undefaulted="$undefaulted $k" ;; esac
done
[ "$nkey" -ge 8 ] || {
  echo "driver-populations: REFUSED — init block: $nkey key(s) checked, under the floor of 8, in $E"; exit 2; }

# ---- the members
npar=0
for v in $slug $inline; do
  npar=$((npar + 1))
  case $rows in *"| $v "*) ;; *)
    echo "driver-populations: parity: the verb $v has no row in PARITY_ROWS — add one in $T"; status=1 ;; esac
done
while IFS= read -r u; do
  [ -n "$u" ] || continue
  echo "driver-populations: matrix: the usage line of $u, a placeholder in neither class — add it to PH_FREE, or to PH_CLOSED where every verb that spells it holds the value to a fixed form, in $HERE/${0##*/}"; status=1
done <<<"$unknown"
nmat=0
for u in $usage; do
  nmat=$((nmat + 1))
  case " $matrix " in *" $u "*) ;; *)
    echo "driver-populations: matrix: the free-text verb --$u is not in _rf_matrix — add it, with its run_hostile_verb case, in $T"; status=1 ;; esac
done
for k in $undefaulted; do
  echo "driver-populations: init block: the conf key $k is read by the driver and not defaulted — add $k=\"\" to the init block in $D"; status=1
done
[ "$status" = 0 ] && echo "driver-populations: parity $npar verb(s) rowed · matrix $nmat free-text verb(s) driven · init block $nkey key(s) defaulted"
exit "$status"
