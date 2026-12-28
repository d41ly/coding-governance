#!/usr/bin/env bash
# adopt-process-monitor.test.sh — the adopter's refusals, each staged and observed RED.
#
# gov:kit process-monitor@0.15
#
# Every arm here stages a break into a SCRATCH copy of the conf and asserts the adopter refuses.
# Nothing is asserted about the shipped tree except by the two arms that say so, because a suite
# that only ever runs against a green tree is an assertion about nothing.
#
#   bash <prefix>/process-monitor/adopt-process-monitor.test.sh
#
# Exit 0 = all arms passed · 1 = an arm failed.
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
check_suite_grant "${0##*/}" "the process-monitor adopter selftest leg"
unset CLAUDECODE

KIT_DIR="$(cd "$(dirname "$0")" && pwd)"
ADOPT="$KIT_DIR/adopt-process-monitor.sh"
ROOT="$(unset GIT_DIR GIT_WORK_TREE; cd "$KIT_DIR" && git rev-parse --show-toplevel)"
# The kit's own prefix, DERIVED — a scratch adopter tree is built at it, and spelling it out
# is exactly the literal the install-prefix ban refuses.
KIT_REL="$(unset GIT_DIR GIT_WORK_TREE; cd "$KIT_DIR" && git rev-parse --show-prefix)"; KIT_REL="${KIT_REL%/}"
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# The python the hook is pointed at, RESOLVED by running it. TOOL-aRepatriatedFork-46: the resolver
# is carried INLINE; it was sourced from a probe of the library directory, which ships nowhere.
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
TESTPY=$(resolve_python) || { echo "adopt-process-monitor.test: no usable python"; exit 2; }
# The floor the merge bar's `check-testsuite-counts.sh` reads: a suite that prints no
# executed count against a declared floor could strand a block of its arms past an exit and
# still report success.
FLOOR_ASSERTIONS=42
PASS=0; FAIL=0
WORK="$(mktemp -d)"
REALROOT="$WORK/declared-root-under-test"
mkdir -p "$REALROOT"
trap 'rm -rf "$WORK" 2>/dev/null || true' EXIT

add_pass()  { PASS=$((PASS + 1)); printf '  ok   %s\n' "$1"; }
add_fail()  { FAIL=$((FAIL + 1)); printf '  FAIL %s\n' "$1" >&2; }
check_equal() { if [ "$2" = "$3" ]; then add_pass "$1"; else add_fail "$1 (got '$2', wanted '$3')"; fi; }

# A conf with every key valid. Arms mutate ONE key off this.
build_base_conf() {
  # The roots must be REAL DIRECTORIES: the adopter tests for one, which is the half of the
  # split-root defect no predicate over the string can catch. `$REALROOT` is created per scratch
  # repo below.
  cat <<CONF
PROCMON_ROOTS="$REALROOT"
PROCMON_AGE_CEILING="14400"
PROCMON_SPIN_RATE="0.5"
PROCMON_REAP_MODE="reap-orphans"
PROCMON_THROTTLE_S="300"
PROCMON_BACKEND=""
CONF
}

