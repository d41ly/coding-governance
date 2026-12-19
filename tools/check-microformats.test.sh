#!/usr/bin/env bash
# check-microformats.test.sh — the failing case for every predicate the gate carries.
#
# A gate is not landed until its failing case has been OBSERVED, and a gate with seven predicates
# needs seven observations rather than one. Each arm below feeds a fixture that violates exactly one
# clause and asserts the gate names THAT clause, so a predicate that stops discriminating is caught
# by the arm for the clause it stopped seeing.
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
check_suite_grant "${0##*/}" "the micro-format gate selftest leg"
unset CLAUDECODE
HERE=$(cd "$(dirname "$0")" && pwd)
# The gate sits BESIDE this suite at every prefix, so it is found from here (TOOL-aRepatriatedFork-24
# S5). It was spelled under gov's prefix, which at any other install named a gate that is not there.
GATE="$HERE/check-microformats.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

ASSERTIONS=0
FAILED=0
say_ok()   { ASSERTIONS=$((ASSERTIONS+1)); printf 'arm ok    %s\n' "$1"; }
say_fail() { ASSERTIONS=$((ASSERTIONS+1)); FAILED=$((FAILED+1)); printf 'arm FAIL  %s — %s\n' "$1" "$2"; }

# ONE scratch repo, reused. Every arm rewrites charter.md inside it rather than initialising its
# own: `git init` measured ~7s on this node, and fourteen of them put the suite past its own
# timeout while proving nothing a single repo does not.
WORK="$TMP/repo"
mkdir -p "$WORK"
git -C "$WORK" init -q 2>/dev/null
git -C "$WORK" config user.email t@t; git -C "$WORK" config user.name t

# A fixture the gate PASSES on, so each arm breaks exactly one thing.
fixture() {
  local d=$1
  cat > "$d/charter.md" <<'FIX'
Some prose above the block.

<!-- microformats -->
- `committed — <sha> · <branch> · <subject>`
- `gates — GREEN · <leg> · <leg> …`
- `SPEC — [<unit-id>](<path>) · review <ids|none>`
<!-- /microformats -->

Some prose below it.
FIX
}

# arm <label> <expect: ok|red|cannot> <expected-substring> <sed-script-or-empty>
arm() {
  local label=$1 expect=$2 want=$3 script=${4:-}
  local d="$WORK"
  fixture "$d"
  [ -n "$script" ] && sed -i "$script" "$d/charter.md"
  local out rc
  out=$(cd "$d" && bash "$GATE" charter.md 2>&1); rc=$?
  case "$expect" in
    ok)     [ "$rc" -eq 0 ] && say_ok "$label" || say_fail "$label" "expected 0, got $rc: $out" ;;
    red)    if [ "$rc" -eq 1 ] && printf '%s' "$out" | grep -qF "$want"
            then say_ok "$label"; else say_fail "$label" "expected rc 1 naming '$want', got $rc: $out"; fi ;;
    cannot) if [ "$rc" -eq 2 ] && printf '%s' "$out" | grep -qF "$want"
            then say_ok "$label"; else say_fail "$label" "expected rc 2 naming '$want', got $rc: $out"; fi ;;
  esac
}

arm "control · a conforming block passes" ok ""
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${FAILED:-0}" = 0 ] && echo "PASS (${ASSERTIONS:-1} assertions)" || echo "FAIL (${ASSERTIONS:-1} assertions)"; [ "${FAILED:-0}" = 0 ] && exit 0; exit 1; fi

# --- the could-not-run branch. THREE fence failures, because the anchor is the fence and the arm
# --- for a renamed heading could not be built: the section has no heading to rename.
arm "the fence pair removed is cannot-run, not clean" cannot \
  "not delimited by exactly one fence pair" '/microformats/d'
arm "an unclosed fence is cannot-run" cannot \
  "not delimited by exactly one fence pair" '\|<!-- /microformats -->|d'
arm "a duplicated fence pair is cannot-run" cannot \
  "not delimited by exactly one fence pair" \
  '\|<!-- /microformats -->|a\
<!-- microformats -->\
<!-- /microformats -->'

# --- the anti-vacuity pair
arm "a fenced block with no definition is cannot-run" cannot \
  "encloses no definition line" '/^- `/d'
# Every `want` below is the branch's ENTIRE literal signature, up to its first interpolation — not a
# readable prefix of it. The harness meta-gate requires that, and for a reason: an arm asserting a
# prefix keeps passing after the sentence it was written for has been rewritten around it, so the
# branch silently loses its only proof. A literal word between the sentence and the first
# interpolation is part of the signature too.
arm "a derivation missing its sentinel reds" red \
  "the keyword derivation lost its frozen sentinel member, so the derivation is broken rather than the block being empty: expected to find" \
  's/^- `committed/- `landed/'

