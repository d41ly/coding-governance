#!/usr/bin/env bash
# check-spec-tokens.test.sh — red/green arms for <prefix>/check-spec-tokens.py (TOOL-dRetiredFork-20).
# TOOL-aBlindedTrial-8 added the guards-join arms: a §4 files-touched path that trips a leg's guard
# owes that leg's name on the §7 leg line.
#
# HERMETIC: every arm runs in a scratch repo under mktemp -d — its own, or one of the two the bar
# arms share and reset between edits — and never touches the real tree, so the suite is safe beside
# the other heavy legs in a concurrent bar.
#
# Each arm asserts an EXIT CODE and, where the message is the point, a substring of stdout. The
# refusal arms matter most: this lint's own failure mode is passing over a population it never
# built, which is the class it exists to catch one level up.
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
check_suite_grant "${0##*/}" "the spec-tokens self-test leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-spec-tokens.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
PFX="${KIT_REL:+$KIT_REL/}"

# The shrink-only assertion floor. A suite that stops running arms must RED rather than report a
# smaller success: `check-testsuite-counts.sh` reads this pin, the printed count, and the comparison
# between them, because a pin nothing reads is the same nothing as no pin.
# RAISED 168 -> 176 by TOOL-dTrueNorth-16: its unparsed-header arm and the restore after it, its two
# conf-read arms and its four one-reader probe arms, each top-level. Counted by reading; OWED: observed
# at the close.
# RAISED 176 -> 181 by TOOL-dTrueNorth-20: its two conf-grammar arms, its two one-grammar probe arms and
# its one date-pattern arm, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 181 -> 189 by TOOL-dTrueNorth-26: its planted-BinOp arm, its six minors probe arms and its
# one-grammar grep arm, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 189 -> 193 by TOOL-dGroundRules-9: the size line's home arm and the size join's three
# switch arms, the padded spec and the grown held spec under warn and the pinned class cap, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 193 -> 194 by TOOL-dGroundRules-32: its overlap-parity arm, top-level. Counted by reading;
# OWED: observed at the close.
# RAISED 194 -> 197 by TOOL-dGroundRules-46: its three source-join arms, bare fence, whole fence and
# bare code span, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 197 -> 199 by TOOL-dGroundRules-63: its two packet-join arms, the live run's hit and the
# landed run's silence, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 199 -> 200 by TOOL-dSafePassage-34: its non-ISO SPEC_AC_ORDER_CUTOFF refusal arm, top-level.
# Counted by reading; OWED: observed at the close.
# RAISED 200 -> 203 by TOOL-dSafePassage-41: its three ac-order arms, the dated red, the blank key and
# the held-out date, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 203 -> 215 by TOOL-dFoldedAudit-4: its twelve supersede-join arms, the phrase in prose, wrapped
# and opening a sentence, in double quotes, a code span and a fence, the hit past the fence, the day
# before, the blank key, and the waiver's hit, report line and --list row, each top-level. Counted by
# reading; OWED: observed at the close.
# RAISED 215 -> 218 by PLAY-dOrderedCharter-63: its three status-header arms, the fenced OPEN example
# below and above a DEFERRED header and the fenced CLOSED example in an OPEN spec, each top-level.
# Counted by reading; OWED: observed at the close.
# RAISED 215 -> 224 by TOOL-dFairHearing-48: its nine arm-labels arms, each top-level. Counted by reading;
# OWED: observed at the close.
# RAISED 224 -> 236 by TOOL-aSmoothedDispatch-5: its twelve --spec arms, one for AC1, two each for AC2,
# AC4 and AC5, four for AC3 and one for AC6, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 236 -> 238 by TOOL-aSmoothedDispatch-8: its two overlay-parity arms, the row span and the summary
# span; the missing-span check counts only as a failure. Counted by reading; OWED: observed at the close.
# RAISED 224 -> 231 by TOOL-dPavedRoad-1: its seven --spec arms, the bare run's untracked DEFERRED spec,
# the ac-order red, the disk sibling's handoff red, the carries and packet skips with no stale row, and
# the two refusals, each top-level. Counted by reading; OWED: observed at the close.
# MERGED at TOOL-aSmoothedDispatch-22's reconcile: the base 224, plus TOOL-dPavedRoad-1's 7, plus this
# branch's 14, less the ten unit 5 arms dropped there = 235. Counted by reading; OWED: observed at the close.
# MERGED at PLAY-dOrderedCharter-83's reconcile of 47ed57fab: main's 235 plus this branch's 3 from
# PLAY-dOrderedCharter-63 = 238. Counted by reading; OWED: observed at the close.
# RAISED 238 -> 245 by TOOL-aNimbleMend-4: its seven --pass-spec arms, one for AC3 and two each for
# AC2, AC4 and AC5, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 245 -> 248 by TOOL-aClearedLedger-5: its three direct-check assertions beside the parity arm,
# the constants' equality, the staged derivation and the staged spellings, each top-level. Counted by
# reading; OWED: observed at the close.
# RAISED 248 -> 252 by TOOL-aClearedLedger-11: its two staged assertions, the wrapper spellings and the
# option pair, and its two command-line arms over a manifest carrying a ceiling, each top-level; the
# staged spellings assertion it widens was counted already. Counted by reading; OWED: observed at the close.
# RAISED 245 -> 246 by TOOL-aBatchedPacket-1: its one packet-join arm, the checker copy with no front
# door beside it, top-level. Counted by reading; OWED: observed at the close.
# RAISED 246 -> 247 by TOOL-aBatchedPacket-2: its one packet-join arm, the checker copy with a marker
# door beside it, top-level. Counted by reading; OWED: observed at the close.
# RECONCILED to 254 at the merge of origin/main into build/aClearedLedger: 245, plus the seven
# TOOL-aClearedLedger-5 and -11 added, plus the two TOOL-aBatchedPacket-1 and -2 added. Summed, not counted.
# RAISED 247 -> 251 by TOOL-aLightenedLoop-3: its four input-record arms, the traced run's parity, the
# record's reads and run, and --input-key's digest and its popen refusal, each top-level. Counted by
# reading; OWED: observed at the close.
# RAISED 251 -> 252 by TOOL-aLightenedLoop-6: its one read-count arm, `AC8 reads 1`, top-level.
# Counted by reading; OWED: observed at the close.
# RECONCILED to 259 at TOOL-aLightenedLoop-8's merge of origin/main: the common base 247 at
# 846d51d39, plus main's 7 (TOOL-aClearedLedger-5 and -11), plus this branch's 5
# (TOOL-aLightenedLoop-3's four and -6's one). Summed, not counted.
# RAISED 259 -> 260 by TOOL-aPiecewiseGrade-3: its one memo arm beside the guards arms, `memo guards
# hit`, top-level. Counted by reading; OWED: observed at the close.
# RAISED 260 -> 275 by TOOL-aPiecewiseGrade-1: its differential arm's 15 assertions, one per step of
# eleven and the AC4, AC5, AC7 and AC6 checks after them, each top-level. Counted by reading; OWED:
# observed at the close.
# RAISED 275 -> 278 by TOOL-aPiecewiseGrade-4: its PG4 arm's 3 assertions after the PG1 arm, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 278 -> 282 by TOOL-aPiecewiseGrade-5: its four nonzero-counter arms, each top-level. Counted by
# reading; OWED: observed at the close.
# RAISED 282 -> 284 by TOOL-aPiecewiseGrade-8: its two counter key-set arms after the PG4 block, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 284 -> 289 by TOOL-dLightToll-1: its five carried-tally arms above the overlap arm, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 289 -> 296 by TOOL-dLightToll-5: its seven packet-scope arms after the input-record arms, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 296 -> 299 by TOOL-aScopedCheck-3: its three arms after the --pass-spec arms, --help, the
# --run-checks refusal and its verdict line, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 299 -> 302 by TOOL-aScopedCheck-1's fix pass: its three --run-checks verdict arms, the clean spec, the
# missing checkers and the two faults, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 302 -> 303 by TOOL-aUntrackedPacket-1: its one packet-join arm, the absent chain registry's
# refusal, top-level. Counted by reading; OWED: observed at the close.
# RAISED 303 -> 304 by TOOL-aUntrackedPacket-1's fix pass: its one packet-join arm, the registry that
# names no chain build, top-level. Counted by reading; OWED: observed at the close.
# RAISED 304 -> 315 by DEPL-dShippedRelease-66: its nine ended-leg arms after the citation arm, and its two
# incremental-mode steps, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 315 -> 321 by DEPL-dShippedRelease-100: its six ended-path arms after the ended-leg arms, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 332 -> 348 by TOOL-dIndexedDesign-2: its 16 overlap assertions, counted by a probe that ran the block alone.
# RAISED 348 -> 350 by TOOL-dIndexedDesign-38: the two slugs `--record` refuses. Counted by reading; OWED: observed at the close.
# RAISED 350 -> 352 by TOOL-dIndexedDesign-46, the closing review's M8 and M9: the tally's kit arm and the bundle arm, both
# top-level. COUNTED by the arms cut out and run alone.
# RAISED 304 -> 318 by TOOL-dIndexedDesign-16: 14 assertions, the design.coverage arms, counted by a probe of that
# block alone, not by a run: the pass runs no suite.
# JOINED 2026-12-28 at dShippedRelease's merge of main, over 304: this build's 17 above and main's 48. Counted by
# adding, not by a run; OWED: observed at the close.
# RAISED 369 -> 371 by DEPL-dShippedRelease-106: its two arms over a DEFERRED spec after the ended-leg arms, each
# top-level. Counted by reading; OWED: observed at the close.
# RAISED 371 -> 373 by DEPL-dShippedRelease-125: its two arms over a DEFERRED spec after the ended-path arms, each
# top-level. Counted by reading; OWED: observed at the close.
FLOOR_ASSERTIONS=373
# RAISED 132 -> 168 at TOOL-dTrueNorth-2, by its 36 carries-join `arm` calls: the clean line, each
# plant's red arm and its green-once-restored arm, the composite waiver, its --list row, the
# bare-path row, the blank key, the non-ISO key, the blank design key, the WONTDO pair and the moved pair.
# RAISED 126 -> 132 at TOOL-aMendedFleet-87, by its six --legs-for `arm` calls: the exact-file
# guard, the directory guard, the glob guard, the footer, the untracked mark and the refusal.
# RAISED 119 -> 126 at TOOL-aMendedFleet-75, by its seven covers-join `arm` calls: the dangling id,
# the count line, the defined id, `none` alone, `none` beside an id, the prose-only id and the field
# on a continuation line.
# RAISED 112 -> 119 at TOOL-aMendedFleet-25, by its seven size-join `arm` calls: the held spec and
# its count, the padded spec, the grown held spec, the terminal spec's stale row, the arm-off line
# and the non-number refusal.
# RAISED 109 -> 112 at TOOL-aRepatriatedFork-54, by its three root-install `arm` calls: the untracked
# bare name, the basename citation and the dotted non-file word.
# RAISED 32 -> 38 at the closing review's F2, F4, F9 and F10, by the static count of the arms they
# added: the quoted-empty flag, the selftest.py hit, the two parity assertions over the manifest,
# the requoted-cutoff arm and the non-ISO cutoff refusal.
# RAISED 38 -> 42 at closing round 2, by the count of `arm`/`pass=` lines its diff added: two
# leg-line cutoff refusals (R7, R11), the `py` launcher hit (R12) and the parity accounting (R3).
# RAISED 42 -> 55 at TOOL-aBlindedTrial-8, by the count of `arm`/`pass=` lines its diff added: the
# guards join's hit and clean pair, the pre-cutoff carrier, the blank key, the non-path token, the
# short sub-head spelling, the absent sub-head, the one-segment near-miss (rc and `--list`), the
# composite waiver and the bare-leg row that does not consume it, and the two refusals (non-ISO,
# relation).
# RAISED 55 -> 62 at the closing diff review of TOOL-aBlindedTrial-7/8 (round 1), by the count of
# `arm` lines its diff added: the breadth pair (R1), the declared-prefix pair (R3), the no-Gates
# precondition (R4) and the exact-file guard pair (R12).
# RAISED 62 -> 66 at round 2 of that review, by the count of `arm`/`pass=` lines its diff added: the
# one-segment root pair (R1: rc and the --list row), the duplicated-entry breadth arm (R7) and the
# no-Gates --list row (R8).
# RAISED 66 -> 67 at round 3 of that review: the dot-token count arm on the one-leg bare-`<prefix>/`
# fixture (R5), where the `<prefix>/./` refusal is load-bearing.
# RAISED 67 -> 80 at the merge of origin/main into TOOL-dDerivedDocket-37, by that unit's 13 `arm`
# calls, which it recorded as 42 -> 55 on a base without the rounds above: base + both deltas. The
# hands-off join's six fixtures add two each for the graded edge, the bullet shape and the counted
# silence, three each for the dated key and the edge-keyed waiver, and one for the H1 join at any
# depth.
# RAISED 67 -> 91 at TOOL-dGatedProse-2, by the count of `arm`/`pass=` lines its diff added: 3 `arm`
# calls and 21 inline increments. The claims join's direct half is fourteen — the two motivating
# blob sentences, the three closed specs' clears, the unwritten key, the fenced copy, the six
# per-arm, uppercase and shouted fixtures, and the live-key disjointness; its process half is ten —
# the six staged breaks, the report line twice, the --list rows and the hit as the report prints it.
# RAISED 91 -> 95 at the closing diff review of dGatedProse (round 1), by the count of `arm`/`pass=`
# lines its fold added: 2 `arm` calls for R1's composite claims token and 2 inline increments for
# R3's tilde fences, each observed RED against the checker before the fold.
# RAISED 95 -> 96 at round 2 of that review (F3): one inline increment for the arm that uses the
# composite waiver token alone and expects green, observed RED against a copy that never waives a claim.
# MERGED 109 at the dDerivedDocket x origin/main reconcile: base 67 + ours' 13 (67 -> 80, the hands-off
# join above) + theirs' 29 (67 -> 96, the claims join and its review rounds).
LINT="$(cd "$(dirname "$0")" && pwd)/check-spec-tokens.py"
# The launcher is RESOLVED by running it; `PY=` overrides. A bare default here was the
# parameter-default shape the resolver ban now catches. TOOL-aRepatriatedFork-46: the resolver is
# carried INLINE; it was sourced from the library directory beside this suite, which ships nowhere.
# >>> resolve_python — canonical copy: resolve-python.sh in gov's lib dir (byte-identical; gated)
resolve_python() {
  # Candidates in order: the caller's own published override, then $GOV_PYTHON, then the three
  # launcher names. Every candidate is ONE WORD — `py -3` cannot work here, because the probe quotes
  # the candidate and every consumer uses "$PY" as a single word (measured: exit 127).
  # THE FLOOR is declared once, in python-floor.txt in gov's lib dir. The literal below is its
  # generated copy, held equal to it by the floor module's `check` and by these blocks' parity rows,
  # because a copy-installed kit has no lib dir to read. A candidate that runs below it is passed
  # over and named, exactly as a candidate that does not run.
  _rp_floor="3.15"
  _rp_fv=$(( ${_rp_floor%%.*} * 1000 + ${_rp_floor#*.} ))
  # THE BAR'S OWN RESOLUTION, taken with no spawn (TOOL-aMeasuredDrag-11). The run-gates runner
  # exports GATE_RESOLVED_PY as four lines: the version, the launcher it resolved, and GOV_PYTHON and
  # PATH as it saw them. With no caller override the loop below is decided by GOV_PYTHON, PATH and the
  # floor, so a memo matching both byte for byte, at or above THIS floor, is what the loop would print.
  # Anything else, malformed or partial included, is ignored and the loop runs. Only an absolute
  # launcher is admitted (TOOL-aMeasuredDrag-12): a relative one names another file once a leg
  # changes directory, and a bare name does too under a PATH holding `.`.
  _rp_re=$'^([0-9]+)\\.([0-9]+)\n(/[^\n]*|[A-Za-z]:/[^\n]*|[A-Za-z]:\\\\[^\n]*)\n([^\n]*)\n(.*)$'
  if [ -z "${1:-}" ] && [[ ${GATE_RESOLVED_PY:-} =~ $_rp_re ]] \
    && [ "${BASH_REMATCH[4]}" = "${GOV_PYTHON:-}" ] && [ "${BASH_REMATCH[5]}" = "$PATH" ] \
    && [ $(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} )) -ge "$_rp_fv" ]; then
    printf '%s\n' "${BASH_REMATCH[3]}"
    return 0
  fi
  _rp_tried=""; _rp_seen=""; _rp_best=""; _rp_bv=0; _rp_bver=""; _rp_o1=""; _rp_og=""; _rp_i=0
  for _rp_c in "${1:-}" "${GOV_PYTHON:-}" python3 python py; do
    _rp_i=$((_rp_i + 1))
    [ -n "$_rp_c" ] || continue
    _rp_tried="$_rp_tried $_rp_c"
    # ONE spawn per candidate, isolated: its major.minor and its own executable, forward-slashed,
    # because a backslashed C:\ path handed to MSYS bash loses its separators.
    _rp_out=$("$_rp_c" -I -c 'import sys; print("%d.%d" % sys.version_info[:2], sys.executable.replace("\\", "/"))' 2>/dev/null) || _rp_out=""
    _rp_out=${_rp_out%$'\r'}
    if [[ ${_rp_out%% *} =~ ^([0-9]+)\.([0-9]+)$ ]]; then
      _rp_cv=$(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} ))
      if [ "$_rp_cv" -ge "$_rp_fv" ]; then
        # An override, the caller's or GOV_PYTHON, names the command a consumer spawns, a wrapper
        # or a venv launcher included, and is echoed as given. Only the three launcher names give
        # way to the direct executable where the probe named a file; the launcher's own name
        # otherwise. The `[ -f ]` HOLDS on a Windows App Execution Alias, so a Store Python whose
        # own sys.executable is an alias is echoed as printed: a gap the run-gates kit's
        # check_app_alias closes for the legs it measures, and this block does not.
        _rp_exe=${_rp_out#* }
        if [ "$_rp_i" -gt 2 ] && [ "$_rp_exe" != "$_rp_out" ] && [ -f "$_rp_exe" ]; then printf '%s\n' "$_rp_exe"; else printf '%s\n' "$_rp_c"; fi
        return 0
      fi
      _rp_why="ran ${_rp_out%% *}, below the floor $_rp_floor"
      if [ "$_rp_cv" -gt "$_rp_bv" ]; then _rp_best=$_rp_c; _rp_bv=$_rp_cv; _rp_bver=${_rp_out%% *}; fi
    else
      _rp_why="did not run"
    fi
    _rp_seen="${_rp_seen}resolve_python:   $_rp_c: $_rp_why"$'\n'
    [ "$_rp_i" != 1 ] || _rp_o1=$_rp_why
    [ "$_rp_i" != 2 ] || _rp_og=$_rp_why
  done
  {
    echo "resolve_python: no usable python launcher at the floor $_rp_floor (python-floor.txt in gov's lib dir)."
    echo "resolve_python: Each candidate was RUN with -I -c — being on PATH is not evidence (the Microsoft Store"
    echo "resolve_python: python3 stub answers \`command -v\` and exits 9009 without running anything)."
    printf '%s' "$_rp_seen"
    if [ -n "${1:-}" ]; then
      echo "resolve_python: the caller's override '$1' was tried FIRST and $_rp_o1."
    fi
    if [ -n "${GOV_PYTHON:-}" ]; then
      echo "resolve_python: GOV_PYTHON is set to '$GOV_PYTHON' and $_rp_og. An override that is"
      echo "resolve_python: set and unusable is THIS failure, never a silent fall-through — the"
      echo "resolve_python: operator believes they chose, and would not have."
    fi
    # THE INSTALL COMMAND, as platforms.provision says. The policy kit's own reader answers it at the
    # landed revision, run by the newest candidate that ran, since its tomllib needs 3.11, and never
    # through the policy shim, which resolves a launcher itself and would re-enter this refusal.
    _rp_prov=name; _rp_pwhy=""
    if [ -z "$_rp_best" ]; then
      _rp_pwhy="no reader ran, because no candidate ran"
    elif [ "$_rp_bv" -lt 3011 ]; then
      _rp_pwhy="no reader ran, because the newest candidate that ran, $_rp_best, is $_rp_bver, below the 3.11 the reader needs"
    else
      IFS= read -r -d '' _rp_rkd <<'RKD' || :
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir
RKD
      case "${BASH_SOURCE[0]:-}" in */*) _rp_here=${BASH_SOURCE[0]%/*} ;; *) _rp_here=. ;; esac
      _rp_kit=$("$_rp_best" -I -c "${_rp_rkd%$'\n'}"'
import sys
try:
    print(resolve_kit_dir("policy", "policy.py", sys.argv[1]).as_posix())
except LookupError as e:
    sys.exit(str(e))' "$_rp_here" 2>&1) || _rp_pwhy="no reader ran, because ${_rp_kit%$'\r'}"
      if [ -z "$_rp_pwhy" ]; then
        _rp_kit=${_rp_kit%$'\r'}
        _rp_val=$("$_rp_best" "$_rp_kit/policy.py" get platforms.provision 2>/dev/null) || _rp_pwhy="the reader, policy.py get, exited $?"
        _rp_val=${_rp_val%$'\r'}
        case "$_rp_pwhy:$_rp_val" in
          :name|:uv|:off) _rp_prov=$_rp_val ;;
          :*) _rp_pwhy="the reader, policy.py get, printed '$_rp_val', which is no value of the key" ;;
        esac
      fi
    fi
    [ -z "$_rp_pwhy" ] || echo "resolve_python: platforms.provision reads its catalogue default, name: $_rp_pwhy."
    if [ "$_rp_prov" = uv ]; then
      if [ ! -t 2 ]; then _rp_no="not offered, because stderr is not a terminal"
      elif ! uv --version >/dev/null 2>&1; then _rp_no="not offered, because uv does not run"
      else
        printf 'resolve_python: platforms.provision is uv. Run `uv python install %s` now? [y/N] ' "$_rp_floor"
        _rp_a=""; read -r _rp_a </dev/tty || :
        if [ "$_rp_a" = y ]; then
          uv python install "$_rp_floor" || :
          echo "resolve_python: re-run once the floor is on PATH, or name it in GOV_PYTHON."
          _rp_prov=offered
        else
          _rp_no="declined at the prompt"
        fi
      fi
      [ "$_rp_prov" = offered ] || echo "resolve_python: platforms.provision is uv, and the install was $_rp_no."
    fi
    case "$_rp_prov" in
      off) echo "resolve_python: platforms.provision is off, so this refusal names no install command." ;;
      name|uv)
        echo "resolve_python: install the floor with: uv python install $_rp_floor"
        case "${OSTYPE:-}" in msys*|cygwin*|win*) echo "resolve_python: or, on Windows: py install $_rp_floor" ;; esac ;;
    esac
    # LAST, verbatim: the first line names the refusal and this one the candidates, and the lines
    # between them carry the outcomes, the overrides and the install (TOOL-dSafePassage-26 S20).
    echo "resolve_python: tried:$_rp_tried"
  } >&2
  return 1
}
# <<< resolve_python
# >>> refuse_wrong_shell — canonical copy: refuse-wrong-shell.sh in gov's lib dir (byte-identical; gated)
wrong_shell_at() {   # <abs path> <wsl 0|1>; returns 0 when the path is a Windows checkout under WSL
  [ "$2" = 1 ] || return 1
  case "$1" in /mnt/[a-z]/*) return 0 ;; esac
  return 1
}
refuse_wrong_shell() {
  _rws_wsl=0
  { [ -n "${WSL_DISTRO_NAME:-}" ] || [ -e /proc/sys/fs/binfmt_misc/WSLInterop ]; } && _rws_wsl=1
  _rws_p=${BASH_SOURCE[0]:-$0}
  case "$_rws_p" in /*) ;; *) _rws_p=$PWD/$_rws_p ;; esac
  wrong_shell_at "$_rws_p" "$_rws_wsl" || return 0
  echo "refuse_wrong_shell: WSL's bash is running $_rws_p from a Windows checkout under /mnt/;" >&2
  echo "refuse_wrong_shell: run it with Git's bash (C:/Program Files/Git/bin/bash.exe)." >&2
  return 1
}
# <<< refuse_wrong_shell
refuse_wrong_shell || exit 2
[ -n "${PY:-}" ] || PY=$(resolve_python) || exit 2
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: a sibling's through the resolver, which reads the install receipt first.
# A fixture mirrors that layout by the resolved NAME.
# The sibling-kit resolver (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test's parity
# table. A shell consumer runs it with the python it already resolved, so the receipt rung is
# read in Python and never parsed in bash. `resolve_kit_dir <python> <home> <anchor> <here>`
# prints the kit directory REPO-RELATIVE, or the resolver's named refusal on stderr and exits 1.
resolve_kit_dir() {
  local _rkd
  IFS= read -r -d '' _rkd <<'RKD' || :
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir
RKD
  "$1" -c "${_rkd%$'\n'}"'
import sys
try:
    d = resolve_kit_dir(*sys.argv[1:4])
except LookupError as e:
    sys.exit(str(e))
r = next((p for p in (d, *d.parents) if (p / ".git").exists()), d.anchor)
print(d.relative_to(r).as_posix())' "$2" "$3" "$4"
}
RUN_GATES_DIR=$(resolve_kit_dir "$PY" run-gates run-gates.sh "$HERE") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"
GOVKIT_DIR=$(resolve_kit_dir "$PY" govkit govkit.py "$HERE") || exit 2
GOVKIT="${GOVKIT_DIR##*/}"
RUNLOG_DIR=$(resolve_kit_dir "$PY" runlog runlog.py "$HERE") || exit 2
RUNLOG="${RUNLOG_DIR##*/}"
CODEBASE_MAP_DIR=$(resolve_kit_dir "$PY" codebase-map map_lib.py "$HERE") || exit 2
MEMORY_TREE_DIR=$(resolve_kit_dir "$PY" memory-tree design_lib.py "$HERE") || exit 2
MEMORY_TREE="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$MEMORY_TREE_DIR"
pass=0; fail=0
ARM_ARGS=()          # the checker's argv for the next `arm`; empty is the gate's own run (TOOL-aMendedFleet-87)

scratch() {          # $1 = dir. A repo with one live spec, a manifest and an empty waiver file.
  local d=$1
  # ON main: the size join reads its ceiling through the policy reader at the landed revision, which
  # with no remote is local main (TOOL-dGroundRules-9), so a scratch repo on another branch refuses.
  git init -q "$d"; git -C "$d" symbolic-ref HEAD refs/heads/main
  git -C "$d" config user.email t@t.test; git -C "$d" config user.name t
  mkdir -p "$d/memory/builds/tOne/spec" "$d/memory/project" "$d/${PFX}"
  printf '[{"name":"real leg"}]\n' > "$d/${PFX}gate-legs.json"
  # A tool root holds a gate script. At a root install the paths join grades a bare name only when
  # a tracked file carries its extension (TOOL-aRepatriatedFork-54), so without one `nope.sh` is prose.
  printf '#!/bin/sh\n' > "$d/${PFX}gate.sh"
  printf '# waivers\n' > "$d/memory/project/spec-token-waivers.txt"
  cat > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md" <<'SPEC'
# TOOL-tOne-1 — a unit

**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 6. Acceptance criteria

- **AC1** — `{PFX}gate-legs.json` exists.

## 7. Gates

`real leg`.
SPEC
  sed -i "s#{PFX}#${PFX}#g" "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"   # the quoted heredoc cannot expand the prefix
  git -C "$d" add -A >/dev/null; git -C "$d" commit -qm f --no-verify
}

arm() {              # $1 label · $2 expected rc · $3 dir · $4 expected substring · $5 FORBIDDEN one
  local out rc
  out=$(cd "$3" && "$PY" "$LINT" ${ARM_ARGS[@]+"${ARM_ARGS[@]}"} 2>&1); rc=$?
  if [ "$rc" != "$2" ]; then
    echo "arm FAIL  $1 — expected rc $2, got $rc"; echo "$out" | head -3; fail=$((fail+1)); return
  fi
  if [ $# -ge 4 ] && ! printf '%s' "$out" | grep -qF -- "$4"; then
    echo "arm FAIL  $1 — expected output to carry: $4"; echo "$out" | head -3; fail=$((fail+1)); return
  fi
  # TOOL-dDerivedDocket-37: $5 is a substring that must be ABSENT. One arm below needs it. An
  # implementation keying a waiver on the bare token — the exact defect that arm exists to catch —
  # reaches the expected exit code by the WRONG route, through a stale-waiver refusal rather than
  # through the hit, so an arm asserting rc alone passes it. Staged and observed.
  if [ $# -ge 5 ] && printf '%s' "$out" | grep -qF -- "$5"; then
    echo "arm FAIL  $1 — expected output NOT to carry: $5"; echo "$out" | head -3; fail=$((fail+1)); return
  fi
  echo "arm ok    $1"; pass=$((pass+1))
}

base=$(mktemp -d)
if command -v cygpath >/dev/null 2>&1; then base=$(cygpath -m "$base"); fi   # native: python reads these paths inside files, where Git Bash converts nothing
trap 'rm -rf "$base"' EXIT

# 1 — the clean case, and it must GRADE something rather than pass on an empty population
d=$base/clean; scratch "$d"
arm "a conforming spec passes and reports what it graded" 0 "$d" "token(s) graded"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

# 2 — a section 6 criterion naming an untracked path
d=$base/path; scratch "$d"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`'"${PFX}nope.sh"'` exists|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "an untracked witness path in section 6 REDS" 1 "$d" "not tracked by git ls-files"

# 3 — a section 7 name that is not a leg
d=$base/leg; scratch "$d"
sed -i 's|^`real leg`\.|`imaginary leg`.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a section 7 name absent from the manifest REDS" 1 "$d" "not a name in ${PFX}gate-legs.json"

# 4 — a citation past end of file
d=$base/cite; scratch "$d"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|see `'"${PFX}gate-legs.json"':9999`|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a citation beyond end of file REDS" 1 "$d" "lines"

# ---- DEPL-dShippedRelease-66 AC1-AC3: the ended-leg join. `dead leg` is out of the manifest and on a row
#      whose ended-on is the scratch spec's own date, so the first arm grades the boundary day. The
#      staged breaks, at the close: the date compare dropped from `scan_live_spec`, which reds the
#      later-spec arm, and the row lookup dropped, which reds the first.
d=$base/ended; scratch "$d"
en_s=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md; en_f=$d/memory/project/ended-legs.txt
printf '[{"name":"real leg"},{"name":"new leg"}]\n' > "$d/${PFX}gate-legs.json"
sed -i 's|^`real leg`\.|`real leg` · `dead leg`.|' "$d/$en_s"
printf '# ended legs\ndead leg\t2026-09-02\tnew leg\tTOOL-tOne-9\n' > "$en_f"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm ended --no-verify; ended=$(git -C "$d" rev-parse HEAD)
arm "66 AC1 a live spec dated on its leg's ended-on is held by the row, and the line counts it" 0 "$d" "ended-leg join · 1 token(s) · 1 live spec(s) · 1 row(s)" "[leg]"
ARM_ARGS=(--list)
arm "66 AC1 --list names the held token, its retirement and its successor" 0 "$d" "NEAR   [ended] $en_s :: dead leg — ended 2026-09-02 by TOOL-tOne-9, successor: new leg"
ARM_ARGS=()
cp "$d/$en_s" "$d/memory/builds/tOne/spec/2026-09-03-spec-TOOL-tOne-2.md"; git -C "$d" add -A >/dev/null
arm "66 AC2 a spec dated after the row's ended-on REDS on the leg" 1 "$d" "2026-09-03-spec-TOOL-tOne-2.md [leg] \`dead leg\`" "STALE ENDED"
git -C "$d" reset -q --hard "$ended"
printf 'real leg\t2026-09-02\tnone\tTOOL-tOne-9\n' >> "$en_f"
arm "66 AC3 a row naming a leg the manifest still holds REDS" 1 "$d" "STALE ENDED \`real leg\` — ${PFX}gate-legs.json still holds this leg"
git -C "$d" reset -q --hard "$ended"
printf 'gone leg\t2026-09-02\tnone\tTOOL-tOne-9\n' >> "$en_f"
arm "66 AC3 a row no live spec names REDS" 1 "$d" "STALE ENDED \`gone leg\` — no live spec"
printf 'dead leg\t2026-9-2\tnew leg\tTOOL-tOne-9\n' > "$en_f"
arm "66 AC3 a row whose ended-on is no ISO date REDS and holds nothing" 1 "$d" "1 unwaived hit(s), 1 stale row(s)"
printf 'dead leg\t2026-09-02\tno such leg\tTOOL-tOne-9\n' > "$en_f"
arm "66 AC3 a successor absent from the manifest REDS" 1 "$d" "STALE ENDED \`dead leg\` — its successor 'no such leg'"
printf 'dead leg\t2026-09-02\tTOOL-tOne-9\n' > "$en_f"
arm "66 AC3 a row short of a cell REDS and holds nothing" 1 "$d" "is not four tab-separated cells"
printf 'dead leg\t2026-09-02\tnew leg\tTOOL-tOne-9\ndead leg\t2026-09-09\tnew leg\tTOOL-tOne-9\n' > "$en_f"
arm "66 AC3 a second row of one leg REDS" 1 "$d" "an earlier row already names this leg"
git -C "$d" reset -q --hard "$ended"
# DEPL-dShippedRelease-106 AC1: a DEFERRED spec leans on its leg's row as a live one does, and its own names are no hit. The same
# commit flipped to OPEN is held by the row it had. The staged break: `carried` left empty in `main`, which reds the first arm.
sed -i 's|^\*\*Status:\*\* OPEN|**Status:** DEFERRED|' "$d/$en_s"
sed 's|`dead leg`\.|`real leg`.|; s|^\*\*Status:\*\* DEFERRED|**Status:** OPEN|; s|tOne-1|tOne-2|g' "$d/$en_s" > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md"
git -C "$d" add -A >/dev/null
arm "106 AC1 a DEFERRED spec keeps the row of the leg it names" 0 "$d" "ended-leg join · 0 token(s) · 0 live spec(s) · 1 row(s)" "STALE ENDED"
sed -i 's|^\*\*Status:\*\* DEFERRED|**Status:** OPEN|' "$d/$en_s"
arm "106 AC1 and flipped to OPEN it is held by that row, no hit" 0 "$d" "ended-leg join · 1 token(s) · 1 live spec(s) · 1 row(s)" "[leg]"
git -C "$d" reset -q --hard "$ended"

# ---- DEPL-dShippedRelease-100 AC1-AC3: the ended-path join. `x/dead.sh` was tracked and is taken out of
#      the tree, and a row in the same record holds it, its ended-on the scratch spec's own date. The
#      path carries a slash whatever the prefix, since a bare name reads as a leg row. The staged breaks,
#      at the close: the row lookup dropped from the path arm of `scan_live_spec`, which reds the first
#      arm, and the date compare dropped from `read_ended_row`, which reds the later-spec arm.
d=$base/endedpath; scratch "$d"
ep_p=${PFX}x/dead.sh; en_f=$d/memory/project/ended-legs.txt
mkdir -p "$d/${PFX}x"; printf '#!/bin/sh\n' > "$d/$ep_p"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`bash '"$ep_p"'` exits 0|' "$d/$en_s"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm tracked --no-verify
git -C "$d" rm -q "$ep_p"
printf '# ended paths\n%s\t2026-09-02\t%s\tTOOL-tOne-9\n' "$ep_p" "${PFX}gate.sh" > "$en_f"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm endedpath --no-verify; ended=$(git -C "$d" rev-parse HEAD)
arm "100 AC1 a live spec naming a path deleted on its own date is held by the row, and the line counts it" 0 "$d" "ended-path join · 1 token(s) · 1 live spec(s) · 1 row(s)" "[path]"
ARM_ARGS=(--list)
arm "100 AC1 --list names the held path, its retirement and its successor" 0 "$d" "NEAR   [ended-path] $en_s :: $ep_p — ended 2026-09-02 by TOOL-tOne-9, successor: ${PFX}gate.sh" "HIT    [path]"
ARM_ARGS=()
cp "$d/$en_s" "$d/memory/builds/tOne/spec/2026-09-03-spec-TOOL-tOne-2.md"; git -C "$d" add -A >/dev/null
arm "100 AC2 a spec dated after the row's ended-on REDS on the path" 1 "$d" "2026-09-03-spec-TOOL-tOne-2.md [path] \`$ep_p\`" "STALE ENDED"
git -C "$d" reset -q --hard "$ended"
printf '%s\t2026-09-02\tnone\tTOOL-tOne-9\n' "${PFX}x/gone.sh" >> "$en_f"
arm "100 AC3 a path row no live spec names REDS" 1 "$d" "STALE ENDED \`${PFX}x/gone.sh\` — no live spec"
printf '%s\t2026-09-02\t%s\tTOOL-tOne-9\n' "$ep_p" "${PFX}x/nowhere.sh" > "$en_f"
arm "100 AC3 a path row whose successor is untracked REDS" 1 "$d" "STALE ENDED \`$ep_p\` — its successor '${PFX}x/nowhere.sh' is not tracked by git ls-files"
git -C "$d" reset -q --hard "$ended"
mkdir -p "$d/${PFX}x"; printf '#!/bin/sh\n' > "$d/$ep_p"; git -C "$d" add -A >/dev/null
arm "100 AC3 a path row naming a tracked file REDS" 1 "$d" "STALE ENDED \`$ep_p\` — git ls-files still holds this path"
git -C "$d" reset -q --hard "$ended"
# DEPL-dShippedRelease-125 AC34: a DEFERRED spec leans on its path's row as on a leg's, and flipped to OPEN it is held by it. The staged
# break: `ended-path` taken out of the kinds `read_carried_tokens` keeps, which reds the first arm.
sed -i 's|^\*\*Status:\*\* OPEN|**Status:** DEFERRED|' "$d/$en_s"
sed 's|`bash '"$ep_p"'` exits 0|`'"${PFX}gate-legs.json"'` exists|; s|^\*\*Status:\*\* DEFERRED|**Status:** OPEN|; s|tOne-1|tOne-2|g' "$d/$en_s" > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md"
git -C "$d" add -A >/dev/null
arm "125 AC34 a DEFERRED spec keeps the row of the path it names" 0 "$d" "ended-path join · 0 token(s) · 0 live spec(s) · 1 row(s)" "STALE ENDED"
sed -i 's|^\*\*Status:\*\* DEFERRED|**Status:** OPEN|' "$d/$en_s"
arm "125 AC34 and flipped to OPEN it is held by that row, no hit" 0 "$d" "ended-path join · 1 token(s) · 1 live spec(s) · 1 row(s)" "[path]"
git -C "$d" reset -q --hard "$ended"

# ---- TOOL-aRepatriatedFork-54: a REPO-ROOT install grades bare file names, whatever prefix this
# suite sits at. Each fixture is built at the root (PFX emptied in a subshell), so its manifest's
# tool root is the repository root. Observed RED-first on the 56c7befa checker: the first two arms.
rootspec=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md
d=$base/rootbare; ( PFX=; scratch "$d" )
sed -i 's|`gate-legs.json` exists|`nope.sh` exists|' "$d/$rootspec"
git -C "$d" add -A >/dev/null
arm "at a root install an untracked bare file name in section 6 REDS" 1 "$d" "not tracked by git ls-files"
d=$base/rootbase; ( PFX=; scratch "$d" )
mkdir -p "$d/x"; : > "$d/x/kit.toml"
sed -i 's|`gate-legs.json` exists|`gate-legs.json` exists and `kit.toml` is cited|' "$d/$rootspec"
git -C "$d" add -A >/dev/null
arm "at a root install a basename citation of a tracked file is graded and resolves" 0 "$d" "3 token(s) graded"
d=$base/rootword; ( PFX=; scratch "$d" )
sed -i 's|`gate-legs.json` exists|`gate-legs.json` exists and `json.loads` reads it|' "$d/$rootspec"
git -C "$d" add -A >/dev/null
arm "at a root install a dotted word no tracked extension matches is not graded" 0 "$d" "2 token(s) graded"

# ---- TOOL-aJoinedCanon-7: the eight arms this unit owes. Each is named by its own criterion.
# AC4 — a PROSE §7 contributes no leg name and raises the ungraded count, and stays GREEN while the
#       cutoff is blank. This is the silence the report used to keep to itself.
d=$base/prose; scratch "$d"
sed -i 's|^`real leg`\.|The bar, which is the `real leg` leg, plus whatever it drags in.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a prose section 7 contributes nothing and is COUNTED" 0 "$d" "1 live spec(s) carry a Gates heading contributing NO leg name"

# AC5 — a manifest name carrying a `/`. The shape exclusion drops any token with a slash, so before
#       the manifest-first resolution this leg name was discarded UNREAD and the spec looked prose-y.
d=$base/slashleg; scratch "$d"
printf '[{"name":"real leg"},{"name":"'"${PFX}thing"' self-test"}]
' > "$d/${PFX}gate-legs.json"
sed -i 's|^`real leg`\.|`'"${PFX}thing"' self-test`.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a manifest leg name carrying a slash RESOLVES rather than being skipped" 0 "$d" "0 live spec(s) carry a Gates heading contributing NO leg name"

# AC10 — the other excluded shape: a manifest name whose first word is a command verb.
d=$base/verbleg; scratch "$d"
printf '[{"name":"real leg"},{"name":"bash the thing"}]
' > "$d/${PFX}gate-legs.json"
sed -i 's|^`real leg`\.|`bash the thing`.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a manifest leg name opening with a command verb RESOLVES" 0 "$d" "0 live spec(s) carry a Gates heading contributing NO leg name"

# AC8 — the dated demand. A post-cutoff spec whose §7 names no leg REDS...
d=$base/legline; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF="2026-09-01"
' > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|The bar and whatever it drags in.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a post-cutoff section 7 naming no leg REDS" 1 "$d" "contributes no leg name"

# TOOL-aRepatriatedFork-38 — the SAME cutoff with a trailing comment, quoted and then unquoted. The
# old reader demanded nothing after the closing quote, so the quoted one read as BLANK (arm off).
d=$base/leglinenote; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF="2026-09-01"   # a trailing note\n' > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|The bar and whatever it drags in.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a quoted cutoff with a trailing comment still arms the join" 1 "$d" "contributes no leg name"
printf 'SPEC_LEGLINE_CUTOFF=2026-09-01   # a trailing note\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "an unquoted cutoff with a trailing comment still arms the join" 1 "$d" "contributes no leg name"
# rev-3 (the closing review's C4): a `#` OPENING the value is part of the word, as bash reads it, so
# this cutoff is the non-date `#2026-09-01` and is REFUSED by name. The old reader read it as BLANK,
# which switched the join off without a word.
printf 'SPEC_LEGLINE_CUTOFF=#2026-09-01\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a cutoff whose word opens with # is refused as a non-date, never read as off" 1 "$d" "is not an ISO date"

# ...and its PRE-cutoff twin is green, so nothing landed goes retroactively red.
d=$base/leglinepre; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF="2026-09-30"
' > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|The bar and whatever it drags in.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a PRE-cutoff section 7 naming no leg is green" 0 "$d" "carry a Gates heading contributing NO leg name"

# AC9 — a BLANK key turns the arm off over the same tree that reds when it is set.
d=$base/legblank; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF=""
' > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|The bar and whatever it drags in.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a blank SPEC_LEGLINE_CUTOFF turns the arm off" 0 "$d" "blank (arm off)"

# AC11 — the two TIER-1 fixtures. First: no Gates heading at all, post-cutoff. SILENT, and counted in
#        its own field, because under the light profile a spec may legally omit the section.
d=$base/nogates; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF="2026-09-01"
' > "$d/.memory-tree.conf"
awk '/^## 7[.] Gates$/{exit} {print}' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md" > "$d/.tmp.md"
mv "$d/.tmp.md" "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a post-cutoff spec with NO Gates heading is silent" 0 "$d" "1 carry no Gates heading to grade"

# AC11 second: a Gates section at ANOTHER ordinal is still graded there. This is the M13 class — a
# Tier-1 spec that drops the production-readiness checklist numbers its Gates section 6.
d=$base/otherord; scratch "$d"
printf 'SPEC_LEGLINE_CUTOFF="2026-09-01"
' > "$d/.memory-tree.conf"
sed -i 's|^## 7. Gates$|## 6. Gates|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
sed -i 's|^## 6. Acceptance criteria$|## 5. Acceptance criteria|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a Gates section at another ordinal is graded there" 0 "$d" "0 live spec(s) carry a Gates heading contributing NO leg name"

# 5 — an untracked citation path is SKIPPED and COUNTED, never red. Half the real corpus is this.
d=$base/skip; scratch "$d"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|see `run-gates.sh:407`|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "an untracked citation path is skipped, not red" 0 "$d" "citation(s) skipped"
# TOOL-aPiecewiseGrade-5 S5: the `skipped` counter read back nonzero, so a misspelled name reds here.
arm "PG5 AC5 the skip fixture's summary counts its one skipped citation" 0 "$d" "token(s) graded · 1 citation(s) skipped (untracked path)"

# 6 — a waiver with a reason silences the hit and the count is printed
d=$base/waived; scratch "$d"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`'"${PFX}nope.sh"'` exists|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
printf ''"${PFX}nope.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a waived hit with a reason passes" 0 "$d" "waiver(s)"

# 7 — a waiver nothing produces any more REDS: a stale exception cannot hide a live hit
d=$base/stale; scratch "$d"
printf ''"${PFX}gone.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a stale waiver REDS" 1 "$d" "STALE WAIVER"

# 8 — a waiver row the ledger factory refuses REDS: it waives nothing (TOOL-dWitnessedBar-16)
d=$base/noreason; scratch "$d"
printf ''"${PFX}nope.sh"'\tdeliberate, in the old grammar\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a waiver row in the old grammar REDS" 1 "$d" "STALE WAIVER"

# 9 — REFUSALS. An empty population is not a pass.
d=$base/nospec; scratch "$d"
git -C "$d" rm -q "memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
arm "no spec at all REFUSES" 1 "$d" "REFUSING"

# 10 — a TERMINAL spec is a frozen record and is not graded, so it cannot red
d=$base/frozen; scratch "$d"
sed -i 's|\*\*Status:\*\* OPEN|**Status:** CLOSED|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`'"${PFX}nope.sh"'` exists|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a CLOSED spec is frozen, so it refuses rather than grading" 1 "$d" "REFUSING"

# 10b — PLAY-dOrderedCharter-63: a spec's liveness is its status header, the first `**Status:**` line
# outside a fenced block, so a fenced example's status line is never read. One arm per plant; the
# bad witness is arm 2's `nope.sh`, which a graded spec reds on. A fenced example is a backtick fence
# of three lines: the opening marker, the status line, the closing marker.
d=$base/deferred-fenced; scratch "$d"
cat > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md" <<'SPEC'
# TOOL-tOne-2 — a parked unit

**Status:** DEFERRED · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 4. Design

```
**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling
```

## 6. Acceptance criteria

- **AC1** — `{PFX}nope.sh` exists.
SPEC
sed -i "s#{PFX}#${PFX}#g" "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md"
git -C "$d" add -A >/dev/null
arm "a fenced OPEN example below a DEFERRED header is not read, so the spec stays ungraded" 0 "$d" \
  "1 live spec(s) · 1 terminal spec(s) not graded" "nope.sh"
d=$base/fence-above-header; scratch "$d"
cat > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md" <<'SPEC'
# TOOL-tOne-2 — a parked unit

```
**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling
```

**Status:** DEFERRED · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 4. Design

## 6. Acceptance criteria

- **AC1** — `{PFX}nope.sh` exists.
SPEC
sed -i "s#{PFX}#${PFX}#g" "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md"
git -C "$d" add -A >/dev/null
arm "a fenced OPEN example above a DEFERRED header is not the header either" 0 "$d" \
  "1 live spec(s) · 1 terminal spec(s) not graded" "nope.sh"
d=$base/live-fenced-closed; scratch "$d"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`'"${PFX}nope.sh"'` exists|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
sed -i 's|^## 6\. Acceptance criteria|```\n**Status:** CLOSED · rev-1\n```\n\n&|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a fenced CLOSED example does not freeze an OPEN spec, so its hit still REDS" 1 "$d" \
  "not tracked by git ls-files" "REFUSING"

# 11 — the waiver registry itself must exist
d=$base/noreg; scratch "$d"
git -C "$d" rm -q memory/project/spec-token-waivers.txt
arm "an absent waiver registry REFUSES" 1 "$d" "REFUSING"

# 12 — a malformed manifest REFUSES rather than grading zero legs
d=$base/badlegs; scratch "$d"
printf 'not json\n' > "$d/${PFX}gate-legs.json"; git -C "$d" add -A >/dev/null
arm "a manifest that does not parse REFUSES" 1 "$d" "REFUSING"

# ---- TOOL-aDeferredBar-2: the bar join. Ten arms over TWO shared scratch repos rather than ten
#      fresh ones, because the init and first commit are the cost of this leg, not the checker. Each
#      arm is one edit from its family's committed clean state, `git add -A` as above, and the repo is
#      returned to that state with a single reset — never a fresh init. The DATED family's clean state
#      is the `scratch` fixture plus an empty tracked runner, so the paths join stays green over a
#      runner token and the only hit an arm can produce is the bar's; its conf edits stay uncommitted,
#      so the bar line carries `relation unchecked` and a cutoff dated before the commit day is never
#      refused. AC17 alone commits, because the refusal it observes reads the value's commit date.
d=$base/bar; scratch "$d"
mkdir -p "$d/${PFX}${RUN_GATES}" "$d/${PFX}${GOVKIT}"; : > "$d/${PFX}${RUN_GATES}/run-gates.sh"; : > "$d/${PFX}${GOVKIT}/selftest.py"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm runner --no-verify
clean=$(git -C "$d" rev-parse HEAD)
spec="$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"

# AC1 — a post-cutoff §6 bullet backticking the flagged full bar REDS as [bar], with the substitute.
#       The token opens `GATE_`, which NOT_A_TOKEN drops unread unless the bar test runs first.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` is green|' "$spec"
git -C "$d" add -A >/dev/null
arm "a post-cutoff §6 bullet naming the flagged bar REDS as [bar]" 1 "$d" '-spec-TOOL-tOne-1.md [bar] `GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` — a bar or suite is not an acceptance observation'
git -C "$d" reset -q --hard "$clean"

# AC2 — the same token on the §7 leg line REDS: NOT_A_LEG would discard it for its `bash ` opener.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|`real leg` · `GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'`.|' "$spec"
git -C "$d" add -A >/dev/null
arm "the same token on the §7 leg line REDS, read before NOT_A_LEG discards it" 1 "$d" '[bar] `GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'`'
git -C "$d" reset -q --hard "$clean"

# AC3 — three placements that are NOT hits: §4 prose, a §7 `New arm:` line, and the un-backticked
#       body of a fence under a §6 bullet. `--list` prints the first two as NEAR and nothing at all
#       for the fence body, which is the fence exclusion asserted as silence.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
cat > "$spec" <<'SPEC'
# TOOL-tOne-1 — a unit

**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 4. Design

The bar is `GATE_SELFTESTS=1 bash {PFX}{RUN_GATES}/run-gates.sh`, named here in prose.

## 6. Acceptance criteria

- **AC1** — `{PFX}gate-legs.json` exists.
  ```
  bash {PFX}{RUN_GATES}/run-selftests.sh
  ```

## 7. Gates

`real leg`.

New arm: `bash {PFX}check-spec-tokens.test.sh` · stages a break · none
SPEC
sed -i "s#{PFX}#${PFX}#g; s#{RUN_GATES}#${RUN_GATES}#g" "$spec"   # the quoted heredoc cannot expand either
git -C "$d" add -A >/dev/null
arm "a bar token in §4 prose, on a New arm: line and in a fence body is no hit" 0 "$d" "0 pre-cutoff live spec(s) carry one and are not graded"
out=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if [ "$(printf '%s\n' "$out" | grep -c 'NEAR   \[bar\]')" = 2 ] \
   && [ "$(printf '%s\n' "$out" | grep -c 'outside the graded population')" = 2 ] \
   && ! printf '%s\n' "$out" | grep -q 'run-selftests.sh'; then
  echo "arm ok    --list prints exactly two NEAR lines and stays silent on the fence body"; pass=$((pass+1))
else
  echo "arm FAIL  --list — expected exactly two NEAR lines outside the graded population and no fence-body line"
  printf '%s\n' "$out" | grep -E 'NEAR|run-selftests' | head -5; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# AC4 — a PRE-cutoff carrier is green, and COUNTED on the bar line rather than silently skipped.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
git -C "$d" mv "$spec" "$d/memory/builds/tOne/spec/2026-08-30-spec-TOOL-tOne-1.md"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` is green|' "$d/memory/builds/tOne/spec/2026-08-30-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a PRE-cutoff carrier is green, counted and not graded" 0 "$d" "1 pre-cutoff live spec(s) carry one and are not graded"
git -C "$d" reset -q --hard "$clean"

# AC5 — a BLANK key turns the join off over the AC1 tree, and the OFF line still counts the carrier.
printf 'SPEC_DIRECT_CUTOFF=""\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` is green|' "$spec"
git -C "$d" add -A >/dev/null
arm "a blank SPEC_DIRECT_CUTOFF turns the join off and still counts the carrier" 0 "$d" "SPEC_DIRECT_CUTOFF blank (arm off) · 1 live spec(s) carry a bar token"
git -C "$d" reset -q --hard "$clean"

# AC15 — the LIGHT profile: criteria under `## 5.`, Gates under `## 6.`. The ordinal read graded the
#        Gates section as the bullet population and never saw the token; the heading read does.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` is green|; s|^## 6. Acceptance criteria$|## 5. Acceptance criteria|; s|^## 7. Gates$|## 6. Gates|' "$spec"
git -C "$d" add -A >/dev/null
arm "a light-profile spec is graded where its criteria sit, not at the ordinal" 1 "$d" '[bar] `GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'`'
git -C "$d" reset -q --hard "$clean"

# AC16 — the EMPTY flag assignment is the OFF spelling and no hit (rev-1's branch matched it); the
#        same assignment with a value is a hit whatever command follows it.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_FULL= cat '"${PFX}gate-legs.json"'` prints|' "$spec"
git -C "$d" add -A >/dev/null
arm "the EMPTY flag assignment is the OFF spelling and is no hit" 0 "$d" "2 token(s) examined in 1 live spec(s) at/after SPEC_DIRECT_CUTOFF 2026-09-01"
sed -i 's|`GATE_FULL= cat|`GATE_FULL=1 cat|' "$spec"
git -C "$d" add -A >/dev/null
arm "the same flag assignment with a value REDS" 1 "$d" '[bar] `GATE_FULL=1 cat '"${PFX}gate-legs.json"'`'
git -C "$d" reset -q --hard "$clean"

# closing review F9 — the QUOTED empty assignment is the OFF spelling too. rev-3's `\S` read the
# quote as a value and disagreed with the hook, which unquotes it; observed RED-first on that regex.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_FULL="" cat '"${PFX}gate-legs.json"'` prints|' "$spec"
git -C "$d" add -A >/dev/null
arm "the QUOTED empty flag assignment is the OFF spelling and is no hit" 0 "$d" "2 token(s) examined in 1 live spec(s) at/after SPEC_DIRECT_CUTOFF 2026-09-01"
git -C "$d" reset -q --hard "$clean"

# closing review F2 — a whole-suite `selftest.py` FILE is a suite invocation, the same rule as a
# `.test.sh`; the fixture tracks the file so the paths join stays green and the one hit is the bar's.
# A `--selftest` FLAG on another file is the direct check the child prompt admits and is not a hit.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`python '"${PFX}${GOVKIT}/selftest.py"'` is green|' "$spec"   # gov:literal-python — a fixture TOKEN the checker grades, never run
git -C "$d" add -A >/dev/null
arm "a post-cutoff §6 bullet naming a whole-suite selftest.py REDS as [bar]" 1 "$d" '[bar] `python '"${PFX}${GOVKIT}/selftest.py"'`'   # gov:literal-python — the expected hit line, never run
git -C "$d" reset -q --hard "$clean"

# AC17 — a COMMITTED cutoff not strictly past its own commit day is REFUSED before grading, naming
#        the key, the value and the day it compared against. Today's checker grades this tree clean.
printf 'SPEC_DIRECT_CUTOFF="2026-09-02"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm cutoff --no-verify
day=$(git -C "$d" log -1 --format=%cs)
arm "a committed cutoff not strictly past its own commit day is REFUSED before grading" 1 "$d" "REFUSING — SPEC_DIRECT_CUTOFF 2026-09-02 is not strictly past $day"
git -C "$d" reset -q --hard "$clean"

# closing review F10 — a cutoff that is not an ISO date is REFUSED, never armed. rev-3's checker
# graded this fixture at exit 0 with `0 live spec(s) at/after SPEC_DIRECT_CUTOFF 2026-9-15`: set,
# and permanently off. Observed RED-first on that checker.
printf 'SPEC_DIRECT_CUTOFF="2026-9-15"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a non-ISO cutoff is REFUSED rather than reported as set while grading nothing" 1 "$d" "REFUSING — SPEC_DIRECT_CUTOFF 2026-9-15 is not an ISO date"
git -C "$d" reset -q --hard "$clean"

# closing round 2, R7 and R11 — the SAME refusal for EVERY cutoff key, and for the DATE rather than
# the shape. F10 gated SPEC_DIRECT_CUTOFF alone: the checker at 4d177329 printed
# `SPEC_LEGLINE_CUTOFF 2026-9-8` as set at exit 0 over a leg join it never armed, and `2026-13-45`
# passed the shape test with no day in it. Observed RED-first on that checker, both values.
printf 'SPEC_LEGLINE_CUTOFF="2026-9-8"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a non-ISO SPEC_LEGLINE_CUTOFF is REFUSED like the direct key, not reported as set" 1 "$d" "REFUSING — SPEC_LEGLINE_CUTOFF 2026-9-8 is not an ISO date"
printf 'SPEC_LEGLINE_CUTOFF="2026-13-45"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a cutoff with the ISO shape and no such day is REFUSED" 1 "$d" "REFUSING — SPEC_LEGLINE_CUTOFF 2026-13-45 is not an ISO date"
git -C "$d" reset -q --hard "$clean"

# closing round 2, R12 — `py`, the Windows launcher and the resolver's third candidate, is a launcher
# to this reader as it is to the hook. The checker at 4d177329 graded this bullet clean.
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`py '"${PFX}${GOVKIT}/selftest.py"'` is green|' "$spec"   # gov:literal-python — a fixture TOKEN the checker grades, never run
git -C "$d" add -A >/dev/null
arm "a whole-suite selftest.py behind the py launcher REDS as [bar]" 1 "$d" '[bar] `py '"${PFX}${GOVKIT}/selftest.py"'`'   # gov:literal-python — the expected hit line, never run
git -C "$d" reset -q --hard "$clean"

# ---- TOOL-aBlindedTrial-8: the guards join, over the same shared repo and reset the same way. A
#      §4 `### Files touched` path that trips a leg's `guard` in the manifest owes that leg's name on
#      the §7 leg line. Each arm is observed RED-first on the checker at 987c5bec, which read no
#      sub-head and no guard: the hit arms graded clean, the report arms printed no guards line, and
#      the refusal arms never read the key. The fixture spec carries no `## 4.`, so each arm inserts
#      one above the acceptance heading; the manifest gains one leg guarded on `<prefix>/x/`.
GUARD_LEGS='[{"name":"real leg"},{"name":"guarded leg","guard":["'"${PFX}x/"'"]}]'
write_files_touched() {   # $1 = the sub-head line · $2 = the line under it (backticked tokens)
  sed -i "s|^## 6. Acceptance criteria\$|## 4. Design\n\n$1\n\n$2\n\n## 6. Acceptance criteria|" "$spec"
}

# AC2 — a post-cutoff spec declaring `<prefix>/x/thing.sh` whose leg line omits `guarded leg` REDS as
#       [guards], naming the spec, the leg and the path in one composite token.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "a post-cutoff spec whose files-touched trips a guard the leg line omits REDS as [guards]" 1 "$d" '-spec-TOOL-tOne-1.md [guards] `guarded leg <- '"${PFX}x/thing.sh"'` — §4 files-touched names '"${PFX}x/thing.sh"', which trips the guard of leg '"'"'guarded leg'"'"', absent from the §7 leg line'
# ...and the same tree with the leg NAMED is green, and the guards line reports what it examined.
sed -i 's|^`real leg`\.|`real leg` · `guarded leg`.|' "$spec"
git -C "$d" add -A >/dev/null
arm "the same tree with the guarded leg named on the leg line is green and counted as examined" 0 "$d" "guards join · 1 declared path(s) examined in 1 live spec(s) at/after SPEC_GUARD_LEGS_CUTOFF 2026-09-01"
git -C "$d" reset -q --hard "$clean"

# TOOL-aPiecewiseGrade-3 AC2 — `load_design_lib` keeps its first load for the process: over the AC2
#      tree, the checker loaded in process with `load_kit_module` wrapped by a counter prints its
#      [guards] hit and makes no `design_lib` call during `main`, the import-time load already kept.
#      Red with the `lru_cache` decorator removed: every guard check re-enters `load_kit_module`.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
memo_out=$(cd "$d" && "$PY" -c 'import contextlib, importlib.util, io, sys
spec = importlib.util.spec_from_file_location("cst", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
calls, real = [], m.load_kit_module
def counted(name):
    calls.append(name)
    return real(name)
m.load_kit_module = counted
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc = m.main([])
hit = "[guards] `guarded leg <- " + sys.argv[2] + "x/thing.sh`" in buf.getvalue()
print("memo guards hit", hit, "rc", rc, "design_lib loads", calls.count("design_lib"))' "$LINT" "$PFX" 2>&1)
case "$memo_out" in
  *"memo guards hit True rc 1 design_lib loads 0"*) echo "arm ok    TOOL-aPiecewiseGrade-3 AC2 the guards join prints its hit and makes no design_lib load after the first"; pass=$((pass+1)) ;;
  *) echo "arm FAIL  TOOL-aPiecewiseGrade-3 AC2 — expected: memo guards hit True rc 1 design_lib loads 0"; printf '%s\n' "$memo_out" | tail -3; fail=$((fail+1)) ;;
esac
git -C "$d" reset -q --hard "$clean"

# AC6 — the PRE-cutoff twin is green, and COUNTED on the guards line rather than silently skipped.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" mv "$spec" "$d/memory/builds/tOne/spec/2026-08-30-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
arm "a PRE-cutoff spec missing a guarded leg is green, counted and not graded" 0 "$d" "1 pre-cutoff live spec(s) carry a missing guarded leg and are not graded"
git -C "$d" reset -q --hard "$clean"

# AC1 — a BLANK key turns the join off over the AC2 tree, announces it, and still counts the carrier.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF=""\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "a blank SPEC_GUARD_LEGS_CUTOFF turns the join off and still counts the carrier" 0 "$d" "guards join · SPEC_GUARD_LEGS_CUTOFF blank (arm off) · 1 live spec(s) carry a missing guarded leg"
git -C "$d" reset -q --hard "$clean"

# S2 — a token under the sub-head that is not path-shaped (`$KIT`, a deploy-time token) declares
#      nothing: zero paths examined, no hit, no carrier.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`$KIT` · `last-audit`'
git -C "$d" add -A >/dev/null
arm "a non-path token under the sub-head declares no path" 0 "$d" "guards join · 0 declared path(s) examined in 1 live spec(s)"
git -C "$d" reset -q --hard "$clean"

# AC3 — the sub-head spelled WITHOUT the parenthetical is read the same way.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "the short sub-head spelling is read and REDS the same omission" 1 "$d" '[guards] `guarded leg <- '"${PFX}x/thing.sh"'`'
git -C "$d" reset -q --hard "$clean"

# S2 — no sub-head at all is SILENT, and counted in its own field: nothing declared, nothing joined.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a post-cutoff spec with no Files touched sub-head is silent and counted apart" 0 "$d" "1 carry no Files touched sub-head"
git -C "$d" reset -q --hard "$clean"

# AC4 — a path under a BROAD guard only is excluded from the join: green, the report line prints the
#       excluded guard with its leg count, and `--list` prints the path as NEAR so the exclusion
#       announces itself. Broad is BREADTH (closing review round 1, R1): a guard carried by more than
#       BROAD_LEG_FLOOR legs, whatever its depth. The fixture is floor+1 legs sharing bare `<prefix>/`;
#       one leg on `<prefix>/` was the rev-1 fixture, and it is a HIT below now.
BROAD_LEGS='[{"name":"real leg"},{"name":"b1","guard":["'"${PFX}"'"]},{"name":"b2","guard":["'"${PFX}"'"]},{"name":"b3","guard":["'"${PFX}"'"]},{"name":"b4","guard":["'"${PFX}"'"]},{"name":"b5","guard":["'"${PFX}"'"]},{"name":"b6","guard":["'"${PFX}"'"]}]'
printf '%s\n' "$BROAD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "a path matching only a broad guard (floor+1 legs on ${PFX}) is no hit, and the exclusion is printed with its count" 0 "$d" "excluded as broad (carried by more than 5 legs): ${PFX} (6)"
out=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if printf '%s\n' "$out" | grep -qF 'NEAR   [guards] memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md :: '"${PFX}x/thing.sh"' — matches only the broad guard(s) '"${PFX}"' (6 legs)'; then
  echo "arm ok    --list prints the broad-guard match as NEAR [guards]"; pass=$((pass+1))
else
  echo "arm FAIL  --list — expected a NEAR [guards] row for ${PFX}x/thing.sh naming the broad guard and its count"
  printf '%s\n' "$out" | grep -F 'NEAR' | head -3; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# closing review round 1, R1 — the exclusion is BREADTH, not depth. rev-1's predicate read the guard's
# slash count, so on the real manifest `<prefix>/lib/` (30 legs) was joined and `.githooks/` (5 legs)
# was excluded. Two arms, observed RED-first on that checker: a TWO-segment guard carried by floor+1
# legs is excluded (rev-1 redded it), and a ONE-segment guard carried by one leg is joined and hits
# (rev-1 passed it).
printf '[{"name":"real leg"},{"name":"d1","guard":["'"${PFX}x/"'"]},{"name":"d2","guard":["'"${PFX}x/"'"]},{"name":"d3","guard":["'"${PFX}x/"'"]},{"name":"d4","guard":["'"${PFX}x/"'"]},{"name":"d5","guard":["'"${PFX}x/"'"]},{"name":"d6","guard":["'"${PFX}x/"'"]}]\n' > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "a two-segment guard carried by floor+1 legs is excluded by breadth, whatever its depth" 0 "$d" "excluded as broad (carried by more than 5 legs): ${PFX}x/ (6)"
printf '[{"name":"real leg"},{"name":"broad leg","guard":["'"${PFX}"'"]}]\n' > "$d/${PFX}gate-legs.json"
git -C "$d" add -A >/dev/null
arm "a one-segment guard carried by ONE leg is joined and REDS" 1 "$d" '[guards] `broad leg <- '"${PFX}x/thing.sh"'`'
# round 3, R5 — the dot tokens `./`, `../` and `<prefix>/./` declare nothing, asserted where the
# refusal is LOAD-BEARING: on this Gates-carrying spec under a bare `<prefix>/` guard, an admitted
# `<prefix>/./` is `<prefix>/.`, which starts with `<prefix>/` and counts as a second examined path (the R8
# no-Gates fixture could not see it: there the join never runs). Observed RED-first on a mutant
# checker refusing only a LEADING dot segment: `2 declared path(s) examined`.
sed -i 's|^`'"${PFX}x/thing.sh"'`$|`'"${PFX}x/thing.sh"'` · `./` · `../` · `'"${PFX}./"'`|' "$spec"
sed -i 's|^`real leg`\.|`real leg` · `broad leg`.|' "$spec"
git -C "$d" add -A >/dev/null
arm "dot tokens beside a real path declare nothing: one path examined, the named leg clean" 0 "$d" "guards join · 1 declared path(s) examined in 1 live spec(s)"
git -C "$d" reset -q --hard "$clean"

# closing review round 1, R3 — a DIRECTORY token under the sub-head is a declared PREFIX, not prose.
# rev-1 dropped every trailing-slash token before the join, so writing the folder instead of the
# files was a clean pass with no NEAR row. Symmetric: the declared prefix trips a guard it equals or
# sits under, AND a guard that sits under it — an exact-file guard included (round 2, R1 retargeted
# this arm from bare `<prefix>/`, which is a ROOT and declares nothing; observed RED on a staged break of
# the symmetric clause). Observed RED-first on the rev-1 checker, the first arm.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/"'`'
git -C "$d" add -A >/dev/null
arm "a declared directory equal to the guard trips it and REDS" 1 "$d" '[guards] `guarded leg <- '"${PFX}x/"'`'
printf '[{"name":"real leg"},{"name":"exact leg","guard":["'"${PFX}x/y.sh"'"]}]\n' > "$d/${PFX}gate-legs.json"
git -C "$d" add -A >/dev/null
arm "a declared directory that CONTAINS an exact-file guard trips it and REDS" 1 "$d" '[guards] `exact leg <- '"${PFX}x/"'`'
git -C "$d" reset -q --hard "$clean"

# closing review round 2, R1 — a ONE-SEGMENT root under the sub-head declares NOTHING. Round 1's fold
# kept `<prefix>/` as a declared prefix, so the corpus's most common negation — "No file under `<prefix>/`
# is touched" — owed every non-broad leg under `<prefix>/` (34 on the manifest at 315201b0). A root is
# prose;
# `--list` names it so the skip is not silent. Observed RED-first on the round-1 checker: exit 1.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
# ONE segment whatever this install's depth: the host's first, or a stand-in at a root install.
# `${PFX}` is two segments at `vendor/gov/`, a declared prefix there, not a root (VERIFYING repair).
ONESEG="${PFX%%/*}"; ONESEG="${ONESEG:-kits}/"
write_files_touched '### Files touched (estimate)' 'New: `memory/builds/tOne/build/note.md`. No file under `'"${ONESEG}"'` is touched.'
git -C "$d" add -A >/dev/null
arm "a one-segment root in a negation sentence declares nothing and is no hit" 0 "$d" "guards join · 1 declared path(s) examined in 1 live spec(s)"
out=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if printf '%s\n' "$out" | grep -qF 'NEAR   [guards] memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md :: '"${ONESEG}"' — a one-segment root declares nothing, not joined - name the files or a directory of two or more segments'; then
  echo "arm ok    --list names the one-segment root as NEAR [guards], not joined"; pass=$((pass+1))
else
  echo "arm FAIL  --list — expected a NEAR [guards] row naming ${ONESEG} as a root that declares nothing"
  printf '%s\n' "$out" | grep -F 'NEAR' | head -3; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# closing review round 2, R7 — breadth is counted in LEGS, not guard entries. A guard carried by
# exactly the floor with one leg listing it twice counted as floor+1 and left the join, dropping the
# motivating class silently. Observed RED-first on the round-1 checker: exit 0.
printf '[{"name":"real leg"},{"name":"f1","guard":["'"${PFX}x/"'","'"${PFX}x/"'"]},{"name":"f2","guard":["'"${PFX}x/"'"]},{"name":"f3","guard":["'"${PFX}x/"'"]},{"name":"f4","guard":["'"${PFX}x/"'"]},{"name":"f5","guard":["'"${PFX}x/"'"]}]\n' > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
git -C "$d" add -A >/dev/null
arm "a guard on exactly the floor's legs, one listing it twice, stays joined and REDS" 1 "$d" '[guards] `f1 <- '"${PFX}x/thing.sh"'`'
git -C "$d" reset -q --hard "$clean"

# closing review round 1, R4 — the join grades only a spec that CARRIES a Gates heading, the legline
# arm's own precondition: a Tier-1 spec under the light profile may omit the section, and rev-1 gave
# it one hit per tripped leg while the same run counted it as "no Gates heading to grade". Observed
# RED-first on the rev-1 checker: exit 1 with two [guards] rows. Round 2, R8: the skipped spec is
# NOT "examined" — that figure reads zero — and the path it skipped is named by a NEAR row; `./`,
# `../` and `<prefix>/./` are not declared paths at all. Observed RED-first on the round-1 checker.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'` · `./` · `../` · `'"${PFX}./"'`'
awk '/^## 7[.] Gates$/{exit} {print}' "$spec" > "$d/.tmp.md"; mv "$d/.tmp.md" "$spec"
git -C "$d" add -A >/dev/null
arm "a post-cutoff spec with NO Gates heading is not joined, not examined, and is counted on the guards line" 0 "$d" "guards join · 0 declared path(s) examined in 0 live spec(s) at/after SPEC_GUARD_LEGS_CUTOFF 2026-09-01 · 0 pre-cutoff live spec(s) carry a missing guarded leg and are not graded · 0 carry no Files touched sub-head · 1 declare a path and carry no Gates heading, not joined"
out=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if [ "$(printf '%s\n' "$out" | grep -c 'NEAR   \[guards\]')" = 1 ] \
   && printf '%s\n' "$out" | grep -qF ':: '"${PFX}x/thing.sh"' — no Gates heading, not joined'; then
  echo "arm ok    --list names the skipped path as NEAR [guards] and nothing else (dot tokens declare nothing)"; pass=$((pass+1))
else
  echo "arm FAIL  --list — expected exactly one NEAR [guards] row, naming ${PFX}x/thing.sh as skipped for no Gates heading"
  printf '%s\n' "$out" | grep -F 'NEAR' | head -5; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# closing review round 1, R12 — the EXACT-FILE branch of check_guard_trips, seen to fail. Every arm
# above uses the directory guard, so `path == guard` and the docstring's `x.sh.bak` non-prefix claim
# were asserted by prose alone; the live manifest carries exact-file guards. The `.bak` sibling is
# path-shaped (a slash and an extension) and untracked, which the guards join does not grade.
printf '[{"name":"real leg"},{"name":"exact leg","guard":["'"${PFX}x/thing.sh"'"]}]\n' > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh.bak"'`'
git -C "$d" add -A >/dev/null
arm "an exact-file guard does not trip on a .bak sibling" 0 "$d" "guards join · 1 declared path(s) examined"
sed -i 's|^`'"${PFX}x/thing.sh.bak"'`$|`'"${PFX}x/thing.sh"'`|' "$spec"
git -C "$d" add -A >/dev/null
arm "an exact-file guard trips on the file itself and REDS" 1 "$d" '[guards] `exact leg <- '"${PFX}x/thing.sh"'`'
git -C "$d" reset -q --hard "$clean"

# AC5 — a waiver row keyed on the COMPOSITE token clears the hit and is counted; a bare row keyed
#       on the leg name alone does not consume it, so the hit stays live and the row reds as stale.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}x/thing.sh"'`'
printf 'guarded leg <- '"${PFX}x/thing.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a [guards] waiver row keyed on the composite token clears the hit and is counted" 0 "$d" "1 waiver(s)"
sed -i 's|^guarded leg <- '"${PFX}x/thing.sh"'\t|guarded leg\t|' "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a waiver row keyed on the bare leg name does not consume a guards hit" 1 "$d" '[guards] `guarded leg <- '"${PFX}x/thing.sh"'`'
git -C "$d" reset -q --hard "$clean"

# TOOL-dWellOiledMachine-93 AC3 — a `New arm:` suite path stays OUT of the guards join: the arm path
#       trips `guarded leg`, the leg line omits it, and Files touched names nothing under `<prefix>x/`,
#       so no [guards] hit prints, while the covers join still reads the arm line through
#       `design_lib.read_spec_arm_lines` and reds its dangling AC9. Staged red by having
#       `read_spec_writes` return arm paths: the arm path joins the guard-legs join and [guards] prints.
printf '%s\n' "$GUARD_LEGS" > "$d/${PFX}gate-legs.json"
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
write_files_touched '### Files touched (estimate)' '`'"${PFX}y/other.sh"'`'
printf '\nNew arm: %sx/thing.sh · covers AC1 AC9 · a dangling id · none\n' "$PFX" >> "$spec"
git -C "$d" add -A >/dev/null
arm "TOOL-dWellOiledMachine-93 AC3 an arm path tripping an omitted guard is no [guards] hit, and its covers line is read" \
  1 "$d" '`covers <- memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md AC9`' '[guards]'
git -C "$d" reset -q --hard "$clean"

# closing review F10's rule, for the new key — a non-ISO value is REFUSED, never armed.
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-9-8"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a non-ISO SPEC_GUARD_LEGS_CUTOFF is REFUSED like the other cutoff keys" 1 "$d" "REFUSING — SPEC_GUARD_LEGS_CUTOFF 2026-9-8 is not an ISO date"
git -C "$d" reset -q --hard "$clean"

# TOOL-dSafePassage-34 AC2 — the criterion-order key is read through the same refusal, never as off.
printf 'SPEC_AC_ORDER_CUTOFF="2026-9-8"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "a non-ISO SPEC_AC_ORDER_CUTOFF is REFUSED like the other cutoff keys" 1 "$d" "REFUSING — SPEC_AC_ORDER_CUTOFF 2026-9-8 is not an ISO date"
git -C "$d" reset -q --hard "$clean"

# TOOL-dSafePassage-41 AC1 — the ac-order join: a spec dated at the key listing AC2 before AC1 reds
# naming the spec and AC2; the key blank, or set a day past the spec's date, grades it not at all.
sed -i 's|^- \*\*AC1\*\* — |- **AC2** — a second criterion.\n- **AC1** — |' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
printf 'SPEC_AC_ORDER_CUTOFF="2026-09-02"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "TOOL-dSafePassage-41 a spec dated at SPEC_AC_ORDER_CUTOFF listing AC2 before AC1 REDS naming both" 1 "$d" '2026-09-02-spec-TOOL-tOne-1.md [ac-order] `ac-order <- AC2`'
# TOOL-aPiecewiseGrade-5 S5: the `ao_bad` counter read back nonzero, over the same state.
arm "PG5 AC5 the out-of-order spec's ac-order line counts it out of order" 1 "$d" "graded at/after SPEC_AC_ORDER_CUTOFF 2026-09-02 · 1 out of order"
printf 'SPEC_AC_ORDER_CUTOFF=""\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "TOOL-dSafePassage-41 the out-of-order spec passes with SPEC_AC_ORDER_CUTOFF blank" 0 "$d" "ac-order join · 0 of 1 live spec(s) · SPEC_AC_ORDER_CUTOFF blank (arm off)"
printf 'SPEC_AC_ORDER_CUTOFF="2026-09-03"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "TOOL-dSafePassage-41 the out-of-order spec dated a day before SPEC_AC_ORDER_CUTOFF is held out" 0 "$d" "ac-order join · 0 of 1 live spec(s) · graded at/after SPEC_AC_ORDER_CUTOFF 2026-09-03 · 0 out of order"
git -C "$d" reset -q --hard "$clean"
# TOOL-aPiecewiseGrade-5 S5: the `ao_graded` counter read back nonzero, over a spec in order, so this
# arm stays green when only `ao_bad` is misspelled.
printf 'SPEC_AC_ORDER_CUTOFF="2026-09-02"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
arm "PG5 AC5 a spec in order dated at SPEC_AC_ORDER_CUTOFF is counted graded by the ac-order join" 0 "$d" "ac-order join · 1 of 1 live spec(s) · graded at/after SPEC_AC_ORDER_CUTOFF 2026-09-02 · 0 out of order"
git -C "$d" reset -q --hard "$clean"

# AC17's relation, for the new key — a COMMITTED value not strictly past its own commit day is
# REFUSED before grading. The relation block is one helper for both keys, so this observes the
# second caller rather than trusting the first.
printf 'SPEC_GUARD_LEGS_CUTOFF="2026-09-02"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm guardcutoff --no-verify
day=$(git -C "$d" log -1 --format=%cs)
arm "a committed SPEC_GUARD_LEGS_CUTOFF not strictly past its own commit day is REFUSED" 1 "$d" "REFUSING — SPEC_GUARD_LEGS_CUTOFF 2026-09-02 is not strictly past $day"
git -C "$d" reset -q --hard "$clean"

# The WAIVER family: its committed clean state IS the AC1 fixture, and the commit is dated the day
# before its cutoff so the relation holds and the arms grade rather than refuse.
d=$base/barwaiver; scratch "$d"
mkdir -p "$d/${PFX}${RUN_GATES}"; : > "$d/${PFX}${RUN_GATES}/run-gates.sh"
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'` is green|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
git -C "$d" add -A >/dev/null
GIT_COMMITTER_DATE=2026-08-31T12:00:00 git -C "$d" commit -qm ac1 --no-verify
clean=$(git -C "$d" rev-parse HEAD)

# AC6 — a waiver row keyed on the token, reason opening `[bar]`, clears the hit and is counted.
printf 'GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a [bar] waiver row keyed on the token clears the hit and is counted" 0 "$d" "1 waiver(s)"
git -C "$d" reset -q --hard "$clean"

# AC7 — a [bar] row naming a token no spec carries REDS as stale, like any other row.
printf 'GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a [bar] waiver row nothing produces REDS as stale" 1 "$d" "STALE WAIVER"
git -C "$d" reset -q --hard "$clean"

# closing review F4 — a LATER commit that requotes the cutoff line (quoted to bare) is not the
# setting commit. `git log -G` matched the removed and the added line and re-dated the value to
# 2026-09-20, so the gate refused a cutoff nobody re-set; `--pickaxe-regex -S` reads the occurrence
# count, which a requote or a move leaves at one. The waiver row keeps the graded run at exit 0, so
# the two outcomes differ in rc and not only in text. Observed RED-first on the `-G` checker.
printf 'GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
sed -i 's|^SPEC_DIRECT_CUTOFF="2026-09-01"$|SPEC_DIRECT_CUTOFF=2026-09-01|' "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null
GIT_COMMITTER_DATE=2026-09-20T12:00:00 git -C "$d" commit -qm requote --no-verify
arm "a later commit that requotes the cutoff line does not re-date the setting commit" 0 "$d" "1 waiver(s)"
git -C "$d" reset -q --hard "$clean"

# ---- closing review F2, the PARITY arm: the suite population is DERIVED from the gate manifest and
#      never restated here — EVERY `chunk = selftests` leg, the `--selftest` flag form included
#      (closing round 2, R3: the F2 arm dropped the flag form by rule and silently, and the
#      population it certified was eight legs short, one of them a 599 s suite). `BAR` must match
#      each whole-suite argv as a command string; a suite convention that drifts out of the
#      predicate reds here rather than walking past it, which is how six python legs did. ONE
#      assertion over the population, so the floor does not move with the manifest, one that the
#      population is non-empty, and one that the graded count plus the PRINTED exemptions equals the
#      manifest's own count — so no unannounced skip is left to grow.
#      TWO EXEMPTION RULES, each printed with the leg's ceiling (TOOL-dWellOiledMachine-1016). ONE: a
#      leg whose manifest `ceiling` is at or under DIRECT_CHECK_BOUND is the direct check the child
#      prompt admits, whatever its words. TWO: a leg above the bound whose whole argv is `python` or
#      `python3` and one `*_fixture.py` path. `check_bar` must not match that shape: a spec names such
#      a script in prose, and a reader with no command head cannot tell the mention from a run. The
#      gate guard has the head, and its row D6 refuses the run. Every other leg above the bound is a
#      suite by cost and is GRADED: `check_bar` reads a flag form from the set `derive_flag_suites`
#      takes from the same manifest (TOOL-aClearedLedger-5), so no flag-form suite is declared by
#      name and none is left uncounted. The bound is the manifest's own default ceiling, because a
#      bound under it exempts nothing and names every direct-check form. Declared:
#        test_recall_floor.py — the pytest `test_*.py` convention, gov-only; a `test_*.py` shape
#          would hit an adopter's single-file pytest run, which is exactly the direct check a spec
#          may name.
#      The bound and the word list are THIS SUITE'S OWN, compared to the module's by the first
#      direct-check assertion below, so the arm shares no state with the reader it grades.
LEGS="$(dirname "$LINT")/gate-legs.json"
DIRECT_CHECK_BOUND=300
DIRECT_CHECK_WORDS="--selftest --fixture fixture"
PARITY_EXEMPT="test_recall_floor.py"
# `-c`, not `python -` with a heredoc: the Windows python launcher reads the first argument after
# `-` as a script and runs its shebang, which is how a probe of this arm ran bash instead.
parity=$("$PY" -c 'import importlib.util, json, sys
spec = importlib.util.spec_from_file_location("cst", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
exempt = set(sys.argv[3].split()); bound = int(sys.argv[4])
rows = json.load(open(sys.argv[2], encoding="utf-8"))
flags = m.derive_flag_suites(rows)
legs = [l for l in rows if l.get("chunk") == "selftests"]
seen, skipped, bad, graded = set(), [], [], 0
for l in legs:
    cmd = " ".join(l["argv"]); ceil = l.get("ceiling", 0)
    script = next((a.rsplit("/", 1)[-1] for a in l["argv"] if "/" in a), "")
    if script in exempt:
        seen.add(script); skipped.append("declared exempt (ceiling %ss): %s" % (ceil, cmd)); continue
    if ceil <= bound:
        skipped.append("a leg at or under the %ss bound (ceiling %ss): %s" % (bound, ceil, cmd)); continue
    if len(l["argv"]) == 2 and l["argv"][0] in ("python", "python3") and l["argv"][1].endswith("_fixture.py"):
        skipped.append("a bare fixture script (ceiling %ss): %s" % (ceil, cmd)); continue
    graded += 1
    if not m.check_bar(cmd, flags): bad.append(cmd)
bad += ["(stale exemption: " + x + ")" for x in exempt - seen]
print(len(legs)); print(graded); print(len(skipped)); print("\n".join(skipped)); print("--"); print("\n".join(bad))' "$LINT" "$LEGS" "$PARITY_EXEMPT" "$DIRECT_CHECK_BOUND")
parity=$(printf '%s\n' "$parity" | tr -d '\r')
legn=$(printf '%s\n' "$parity" | sed -n 1p); popn=$(printf '%s\n' "$parity" | sed -n 2p); skipn=$(printf '%s\n' "$parity" | sed -n 3p)
printf '%s\n' "$parity" | sed -n '4,/^--$/p' | sed '$d' | sed 's/^/          skip: /'
unmatched=$(printf '%s\n' "$parity" | sed '1,/^--$/d' | grep -c .)
if [ "${popn:-0}" -gt 0 ] 2>/dev/null; then echo "arm ok    parity: the manifest holds $popn whole-suite selftests leg(s), $skipn exempt and printed above"; pass=$((pass+1))
else echo "arm FAIL  parity: the manifest holds no whole-suite selftests leg, so parity would be certified over nothing"; fail=$((fail+1)); fi
if [ "$unmatched" = 0 ]; then echo "arm ok    parity: BAR matches every whole-suite selftests argv of the manifest"; pass=$((pass+1))
else echo "arm FAIL  parity: a manifest suite invocation BAR does not match:"; printf '%s\n' "$parity" | sed '1,/^--$/d' | sed 's/^/          /'; fail=$((fail+1)); fi
if [ "$((${popn:-0} + ${skipn:-0}))" = "${legn:-x}" ]; then echo "arm ok    parity: graded $popn + exempt $skipn = the manifest's $legn selftests legs, no unannounced skip"; pass=$((pass+1))
else echo "arm FAIL  parity: graded $popn + exempt $skipn != the manifest's $legn selftests legs — a leg was skipped without being printed"; fail=$((fail+1)); fi

# ---- TOOL-aClearedLedger-5: THREE direct-check assertions beside the parity arm. On the real
#      manifest the grade of a flag-form leg above the bound is a derivation from the manifest the
#      arm also reads, so it cannot fail there; these stage their OWN rows instead. One line per
#      assertion, `ok` or what was found, so a probe that raised prints nothing and reds all three.
#      TOOL-aClearedLedger-11 widens the third and adds two, on the same terms. The third gains
#      the redirected, the piped and the backslashed upper-case spelling, and the call with NO set,
#      which shows the set is the cause of every hit beside it. Its backslash is written DOUBLED:
#      stderr is merged into the output, and a bare `\o` in the literal prints a SyntaxWarning onto
#      line 1. The fourth feeds the wrapper spellings below, handed in as arguments because they
#      carry quote characters this single-quoted body cannot spell; the fifth is the option pair.
#      TOOL-aClearedLedger-13 widens the fourth, on the same one line: a half-glued redirection
#      whose target is the next word, a quoted value holding a space (one entry spells the staged
#      `plant` leg), and the spellings only this reader's split admits, an `&` beside a `>` ahead
#      of the flag and a glued variable prefix. The `bash -c` entry is the arm of the flat read.
WRAPPER_SPELLINGS=(
  '"$PY" t/over.py --selftest'
  'cd t && python over.py --selftest'   # gov:literal-python — a spelling the checker grades, never run
  'python ./over.py --selftest'
  'python t/over.py --selftest>x.log'
  'x=$(python t/over.py --selftest)'   # gov:literal-python — a spelling the checker grades, never run
  '(cd t && python over.py --selftest)'   # gov:literal-python — a spelling the checker grades, never run
  '`python t/over.py --selftest`'   # gov:literal-python — a spelling the checker grades, never run
  'python t/over.py --selftest & wait'
  'python "t/over.py" --selftest'
  'bash -c "python t/over.py --selftest"'
  'python t/over.py --selftest> x.log'
  'python t/over.py --selftest<<< x'
  'python t/over.py --selftest&> x.log'
  'python t/over.py --selftest >& x.log'
  'python t/over.py --selftest > "my log.txt"'
  'python t/plant.py fixture --strict "my dir/"'
  'python t/over.py 2>&1 --selftest'
  'python t/over.py &>x.log --selftest'
  'python ${DIR}t/over.py --selftest'
)
direct=$("$PY" -c 'import importlib.util, sys
spec = importlib.util.spec_from_file_location("cst", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
own = (int(sys.argv[2]), tuple(sys.argv[3].split())); has = (m.DIRECT_CHECK_BOUND, tuple(m.DIRECT_CHECK_WORDS))
print("ok" if has == own else "the module holds %r, this suite %r" % (has, own))
staged = m.derive_flag_suites([
    {"name": "at", "chunk": "selftests", "ceiling": 300, "argv": ["python", "t/at.py", "--selftest"]},
    {"name": "over", "chunk": "selftests", "ceiling": 301, "argv": ["python", "t/over.py", "--selftest"]},
    {"name": "other", "chunk": "e2e", "ceiling": 301, "argv": ["python", "t/other.py", "--selftest"]},
    {"name": "bare", "chunk": "selftests", "argv": ["python", "t/bare.py", "--selftest"]},
    {"name": "plant", "chunk": "selftests", "ceiling": 301,
     "argv": ["python", "{prefix}/t/plant.py", "fixture", "--strict", "x"]},
    {"name": "plain", "chunk": "selftests", "ceiling": 301, "argv": ["python", "t/plain.py"]}])
got = [name for name, _ceiling, _words in staged]
print("ok" if got == ["over", "plant"] else "derived %r" % got)
got = [bool(m.check_bar(t, staged)) for t in ("python t/plant.py fixture", "python t/plant.py fixture one", "python t/plant.py",
    "python t/over.py --selftest > x.log 2>&1", "python t/over.py --selftest | tail -1", "python T\\over.py --selftest")]
got.append(bool(m.check_bar("python t/over.py --selftest")))
print("ok" if got == [True, False, False, True, True, True, False] else "read %r" % got)
got = [t for t in sys.argv[4:] if not m.check_bar(t, staged)]
print("ok" if len(sys.argv) > 4 and not got else "%d fed, not read as a hit: %r" % (len(sys.argv) - 4, got))
got = [bool(m.check_bar(t, staged)) for t in ("python t/plant.py fixture --strict y", "python t/plant.py fixture --other y", "python t/plant.py fixture --strict x one")]
print("ok" if got == [True, False, False] else "read %r" % got)' "$LINT" "$DIRECT_CHECK_BOUND" "$DIRECT_CHECK_WORDS" "${WRAPPER_SPELLINGS[@]}" 2>&1 | tr -d '\r')
d1=$(printf '%s\n' "$direct" | sed -n 1p); d2=$(printf '%s\n' "$direct" | sed -n 2p); d3=$(printf '%s\n' "$direct" | sed -n 3p)
d4=$(printf '%s\n' "$direct" | sed -n 4p); d5=$(printf '%s\n' "$direct" | sed -n 5p)
if [ "$d1" = ok ]; then echo "arm ok    direct-check: this suite's bound and word list equal the module's"; pass=$((pass+1))
else echo "arm FAIL  direct-check: this suite's bound and word list differ from the module's: ${d1:-no output}"; fail=$((fail+1)); fi
if [ "$d2" = ok ]; then echo "arm ok    direct-check: six staged rows derive the two direct-check forms above the bound, in manifest order"; pass=$((pass+1))
else echo "arm FAIL  direct-check: six staged rows did not derive the 301 --selftest row and the fixture row: ${d2:-no output}"; fail=$((fail+1)); fi
if [ "$d3" = ok ]; then echo "arm ok    direct-check: the staged leg spelled to its fixture word is a hit, with a case word and as the script alone it is not; redirected, piped and backslashed it is a hit, and with no set it is none"; pass=$((pass+1))
else echo "arm FAIL  direct-check: the staged legs' seven spellings did not read hit, miss, miss, hit, hit, hit, miss: ${d3:-no output}"; fail=$((fail+1)); fi
if [ "$d4" = ok ]; then echo "arm ok    direct-check: every wrapper spelling of a staged leg is a hit"; pass=$((pass+1))
else echo "arm FAIL  direct-check: a wrapper spelling of a staged leg is no hit: ${d4:-no output}"; fail=$((fail+1)); fi
if [ "$d5" = ok ]; then echo "arm ok    direct-check: the option pair reads a changed value as a hit, another option name and a case word after the full argv as none"; pass=$((pass+1))
else echo "arm FAIL  direct-check: the option pair did not read hit, miss, miss: ${d5:-no output}"; fail=$((fail+1)); fi

# ---- TOOL-aClearedLedger-11: TWO command-line arms. `main` derives the set from the manifest and
#      hands it to `check_bar`, and no arm above reads that through the command line: every scratch
#      manifest so far carries no `ceiling`. This one keeps the `real leg` row and gains a
#      `--selftest` leg whose script is tracked, so no other join reds, and a spec dated after the
#      cutoff backticks its argv. Above the bound it reds naming the leg; at the bound it is clean.
d=$base/slow; scratch "$d"
mkdir -p "$d/${PFX}x"; : > "$d/${PFX}x/slow.py"
printf 'SPEC_DIRECT_CUTOFF="2026-09-01"\n' > "$d/.memory-tree.conf"
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`python '"${PFX}x/slow.py"' --selftest` answers|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"   # gov:literal-python — a fixture TOKEN the checker grades, never run
printf '[{"name":"real leg"},\n {"name":"slow suite","chunk":"selftests","ceiling":%s,"argv":["python","{prefix}/x/slow.py","--selftest"]}]\n' 301 > "$d/${PFX}gate-legs.json"
git -C "$d" add -A >/dev/null
arm "a §6 bullet spelling a manifest leg above the bound REDS as [bar], naming the leg and its ceiling" 1 "$d" 'this spells the manifest leg `slow suite`, a suite by its declared ceiling of 301 s'
printf '[{"name":"real leg"},\n {"name":"slow suite","chunk":"selftests","ceiling":%s,"argv":["python","{prefix}/x/slow.py","--selftest"]}]\n' 300 > "$d/${PFX}gate-legs.json"
git -C "$d" add -A >/dev/null
arm "the same bullet with the leg AT the bound is clean" 0 "$d" "0 pre-cutoff live spec(s) carry one and are not graded" '[bar]'

# ---- TOOL-dDerivedDocket-37: the hands-off join. THIRTEEN arms over SIX scratch repos, one per
#      criterion, and a criterion's later states edit that repo's files IN PLACE: the checker takes
#      its tracked list from `git ls-files` and then reads each tracked file's working-tree bytes,
#      so only a state that CREATES a file owes a `git add`. No arm here resets, which is also what
#      keeps the fixtures' LF bytes — a `reset --hard` under a global `core.autocrlf` re-checks them
#      out with CRLF and the `### Edges` sub-head then matches nothing, which is a silent zero.
#      EVERY `Red when:` these criteria name was staged into a copy of the checker and observed RED
#      before these arms were written: the join reading the source instead of the target, the first
#      line only, a bullet shape narrower than check 12's, absence redding as disagreement, a target
#      joined by filename, the key read through `read_conf_key`, and the bare-token waiver. That
#      last one is why AC5's third arm asserts a PRINTED KEY and a FORBIDDEN `STALE WAIVER` rather
#      than an exit code: the defect reaches rc 1 by the wrong route.
HCUT=2026-09-02      # the scratch repos' own SPEC_HANDOFF_CUTOFF, and the date their specs carry.
                     # The fixture FILENAMES are derived from it, so a re-derivation of the real
                     # key in `.memory-tree.conf` never has to move a literal in here.
SPECDIR=memory/builds/tOne/spec

write_handoff_spec() {   # $1 dir · $2 repo-relative path · $3 H1 uid · $4 Status word · rest: body
  local d=$1 p=$2 uid=$3 st=$4; shift 4
  mkdir -p "$d/${p%/*}"
  { printf '# %s — a unit\n\n' "$uid"
    printf '**Status:** %s · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n' "$st" "$HCUT"
    printf '%s\n' "$@"; } > "$d/$p"
}

# AC1 — a hands-off token the target never names, then named. The key carries BOTH uids, each read
#       from its own spec's H1, so a waiver can silence one edge without silencing the token.
d=$base/ho1; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.'
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-2.md" EXMP-tOne-2 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
git -C "$d" add -A >/dev/null
arm "a hands-off token the target never names REDS, keyed on both H1 uids" 1 "$d" 'spec-EXMP-tOne-1.md [handoff] `EXMP-tOne-1>EXMP-tOne-2:--frob`'
sed -i 's|It reads the flag|It reads `--frob`, the flag|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-2.md"
arm "the same token is green once the target names it, and the counts say what was graded" 0 "$d" "1 bullet(s) graded in live spec(s) · 1 payload token(s)"

# AC2 — the payload on the bullet's two-space CONTINUATION line, which check 12 never reads; then
#       check 12's other accepted shape, a `*` marker with a tab and an UNBACKTICKED target uid.
d=$base/ho2; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — the flag it is handed is spelled on the' \
  '  next line, past the house width, and it is `--frob`.'
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-2.md" EXMP-tOne-2 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
git -C "$d" add -A >/dev/null
arm "a payload wrapped onto the bullet's continuation line is graded, not skipped" 1 "$d" '[handoff] `EXMP-tOne-1>EXMP-tOne-2:--frob`'
printf '# EXMP-tOne-1 — a unit\n\n**Status:** OPEN · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n## 3. Non-goals (OUT)\n\n### Edges\n\n*\t**hands-off**\tEXMP-tOne-2 — it reads `--frob` from this unit.\n' "$HCUT" > "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-1.md"
arm "a star marker, a tab and a bare target uid is check 12's shape and is graded here too" 1 "$d" '[handoff] `EXMP-tOne-1>EXMP-tOne-2:--frob`'

# AC3 — SILENCE, COUNTED. Absence is not disagreement: a CLOSED sibling is a frozen record nobody
#       may edit, and a source whose H1 carries no uid has no key to report a hit under.
d=$base/ho3; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.'
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-2.md" EXMP-tOne-2 CLOSED \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
git -C "$d" add -A >/dev/null
arm "a hands-off to a CLOSED sibling is silent and COUNTED, never red" 0 "$d" "0 payload token(s) · 1 silent"
sed -i 's|\*\*Status:\*\* CLOSED|**Status:** OPEN|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-2.md"
sed -i 's|`EXMP-tOne-2`|`EXMP-tOne-9`|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-1.md"
printf '# a source whose H1 carries no uid\n\n**Status:** OPEN · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n## 3. Non-goals (OUT)\n\n### Edges\n\n- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.\n' "$HCUT" > "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-3.md"
git -C "$d" add -A >/dev/null
arm "an unspecced target uid and a source with no H1 uid each count silent" 0 "$d" "0 payload token(s) · 2 silent"

# AC4 — the dated demand and its refusal, over one tree that reds when the key is set correctly.
d=$base/ho4; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF=""\n' > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.'
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-2.md" EXMP-tOne-2 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
git -C "$d" add -A >/dev/null
arm "a blank SPEC_HANDOFF_CUTOFF turns the join off over a tree that reds when it is set" 0 "$d" "SPEC_HANDOFF_CUTOFF blank (arm off)"
printf 'SPEC_HANDOFF_CUTOFF="2026-09-30"\n' > "$d/.memory-tree.conf"
arm "a source dated before the key is not graded, and the bullet count says zero" 0 "$d" "0 bullet(s) graded in live spec(s)"
printf 'SPEC_HANDOFF_CUTOFF="2026-9-14"\n' > "$d/.memory-tree.conf"
arm "a key that is not an ISO date is REFUSED before grading, like every other cutoff" 1 "$d" "REFUSING — SPEC_HANDOFF_CUTOFF 2026-9-14 is not an ISO date"

# AC5 — the waiver is keyed on the EDGE, not the token. Three states over one repo: waived, stale,
#       and a SECOND edge carrying the same token, which that row must not reach.
d=$base/ho5; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.'
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-2.md" EXMP-tOne-2 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
printf 'EXMP-tOne-1>EXMP-tOne-2:--frob\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "a waiver row keyed on the edge clears that hit and is counted" 0 "$d" "1 waiver(s)"
sed -i 's|It reads the flag|It reads `--frob`, the flag|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-2.md"
arm "the same row REDS as stale once the target names the token" 1 "$d" "STALE WAIVER"
sed -i 's|It reads `--frob`, the flag|It reads the flag|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-2.md"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-3.md" EXMP-tOne-3 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit too.'
git -C "$d" add -A >/dev/null
arm "that row does not reach ANOTHER edge carrying the same token" 1 "$d" '[handoff] `EXMP-tOne-3>EXMP-tOne-2:--frob`' "STALE WAIVER"

# AC9 — the join is by H1 uid at any depth. A family-less, tailed spec inside a `units` sub-folder
#       of `spec/` is legal, and its filename says nothing about the unit it specs.
d=$base/ho6; scratch "$d"
printf 'SPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-tOne-1.md" EXMP-tOne-1 OPEN \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-2` — it reads `--frob` from this unit.'
write_handoff_spec "$d" "$SPECDIR/units/$HCUT-spec-tOne-2-u1-part.md" EXMP-tOne-2 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
git -C "$d" add -A >/dev/null
arm "a family-less, tailed target in a units sub-folder is joined by its H1, not its filename" 1 "$d" '[handoff] `EXMP-tOne-1>EXMP-tOne-2:--frob`'
# ---- TOOL-dGatedProse-2: the claims join. A dossier-claim sentence whose backticked object is a
#      PATH, a GLOB or a CODE SYMBOL names a shape the codebase map cannot hold as a key, and reds.
#      TWO halves. The DIRECT half loads the checker as a module and calls `scan_claims` on
#      spec-shaped input, because AC1, AC2, AC3, AC7 and AC12 grade the scan's own return, and AC4
#      enumerates every key of every ratchet inventory from the real tree through it; each of its
#      verdicts is one assertion below. The PROCESS half runs the checker, or a broken copy of it,
#      in a scratch repo: AC6's staged breaks, AC8's report line and --list rows, and AC1's hit as the
#      report prints it. Each arm was observed RED on the checker before this join, which printed no
#      claims line, carried no `scan_claims` and exited 0 over every fixture here.
MAPKIT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$CODEBASE_MAP_DIR"
cat > "$base/claims-direct.py" <<'PYEOF'
import importlib.util, os, sys
P = sys.argv[3]   # the install prefix with its slash, handed in by the suite
RL = sys.argv[4]  # the runlog kit's directory NAME in this install (TOOL-aRepatriatedFork-46)
spec = importlib.util.spec_from_file_location("cst", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def print_verdict(label, ok, detail):
    print(("ok " + label) if ok else ("FAIL " + label + " :: " + str(detail)))

def check_one_hit(label, text, obj, cls, arm):
    runs, hits, clears = m.scan_claims(text)
    ok = len(hits) == 1 and hits[0][1] == obj and hits[0][2] == cls and arm in hits[0][3]
    print_verdict(label, ok, [(h[1], h[2], h[3]) for h in hits])

def check_clears_only(label, text):
    runs, hits, clears = m.scan_claims(text)
    print_verdict(label, runs >= 1 and not hits, "runs=%d hits=%s" % (runs, [(h[1], h[2]) for h in hits]))

# AC1 -- the two motivating sentences, copied verbatim from their blobs at 9f43bb26^.
check_one_hit("AC1 unit 25",
        "- **S6** The docs. The kit README's Summary section states the three closers and the lag S3 declares,\n"
        "  and `memory/map/features/runlog.md` claims `derive_window_closer`. NOT OBSERVED: prose, and the map's\n"
        "  coverage leg grades the claim at the close.\n", "derive_window_closer", "CODE SYMBOL", "active")
check_one_hit("AC1 unit 27",
        "- **S7** The docs. The kit README's paragraph on unknown values names `count_sources` and the\n"
        "  `withheld rows` fact, and `memory/map/features/runlog.md` claims `check_count_sources`. NOT OBSERVED:\n"
        "  prose, and the map's coverage leg grades the claim at the close.\n", "check_count_sources", "CODE SYMBOL", "active")
# AC2 -- three CLOSED specs' sentences, verbatim; the first wraps its object onto the next line.
check_clears_only("AC2 kickoff dossier",
            "- S10. A new codebase-map dossier at `memory/map/features/kickoff.md` claiming\n"
            "  `guides = [\"SESSION-KICKOFF.md\"]`, plus a regeneration of `memory/map/generated/`.\n")
check_clears_only("AC2 unattended dossier",
            "- **No dossier edit.** `memory/map/features/unattended.md` claims `unattended-unit.js` and measures\n"
            "  20470 bytes against a 20480-byte `DOSSIER_CAP_BYTES`; it describes the kit's gates and refusals,\n")
check_clears_only("AC2 run-gates dossier",
            "- **S12** — author `memory/map/features/run-gates.md` claiming the `kits` key and the gate-leg keys\n"
            "  THIS unit creates, and drop the now-claimed row from `memory/map/baseline.txt`.\n")
# AC3 -- the forward-looking claim: a key-shaped token no tree holds yet clears, since nothing resolves.
check_clears_only("AC3 unwritten key", "`memory/map/features/runlog.md` claims `tUnwrittenLeg-not-yet-built` once it lands.\n")
# AC7 -- the same refused sentence fenced and unfenced: one hit, on the unfenced line.
s = "`memory/map/features/runlog.md` claims `derive_window_closer`."
runs, hits, clears = m.scan_claims("prose\n```\n" + s + "\n```\n" + s + "\n")
print_verdict("AC7 fenced copy", len(hits) == 1 and hits[0][0] == 5, [(h[0], h[1]) for h in hits])
# AC12 -- one fixture per arm, then the active arm with an UPPERCASE verb and with a SHOUTED constant.
check_one_hit("AC12 active", "`memory/map/features/runlog.md` claims `derive_window_closer`.", "derive_window_closer", "CODE SYMBOL", "active")
check_one_hit("AC12 passive", f"`{P}{RL}/runlog.py` is claimed by `memory/map/features/runlog.md`.", f"{P}{RL}/runlog.py", "PATH", "passive")
check_one_hit("AC12 noun", f"`memory/map/features/runlog.md` makes a claim on `{P}{RL}/*.py` here.", f"{P}{RL}/*.py", "GLOB", "noun")
check_one_hit("AC12 fronted", "`check_count_sources`, which `runlog.md` now claims, stays.", "check_count_sources", "CODE SYMBOL", "fronted")
check_one_hit("AC12 uppercase verb", "`memory/map/features/runlog.md` CLAIMS `derive_window_closer`.", "derive_window_closer", "CODE SYMBOL", "active")
check_one_hit("AC12 shouted constant", "`memory/map/features/runlog.md` claims `KIT_MEMORY_TREE_VERSION`.", "KIT_MEMORY_TREE_VERSION", "CODE SYMBOL", "active")
# R3 (closing review, round 1) -- the fence machine is the engine's `_unfenced`. A tilde fence holding
# a lone backtick line closes on its OWN marker, so the claim after it is graded; a claim inside a
# tilde fence is blanked. The boolean toggle this replaced read both of these the other way round.
runs, hits, clears = m.scan_claims("prose\n~~~\n```\n~~~\n" + s + "\n")
print_verdict("R3 tilde fence closes on its own marker", len(hits) == 1 and hits[0][0] == 5, [(h[0], h[1]) for h in hits])
runs, hits, clears = m.scan_claims("prose\n~~~\n" + s + "\n~~~\n")
print_verdict("R3 a claim inside a tilde fence is blanked", not hits, [(h[0], h[1]) for h in hits])
# AC4 -- DISJOINTNESS over the live key set, never resolution: every key of every ratchet inventory,
# enumerated from the real tree by the map's own extractors, through the real scan. Both counts are
# the enumeration's, printed rather than typed.
try:
    os.environ.pop("CODEBASE_MAP_ROOT", None)
    sys.path.insert(0, sys.argv[2])
    import map_extractors
    inv = map_extractors.all_inventories()
    keys = [k for v in inv.values() for k in v]
    bad = [k for k in keys if (lambda r: r[0] != 1 or r[1])(m.scan_claims("`memory/map/features/x.md` claims `%s`." % k))]
    print("info AC4: %d key(s) examined over %d inventories, %d carrying a parenthesis" % (len(keys), len(inv), sum("(" in k for k in keys)))
    print_verdict("AC4 live keys", bool(keys) and not bad, "refused or unmatched: %s" % bad[:5])
except Exception as exc:  # the map kit absent or failing is a FAIL, never a skip
    print_verdict("AC4 live keys", False, "the key enumeration did not run: %r" % exc)
PYEOF
claims=$("$PY" "$base/claims-direct.py" "$LINT" "$MAPKIT" "$PFX" "$RUNLOG" 2>&1 | tr -d '\r')
printf '%s\n' "$claims" | grep '^info ' | sed 's/^info /          /'
check_claims_verdict() { printf '%s\n' "$claims" | grep -qxF "ok $1"; }   # $1 = a label the direct half printed
print_claims_detail() { printf '%s\n' "$claims" | grep -F "$1" | head -2; }
if check_claims_verdict "AC1 unit 25"; then echo "arm ok    AC1 unit 25's sentence yields one CODE SYMBOL hit on derive_window_closer"; pass=$((pass+1)); else echo "arm FAIL  AC1 unit 25"; print_claims_detail "AC1 unit 25"; fail=$((fail+1)); fi
if check_claims_verdict "AC1 unit 27"; then echo "arm ok    AC1 unit 27's sentence yields one CODE SYMBOL hit on check_count_sources"; pass=$((pass+1)); else echo "arm FAIL  AC1 unit 27"; print_claims_detail "AC1 unit 27"; fail=$((fail+1)); fi
if check_claims_verdict "AC2 kickoff dossier"; then echo "arm ok    AC2 the wrapped kickoff-dossier sentence matches an arm and clears"; pass=$((pass+1)); else echo "arm FAIL  AC2 kickoff dossier"; print_claims_detail "AC2 kickoff" ; fail=$((fail+1)); fi
if check_claims_verdict "AC2 unattended dossier"; then echo "arm ok    AC2 the unattended-dossier sentence matches an arm and clears"; pass=$((pass+1)); else echo "arm FAIL  AC2 unattended dossier"; print_claims_detail "AC2 unattended"; fail=$((fail+1)); fi
if check_claims_verdict "AC2 run-gates dossier"; then echo "arm ok    AC2 the run-gates-dossier sentence matches an arm and clears"; pass=$((pass+1)); else echo "arm FAIL  AC2 run-gates dossier"; print_claims_detail "AC2 run-gates"; fail=$((fail+1)); fi
if check_claims_verdict "AC3 unwritten key"; then echo "arm ok    AC3 a claim on a key no tree holds yet matches an arm and clears"; pass=$((pass+1)); else echo "arm FAIL  AC3 unwritten key"; print_claims_detail "AC3"; fail=$((fail+1)); fi
if check_claims_verdict "AC7 fenced copy"; then echo "arm ok    AC7 a fenced copy is blanked: one hit, on the unfenced line"; pass=$((pass+1)); else echo "arm FAIL  AC7 fenced copy"; print_claims_detail "AC7"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 active"; then echo "arm ok    AC12 the active arm reaches its own fixture"; pass=$((pass+1)); else echo "arm FAIL  AC12 active"; print_claims_detail "AC12 active"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 passive"; then echo "arm ok    AC12 the passive arm reaches its own fixture"; pass=$((pass+1)); else echo "arm FAIL  AC12 passive"; print_claims_detail "AC12 passive"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 noun"; then echo "arm ok    AC12 the noun arm reaches its own fixture"; pass=$((pass+1)); else echo "arm FAIL  AC12 noun"; print_claims_detail "AC12 noun"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 fronted"; then echo "arm ok    AC12 the fronted arm reaches its own fixture"; pass=$((pass+1)); else echo "arm FAIL  AC12 fronted"; print_claims_detail "AC12 fronted"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 uppercase verb"; then echo "arm ok    AC12 an UPPERCASE verb is folded"; pass=$((pass+1)); else echo "arm FAIL  AC12 uppercase verb"; print_claims_detail "AC12 uppercase"; fail=$((fail+1)); fi
if check_claims_verdict "AC12 shouted constant"; then echo "arm ok    AC12 a SHOUTED constant refuses as CODE SYMBOL"; pass=$((pass+1)); else echo "arm FAIL  AC12 shouted constant"; print_claims_detail "AC12 shouted"; fail=$((fail+1)); fi
if check_claims_verdict "R3 tilde fence closes on its own marker"; then echo "arm ok    R3 a tilde fence holding a lone backtick line closes on its own marker: one hit, on the unfenced line"; pass=$((pass+1)); else echo "arm FAIL  R3 tilde fence closes on its own marker"; print_claims_detail "R3 tilde fence"; fail=$((fail+1)); fi
if check_claims_verdict "R3 a claim inside a tilde fence is blanked"; then echo "arm ok    R3 a refused claim inside a tilde fence is blanked: no hit"; pass=$((pass+1)); else echo "arm FAIL  R3 a claim inside a tilde fence is blanked"; print_claims_detail "R3 a claim inside"; fail=$((fail+1)); fi
if check_claims_verdict "AC4 live keys"; then echo "arm ok    AC4 no key of any ratchet inventory is refused, over the population printed above"; pass=$((pass+1)); else echo "arm FAIL  AC4 live keys"; print_claims_detail "AC4"; fail=$((fail+1)); fi

# The PROCESS half, over one scratch repo reset between fixtures.
d=$base/claims; scratch "$d"
clean=$(git -C "$d" rev-parse HEAD)
spec="$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"

# AC6 — the staged breaks: each arm in turn made to match nothing, the case fold dropped, and the
#       space clause dropped. Each broken COPY must refuse naming CLAIM_CANARY and print no claims
#       line. A substitution that missed leaves an unbroken copy, which exits 0 and reds the arm.
check_break_refuses() {   # $1 = a broken copy of the checker
  local out rc; out=$(cd "$d" && "$PY" "$1" 2>&1); rc=$?
  [ "$rc" != 0 ] && printf '%s' "$out" | grep -qF 'REFUSING — CLAIM_CANARY' && ! printf '%s' "$out" | grep -qF 'spec-tokens: claims join'
}
brk=$base/claims-break; mkdir -p "$brk"; cp -R "$MEMORY_TREE" "$brk/${MEMORY_TREE_DIR##*/}"
for a in active passive noun fronted; do sed "s|(\"$a\", r\"|(\"$a\", r\"(?!)|" "$LINT" > "$brk/claims-break-$a.py"; done
sed 's|CLAIM_PARTS), re\.I)|CLAIM_PARTS))|' "$LINT" > "$brk/claims-break-fold.py"
sed '/cleared by the space clause/d' "$LINT" > "$brk/claims-break-space.py"
if check_break_refuses "$brk/claims-break-active.py"; then echo "arm ok    AC6 the active arm matching nothing refuses naming CLAIM_CANARY"; pass=$((pass+1)); else echo "arm FAIL  AC6 active arm break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi
if check_break_refuses "$brk/claims-break-passive.py"; then echo "arm ok    AC6 the passive arm matching nothing refuses naming CLAIM_CANARY"; pass=$((pass+1)); else echo "arm FAIL  AC6 passive arm break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi
if check_break_refuses "$brk/claims-break-noun.py"; then echo "arm ok    AC6 the noun arm matching nothing refuses naming CLAIM_CANARY"; pass=$((pass+1)); else echo "arm FAIL  AC6 noun arm break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi
if check_break_refuses "$brk/claims-break-fronted.py"; then echo "arm ok    AC6 the fronted arm matching nothing refuses naming CLAIM_CANARY"; pass=$((pass+1)); else echo "arm FAIL  AC6 fronted arm break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi
if check_break_refuses "$brk/claims-break-fold.py"; then echo "arm ok    AC6 the arms compiled without the case fold refuse naming CLAIM_CANARY"; pass=$((pass+1)); else echo "arm FAIL  AC6 case-fold break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi
if check_break_refuses "$brk/claims-break-space.py"; then echo "arm ok    AC6 the space clause dropped refuses naming CLAIM_CANARY, the LOUDER direction"; pass=$((pass+1)); else echo "arm FAIL  AC6 space-clause break — expected a CLAIM_CANARY refusal and no claims line"; fail=$((fail+1)); fi

# AC8 — the join's line prints on EVERY run: a tree with no claim sentence reports three zeros.
arm "a tree with no dossier-claim sentence still prints the claims line, zeros and all" 0 "$d" "claims join · 0 dossier-claim sentence(s) examined · 0 live spec(s) carry one · 0 object(s) cleared"
# ...and the figures are COUNTED: two live specs, one carrying four clearing sentences and five
#    objects, the fourth sentence claiming two objects through a conjunction.
cat > "$spec" <<'SPEC'
# TOOL-tOne-1 — a unit

**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 4. Design

- S10. A new codebase-map dossier at `memory/map/features/kickoff.md` claiming
  `guides = ["SESSION-KICKOFF.md"]`, plus a regeneration of `memory/map/generated/`.
- **No dossier edit.** `memory/map/features/unattended.md` claims `unattended-unit.js` and measures
  20470 bytes against a 20480-byte `DOSSIER_CAP_BYTES`; it describes the kit's gates and refusals,
- **S12** — author `memory/map/features/run-gates.md` claiming the `kits` key and the gate-leg keys
  THIS unit creates.
- `memory/map/features/runlog.md` will claim `tUnwrittenLeg-a` and `tUnwrittenLeg-b` once they land.

## 6. Acceptance criteria

- **AC1** — `{PFX}gate-legs.json` exists.

## 7. Gates

`real leg`.
SPEC
sed -i "s#{PFX}#${PFX}#g; s#{RUN_GATES}#${RUN_GATES}#g" "$spec"   # the quoted heredoc cannot expand either
cat > "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md" <<'SPEC'
# TOOL-tOne-2 — a second unit, carrying no dossier-claim sentence

**Status:** OPEN · rev-1 · 2026-09-02 · node t · Tier-1 · base 0123abcd · streams tooling

## 6. Acceptance criteria

- **AC1** — `{PFX}gate-legs.json` exists.

## 7. Gates

`real leg`.
SPEC
sed -i "s#{PFX}#${PFX}#g" "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md"   # the quoted heredoc cannot expand the prefix
git -C "$d" add -A >/dev/null
arm "four clearing sentences and five objects in one of two live specs are COUNTED on the claims line" 0 "$d" "claims join · 4 dossier-claim sentence(s) examined · 1 live spec(s) carry one · 5 object(s) cleared"
out=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if [ "$(printf '%s\n' "$out" | grep -c 'NEAR   \[claims\]')" = 5 ] \
   && [ "$(printf '%s\n' "$out" | grep -cF ':: claims <- guides = ["SESSION-KICKOFF.md"] — ')" = 1 ] \
   && [ "$(printf '%s\n' "$out" | grep -cF ':: claims <- unattended-unit.js — ')" = 1 ] \
   && [ "$(printf '%s\n' "$out" | grep -cF ':: claims <- kits — ')" = 1 ] \
   && [ "$(printf '%s\n' "$out" | grep -cF ':: claims <- tUnwrittenLeg-a — ')" = 1 ] \
   && [ "$(printf '%s\n' "$out" | grep -cF ':: claims <- tUnwrittenLeg-b — ')" = 1 ] \
   && ! printf '%s\n' "$out" | grep -q 'HIT    \[claims\]'; then
  echo "arm ok    --list prints each cleared object once as NEAR [claims], and none as a hit"; pass=$((pass+1))
else
  echo "arm FAIL  --list — expected exactly five NEAR [claims] rows, one per cleared object, and no [claims] hit"
  printf '%s\n' "$out" | grep -F '[claims]' | head -6; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# AC1, as the report prints it — the unit-25 sentence in a live spec REDS the checker, naming the
#      class, the arm and the contract sentence.
sed -i 's|^## 6. Acceptance criteria$|## 4. Design\n\n  and `memory/map/features/runlog.md` claims `derive_window_closer`. NOT OBSERVED: prose, and the map'"'"'s\n\n## 6. Acceptance criteria|' "$spec"
git -C "$d" add -A >/dev/null
arm "the unit-25 sentence in a live spec REDS as [claims], naming the class, the arm and the contract" 1 "$d" '-spec-TOOL-tOne-1.md [claims] `claims <- derive_window_closer` — CODE SYMBOL at line 7, arm(s) active — a codebase-map dossier claims EXACT inventory keys and no key is a CODE SYMBOL: the symbol tier feeds generated/symbols.json only'
git -C "$d" reset -q --hard "$clean"

# R1 (closing review, round 1) — a claims hit answers to its OWN composite token. A `[path]` waiver
#      on the bare string, used by the path hit, must not also swallow the claims refusal of it.
sed -i 's|`'"${PFX}gate-legs.json"'` exists|`'"${PFX}nope.sh"'` exists|' "$spec"
sed -i 's|^## 6. Acceptance criteria$|## 4. Design\n\n`memory/map/features/runlog.md` claims `'"${PFX}nope.sh"'`.\n\n## 6. Acceptance criteria|' "$spec"
printf ''"${PFX}nope.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "R1 a [path] waiver on the bare string does not swallow a claims refusal of it" 1 "$d" '[claims] `claims <- '"${PFX}nope.sh"'`'
git -C "$d" reset -q --hard "$clean"

# R1 — ...and a claims hit keeps no `[path]` row alive: with the path hit gone, the row reads stale
#      while a claims sentence still names the string, under a row of its own that waives it.
sed -i 's|^## 6. Acceptance criteria$|## 4. Design\n\n`memory/map/features/runlog.md` claims `'"${PFX}nope.sh"'`.\n\n## 6. Acceptance criteria|' "$spec"
printf ''"${PFX}nope.sh"'\t1\tabcdef12\tseeded\nclaims <- '"${PFX}nope.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
arm "R1 a [path] row whose path hit is gone reads stale though a claims sentence names the string" 1 "$d" 'STALE WAIVER `'"${PFX}nope.sh"'` — no spec produces this hit any more'
git -C "$d" reset -q --hard "$clean"

# R1 — ...and the remedy the fold documents works: the composite token, the only row, waives the
#      claims hit it names, so the run is green and --list reports the hit as WAIVED (round 2, F3).
sed -i 's|^## 6. Acceptance criteria$|## 4. Design\n\n`memory/map/features/runlog.md` claims `'"${PFX}nope.sh"'`.\n\n## 6. Acceptance criteria|' "$spec"
printf 'claims <- '"${PFX}nope.sh"'\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
# The VERDICT comes from a plain run, because --list exits 0 and returns before any stale row prints;
# --list is read only for the WAIVED row, which proves the hit exists and was waived rather than missed.
out=$(cd "$d" && "$PY" "$LINT" 2>&1); rc=$?
lst=$(cd "$d" && "$PY" "$LINT" --list 2>&1)
if [ "$rc" = 0 ] && printf '%s\n' "$lst" | grep -qF 'WAIVED [claims]' && ! printf '%s\n' "$out" | grep -qF 'STALE WAIVER'; then
  echo "arm ok    R1 the composite token alone in the registry waives the claims hit it names"; pass=$((pass+1))
else
  echo "arm FAIL  R1 the composite waiver — expected rc 0, a WAIVED [claims] row and no stale row, got rc $rc"
  printf '%s\n' "$out" | grep -E 'claims|STALE' | head -3; fail=$((fail+1))
fi
git -C "$d" reset -q --hard "$clean"

# ---- TOOL-aMendedFleet-25: the size join. One fixture tree with a class row at a small ceiling, a
#      second live spec over it HELD by a high-water row, and the first spec padded past it.
#      TOOL-dGroundRules-9: the ceiling is the policy reader's, read from the limits file at the
#      landed revision, local main here, so every edit to it or to the policy file is COMMITTED before
#      its arm; the red arms run under `budgets.enforce = "refuse"`, and the warn arms after them.
d=$base/size; scratch "$d"
sp=memory/builds/tOne/spec
cp "$d/$sp/2026-09-02-spec-TOOL-tOne-1.md" "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md"
printf '%0700d\n' 0 >> "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md"
held=$(tr -d '\r' < "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md" | wc -c | tr -d '[:space:]')
printf '# limits\nmemory/builds/*/spec/\t600\n' > "$d/${PFX}template-size-limits.txt"
printf '%s\t%s\n' "$sp/2026-09-02-spec-TOOL-tOne-2.md" "$held" > "$d/${PFX}template-size-highwater.txt"
mkdir -p "$d/.governance"; printf '[budgets]\nenforce = "refuse"\n' > "$d/.governance/policy.toml"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm size --no-verify; sized=$(git -C "$d" rev-parse HEAD)
arm "a spec over the class ceiling with a high-water row is HELD and the line counts it" 0 "$d" "size join · 2 live spec(s) · ceiling 600 (default: "
arm "the size line names the ceiling's home, read at the landed revision" 0 "$d" "${PFX}template-size-limits.txt:2 holds 600"
arm "the held count rides the size line" 0 "$d" "1 held at a recorded high-water"
printf '%0700d\n' 0 >> "$d/$sp/2026-09-02-spec-TOOL-tOne-1.md"
arm "a live spec padded past the ceiling with no row REDS as [size] under refuse" 1 "$d" "[size] \`size <- $sp/2026-09-02-spec-TOOL-tOne-1.md\`"
git -C "$d" reset -q --hard "$sized"
printf 'one more line\n' >> "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md"
arm "a held spec grown by one line REDS naming its recorded high-water" 1 "$d" "held at its recorded high-water $held"
git -C "$d" reset -q --hard "$sized"
sed -i 's/^\*\*Status:\*\* OPEN/**Status:** CLOSED/' "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md"
arm "a high-water row for a terminal spec REDS as stale" 1 "$d" "STALE HIGH-WATER \`$sp/2026-09-02-spec-TOOL-tOne-2.md\` — in ${PFX}template-size-highwater.txt — terminal"
git -C "$d" reset -q --hard "$sized"
printf '# limits, no class row\n' > "$d/${PFX}template-size-limits.txt"
git -C "$d" commit -qam "no class row" --no-verify
arm "no class row turns the size join off, announced" 0 "$d" "no class value for memory/builds/*/spec/"
printf 'memory/builds/*/spec/\tlots\n' > "$d/${PFX}template-size-limits.txt"
git -C "$d" commit -qam "a non-number class row" --no-verify
arm "a class row that is not a number REFUSES" 1 "$d" "REFUSING — the size join's ceiling for memory/builds/*/spec/ did not read"
git -C "$d" reset -q --hard "$sized"
# ---- TOOL-dGroundRules-9: the same two hits under `warn`, each printed and not counted, and a pin
#      on the class cap that refuses whatever the switch says.
printf '[budgets]\nenforce = "warn"\n' > "$d/.governance/policy.toml"
git -C "$d" commit -qam warn --no-verify; warned=$(git -C "$d" rev-parse HEAD)
printf '%0700d\n' 0 >> "$d/$sp/2026-09-02-spec-TOOL-tOne-1.md"
arm "under warn a spec padded past the ceiling prints BUDGET WARN and is no hit" 0 "$d" "BUDGET WARN — memory/builds/*/spec/ · $sp/2026-09-02-spec-TOOL-tOne-1.md ·" "[size] \`size <- $sp/2026-09-02-spec-TOOL-tOne-1.md\`"
git -C "$d" reset -q --hard "$warned"
printf 'one more line\n' >> "$d/$sp/2026-09-02-spec-TOOL-tOne-2.md"
arm "under warn a held spec grown prints BUDGET WARN naming its high-water" 0 "$d" "held at its recorded high-water $held in"
git -C "$d" reset -q --hard "$warned"
printf '[budgets]\nenforce = "warn"\npinned = ["memory/builds/*/spec/"]\n' > "$d/.governance/policy.toml"
git -C "$d" commit -qam pinned --no-verify
printf '%0700d\n' 0 >> "$d/$sp/2026-09-02-spec-TOOL-tOne-1.md"
arm "a pinned class cap REDS under warn, naming budgets.pinned" 1 "$d" "budgets.pinned names it"
git -C "$d" reset -q --hard "$sized"

# ---- TOOL-aMendedFleet-75: the covers join. The scratch spec defines only AC1; each edit appends
#      one `New arm:` line to its section 7 and the checker re-runs. Staged red by deleting the
#      scan_arm_covers call.
d=$base/covers; scratch "$d"
cs=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md
cvbase=$(git -C "$d" rev-parse HEAD)
printf '\nNew arm: `x.test.sh` · covers AC1 AC9 · a dangling id · none\n' >> "$d/$cs"
arm "a covers field naming an id section 6 does not define REDS as [covers]" 1 "$d" "[covers] \`covers <- $cs AC9\`" "\`covers <- $cs AC1\`"
arm "the covers line counts the arm line, the carrier and both tokens" 1 "$d" "covers join · 1 New arm line(s) in 1 live spec(s) · 1 carry a covers field · 2 token(s) graded"
git -C "$d" reset -q --hard "$cvbase"
printf '\nNew arm: `x.test.sh` · covers AC1 · a defined id · none\n' >> "$d/$cs"
arm "a covers field naming a defined id is clean" 0 "$d" "1 carry a covers field" "[covers]"
git -C "$d" reset -q --hard "$cvbase"
printf '\nNew arm: `x.test.sh` · covers none · no criterion · none\n' >> "$d/$cs"
arm "covers none standing alone is clean" 0 "$d" "1 token(s) graded" "[covers]"
git -C "$d" reset -q --hard "$cvbase"
printf '\nNew arm: `x.test.sh` · covers none AC1 · none beside an id · none\n' >> "$d/$cs"
arm "covers none beside an id REDS naming none" 1 "$d" "[covers] \`covers <- $cs none\`"
git -C "$d" reset -q --hard "$cvbase"
printf '\nNew arm: `x.test.sh` · AC9 named in prose only · none\n' >> "$d/$cs"
arm "an id in the line's prose with no covers field is not graded" 0 "$d" "1 New arm line(s) in 1 live spec(s) · 0 carry a covers field" "[covers]"
git -C "$d" reset -q --hard "$cvbase"
printf '\nNew arm: `x.test.sh` · a field on the next line\n  · covers AC9 · none\n' >> "$d/$cs"
arm "a covers field on an indented continuation line is graded" 1 "$d" "[covers] \`covers <- $cs AC9\`"
git -C "$d" reset -q --hard "$cvbase"

# TOOL-aMendedFleet-87 — the --legs-for query: an exact-file guard, a directory guard, a glob guard
# and an unguarded leg. Staged red by joining the glob guard as a literal: its UNEVALUATED line goes.
d=$base/legsfor; scratch "$d"
mkdir -p "$d/${PFX}x"; printf '#!/bin/sh\n' > "$d/${PFX}x/thing.sh"
printf '[{"name":"file leg","guard":["%sx/thing.sh"],"chunk":"c","subject":"repo"},{"name":"dir leg","guard":["%sx/"],"chunk":"c","subject":"kit"},{"name":"glob leg","guard":["%sx/*.sh"]},{"name":"free leg","guard":[]}]\n' \
  "$PFX" "$PFX" "$PFX" > "$d/${PFX}gate-legs.json"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm legs --no-verify
ARM_ARGS=(--legs-for "${PFX}x/thing.sh")
arm "legs-for joins an exact-file guard and never a glob guard as a literal" 0 "$d" "  file leg <- ${PFX}x/thing.sh [c/repo]" "  glob leg <- "
arm "legs-for joins a directory guard the path sits under" 0 "$d" "  dir leg <- ${PFX}x/ [c/kit]"
arm "legs-for prints a glob guard UNEVALUATED" 0 "$d" "  UNEVALUATED glob leg <- ${PFX}x/*.sh"
arm "legs-for counts an empty guard list as unguarded in its footer" 0 "$d" "legs-for: 1 of 4 legs carry no guard and run whatever changed"
ARM_ARGS=(--legs-for "${PFX}x/thing.sh" nosuchpath)
arm "legs-for marks an untracked path beside a tracked one and still exits 0" 0 "$d" "nosuchpath (not tracked at HEAD)"
ARM_ARGS=(--legs-for nosuchpath)
arm "legs-for REFUSES a query in which every path is untracked" 2 "$d" "legs-for: REFUSING — no path given is tracked at HEAD: nosuchpath"
ARM_ARGS=()

# ---- TOOL-dTrueNorth-2: the carries join. Scratch repos whose conf arms SPEC_CARRIES_CUTOFF over a
#      fixture design of their own: a two-build view (dAlpha, dBeta), a record whose [clause-ids]
#      section withdraws one id, committed at the fixture's baseline, and a tracked deriver owning
#      one node. It never reads the bootstrap instrument, so it outlives that instrument's
#      retirement. Each plant is ONE spec edit, observed red, then restored from a saved copy and
#      observed green; the stopped arm, which reads history, commits its plant in a repo of its own.
#      The pins are each text's SHA-256 here, not the checker's, so a wrong hash rule reds the clean arm.
CCUT=2026-09-02
CSPEC=memory/builds/dAlpha/spec
CA1='The checker reads `alpha-one` first.'
CA2='The run writes `alpha-two` and `alpha-three`.'
CB1='The beta clause names `beta-one`.'
CB2='The beta run keeps `beta-two`.'
derive_carries_pin() { "$PY" -c 'import hashlib,sys; print(hashlib.sha256(sys.argv[1].encode("utf-8")).hexdigest()[:8])' "$1" | tr -d '\r'; }
HA1=$(derive_carries_pin "$CA1"); HA2=$(derive_carries_pin "$CA2"); HB1=$(derive_carries_pin "$CB1"); HB2=$(derive_carries_pin "$CB2")
write_carries_spec() {   # $1 dir · $2 build · $3 seq · $4 Status word · rest: body lines
  local d=$1 b=$2 n=$3 st=$4; shift 4
  mkdir -p "$d/memory/builds/$b/spec"
  { printf '# TOOL-%s-%s — a unit\n\n' "$b" "$n"
    printf '**Status:** %s · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n' "$st" "$CCUT"
    printf '%s\n' "$@"; } > "$d/memory/builds/$b/spec/$CCUT-spec-TOOL-$b-$n.md"
}
seed_carries_repo() {    # $1 dir — scratch(), the fixture design, two dAlpha specs carrying all of dAlpha
  local d=$1
  scratch "$d"
  mkdir -p "$d/memory/design"
  printf '# a design record\n\n## [clause-ids]\n\nRetired: `cl-dAlpha-0009`\n' > "$d/memory/design/record.md"
  { printf '# the view\n\n| Build | Clause | Text | Since |\n|---|---|---|---|\n'
    printf '| dAlpha | `cl-dAlpha-0001` | %s | baseline |\n' "$CA1"
    printf '| dAlpha | `cl-dAlpha-0002` | %s | baseline |\n' "$CA2"
    printf '| dBeta | `cl-dBeta-0001` | %s | baseline |\n' "$CB1"
    printf '| dBeta | `cl-dBeta-0002` | %s | baseline |\n' "$CB2"; } > "$d/memory/design/view.md"
  printf 'OWNED = ("item",)\n\n\ndef derive():\n    return None, {"item": [{"key": "alpha-node", "rels": [("owner", ["dAlpha"])]}]}\n' > "$d/memory/design/nodes.py"
  write_carries_spec "$d" dAlpha 1 OPEN "**Carries:** cl-dAlpha-0001@$HA1 whole" "**Carries:** node:item.alpha-node" "" "$CA1"
  write_carries_spec "$d" dAlpha 2 OPEN "**Carries:** cl-dAlpha-0002@$HA2 whole" "" "$CA2"
  git -C "$d" add -A >/dev/null; git -C "$d" commit -qm design --no-verify
  printf 'SPEC_CARRIES_CUTOFF="%s"\nDESIGN_RECORD="memory/design/record.md"\nDESIGN_BASELINE="%s"\nDESIGN_VIEW="memory/design/view.md"\nDESIGN_NODES="memory/design/nodes.py"\n' \
    "$CCUT" "$(git -C "$d" rev-parse HEAD)" > "$d/.memory-tree.conf"
}
CLINE="carries join · 2 chain spec(s) measured in 1 build(s), every status but WONTDO, not only live spec(s) · 4 clause(s) · 1 withdrawn · 1 owned node(s) · 0 finding(s), 0 at the Design exit only · SPEC_CARRIES_CUTOFF $CCUT"
d=$base/carries; seed_carries_repo "$d"
A1="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md"; A2="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-2.md"
cp "$A1" "$base/carries-a1"; cp "$A2" "$base/carries-a2"; cp "$d/.memory-tree.conf" "$base/carries-conf"
check_carries_restored() {   # $1 = the plant just undone: both specs back from their saved copies
  mkdir -p "${A1%/*}"; cp "$base/carries-a1" "$A1"; cp "$base/carries-a2" "$A2"
  arm "$1, green once restored" 0 "$d" "$CLINE" "[carries]"
}
# AC12, AC14 — the clean set grades both specs, every count derived from the fixture, and no hit.
arm "the carries join over a clean two-build design is green and its line counts what it measured" 0 "$d" "$CLINE" "[carries]"
# AC1 — a ghost id.
printf '\n**Carries:** cl-dAlpha-0099@00000000 whole\n' >> "$A1"
arm "a carry of an id no clause has REDS as [carries] ghost" 1 "$d" "[carries] \`carries <- ghost:cl-dAlpha-0099\`"
check_carries_restored "the ghost plant"
# AC2 — a spec carrying nothing and derived from nothing.
write_carries_spec "$d" dAlpha 3 OPEN "A spec that carries nothing."
git -C "$d" add -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
arm "a chain spec carrying nothing and derived from nothing REDS as [carries] unbound" 1 "$d" "[carries] \`carries <- unbound:$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md\`"
git -C "$d" rm -qf -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
check_carries_restored "the unbound plant"
# AC3, AC14 — a pin changed to @deadbeef, compared with the view's hash.
sed -i "s/@$HA1 whole/@deadbeef whole/" "$A1"
arm "a pin that is not the view's hash REDS as [carries] stale, naming both hashes" 1 "$d" "[carries] \`carries <- stale:cl-dAlpha-0001\` — pins cl-dAlpha-0001@deadbeef, and the clause's text in the view hashes $HA1"
# AC16 — the composite row waives that hit; a row keyed on the bare spec path does not.
printf 'carries <- stale:cl-dAlpha-0001\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
arm "a waiver row keyed carries <- stale:<clause> takes the hit and the checker exits 0" 0 "$d" "1 waiver(s)"
ARM_ARGS=(--list)
arm "--list reads the waived hit as WAIVED [carries]" 0 "$d" "WAIVED [carries] $CSPEC/$CCUT-spec-TOOL-dAlpha-1.md :: carries <- stale:cl-dAlpha-0001"
ARM_ARGS=()
printf '# waivers\n%s\t1\tabcdef12\tseeded\n' "$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md" > "$d/memory/project/spec-token-waivers.txt"
arm "a waiver row keyed on the bare spec path does not take a carries hit" 1 "$d" "[carries] \`carries <- stale:cl-dAlpha-0001\`"
printf '# waivers\n' > "$d/memory/project/spec-token-waivers.txt"
# AC15 — blank, the stale pin still planted, grades no carry; a malformed date refuses.
sed -i 's/^SPEC_CARRIES_CUTOFF=.*$/SPEC_CARRIES_CUTOFF=""/' "$d/.memory-tree.conf"
arm "a blank SPEC_CARRIES_CUTOFF turns the join off over a planted stale pin, announced" 0 "$d" "carries join · 0 chain spec(s) measured in 0 build(s), every status but WONTDO, not only live spec(s) · 0 clause(s) · 0 withdrawn · 0 owned node(s) · 0 finding(s), 0 at the Design exit only · SPEC_CARRIES_CUTOFF blank (arm off)" "[carries]"
sed -i 's/^SPEC_CARRIES_CUTOFF=.*$/SPEC_CARRIES_CUTOFF="2026-10-2"/' "$d/.memory-tree.conf"
arm "a SPEC_CARRIES_CUTOFF that is not an ISO date is REFUSED, never read as off" 1 "$d" "REFUSING — SPEC_CARRIES_CUTOFF 2026-10-2 is not an ISO date"
cp "$base/carries-conf" "$d/.memory-tree.conf"
sed -i 's/^DESIGN_VIEW=.*$/DESIGN_VIEW=""/' "$d/.memory-tree.conf"
arm "the cutoff set and a DESIGN_* key blank is a refusal naming the key" 1 "$d" "REFUSING — the carries join cannot read the design: DESIGN_VIEW is blank"
cp "$base/carries-conf" "$d/.memory-tree.conf"
check_carries_restored "the stale plant"
# AC4 — two whole carriers of one clause; then its two part carriers pinned to two hashes.
printf '\n**Carries:** cl-dAlpha-0002@%s whole\n' "$HA2" >> "$A1"
arm "two whole carriers of one clause REDS as [carries] ambiguous" 1 "$d" "[carries] \`carries <- ambiguous:cl-dAlpha-0002\` — carried whole by 2 spec(s)"
check_carries_restored "the two-whole-carriers plant"
sed -i "s/@$HA2 whole/@$HA2 part 1\/2/" "$A2"; printf '\n**Carries:** cl-dAlpha-0002@deadbeef part 2/2\n' >> "$A1"
arm "two part carriers pinning two hashes REDS as [carries] ambiguous, naming both" 1 "$d" "[carries] \`carries <- ambiguous:cl-dAlpha-0002\` — carried whole by 0 spec(s), pinned to 2 hashes"
check_carries_restored "the two-pins plant"
# AC11 — a parts gap, a withdrawn id, a malformed line, and a WONTDO second whole carrier.
sed -i "s/@$HA2 whole/@$HA2 part 1\/3/" "$A2"; printf '\n**Carries:** cl-dAlpha-0002@%s part 3/3\n' "$HA2" >> "$A1"
arm "parts 1/3 and 3/3 REDS as [carries] parts" 1 "$d" "[carries] \`carries <- parts:cl-dAlpha-0002\` — carried in parts part 1/3, part 3/3, not 1 to 3"
check_carries_restored "the parts plant"
printf '\n**Carries:** cl-dAlpha-0009@00000000 whole\n' >> "$A1"
arm "a carry of an id the record withdraws at the baseline REDS as [carries] withdrawn" 1 "$d" "[carries] \`carries <- withdrawn:cl-dAlpha-0009\`" "ghost:"
check_carries_restored "the withdrawn plant"
printf '\n**Carries:** cl-dAlpha-0001 whole\n' >> "$A1"
arm "a malformed Carries line REDS as [carries] malformed, and never as unbound" 1 "$d" "[carries] \`carries <- malformed:$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md\`" "unbound:"
check_carries_restored "the malformed plant"
write_carries_spec "$d" dAlpha 3 WONTDO "**Carries:** cl-dAlpha-0001@$HA1 whole" "" "$CA1"
git -C "$d" add -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
arm "a WONTDO second whole carrier is set apart: no ambiguous, and the line still measures 2" 0 "$d" "$CLINE" "[carries]"
sed -i 's/^\*\*Status:\*\* WONTDO/**Status:** OPEN/' "$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
arm "the same second carrier at OPEN REDS as [carries] ambiguous, so the status is what set it apart" 1 "$d" "[carries] \`carries <- ambiguous:cl-dAlpha-0001\`"
git -C "$d" rm -qf -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
check_carries_restored "the WONTDO plant"
# TOOL-dTrueNorth-16 AC11 — the status is the generator's header grammar: a second whole carrier whose
# header misses its base field does not parse, so it is set apart as unparsed and never collides. Red
# against the base join, whose own status reader read OPEN there and reported the clause ambiguous.
write_carries_spec "$d" dAlpha 3 OPEN "**Carries:** cl-dAlpha-0001@$HA1 whole" "" "$CA1"
sed -i 's/ · base 0123abcd//' "$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
git -C "$d" add -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
arm "a second carrier whose status header does not parse is set apart, never ambiguous" 0 "$d" "$CLINE" "[carries]"
git -C "$d" rm -qf -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-3.md"
check_carries_restored "the unparsed plant"
# TOOL-dTrueNorth-16 AC14 — one conf read, the generator's parse: a cutoff declared twice reads its LAST
# value, and one behind `export ` reads as bash reads it. Red against the base join, which took the first
# declaration and read the exported one as blank, turning the join off while the generator kept it armed.
{ printf 'SPEC_CARRIES_CUTOFF=""\n'; cat "$base/carries-conf"; } > "$d/.memory-tree.conf"
arm "a cutoff declared twice, blank then set, reads its last value" 0 "$d" "$CLINE" "[carries]"
sed 's/^SPEC_CARRIES_CUTOFF=/export SPEC_CARRIES_CUTOFF=/' "$base/carries-conf" > "$d/.memory-tree.conf"
arm "a cutoff behind export reads as set" 0 "$d" "$CLINE" "[carries]"
cp "$base/carries-conf" "$d/.memory-tree.conf"
# AC6 — a clause's backticked name dropped from its carrier's prose, its binding line left whole.
sed -i 's/`alpha-one`//' "$A1"
arm "a clause token in none of its carriers REDS as [carries] token, naming it" 1 "$d" "[carries] \`carries <- token:cl-dAlpha-0001\` — cl-dAlpha-0001's token \`alpha-one\` appears in none of its carriers"
check_carries_restored "the token plant"
# AC8 — another build's clause carried with no Moved line naming it here.
printf '\n**Carries:** cl-dBeta-0001@%s whole\n\n%s\n' "$HB1" "$CB1" >> "$A1"
arm "another build's clause carried with no Moved line REDS as [carries] crossbuild" 1 "$d" "[carries] \`carries <- crossbuild:cl-dBeta-0001\`"
# AC9 — the owner build's spec moves it here: green; then the receiving carrier drops its token.
write_carries_spec "$d" dBeta 1 OPEN "**Moved:** cl-dBeta-0001 to dAlpha by TOOL-dBeta-9" "**Carries:** cl-dBeta-0002@$HB2 whole" "" "$CB2"
git -C "$d" add -- "memory/builds/dBeta/spec/$CCUT-spec-TOOL-dBeta-1.md"
arm "the same carry with the owner build's Moved line naming this build is green over two builds" 0 "$d" "carries join · 3 chain spec(s) measured in 2 build(s)" "[carries]"
sed -i 's/`beta-one`//' "$A1"
arm "a moved clause's token is read from the RECEIVING build's carrier, and REDS when it lacks it" 1 "$d" "[carries] \`carries <- token:cl-dBeta-0001\` — cl-dBeta-0001's token \`beta-one\` appears in none of its carriers ($CSPEC/"
git -C "$d" rm -qf -- "memory/builds/dBeta/spec/$CCUT-spec-TOOL-dBeta-1.md"
check_carries_restored "the crossbuild and moved plants"
# AC7 — every chain spec untracked: the join measured nothing, and refuses.
git -C "$d" rm -qf -- "$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md" "$CSPEC/$CCUT-spec-TOOL-dAlpha-2.md"
arm "an armed join that measured no chain spec REFUSES, never green on nothing" 1 "$d" "REFUSING — the carries join measured no chain spec at/after SPEC_CARRIES_CUTOFF $CCUT"
mkdir -p "$d/$CSPEC"; cp "$base/carries-a1" "$A1"; cp "$base/carries-a2" "$A2"; git -C "$d" add -- "$CSPEC"
check_carries_restored "the unmeasured plant"
# AC5 — a revision drops a clause, a later one fixes a typo, so the drop sits two commits back. Its
#       plant is HISTORY, so it is undone by rewinding the scratch branch to the seed commit; the
#       copies then restore the LF bytes a reset under a global core.autocrlf would not keep.
d=$base/carries-history; seed_carries_repo "$d"; cseed=$(git -C "$d" rev-parse HEAD)
A1="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md"; A2="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-2.md"
cp "$A1" "$base/carries-a1"; cp "$A2" "$base/carries-a2"
grep -v "^\*\*Carries:\*\* cl-dAlpha-0001@" "$base/carries-a1" > "$A1"
printf '\n**Carries:** cl-dAlpha-0001@%s whole\n\n%s\n' "$HA1" "$CA1" >> "$A2"
git -C "$d" commit -qam drop --no-verify
printf '\nA typo fixed in a later revision.\n' >> "$A1"
git -C "$d" commit -qam typo --no-verify
arm "a clause an earlier revision carried and this one does not REDS as [carries] stopped, read two commits back" 1 "$d" "[carries] \`carries <- stopped:cl-dAlpha-0001\`"
git -C "$d" reset -q --hard "$cseed"
check_carries_restored "the stopped plant"
# TOOL-dTrueNorth-16 AC9 AC10 AC12 AC32 — ONE revision reader, ONE status filter and ONE date pattern,
# probed in-process over a history of the fixture's own: dAlpha-1 gains a line holding multi-byte
# characters, then a later line. Each arm is red against the base join, which had no
# `read_spec_revisions`, parsed the status inside `scan_carries` and compiled its own date pattern.
d=$base/carries-revs; seed_carries_repo "$d"
A1="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm seeded --no-verify
printf '\nThe caf\303\251 line \342\200\224 \342\234\223 multi-byte before the change.\n' >> "$A1"; git -C "$d" commit -qam multibyte --no-verify
printf '\nA later line, changed.\n' >> "$A1"; git -C "$d" commit -qam later --no-verify
rev_out=$(cd "$d" && "$PY" -c 'import importlib.util, subprocess, sys
path, kit, lint = sys.argv[1:4]
sys.path.insert(0, kit)
import design_lib as dl
import deviation_join as dj
spec = importlib.util.spec_from_file_location("cst", lint)
cst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cst)
calls, real = [], subprocess.run
def counted(*a, **k):
    calls.append(1)
    return real(*a, **k)
subprocess.run = counted
revs = dl.read_spec_revisions(".", [path])[path]
subprocess.run = real
shown = subprocess.run(["git", "show", revs[-1][0] + ":" + path], capture_output=True).stdout.decode("utf-8").replace("\r\n", "\n")
print("AC10 revisions", len(revs), "after", "equal" if revs[-1][2] == shown else "differs", "spawns", len(calls))
# TOOL-dLightToll-1: the carries join reads the stored tally, and reaches the one revision reader where
# the store is off, so this probe turns the switch to regraded for its one call.
import history_store
seen, orig, mode = [], dl.read_spec_revisions, history_store.read_policy_mode
def recorded(root, paths, *rest):
    seen.append(sorted(paths))
    return orig(root, paths, *rest)
dl.read_spec_revisions = recorded
history_store.read_policy_mode = lambda repo: ("regraded", "")
conf = dl.read_design_conf(".")
design = dl.read_design(".", conf)
specs, _st, skipped = cst.read_carries_specs(".", design, conf["SPEC_CARRIES_CUTOFF"], conf=conf)
dl.read_spec_revisions, history_store.read_policy_mode = orig, mode
print("AC12 one reader", dj.read_spec_revisions is orig and path in (seen[0] if seen else []))
wont = "**Status:** WONTDO · rev-1 · 2026-09-02 · node t · Tier-2 · base 0123abcd\n\n" + open(path, encoding="utf-8").read()
specs["dAlpha"].append(("memory/builds/dAlpha/spec/wontdo.md", wont, []))
amb = [f for f in cst.scan_carries(design, specs, exit_mode=True)["findings"] if f[1] == "ambiguous"]
print("AC9 scan_carries parses no status", len(amb) == 1)
print("AC32 one date pattern", cst.SPEC_DATE is dl.SPEC_FILE_DATE)' "$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md" "$MEMORY_TREE" "$LINT" 2>&1)
check_rev_probe() {   # $1 label · $2 the probe line it must print
  case "$rev_out" in *"$2"*) echo "arm ok    $1"; pass=$((pass+1)) ;; *) echo "arm FAIL  $1 — expected the probe to print: $2"; printf '%s\n' "$rev_out" | tail -3; fail=$((fail+1)) ;; esac
}
check_rev_probe "read_spec_revisions reads bytes: the last revision after a multi-byte line equals git show, in two spawns" "AC10 revisions 3 after equal spawns 2"
check_rev_probe "under regraded, read_carries_specs reaches the deviation population's one revision reader" "AC12 one reader True"
check_rev_probe "scan_carries parses no status: a WONTDO carrier handed past the filter collides" "AC9 scan_carries parses no status True"
check_rev_probe "the checker's SPEC_DATE is design_lib's one compiled pattern" "AC32 one date pattern True"
# TOOL-aLightenedLoop-1 AC7 AC8 — check 29's staged read, in-process over the same fixture: with no
# chain spec INPROGRESS, `building=True` stops after the statuses and every build carries `findings`
# None; with dAlpha-1 flipped to INPROGRESS it returns the full value, a findings list per build. Red
# against a derive with no `building` keyword, and against an early exit that ignores the statuses.
cov_out=$(cd "$d" && "$PY" -c 'import importlib.util, sys
path, kit, lint = sys.argv[1:4]
sys.path.insert(0, kit)
import design_lib as dl
spec = importlib.util.spec_from_file_location("cst", lint)
cst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cst)
conf = dl.read_design_conf(".")
def read_findings():
    v = cst.derive_carries_coverage(".", conf=conf, building=True)
    return sorted({type(e["findings"]).__name__ for e in v["builds"].values()})
print("AC7 early", read_findings())
text = open(path, encoding="utf-8").read()
open(path, "w", encoding="utf-8", newline="\n").write(text.replace("**Status:** OPEN", "**Status:** INPROGRESS", 1))
reads = []
real_texts = cst.read_carries_texts
def read_counted(*a, **k):
    reads.append(1)
    return real_texts(*a, **k)
cst.read_carries_texts = read_counted
try:
    print("AC8 full", read_findings())
    print("AC8 reads", len(reads))
finally:
    cst.read_carries_texts = real_texts
    open(path, "w", encoding="utf-8", newline="\n").write(text)' "$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md" "$MEMORY_TREE" "$LINT" 2>&1)
check_cov_probe() {   # $1 label · $2 the probe line it must print
  case "$cov_out" in *"$2"*) echo "arm ok    $1"; pass=$((pass+1)) ;; *) echo "arm FAIL  $1 — expected the probe to print: $2"; printf '%s\n' "$cov_out" | tail -3; fail=$((fail+1)) ;; esac
}
check_cov_probe "building=True with no INPROGRESS chain spec returns findings None for every build" "AC7 early ['NoneType']"
check_cov_probe "building=True with one INPROGRESS chain spec returns the full value's findings lists" "AC8 full ['list']"
# TOOL-aLightenedLoop-6 AC10 — the INPROGRESS read runs the status pass ONCE: `read_carries_specs`
# takes the triple the building path read. Red when it re-reads instead of taking `pre`: `AC8 reads 2`.
check_cov_probe "building=True with one INPROGRESS chain spec reads the chain texts once" "AC8 reads 1"
# TOOL-dTrueNorth-20 AC18 AC21 AC22 — ONE conf grammar, ONE row grammar and ONE date pattern, in-process.
# AC18: a cutoff key outside the carries keys, declared twice and then behind `export `, reads its LAST
# value through `read_conf_key`, red against the base reader, which took the first declaration and read
# the exported one as blank. AC21: the view's row grammar and the checker's date pattern are design_lib's
# own objects, and no `re.compile`/`re.match`/`re.search`/`re.fullmatch` call in asbuilt_view.py takes a
# string literal for its pattern, red against a second grammar compiled there. AC22: the date pattern's
# text is spelled in design_lib.py alone, red against a second copy in the checker.
d=$base/one-grammar; mkdir -p "$d"
one_out=$(cd "$d" && "$PY" -c 'import ast, importlib.util, pathlib, sys
kit, lint = sys.argv[1:3]
sys.path.insert(0, kit)
import asbuilt_view, design_lib
spec = importlib.util.spec_from_file_location("cst20", lint)
cst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cst)
root = pathlib.Path(".")
for name, text in (("twice", "SPEC_GUARD_LEGS_CUTOFF=\"2026-01-01\"\nSPEC_GUARD_LEGS_CUTOFF=\"2026-02-02\"\n"),
                   ("export", "export SPEC_GUARD_LEGS_CUTOFF=\"2026-03-03\"\n")):
    (root / ".memory-tree.conf").write_text(text, encoding="utf-8")
    print("AC18", name, cst.read_conf_key(root, "SPEC_GUARD_LEGS_CUTOFF"))
print("AC21 one row grammar", asbuilt_view.VIEW_ROW is design_lib.VIEW_ROW, "one date pattern",
      cst.SPEC_DATE is design_lib.SPEC_FILE_DATE)
ALLOWED = ("ROW_FOLLOW", "ROW_DEPARTS")
def scan_literal_patterns(tree):
    # TOOL-dTrueNorth-26 S8: a call is flagged when ANY str Constant leaf sits in its pattern argument,
    # so `r"^\| " + _CL` is seen as a literal is; each flag is named by the assignment it sits in.
    owner = {}
    for st in ast.walk(tree):
        if isinstance(st, ast.Assign):
            names = [t.id for t in st.targets if isinstance(t, ast.Name)]
            for sub in ast.walk(st.value):
                owner.setdefault(id(sub), names[0] if names else None)
    return [owner.get(id(n)) or "line %d" % n.lineno for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
            and n.func.value.id == "re" and n.func.attr in ("compile", "match", "search", "fullmatch") and n.args
            and any(isinstance(x, ast.Constant) and isinstance(x.value, str) for x in ast.walk(n.args[0]))]
src = pathlib.Path(asbuilt_view.__file__).read_text(encoding="utf-8")
flagged = scan_literal_patterns(ast.parse(src))
print("AC21 literal patterns", [f for f in flagged if f not in ALLOWED],
      "the walk flagged exactly the allowed targets before the allow-list", sorted(flagged) == sorted(ALLOWED))
planted = scan_literal_patterns(ast.parse(src + "\nSECOND = re.compile(r\"^\\| \" + _CL)\n"))
print("AC12 planted", [f for f in planted if f not in ALLOWED])' "$MEMORY_TREE" "$LINT" 2>&1)
check_one_probe() {   # $1 label · $2 the probe line it must print
  case "$one_out" in *"$2"*) echo "arm ok    $1"; pass=$((pass+1)) ;; *) echo "arm FAIL  $1 — expected the probe to print: $2"; printf '%s\n' "$one_out" | tail -3; fail=$((fail+1)) ;; esac
}
check_one_probe "a cutoff declared twice reads its last declaration through read_conf_key" "AC18 twice 2026-02-02"
check_one_probe "a cutoff behind export reads as bash reads it through read_conf_key" "AC18 export 2026-03-03"
check_one_probe "the view's row grammar and the checker's date pattern are design_lib's own" "AC21 one row grammar True one date pattern True"
check_one_probe "no re call in asbuilt_view.py holds a string-literal leaf in its pattern but ROW_FOLLOW and ROW_DEPARTS, which the walk flagged before the allow-list" "AC21 literal patterns [] the walk flagged exactly the allowed targets before the allow-list True"
check_one_probe "TOOL-dTrueNorth-26 AC12 a BinOp pattern with a literal leaf, re.compile(r\"^\\| \" + _CL), is flagged" "AC12 planted ['SECOND']"
# TOOL-dTrueNorth-26 AC1 AC3 AC11 AC14 AC15 — the closing diff review's minors, in-process. AC1: with
# every name of tree_lib.GIT_ENV_LEAKS exported, neither design_lib.run_git nor routed_commits.run_git
# passes one through, and routed_commits holds no second list, red against the base runners, which
# passed the env whole or lacked GIT_NAMESPACE. AC3: part 1/2 and part 2/3 are ONE parts finding naming
# both totals, and 1/2 with 2/2 none, red against the base arm, which read n from the first carrier.
# AC11: the view's and the join's clause grammar is design_lib's object, red against a module spelling
# it again. AC14: a bare CR in a view row stays in its text cell, red against the text-mode read, which
# split the row. AC15: a namesake tree_lib in sys.modules is left there and the kit's file is returned,
# red against the base loader, which returned the namesake. TOOL-dTrueNorth-31 AC6 (S6): each captured
# env is recorded as handed, and a runner handed none prints `inherits`, since git then inherits every
# leak; a scratch copy of routed_commits.run_git with `env=` taken out prints it, red against the
# `or {}` reading, which printed `leaks []` there. TOOL-dTrueNorth-31 AC11 (S11): under a namesake
# design_lib, a refusal raised through one load_design_lib is caught through a second, red against the
# loader that executed the kit file afresh on every call.
d=$base/minors26; mkdir -p "$d"
m26_out=$(cd "$d" && "$PY" -c 'import ast, importlib.util, os, pathlib, subprocess, sys
kit, lint = sys.argv[1:3]
sys.path.insert(0, kit)
import asbuilt_view, design_lib, deviation_join, routed_commits, tree_lib
envs, real = [], subprocess.run
class Done:
    returncode, stdout, stderr = 0, b"", b""
def captured(*a, **k):
    envs.append(k.get("env"))
    return Done()
def leaks(env):
    return "inherits" if env is None else sorted(set(env) & set(tree_lib.GIT_ENV_LEAKS))
src = pathlib.Path(routed_commits.__file__).read_text(encoding="utf-8")
pathlib.Path("noenv").mkdir(exist_ok=True)
pathlib.Path("noenv", "routed_commits.py").write_text(src.replace(", env=env)", ")"), encoding="utf-8")
ne = importlib.util.spec_from_file_location("routed_commits_noenv", "noenv/routed_commits.py")
noenv = importlib.util.module_from_spec(ne)
ne.loader.exec_module(noenv)
for name in tree_lib.GIT_ENV_LEAKS:
    os.environ[name] = "leaked"
subprocess.run = captured
design_lib.run_git(".", "status")
routed_commits.run_git(".", "status", may_fail=True)
noenv.run_git(".", "status", may_fail=True)
subprocess.run = real
for name in tree_lib.GIT_ENV_LEAKS:
    del os.environ[name]
print("AC1 design_lib leaks", leaks(envs[0]), "routed_commits leaks", leaks(envs[1]), "second list",
      hasattr(routed_commits, "GIT_LOCATION_VARS"))
print("AC6 env= taken out", src.count(", env=env)") == 1, "routed_commits leaks", leaks(envs[2]))
spec = importlib.util.spec_from_file_location("cst26", lint)
cst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cst)
text = "The reader takes one step."
h = design_lib.derive_clause_hash(text)
design = {"builds": {"dAb": {"cl-dAb-0001": (text, h, "baseline")}}, "retired": set(), "nodes": {}}
def parts(a, b):
    specs = {"dAb": [("memory/builds/dAb/spec/2026-09-02-spec-TOOL-dAb-%d.md" % n,
                      "# TOOL-dAb-%d\n\n**Carries:** cl-dAb-0001@%s part %s\n" % (n, h, p), []) for n, p in ((1, a), (2, b))]}
    return [f for f in cst.scan_carries(design, specs)["findings"] if f[1] == "parts"]
two = parts("1/2", "2/3")
print("AC3 totals 2 and 3 one finding", len(two) == 1 and "the totals 2 and 3" in two[0][3])
print("AC3 one n no finding", parts("1/2", "2/2") == [])
print("AC11 one clause grammar", asbuilt_view._CL is design_lib._CL, deviation_join._CL is design_lib._CL)
pathlib.Path("view.md").write_bytes(b"# v\n\n| Build | Clause | Text | Since |\n|---|---|---|---|\n| dAb | `cl-dAb-0001` | one\rtwo | baseline |\n")
try:
    kept = [r[2] for r in design_lib.read_design_view("view.md", ".")] == ["one\rtwo"]
except design_lib.DesignRefusal as exc:
    kept = "refused: %s" % str(exc).replace("\n", " ")
print("AC14 bare CR kept", kept)
pathlib.Path("namesake").mkdir(exist_ok=True)
pathlib.Path("namesake", "tree_lib.py").write_text("WHO = \"namesake\"\n", encoding="utf-8")
ns = importlib.util.spec_from_file_location("tree_lib", "namesake/tree_lib.py")
namesake = importlib.util.module_from_spec(ns)
ns.loader.exec_module(namesake)
sys.modules["tree_lib"] = namesake
got = cst.load_kit_module("tree_lib")
print("AC15 kit module", pathlib.Path(got.__file__).resolve() == pathlib.Path(kit, "tree_lib.py").resolve(),
      "namesake kept", sys.modules["tree_lib"] is namesake)
sys.modules["tree_lib"] = tree_lib
pathlib.Path("namesake", "design_lib.py").write_text("class DesignRefusal(ValueError):\n    pass\n", encoding="utf-8")
ns = importlib.util.spec_from_file_location("design_lib", "namesake/design_lib.py")
dl_namesake = importlib.util.module_from_spec(ns)
ns.loader.exec_module(dl_namesake)
sys.modules["design_lib"] = dl_namesake
first, second = cst.load_design_lib(), cst.load_design_lib()
try:
    raise first.DesignRefusal("x")
except second.DesignRefusal:
    caught = True
except ValueError:
    caught = False
print("AC11 of 31 one load", first is second, "caught", caught, "namesake kept", sys.modules["design_lib"] is dl_namesake,
      "kit file", pathlib.Path(first.__file__).resolve() == pathlib.Path(kit, "design_lib.py").resolve())' "$MEMORY_TREE" "$LINT" 2>&1)
check_m26_probe() {   # $1 label · $2 the probe line it must print
  case "$m26_out" in *"$2"*) echo "arm ok    $1"; pass=$((pass+1)) ;; *) echo "arm FAIL  $1 — expected the probe to print: $2"; printf '%s\n' "$m26_out" | tail -3; fail=$((fail+1)) ;; esac
}
check_m26_probe "TOOL-dTrueNorth-26 AC1 neither kit git runner passes a GIT_ENV_LEAKS name through, and routed_commits holds no second list" "AC1 design_lib leaks [] routed_commits leaks [] second list False"
check_m26_probe "TOOL-dTrueNorth-26 AC3 part 1/2 with part 2/3 is one parts finding naming both totals" "AC3 totals 2 and 3 one finding True"
check_m26_probe "TOOL-dTrueNorth-26 AC3 part 1/2 with part 2/2 is no parts finding" "AC3 one n no finding True"
check_m26_probe "TOOL-dTrueNorth-26 AC11 the view and the join read design_lib's own clause grammar" "AC11 one clause grammar True True"
check_m26_probe "TOOL-dTrueNorth-26 AC14 a bare CR in a view row stays in its text cell" "AC14 bare CR kept True"
check_m26_probe "TOOL-dTrueNorth-26 AC15 load_kit_module returns the kit's file and leaves a namesake in sys.modules" "AC15 kit module True namesake kept True"
check_m26_probe "TOOL-dTrueNorth-31 AC6 a runner with env= taken out hands subprocess.run no env, which inherits every leak, and the probe says so" "AC6 env= taken out True routed_commits leaks inherits"
check_m26_probe "TOOL-dTrueNorth-31 AC11 under a namesake design_lib, two load_design_lib calls return one cached kit load, so a refusal raised through one is caught through the other" "AC11 of 31 one load True caught True namesake kept True kit file True"
cl_files=$(grep -l -F 'cl-d[A-Z]\w+-\d{4}' "$MEMORY_TREE"/*.py | sed 's#.*/##' | tr '\n' ' ')
cl_lines=$(cat "$MEMORY_TREE"/*.py | grep -c -F 'cl-d[A-Z]\w+-\d{4}')
if [ "$cl_files:$cl_lines" = "design_lib.py :1" ]; then
  echo "arm ok    TOOL-dTrueNorth-26 AC11 the clause-id grammar is spelled once in the kit, in design_lib.py"; pass=$((pass+1))
else
  echo "arm FAIL  TOOL-dTrueNorth-26 AC11 the clause-id grammar is spelled once in the kit, in design_lib.py — files [$cl_files], lines $cl_lines"; fail=$((fail+1))
fi
date_in_lint=$(grep -c -F '[0-9]{2})-spec-' "$LINT")
date_in_lib=$(grep -c -F '[0-9]{2})-spec-' "$MEMORY_TREE/design_lib.py")
if [ "$date_in_lint:$date_in_lib" = "0:1" ]; then
  echo "arm ok    the spec filename date's pattern is spelled in design_lib.py alone"; pass=$((pass+1))
else
  echo "arm FAIL  the spec filename date's pattern is spelled in design_lib.py alone — checker $date_in_lint, design_lib $date_in_lib"; fail=$((fail+1))
fi

# TOOL-dGroundRules-46: the source join. One live spec whose acceptance fence sources a shell file by
# bare name reds; the same by a path carrying `/` is no hit; a bullet whose code span opens on the
# bare source reds too. $2 is the line planted after the AC1 bullet; a third word `fence` plants it
# inside a fenced block. The backticks are octal escapes, so this file's shell scanner reads no quote.
seed_source() {
  local sp="$1/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md" add="$2"
  [ "${3:-}" = fence ] && printf -v add '\n\140\140\140text\n%s\n\140\140\140' "$2"
  ADD="$add" awk '{print} /^- \*\*AC1\*\*/{print ENVIRON["ADD"]}' "$sp" > "$sp.tmp" && mv "$sp.tmp" "$sp"
  git -C "$1" add -A >/dev/null
}
d=$base/source-bare; scratch "$d"
seed_source "$d" "PROBE = bash -c '. helper.sh; f'" fence
arm "TOOL-dGroundRules-46 a bare-name source in a fenced acceptance literal REDS as [source]" 1 "$d" '[source] `helper.sh` — sources a shell file by bare name'
# TOOL-aPiecewiseGrade-5 S5: the `so_bare` counter read back nonzero, over the same fixture.
arm "PG5 AC5 the source join counts the bare-name source" 1 "$d" "1 sourced file(s) examined in 1 live spec(s) · 1 by bare name"
d=$base/source-whole; scratch "$d"
seed_source "$d" "PROBE = bash -c '. sub/helper.sh; f'" fence
arm "TOOL-dGroundRules-46 the same source by a path carrying a slash is no hit, and is counted" 0 "$d" "source join · 1 sourced file(s) examined in 1 live spec(s)" "[source]"
d=$base/source-tick; scratch "$d"
printf -v _tick -- '- When \140. helper.sh; f\140 runs, it prints \1400\140.'; seed_source "$d" "$_tick"
arm "TOOL-dGroundRules-46 a bullet whose code span opens on a bare-name source REDS as [source]" 1 "$d" '[source] `helper.sh`'

# TOOL-dGroundRules-63: the packet join. A stub at the packet instrument's path exits 1 printing a
# finding, and one chain build holds a registry row and a RUN.md and no packet, since no commit holds
# one (TOOL-aUntrackedPacket-1); its last phase BUILDING reds the join on that RUN.md, naming the build
# and the stub's summary line, and a later LANDED line takes the run out of it.
d=$base/packet; scratch "$d"
mkdir -p "$d/memory/builds/dClosedLoop/build" "$d/memory/builds/tChain"
printf 'import sys\nprint("packet: tChain - stub - byte compare red")\nsys.exit(1)\n' \
  > "$d/memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py"
printf '[[build]]\nslug = "tChain"\n' > "$d/memory/project/chain.toml"
printf '# tChain - run state\n\nphase: BUILDING\n' > "$d/memory/builds/tChain/RUN.md"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm packet --no-verify
arm "TOOL-dGroundRules-63 a live chain run whose packet check exits 1 REDS as [packet] naming the build" 1 "$d" 'memory/builds/tChain/RUN.md [packet] `tChain` — packet.py --check exited 1: packet: tChain - stub - byte compare red'
# TOOL-aUntrackedPacket-1: the same live run with the registry gone refuses naming it. RED-first, staged
# at the close: an absent registry read as no builds, which counts no live run and exits 0.
rm -f "$d/memory/project/chain.toml"
arm "TOOL-aUntrackedPacket-1 a live run whose instrument is tracked and whose chain registry is absent REFUSES" 1 "$d" 'REFUSING — the packet join cannot name its instrument, or its builds from memory/project/chain.toml: the registry does not exist' '[packet]'
# The registry present and naming no build refuses too. RED-first: the raise guarded on the file's absence alone.
printf '# no build\n' > "$d/memory/project/chain.toml"
arm "TOOL-aUntrackedPacket-1 a live run whose chain registry names no build REFUSES" 1 "$d" 'the registry names no chain build' '[packet]'
git -C "$d" checkout -q -- memory/project/chain.toml
# TOOL-aBatchedPacket-1: the arm above prints the stub's line whichever way the join ran, since the
# front door beside the checker sends a stub down its fallback; the marker arm below is what shows
# the route. This one runs a copy of the checker in a tool root holding the memory-tree kit and no
# door, which must run the instrument itself, print the same line and nothing of a marker door.
nd=$base/nodoor; mkdir -p "$nd"; cp "$LINT" "$nd/"; cp -r "$MEMORY_TREE" "$nd/memory-tree"
door_lint=$LINT; LINT="$nd/check-spec-tokens.py"
arm "TOOL-aBatchedPacket-1 a checker with no front door beside it runs the instrument and REDS with the same line" 1 "$d" '[packet] `tChain` — packet.py --check exited 1: packet: tChain - stub - byte compare red' 'marker door'
# TOOL-aBatchedPacket-2: the same copy in a tool root that also holds a MARKER door, which prints its
# own line and exits 1 without running anything. The [packet] reason must quote that line, so a
# checker that stops routing the join through a door sitting beside it reds here.
md=$base/markerdoor; mkdir -p "$md"; cp "$door_lint" "$md/"; cp -r "$MEMORY_TREE" "$md/memory-tree"
printf 'import sys\nprint("chain-packet: marker door ran")\nsys.exit(1)\n' > "$md/chain-packet.py"
LINT="$md/check-spec-tokens.py"
arm "TOOL-aBatchedPacket-2 a checker with a marker door beside it runs the join through that door and REDS quoting its line" 1 "$d" '[packet] `tChain` — packet.py --check exited 1: chain-packet: marker door ran'
LINT=$door_lint
printf 'phase: LANDED\n' >> "$d/memory/builds/tChain/RUN.md"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm landed --no-verify
arm "TOOL-dGroundRules-63 the same run once LANDED is not graded, and the join says so" 0 "$d" "packet join · 0 live chain run(s) · 0 packet(s) checked" "[packet]"

# TOOL-dFoldedAudit-4: the supersede join, one scratch repo per case. Each case appends to scratch()'s
# own spec, dated 2026-09-02, past one blank line, so its first appended line is line 13, and the checker
# reads that tracked file's working-tree bytes. The break each arm's RED-first observation stages, at the
# close: the search run per line, which misses the wrap, and the exemption cut from the filter, which
# silences the hit. The wrap is the house width's, because a planted token would prove the regex over
# nothing a spec writes. The backticks are octal escapes, so this file's shell scanner reads no quote.
SU_SPEC=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md
SU_PROSE='A one-line correction left the first spec wrong, and its text now stands superseded by name.'
seed_supersede() {   # $1 dir · $2 the key's value · rest: the lines appended
  local d=$1 cut=$2; shift 2
  scratch "$d"
  printf 'SPEC_SUPERSEDE_CUTOFF="%s"\n' "$cut" > "$d/.memory-tree.conf"
  { printf '\n'; printf '%s\n' "$@"; } >> "$d/$SU_SPEC"
}
d=$base/su-prose; seed_supersede "$d" 2026-09-02 "$SU_PROSE"
arm "TOOL-dFoldedAudit-4 the phrase in prose REDS as [supersede] naming its line" 1 "$d" '[supersede] `supersede <- line 13`'
d=$base/su-wrap; seed_supersede "$d" 2026-09-02 \
  'A one-line correction left the first spec wrong, and the text it carries now stands superseded by' \
  'name in the second spec, where nobody reads it.'
arm "TOOL-dFoldedAudit-4 the phrase wrapped at the house width is one hit naming its first line" 1 "$d" '[supersede] `supersede <- line 13`'
d=$base/su-case; seed_supersede "$d" 2026-09-02 'Superseded by name, it opens a sentence.'
arm "TOOL-dFoldedAudit-4 the case fold reads the phrase opening a sentence" 1 "$d" '[supersede] `supersede <- line 13`'
d=$base/su-quote; seed_supersede "$d" 2026-09-02 'It names "superseded by name" in double quotes.'
arm "TOOL-dFoldedAudit-4 the phrase in double quotes is no hit" 0 "$d" "1 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-09-02 · 0 hit(s)" "[supersede]"
printf -v _tick -- 'It names \140superseded by name\140 in a code span.'
d=$base/su-tick; seed_supersede "$d" 2026-09-02 "$_tick"
arm "TOOL-dFoldedAudit-4 the phrase in a code span is no hit" 0 "$d" "1 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-09-02 · 0 hit(s)" "[supersede]"
printf -v _fence -- '\140\140\140'
d=$base/su-fence; seed_supersede "$d" 2026-09-02 "${_fence}text" 'superseded by name' "$_fence"
arm "TOOL-dFoldedAudit-4 the phrase in a fence is no hit" 0 "$d" "1 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-09-02 · 0 hit(s)" "[supersede]"
printf '%s\n' "$SU_PROSE" >> "$d/$SU_SPEC"
arm "TOOL-dFoldedAudit-4 the blanking moves no line: the prose past that fence names line 16" 1 "$d" '[supersede] `supersede <- line 16`'
d=$base/su-before; seed_supersede "$d" 2026-09-03 "$SU_PROSE"
arm "TOOL-dFoldedAudit-4 a spec dated the day before is counted and not graded" 0 "$d" "0 hit(s) · 1 pre-cutoff live spec(s) carry it and are not graded" "[supersede]"
d=$base/su-off; seed_supersede "$d" '' "$SU_PROSE"
arm "TOOL-dFoldedAudit-4 a blank key turns the join off and still counts the carrier" 0 "$d" "SPEC_SUPERSEDE_CUTOFF blank (arm off) · 1 live spec(s) carry it" "[supersede]"
d=$base/su-waiver; seed_supersede "$d" 2026-09-02 "$SU_PROSE"
printf 'supersede <- line 13\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
arm "TOOL-dFoldedAudit-4 a waiver row beside a hit does not silence it" 1 "$d" '[supersede] `supersede <- line 13`' "STALE WAIVER"
arm "TOOL-dFoldedAudit-4 the join's line prints with the text --dispatch filters on" 1 "$d" "supersede join · 1 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-09-02 · 1 hit(s) · 0 pre-cutoff live spec(s) carry it and are not graded · of 1 live spec(s) · "
ARM_ARGS=(--list)
arm "TOOL-dFoldedAudit-4 --list reads the waived token as a HIT" 0 "$d" 'HIT    [supersede]' 'WAIVED [supersede]'
ARM_ARGS=()

# TOOL-dFairHearing-48 S9: the arm-labels join. The scratch tree tracks one suite spelling `FH1 AC1`, and
# each edit appends a `New arm:` line and the bullet, then resets. Staged red by deleting the
# scan_arm_labels call. WHAT THESE DO NOT CHECK: that the arm under a spelled label runs.
d=$base/labels; scratch "$d"
ls_spec=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md
ls_two=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md
printf 'the FH1 AC1 arm\n' > "$d/x.test.sh"
printf 'the FH1 AC10 arm\n' > "$d/y.test.sh"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm labels --no-verify
albase=$(git -C "$d" rev-parse HEAD)
write_arm_label() {   # $1 the spec's repo-relative path · $2 the arm line's suite · $3 its covers · $4 the label
  printf '\nNew arm: %s · covers %s · the arm · none\n\n### Inventory\n\n- The suite arm labels `%s`.\n' "$2" "$3" "$4" >> "$d/$1"
}
write_second_spec() {  # $1 the Status word: a second spec, so the first keeps the tree's live population whole
  sed -e 's/TOOL-tOne-1/TOOL-tOne-2/' -e "s/^\*\*Status:\*\* OPEN/**Status:** $1/" "$d/$ls_spec" > "$d/$ls_two"
  write_arm_label "$ls_two" x.test.sh AC1 'FH2 AC1'
  git -C "$d" add -A >/dev/null
}
arm "FH48 AC9 a tree with no carrier prints a zero and refuses nothing" 0 "$d" "arm-labels join · 0 label(s) in 0 spec(s)" "[arm-labels]"
write_arm_label "$ls_spec" '`x.test.sh`' AC1 'FH1 AC1'
arm "FH48 AC9 a label its covering suite spells is clean" 0 "$d" "arm-labels join · 1 label(s) in 1 spec(s), every status but WONTDO, not only live spec(s) · 0 hit(s)" "[arm-labels]"
git -C "$d" reset -q --hard "$albase"
write_arm_label "$ls_spec" x.test.sh AC1 'FH2 AC1'
arm "FH48 AC9 a label no suite spells REDS as [arm-labels]" 1 "$d" "[arm-labels] \`arm-labels <- $ls_spec FH2 AC1\`"
git -C "$d" reset -q --hard "$albase"
write_arm_label "$ls_spec" x.test.sh none 'FH1 AC1'
arm "FH48 AC9 a spelled label with no covering arm REDS" 1 "$d" "[arm-labels] \`arm-labels <- $ls_spec FH1 AC1\`"
git -C "$d" reset -q --hard "$albase"
write_arm_label "$ls_spec" y.test.sh AC1 'FH1 AC1'
arm "FH48 AC9 FH1 AC10 in the suite does not meet FH1 AC1" 1 "$d" "[arm-labels] \`arm-labels <- $ls_spec FH1 AC1\`"
git -C "$d" reset -q --hard "$albase"
write_second_spec CLOSED
arm "FH48 AC9 a CLOSED carrier is graded" 1 "$d" "[arm-labels] \`arm-labels <- $ls_two FH2 AC1\`"
git -C "$d" reset -q --hard "$albase"
write_second_spec WONTDO
arm "FH48 AC9 a WONTDO carrier is set apart" 0 "$d" "arm-labels join · 0 label(s) in 0 spec(s)" "[arm-labels]"
git -C "$d" reset -q --hard "$albase"
printf '\n```\n- The suite arm labels `FH2 AC1`.\n```\n' >> "$d/$ls_spec"
arm "FH48 AC9 a fenced bullet is unread" 0 "$d" "arm-labels join · 0 label(s) in 0 spec(s)" "[arm-labels]"
git -C "$d" reset -q --hard "$albase"
write_arm_label "$ls_spec" x.test.sh AC1 'FH2 AC1'
printf 'arm-labels <- %s FH2 AC1\t1\tabcdef12\tseeded\n' "$ls_spec" >> "$d/memory/project/spec-token-waivers.txt"
arm "FH48 AC9 a waiver row reaches a hit" 0 "$d" "1 label(s) in 1 spec(s)" "STALE WAIVER"
git -C "$d" reset -q --hard "$albase"

# TOOL-dPavedRoad-1 — --spec, a writer's self-check: the named specs graded as if live, whatever their
# status and whether or not git tracks them. The fixture spec is UNTRACKED and DEFERRED, so the bare
# run grades none of it; its sibling is untracked and OPEN; the tracked spec produces the one waived
# hit, so a stale-waiver arm run over the one named spec would call that row STALE.
d=$base/onespec; scratch "$d"
printf 'SPEC_AC_ORDER_CUTOFF="%s"\nSPEC_HANDOFF_CUTOFF="%s"\n' "$HCUT" "$HCUT" > "$d/.memory-tree.conf"
sed -i 's|^`real leg`\.|`imaginary leg`.|' "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-1.md"
printf 'imaginary leg\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null
os_spec="$SPECDIR/$HCUT-spec-EXMP-tOne-5.md"
write_handoff_spec "$d" "$os_spec" EXMP-tOne-5 DEFERRED \
  '## 3. Non-goals (OUT)' '' '### Edges' '' \
  '- **hands-off** `EXMP-tOne-6` — it reads `--frob` from this unit.' '' \
  '## 6. Acceptance criteria' '' '- **AC2** — a second criterion.' '- **AC1** — a first criterion.'
arm "PR1 the bare run leaves an untracked DEFERRED spec ungraded" 0 "$d" "spec-tokens: 1 live spec(s) · 0 terminal spec(s) not graded"
ARM_ARGS=(--spec "$os_spec")
arm "PR1 AC1 --spec grades the untracked DEFERRED spec and REDS on its descending labels" 1 "$d" "EXMP-tOne-5.md [ac-order] \`ac-order <- AC2\`"
sed -i -e 's|^- \*\*AC2\*\* — a second|- **AC1** — a second|' -e 's|^- \*\*AC1\*\* — a first|- **AC2** — a first|' "$d/$os_spec"
write_handoff_spec "$d" "$SPECDIR/$HCUT-spec-EXMP-tOne-6.md" EXMP-tOne-6 OPEN \
  '## 4. Design' '' 'It reads the flag this unit was handed.'
arm "PR1 AC3 --spec reads an untracked OPEN sibling from disk and REDS on the token it never names" 1 "$d" "[handoff] \`EXMP-tOne-5>EXMP-tOne-6:--frob\`"
sed -i 's|It reads the flag|It reads `--frob`, the flag|' "$d/$SPECDIR/$HCUT-spec-EXMP-tOne-6.md"
arm "PR1 AC2 --spec calls no waiver row stale that only another spec produces, and skips the carries join" 0 "$d" "carries join · skipped under --spec" "STALE"
arm "PR1 AC2 --spec skips the packet join and says so" 0 "$d" "packet join · skipped under --spec" "STALE"
ARM_ARGS=(--spec "${PFX}gate.sh")
arm "PR1 AC4 --spec REFUSES an operand that is not a spec" 2 "$d" "REFUSING — --spec ${PFX}gate.sh is not a spec under memory/builds/<slug>/spec/"
ARM_ARGS=(--spec "$SPECDIR/no-such-spec.md")
arm "PR1 AC4 --spec REFUSES an operand that names no file" 2 "$d" "REFUSING — --spec $SPECDIR/no-such-spec.md is not a file"
ARM_ARGS=()

# ---- TOOL-aSmoothedDispatch-5: the two --spec arms the PR1 arms above do not cover, kept at
#      TOOL-aSmoothedDispatch-22's reconcile and re-pointed at main's --spec output. The named spec
#      is written and NEVER added. The overlay-parity arms below read the same scratch repo.
sc_spec="$SPECDIR/$HCUT-spec-TOOL-tOne-7.md"
d=$base/specmode; scratch "$d"   # its own repo: a red spec left here must not reach the packet arms' `scope`
write_handoff_spec "$d" "$sc_spec" TOOL-tOne-7 OPEN '## 7. Gates' '' '`real leg`.'
sed -i 's|^`real leg`\.|`imaginary leg`.|' "$d/memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md"
ARM_ARGS=(--spec "$sc_spec")
arm "SD5 AC2 a hit only in the tracked spec is not reported under --spec" 0 "$d" "--spec · 1 named spec(s) graded whatever their status · 1 live spec(s)" "2026-09-02-spec-TOOL-tOne-1.md"
ARM_ARGS=(--spec)
arm "SD5 AC3 --spec with no value REFUSES with exit 2" 2 "$d" "REFUSING — --spec names no spec"
ARM_ARGS=()

# TOOL-aSmoothedDispatch-8 S2: the gov-spec-writer overlay quotes the exit-1 row and summary shapes, and a
# red --spec run must print both. The spans are read from the overlay itself, so a reworded overlay or
# checker print reds here. A missing overlay or an empty span is a FAIL, never two arms over an empty
# needle, which every output carries. TOOL-dBoundRoles-19 moved that overlay out of the roles kit's house
# text file into the instruction overlay, so the spans are read from the text of its one home there, the
# level-5 unit the house step tagged for gov-spec-writer; no such unit, or no text, is the same FAIL.
sp_overlay="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/.governance/instructions.toml"
sp_tag="repo.""house.""gov-spec-writer"
sp_text=$("$PY" -c 'import pathlib, sys, tomllib
try:
    rows = tomllib.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")).get("unit", [])
except (OSError, ValueError):
    rows = []
print(next((u.get("text", "") for u in rows if u.get("tag") == sys.argv[2] and u.get("level") == 5), ""))' \
  "$sp_overlay" "$sp_tag" 2>/dev/null | tr -d '\r')
sp_row=$(printf '%s\n' "$sp_text" | grep -o '`spec-tokens: <spec path> \[[^`]*`' | head -1 | tr -d '`')
sp_sum=$(printf '%s\n' "$sp_text" | grep -o '`spec-tokens: <N> unwaived[^`]*`' | head -1 | tr -d '`')
if [ -z "$sp_row" ] || [ -z "$sp_sum" ]; then
  echo "arm FAIL  SD8 AC2 the overlay unit $sp_tag of $sp_overlay quotes no row span or no summary span"; fail=$((fail+1))
else
  d=$base/specmode
  write_handoff_spec "$d" "$sc_spec" TOOL-tOne-7 OPEN '## 7. Gates' '' '`imaginary leg`.'
  sp_row=${sp_row//'<spec path>'/$sc_spec}; sp_row=${sp_row//'<kind>'/leg}
  sp_sum=${sp_sum//'<N>'/1}
  ARM_ARGS=(--spec "$sc_spec")
  arm "SD8 AC2 a red --spec run prints the overlay's row span" 1 "$d" "$sp_row"
  arm "SD8 AC2 a red --spec run prints the overlay's summary span" 1 "$d" "$sp_sum"
  ARM_ARGS=()
fi

# TOOL-aNimbleMend-4 — --pass-spec, the pass form of --spec: the one spec of the newest unit the
# range's commits name. The scratch repo gains a conf declaring the family, in a commit naming no
# unit, then an empty commit whose subject names the tracked spec's unit. Every range is spelled or
# set on the arm, since a bar may run this suite with GATE_BASE exported. The `--spec · 1 named`
# arm is the one a flag grading the whole corpus reds: that run prints no mode segment.
d=$base/passspec; scratch "$d"
printf 'FAMILIES="tooling:TOOL"\n' > "$d/.memory-tree.conf"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm "the conf, naming no unit" --no-verify
ps_base=$(git -C "$d" rev-parse HEAD~1)
ps_spec="$SPECDIR/$HCUT-spec-TOOL-tOne-1.md"
ARM_ARGS=(--pass-spec HEAD~1..HEAD)
arm "NM4 AC3 --pass-spec over a commit naming no unit grades nothing and exits 0" 0 "$d" "--pass-spec · HEAD~1..HEAD · names no specced unit · 0 spec(s) graded" "--spec ·"
git -C "$d" commit -q --allow-empty -m "feat: TOOL-tOne-1 a pass" --no-verify
arm "NM4 AC2 --pass-spec names the unit of the last commit and its spec" 0 "$d" "--pass-spec · HEAD~1..HEAD · TOOL-tOne-1 · $ps_spec"
arm "NM4 AC2 --pass-spec grades that one spec by the --spec path" 0 "$d" "--spec · 1 named spec(s) graded"
ARM_ARGS=(--pass-spec no-such-rev..HEAD)
arm "NM4 AC4 --pass-spec REFUSES a range that does not resolve" 2 "$d" "REFUSING — --pass-spec no-such-rev..HEAD" "--spec ·"
ARM_ARGS=(--pass-spec --spec "$ps_spec")
arm "NM4 AC4 --pass-spec REFUSES beside --spec" 2 "$d" "REFUSING — --pass-spec takes its one spec from the range"
ARM_ARGS=(--pass-spec)
GATE_BASE=$ps_base arm "NM4 AC5 --pass-spec with no operand reads the inherited GATE_BASE" 0 "$d" "--pass-spec · $ps_base..HEAD · TOOL-tOne-1"
GATE_BASE= arm "NM4 AC5 --pass-spec with no operand and a blank GATE_BASE reads the last commit" 0 "$d" "--pass-spec · HEAD~1..HEAD · TOOL-tOne-1"
ARM_ARGS=()

# TOOL-aScopedCheck-3 — --help, and --run-checks, the four checks of a spec writer over the named specs.
# The scratch repo declares no spec format and no facts list, so the hygiene and pinned-facts children
# refuse with 2 there: the AC2 arm's exit is that highest status, and its verdict line the hit's own 1.
d=$base/runchecks; scratch "$d"
ARM_ARGS=(--help)
arm "SC3 AC5 --help prints the usage and grades nothing" 0 "$d" "check-spec-tokens.py --run-checks <path>..." "live spec(s)"
ARM_ARGS=(--run-checks "${PFX}gate.sh")
arm "SC3 AC4 --run-checks REFUSES an operand that is not a spec before any child starts" 2 "$d" "REFUSING — --spec ${PFX}gate.sh is not a spec" "== "
sed -i 's|^`real leg`\.|`imaginary leg`.|' "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-1.md"
ARM_ARGS=(--run-checks "$SPECDIR/$HCUT-spec-TOOL-tOne-1.md")
arm "SC3 AC2 --run-checks gives the spec tokens child's own status on its verdict line" 2 "$d" "spec-tokens: run-checks · spec tokens · exit 1"
ARM_ARGS=()
# TOOL-aScopedCheck-1's fix pass — a repo that declares both, so each child grades: a clean spec, one holding a
# fault of the hygiene check and one of the number arm, and a checker with no other checker beside it, whose
# rows say `not run` and move no status. The staged break is an argument dropped from a row of the checker's plan.
# check_run_verdicts: --run-checks over the scratch spec of a repo, held to its exit and to every verdict line.
check_run_verdicts() {   # $1 label · $2 dir · $3 rc · $4..$7 the hygiene, spec tokens, lexicon and practice words
  local spec="$SPECDIR/$HCUT-spec-TOOL-tOne-1.md" out rc want
  want="memory hygiene · $spec · $4"$'\n'"spec tokens · $5"$'\n'"lexicon · $6"$'\n'"writing practice · $7"
  out=$(cd "$2" && "$PY" "$LINT" --run-checks "$spec" 2>&1); rc=$?
  out=$(sed -n 's/\r$//; s/ · not run · no .* kit holding .*/ · not run/; s/^spec-tokens: run-checks · //p' <<<"$out")
  if [ "$rc" = "$3" ] && [ "$out" = "$want" ]; then echo "arm ok    $1"; pass=$((pass+1)); return; fi
  echo "arm FAIL  $1 — expected rc $3, got $rc, and these verdicts:"; echo "$out"; fail=$((fail+1))
}
d=$base/runverdicts; scratch "$d"
printf 'DISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nSPEC_FORMAT_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
: > "$d/memory/project/unpinned-facts.txt"
printf '\n## 9. Revision log\n\n- rev-1 · %s · initial draft.\n' "$HCUT" >> "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-1.md"
# A sibling spec with a leg hit, which only a child that lost its operands reads.
sed 's|`real leg`|`imaginary leg`|; s|tOne-1|tOne-2|' "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-1.md" > "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-2.md"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm declared --no-verify
check_run_verdicts "SC3 --run-checks over a clean spec gives every check exit 0" "$d" 0 "exit 0" "exit 0" "exit 0" "exit 0"
door_lint=$LINT; LINT="$nd/check-spec-tokens.py"; rm "${nd:?}"/*/check-memory-hygiene.sh
check_run_verdicts "SC3 --run-checks names each missing checker as not run, and no status moves" "$d" 0 "not run" "exit 0" "not run" "not run"
LINT=$door_lint
sed -i 's|^- rev-1 .*|The bar runs 142 legs.|' "$d/$SPECDIR/$HCUT-spec-TOOL-tOne-1.md"
check_run_verdicts "SC3 --run-checks reds an unlogged rev and an unpinned figure, each on its own row" "$d" 1 "exit 1" "exit 0" "exit 0" "exit 1"

# TOOL-aLightenedLoop-3 AC5 AC6 AC7: THE INPUT RECORD. A run with SPEC_TOKENS_INPUTS naming a file
# prints the same bytes and exits as the run without it, and its record names the fixture's spec and
# leg manifest as reads and its `git ls-files` as a run; `--input-key` over that record prints one
# 40-hex digest, and over a record holding a `popen` line prints nothing and exits 1. The staged break
# is a tracer that prints one line, which reds the first arm alone.
check_input_arm() {   # $1 label · $2 the status of the test that decides it
  if [ "$2" = 0 ]; then echo "arm ok    $1"; pass=$((pass+1)); else echo "arm FAIL  $1"; fail=$((fail+1)); fi
}
d=$base/inputs; scratch "$d"
li_rec="$base/inputs.rec"
li_plain=$(cd "$d" && "$PY" "$LINT" 2>&1); li_prc=$?
li_traced=$(cd "$d" && SPEC_TOKENS_INPUTS="$li_rec" "$PY" "$LINT" 2>&1); li_trc=$?
[ "$li_plain" = "$li_traced" ] && [ "$li_prc" = "$li_trc" ] && [ -n "$li_plain" ]
check_input_arm "LL3 AC6 a traced run prints the bytes and exits as the untraced one ($li_prc, $li_trc)" $?
"$PY" -c '
import json, os, sys
L = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8")]
r = [os.path.basename(x["path"]) for x in L if x["kind"] == "read"]
ok = "2026-09-02-spec-TOOL-tOne-1.md" in r and "gate-legs.json" in r and any(x["kind"] == "run" and x["argv"][-1:] == ["ls-files"] for x in L)
sys.exit(0 if ok else 1)' "$li_rec" 2>/dev/null
check_input_arm "LL3 AC5 the record names the fixture's spec and leg manifest as reads and git ls-files as a run" $?
li_key=$(cd "$d" && "$PY" "$LINT" --input-key "$li_rec" 2>&1); li_krc=$?; li_key=${li_key//$'\r'/}
[ "$li_krc" = 0 ] && [[ $li_key =~ ^[0-9a-f]{40}$ ]]
check_input_arm "LL3 AC7 --input-key over a replayable record prints one 40-hex digest" $?
printf '{"kind":"popen","argv":["x"]}\n' > "$base/inputs.bad"
li_key=$(cd "$d" && "$PY" "$LINT" --input-key "$base/inputs.bad" 2>&1); li_krc=$?
[ "$li_krc" = 1 ] && [ -z "$li_key" ]
check_input_arm "LL3 AC7 --input-key over a record holding a popen line prints nothing and exits 1" $?

# TOOL-dLightToll-5 AC1-AC4: THE PACKET JOIN'S SCOPE. Two live chain builds, tA and tB, over a stub
# instrument that logs each slug it checks; tA's check ends only after tB's, or prints `alone` after ten
# seconds, so `met` shows the two ran side by side. Staged RED at the close: a pool of one worker, the
# scope test dropped, the unchecked slugs kept out of `seen_waived`, and the `packet` line dropped.
d=$base/scope; scratch "$d"
mkdir -p "$d/memory/builds/dClosedLoop/build" "$d/memory/builds/tA" "$d/memory/builds/tB"
cat > "$d/memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py" <<'STUB'
import pathlib, sys, time
slug, g = sys.argv[2], pathlib.Path(".git/pk")
g.mkdir(exist_ok=True)
with open(g / "runs", "a") as fh:
    fh.write(slug + "\n")
met = slug != "tA"
for _ in range(100):
    if met or (g / "done.tB").exists():
        met = True
        break
    time.sleep(0.1)
(g / f"done.{slug}").touch()
print(f"packet: {slug} {'met' if met else 'alone'}")
sys.exit(0 if (pathlib.Path(".git") / f"green.{slug}").exists() else 1)
STUB
for sc_b in tA tB; do
  printf '[[build]]\nslug = "%s"\n' "$sc_b" >> "$d/memory/project/chain.toml"
  printf '# run state\n\nphase: BUILDING\n' > "$d/memory/builds/$sc_b/RUN.md"
done
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm scope --no-verify
# Run the checker over the packet fixture, each argument one NAME=VALUE of its environment. It sets sc_out,
# sc_rc, sc_hits (the hits' tails in print order, space-joined) and sc_runs (the slugs the instrument checked).
run_packet_checker() {
  rm -rf "$d/.git/pk"
  sc_out=$(cd "$d" && env -u SPEC_TOKENS_PACKETS_OF -u SPEC_TOKENS_INPUTS "$@" "$PY" "$LINT" 2>&1); sc_rc=$?
  sc_out=${sc_out//$'\r'/}
  sc_hits=$(sed -n 's/.*\[packet\] .*exited 1: packet: \(.*\)$/\1/p' <<<"$sc_out" | tr '\n' ' ')
  sc_runs=$(tr -d '\r' 2>/dev/null < "$d/.git/pk/runs" | tr '\n' ' ')   # silenced before the `<`: the file may be absent
}
run_packet_checker A=1
[ "$sc_rc" = 1 ] && [ "$sc_hits" = "tA met tB met " ] && [[ $sc_out$'\n' == *"2 live chain run(s) · 2 packet(s) checked"$'\n'* ]]
check_input_arm "dLightToll-5 AC1 with no scope both packets run side by side and their hits keep the packets' order ($sc_rc, $sc_hits)" $?
run_packet_checker SPEC_TOKENS_PACKETS_OF=tA
[ "$sc_rc" = 1 ] && [[ $sc_hits == "tA "* && $sc_hits != *tB* ]] && [ "$sc_runs" = "tA " ] \
  && [[ $sc_out$'\n' == *"2 live chain run(s) · 1 packet(s) checked · only tA's, by SPEC_TOKENS_PACKETS_OF"$'\n'* ]]
check_input_arm "dLightToll-5 AC2 a scope checks and reds on that build's packet alone, and the line names it ($sc_rc, $sc_runs)" $?
run_packet_checker SPEC_TOKENS_PACKETS_OF=tOne
[ "$sc_rc" = 0 ] && [ ! -e "$d/.git/pk/runs" ] && [[ $sc_out$'\n' == *"0 packet(s) checked · only tOne's, by SPEC_TOKENS_PACKETS_OF"$'\n'* ]]
check_input_arm "dLightToll-5 AC2 a scope naming a build with no packet checks none and says so ($sc_rc)" $?
run_packet_checker SPEC_TOKENS_PACKETS_OF=tB SPEC_TOKENS_INPUTS="$base/scope.rec"
li_key=$(cd "$d" && "$PY" "$LINT" --input-key "$base/scope.rec" 2>&1); li_krc=$?
[ "$sc_rc" = 1 ] && [ "$li_krc" = 1 ] && [ -z "$li_key" ] && [ "$(tr -d '\r' < "$d/.git/pk/runs")" = tB ]
check_input_arm "dLightToll-5 AC4 the record of a run that checked a packet keys nothing and is not replayed" $?
run_packet_checker SPEC_TOKENS_PACKETS_OF=tOne SPEC_TOKENS_INPUTS="$base/scope.rec"
li_key=$(cd "$d" && "$PY" "$LINT" --input-key "$base/scope.rec" 2>&1); li_krc=$?; li_key=${li_key//$'\r'/}
[ "$li_krc" = 0 ] && [[ $li_key =~ ^[0-9a-f]{40}$ ]]
check_input_arm "dLightToll-5 AC4 the record of a run that checked none prints one 40-hex digest" $?
printf 'tB\t1\tabcdef12\tseeded\n' >> "$d/memory/project/spec-token-waivers.txt"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm waiver --no-verify
run_packet_checker SPEC_TOKENS_PACKETS_OF=tOne
[ "$sc_rc" = 0 ] && [[ $sc_out != *STALE* ]]
check_input_arm "dLightToll-5 AC3 a waiver row for a live packet the scope left unchecked is not stale ($sc_rc)" $?
: > "$d/.git/green.tB"
run_packet_checker A=1
[ "$sc_rc" = 1 ] && [[ $sc_out == *'STALE WAIVER `tB`'* ]]
check_input_arm "dLightToll-5 AC3 the same row over a green packet is stale once every packet is checked ($sc_rc)" $?

# TOOL-aPiecewiseGrade-1 AC2-AC7: THE INCREMENTAL MODE, a differential arm. A copy of the checker and of
# the memory-tree kit sits in a fixture's tool root, so the kit step edits only the copy. Three live
# specs across two builds, a CLOSED chain spec a carries design binds, and a packet stub that exits 1.
# Each step applies one change, runs the plain checker and the one with SPEC_TOKENS_CACHE, compares
# stdout, stderr and status, and promotes as a caller does. Every plant must move the plain output, so
# no step passes by comparing two silences. The staged breaks, at the close: a key that leaves out the
# `read` lines, which reds the cited step, and a mode that reuses the previous run's packet answer,
# which reds the packet step.
pd=$base/pgrade; pc=$base/pgcache/c; po=$base/pgout; mkdir -p "$pd" "$base/pgcache" "$po"
git init -q "$pd"; git -C "$pd" symbolic-ref HEAD refs/heads/main
git -C "$pd" config user.email t@t.test; git -C "$pd" config user.name t
# The policy kit too, by the name it has in this install: the armed carries join reads `design.coverage` through it.
pg_pol=$(resolve_kit_dir "$PY" policy policy.py "$HERE") || exit 2
printf '%s\n' "${PFX}check-spec-tokens.py" "${PFX}memory-tree/" "${PFX}${pg_pol##*/}/" .memory-tree.conf >> "$pd/.git/info/exclude"
mkdir -p "$pd/${PFX}" "$pd/memory/project" "$pd/memory/builds/tOne/spec" "$pd/memory/builds/tTwo/spec" \
  "$pd/memory/builds/dAlpha/spec" "$pd/memory/builds/dClosedLoop/build" "$pd/memory/design"
cp "$LINT" "$pd/${PFX}check-spec-tokens.py"; cp -r "$MEMORY_TREE" "$pd/${PFX}memory-tree"
cp -r "${MEMORY_TREE%"$MEMORY_TREE_DIR"}$pg_pol" "$pd/${PFX}${pg_pol##*/}"
printf '[{"name":"real leg"}]\n' > "$pd/${PFX}gate-legs.json"
printf '#!/bin/sh\n' > "$pd/${PFX}gate.sh"
printf 'one\ntwo\nthree\n' > "$pd/${PFX}cited.txt"
# Three ledger rows, one per seeded hit, each stale after its own step: [leg] closed, [path] retired, [bar] cutoff.
printf '# waivers\nghost leg\t1\tabcdef12\tseeded\n%snope2.sh\t1\tabcdef12\tseeded\nrun-gates.sh\t1\tabcdef12\tseeded\n' "$PFX" \
  > "$pd/memory/project/spec-token-waivers.txt"
pg_a=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-1.md; pg_b=memory/builds/tOne/spec/2026-09-02-spec-TOOL-tOne-2.md
pg_s=memory/builds/tTwo/spec/2026-09-03-spec-TOOL-tTwo-1.md; pg_x=memory/builds/dAlpha/spec/2026-09-02-spec-TOOL-dAlpha-1.md
write_grade_spec() {   # $1 path · $2 uid · $3 date · $4 section 4 body · $5 section 6 body · $6 section 7 line
  printf '# %s — a unit\n\n**Status:** OPEN · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n## 4. Design\n\n%s\n\n## 6. Acceptance criteria\n\n%s\n\n## 7. Gates\n\n%s\n' \
    "$2" "$3" "$4" "$5" "$6" > "$pd/$1"
}
write_grade_spec "$pg_a" TOOL-tOne-1 2026-09-02 "See \`${PFX}cited.txt:3\`."$'\n\n### Files touched\n\n'"- \`${PFX}gate.sh\`" "- **AC1** — \`${PFX}gate-legs.json\` exists." '`real leg`.'
write_grade_spec "$pg_b" TOOL-tOne-2 2026-09-02 'Prose.' "- **AC1** — \`${PFX}gate.sh\` exists." '`real leg` · `ghost leg`.'
write_grade_spec "$pg_s" TOOL-tTwo-1 2026-09-03 'Prose.' "- **AC1** — \`${PFX}nope2.sh\` exists."$'\n'"- **AC2** — \`run-gates.sh\` passes." '`real leg`.'
pg_ca='The checker reads `alpha-one` first.'
printf '# a design record\n\n## [clause-ids]\n\nRetired: `cl-dAlpha-0009`\n' > "$pd/memory/design/record.md"
printf '# the view\n\n| Build | Clause | Text | Since |\n|---|---|---|---|\n| dAlpha | `cl-dAlpha-0001` | %s | baseline |\n' "$pg_ca" > "$pd/memory/design/view.md"
printf 'OWNED = ("item",)\n\n\ndef derive():\n    return None, {"item": [{"key": "alpha-node", "rels": [("owner", ["dAlpha"])]}]}\n' > "$pd/memory/design/nodes.py"
printf '# TOOL-dAlpha-1 — a unit\n\n**Status:** CLOSED · rev-1 · 2026-09-02 · node t · Tier-2 · base 0123abcd · streams tooling\n\n**Carries:** cl-dAlpha-0001@%s whole\n**Carries:** node:item.alpha-node\n\n%s\n' \
  "$(derive_carries_pin "$pg_ca")" "$pg_ca" > "$pd/$pg_x"
printf 'import sys\nprint("packet: stub - byte compare red")\nsys.exit(1)\n' > "$pd/memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py"
printf '[[build]]\nslug = "dAlpha"\n' > "$pd/memory/project/chain.toml"
git -C "$pd" add -A >/dev/null; git -C "$pd" commit -qm seed --no-verify
printf 'SPEC_DIRECT_CUTOFF="2026-09-03"\nSPEC_CARRIES_CUTOFF="2026-09-02"\nDESIGN_RECORD="memory/design/record.md"\nDESIGN_BASELINE="%s"\nDESIGN_VIEW="memory/design/view.md"\nDESIGN_NODES="memory/design/nodes.py"\n' \
  "$(git -C "$pd" rev-parse HEAD)" > "$pd/.memory-tree.conf"
run_grade_checker() {   # $1 the output stem · rest: the environment the run adds
  local stem=$1; shift
  (cd "$pd" && env -u SPEC_TOKENS_CACHE -u SPEC_TOKENS_CACHE_NEXT -u SPEC_TOKENS_INPUTS "$@" "$PY" "${PFX}check-spec-tokens.py") >"$po/$stem.out" 2>"$po/$stem.err"; echo $? > "$po/$stem.rc"
}
check_grade_same() { cmp -s "$po/$1.out" "$po/$2.out" && cmp -s "$po/$1.err" "$po/$2.err" && cmp -s "$po/$1.rc" "$po/$2.rc"; }
pg_gen=ok
check_grade_step() {   # $1 step · $2 the commit message, or - for none · $3 the line the step must print
  [ "$2" = - ] || { git -C "$pd" add -A >/dev/null; git -C "$pd" commit -qm "$2" --no-verify; }
  local moved=1 same=0 live nj ni line dotnext=0 nx
  nx=$(mktemp -d "$pc.XXXXXXXX")
  run_grade_checker plain; run_grade_checker inc SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$nx"
  [ -e "$pc.next" ] && dotnext=1
  if [ -e "$po/prev.out" ] && cmp -s "$po/plain.out" "$po/prev.out" && cmp -s "$po/plain.err" "$po/prev.err"; then moved=0; fi
  check_grade_same plain inc && same=1
  rm -rf "$pc"; mv "$nx" "$pc"
  live=$(grep -o '^spec-tokens: [0-9]* live spec' "$po/plain.out" | head -1 | grep -o '[0-9]*')
  nj=$(ls "$pc"/*.json 2>/dev/null | wc -l | tr -d ' '); ni=$(ls "$pc"/*.inputs 2>/dev/null | wc -l | tr -d ' ')
  { [ "$dotnext" = 0 ] && [ -n "$live" ] && [ "$nj" = "$live" ] && [ "$ni" = "$live" ]; } || pg_gen="bad at $1"
  line="step $1 moved $moved same $same rc $(tr -d '\r\n' < "$po/plain.rc")/$(tr -d '\r\n' < "$po/inc.rc") graded $(wc -l < "$pc/graded.list" | tr -d ' ')"
  cp "$po/plain.out" "$po/prev.out"; cp "$po/plain.err" "$po/prev.err"
  [[ $line == "$3"* ]]
  check_input_arm "PG1 $1 prints '$3' (got '$line')" $?
}
check_grade_step seed - "step seed moved 1 same 1 rc 0/0 graded 3"
check_grade_step rerun - "step rerun moved 0 same 1 rc 0/0 graded 0"
sed -i 's/^\*\*Status:\*\* OPEN/**Status:** CLOSED/' "$pd/$pg_b"; check_grade_step closed closed "step closed moved 1 same 1"
sed -i "s|\`${PFX}nope2.sh\` exists|\`${PFX}gate.sh\` exists|" "$pd/$pg_s"; check_grade_step retired retired "step retired moved 1 same 1"
sed -i '/^The checker reads/d' "$pd/$pg_x"; check_grade_step carries carries "step carries moved 1 same 1"
printf '# dAlpha - run state\n\nphase: BUILDING\n' > "$pd/memory/builds/dAlpha/RUN.md"; check_grade_step packet packet "step packet moved 1 same 1"
mkdir -p "$pd/memory/builds/dGamma"; printf '[[build]]\nslug = "dGamma"\n' >> "$pd/memory/project/chain.toml"
printf '# dGamma - run state\n\nphase: BUILDING\n' > "$pd/memory/builds/dGamma/RUN.md"; check_grade_step isfile isfile "step isfile moved 1 same 1"
printf 'one\ntwo\n' > "$pd/${PFX}cited.txt"; check_grade_step cited cited "step cited moved 1 same 1"
printf '\n\ndef read_spec_writes(text, *a, **kw):\n    return None\n' >> "$pd/${PFX}${MEMORY_TREE_DIR##*/}/design_lib.py"; check_grade_step kit - "step kit moved 1 same 1"
sed -i 's/^SPEC_DIRECT_CUTOFF=.*/SPEC_DIRECT_CUTOFF="2026-09-04"/' "$pd/.memory-tree.conf"; check_grade_step cutoff - "step cutoff moved 1 same 1"
# DEPL-dShippedRelease-66 S2: the ended-leg rows ride the context, so a row moved alone re-grades every spec.
sed -i 's|^`real leg`\.|`real leg` · `dead leg`.|' "$pd/$pg_s"
printf 'dead leg\t2026-09-03\tnone\tTOOL-tOne-9\n' > "$pd/memory/project/ended-legs.txt"; check_grade_step endrow endrow "step endrow moved 1 same 1"
printf 'dead leg\t2026-09-02\tnone\tTOOL-tOne-9\n' > "$pd/memory/project/ended-legs.txt"; check_grade_step endmove endmove "step endmove moved 1 same 1"
printf '\nMore prose.\n' >> "$pd/$pg_a"; check_grade_step onespec onespec "step onespec moved 0 same 1"
[ "$(tr -d '\r' < "$pc/graded.list")" = "$pg_a" ]
check_input_arm "PG1 AC4 after one spec's edit the run re-grades that spec alone" $?
# AC5: one entry's .inputs gains a `run` line under the key a checker replaying it would derive; another's
# .json does not parse. Both must read as a miss, so both specs land in graded.list.
pg_ida=$("$PY" -c 'import hashlib, sys; print(hashlib.sha1(sys.argv[1].encode("utf-8")).hexdigest())' "$pg_a" | tr -d '\r')
pg_ids=$("$PY" -c 'import hashlib, sys; print(hashlib.sha1(sys.argv[1].encode("utf-8")).hexdigest())' "$pg_s" | tr -d '\r')
cp -r "$pc" "$base/pgcache/ctx"
(cd "$pd" && SPEC_TOKENS_CACHE="$base/pgcache/ctx" SPEC_TOKENS_CACHE_NEXT="$(mktemp -d "$pc.XXXXXXXX")" "$PY" -c '
import importlib.util, io, contextlib, hashlib, json, os, subprocess, sys
s = importlib.util.spec_from_file_location("cst", sys.argv[3])
cst = importlib.util.module_from_spec(s); s.loader.exec_module(cst)
got, real = [], cst.derive_spec_context
cst.derive_spec_context = lambda ctx: got.append(real(ctx)) or got[-1]
with contextlib.redirect_stdout(io.StringIO()): cst.main([])
lines = [x for x in open(sys.argv[1], encoding="utf-8").read().splitlines() if x]
lines.append(json.dumps({"argv": ["git", "rev-parse", "HEAD"], "cwd": os.getcwd(), "drop": [], "input": "", "kind": "run", "set": {}}, sort_keys=True, separators=(",", ":")))
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("".join(x + "\n" for x in sorted(lines)))
raw = open(sys.argv[1], "rb").read(); h = hashlib.sha1(raw)
files = set(subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split())
for x in map(json.loads, raw.decode("utf-8").splitlines()):
    if x["kind"] == "member": ans = "1" if x["key"] in files else "0"
    elif x["kind"] == "read": ans = hashlib.sha1(open(x["path"], "rb").read()).hexdigest()
    else:
        p = subprocess.run(x["argv"], cwd=x["cwd"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        ans = f"{p.returncode} {hashlib.sha1(p.stdout).hexdigest()}"
    kind = x["kind"]
    h.update(f"{kind}\0{ans}\n".encode("utf-8"))
entry = json.load(open(sys.argv[2], encoding="utf-8"))
entry["key"] = hashlib.sha1(f"{got[0]}\0{h.hexdigest()}".encode("utf-8")).hexdigest()
json.dump(entry, open(sys.argv[2], "w", encoding="utf-8"))' "$pc/$pg_ida.inputs" "$pc/$pg_ida.json" "$pd/${PFX}check-spec-tokens.py") >/dev/null 2>&1
printf '{not json' > "$pc/$pg_ids.json"
pg_nx=$(mktemp -d "$pc.XXXXXXXX")
run_grade_checker forge SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
pg_list=$(tr -d '\r' < "$pg_nx/graded.list")
[[ $'\n'$pg_list$'\n' == *$'\n'$pg_a$'\n'* && $'\n'$pg_list$'\n' == *$'\n'$pg_s$'\n'* ]]
check_input_arm "PG1 AC5 an entry whose .inputs holds a run line, and one whose .json does not parse, are misses" $?
rm -rf "$pc"; mv "$pg_nx" "$pc"
# AC7: the SPEC_TOKENS_INPUTS record is the plain run's bytes, on a cold cache and on a warm one.
rm -rf "$pc"
pg_nx=$(mktemp -d "$pc.XXXXXXXX")
run_grade_checker r1 SPEC_TOKENS_INPUTS="$po/r1.rec"; run_grade_checker r2 SPEC_TOKENS_INPUTS="$po/r2.rec" SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
rm -rf "$pc"; mv "$pg_nx" "$pc"
pg_nx=$(mktemp -d "$pc.XXXXXXXX")
run_grade_checker r3 SPEC_TOKENS_INPUTS="$po/r3.rec"; run_grade_checker r4 SPEC_TOKENS_INPUTS="$po/r4.rec" SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
rm -rf "$pc"; mv "$pg_nx" "$pc"
[ -s "$po/r1.rec" ] && cmp -s "$po/r1.rec" "$po/r2.rec" && cmp -s "$po/r3.rec" "$po/r4.rec"
check_input_arm "PG1 AC7 the input record of a cached run, cold and warm, is the plain run's bytes" $?
# AC6: one more run leaves the directory it reads untouched, and every promotion above held one entry
# pair per live spec with the next generation gone.
pg_before=$(cd "$pc" && find . -type f -exec cksum {} + | sort)
run_grade_checker untouched SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$(mktemp -d "$pc.XXXXXXXX")"
pg_after=$(cd "$pc" && find . -type f -exec cksum {} + | sort)
[ -n "$pg_before" ] && [ "$pg_before" = "$pg_after" ] && [ "$pg_gen" = ok ]
check_input_arm "PG1 AC6 the run never writes the directory it reads, and each generation holds the live specs (generation $pg_gen)" $?

# TOOL-aPiecewiseGrade-4 AC1-AC3: the next generation lands in the directory SPEC_TOKENS_CACHE_NEXT
# names, over the PG1 fixture's warm cache. The staged breaks, at the close: the old rmtree and makedirs
# of the fixed next name, which reds the first two, and the mode run on SPEC_TOKENS_CACHE alone, which
# reds the third.
pg_nx=$(mktemp -d "$pc.XXXXXXXX")
run_grade_checker named SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
pg_nj=$(ls "$pg_nx"/*.json 2>/dev/null | wc -l | tr -d ' ')
[ -f "$pg_nx/graded.list" ] && [ "$pg_nj" -gt 0 ] && [ "$pg_nj" = "$(ls "$pc"/*.json 2>/dev/null | wc -l | tr -d ' ')" ] && [ ! -e "$pc.next" ]
check_input_arm "PG4 AC1 the generation lands in the named directory, every hit copied, and no .next name appears" $?
run_grade_checker gone SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pc.gone"
pg_nx=$(mktemp -d "$pc.XXXXXXXX"); printf 'keep\n' > "$pg_nx/keep.me"
run_grade_checker planted SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
[ ! -e "$pc.gone" ] && [ -f "$pg_nx/keep.me" ] && [ -f "$pg_nx/graded.list" ]
check_input_arm "PG4 AC2 a named directory that does not exist is not created, and a file already in one survives the run" $?
# The fixture's own status joins the snapshot: a mode run with no named directory writes into its cwd.
pg_before=$(git -C "$pd" status --porcelain; ls -a "${pc%/*}"; cd "$pc" && find . -type f -exec cksum {} + | sort)
run_grade_checker alone SPEC_TOKENS_CACHE="$pc"
run_grade_checker selfnamed SPEC_TOKENS_CACHE="$pc" SPEC_TOKENS_CACHE_NEXT="$pc"
pg_after=$(git -C "$pd" status --porcelain; ls -a "${pc%/*}"; cd "$pc" && find . -type f -exec cksum {} + | sort)
[ -n "$pg_before" ] && [ "$pg_before" = "$pg_after" ]
check_input_arm "PG4 AC3 SPEC_TOKENS_CACHE alone, and both variables naming one directory, leave the cache and its parent as they were" $?

# TOOL-aPiecewiseGrade-8 AC1 AC2: the per-spec counter key-set guards, over the PG1 fixture's warm
# cache. A cached entry whose counts lack ao_bad is a miss, regraded with the plain run's bytes; a fresh
# counts set lacking it raises KeyError before the summary. The staged breaks, at the close: S4's two
# lines in read_spec_cache deleted whole, which reds the first, and S3's two lines in main, the second.
cp -r "$pc" "$base/pgcache/drop"
"$PY" -c 'import json, sys
p = sys.argv[1]; e = json.load(open(p, encoding="utf-8")); del e["counts"]["ao_bad"]
json.dump(e, open(p, "w", encoding="utf-8"))' "$base/pgcache/drop/$pg_ida.json"
pg_nx=$(mktemp -d "$pc.XXXXXXXX")
run_grade_checker kdplain
run_grade_checker kdrop SPEC_TOKENS_CACHE="$base/pgcache/drop" SPEC_TOKENS_CACHE_NEXT="$pg_nx"
pg_list=$(tr -d '\r' < "$pg_nx/graded.list")
[[ $'\n'$pg_list$'\n' == *$'\n'$pg_a$'\n'* ]] && check_grade_same kdplain kdrop
check_input_arm "PG8 AC1 a cached entry whose counts lack ao_bad is a miss, and the run prints the plain run's bytes" $?
(cd "$pd" && env -u SPEC_TOKENS_CACHE -u SPEC_TOKENS_CACHE_NEXT -u SPEC_TOKENS_INPUTS "$PY" -c 'import importlib.util, sys
sys.stdout.reconfigure(encoding="utf-8")
s = importlib.util.spec_from_file_location("cst", sys.argv[1])
cst = importlib.util.module_from_spec(s); s.loader.exec_module(cst)
real = cst.scan_live_spec
def drop(*a):
    hits, near, counts = real(*a)
    return hits, near, {k: v for k, v in counts.items() if k != "ao_bad"}
cst.scan_live_spec = drop
sys.exit(cst.main([]))' "${PFX}check-spec-tokens.py") >"$po/fresh.out" 2>"$po/fresh.err"
[ $? = 1 ] && grep -q KeyError "$po/fresh.err" && grep -q ao_bad "$po/fresh.err" && ! grep -q 'live spec(s) ·' "$po/fresh.out"
check_input_arm "PG8 AC2 a fresh counts set lacking ao_bad raises KeyError naming it, with no summary line" $?

# TOOL-dLightToll-1: THE CARRIED TALLY, over a copy of the carries-revs fixture, whose dAlpha-1 carries one
# clause in each of its three revisions. Every answer is compared with `derive_whole_tallies`, which
# counts the revision texts and shares no counting with the stored read, and each plant is made where the
# product's own key puts it: with `parse_item` returning a body unread, the planted count must reach the
# answer, or the arm graded nothing. The staged breaks, at the close, in design_lib.py: the `<` side
# folded as +1, which reds the history arm; `derive_history_state` answering one constant, which reds the
# shallow arm; and HEAD's sha resolved before the first log, which reds the digest arm. In
# history_store.py: `parse_item` returning the body unread, which reds the plants arm.
tl_d=$base/carries-tally; cp -r "$base/carries-revs" "$tl_d"
cat > "$base/tally_probe.py" <<'PROBE'
import json, os, pathlib, subprocess, sys
path, kit = sys.argv[1:3]
sys.path.insert(0, kit)
import design_lib as dl
import history_store as hs


def run_git(*args, at="."):
    return subprocess.run(["git", "-C", at, *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def read_logged(at="."):
    """The answer, and whether the read logged exactly once, over a symmetric difference."""
    spans, real = [], subprocess.run

    def run_recorded(argv, *a, **k):
        if "log" in argv:
            spans.append(argv[argv.index("--") - 1])
        return real(argv, *a, **k)
    subprocess.run = run_recorded
    try:
        return dl.read_carried_tallies(at, [path]), len(spans) == 1 and "..." in spans[0]
    finally:
        subprocess.run = real


def read_whole(at="."):
    return dl.derive_whole_tallies(at, [path])


code, mark = dl.derive_tally_code()
store = hs.resolve_store(".", "carried-clauses", code)
hs.remove_tree(store.root)
head = run_git("rev-parse", "HEAD")
cold = dl.read_carried_tallies(".", [path])
steps = [("cold", cold == read_whole() and cold[path]["n"] == 3 and len(cold[path]["ids"]) == 1)]


def add_step(name):
    got, ranged = read_logged()
    steps.append((name, ranged and got == read_whole()))


add_step("warm")
run_git("reset", "-q", "--hard", "HEAD~1")
add_step("reset")
run_git("reset", "-q", "--hard", head)
text = pathlib.Path(path).read_text(encoding="utf-8")
pathlib.Path(path).write_text(text.replace("**Carries:** cl-", "Once carried: cl-"), encoding="utf-8", newline="\n")
run_git("commit", "-qa", "--amend", "-m", "amended", "--no-verify")
add_step("amended")
print("TALLY history", [n for n, ok in steps if not ok])

run_git("reset", "-q", "--hard", head)
fields = [head, dl.resolve_revision_paths([path])[1], dl.derive_history_state(store.root.parents[2]), mark]
key = store.derive_key(fields)
item, held, whole = store.derive_item_path(key), store.read(fields), read_whole()
lie = held.replace('"n":3', '"n":7')
clause = next(iter(whole[path]["ids"]))


def write_plant(body, name=key, cut=0):
    data = ("%s %s %d\n" % (hs.SCHEMA, name, len(body.encode()))).encode() + body.encode()
    item.write_bytes(data[:len(data) - cut])


wrong = [] if held != lie else ["the plant changes nothing"]
for name, plant in (("stale", (lie, "0" * 64)), ("torn", (lie, key, 1)), ("list", ("[]",)), ("text", ("{not json",)),
                    ("impossible", (json.dumps({path: {"n": 1, "ids": {clause: 2}}}),))):
    write_plant(*plant)
    if dl.read_carried_tallies(".", [path]) != whole:
        wrong.append(name)
write_plant(lie, "0" * 64)
real, hs.parse_item = hs.parse_item, lambda data, _key: data.partition(b"\n")[2].decode()
reached = dl.read_carried_tallies(".", [path])[path]["n"]
hs.parse_item = real
print("TALLY plants", wrong, "reached", reached)

gone = "1" * 40
shared = hs.HistoryStore(store.root, store.leg, store.code, "shared", True)
store.write([gone, *fields[1:]], lie)
store.write_tip(gone)
shared.write_tip(gone)
wrong = [] if dl.read_carried_tallies(".", [path]) == whole else ["unreachable tip"]
wrong += [] if store.read_tip() == shared.read_tip() == head else ["tips not moved"]
run_git("clone", "-q", "--depth", "1", pathlib.Path(".").absolute().as_uri(), "../carries-shallow")
short = dl.read_carried_tallies("../carries-shallow", [path])
run_git("fetch", "-q", "--unshallow", at="../carries-shallow")
wrong += [] if short[path]["n"] == 1 else ["the clone was not shallow"]
wrong += [] if dl.read_carried_tallies("../carries-shallow", [path]) == whole else ["shallow count kept"]
print("TALLY unreachable and shallow", wrong)

pathlib.Path(path).write_text(text + "\n**Edges:** implements=cl-dBeta-0009@0123abcd\n", encoding="utf-8", newline="\n")
run_git("commit", "-qam", "an edge", "--no-verify")


def raise_absent(anchor):
    raise dl.DesignRefusal(f"no playbook kit holds {anchor}")


real, dl.resolve_playbook_file = dl.resolve_playbook_file, raise_absent
short = dl.read_carried_tallies(".", [path])[path]["ids"]
dl.resolve_playbook_file = real
print("TALLY kit", len(short), dl.read_carried_tallies(".", [path]) == read_whole(), len(read_whole()[path]["ids"]),
      sorted(os.path.basename(p) for p in code))
PROBE
tl_path="$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md"
tl_out=$(cd "$tl_d" && "$PY" "$base/tally_probe.py" "$tl_path" "$MEMORY_TREE" 2>&1)
[[ $tl_out == *"TALLY history []"* ]]
check_input_arm "dLightToll-1 a cold, a warm, a reset and an amended tally each equal the whole read, the last three from one ranged log" $?
[[ $tl_out == *"TALLY plants [] reached 7"* ]]
check_input_arm "dLightToll-1 a stale, torn, malformed or impossible item is a miss, and the plant reaches the answer where its header goes unread" $?
[[ $tl_out == *"TALLY unreachable and shallow []"* ]]
check_input_arm "dLightToll-1 a tip the repository lacks, and a shallow clone's count once the history arrives, are each read whole" $?
# The key names every module that decides a binding, and whether the playbook kit resolved (the closing review's M8). RED
# with `mark` left out of the fields `read_carried_tallies` passes, which serves the count made without the kit.
[[ $tl_out == *"TALLY kit 1 True 2 ['backlog.py', 'design_lib.py', 'edge_grammar.py', 'id_grammar.py', 'tag_index.py', 'tree_lib.py']"* ]]
check_input_arm "TOOL-dIndexedDesign-46 a tally stored with no playbook kit is a miss once the kit resolves, and its key names each parser" $?
[[ $tl_out == *"TALLY history []"*"reached 7"*"shallow []"*"TALLY kit 1 True 2 "* ]] || printf '%s\n' "$tl_out" | tail -5
# The dispatch key: the digest of a warm read's input record stays across a commit that moves no spec and
# moves at one that does. The record is taken by the checker's own trace, armed at its load.
tl_rec=$base/tally.rec
(cd "$tl_d" && SPEC_TOKENS_INPUTS="$tl_rec" "$PY" -c 'import importlib.util, sys
s = importlib.util.spec_from_file_location("cst", sys.argv[1])
cst = importlib.util.module_from_spec(s); s.loader.exec_module(cst)
cst.load_design_lib().read_carried_tallies(".", [sys.argv[2]])' "$LINT" "$tl_path") >/dev/null 2>&1
read_tally_key() { (cd "$tl_d" && "$PY" "$LINT" --input-key "$tl_rec" 2>/dev/null | tr -d '\r'); }
tl_one=$(read_tally_key)
git -C "$tl_d" commit -q --allow-empty -m empty --no-verify; tl_two=$(read_tally_key)
printf '\nOne more line.\n' >> "$tl_d/$tl_path"; git -C "$tl_d" commit -qam moved --no-verify; tl_three=$(read_tally_key)
[[ $tl_one =~ ^[0-9a-f]{40}$ ]] && [ "$tl_one" = "$tl_two" ]
check_input_arm "dLightToll-1 a warm read's input record keeps its digest across an empty commit" $?
[[ $tl_three =~ ^[0-9a-f]{40}$ ]] && [ "$tl_three" != "$tl_one" ]
check_input_arm "dLightToll-1 the same record's digest moves at a commit that changes the spec" $?

# TOOL-dIndexedDesign-12 AC1 AC2 AC3 AC5: a spec's typed edge lines, through `design_lib.read_spec_edge_lines`,
# in one process over the kit and one over $nd, the tool root holding it and no playbook kit. RED-first,
# staged at the close: `check_implements_target` admitting every `pinned-id`, or the edges read off
# `text.split("\n")`, which reads the fenced line.
ed_out=$("$PY" -c 'import sys
sys.path.insert(0, sys.argv[1])
import design_lib as d
fence = chr(96) * 3
text = "\n".join(["# TOOL-dFix-3 — x", "", "**Carries:** cl-dFix-0001@1a2b3c4d whole",
    "**Edges:** implements=feature.record-door,cl-dFix-0002@9f8e7d6c", "**Edges:** decides=policy-key.design.overlap",
    "", "## [section.design] Design", "", "**Edges:** implements=TOOL-dFix-2", "", fence,
    "**Edges:** implements=feature.fenced", fence, ""])
edges = d.read_spec_edge_lines(text)
print("AC1", len(edges), " ".join("%d:%s:%s:%s" % (e["line"], e["type"], e["form"], e["section"]) for e in edges))
def read_refusal(body):
    try:
        return "admitted %d" % len(d.read_spec_edge_lines(body, "s.md"))
    except d.DesignRefusal as e:
        return " ".join(str(e).split())
print("AC2 unit", read_refusal("**Edges:** implements=TOOL-dFix-2@1a2b3c4d\n"))
print("AC2 section", read_refusal("**Edges:** implements=section.goal\n"))
print("AC2 malformed", read_refusal("**Edges:** implements\n"))
import edge_grammar
def raise_stub(*_a):
    raise edge_grammar.EdgeRefusal("the stub refused")
edge_grammar.parse_edge_lines = lambda *_a: []
print("AC3 empty", d.read_spec_edge_lines(text))
edge_grammar.parse_edge_lines = raise_stub
print("AC3 raised", read_refusal(text))' "$MEMORY_TREE" 2>&1)
[[ $ed_out == *"AC1 4 4:implements:tag:header 4:implements:pinned-id:header 5:decides:tag:header 9:implements:id:section.design"* ]]
check_input_arm "TOOL-dIndexedDesign-12 AC1 header and section edges read with their forms and sections, a fenced line never" $?
[[ $ed_out == *"AC2 unit "*"s.md:1: implements=TOOL-dFix-2@1a2b3c4d is a target"*"it takes a unit id, a feature tag"* ]]
check_input_arm "TOOL-dIndexedDesign-12 AC2 a pinned unit id is refused naming its line and the three forms" $?
[[ $ed_out == *"AC2 section "*"s.md:1: implements=section.goal is a target"* && $ed_out == *"AC2 malformed "*"s.md:1: "*"the grammar is"* ]]
check_input_arm "TOOL-dIndexedDesign-12 AC2 a section target and a malformed line are each refused naming their line" $?
[[ $ed_out == *"AC3 empty []"* && $ed_out == *"AC3 raised the stub refused"* ]]
check_input_arm "TOOL-dIndexedDesign-12 AC3 the adapter finds no edge its parser did not, and passes a refusal through" $?
ed_bare=$("$PY" -c 'import sys
sys.path.insert(0, sys.argv[1])
import design_lib as d
print("AC5 loads", d.read_spec_edges("", "hands-off"))
for name, call in (("edges", lambda: d.read_spec_edge_lines("")), ("bundle", lambda: d.derive_tag_bundles(["kit.x"], "."))):
    try:
        print("AC5", name, "answered", call())
    except d.DesignRefusal as e:
        print("AC5", name, "refused", e)' "$nd/memory-tree" 2>&1)
[[ $ed_bare == *"AC5 loads []"*"AC5 edges refused no playbook kit"*"AC5 bundle refused no playbook kit"* ]]
check_input_arm "TOOL-dIndexedDesign-12 AC5 with no playbook kit the module loads and both functions refuse naming it" $?

# TOOL-dIndexedDesign-46, the closing review's M9: `--bundle` over a small repository holding the three kits it runs, untracked,
# so its cold tag index is built inside the call: the lines are the resolver's own. RED with `derive_tag_bundles` returning
# no lines, and with its bound cut to one second.
bd=$base/bundle; bd_kits=$bd/kits; mkdir -p "$bd_kits" "$bd/src"; bd_g=gov; bd_said=""; bd_want=""
for bd_k in "playbook gov_tag.py" "policy policy.py"; do
  bd_dir=$(resolve_kit_dir "$PY" "${bd_k% *}" "${bd_k#* }" "$MEMORY_TREE") && cp -r "${MEMORY_TREE%"$MEMORY_TREE_DIR"}$bd_dir" "$bd_kits/${bd_k% *}"
done
bd_tree=$bd_kits/memory-tree; bd_play=$bd_kits/playbook; cp -r "$MEMORY_TREE" "$bd_tree"
printf 'kits/\n' > "$bd/.gitignore"; printf 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n' > "$bd/.memory-tree.conf"
printf '# %s:feature feature.alpha\ndef alpha():\n    return 1\n' "$bd_g" > "$bd/src/alpha.py"
if (cd "$bd" && git init -q --template= -b main . && git add -A && git -c user.name=f -c user.email=f@x commit -q --no-verify -m bundle) >/dev/null 2>&1; then
  bd_said=$(cd "$bd" && "$PY" "$bd_tree/design_lib.py" --bundle feature.alpha 2>&1 | tr -d '\r')
  bd_want=$(cd "$bd" && "$PY" "$bd_play/gov_tag.py" bundle feature.alpha 2>/dev/null | tr -d '\r')
fi
[[ $bd_want == "tags: bundle · feature.alpha · src/alpha.py"* && $bd_said == "$bd_want" ]]
check_input_arm "TOOL-dIndexedDesign-46 --bundle over a cold index prints the lines the playbook kit's own bundle verb prints" $?

# TOOL-dIndexedDesign-16 AC1 AC2 AC5 AC8 AC15: the carries join under each `design.coverage` value, over the chain
# repository the carries arms seed, its stale pin planted. The policy is read at the landed revision, local main
# here, so each value is COMMITTED. RED-first, staged at the close: the join ignoring the key, which reds the
# warn and off arms; `read_clause_bindings` returning the binding lines alone, which reds the edge arms.
d=$base/carries-policy; seed_carries_repo "$d"
A1="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md"; A2="$d/$CSPEC/$CCUT-spec-TOOL-dAlpha-2.md"
cp "$A1" "$base/carries-a1"; cp "$A2" "$base/carries-a2"
write_carries_policy() {   # $1 the policy file's text, committed
  mkdir -p "$d/.governance"; printf '%s\n' "$1" > "$d/.governance/policy.toml"
  git -C "$d" add -A >/dev/null; git -C "$d" commit -qm policy --no-verify
}
sed -i "s/@$HA1 whole/@deadbeef whole/" "$A1"
write_carries_policy ''
arm "TOOL-dIndexedDesign-16 AC2 with design.coverage unset, refuse, a stale pin REDS" 1 "$d" "[carries] \`carries <- stale:cl-dAlpha-0001\`"
printf 'design.coverage = "off"\n' > "$d/.governance/policy.toml"
arm "TOOL-dIndexedDesign-16 AC1 an uncommitted policy edit changes nothing" 1 "$d" "[carries] \`carries <- stale:cl-dAlpha-0001\`"
write_carries_policy 'design.coverage = "warn"'
arm "TOOL-dIndexedDesign-16 AC2 under warn the same pin is no hit, said on the join's line" 0 "$d" "design.coverage warn, no finding is a hit" "[carries] \`"
ARM_ARGS=(--list)
arm "TOOL-dIndexedDesign-16 AC2 ...and --list names it NEAR" 0 "$d" "[carries] $CSPEC/$CCUT-spec-TOOL-dAlpha-1.md :: carries <- stale:cl-dAlpha-0001 — design.coverage warn, not graded"
ARM_ARGS=()
write_carries_policy 'design.coverage = "off"'
arm "TOOL-dIndexedDesign-16 AC2 under off no join is read and its line says so" 0 "$d" "carries join · design.coverage off, so no join was read · 2 chain spec(s)" "[carries]"
write_carries_policy ''
# AC5 — a view row an amendment replaced: its hash is the carried one, and the baseline text's is stale.
cp "$base/carries-a1" "$A1"; cp "$d/memory/design/view.md" "$base/carries-view"
CA1N='The checker reads `alpha-one` last.'; HA1N=$(derive_carries_pin "$CA1N")
sed -i "s/^| dAlpha | \`cl-dAlpha-0001\` | .*/| dAlpha | \`cl-dAlpha-0001\` | $CA1N | deviation \`2026-09-03-build-TOOL-dAlpha-1-deviation-1\` |/" "$d/memory/design/view.md"
arm "TOOL-dIndexedDesign-16 AC5 a pin of the clause's baseline text is stale once a deviation amends it" 1 "$d" "pins cl-dAlpha-0001@$HA1, and the clause's text in the view hashes $HA1N"
sed -i "s/@$HA1 whole/@$HA1N whole/" "$A1"
arm "TOOL-dIndexedDesign-16 AC5 and a pin of the amended text is carried" 0 "$d" "$CLINE" "[carries]"
cp "$base/carries-view" "$d/memory/design/view.md"
# AC8 — a pinned `implements=` edge is a whole carrier: alone, beside its own binding line, and at another hash.
sed "s/^\*\*Carries:\*\* cl-dAlpha-0001@$HA1 whole/**Edges:** implements=cl-dAlpha-0001@$HA1/" "$base/carries-a1" > "$A1"
arm "TOOL-dIndexedDesign-16 AC8 a clause carried by its implements= edge alone is carried whole" 0 "$d" "$CLINE" "[carries]"
sed "s/^\*\*Carries:\*\* cl-dAlpha-0001@$HA1 whole/&\n**Edges:** implements=cl-dAlpha-0001@$HA1/" "$base/carries-a1" > "$A1"
arm "TOOL-dIndexedDesign-16 AC8 beside its binding line at one hash it is one carrier" 0 "$d" "$CLINE" "[carries]"
sed "s/^\*\*Carries:\*\* cl-dAlpha-0001@$HA1 whole/&\n**Edges:** implements=cl-dAlpha-0001@deadbeef/" "$base/carries-a1" > "$A1"
arm "TOOL-dIndexedDesign-16 AC8 at another hash the two pins are ambiguous" 1 "$d" "[carries] \`carries <- ambiguous:cl-dAlpha-0001\`"
sed "s/^\*\*Carries:\*\* cl-dAlpha-0001@$HA1 whole/&\n**Edges:** implements=section.goal/" "$base/carries-a1" > "$A1"
arm "TOOL-dIndexedDesign-16 S4 an edge line the adapter refuses is the spec's malformed finding" 1 "$d" "[carries] \`carries <- malformed:$CSPEC/$CCUT-spec-TOOL-dAlpha-1.md\`"
cp "$base/carries-a1" "$A1"
cp_out=$(cd "$d" && "$PY" -c 'import sys
sys.path.insert(0, sys.argv[1])
import design_lib as d, tree_lib
print("AC15 list", d.read_design_policy("design.reentry", ".") == tree_lib.read_policy_value("design.reentry", ".", many=True) != [])
for name, call in (("AC1 unknown", lambda: d.read_design_policy("design.nope", ".")), ("AC15 one", lambda: tree_lib.read_policy_value("design.reentry", "."))):
    try:
        print(name, "answered", call())
    except ValueError as e:
        print(name, "refused", e)
import importlib.util
s = importlib.util.spec_from_file_location("cst", sys.argv[2]); cst = importlib.util.module_from_spec(s); s.loader.exec_module(cst)
v = cst.derive_carries_coverage(".")
print("S2", v["policy"], {b: e["by_spec"] for b, e in v["builds"].items()})' "$MEMORY_TREE" "$LINT" 2>&1)
[[ $cp_out == *"AC15 list True"* && $cp_out == *"AC15 one refused design.reentry"* ]]
check_input_arm "TOOL-dIndexedDesign-16 AC15 the one list key is answered as a list, and refused as one token" $?
[[ $cp_out == *"AC1 unknown refused design.nope is no design policy key"* ]]
check_input_arm "TOOL-dIndexedDesign-16 AC1 a key outside the seven is refused by name" $?
[[ $cp_out == *"S2 {'design.coverage': 'refuse', 'design.coverage.semantic': 'every-exit'} {'dAlpha': {}, 'dBeta': {}}"* ]]
check_input_arm "TOOL-dIndexedDesign-16 S2 the value holds the policy, and by_spec is empty over a clean set" $?

# TOOL-dIndexedDesign-7 AC5 AC6 AC7: the fields join. The spec beside scratch()'s own opts in by carrying a
# sub-head, SPEC_TAGS_CUTOFF blank, or is owed the three by that key alone. The staged breaks, at the close:
# the `read_spec_edges` test cut from `check_field_interfaces`, which passes the AC5 red; and `owed` held at
# False in `scan_spec_fields`, which passes the AC7 one. These 14 assertions, counted by reading, raised the floor.
FD_SPEC="$SPECDIR/$HCUT-spec-EXMP-tOne-1.md"
FD_ROW=('| Interface | Direction | Spelling | Counterpart |' '|---|---|---|---|' '| the reader | takes | `read_x` | `EXMP-tOne-2` |')
write_fields_spec() {   # $1 dir · $2 the Invariants entry · $3 the Edges entry · $4 the Definitions body · rest: the Interfaces lines
  local d=$1 inv=$2 edge=$3 defs=$4; shift 4
  write_handoff_spec "$d" "$FD_SPEC" EXMP-tOne-1 OPEN '## 3. Non-goals (OUT)' '' '- Nothing else.' '' '### Invariants' '' "$inv" '' \
    '### Edges' '' "$edge" '' '## 4. Design' '' 'The alpha is read once.' '' '### Definitions' '' "$defs" '' '### Interfaces' '' "$@" '' \
    '## 6. Acceptance criteria' '' '- **AC1** — `gate` prints.' '' '## 7. Gates' '' '`real leg`.'
  git -C "$d" add -A >/dev/null
}
d=$base/fields; scratch "$d"
write_fields_spec "$d" none none none "${FD_ROW[@]}"
arm "TOOL-dIndexedDesign-7 AC5 a declared interface with no matching edge REDS, naming the row" 1 "$d" "spec-tokens: fields · $FD_SPEC · Interfaces · the row that takes \`read_x\` with EXMP-tOne-2 has no"
arm "TOOL-dIndexedDesign-7 AC5 and is a hit in the shape --dispatch counts" 1 "$d" "spec-tokens: $FD_SPEC [fields] \`fields <- $FD_SPEC Interfaces:read_x EXMP-tOne-2\`"
write_fields_spec "$d" none '- **hands-off** `EXMP-tOne-2` — it reads `read_x`.' none "${FD_ROW[@]}"
arm "TOOL-dIndexedDesign-7 AC5 the other verb does not answer the row" 1 "$d" "no \`### Edges\` bullet **consumes-from**"
write_fields_spec "$d" none '- **consumes-from** `EXMP-tOne-2` — `read_x`, the reader.' none "${FD_ROW[@]}"
arm "TOOL-dIndexedDesign-7 AC5 with the bullet carrying the spelling the spec passes, graded by its shape alone" 0 "$d" "fields · 1 of 2 live spec(s) · 1 not graded · 1 entr(ies) read · 0 finding(s) · SPEC_TAGS_CUTOFF blank" "[fields]"
write_fields_spec "$d" '- **V1** — the reader stays one. Held by AC9.' none $'- **alpha** — one.\n- **alpha** — two.\n- **betamax** — three.' none
arm "TOOL-dIndexedDesign-7 AC6 an invariant held by an undefined criterion REDS" 1 "$d" "fields · $FD_SPEC · Invariants · V1 is held by AC9, which the Acceptance section does not define"
arm "TOOL-dIndexedDesign-7 AC6 a term defined twice REDS" 1 "$d" "fields · $FD_SPEC · Definitions · \`alpha\` is defined 2 times"
arm "TOOL-dIndexedDesign-7 AC6 a defined term used nowhere else REDS" 1 "$d" "fields · $FD_SPEC · Definitions · \`betamax\` is defined and used nowhere else"
arm "TOOL-dIndexedDesign-7 AC6 and the three are the only findings" 1 "$d" "4 entr(ies) read · 3 finding(s)"
write_fields_spec "$d" 'Prose stands here.' none none '- takes `read_x`'
arm "TOOL-dIndexedDesign-7 S5 a sub-head holding prose alone is a finding, never a skip" 1 "$d" "Invariants · it holds neither an entry nor the single word"
arm "TOOL-dIndexedDesign-7 S5 and a bullet where the table goes is one" 1 "$d" "Interfaces · 1 line(s) or item(s) are not in this field's form, a table"
write_handoff_spec "$d" "$FD_SPEC" EXMP-tOne-1 OPEN '## [section.non-goals] Non-goals (OUT)' '' '### Edges' '' none '' '## [section.design] Design' '' 'It runs.' '' \
  '## [section.acceptance] Acceptance criteria' '' '- **AC1** — `gate` prints.' '' '## [section.gates] Gates' '' '`real leg`.'
git -C "$d" add -A >/dev/null
arm "TOOL-dIndexedDesign-7 AC7 with the key blank a spec carrying no field is counted and not graded" 0 "$d" "fields · 0 of 2 live spec(s) · 2 not graded"
arm "TOOL-dIndexedDesign-7 S5 and the run says it graded nothing" 0 "$d" "fields · 0 live spec(s) · nothing graded"
printf 'SPEC_TAGS_CUTOFF="%s"\n' "$HCUT" > "$d/.memory-tree.conf"
arm "TOOL-dIndexedDesign-7 AC7 at the cutoff the tagged Tier-2 spec REDS, naming the absent field" 1 "$d" "Interfaces · no \`### Interfaces\` sub-head in the [section.design] section"
printf 'SPEC_TAGS_CUTOFF="2026-9-2"\n' > "$d/.memory-tree.conf"
arm "TOOL-dIndexedDesign-7 S6 a key that is no ISO date is REFUSED" 1 "$d" "REFUSING — SPEC_TAGS_CUTOFF 2026-9-2 is not an ISO date"

# TOOL-dIndexedDesign-2 AC1 AC2 AC3 AC6: the design index over two builds, tAlpha and tBravo, their specs beside scratch()'s own,
# which declares nothing. Each policy value is COMMITTED, since `get` reads the landed revision, local main here.
# RED-first, staged at the close: `scan_design_overlaps` returning no hit under refuse, which passes the
# unacknowledged pair; and `read_live_designs` dropping a DEFERRED spec, which empties the AC1 rows.
write_overlap_spec() {   # $1 unit id · $2 status · $3 the Edges body · rest: the declared paths
  local id=$1 st=$2 edges=$3 b; b=${id#TOOL-}; b=${b%-*}; shift 3
  mkdir -p "$d/memory/builds/$b/spec"; printf -- '---\nslug: %s\n---\n\n# %s\n' "$b" "$b" > "$d/memory/builds/$b/README.md"
  { printf '# %s — a unit\n\n**Status:** %s · rev-1 · %s · node t · Tier-2 · base 0123abcd · streams tooling\n\n## 3. Non-goals (OUT)\n\n### Edges\n\n%s\n\n## 4. Design\n\n### Files touched (estimate)\n\n' "$id" "$st" "$HCUT" "$edges"
    printf -- '- `%s`\n' "$@"
    printf '\n## 6. Acceptance criteria\n\n- **AC1** — `gate` prints.\n\n## 7. Gates\n\n`real leg`.\n'; } > "$d/memory/builds/$b/spec/$HCUT-spec-$id.md"
}
read_overlap_rows() { (cd "$d" && "$PY" "$MEMORY_TREE/design_lib.py" --overlaps "$@" 2>&1 | tr -d '\r' | grep -v '^design-lib: overlaps'); }
write_overlap_policy() { mkdir -p "$d/.governance"; printf 'design.overlap = "%s"\n' "$1" > "$d/.governance/policy.toml"; git -C "$d" add -A >/dev/null; git -C "$d" commit -qm "$1" --no-verify; }
d=$base/overlaps; scratch "$d"
OV_A=src/a.sh; OV_P=src/pkg/b.sh; OV_S="memory/builds/tAlpha/spec/$HCUT-spec-TOOL-tAlpha-1.md"
write_overlap_spec TOOL-tAlpha-1 OPEN none "$OV_A" "$OV_P"; write_overlap_spec TOOL-tAlpha-2 DEFERRED none "$OV_A"
write_overlap_spec TOOL-tBravo-1 DEFERRED none "$OV_A"; write_overlap_spec TOOL-tBravo-2 DEFERRED none src/
write_overlap_spec TOOL-tBravo-3 DEFERRED none src/pkg/; write_overlap_spec TOOL-tBravo-4 CLOSED none "$OV_A"
git -C "$d" add -A >/dev/null; git -C "$d" commit -qm pair --no-verify
OV_ROWS="TOOL-tAlpha-1 · TOOL-tBravo-1 · $OV_A · unacknowledged
TOOL-tAlpha-1 · TOOL-tBravo-3 · $OV_P · unacknowledged
TOOL-tAlpha-2 · TOOL-tBravo-1 · $OV_A · unacknowledged"
[ "$(read_overlap_rows)" = "$OV_ROWS" ]
check_input_arm "TOOL-dIndexedDesign-2 AC1 the three cross-build pairs print, a DEFERRED side and a directory's child included, and no other" $?
[ "$(read_overlap_rows "$OV_S")" = "$(printf '%s\n' "$OV_ROWS" | head -2)" ]
check_input_arm "TOOL-dIndexedDesign-2 AC1 a named spec keeps the pairs it is a side of" $?
arm "TOOL-dIndexedDesign-2 AC3 with no policy file, warn, the pair is a line and no hit" 0 "$d" "spec-tokens: overlap · TOOL-tAlpha-1 · 2 unacknowledged pair(s) with tBravo · paths: $OV_A, $OV_P" "[overlap]"
write_overlap_policy refuse
arm "TOOL-dIndexedDesign-2 AC3 under refuse the unacknowledged pair REDS as a hit --dispatch counts" 1 "$d" "spec-tokens: $OV_S [overlap] \`overlap <- $OV_S\`"
arm "TOOL-dIndexedDesign-2 AC3 and it is the one hit" 1 "$d" "spec-tokens: 1 unwaived hit(s), 0 stale row(s)" "spec-tokens: overlap ·"
ARM_ARGS=(--spec "$OV_S")
arm "TOOL-dIndexedDesign-2 S3 a spec writer's --spec run reads the same arm" 1 "$d" "[overlap] \`overlap <- $OV_S\`"
ARM_ARGS=()
write_overlap_spec TOOL-tAlpha-1 OPEN "- **overlaps** \`$OV_A\` — one."$'\n'"- **overlaps** \`$OV_P\` — two." "$OV_A" "$OV_P"
arm "TOOL-dIndexedDesign-2 AC3 with both paths acknowledged the run is green" 0 "$d" "design.overlap refuse · joined to 6 live design(s), 1 with no Files touched · 0 with an unacknowledged pair" "[overlap]"
write_overlap_spec TOOL-tAlpha-1 OPEN none "$OV_A" "$OV_P"; write_overlap_policy index-only
arm "TOOL-dIndexedDesign-2 AC3 under index-only the arm says it reads nothing and names no pair" 0 "$d" "design.overlap index-only, so it reads nothing at spec-write" "unacknowledged"
write_overlap_policy warn
write_overlap_spec TOOL-tAlpha-1 OPEN '- **overlaps** `TOOL-tBravo-1` — one.' "$OV_A" "$OV_P"
[ "$(read_overlap_rows | awk -F' · ' '{ print $4 }' | tr '\n' ' ')" = "acknowledged unacknowledged unacknowledged " ]
check_input_arm "TOOL-dIndexedDesign-2 AC2 an id bullet acknowledges that pair alone" $?
write_overlap_spec TOOL-tAlpha-1 OPEN none "$OV_A" "$OV_P"; write_overlap_spec TOOL-tBravo-1 DEFERRED "- **overlaps** \`$OV_A\` — any." "$OV_A"
[ "$(read_overlap_rows | awk -F' · ' '{ print $4 }' | tr '\n' ' ')" = "acknowledged unacknowledged acknowledged " ]
check_input_arm "TOOL-dIndexedDesign-2 AC2 the other side's path bullet acknowledges every pair on that path and no other" $?
write_overlap_spec TOOL-tBravo-1 DEFERRED none "$OV_A"
ov_one=$(read_overlap_rows --record tAlpha); ov_two=$(read_overlap_rows --record tAlpha)
[[ $ov_one == memory/builds/tAlpha/build/*-build-TOOL-tAlpha-1-overlap-1.md && $ov_two == *-build-TOOL-tAlpha-1-overlap-2.md ]]
check_input_arm "TOOL-dIndexedDesign-2 AC6 two runs write the next sequence each" $?
[ "$(grep '^- TOOL-' "$d/$ov_one")" = "$(printf '%s\n' "$OV_ROWS" | sed 's/^/- /')" ] && cmp -s "$d/$ov_one" <(sed 's/overlap 2/overlap 1/' "$d/$ov_two")
check_input_arm "TOOL-dIndexedDesign-2 AC6 each record holds the three rows" $?
grep -qx '\*\*Serves:\*\* overlap TOOL-tAlpha-1 TOOL-tAlpha-2' "$d/$ov_one" && grep -qx -- '- \*\*Policy:\*\* warn' "$d/$ov_one" && grep -qx -- "- \*\*Read at:\*\* $(git -C "$d" rev-parse HEAD)" "$d/$ov_one"
check_input_arm "TOOL-dIndexedDesign-2 AC6 its Serves line names both units, and it holds the value and the commit read" $?
mkdir -p "$d/memory/builds/tZulu"; printf '# tZulu\n' > "$d/memory/builds/tZulu/README.md"
[[ $(read_overlap_rows --record tZulu) == "design-lib: REFUSING — tZulu holds no spec outside CLOSED and WONTDO"* ]]
check_input_arm "TOOL-dIndexedDesign-2 S6 a build with no live spec is refused" $?
ov_two=$(git -C "$d" status --porcelain -uall)   # TOOL-dIndexedDesign-38 AC8: neither slug names a build, and neither writes
for ov_one in ../x tNope; do
  (cd "$d" && "$PY" "$MEMORY_TREE/design_lib.py" --overlaps --record "$ov_one" >/dev/null 2>&1); ov_rc=$?
  [ "$ov_rc" = 2 ] && [ "$(git -C "$d" status --porcelain -uall)" = "$ov_two" ]
  check_input_arm "TOOL-dIndexedDesign-38 AC8 --record $ov_one exits 2 and writes nothing" $?
done
write_overlap_spec TOOL-tBravo-1 DEFERRED none src/one.sh; write_overlap_spec TOOL-tBravo-3 DEFERRED none src/two.sh
ov_one=$(read_overlap_rows --record tAlpha)
grep -qx -- '- none' "$d/$ov_one" && grep -qx '\*\*Serves:\*\* overlap TOOL-tAlpha-1 TOOL-tAlpha-2' "$d/$ov_one"
check_input_arm "TOOL-dIndexedDesign-2 S6 a build that meets no other records none and serves its live units" $?
printf '[policy-file]\non-invalid = "refuse"\n' > "$d/.governance/policy.toml"; git -C "$d" commit -qam strict --no-verify
write_overlap_policy nonsense
[[ $(read_overlap_rows --record tAlpha) == "design-lib: REFUSING — the policy key design.overlap was not read"* ]]
check_input_arm "TOOL-dIndexedDesign-2 S6 a policy that does not read is a refusal, never a recorded default" $?

# TOOL-dGroundRules-32 S9, TOOL-dGroundRules-40: the build-order render's overlap rule is the
# dispatcher's, and both are graded against the truth. Each OVERLAP_PAIRS row is two paths relative to
# ${PFX} and the answer containment gives: design_lib's check_writes_intersect must print True, and
# lib-unattended.sh's `overlaps` exit 0, exactly on an `intersect` row. The `disjoint` row is the pair
# a raw `startswith` calls overlapping, so staging both rules to a raw compare, in either direction,
# reds the arm naming that row once per rule. A table that parses to no row reds it too.
# TOOL-dGroundRules-44: a `disjoint` row neither of whose paths starts with the other as a string
# is no trap, so a raw compare would pass it by accident; the arm reds naming it before either rule.
# TOOL-dGroundRules-45: the OVERLAP_PAIRS table is the call lines below, one row each at column 0 with
# no trailing comment, so grep '^check_overlap_pair ' lists exactly the rows the arm grades. The
# function runs in this shell, so the count and the disagreements survive it; only the library is
# sourced, in a subshell.
# TOOL-dGroundRules-56: this arm stays the last before total=, so the row function, its call lines and
# the one assertion run alone outside the suite; a new arm goes above this comment, never below it.
UNATTENDED_DIR=$(resolve_kit_dir "$PY" unattended lib-unattended.sh "$HERE") || exit 2
wi_lib="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$UNATTENDED_DIR/lib-unattended.sh"
wi_rows=0; wi_bad=
check_overlap_pair() {        # $1 a · $2 b · $3 intersect|disjoint · a and b relative to ${PFX}
  local py sh wpy=False wsh=1
  wi_rows=$((wi_rows+1))
  if [ "$3" = disjoint ] && [[ "$1" != "$2"* && "$2" != "$1"* ]]; then
    wi_bad+="[row $1 $2 $3: not a string-prefix trap] "; return 0
  fi
  if [ "$3" = intersect ]; then wpy=True wsh=0; fi
  py=$("$PY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); import design_lib as d
print(d.check_writes_intersect([sys.argv[2]], [sys.argv[3]]))' "$MEMORY_TREE" "$PFX$1" "$PFX$2" 2>&1 | tr -d '\r')
  if ( . "$wi_lib" >/dev/null 2>&1; overlaps "$PFX$1" "$PFX$2" ); then sh=0; else sh=1; fi
  [ "$py" = "$wpy" ] || wi_bad+="[row $1 $2 $3: check_writes_intersect $py] "
  [ "$sh" = "$wsh" ] || wi_bad+="[row $1 $2 $3: overlaps exit $sh] "
}
check_overlap_pair pkg/ pkg/x.py intersect
check_overlap_pair pkg pkg-x.py disjoint
if [ "$wi_rows" -ge 1 ] && [ -z "$wi_bad" ]; then
  echo "arm ok    TOOL-dGroundRules-40 check_writes_intersect and overlaps give each OVERLAP_PAIRS row its expected answer"; pass=$((pass+1))
else
  echo "arm FAIL  TOOL-dGroundRules-40 check_writes_intersect and overlaps give each OVERLAP_PAIRS row its expected answer — rows $wi_rows, ${wi_bad:-no row disagreed}"; fail=$((fail+1))
fi

total=$((pass+fail))
if [ "$total" -lt "$FLOOR_ASSERTIONS" ]; then
  echo "check-spec-tokens: $total assertion(s) executed, below the declared floor of $FLOOR_ASSERTIONS —"
  echo "  arms went missing rather than failing, which reports as success without this check."
  exit 1
fi
[ "$fail" = 0 ] && echo "PASS ($total assertions)"
[ "$fail" = 0 ] || { echo "check-spec-tokens: $fail of $total assertion(s) failed"; exit 1; }