# Run the adopter against a scratch repo holding $1 as its conf. Echoes the exit code.
# The scratch repo is a real git repo because the adopter derives its own path through git.
run_against() {
  local conf_body="$1" repo="$WORK/r$RANDOM$RANDOM"
  mkdir -p "$repo/${PFX}process-monitor" "$REALROOT"
  git -C "$repo" init -q 2>/dev/null
  cp "$ADOPT" "$repo/${PFX}process-monitor/"
  # THE ENGINE, and only where an arm asks for it. The line above copies the adopter ALONE, so the
  # delegation to the engine's own reader is never reached and an arm over that branch would pass
  # by finding nothing. `$KIT_REL` is derived, so no install prefix is spelled here.
  [ -z "${COPY_ENGINE:-}" ] || cp "$KIT_DIR/scope.py" "$KIT_DIR/census.py" "$KIT_DIR/tether.py" \
    "$KIT_DIR/owner.py" "$KIT_DIR/reap.py" "$KIT_DIR/classify.py" "$repo/$KIT_REL/"
  [ "$conf_body" = "__ABSENT__" ] || printf '%s\n' "$conf_body" > "$repo/.process-monitor.conf"
  # A COMPLETE adoption, because --check now refuses an unwired hook: a fixture that omitted the
  # settings entry would pin the permissive exit the closing review flagged. BOTH events since
  # TOOL-aReplayedCard-2: the count is per event, and a PostToolUse-only file is the half-wired
  # state the adopter must refuse.
  mkdir -p "$repo/.claude"
  printf '%s\n' "${SETTINGS_BODY:-$SETTINGS_BOTH}" > "$repo/.claude/settings.json"
  # The pack table beside it, only where an arm asks for one (TOOL-dWellOiledMachine-10 S18).
  [ -z "${PACKS_BODY:-}" ] || printf '%s\n' "$PACKS_BODY" > "$repo/.claude/hook-packs.json"
  ( cd "$repo" && bash "$KIT_REL/adopt-process-monitor.sh" --check ) >"$WORK/out" 2>&1
  echo $?
}
SETTINGS_BOTH='{"hooks":{"PostToolUse":[{"matcher":"Bash|PowerShell","hooks":[{"type":"command","command":"node procmon-hook.js"}]}],"SessionStart":[{"matcher":"startup|resume|clear","hooks":[{"type":"command","command":"node procmon-hook.js"}]}]}}'
SETTINGS_POST_ONLY='{"hooks":{"PostToolUse":[{"matcher":"Bash|PowerShell","hooks":[{"type":"command","command":"node procmon-hook.js"}]}]}}'

echo "adopt-process-monitor: refusals"

# --- the happy path, so every refusal below is a CONTRAST and not the only thing observed
check_equal "test_valid_conf_is_accepted" "$(run_against "$(build_base_conf)")" 0
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${FAIL:-0}" = 0 ] && echo "PASS (${PASS:-1} assertions)" || echo "FAIL (${PASS:-1} assertions)"; [ "${FAIL:-0}" = 0 ] && exit 0; exit 1; fi

# --- TOOL-aReplayedCard-2: the wiring count is PER EVENT. A file wired on PostToolUse alone — the
# state every tree adopted before the SessionStart fragment existed — is refused naming the event
# and the fragment that wires it, not counted as "2 entries" and passed.
check_equal "test_post_only_wiring_refuses" \
    "$(SETTINGS_BODY="$SETTINGS_POST_ONLY" run_against "$(build_base_conf)")" 1
grep -q "SessionStart (--fragment $KIT_REL/procmon-session.fragment.json)" "$WORK/out" \
  && add_pass "test_post_only_wiring_names_the_missing_event_and_fragment" \
  || add_fail "test_post_only_wiring_names_the_missing_event_and_fragment ($(grep -m1 'NOT WIRED' "$WORK/out"))"
grep -q "hook entries PostToolUse 1, SessionStart 1" "$WORK/out" \
  && add_fail "test_post_only_wiring_does_not_print_ok" || add_pass "test_post_only_wiring_does_not_print_ok"

# --- TOOL-dWellOiledMachine-10 AC19: a settings file holding only dispatcher entries, the hook wired as
# the procmon-report and procmon-session packs of the table beside it, counts each event once. RED
# against the adopter that read the settings file alone, which counted 0 for both.
SETTINGS_DISPATCH='{"hooks":{"PostToolUse":[{"matcher":"*","hooks":[{"type":"command","command":"node dispatch.js PostToolUse","onFailure":"block"}]}],"SessionStart":[{"matcher":"startup|resume|clear","hooks":[{"type":"command","command":"node dispatch.js SessionStart","onFailure":"block"}]}]}}'
PACK_SESSION='{"name":"procmon-session","matcher":"startup|resume|clear","command":"node procmon-hook.js","owner":"process-monitor","class":"record","failure":"open","budget-ms":30000,"key":"none"}'
PACK_REPORT='{"name":"procmon-report","matcher":"Bash|PowerShell","command":"node procmon-hook.js","owner":"process-monitor","class":"record","failure":"open","budget-ms":10000,"key":"none"}'
check_equal "test_pack_wired_hook_is_counted" \
    "$(SETTINGS_BODY="$SETTINGS_DISPATCH" PACKS_BODY="{\"schema\":1,\"events\":{\"SessionStart\":[$PACK_SESSION],\"PostToolUse\":[$PACK_REPORT]}}" run_against "$(build_base_conf)")" 0