# --- one arm per grammar clause
arm "a second joiner reds on the count" red \
  "joiners rather than exactly one, so its head and tail cannot be told apart" \
  's/· <branch> ·/— <branch> ·/'
arm "a field ahead of the joiner reds on POSITION" red \
  "a definition puts a field ahead of its joiner, so the head is not one keyword" \
  's/^- `committed — /- `committed <sha> — /'
# THE GLYPH HEAD, which had a named exemption nothing exercised. The gate carried
# `[ "$head" = "⏳" ] ||` inside a case arm selecting heads that CONTAIN A SPACE — mutually exclusive
# by construction, so the escape could not be taken and no fixture ever put ⏳ in front of the gate.
# The exemption is gone; this arm is the proof the glyph passes on the predicate's own terms.
arm "a ⏳ head passes the POSITION predicate with no exemption" ok "" \
  's/^- `SPEC — .*/- `⏳ — <n> · <what>`/'
arm "a bare parenthesis reds" red \
  "a definition carries a bare parenthesis, which the grammar admits only as markdown-link syntax" \
  's/· <subject>/· (<subject>)/'
arm "a markdown link does NOT red as a parenthesis" ok "" \
  's/· <subject>/· [<x>](<y>)/'
arm "a colon label reds" red \
  "a definition uses a colon as a label, which the grammar admits only glued to a value" \
  's/· <branch>/· branch: <branch>/'
arm "a colon glued to a value does NOT red" ok "" \
  's/· <branch>/· :<port>/'
arm "an upper-case placeholder reds" red \
  "a placeholder is not a lowercase angle-bracket name" 's/<subject>/<SUBJECT>/'

# TOOL-aHonedRuleset-8's closing review found the charter claiming a gate held the field separator
# and the alternation rule when nothing did. These are those arms, each with its negative half.
arm "a semicolon field break reds" red \
  "a definition breaks a tail field on a semicolon, and the grammar admits only ' · '" \
  's/· <subject>/; <subject>/'
arm "the middle dot separator does NOT red" ok "" \
  's/· <subject>/· <subject>/'
arm "a bare ASCII pipe outside a placeholder reds" red \
  "a definition carries a bare ASCII pipe outside a placeholder, and the grammar admits alternation only inside <...>" \
  's/· <subject>/| <subject>/'
arm "an ASCII pipe INSIDE a placeholder does NOT red" ok "" \
  's/<subject>/<subject|topic>/'

# TOOL-aOrientedCast-25: the readers of the fence keep a head's LAST definition and find each marker
# as a WHOLE line, so the source refuses a repeated head and counts no marker inside a longer line.
arm "a head defined twice reds" red \
  "a definition head is defined more than once, so a reader keeping its first definition and one keeping its last read two different shapes" \
  '/^- `gates/a\
- `gates — RED · <leg>`'
# TOOL-dWellOiledMachine-2 AC3: the charter's `next` shape, an alternation inside its placeholder and two
# optional segments in brackets, passes; a second `next` definition beside it reds by check 9.
arm "the next shape with its optional segments passes" ok "" \
  '/^- `gates/a\
- `next — <item tag|none>[ · unit <unit> · actor <actor> · key <instance key>][ · <answer> · <reason>]`'
arm "a second next definition reds" red \
  "a definition head is defined more than once, so a reader keeping its first definition and one keeping its last read two different shapes" \
  '/^- `gates/a\
- `next — <item tag|none>[ · unit <unit> · actor <actor> · key <instance key>][ · <answer> · <reason>]`\
- `next — <item tag>`'
# TOOL-dWellOiledMachine-26 S1: the charter's `step` shape, six fields and a literal word before the last, passes.
arm "the step shape passes" ok "" \
  '/^- `gates/a\
- `step — <build> · <step> · <item> · <role> · <why> · writes <set>`'
# PLAY-dOrderedCharter-2 S5: a field asking for a credential reds, today's `up` field among them, and a
# field naming where the credential lives does not.
arm "a field asking for a credential reds" red \
  "a definition field asks for a credential, and a shape names where one lives, never its value" \
  's/^- `gates — .*/- `up — <service> :<port> · admin <user> · pw <pw-or-where-it-lives>`/'
arm "a field naming where a credential lives does NOT red" ok "" \
  's/^- `gates — .*/- `up — <service> :<port> · admin <user> · creds in <where-they-live>`/'
arm "an opener that is not a whole line is cannot-run" cannot \
  "not delimited by exactly one fence pair" 's/^<!-- microformats -->$/x <!-- microformats -->/'