grep -q "hook entries PostToolUse 1, SessionStart 1" "$WORK/out" \
  && add_pass "test_pack_wired_hook_counts_one_per_event" \
  || add_fail "test_pack_wired_hook_counts_one_per_event ($(grep -m1 'hook entries\|NOT WIRED' "$WORK/out"))"
# --- TOOL-dWellOiledMachine-71 AC5: the procmon-report row carrying its `fragment` path, last, as settings-merge
# writes it, still counts PostToolUse once. RED against the count of the bare `procmon-hook` stem, which reads 2.
PACK_REPORT_FRAG="${PACK_REPORT%\}},\"fragment\":\"$KIT_REL/procmon-hook.fragment.json\"}"
check_equal "test_pack_row_fragment_path_is_not_counted" \
    "$(SETTINGS_BODY="$SETTINGS_DISPATCH" PACKS_BODY="{\"schema\":1,\"events\":{\"PostToolUse\":[$PACK_REPORT_FRAG],\"SessionStart\":[$PACK_SESSION]}}" run_against "$(build_base_conf)")" 0
grep -q "hook entries PostToolUse 1, SessionStart 1" "$WORK/out" \
  && add_pass "test_pack_row_fragment_path_counts_one" \
  || add_fail "test_pack_row_fragment_path_counts_one ($(grep -m1 'hook entries\|NOT WIRED' "$WORK/out"))"
check_equal "test_pack_row_removed_refuses" \
    "$(SETTINGS_BODY="$SETTINGS_DISPATCH" PACKS_BODY="{\"schema\":1,\"events\":{\"SessionStart\":[$PACK_SESSION]}}" run_against "$(build_base_conf)")" 1
grep -q "PostToolUse (--fragment $KIT_REL/procmon-hook.fragment.json)" "$WORK/out" \
  && add_pass "test_pack_row_removed_names_PostToolUse" \
  || add_fail "test_pack_row_removed_names_PostToolUse ($(grep -m1 'NOT WIRED' "$WORK/out"))"

# --- AC2: a blank roots list is a refusal, not an empty set
check_equal "test_blank_roots_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_ROOTS=.*|PROCMON_ROOTS=""|')")" 1
grep -q "blank roots list is a REFUSAL" "$WORK/out" \
  && add_pass "test_blank_roots_names_the_key" || add_fail "test_blank_roots_names_the_key"

# --- AC8: add_fail declared root may be the system temp directory or an ancestor of it
# Forward-slashed BEFORE it reaches any replacement: TMP/TEMP hold backslashes on Windows and GNU
# sed reads \U, \L and friends in the REPLACEMENT as case-conversion escapes, so this arm silently
# declared a mangled path that was not the temp root and the refusal correctly did not fire. awk
# with a -v binding, because it does add_fail escape processing on the value at all. The adopter
# normalises separators itself, so a forward-slashed value exercises the same rule.
_tmp="$(printf '%s' "${TMPDIR:-${TMP:-${TEMP:-/tmp}}}" | tr '\' '/')"
check_equal "test_temp_root_refuses" \
    "$(run_against "$(build_base_conf | awk -v r="$_tmp" '/^PROCMON_ROOTS=/{print "PROCMON_ROOTS=\"" r "\""; next} {print}')")" 1
grep -q "system temp directory or an ancestor" "$WORK/out" \
  && add_pass "test_temp_root_names_the_reason" || add_fail "test_temp_root_names_the_reason"

# --- containment tested BOTH ways: a root that claims everything
check_equal "test_filesystem_root_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_ROOTS=.*|PROCMON_ROOTS="/"|')")" 1
check_equal "test_short_root_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_ROOTS=.*|PROCMON_ROOTS="/c/x"|')")" 1

# ...and the NARROW declaration is admitted, which is the direction a one-way guard breaks.
# A real, DEEPER directory. `$REALROOT` inside SINGLE quotes reached the conf unexpanded, so
# the adopter refused a literal dollar-sign string and the arm read as a guard defect rather
# than as its own quoting bug.
mkdir -p "$REALROOT/deeper/still"
check_equal "test_narrow_root_is_admitted" \
    "$(run_against "$(build_base_conf | awk -v r="$REALROOT/deeper/still" '/^PROCMON_ROOTS=/{print "PROCMON_ROOTS=\"" r "\""; next} {print}')")" 0

# --- the closed value sets
check_equal "test_mode_outside_the_set_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_REAP_MODE=.*|PROCMON_REAP_MODE="destroy-all"|')")" 1
check_equal "test_unset_mode_refuses" \
    "$(run_against "$(build_base_conf | grep -v PROCMON_REAP_MODE)")" 1
check_equal "test_non_numeric_ceiling_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_AGE_CEILING=.*|PROCMON_AGE_CEILING="4h"|')")" 1
check_equal "test_non_numeric_throttle_refuses" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_THROTTLE_S=.*|PROCMON_THROTTLE_S="5m"|')")" 1

# --- AC3: an absent conf refuses, and --check REPAIRS NOTHING
check_equal "test_absent_conf_refuses" "$(run_against "__ABSENT__")" 1
_repo="$WORK/norepair"; mkdir -p "$_repo/${PFX}process-monitor"; git -C "$_repo" init -q 2>/dev/null
cp "$ADOPT" "$_repo/${PFX}process-monitor/"
( cd "$_repo" && bash "$KIT_REL/adopt-process-monitor.sh" --check ) >/dev/null 2>&1 || true
[ -f "$_repo/.process-monitor.conf" ] \
  && add_fail "test_check_refuses_without_repairing (a conf was created)" \
  || add_pass "test_check_refuses_without_repairing"

# --- AC7: version_from must name a file THIS unit ships, and must resolve
grep -q '^KIT_PROCESS_MONITOR_VERSION=' "$ADOPT" \
  && add_pass "test_version_from_names_a_file_this_unit_ships" \
  || add_fail "test_version_from_names_a_file_this_unit_ships"
[ "$(grep -c '^KIT_PROCESS_MONITOR_VERSION=' "$ADOPT")" = "1" ] \
  && add_pass "test_version_marker_is_unique" || add_fail "test_version_marker_is_unique"

# --- AC6: the README states what the kit does NOT check
if grep -qi '^## What this kit does NOT check' "$KIT_DIR/README.md" 2>/dev/null; then
  add_pass "test_readme_states_what_it_does_not_check"
else
  add_fail "test_readme_states_what_it_does_not_check"
fi

# --- AC8 over the SHIPPED conf, not a fixture: this repo's own declaration must obey the rule
if [ -f "$ROOT/.process-monitor.conf" ]; then
  ( cd "$ROOT" && bash "$KIT_REL/adopt-process-monitor.sh" --check ) >/dev/null 2>&1 \
    && add_pass "test_shipped_conf_is_accepted" || add_fail "test_shipped_conf_is_accepted"
else
  add_fail "test_shipped_conf_is_accepted (add_fail shipped conf — the arm cannot run, and a skip here would be indistinguishable from coverage)"
fi

# ---- TOOL-aReapedSpinner-5: the session seam -------------------------------------------------
# Three DISTINGUISHABLE states, and keeping them apart is the unit's whole job: clean is SILENT,
# flagged is a short list, and a broken monitor is ONE named line. Collapsing the first and third is
# how "nothing to report" becomes indistinguishable from "the probe could not run".
# THE ARMS THAT TAKE A REAL CENSUS RUN A COPY OF THE KIT WITH ITS TWO BUDGETS RAISED (TOOL-aSparedStart-3).
# The hook ends inside the budget of the fragment beside it, so over the shipped one these arms would
# read how busy the machine is. Their subject is what an answer prints; the shipped budget is the
# hung-census arm's, below.
HOOK="$WORK/kit/procmon-hook.js"
cp -r "$KIT_DIR" "$WORK/kit"
sed -i 's/"budget-ms": *[0-9]*/"budget-ms": 90000/' "$WORK/kit/procmon-hook.fragment.json" "$WORK/kit/procmon-session.fragment.json"
# THE CLEAN ARM RUNS AGAINST A FIXTURE ROOT, never the real one (TOOL-dUnstuckLanding, the close's
# bar). Over the real root the census reads the HOST: a Claude Code session running in this repo for
# longer than the shipped 4h ceiling is a live process carrying the repo path, so "clean is silent"
# was red on any node with a long session open, the session running the bar included. The fixture's
# conf scopes the census to an empty directory, so silence there is a property of the code and not
# of what else the machine is running. The census is still the real one beside the real hook.
_cleandir="$WORK/cleanroot"; mkdir -p "$_cleandir"
git -C "$_cleandir" init -q 2>/dev/null
_clean_w=$( cd "$_cleandir" && { pwd -W 2>/dev/null || pwd; } )
# The owner keys are dropped, so the hook's owner half is silent here by its undeclared rule and this
# arm grades the census half's silence alone; the owner half's silence is the census selftest's.
sed -e "s|^PROCMON_ROOTS=.*|PROCMON_ROOTS=\"$_clean_w $_cleandir\"|" -e '/^[[:space:]]*PROCMON_OWNER_/d' \
  "$ROOT/.process-monitor.conf" > "$_cleandir/.process-monitor.conf"