# PLAY-dOrderedCharter-80 S4: with NO argument a copy of the gate reads the template beside the
# playbook-render kit's engine, found by its anchor `render_playbook.py`, over a fence-less template at
# the repository root; once the kit's template is gone it reads the root one and cannot run. Red before
# S4, when the gate's no-argument subject was the root template alone. The layout is a foreign prefix
# with the kit's home in a variable, so no kit path is spelled (PLAY-dOrderedCharter-81 S1).
KW="$TMP/kit-subject"
KR=vendor/gov    # a foreign prefix: the resolver probes beside the gate, wherever it is installed
KH=playbook      # the home the gate's resolver names, held once so no kit path is spelled
KP="$KW/$KR"
mkdir -p "$KP/$KH"
git -C "$KW" init -q 2>/dev/null
cp "$GATE" "$KP/${GATE##*/}"
: > "$KP/$KH/render_playbook.py"
fixture "$KP/$KH"
mv "$KP/$KH/charter.md" "$KP/$KH/coding-governance-agents.template.md"
printf 'A root template with no fence.\n' > "$KW/coding-governance-agents.template.md"
out=$(cd "$KW" && bash "$KR/${GATE##*/}" 2>&1); rc=$?
label="no argument reads the template beside the playbook-render kit's engine"
[ "$rc" -eq 0 ] && say_ok "$label" || say_fail "$label" "expected 0, got $rc: $out"
rm -f "$KP/$KH/coding-governance-agents.template.md"
out=$(cd "$KW" && bash "$KR/${GATE##*/}" 2>&1); rc=$?
label="no argument and no kit template reads the root template"
case "$rc:$out" in
  2:*"not delimited by exactly one fence pair"*) say_ok "$label" ;;
  *) say_fail "$label" "expected rc 2 naming the fence pair, got $rc: $out" ;;
esac

# TOOL-dLinkedLibrary-55: the gate copied ALONE to a prefix holding no library directory, the
# adopter's shape, so a gate that reads a sibling library file reds here instead of staying green in
# gov. Its failing case is a second copy whose inline region_sh block is replaced by a source of the
# library's region.sh: the assertion observes exit 2 with a line only an absent reader prints, the
# source line's own error excluded, and reads no wording of the gate's. The library's directory name
# is held once in LD, so no kit path is spelled.
PK="$TMP/pfx/kits"
LD=lib
fixture "$WORK"
label="the gate copied alone to a lib-less prefix passes"
if mkdir -p "$PK" && cp "$GATE" "$PK/${GATE##*/}"; then
  out=$(cd "$WORK" && bash "$PK/${GATE##*/}" charter.md 2>&1); rc=$?
  [ "$rc" -eq 0 ] && say_ok "$label" || say_fail "$label" "expected 0, got $rc: $out"
else
  say_fail "$label" "the copy step failed: $PK"
fi
label="a copy sourcing the library's region.sh in place of its inline block cannot run lib-less"
src=". \"\${0%/*}/$LD/region.sh\""
if awk -v src="$src" '
     /^# >>> region_sh/ { print src; skip = 1; next }
     /^# <<< region_sh/ { skip = 0; next }
     !skip' "$PK/${GATE##*/}" > "$PK/stripped.sh" 2>/dev/null; then
  out=$(cd "$WORK" && bash "$PK/stripped.sh" charter.md 2>&1); rc=$?
  if [ "$rc" -eq 2 ] && printf '%s\n' "$out" | grep -vF "$LD/region.sh" | grep -qF region
  then say_ok "$label"
  else say_fail "$label" "expected rc 2 with a region line beside the source line's own error, got $rc: $out"; fi
  # TOOL-dLinkedLibrary-65 S3: the same run read for the gate's own refusal, so deleting its
  # definition guard reds here even though the assertion above admits bash's own error.
  label="a copy with no inline region_sh block refuses naming the block"
  if [ "$rc" -eq 2 ] && [[ $out == *'region_sh block is absent'* ]]
  then say_ok "$label"
  else say_fail "$label" "expected rc 2 naming the absent region_sh block, got $rc: $out"; fi
else
  say_fail "$label" "the strip step failed: $PK/stripped.sh"
fi

printf '\n'
if [ "$FAILED" -ne 0 ]; then
  printf 'check-microformats.test.sh FAILED — %d arm(s)\n' "$FAILED"
  exit 1
fi
FLOOR_ASSERTIONS=23
if [ "$ASSERTIONS" -lt "$FLOOR_ASSERTIONS" ]; then
  printf 'check-microformats.test.sh FAILED — ran %d assertion(s) against a floor of %d\n' \
    "$ASSERTIONS" "$FLOOR_ASSERTIONS"
  exit 1
fi
echo "PASS ($ASSERTIONS assertions)"