CLEAN_GD=$(git -C "$_cleandir" rev-parse --absolute-git-dir 2>/dev/null)
run_clean_hook() { printf '%s' "$1" | CLAUDE_PROJECT_DIR="$_cleandir" PROCMON_PYTHON="${2:-$TESTPY}" node "$HOOK" 2>&1; }

if [ -f "$HOOK" ] && command -v node >/dev/null 2>&1; then
  rm -f "$CLEAN_GD/procmon-stamp" 2>/dev/null
  _out=$(run_clean_hook '{"hook_event_name":"PostToolUse"}')
  if [ -z "$_out" ]; then add_pass "test_clean_is_silent"; else add_fail "test_clean_is_silent (got: $_out)"; fi

  # The stamp is written AFTER the work: a hook that stamps first throttles itself out of ever
  # running again the moment it crashes, and that silence reads exactly like a clean tree.
  if [ -f "$CLEAN_GD/procmon-stamp" ]; then add_pass "test_stamp_is_written_after_the_run"; else add_fail "test_stamp_is_written_after_the_run"; fi

  # The throttled path must spawn NOTHING. Shimming python to a name that cannot exist proves it:
  # had the early exit run a census, this would report the failure instead of staying silent.
  # It runs from a LINKED-WORKTREE layout of the clean fixture with no git on PATH
  # (TOOL-aMeasuredDrag-5): a hook that still spawned git to find its stamp gets null, skips the
  # throttle, and the shim's failure prints. The layout is hand-written, not `git worktree add`,
  # because a git command here can be steered by an inherited GIT_DIR (as gate-guard.test.sh does).
  _cleanwt="$WORK/cleanwt"; mkdir -p "$_cleanwt" "$CLEAN_GD/worktrees/cleanwt"
  printf 'gitdir: %s/worktrees/cleanwt\n' "$CLEAN_GD" > "$_cleanwt/.git"
  printf '../..\n' > "$CLEAN_GD/worktrees/cleanwt/commondir"
  cp "$_cleandir/.process-monitor.conf" "$_cleanwt/.process-monitor.conf"
  _node=$(command -v node)
  _out=$(printf '%s' '{"hook_event_name":"PostToolUse"}' | CLAUDE_PROJECT_DIR="$_cleanwt" \
    PROCMON_PYTHON=nonesuch-python-shim PATH=/nonexistent "$_node" "$HOOK" 2>&1)
  if [ -z "$_out" ]; then add_pass "test_throttled_path_spawns_nothing"; else add_fail "test_throttled_path_spawns_nothing (got: $_out)"; fi

  # SessionStart ignores the window: a fresh session inherits another session's stamp, and that is
  # precisely how a two-day-old orphan goes unseen.
  # EVERY STAMP ARM RUNS AGAINST THE FIXTURE ROOT (TOOL-aPairedSlots-8). Over the real root these arms
  # cleared and wrote `procmon-stamp` in the repository's REAL common dir, which a live session's own
  # hook stamps too and a second bar running this suite clears: a stamp landing between an arm's
  # clear and its run throttled the hook silent, and a clear landing between a stamp and the second
  # run let the census run. The fixture's git dir is this suite's alone.
  _out=$(run_clean_hook '{"hook_event_name":"SessionStart"}' nonesuch-python-shim)
  case "$_out" in
    *"could NOT run"*) add_pass "test_session_start_ignores_the_throttle" ;;
    *) add_fail "test_session_start_ignores_the_throttle (got: $_out)" ;;
  esac

  # A broken monitor names the failure and STILL exits 0 — a monitoring fault may not block a tool
  # call, and a silent failure is the one outcome this unit exists to prevent.
  rm -f "$CLEAN_GD/procmon-stamp" 2>/dev/null
  _out=$(run_clean_hook '{"hook_event_name":"PostToolUse"}' nonesuch-python-shim); _rc=$?
  case "$_out" in
    *"could NOT run"*) add_pass "test_broken_monitor_names_the_failure" ;;
    *) add_fail "test_broken_monitor_names_the_failure (got: $_out)" ;;
  esac
  if [ "$_rc" = 0 ]; then add_pass "test_broken_monitor_fails_open"; else add_fail "test_broken_monitor_fails_open (rc=$_rc)"; fi
  rm -f "$CLEAN_GD/procmon-stamp" 2>/dev/null

  if grep -q 'procmon-hook.js' "$KIT_DIR/kit.toml"; then
    add_pass "test_hook_destination_is_declared_by_the_unit_that_ships_it"
  else
    add_fail "test_hook_destination_is_declared_by_the_unit_that_ships_it"
  fi

  # TOOL-dEarlyRed-3: one wired entry per fragment the kit tracks, counted by git and never typed, so a
  # fragment the kit adds moves the expectation with it (memory/gotchas/a-suite-types-a-count-the-tree-grows.md).
  _n=$(grep -c 'procmon-hook' "$ROOT/.claude/settings.json" 2>/dev/null || true); _want=$(unset GIT_DIR GIT_WORK_TREE; cd "$ROOT" && git ls-files -- "$KIT_REL/*.fragment.json" | grep -c .)
  if [ "${_want:-0}" -gt 0 ] && [ "$_n" = "$_want" ]; then add_pass "test_wiring_is_idempotent ($_want entries, one per shipped fragment)"; else add_fail "test_wiring_is_idempotent (found ${_n:-0}, wanted ${_want:-0}, one per shipped fragment, above zero)"; fi
else
  add_fail "the session-seam arms could not run (no hook file or no node) — a skip here would be indistinguishable from coverage"
fi

printf '\nadopt-process-monitor: %d passed, %d failed (%d assertions)\n' "$PASS" "$FAIL" "$((PASS + FAIL))"
# ---- the five arms units 5 and 6 name and nothing implemented -------------------------------
# A flagged census, staged by lowering the ceiling in a scratch conf rather than by waiting for a
# real process to age past four hours.
_pmdir="$WORK/flagged"; mkdir -p "$_pmdir/$(dirname "$KIT_REL")"
# The hook resolves reap.py under its OWN root, so this fixture needs the kit, not just a conf.
cp -r "$KIT_DIR" "$_pmdir/$KIT_REL"
git -C "$_pmdir" init -q 2>/dev/null
sed 's|^PROCMON_AGE_CEILING=.*|PROCMON_AGE_CEILING="1"|' "$ROOT/.process-monitor.conf" > "$_pmdir/.process-monitor.conf"
# THE FLAGGED ROW IS PLANTED: a child carrying the shipped conf's first root as a plain argv token,
# older than the 1s ceiling by the time the census reads it. Without one the arm asserted that
# SOMETHING live carried the repo path, which is a claim about how the box was launched: a bar
# started from a Claude session inherits its cwd and spells no path, so this arm read <silence> on
# that node and passed under a pre-push hook, whose argv is absolute. The census self-test plants
# the same witness for the same reason.
_root0=$(sed -n 's/^PROCMON_ROOTS="\{0,1\}\([^" ]*\).*/\1/p' "$ROOT/.process-monitor.conf")
"$TESTPY" -c 'import time; time.sleep(300)' "${_root0%/}/procmon-witness" >/dev/null 2>&1 &
_witness=$!
sleep 2
_out=$(printf '%s' '{"hook_event_name":"SessionStart"}' | CLAUDE_PROJECT_DIR="$_pmdir" node "$HOOK" 2>&1)
kill "$_witness" 2>/dev/null; wait "$_witness" 2>/dev/null
case "$_out" in
  *"past the declared ceiling"*) add_pass "test_hook_reports_a_flagged_row" ;;
  *) add_fail "test_hook_reports_a_flagged_row (got: ${_out:-<silence>})" ;;
esac

# The second run inside the window must be silent AND must not spawn a census. Shimming python to a
# name that cannot exist proves the second half: had it run one, the failure would print.
rm -f "$CLEAN_GD/procmon-stamp" 2>/dev/null
run_clean_hook '{"hook_event_name":"PostToolUse"}' >/dev/null 2>&1
_out=$(run_clean_hook '{"hook_event_name":"PostToolUse"}' nonesuch-python-shim)
if [ -z "$_out" ]; then add_pass "test_throttle_suppresses_the_second_run"; else add_fail "test_throttle_suppresses_the_second_run (got: $_out)"; fi

# A census that never answers must not block the tool call: the hook bounds it and exits 0.
# THE HOOK'S CENSUS BOUND, exercised through the real path. A shim on PROCMON_PYTHON cannot do
# it: node's execFileSync refuses a .cmd without shell:true (CVE-2024-27980), so the shim never
# ran and the arm passed in 0s over a bound it had not touched. What the hook actually bounds is
# the reap.py BESIDE ITSELF (TOOL-aRepatriatedFork-2 S2 derives the census argv from `__dirname`),
# so the fixture supplies one that sleeps and runs a COPY of the hook next to it. Running gov's own
# hook here would census gov's real reap.py, answer in seconds and exercise no bound.
# THE SHIPPED BUDGET IS THIS ARM'S: the shipped fragment sits beside the copy, so the hook must end
# inside what the dispatcher really gives it, say so, and leave the stamp (TOOL-aSparedStart-3).
_slowdir="$WORK/slowroot"; mkdir -p "$_slowdir/$KIT_REL"
git -C "$_slowdir" init -q 2>/dev/null
cp "$ROOT/.process-monitor.conf" "$_slowdir/.process-monitor.conf"
printf 'import time\ntime.sleep(600)\n' > "$_slowdir/$KIT_REL/reap.py"
cp "$KIT_DIR/procmon-hook.js" "$KIT_DIR/procmon-hook.fragment.json" "$_slowdir/$KIT_REL/"
_t0=$(date +%s)
_out=$(printf '%s' '{"hook_event_name":"PostToolUse"}' | CLAUDE_PROJECT_DIR="$_slowdir" timeout 200 node "$_slowdir/$KIT_REL/procmon-hook.js" 2>&1); _rc=$?
_t1=$(date +%s)
_el=$((_t1 - _t0))
# It must have actually WAITED — a sub-5s return means the census never started, and a
# bounding assertion over that certifies nothing. The clock counts whole seconds, so 10 is admitted.
if [ "$_el" -lt 5 ]; then
  add_fail "test_hung_census_does_not_block_the_hook (returned in ${_el}s; the census never ran, so no bound was exercised)"
elif [ "$_rc" = 0 ] && [ "$_el" -le 10 ] && [ -f "$_slowdir/.git/procmon-stamp" ] \
  && [[ $_out == *"could NOT run — the census did not answer within "* ]]; then
  add_pass "test_hung_census_does_not_block_the_hook (bounded at ${_el}s, exit 0)"
else
  add_fail "test_hung_census_does_not_block_the_hook (rc=$_rc after ${_el}s, said: ${_out:-<silence>})"
fi

# The declared hole's DISCHARGE PROBE is the adopter's own --check, and a probe nobody staged a
# failure for is a probe that cannot fail.
check_equal "test_roots_hole_probe_fails_when_blank" \
    "$(run_against "$(build_base_conf | sed 's|^PROCMON_ROOTS=.*|PROCMON_ROOTS=""|')")" 1

# The SHIPPED conf, not a fixture: this repo's own declaration must obey the temp-root rule.
if grep -q '^PROCMON_ROOTS=' "$ROOT/.process-monitor.conf"; then
  ( cd "$ROOT" && bash "$KIT_REL/adopt-process-monitor.sh" --check ) >/dev/null 2>&1 \
    && add_pass "test_shipped_roots_exclude_the_temp_root" \
    || add_fail "test_shipped_roots_exclude_the_temp_root"
else
  add_fail "test_shipped_roots_exclude_the_temp_root (no shipped conf to grade)"
fi

# ---- TOOL-cMendedVintage-8: the delegation branch, actually REACHED ---------------------------
# `govkit update` re-runs this check and rolls a kit back on a red, so an empty live scope must not
# read as a refusal — the verdict would otherwise depend on what happened to be running at the time.
# The engine separates the two cases by exit status and these arms grade that the adopter reads it.
#
# THE DECLARED ROOT IS MADE HERE, one line before the census that grades it, under a name no command
# line on this machine carries. "Nothing runs under it" is therefore a property of the fixture and
# not a claim about how busy the box is — which is the class of claim this unit exists to remove.
_quiet="$WORK/nothing-has-ever-run-under-this"; mkdir -p "$_quiet"
_quiet_conf="$(build_base_conf | awk -v r="$_quiet" '/^PROCMON_ROOTS=/{print "PROCMON_ROOTS=\"" r "\""; next} {print}')"
check_equal "test_empty_live_scope_is_a_skip_not_a_refusal" \
    "$(COPY_ENGINE=1 run_against "$_quiet_conf")" 0
grep -q "went UNEXERCISED, not passed" "$WORK/out" \
  && add_pass "test_skip_names_the_unexercised_arm" \
  || add_fail "test_skip_names_the_unexercised_arm (a skip that reads like a pass is indistinguishable from coverage)"

# ...and the refusal the skip must NOT swallow. Two `PROCMON_ROOTS=` assignments: the shell reader
# takes the last and accepts, the engine refuses outright, and the adopter must still exit 1. A root
# that is merely absent would be caught by the adopter's own rules and never reach the delegation,
# so it would grade a different branch while looking like it graded this one.
check_equal "test_engine_refusal_still_exits_1" \
    "$(COPY_ENGINE=1 run_against "$(printf '%s\nPROCMON_ROOTS="%s"' "$_quiet_conf" "$_quiet")")" 1

# ---- TOOL-aTetheredBrood-7 S4: the owner cleanup's keys, graded by their one reader ----------------
# The block is the template's own lines, so no value is typed here. An install older than the cleanup
# carries none of them and stays green, told where they are; a typed value the reader refuses is red.
_owner_block="$(grep -E '^PROCMON_(OWNER_[A-Z_]+|KEEP)=' "$KIT_DIR/process-monitor.template.conf")"
check_equal "test_conf_without_owner_keys_stays_green" "$(COPY_ENGINE=1 run_against "$_quiet_conf")" 0
grep -q "owner cleanup is UNDECLARED" "$WORK/out" \
  && add_pass "test_conf_without_owner_keys_names_the_template_block" \
  || add_fail "test_conf_without_owner_keys_names_the_template_block (an absent block handed to the reader refuses)"
printf -v _owned_conf '%s\n%s' "$_quiet_conf" "$_owner_block"
check_equal "test_template_owner_block_is_accepted" \
    "$(COPY_ENGINE=1 run_against "$_owned_conf")" 0
grep -q "tether: mode " "$WORK/out" \
  && add_pass "test_template_owner_block_prints_the_readers_mode" \
  || add_fail "test_template_owner_block_prints_the_readers_mode ($(tail -1 "$WORK/out"))"
check_equal "test_owner_mode_outside_the_set_refuses" \
    "$(COPY_ENGINE=1 run_against "$(sed 's|^PROCMON_OWNER_MODE=.*|PROCMON_OWNER_MODE="destroy"|' <<<"$_owned_conf")")" 1
grep -q "outside the closed set" "$WORK/out" \
  && add_pass "test_owner_mode_refusal_prints_the_readers_line" \
  || add_fail "test_owner_mode_refusal_prints_the_readers_line ($(tail -1 "$WORK/out"))"
printf -v _owned_conf '%s\n%s' "$(build_base_conf)" "$_owner_block"
check_equal "test_owner_keys_without_engine_stay_green" \
    "$(run_against "$_owned_conf")" 0
grep -q "NOT CHECKED: the owner cleanup's keys PROCMON_OWNER_MODE" "$WORK/out" \
  && add_pass "test_owner_keys_without_engine_are_named_not_checked" \
  || add_fail "test_owner_keys_without_engine_are_named_not_checked"

n=$((PASS + FAIL))
[ "$n" -ge "$FLOOR_ASSERTIONS" ] \
  || { echo "adopt-process-monitor: executed $n assertions, below the pinned floor $FLOOR_ASSERTIONS"; FAIL=$((FAIL + 1)); }
[ "$FAIL" = 0 ] && echo "PASS ($n assertions)"
[ "$FAIL" -eq 0 ] || exit 1
