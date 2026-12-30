#!/usr/bin/env bash
# Runnable check for <prefix>/check-wiring.sh. Spins throwaway repos and asserts the wired/unwired
# detection, the never-clobber auto-fix, and the always-exit-0 --session mode. Run: bash <prefix>/check-wiring.test.sh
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
check_suite_grant "${0##*/}" "the check-wiring self-test leg"
unset CLAUDECODE
HERE="$(cd "$(dirname "$0")" && pwd)"
# The repository, asked of git: `$HERE/..` is the root only at a one-segment prefix (VERIFYING repair).
REPO="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)" || exit 2   # safe dir to return to before any rm -rf
# THIS SUITE'S OWN DIRECTORY, DERIVED (TOOL-aRepatriatedFork-19 S4, on the canonical block
# TOOL-aRepatriatedFork-18 S2 ships). It was a spelled gov-prefix default that nothing ever set, so at
# any prefix but gov's every fixture below laid its kit files where the checker under test does not
# look. The suite sits beside the checker, so its directory IS the checker's own KIT_REL.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-wiring.test: not inside a git repository"; exit 2; }
KP=${KIT_REL:+$KIT_REL/}   # the prefix as a path head: empty at a root install, never a bare '/'
# ROOTPFX is a ROOT install's prefix, empty by definition: a fixture that models a root install,
# or a key relative to the tool root, is spelled through it rather than bare (TOOL-aRepatriatedFork-28 S2).
ROOTPFX=""
SCRIPT="$HERE/check-wiring.sh"
SMERGE="$HERE/settings-merge.py"
pass=0; fail=0
ck() { if [ "$2" = 1 ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }

# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true. The
# arms that read this tree run ls-files and check-attr, neither of which hashes a file (S5).
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
D=""; OOT=""
# newrepo's repository is BUILT once per run, here, and COPIED per call (TOOL-aSparedSpawn-9 S3), so
# every arm still starts from its own unshared tree at one HEAD, and a failed copy exits like a
# failed init. `--chmod=+x`, not the filesystem bit: on a core.fileMode=false host `git add` stages
# 100644 from an executable file, and the hook-mode arm would then grade every fixture here
# (TOOL-aLevelledCopy-3 S7).
NEWREPO_SEED=$(mktemp -d) || exit 2
trap 'rm -rf "$NEWREPO_SEED"' EXIT
( cd "$NEWREPO_SEED" && git init -q --template= -b main && mkdir .githooks \
  && printf '#!/bin/sh\nexit 0\n' > .githooks/pre-commit && chmod +x .githooks/pre-commit \
  && git add --chmod=+x .githooks/pre-commit && git commit -q -m init \
  && mkdir -p .git/gov/hooks && cp .githooks/pre-commit .git/gov/hooks/ ) || exit 2
# The WIRED config is captured once per run, here, as the bytes git itself writes, and the seed is
# written back byte for byte (TOOL-dQuietDisk-10 S1, S4), so `newrepo wired` wires a copy with a
# builtin and spawns no git. `read -d ''` stops at NUL, which a config never holds, so it takes the
# whole file; its end-of-file status is absorbed, and the last guard refuses a capture that took
# nothing or changed nothing.
IFS= read -r -d '' _nr_plain < "$NEWREPO_SEED/.git/config" || :
# WIRED is the trusted copy (TOOL-dWellOiledMachine-10 S13): `.git/gov/hooks`, the default branch's hooks
# under the common dir, which the seed carries; a relative value resolves from the work tree's top.
git -C "$NEWREPO_SEED" config core.hooksPath .git/gov/hooks || exit 2
IFS= read -r -d '' NEWREPO_WIRED_CONFIG < "$NEWREPO_SEED/.git/config" || :
printf '%s' "$_nr_plain" > "$NEWREPO_SEED/.git/config" || exit 2
[ -n "$NEWREPO_WIRED_CONFIG" ] && [ "$NEWREPO_WIRED_CONFIG" != "$_nr_plain" ] || exit 2
newrepo() {   # [wired] -> cd (in THIS shell) into a fresh repo with a tracked .githooks/pre-commit
  D=$(mktemp -d); cp -a "$NEWREPO_SEED/." "$D/" || exit 2; cd "$D" || exit 2
  [ "${1:-}" != wired ] || printf '%s' "$NEWREPO_WIRED_CONFIG" > .git/config || exit 2
}
write_landing_ref() { # <remote> <printf format of the content> -> the remote's tracking ref of main holding .governance/landing-branch alone
  local t; t=$(printf "$2" | git hash-object -w --stdin) && t=$(printf '100644 blob %s\tlanding-branch\n' "$t" | git mktree) \
    && t=$(printf '040000 tree %s\t.governance\n' "$t" | git mktree) && git update-ref "refs/remotes/$1/main" "$(git commit-tree -m d "$t")"
}
cleanup() { cd "$REPO"; [ -n "$D" ] && rm -rf "$D"; [ -n "$OOT" ] && rm -rf "$OOT"; D=""; OOT=""; }
chk() { bash "$SCRIPT" "$@" 2>/dev/null; }   # run the checker, drop stderr noise
# ...and the variant that KEEPS stderr. The resolver's refusals are written there, so an arm that
# asserts on a refusal MESSAGE through `chk` would be asserting on text it discarded — a fixture
# that cannot see what it grades. TOOL-dRetiredFork-8.
chke() { bash "$SCRIPT" "$@" 2>&1; }

# ONE PYTHON, resolved by the resolver carried INLINE (TOOL-aRepatriatedFork-19 S4). This sourced
# the resolver library beside the suite, which exists only in gov: that library is gov-internal and
# ships to no adopter, so at an adopter the suite fell back to a bare launcher NAME. The block is
# byte-identical to the canonical copy its marker line names, gated by the parity table in the
# resolve-python self-test.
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
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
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
_rkd_py=$(resolve_python) || { echo "check-wiring.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
# THE HEALTH LOG is the journal's `health` producer (TOOL-dWellOiledMachine-34 S8), so its lines are read
# through the runtime kit's read verb over the clone at the working directory, never at the old home or
# by TAB position (§8 F6). `measure_health_lines [args]` counts the matching lines, no log at all being 0.
RT_DIR=$(resolve_kit_dir "$_rkd_py" runtime journal.py "$HERE") || exit 2
RT_JOURNAL="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$RT_DIR/journal.py"
read_health_lines() { "$_rkd_py" "$RT_JOURNAL" read --producer health "$@" 2>/dev/null | tr -d '\r'; }
measure_health_lines() { read_health_lines "$@" | grep -c ''; }
read_health_detail() { awk -F'\t' '{ for (i = 1; i <= NF; i++) if (index($i, "detail=") == 1) print substr($i, 8) }'; }
HOOKS_DIR=$(resolve_kit_dir "$_rkd_py" hooks scratch-guard.js "$HERE") || exit 2
HOOKS="${HOOKS_DIR##*/}"
# TOOL-dBoundRoles-25: the spawn guard is the roles kit's, graded from its shipped fragment, which each arm
# seeds beside a stub pack exactly as the kit ships it, so no arm spells a second copy of the contract.
ROLES_DIR=$(resolve_kit_dir "$_rkd_py" roles spawn-guard.fragment.json "$HERE") || exit 2
ROLES="${ROLES_DIR##*/}"
SPAWN_FRAG="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$ROLES_DIR/spawn-guard.fragment.json"
# TOOL-dWellOiledMachine-10 S3: settings-merge.py renders every pack behind the runtime kit's dispatcher and
# refuses with no runtime kit, so each fixture copying it seeds the dispatcher beside it, and nothing else.
RUNTIME_DIR=$(resolve_kit_dir "$_rkd_py" runtime dispatch.js "$HERE") || exit 2
RT_KIT="${RUNTIME_DIR##*/}"
seed_runtime_kit() { # $1 = the directory holding the fixture's settings-merge.py -> the dispatcher in its runtime kit
  mkdir -p "$1/$RT_KIT" && cp "$REPO/$RUNTIME_DIR/dispatch.js" "$1/$RT_KIT/"
}
seed_spawn_guard() { # <kit dir> -> the roles kit's shipped fragment there, beside a stub pack
  mkdir -p "$1" && cp "$SPAWN_FRAG" "$1/" && printf '// stub\n' > "$1/spawn-guard.js"
}
MT_KIT_DIR=$(resolve_kit_dir "$_rkd_py" memory-tree merge-rows.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
# PLAY-dOrderedCharter-17 S10: the recall kit is a declared slot. Where it does not resolve, the recall
# arms skip with the slot line below, where this suite used to exit 2.
MEMORY_RECALL_DIR=$(resolve_kit_dir "$_rkd_py" memory-recall query.py "$HERE" 2>/dev/null) || MEMORY_RECALL_DIR=""
MEMORY_RECALL="${MEMORY_RECALL_DIR##*/}"
LIB_DIR=$(resolve_kit_dir "$_rkd_py" lib pyrun.sh "$HERE") || exit 2
LIB="${LIB_DIR##*/}"
ROOT_ABS="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)" || exit 2
py=$(resolve_python "${PYBIN:-}") || { echo "check-wiring.test: no usable python"; exit 2; }

# A kit file in THIS repo, resolved across both install layouts the way every arm resolves them:
# beside this suite (`<prefix>/<rel>` here, `scripts/<rel>` at an adopter that installs the kits there),
# or at the root in a copy-installed adopter. The prefix is this file's own directory, DERIVED
# (TOOL-aRepatriatedFork-8 S6); it used to be the literal `<prefix>/`, which adopter nc patched with a
# third rung for `scripts/`.
src_of() { for c in "$HERE/$1" "$REPO/$1"; do [ -e "$c" ] && { echo "$c"; return; }; done; }

# THE MEMORY-TREE KIT'S OWN MODULES, laid WHOLE into $1 and DERIVED from the directory the shipped
# driver sits in rather than typed. `merge-rows.py` loads siblings at run time: `backlog.py` for the
# view/shard refusal that opens EVERY merge, and `tree_lib.py` for its conf read. A fixture carrying a
# typed subset holds a driver that cannot start, so every arm that RUNS it reads UNWIRED for the
# fixture's reasons. That is how AC10, AC12 and U19 AC1 went red when TOOL-dDerivedDocket-10 gave the
# driver its view predicate: the lists here predated `backlog.py`. A glob of the kit is what a
# copy-install lays, so a sibling the driver gains later reaches these fixtures with no edit here.
seed_driver_kit() {  # $1 = destination directory -> every python module of the memory-tree kit
  local drv
  drv=$(src_of "${ROOTPFX}${MT_KIT}/merge-rows.py")  # src_of keys under the tool root; the kit dir is the driver's own
  [ -n "$drv" ] || { ck "seed_driver_kit: the memory-tree kit is not installed in $REPO (the driver cannot run without it)" 0; return 1; }
  cp "${drv%/*}/"*.py "$1/"
}

# Lay a COMPLETE, RUNNABLE merge-driver install into the cwd under prefix $1 ("<prefix>/" here, "" for
# the copy-installed adopter layout). Complete is the point: the driver sources a resolver through
# its shim, imports its anchor grammar (`id_grammar.py`) and its view layer from its own kit
# (`seed_driver_kit`), and walks up for `.memory-tree.conf`. A fixture missing any of those
# holds a driver that CANNOT START — which is exactly the state the arm under test has to report, so
# it must be reachable on purpose and never by accident.
install_driver() {
  local p="$1" rel src
  mkdir -p "${p}memory-tree" "${p}lib" "${p}memory-recall" memory/backlog
  # A CONTINUED LINE CANNOT CARRY A COMMENT — the backslash would escape the space before it,
  # not the newline — so the list is two assignments, each of which can be marked.
  _rels="${ROOTPFX}${MT_KIT}/merge-rows.py ${ROOTPFX}${MT_KIT}/merge-rows.sh ${ROOTPFX}${LIB}/pyrun.sh ${ROOTPFX}${LIB}/resolve-python.sh ${ROOTPFX}${LIB}/refuse-wrong-shell.sh"
  for rel in $_rels; do
    src=$(src_of "$rel")
    # A NAMED cause instead of `cp: cannot stat ''`. Every file in this list is a runtime dependency
    # of the driver — the shim and its resolver — so a repo carrying `merge-rows.py` without one
    # of them carries a driver that cannot
    # start. That is a defect in the repo, not a gap in the fixture, and it reds rather than skips.
    [ -n "$src" ] || { ck "install_driver: $rel is not installed in $REPO (the driver cannot run without it)" 0; return 1; }
    cp "$src" "${p}${rel}"
  done
  seed_driver_kit "${p}${ROOTPFX}${MT_KIT}" || return 1
  printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n' > .memory-tree.conf
  # A REAL ANCHORED ROW, not an empty index. The merge arm harvests the family prefix each row LEADS
  # with and requires the conf to declare it — over an index with no rows that harvest is empty and
  # state 5d below would pass by finding nothing, which is the vacuity this repo's pop_guard idiom
  # exists to refuse. State 5d IS the liveness proof: it only reds if this row is here and harvested.
  printf '# tooling backlog\n\n- TOOL-001 | a landed row, so the family harvest has a population\n' > memory/backlog/TOOL.md
  printf 'memory/backlog/*.md merge=rows\n' > .gitattributes
  git add -A; git commit -q -m driver
}

# AC1 — unset core.hooksPath -> UNWIRED + exit 1
newrepo
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && [[ $out == *'UNWIRED  hooks'* ]]; } && ck "AC1 unset -> UNWIRED, exit 1" 1 || ck "AC1 unset -> UNWIRED, exit 1" 0
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
# AC2 — --fix sets it, re-check exits 0
chk --fix >/dev/null; got=$(git config core.hooksPath); chk --check >/dev/null; rc=$?
{ [ "$got" = "$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks" ] && [ "$rc" = 0 ]; } && ck "AC2 --fix wires, re-check exit 0" 1 || ck "AC2 --fix wires, re-check exit 0" 0
cleanup

# AC3 — valid out-of-tree hooksPath -> WIRED, --fix never clobbers
newrepo
OOT=$(mktemp -d); printf '#!/bin/sh\nexit 0\n' > "$OOT/pre-commit"; chmod +x "$OOT/pre-commit"
git config core.hooksPath "$OOT"
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && [[ $out == *'ok       hooks'* ]]; } && ck "AC3 out-of-tree -> WIRED" 1 || ck "AC3 out-of-tree -> WIRED" 0
# never-clobber: git may re-spell the path (MSYS /tmp -> C:/Temp), so compare git's OWN value
# before vs after --fix, and assert it was NOT reset to the .githooks fix target.
before=$(git config core.hooksPath); chk --fix >/dev/null; after=$(git config core.hooksPath)
{ [ "$after" = "$before" ] && [ "$after" != ".githooks" ]; } && ck "AC3 --fix never clobbers a set value" 1 || ck "AC3 --fix never clobbers a set value" 0
cleanup

# AC4 — TOOL-dWellOiledMachine-10 AC13: ./.githooks resolves into the checkout, so a branch's own hooks
# would run: UNWIRED naming the checkout, exit 1, and --fix moves it to the trusted copy.
newrepo; git config core.hooksPath ./.githooks
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s\n' "$out" | grep '^UNWIRED  hooks' | grep -qF "resolves into the checkout $(git rev-parse --show-toplevel)"; } \
  && ck "AC4 ./.githooks -> UNWIRED, into the checkout" 1 || ck "AC4 ./.githooks -> UNWIRED, into the checkout" 0
chk --fix >/dev/null; got=$(git config core.hooksPath)
ck "AC4 ...and --fix moves it to the trusted copy" \
   "$([ "$got" = "$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks" ] && echo 1 || echo 0)"
cleanup

# AC5a — all wired -> exit 0
# TOOL-dQuietDisk-26 AC1 — the same run, traced: the checker lists the index once, reads its
# attributes once and the hooks' HEAD entries once, so a tree tracking one hook spends one
# `ls-files`, one `ls-tree` and one `check-attr` per `--check`. A trace that was never written
# counts none of the three, so it fails rather than passes.
newrepo wired; _qd_tr=$(mktemp -d)
GIT_TRACE2_EVENT="$_qd_tr" chk --check >/dev/null; [ "$?" = 0 ] && ck "AC5 all wired -> exit 0" 1 || ck "AC5 all wired -> exit 0" 0
_qd_n=$(cat "$_qd_tr"/* 2>/dev/null | grep '"event":"cmd_name"' \
        | grep -oE '"name":"(ls-files|ls-tree|check-attr)"' | sort | tr -d '\n')
ck "QD26 AC1 a wired tree spends one ls-files, one ls-tree and one check-attr per --check [$_qd_n]" \
   "$([ "$_qd_n" = '"name":"check-attr""name":"ls-files""name":"ls-tree"' ] && echo 1 || echo 0)"
rm -rf "$_qd_tr"
cleanup
# AC5b — non-git dir -> exit 0
D=$(mktemp -d); cd "$D" || exit 2; chk --check >/dev/null; [ "$?" = 0 ] && ck "AC5 non-git -> exit 0" 1 || ck "AC5 non-git -> exit 0" 0
cleanup
# AC5c — repo without .githooks -> skip, exit 0
D=$(mktemp -d); cd "$D" || exit 2; git init -q --template= -b main; git commit -q --allow-empty -m init
chk --check >/dev/null; [ "$?" = 0 ] && ck "AC5 no .githooks -> skip, exit 0" 1 || ck "AC5 no .githooks -> skip, exit 0" 0
cleanup

# AC6 — --session auto-wires unset AND exits 0
newrepo
chk --session >/dev/null; rc=$?; got=$(git config core.hooksPath)
{ [ "$rc" = 0 ] && [ "$got" = "$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks" ]; } && ck "AC6 --session wires + exit 0" 1 || ck "AC6 --session wires + exit 0" 0
# TOOL-aGraftedHelix-8 AC4 — the auto-wire is a self-heal, so it appends ONE I3 line to the health log
# under the common dir, and only on the branch that ran `git config`: a second SessionStart over the
# wired tree prints `ok` and appends nothing, or the card would count a heal on every session start.
# WHAT THIS DOES NOT CHECK: the line's stamp or fold, which the resolver suite's §2c owns.
ck "U8 AC4 --session's hooks auto-wire appends one check-wiring hookspath-set line" \
   "$([ "$(read_health_lines --key source=check-wiring --class hookspath-set | read_health_detail | grep -c 'mode session$')" = 1 ] && [ "$(measure_health_lines)" = 1 ] && echo 1 || echo 0)"
nb=$(measure_health_lines); out=$(chk --session)
ck "U8 AC4 ...and a second --session over the wired tree prints ok and appends none" \
   "$(grep -q '^ok       hooks' <<<"$out" && [ "$(measure_health_lines)" = "$nb" ] && echo 1 || echo 0)"
cleanup

# AC7 — the spawn guard adopted but unwired -> --check UNWIRED (exit 1); --session still exits 0
# (TOOL-dBoundRoles-25 AC10: the pack's fragment is graded, and an unwired pack is UNWIRED naming it).
if [ -f "$SMERGE" ]; then
  # The kit directory is made before the merger is copied into it, as the AC13 block makes its own
  # (TOOL-dMendedShelf-3 S1): at a prefixed install the copy otherwise lands in no directory.
  newrepo; mkdir -p .claude/hooks "./${KIT_REL:-.}"; cp "$SMERGE" ${KP}settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"
  # The stub goes where the FRAGMENT declares the hook, beside it in the roles kit.
  seed_spawn_guard "${KP}${ROLES}"
  git config core.hooksPath .git/gov/hooks     # isolate: hooks wired, so only the pack can be unwired
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  spawn'* ]] && [[ $out == *'spawn-guard.js'* ]]; } && ck "AC7 the spawn guard unwired -> UNWIRED naming the pack, exit 1" 1 || ck "AC7 the spawn guard unwired -> UNWIRED naming the pack, exit 1" 0
  chk --session >/dev/null; [ "$?" = 0 ] && ck "AC6 --session exit 0 despite the spawn guard unwired" 1 || ck "AC6 --session exit 0 despite the spawn guard unwired" 0

  # AC7b — THE STALE MATCHER. `.claude/settings.json` carries the hook under `Workflow` alone: the
  # state where a direct `Agent` spawn meets no rule at all, and the state every repo was in before
  # the widening. The retired predicate grepped the whole file for the hook's file name, so it reported
  # `ok` here — it could not tell a correctly-widened wiring from a stale one and never could have.
  # This arm fails against that predicate, which is what makes it a test rather than a restatement.
  cat > .claude/settings.json <<'JSON'
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Workflow",
        "hooks": [
          {
            "type": "command",
            "command": "node \"${CLAUDE_PROJECT_DIR}/{KP}{ROLES}/spawn-guard.js\""
          }
        ]
      }
    ]
  }
}
JSON
  sed -i "s#{KP}#${KP}#; s#{ROLES}#${ROLES}#" .claude/settings.json   # the quoted heredoc cannot expand either
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  spawn'* ]] \
      && printf '%s' "$out" | grep -q "wired under matcher 'Workflow'"; } \
    && ck "AC7b a stale Workflow-only matcher -> UNWIRED naming the value found" 1 \
    || ck "AC7b a stale Workflow-only matcher -> UNWIRED naming the value found" 0
  # ...and the widened value is the one that reads ok. Without this half the arm is satisfied by a
  # checker that denies every matcher there is. Written directly rather than merged: settings-merge
  # ADDS the widened group beside a stale one instead of migrating it, so a merge here would test
  # the two-group state, which is a different fact.
  sed -i 's/"matcher": "Workflow"/"matcher": "Workflow|Agent"/' .claude/settings.json
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'ok       spawn'* ]]; } \
    && ck "AC7b the widened matcher -> ok, exit 0" 1 || ck "AC7b the widened matcher -> ok, exit 0" 0
  # AC7d — THE --only BYPASS, and the arm that should have landed with the guard. `--only=<rule>`
  # narrowed the retired hook to one rule, and the pack refuses every call carrying it, so a wired `--only=join` turns the
  # rules off with no diff and a hook that still looks wired. The guard's FIRST spelling bounded
  # every character class with [^"]*, which cannot cross the escaped quote this settings.json
  # actually ships, so it matched nothing and printed `ok` over a live bypass — a check that could
  # not fail, guarding a bypass the same build introduced. This arm fails against that spelling.
  sed -i 's|spawn-guard\.js\\"|spawn-guard.js\\" --only=join|' .claude/settings.json
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  spawn'* ]] \
      && printf '%s' "$out" | grep -q -- '--only'; } \
    && ck "AC7d a wired command carrying --only -> UNWIRED" 1 \
    || ck "AC7d a wired command carrying --only -> UNWIRED" 0
  # ...and it goes back to ok when the flag leaves. Without this half the arm is satisfied by a
  # checker that denies every wired command there is.
  sed -i 's| --only=join||' .claude/settings.json
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'ok       spawn'* ]]; } \
    && ck "AC7d the flag removed -> ok, exit 0" 1 || ck "AC7d the flag removed -> ok, exit 0" 0
  # BP12 AC7 — AN INHERITED VIEW IS NOT A SETTINGS READ (TOOL-aBriskPreflight-12 S5). The view is
  # captured from matchers_of's OWN flatten over this correctly wired file, lifted alone as
  # settings-merge.py's arm 17 lifts it, so state (a) injects exactly what a real read would build.
  # The view reads the pack table through `resolve_pack_table` (TOOL-dWellOiledMachine-993), so that
  # function is lifted beside it, with ROOT at the fixture (TOOL-dMendedShelf-3 S2).
  _bpv=$(cd "$D" && bash -c 'settings_json() { printf "%s\n" "$PWD/.claude/settings.json"; }; ROOT=$PWD
    eval "$(awk "/^(matchers_of|resolve_pack_table)\\(\\) \\{/{on=1} on{print} on && /^}/{on=0}" "$1")"; matchers_of; printf "%s" "$_SJ_VIEW"' _ "$SCRIPT")
  [ -n "$_bpv" ] || ck "BP12 AC7 fixture: matchers_of's flatten built no view to inject" 0
  # (a) the injected view over a STALE Workflow-only file: the checker must read the file, not the
  # inheritance. Not over a missing file (spec rev-3): the arm re-reads the file for the shipped path,
  # so a missing one reds there whether or not the view was inherited, and grades nothing.
  sed -i 's/"matcher": "Workflow|Agent"/"matcher": "Workflow"/' .claude/settings.json
  out=$(_SJ_RC=0 _SJ_VIEW=$_bpv chk --check); rc=$?
  { [ "$rc" = 1 ] && ! [[ $out == *'ok       spawn'* ]] \
      && printf '%s' "$out" | grep -q "wired under matcher 'Workflow'"; } \
    && ck "BP12 AC7 an inherited _SJ_RC=0 view over a stale settings file -> UNWIRED spawn, exit 1" 1 \
    || ck "BP12 AC7 an inherited _SJ_RC=0 view over a stale settings file -> UNWIRED spawn, exit 1 [rc=$rc]" 0
  # (b) an inherited EMPTY view over the correct file: the file's own wiring must still read ok.
  sed -i 's/"matcher": "Workflow"/"matcher": "Workflow|Agent"/' .claude/settings.json
  out=$(_SJ_RC=0 _SJ_VIEW= chk --check); rc=$?
  [[ $out == *'ok       spawn'* ]] \
    && ck "BP12 AC7 an inherited empty view over a correct settings file -> ok spawn" 1 \
    || ck "BP12 AC7 an inherited empty view over a correct settings file -> ok spawn [rc=$rc]" 0
  cleanup
else
  echo "skip spawn guard cases — settings-merge.py not found next to script"
fi

# AC13 — the scratch-guard arm, FOUR states in one repo. Written like the recall arm rather than the
# retired hook's one because this arm reads marker/matcher/hook_path from the shipped fragment, so a
# fixture that hardcodes them would be testing a second spelling of the contract instead of the one
# the kit declares. Unlike recall the guard is NOT an opt-in, so a present-but-unwired hook is a real
# UNWIRED and an absent hook file is "kit not adopted here".
SGFRAG="$ROOT_ABS/$HOOKS_DIR/scratch-guard.fragment.json"
if [ -f "$SGFRAG" ] && [ -f "$SMERGE" ]; then
  newrepo; mkdir -p $KIT_REL/${HOOKS} $KIT_REL/${MEMORY_RECALL} .claude/hooks
  cp "$SMERGE" ${KP}settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"
  cp "$SGFRAG" $KIT_REL/${HOOKS}/scratch-guard.fragment.json
  git config core.hooksPath .git/gov/hooks    # isolate: hooks wired, so only scratch-guard can move the exit

  # 13a — fragment shipped, hook not installed, nothing in settings: NOT adopted, must not gate.
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'skip     scratch'* ]]; } \
    && ck "AC13a fragment present, hook absent -> skip, exit 0" 1 \
    || ck "AC13a fragment present, hook absent -> skip, exit 0" 0

  # 13b — hook installed but nothing in settings.json: the dormant-guard state, and the whole reason
  # this arm exists. A guard that is silent because it is unwired looks exactly like one that passed.
  # The stub goes where the FRAGMENT declares the hook, not at `.claude/hooks/`.
  # TOOL-dRetiredFork-14 moved the shipped copy under the kit directory, so a fixture that
  # keeps installing into `.claude/hooks/` is testing a layout the kit no longer produces --
  # the arm then reports "not adopted" and the state it exists to catch goes ungraded.
  printf '// stub\n' > $KIT_REL/${HOOKS}/scratch-guard.js
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  scratch'* ]]; } \
    && ck "AC13b hook present, unwired -> UNWIRED, exit 1" 1 \
    || ck "AC13b hook present, unwired -> UNWIRED, exit 1" 0
  chk --session >/dev/null; [ "$?" = 0 ] \
    && ck "AC13b --session exits 0 despite scratch-guard unwired" 1 \
    || ck "AC13b --session exits 0 despite scratch-guard unwired" 0

  # 13c — THE STALE MATCHER. Wired under `Bash` alone: the state where the same write through the
  # PowerShell surface meets no rule at all. A file-wide grep for the marker reports ok here, which
  # is why the arm reads the matcher and why this fixture is written directly rather than merged —
  # settings-merge ADDS a group beside a stale one instead of migrating it.
  cat > .claude/settings.json <<'JSON'
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "node \"${CLAUDE_PROJECT_DIR}/{KP}{HOOKS}/scratch-guard.js\""
          }
        ]
      }
    ]
  }
}
JSON
  sed -i "s#{KP}#${KP}#; s#{HOOKS}#${HOOKS}#" .claude/settings.json   # the quoted heredoc cannot expand either
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  scratch'* ]] \
      && printf '%s' "$out" | grep -q "wired under matcher 'Bash'"; } \
    && ck "AC13c a stale Bash-only matcher -> UNWIRED naming the value found" 1 \
    || ck "AC13c a stale Bash-only matcher -> UNWIRED naming the value found" 0

  # 13d — and the declared matcher reads ok. Without this half the arm is satisfied by a checker that
  # denies every matcher there is.
  rm -f .claude/settings.json
  "$py" ${KP}settings-merge.py --fragment $KIT_REL/${HOOKS}/scratch-guard.fragment.json >/dev/null 2>&1
  # TOOL-aRoutedQuill-5: a WIRED gate is graded for its arming and for the machine skill as well, so
  # the fixture arms it — `.githooks/` is the one tracked directory here — and hands HOME a skill
  # install, which keeps this arm's exit code about the scratch arm alone.
  # TOOL-aRoutedQuill-11: the routed arm takes its armed verdict from the gate file itself, so the
  # stub gives way to the shipped gate; a stub exports no checkUnarmed and the arm would skip.
  cp "$ROOT_ABS/$HOOKS_DIR/scratch-guard.js" $KIT_REL/${HOOKS}/scratch-guard.js
  # TOOL-dWellOiledMachine-31 grades the pack's refusal rules against the TRACKED sources beside its
  # script, so the gate goes in staged, with every shipped source that spells one of its refusal keys
  # (TOOL-dMendedShelf-3): a rule spelled outside scratch-guard.js otherwise reads as declared by none.
  for _sgsrc in "$ROOT_ABS/$HOOKS_DIR"/*.js; do
    case "${_sgsrc##*/}" in *.test.*|scratch-guard.js) continue ;; esac
    grep -qE "(renderRefusal|render_refusal)\(\s*['\"\`]hooks\.scratch-guard\." "$_sgsrc" \
      && cp "$_sgsrc" $KIT_REL/${HOOKS}/
  done
  git add $KIT_REL/${HOOKS}/*.js
  printf 'MEMORY_ROOT=memory\nROUTED_PATHS=".githooks/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' > .memory-tree.conf
  SGHOME=$(mktemp -d); mkdir -p "$SGHOME/.claude/skills/session-kickoff"
  out=$(HOME="$SGHOME" chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'ok       scratch'* ]]; } \
    && ck "AC13d the fragment's own matcher -> ok, exit 0" 1 \
    || ck "AC13d the fragment's own matcher -> ok, exit 0" 0
  ck "RQ5 AC7 LIVENESS an armed conf beside a wired gate reads ok routed" \
     "$(printf '%s' "$out" | grep -q '^ok       routed' && echo 1 || echo 0)"

  # TOOL-aRoutedQuill-5 AC7 — an UNARMED conf beside a wired gate. A blank ROUTED_PATHS refuses every
  # product write, and from settings.json that gate looks exactly like one that works.
  printf 'MEMORY_ROOT=memory\nROUTED_PATHS=""\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' > .memory-tree.conf
  out=$(HOME="$SGHOME" chk --check); rc=$?
  ck "RQ5 AC7 a blank ROUTED_PATHS -> UNWIRED routed naming the key, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s' "$out" | grep -q '^UNWIRED  routed    — ROUTED_PATHS is blank' && echo 1 || echo 0)"
  out=$(HOME="$SGHOME" chk --session); rc=$?
  ck "RQ5 AC7 ...and --session prints the same line and exits 0" \
     "$([ "$rc" = 0 ] && printf '%s' "$out" | grep -q '^UNWIRED  routed    — ROUTED_PATHS is blank' && echo 1 || echo 0)"
  for _bad in '/abs/' '../up/' 'memory/' 'nothere/'; do
    printf 'MEMORY_ROOT=memory\nROUTED_PATHS="%s"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' "$_bad" > .memory-tree.conf
    ck "RQ5 AC7 entry $_bad -> UNWIRED routed naming it" \
       "$(HOME="$SGHOME" chk --check | grep -q "^UNWIRED  routed    — ROUTED_PATHS entry $_bad " && echo 1 || echo 0)"
  done

  # TOOL-aRoutedQuill-11 — the checker and the gate give ONE answer. A conf with no MEMORY_ROOT used
  # to read `ok routed` because the arm defaulted the key the gate refuses blank.
  printf 'ROUTED_PATHS=".githooks/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' > .memory-tree.conf
  out=$(HOME="$SGHOME" chk --check); rc=$?
  ck "RQ11 AC1 no MEMORY_ROOT -> UNWIRED routed naming the gate's reason, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s' "$out" | grep -q '^UNWIRED  routed    — MEMORY_ROOT is blank or absent in .memory-tree.conf, so the write gate is UNARMED' && echo 1 || echo 0)"
  # The parity set: each conf goes to checkUnarmed and to the checker. The last one is armed, the
  # liveness half: a checker that reds every conf would otherwise agree with every unarmed verdict.
  _sgjs=$KIT_REL/${HOOKS}/scratch-guard.js
  for _c in 'ROUTED_PATHS=".githooks/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' \
            'MEMORY_ROOT=""\nROUTED_PATHS=".githooks/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' \
            'export MEMORY_ROOT=memory\nROUTED_PATHS="memory/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' \
            'MEMORY_ROOT=memory\nROUTED_PATHS="/abs/ .githooks/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' \
            "MEMORY_ROOT='memory'\nROUTED_PATHS='.githooks/'\nROUTED_COMMIT_CUTOFF='2026-10-10'\n"; do
    printf "$_c" > .memory-tree.conf
    _gate=$(node -e 'const g=require(require("path").resolve(process.argv[1])),b=require("fs").readFileSync(process.argv[2],"utf8");process.stdout.write(g.checkUnarmed(g.readConfKey(b,"MEMORY_ROOT"),g.readConfKey(b,"ROUTED_PATHS")))' "$_sgjs" .memory-tree.conf 2>&1)
    _line=$(HOME="$SGHOME" chk --check | grep '^[a-zA-Z]* *routed ')
    if [ -n "$_gate" ]; then
      _agree=$(case "$_line" in "UNWIRED  routed    — $_gate in .memory-tree.conf, so the write gate is UNARMED"*) echo 1 ;; *) echo 0 ;; esac)
    else
      _agree=$(case "$_line" in "ok       routed "*) echo 1 ;; *) echo 0 ;; esac)
    fi
    ck "RQ11 AC2 parity — gate '${_gate:-armed}' and the checker agree ($(printf '%s' "$_c" | head -c 40))" "$_agree"
  done
  rm -f .memory-tree.conf
  out=$(HOME="$SGHOME" chk --check)
  ck "RQ5 AC7 a wired gate and NO conf -> UNWIRED routed naming the absent conf" \
     "$(printf '%s' "$out" | grep -q '^UNWIRED  routed    — .*no .memory-tree.conf' && echo 1 || echo 0)"
  # TOOL-aRoutedQuill-12 AC4 — with no conf the gate's witness admits every write, and the line says so.
  ck "RQ12 AC4 ...and says the write gate admits every write here, never that it refuses" \
     "$(printf '%s' "$out" | grep '^UNWIRED  routed ' | grep -q 'the write gate admits every write here' \
        && ! printf '%s' "$out" | grep -q 'every product write refuses' && echo 1 || echo 0)"
  # TOOL-aRoutedQuill-12 AC10 — an entry UNDER MEMORY_ROOT covers it: the gate's two-way verdict, read
  # through TOOL-aRoutedQuill-11's call, so the checker follows with no containment loop of its own.
  printf 'MEMORY_ROOT=memory\nROUTED_PATHS="%s"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' '.githooks/ memory/builds/' > .memory-tree.conf
  ck "RQ12 AC10 an entry under MEMORY_ROOT -> UNWIRED routed naming it as covering MEMORY_ROOT" \
     "$(HOME="$SGHOME" chk --check | grep -q '^UNWIRED  routed    — ROUTED_PATHS entry memory/builds/ covers MEMORY_ROOT' && echo 1 || echo 0)"
  # TOOL-dQuietDisk-26 AC3 — a QUOTED listing is never read in-process. `ls-files` C-quotes the
  # non-ASCII name, so a prefix test over the run's one listing would miss `docs/` and red an armed
  # entry; the checker makes the per-site call instead, which matches the raw name.
  mkdir -p docs; : > "docs/"$'\303\251'".md"; git add docs; git config core.quotePath true
  printf 'MEMORY_ROOT=memory\nROUTED_PATHS="docs/"\nROUTED_COMMIT_CUTOFF="2026-10-10"\n' > .memory-tree.conf
  ck "QD26 AC3 a directory entry whose one tracked file has a non-ASCII name reads ok routed" \
     "$(HOME="$SGHOME" chk --check | grep -q '^ok       routed' && echo 1 || echo 0)"
  git rm -rq --cached docs; rm -rf docs; git config --unset core.quotePath
  rm -f .memory-tree.conf

  # TOOL-aRoutedQuill-5 AC9 — the gate wired, and no /session-kickoff on this machine: the gate's own
  # refusal names that skill as its remedy, so this is UNWIRED, not the skip it is everywhere else.
  _nohome=$(mktemp -d)
  ck "RQ5 AC9 a wired gate on a machine without the skill -> UNWIRED skill naming the runbook" \
     "$(HOME="$_nohome" chk --check | grep -q '^UNWIRED  skill     — .*WIRE-INTO-PROJECT.md §1' && echo 1 || echo 0)"
  # TOOL-aRoutedQuill-12 AC3 — the marker on the Bash-only command guard and the SubagentStart context
  # gates no write: neither the routed nor the skill arm may call that the wired write gate.
  # The pack table settings-merge rendered is part of the view (TOOL-dWellOiledMachine-10 S3), so it
  # is set aside with the settings file, or its row still wires the full matcher (TOOL-dMendedShelf-3).
  cp .claude/settings.json "$_nohome/settings.keep"; mv .claude/hook-packs.json "$_nohome/packs.keep"
  printf '{"hooks": {"PreToolUse": [{"matcher": "Bash|PowerShell", "hooks": [{"type": "command", "command": "node \\"${CLAUDE_PROJECT_DIR}/%s%s/scratch-guard.js\\""}]}], "SubagentStart": [{"matcher": "*", "hooks": [{"type": "command", "command": "node \\"${CLAUDE_PROJECT_DIR}/%s%s/scratch-guard.js\\""}]}]}}\n' \
    "$KP" "$HOOKS" "$KP" "$HOOKS" > .claude/settings.json
  out=$(HOME="$_nohome" chk --check)
  ck "RQ12 AC3 the marker only on Bash|PowerShell and SubagentStart -> no UNWIRED routed and no UNWIRED skill" \
     "$(printf '%s' "$out" | grep -q '^UNWIRED  \(routed\|skill\) ' && echo 0 || echo 1)"
  ck "RQ12 AC3 LIVENESS ...and the routed arm still ran, reading a skip" \
     "$(printf '%s' "$out" | grep -q '^skip     routed ' && echo 1 || echo 0)"
  cp "$_nohome/settings.keep" .claude/settings.json; mv "$_nohome/packs.keep" .claude/hook-packs.json
  rm -rf "$_nohome"

  # TOOL-aRoutedQuill-5 AC8 — EVERY fragment the hooks kit ships, each on its own event. The second
  # fragment is shipped and left unwired, then the PreToolUse matcher is wired under SubagentStart.
  SGSUB="$ROOT_ABS/$HOOKS_DIR/scratch-guard-subagent.fragment.json"
  if [ -f "$SGSUB" ]; then
    cp "$SGSUB" $KIT_REL/${HOOKS}/scratch-guard-subagent.fragment.json
    out=$(HOME="$SGHOME" chk --check)
    ck "RQ5 AC8 a shipped, unwired SubagentStart fragment -> UNWIRED naming that entry" \
       "$(printf '%s' "$out" | grep -q '^UNWIRED  scratch   — .*SubagentStart entry' && echo 1 || echo 0)"
    ck "RQ5 AC8 LIVENESS ...while the wired PreToolUse fragment still reads ok" \
       "$(printf '%s' "$out" | grep -q '^ok       scratch   — PreToolUse entry' && echo 1 || echo 0)"
    # The rendered pack table goes with the settings it is replaced beside, or its PreToolUse row is
    # read as the entry this state takes away (TOOL-dWellOiledMachine-10 S3; TOOL-dMendedShelf-3).
    rm -f .claude/hook-packs.json
    printf '{"hooks": {"SubagentStart": [{"matcher": "%s", "hooks": [{"type": "command", "command": "node \\"${CLAUDE_PROJECT_DIR}/%s%s/scratch-guard.js\\""}]}]}}\n' \
      "$(sed -n 's/.*"matcher": *"\([^"]*\)".*/\1/p' "$SGFRAG")" "$KP" "$HOOKS" > .claude/settings.json
    out=$(HOME="$SGHOME" chk --check)
    ck "RQ5 AC8 the PreToolUse matcher wired under SubagentStart -> the PreToolUse entry is UNWIRED" \
       "$(printf '%s' "$out" | grep -q '^UNWIRED  scratch   — .*PreToolUse entry' && echo 1 || echo 0)"
    # TOOL-aBriskPreflight-2 AC6 — a SHIPPED fragment with its matcher line taken out, beside a second
    # fragment that declares one. The reader keeps four keys per path for the whole run, and the
    # absent key must read as absent: never as the other fragment's value, and never as a pass.
    rm -f .claude/settings.json
    for _f in scratch-guard scratch-guard-subagent; do
      "$py" ${KP}settings-merge.py --fragment $KIT_REL/${HOOKS}/$_f.fragment.json >/dev/null 2>&1
    done
    _sgf=$KIT_REL/${HOOKS}/scratch-guard.fragment.json
    grep -v '"matcher"' "$SGFRAG" > "$_sgf"
    out=$(HOME="$SGHOME" chk --check)
    ck "BP2 AC6 a shipped fragment with no matcher -> UNWIRED scratch naming that fragment, never another's matcher" \
       "$(printf '%s' "$out" | grep -qF "UNWIRED  scratch   — $_sgf declares no marker/matcher/event/hook_path" && echo 1 || echo 0)"
    cp "$SGFRAG" "$_sgf"
    out=$(HOME="$SGHOME" chk --check)
    ck "BP2 AC6 LIVENESS ...and restored, the PreToolUse entry reads ok again" \
       "$(printf '%s' "$out" | grep -q '^ok       scratch   — PreToolUse entry' && echo 1 || echo 0)"
  else
    echo "skip RQ5 AC8 — scratch-guard-subagent.fragment.json not found beside the gate's fragment"
  fi
  rm -rf "$SGHOME"
  cleanup
else
  echo "skip scratch-guard cases — fragment or settings-merge.py not found next to script"
fi

# AC8 — the memory-recall recall-opened arm, all SIX states in one repo. The hook is copied only
# under `adopt-memory-recall.sh --with-hook`, so an ABSENT hook file is a TRUE signal and must print
# a skip: mirroring the spawn arm literally would print a permanent false UNWIRED in the repo
# that runs check-wiring.sh as its own SessionStart hook. The fragment is resolved the way the arm
# itself resolves it, so this test works in both layouts (adopter: <root>/memory-recall/).
# A tree whose only packs refuse nothing reads `unarmed`, never green (TOOL-dWellOiledMachine-31 S4),
# so an arm wiring a context pack alone exits 1 on that line. `check_unarmed_only <output>` holds that
# line to be the run's one UNWIRED line, so the exit still moves on nothing but the arm (TOOL-dMendedShelf-3).
check_unarmed_only() {
  [ "$(printf '%s\n' "$1" | grep -c '^UNWIRED ')" = 1 ] \
    && printf '%s\n' "$1" | grep -q '^UNWIRED  packs     — unarmed · 0 refusal rule(s) over 0 refusing pack(s)'
}
FRAG=""; for c in "$ROOT_ABS/$MEMORY_RECALL_DIR/recall-opened.fragment.json"; do
  [ -n "$MEMORY_RECALL_DIR" ] && [ -f "$c" ] && { FRAG="$c"; break; }
done
[ -n "$MEMORY_RECALL_DIR" ] || echo "skip slot point.runtime.install-target · not-installed: the recall arms skip, no memory-recall kit resolving beside this one"
if [ -f "$SMERGE" ] && [ -n "$FRAG" ]; then
  newrepo
  git config core.hooksPath .git/gov/hooks        # isolate: hooks wired, so only the recall arm can be unwired
  # THE CHECKER'S OWN PREFIX, not the root: the arm probes the receipt and ${KP}${MEMORY_RECALL}/, and the
  # bare root rung that used to follow them is gone (TOOL-aRepatriatedFork-24 S8), so a fixture laid
  # at the root under a checker at another prefix is the mixed layout that now SKIPS by name.
  rk=${KP}${MEMORY_RECALL}
  mkdir -p ${KIT_REL:-.} "$rk" .claude/hooks; cp "$SMERGE" ${KP}settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"

  # state 1 — kit not adopted (no fragment anywhere) -> skip, exit 0
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'skip     recall'* ]] && [[ $out == *'kit not adopted'* ]]; } \
    && ck "AC8 recall kit absent -> skip, exit 0" 1 || ck "AC8 recall kit absent -> skip, exit 0" 0

  # state 2 — kit adopted, hook opt-in NOT taken -> skip, exit 0 (never UNWIRED)
  cp "$FRAG" "$rk/recall-opened.fragment.json"
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && [[ $out == *'skip     recall'* ]] && [[ $out == *'opt-in not taken'* ]]; } \
    && ck "AC8 recall opt-in not taken -> skip, exit 0" 1 || ck "AC8 recall opt-in not taken -> skip, exit 0" 0

  # state 3 — hook file present but no settings block -> UNWIRED, exit 1; --session still exits 0
  # The stub goes where the FRAGMENT declares the hook, not at `.claude/hooks/`.
  # TOOL-dRetiredFork-14 moved the shipped copy under the kit directory, so a fixture that
  # keeps installing into `.claude/hooks/` is testing a layout the kit no longer produces --
  # the arm then reports "not adopted" and the state it exists to catch goes ungraded.
  printf '// stub\n' > "$rk/recall-opened.js"
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  recall'* ]]; } \
    && ck "AC8 recall hook present, unmerged -> UNWIRED, exit 1" 1 || ck "AC8 recall hook present, unmerged -> UNWIRED, exit 1" 0
  chk --session >/dev/null; [ "$?" = 0 ] && ck "AC6 --session exit 0 despite recall unwired" 1 || ck "AC6 --session exit 0 despite recall unwired" 0

  # state 3b — the SAME state with NO settings-merge.py anywhere: still UNWIRED, still exit 1.
  # This is the adopter layout the runbook produced before the delivery step existed, where the arm
  # used to print `skip … cannot verify` and exit 0 on the state the doc calls the one bad state.
  rm -f ${KP}settings-merge.py
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && [[ $out == *'UNWIRED  recall'* ]]; } \
    && ck "AC8 recall unmerged, no settings-merge.py -> UNWIRED, exit 1" 1 || ck "AC8 recall unmerged, no settings-merge.py -> UNWIRED, exit 1" 0
  cp "$SMERGE" ${KP}settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"

  # state 4 — merged into settings.json -> ok, exit 0
  "$py" ${KP}settings-merge.py --fragment "$rk/recall-opened.fragment.json" >/dev/null 2>&1
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && check_unarmed_only "$out" && [[ $out == *'ok       recall'* ]]; } \
    && ck "AC8 recall merged -> ok, exit 0" 1 || ck "AC8 recall merged -> ok, exit 0" 0

  # state 5 — settings still dispatch the hook, the script is gone: UNWIRED, exit 1. Reachable from
  # WIRE §3c step 4 (two separate commands) in reverse order, and from any later loss of the
  # untracked hook file; Claude Code then runs `node` against nothing on every Read.
  rm -f "$rk/recall-opened.js"
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  recall' && printf '%s' "$out" | grep -q 'is missing'; } \
    && ck "AC8 recall wired but script gone -> UNWIRED, exit 1" 1 || ck "AC8 recall wired but script gone -> UNWIRED, exit 1" 0

  # state 6 — TOOL-aRepatriatedFork-36: the SAME state, but the target keeps its own hook at
  # `.claude/hooks/` and declared it `[[own]]`, so the receipt carries an `adopter-owned` row with the
  # source of gov's engine row at the fragment's path. The fragment resolves to the owned copy, both
  # readers agree on it, and the arm is ok. Without the seam this is state 5's false UNWIRED.
  src6="$KIT_REL/${MEMORY_RECALL}/recall-opened.js"   # the receipt's gov-side source, any string both rows share
  write_owned_receipt() {  # <owned path, raw JSON string body> [role] -> a pretty receipt: gov's engine row, then the owned row
    printf '{\n  "files": [\n    {\n      "path": "%s",\n      "role": "engine",\n      "source": "%s"\n    },\n    {\n      "path": "%s",\n      "role": "%s",\n      "source": "%s"\n    }\n  ]\n}\n' \
      "$rk/recall-opened.js" "$src6" "$1" "${2:-adopter-owned}" "$src6" > .governance/install.json
  }
  mkdir -p .governance; printf '// the target'"'"'s own\n' > .claude/hooks/recall-opened.js
  write_owned_receipt .claude/hooks/recall-opened.js
  got=$(bash "$SCRIPT" --resolve-fragment "$rk/recall-opened.fragment.json" 2>/dev/null)
  ck "AC8 an adopter-owned receipt row moves the resolved hook to the target's copy" "$([ "$got" = .claude/hooks/recall-opened.js ] && echo 1 || echo 0)"
  got2=$("$py" ${KP}settings-merge.py --resolve-fragment "$rk/recall-opened.fragment.json" 2>/dev/null)
  ck "AC8 ...and settings-merge.py resolves the same path" "$([ "$got2" = "$got" ] && echo 1 || echo 0)"
  # I1 (round-1 fold): settings.json still runs the KIT copy state 4 merged, which is not the copy
  # the declaration resolves to, so the arm names the mismatch instead of reading the marker as ok.
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  recall    — settings.json runs a recall-opened hook, but not the resolved copy'; } \
    && ck "AC8 an entry running another copy than the resolved one -> UNWIRED, exit 1" 1 || ck "AC8 an entry running another copy than the resolved one -> UNWIRED, exit 1" 0
  # ...and one merge REWRITES that entry in place to the owned copy, after which the arm is ok.
  "$py" ${KP}settings-merge.py --fragment "$rk/recall-opened.fragment.json" >/dev/null 2>&1
  out=$(chk --check); rc=$?
  # One entry over the whole view: the pack row lives in the table the merger renders beside the
  # settings file (TOOL-dWellOiledMachine-10 S3), which carries the dispatcher entry alone.
  { [ "$rc" = 1 ] && check_unarmed_only "$out" && printf '%s' "$out" | grep -q 'ok       recall' \
      && [ "$(cat .claude/settings.json .claude/hook-packs.json 2>/dev/null | grep -c 'recall-opened.js')" = 1 ]; } \
    && ck "AC8 recall hook kept elsewhere and declared owned -> ok, exit 0, one entry" 1 || ck "AC8 recall hook kept elsewhere and declared owned -> ok, exit 0, one entry" 0
  # I1, BOTH COPIES PRESENT: gov's copy lands beside the kit, settings.json runs the out-of-kit one,
  # and nothing declares it. The retired marker join printed `ok` here, and kept printing it after
  # the copy that actually runs was deleted.
  printf '// gov'"'"'s\n' > "$rk/recall-opened.js"
  printf '{\n  "files": [\n    {\n      "path": "%s",\n      "role": "engine",\n      "source": "%s"\n    }\n  ]\n}\n' \
    "$rk/recall-opened.js" "$src6" > .governance/install.json
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  recall    — settings.json runs a recall-opened hook, but not the resolved copy'; } \
    && ck "AC8 both copies present, the undeclared one wired -> UNWIRED, exit 1" 1 || ck "AC8 both copies present, the undeclared one wired -> UNWIRED, exit 1" 0
  mv .claude/hooks/recall-opened.js .claude/hooks/held.js
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  recall'; } \
    && ck "AC8 ...and still UNWIRED once the copy that runs is deleted" 1 || ck "AC8 ...and still UNWIRED once the copy that runs is deleted" 0
  mv .claude/hooks/held.js .claude/hooks/recall-opened.js
  # S1-S5 (round-1 fold): the receipt spellings the retired awk reader split from settings-merge's.
  # Each bad owned row is REFUSED by the one reader, and check-wiring reports that refusal; each
  # good spelling resolves to the owned copy in both CLIs. The rows are RAW JSON bodies, so a
  # backslash or `\u` reaches the parser undecoded.
  for bad in '..\\..\\other\\recall-opened.js' '.claude/caf\u00e9/recall-opened.js' '.claude/h\"x/recall-opened.js' \
             '../other/recall-opened.js' '/abs/recall-opened.js' 'C:/abs/recall-opened.js' \
             'h/$(touch PWNED)/recall-opened.js' '.claude/hooks/my-recall.js'; do
    write_owned_receipt "$bad"
    bash "$SCRIPT" --resolve-fragment "$rk/recall-opened.fragment.json" >/dev/null 2>&1; r1=$?
    "$py" ${KP}settings-merge.py --resolve-fragment "$rk/recall-opened.fragment.json" >/dev/null 2>&1; r2=$?
    ck "AC8 an owned row of $bad is refused by both CLIs" "$([ "$r1" != 0 ] && [ "$r2" != 0 ] && echo 1 || echo 0)"
  done
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q "UNWIRED  recall    — .*refused"; } \
    && ck "AC8 ...and the recall arm reports the last refusal as UNWIRED, exit 1" 1 || ck "AC8 ...and the recall arm reports the last refusal as UNWIRED, exit 1" 0
  write_owned_receipt .claude/hooks/recall-opened.js '\u0061dopter-owned'
  got=$(bash "$SCRIPT" --resolve-fragment "$rk/recall-opened.fragment.json" 2>/dev/null)
  ck "AC8 a \\u-escaped owned role still joins, through the one reader" "$([ "$got" = .claude/hooks/recall-opened.js ] && echo 1 || echo 0)"
  write_owned_receipt .claude/hooks/recall-opened.js; tr -d ' \n' < .governance/install.json > .governance/c.json && mv .governance/c.json .governance/install.json
  got=$(bash "$SCRIPT" --resolve-fragment "$rk/recall-opened.fragment.json" 2>/dev/null)
  ck "AC8 a compact one-line receipt joins the same" "$([ "$got" = .claude/hooks/recall-opened.js ] && echo 1 || echo 0)"
  rm -f "$rk/recall-opened.js"
  # its control: the owned row alone, with no engine row at the fragment's path, joins to nothing.
  printf '{\n  "files": [\n    {\n      "path": "%s",\n      "role": "adopter-owned",\n      "source": "%s"\n    }\n  ]\n}\n' \
    .claude/hooks/recall-opened.js "$src6" > .governance/install.json
  got=$(bash "$SCRIPT" --resolve-fragment "$rk/recall-opened.fragment.json" 2>/dev/null)
  ck "AC8 control — with no engine row at the fragment's path the hook stays beside the fragment" "$([ "$got" = "$rk/recall-opened.js" ] && echo 1 || echo 0)"
  rm -rf .governance .claude/hooks/recall-opened.js
  cleanup
else
  echo "skip recall cases — settings-merge.py or recall-opened.fragment.json not found"
fi

# AC14 — the orientation-card arm (TOOL-aReplayedCard-2), SIX states in one repo, plus the
# `--resolve-fragment` print verb. The two fragments are `{here}`-shaped: they sit beside the
# kickoff engine, which is `kind = "flat"` and ships to `{prefix}/`, so the fixture installs them
# at `$KIT_REL/` next to a stub engine — the adopter layout — and reads the matchers back from the
# fragments themselves, never from a second spelling here.
CARDFRAG=""; REPLAYFRAG=""
for c in "$HERE/orientation-card.fragment.json" "$REPO/skills/session-kickoff/orientation-card.fragment.json"; do
  [ -f "$c" ] && { CARDFRAG="$c"; REPLAYFRAG="$(dirname "$c")/orientation-replay.fragment.json"; break; }
done
if [ -f "$SMERGE" ] && [ -n "$CARDFRAG" ] && [ -f "$REPLAYFRAG" ]; then
  newrepo
  git config core.hooksPath .git/gov/hooks        # isolate: hooks wired, so only the card arm can move the exit
  mkdir -p $KIT_REL .claude; cp "$SMERGE" $KIT_REL/settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"

  # state 1 — no fragment anywhere -> skip, exit 0
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'skip     card' && printf '%s' "$out" | grep -q 'does not ship'; } \
    && ck "AC14 card fragments absent -> skip, exit 0" 1 || ck "AC14 card fragments absent -> skip, exit 0" 0

  # state 2 — fragments shipped, engine absent -> skip (not adopted), exit 0
  cp "$CARDFRAG" $KIT_REL/orientation-card.fragment.json
  cp "$REPLAYFRAG" $KIT_REL/orientation-replay.fragment.json
  out=$(chk --check); rc=$?
  { [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'skip     card' && printf '%s' "$out" | grep -q 'not adopted'; } \
    && ck "AC14 fragments present, engine absent -> skip, exit 0" 1 || ck "AC14 fragments present, engine absent -> skip, exit 0" 0

  # the print verb: `{here}` is the fragment's OWN directory, `{kit}` two up, and a fragment with
  # no hook_path is a non-zero answer rather than an empty line that reads as a root path.
  got=$(bash "$SCRIPT" --resolve-fragment $KIT_REL/orientation-card.fragment.json 2>/dev/null)
  ck "AC14 --resolve-fragment expands {here} to the fragment's directory" "$([ "$got" = "$KIT_REL/manifest-check.sh" ] && echo 1 || echo 0)"
  # A whole pack declaration: the keys are read through the merger's --resolve-pack
  # (TOOL-dWellOiledMachine-10), which refuses a fragment missing a pack field (TOOL-dMendedShelf-3).
  mkdir -p $KIT_REL/${HOOKS}; printf '{"hook_path": "{kit}/hooks/x.js", "marker": "x.js", "matcher": "M", "event": "E", "name": "x", "owner": "agent-cap", "class": "record", "failure": "open", "budget-ms": 1000, "key": "none"}\n' > $KIT_REL/${HOOKS}/x.fragment.json
  got=$(bash "$SCRIPT" --resolve-fragment $KIT_REL/${HOOKS}/x.fragment.json 2>/dev/null)
  ck "AC14 --resolve-fragment expands {kit} two directories up" "$([ "$got" = "$KIT_REL/${HOOKS}/x.js" ] && echo 1 || echo 0)"
  printf '{"marker": "x.js"}\n' > $KIT_REL/${HOOKS}/nohook.fragment.json
  got=$(bash "$SCRIPT" --resolve-fragment $KIT_REL/${HOOKS}/nohook.fragment.json 2>/dev/null); rc=$?
  ck "AC14 --resolve-fragment refuses a fragment with no hook_path" "$([ "$rc" != 0 ] && [ -z "$got" ] && echo 1 || echo 0)"
  rm -rf $KIT_REL/${HOOKS}

  # state 3 — engine present, nothing in settings.json -> UNWIRED, exit 1; --session still exits 0
  printf '#!/usr/bin/env bash\nexit 0\n' > $KIT_REL/manifest-check.sh
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  card' && printf '%s' "$out" | grep -q 'orientation-card entry (--write)'; } \
    && ck "AC14 engine present, unmerged -> UNWIRED naming the entry, exit 1" 1 || ck "AC14 engine present, unmerged -> UNWIRED naming the entry, exit 1" 0
  chk --session >/dev/null; [ "$?" = 0 ] && ck "AC6 --session exit 0 despite card unwired" 1 || ck "AC6 --session exit 0 despite card unwired" 0

  # state 4 — THE NARROWED MATCHER (AC7). The writer is right; the replay sits under `resume`
  # alone, so the card is gone after the first compaction while the file reads as wired to a
  # marker grep. Written by hand, because the merger would re-match it.
  cat > .claude/settings.json <<JSON
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|clear",
        "hooks": [
          {
            "type": "command",
            "command": "bash \\"\${CLAUDE_PROJECT_DIR}/$KIT_REL/manifest-check.sh\\" --card --write"
          }
        ]
      },
      {
        "matcher": "resume",
        "hooks": [
          {
            "type": "command",
            "command": "bash \\"\${CLAUDE_PROJECT_DIR}/$KIT_REL/manifest-check.sh\\" --card --replay"
          }
        ]
      }
    ]
  }
}
JSON
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  card' \
      && printf '%s' "$out" | grep -q "wired under matcher 'resume', not 'resume|compact|fork'"; } \
    && ck "AC14 a replay matcher lacking compact -> UNWIRED naming compact" 1 \
    || ck "AC14 a replay matcher lacking compact -> UNWIRED naming compact" 0
  ck "AC14 ...and the correctly wired writer does not print ok on its own" \
    "$(printf '%s' "$out" | grep -q 'ok       card' && echo 0 || echo 1)"

  # state 5 — both merged by the merger itself -> ok, exit 0. This is the arm that reds when
  # `matchers_of` greps a dash-leading marker without `-e`: grep exits 2 on `--write` as an option.
  rm -f .claude/settings.json
  "$py" $KIT_REL/settings-merge.py --fragment $KIT_REL/orientation-card.fragment.json >/dev/null 2>&1
  "$py" $KIT_REL/settings-merge.py --fragment $KIT_REL/orientation-replay.fragment.json >/dev/null 2>&1
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && check_unarmed_only "$out" && printf '%s' "$out" | grep -q 'ok       card' \
      && printf '%s' "$out" | grep -q -- "--write at 'startup|clear', --replay at 'resume|compact|fork'"; } \
    && ck "AC14 both merged -> ok naming both matchers, exit 0" 1 || ck "AC14 both merged -> ok naming both matchers, exit 0" 0

  # state 6 — the writer alone merged: half a wiring is UNWIRED naming the half that is missing.
  # The pack table goes with the settings file, or state 5's replay row still reads as wired
  # (TOOL-dWellOiledMachine-10 S3; TOOL-dMendedShelf-3).
  rm -f .claude/settings.json .claude/hook-packs.json
  "$py" $KIT_REL/settings-merge.py --fragment $KIT_REL/orientation-card.fragment.json >/dev/null 2>&1
  out=$(chk --check); rc=$?
  { [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'orientation-replay entry (--replay) is not in settings.json'; } \
    && ck "AC14 writer merged, replay not -> UNWIRED naming the replay" 1 || ck "AC14 writer merged, replay not -> UNWIRED naming the replay" 0
  cleanup
else
  echo "skip card cases — settings-merge.py or the orientation fragments not found"
fi

# AC9 — the eol arm: detect in --check, repair in --fix, and never reach past its bound.
# THE BOUND IS THE POINT, and this fixture uses the BROADEST attribute spelling an adopter might
# reasonably write. An earlier cut pinned only `.claude/**/*.md`, which pre-narrowed the population
# and made "stays inside its bound" green for the fixture's reasons rather than the gate's. Under
# `* text=auto eol=lf` the first implementation rewrote `.claude/settings.json` and stripped CR bytes
# out of the middle of a PNG — md5 changed, reported as "fixed".
newrepo
mkdir -p .claude/skills/x memory
printf '* text=auto eol=lf\n' > .gitattributes
printf 'a\nb\n' > .claude/skills/x/SKILL.md              # a rendered Skill: the whole population
printf 'a\nb\n' > memory/NOTES.md                        # outside .claude/ entirely
printf '{\n  "hooks": {}\n}\n' > .claude/settings.json    # under .claude/, pinned, NOT a Skill
printf 'PNG\r\n\032\r\nIDAT\n' > .claude/skills/x/logo.png   # binary bytes a `tr -d` would eat
git add -A; git commit -q -m eolbase
git config core.hooksPath .git/gov/hooks                      # isolate: only the eol arm can be unwired
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       eol'; } \
  && ck "AC9 clean LF tree -> ok" 1 || ck "AC9 clean LF tree -> ok" 0
# the checkout defect, reproduced: CRLF in the worktree while the index stays normalised, so
# `git status` is CLEAN and only a byte-comparing gate ever notices.
printf 'a\r\nb\r\n' > .claude/skills/x/SKILL.md
printf 'a\r\nb\r\n' > memory/NOTES.md
printf '{\r\n  "hooks": {}\r\n}\r\n' > .claude/settings.json
cp .claude/skills/x/logo.png "$D/logo.before"

# THE INVISIBILITY, measured rather than asserted from the trap note. `git diff` reports NO content
# difference on the pinned file — the clean filter normalises, so there is nothing to commit — while
# the bytes on disk are CRLF. (`git status --porcelain` does list it: that is the stat cache, not a
# content verdict, and the two disagree here. The trap note's "git status stays clean" was the
# looser half of the observation; this is the half that actually explains the no-op below.)
{ [ -z "$(git diff --numstat -- .claude/skills/x/SKILL.md)" ]; } \
  && ck "AC9 git sees no content change (the defect reproduces)" 1 \
  || ck "AC9 git sees no content change (the defect reproduces)" 0
# A `git checkout --` remedy is NOT asserted here, and the reason is a measurement rather than a
# preference: on this git it DOES restore the file in this fixture, because status' stat cache flags
# it even though diff sees no content change. The two disagree, so a repair built on `git checkout`
# works or no-ops depending on which of them git consults — the previous build hit the no-op and
# needed `rm` first. Rewriting the bytes is correct in BOTH states, which is why it is what --fix
# does. Do not "simplify" it back.
out=$(chk --check); rc=$?
# REPORTS, does NOT gate. The committed bytes are LF, so nothing in the repository is wrong and
# nothing is dormant — and a consumer that reads the exit status as a refusal (.unattended.conf
# declares this script as its WIRING_CHECK) refused every run in a worktree carrying the artifact.
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'note     eol' && printf '%s' "$out" | grep -q 'SKILL.md'; } \
  && ck "AC9 CRLF on a pinned .claude/ file -> note, exit 0" 1 || ck "AC9 CRLF on a pinned .claude/ file -> note, exit 0" 0
printf '%s' "$out" | grep -q 'UNWIRED  eol' \
  && ck "AC9 the eol arm no longer spells the gating label" 0 || ck "AC9 the eol arm no longer spells the gating label" 1
printf '%s' "$out" | grep -q 'memory/NOTES.md' \
  && ck "AC9 --check stays inside its bound" 0 || ck "AC9 --check stays inside its bound" 1
# THE SIBLING, and without it the arm above is indistinguishable from having DELETED the eol arm:
# a genuinely dormant item in the SAME run, with the same CRLF still present, still gives rc 1 and
# still names itself. `--check` never sets config, so unsetting here does not leak into the arms
# below; it is restored immediately.
git config --unset core.hooksPath
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  hooks' && printf '%s' "$out" | grep -q 'note     eol'; } \
  && ck "AC9 a dormant item in the same run still gates, alongside the note" 1 \
  || ck "AC9 a dormant item in the same run still gates, alongside the note" 0
git config core.hooksPath .git/gov/hooks
# --session REPORTS; only --fix rewrites. A SessionStart hook editing file bytes unattended is a far
# bigger act than setting an unset git config, which is all --session was ever allowed to do.
chk --session >/dev/null
LC_ALL=C grep -qU $'\r' .claude/skills/x/SKILL.md \
  && ck "AC9 --session reports without rewriting" 1 || ck "AC9 --session reports without rewriting" 0
chk --fix >/dev/null
LC_ALL=C grep -qU $'\r' .claude/skills/x/SKILL.md \
  && ck "AC9 --fix rewrote the pinned file to LF" 0 || ck "AC9 --fix rewrote the pinned file to LF" 1
# ...and everything OUTSIDE the bound is untouched, under the broadest attribute spelling there is.
# A repair that reaches past its population is worse than one that never ran: it rewrites bytes
# nobody asked it to.
LC_ALL=C grep -qU $'\r' memory/NOTES.md \
  && ck "AC9 --fix left the file outside .claude/ alone" 1 || ck "AC9 --fix left the file outside .claude/ alone" 0
LC_ALL=C grep -qU $'\r' .claude/settings.json \
  && ck "AC9 --fix left .claude/settings.json alone" 1 || ck "AC9 --fix left .claude/settings.json alone" 0
cmp -s .claude/skills/x/logo.png "$D/logo.before" \
  && ck "AC9 --fix did not corrupt a binary in the domain" 1 || ck "AC9 --fix did not corrupt a binary in the domain" 0
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       eol'; } \
  && ck "AC9 re-check after --fix -> ok, exit 0" 1 || ck "AC9 re-check after --fix -> ok, exit 0" 0
# A Skill directory whose name carries a SPACE. `xargs` word-split it into two nonexistent paths, the
# population came back empty, and the arm printed a green `skip` over a file with real CRLF in it.
mkdir -p ".claude/skills/my skill"
printf 'a\nb\n' > ".claude/skills/my skill/SKILL.md"
git add -A; git commit -q -m spaced
printf 'a\r\nb\r\n' > ".claude/skills/my skill/SKILL.md"
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'my skill/SKILL.md'; } \
  && ck "AC9 a Skill path with a space is still seen" 1 || ck "AC9 a Skill path with a space is still seen" 0
chk --fix >/dev/null
LC_ALL=C grep -qU $'\r' ".claude/skills/my skill/SKILL.md" \
  && ck "AC9 --fix repairs a spaced path" 0 || ck "AC9 --fix repairs a spaced path" 1
cleanup

# AC9b — no pinned .claude/ path at all: the arm SKIPS rather than reporting a clean bill over an
# empty population, which is the distinction the empty-population guard exists to make.
newrepo
git config core.hooksPath .git/gov/hooks
out=$(chk --check)
printf '%s' "$out" | grep -q 'skip     eol' \
  && ck "AC9b no eol=lf pin under .claude/ -> skip, not a silent ok" 1 \
  || ck "AC9b no eol=lf pin under .claude/ -> skip, not a silent ok" 0
cleanup

# AC10 — the row-keyed merge driver arm, all NINE states in one repo. A merge DRIVER is per-node
# config while `.gitattributes` is committed, so "declared" and "wired" are different facts and the
# gap between them is silent: git falls back to a line merge, and that line merge is the one that
# duplicates a row. The remedy string is BUILT from the two resolved paths, so this asserts the
# string the arm PRINTS is the string `--fix` SETS — one truth, not two.
#
# The fixture lays a COMPLETE install (driver + shim + resolver + the memory-recall kit the anchor
# grammar is imported from + the conf naming the families), because the arm now RUNS the configured
# command before it says `ok`. A fixture that could not start the driver would turn every green
# below into a green for the fixture's reasons instead of the tool's.
newrepo
git config core.hooksPath .git/gov/hooks        # isolate: hooks wired, so only the merge arm can be unwired
mkdir -p ${KP}${MT_KIT} ${KP}${LIB} memory/backlog
WANT="bash $KIT_REL/${MT_KIT}/merge-rows.sh %O %A %B %P"

# state 1 — kit not adopted -> skip, exit 0
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'skip     merge' && printf '%s' "$out" | grep -q 'not adopted'; } \
  && ck "AC10 merge driver absent -> skip, exit 0" 1 || ck "AC10 merge driver absent -> skip, exit 0" 0

# state 2 — the driver is present but NO launcher is. git would exec a command that cannot start, and
# a merge driver that cannot start exits non-zero without writing %A: git then reports CONFLICT and
# leaves the path holding OURS-only content with no markers. The remedy has to name the launcher that
# TRAVELS WITH THE KIT, because `<prefix>/lib/pyrun.sh` is gov-internal and an adopter never receives it.
cp "$(src_of "${ROOTPFX}${MT_KIT}/merge-rows.py")" $KIT_REL/${MT_KIT}/merge-rows.py
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'merge-rows.sh beside it'; } \
  && ck "AC10 no launcher -> UNWIRED naming the kit-internal one, exit 1" 1 \
  || ck "AC10 no launcher -> UNWIRED naming the kit-internal one, exit 1" 0

# state 3 — the whole kit is present, but no tracked path declares merge=rows: nothing to wire, so a
# SKIP rather than a permanent false UNWIRED in every repo that carries the kit without the
# attribute. `install_driver` writes the attribute, so it is stripped again for this one state.
install_driver "${KP}"
printf '# nothing declared here\n' > .gitattributes
git add -A; git commit -q -m nodeclare
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'skip     merge' && printf '%s' "$out" | grep -q 'no tracked path declares'; } \
  && ck "AC10 no merge=rows attribute -> skip, exit 0" 1 || ck "AC10 no merge=rows attribute -> skip, exit 0" 0

# state 4 — declared, config unset -> UNWIRED, exit 1, and the remedy carries the BUILT command
printf 'memory/backlog/*.md merge=rows\n' > .gitattributes
git add -A; git commit -q -m attrs
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -qF "$WANT"; } \
  && ck "AC10 declared but unset -> UNWIRED + built remedy, exit 1" 1 || ck "AC10 declared but unset -> UNWIRED + built remedy, exit 1" 0

# state 5 — --fix sets exactly that command; the re-check is ok, exit 0
chk --fix >/dev/null; got=$(git config merge.rows.driver); out=$(chk --check); rc=$?
{ [ "$got" = "$WANT" ] && [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       merge'; } \
  && ck "AC10 --fix sets the driver, re-check ok" 1 || ck "AC10 --fix sets the driver, re-check ok" 0
# ...and it is the KIT-INTERNAL launcher that won, not the gov-internal shim. `install_driver` lays
# both, so without this the fallback could silently win everywhere and every arm here would still
# pass — while an adopter, who receives only the kit, got a command naming a file they do not have.
# The pattern sits in a variable so the marked line carries no line continuation — a trailing
# backslash escapes the space before a comment, not the newline, and the break is valid shell.
_want_launcher="${ROOTPFX}${MT_KIT}/merge-rows.sh"   # the kit launcher's own spelling
{ printf '%s' "$got" | grep -q "$_want_launcher" \
  && ! printf '%s' "$got" | grep -q 'pyrun'; } \
  && ck "AC10 the kit launcher wins over the gov-internal shim" 1 \
  || ck "AC10 the kit launcher wins over the gov-internal shim" 0

# state 5b — the config is UNCHANGED and correct, and the driver still cannot START: the resolver
# `pyrun.sh` sources is gone. MEASURED before this arm existed: `ok  merge  — merge.rows.driver
# wired`, and the very next `git merge` printed CONFLICT and left memory/DECISIONS.md holding
# OURS-only content with `grep -c '<<<<<<<'` = 0 and status UU — the incoming row simply absent.
# "Wired" has to mean the command RUNS, so this state must not be green.
# RE-AIMED: the kit-internal launcher carries the resolver INLINE, so removing `<prefix>/lib/` no
# longer breaks it — that decoupling is the whole point of shipping a launcher with the kit. What it
# still cannot survive is a driver that will not parse. Removing the FILE would trip the
# not-adopted probe one test earlier and never reach this arm, so the content is what breaks.
cp $KIT_REL/${MT_KIT}/merge-rows.py $KIT_REL/${MT_KIT}/merge-rows.py.away
printf 'this is not python(
' > ${KP}${MT_KIT}/merge-rows.py
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'cannot merge'; } \
  && ck "AC10 driver cannot start (unparseable driver) -> UNWIRED, exit 1" 1 || ck "AC10 driver cannot start (unparseable driver) -> UNWIRED, exit 1" 0
# ...and --fix must not DECLARE a broken driver wired either. Wiring a command that cannot run is
# strictly worse than leaving it unset: unset falls back to git's line merge, wired-and-broken is
# the silent take-ours above.
git config --unset merge.rows.driver
chk --fix >/dev/null; got=$(git config merge.rows.driver 2>/dev/null || true)
[ -z "$got" ] && ck "AC10 --fix refuses to wire a driver that cannot run" 1 || ck "AC10 --fix refuses to wire a driver that cannot run" 0
mv -f $KIT_REL/${MT_KIT}/merge-rows.py.away $KIT_REL/${MT_KIT}/merge-rows.py
chk --fix >/dev/null; out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       merge'; } \
  && ck "AC10 restoring the driver goes green again" 1 || ck "AC10 restoring the driver goes green again" 0

# state 5b2 — the smoke run itself cannot run. A verifier that could not verify must not print the
# same `ok` as one that did: this file already deleted a `cannot verify` skip from the recall arm for
# reporting exit 0 on the one state the runbook calls bad, and the new dependency on a temp dir is a
# second way into that state. TMPDIR points somewhere that does not exist, so mktemp -d fails.
out=$(TMPDIR=/nonexistent-check-wiring-tmp bash "$SCRIPT" --check 2>/dev/null); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'cannot verify'; } \
  && ck "AC10 unverifiable (no temp dir) -> UNWIRED, not a silent ok" 1 || ck "AC10 unverifiable (no temp dir) -> UNWIRED, not a silent ok" 0

# state 5c — the driver STARTS but cannot key a row: the kit's `id_grammar.py` that owns the
# anchor grammar is gone, so the deferred import raises and the fail-closed wrapper writes a conflict
# on every governed-index merge, forever. Loud rather than destructive, but the arm's own header
# claims it turns "declared" into "wired"; a driver that conflicts unconditionally is not wired.
mv ${KP}${MT_KIT}/id_grammar.py ${KP}${MT_KIT}/id_grammar.py.away
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'cannot merge'; } \
  && ck "AC10 driver cannot key rows (no id_grammar.py) -> UNWIRED, exit 1" 1 || ck "AC10 driver cannot key rows (no id_grammar.py) -> UNWIRED, exit 1" 0
mv ${KP}${MT_KIT}/id_grammar.py.away ${KP}${MT_KIT}/id_grammar.py
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       merge'; } \
  && ck "AC10 restoring the grammar kit goes green again" 1 || ck "AC10 restoring the grammar kit goes green again" 0

# state 5d — the driver STARTS, the smoke fixture merges CLEANLY, and the driver is still inert on
# the only files it is wired to: one token of drift in `.memory-tree.conf` FAMILIES
# (`tooling:TOOL` -> `tooling:TOOLS`) renames the family every landed row LEADS with. The smoke
# fixture is BUILT from the conf, so it renames with it and stays green — MEASURED: the arm printed
# `ok  merge  — merge.rows.driver wired` while the driver keyed ZERO rows and every governed
# append-collision conflicted forever. So the arm asks the declared indexes directly. This state is
# also the liveness proof for that harvest: it can only red if `install_driver`'s landed row is there
# and really is being read.
sed -i.bak 's/tooling:TOOL"/tooling:TOOLS"/' .memory-tree.conf && rm -f .memory-tree.conf.bak
grep -q 'tooling:TOOLS' .memory-tree.conf || ck "AC10 family-drift fixture: the conf edit did not apply" 0
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'does not declare TOOL'; } \
  && ck "AC10 conf renames the family the indexes use -> UNWIRED, exit 1" 1 || ck "AC10 conf renames the family the indexes use -> UNWIRED, exit 1" 0
sed -i.bak 's/tooling:TOOLS"/tooling:TOOL"/' .memory-tree.conf && rm -f .memory-tree.conf.bak
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       merge'; } \
  && ck "AC10 restoring the declared family goes green again" 1 || ck "AC10 restoring the declared family goes green again" 0

# state 5d2 — THE CHUNK FLUSH (TOOL-aBriskPreflight-12 S6). The harvest closes a sed chunk before 8000
# characters of paths, and no state above crosses it, so the in-loop flush never ran. Here the
# declared list is pushed past 8000 with many ~50-character paths (MAX_PATH), the index `git ls-files`
# lists FIRST leads a row with QFIRST and the one it lists LAST a row with QLAST, every other new
# index empty. Past 8000 there are at least two chunks, so the first index is harvested ONLY by the
# in-loop flush: QFIRST named is that branch's liveness, in every run. Uppercase sorts first in git's
# byte order, so `AFIRST.md` precedes `TOOL.md` and the lowercase `zlast.md` follows every pad.
printf -- '- QFIRST-001 | a row only the first chunk holds\n' > memory/backlog/AFIRST.md
printf -- '- QLAST-001 | a row only the last chunk holds\n' > memory/backlog/zlast.md
_bpi=0; while [ "$_bpi" -lt 180 ]; do : > "memory/backlog/pad-$_bpi-chunk-flush-padding-index.md"; _bpi=$((_bpi + 1)); done
git add -A; git commit -q -m "chunk flush fixture"
_bpl=$(git ls-files | git check-attr --stdin merge | sed -n 's/: merge: rows$//p')
_bpn=$(printf '%s\n' "$_bpl" | awk '{ s += length($0) + 1 } END { print s + 0 }')
[ "$_bpn" -gt 8000 ] && [ "$(printf '%s\n' "$_bpl" | head -n 1)" = memory/backlog/AFIRST.md ] \
  && [ "$(printf '%s\n' "$_bpl" | tail -n 1)" = memory/backlog/zlast.md ] \
  && ck "AC10 chunk-flush fixture: the declared list is $_bpn characters, past 8000, AFIRST first and zlast last" 1 \
  || ck "AC10 chunk-flush fixture: the declared list is $_bpn characters, past 8000, AFIRST first and zlast last (fixture no-op)" 0
out=$(chk --check); rc=$?
_bpu=$(printf '%s\n' "$out" | grep '^UNWIRED  merge' | grep 'does not declare')
{ [ "$rc" = 1 ] && printf '%s' "$_bpu" | grep -q 'QFIRST' && printf '%s' "$_bpu" | grep -q 'QLAST'; } \
  && ck "AC10 a family only the first chunk holds and one only the last -> one UNWIRED merge line naming both" 1 \
  || ck "AC10 a family only the first chunk holds and one only the last -> one UNWIRED merge line naming both [rc=$rc: ${_bpu:-no such line}]" 0
git reset -q --hard HEAD~1

# state 5e — THE INERTNESS CHANNEL THE TWO-PLANE DRIVER OPENS, and state 5d cannot reach it.
#
# 5d drifts FAMILIES, and the smoke fixture is built FROM the conf, so its rows rename with it and
# key normally under exactly the drift being applied — 100% keyed. What reds 5d is the pre-existing
# harvest of the LANDED row's prefix, and control only reaches that harvest because the smoke
# PASSED. So 5d is a regression guard on a different arm and proves nothing about the keyed count.
#
# The state that does: a grammar that IMPORTS cleanly and keys NOTHING. Under the retired driver an
# unkeyable row was content, so the append collision conflicted and inert was loud. Under the two
# planes it is a hashed ROW, reconciliation rule 3 resolves the collision, and all twelve ids land
# exactly once at rc 0 — better than `git merge-file`, which refuses the same three blobs, while the
# id-level no-duplicate guarantee is entirely off. Every other assertion in the arm is green over it.
# `anchor_at` is REDEFINED rather than deleted, so the import still succeeds and the fail-closed
# handler is not what answers: this state is about a grammar that works and recognises nothing.
printf '\n\ndef anchor_at(line, g=None):\n    return None\n' >> $KIT_REL/${MT_KIT}/id_grammar.py
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'UNWIRED  merge' && printf '%s' "$out" | grep -q 'HASHED'; } \
  && ck "AC10 a grammar that keys NOTHING -> UNWIRED naming the hashed count, exit 1" 1 || ck "AC10 a grammar that keys NOTHING -> UNWIRED naming the hashed count, exit 1" 0
# ...and the state really is the quiet one it claims to be: with the keyed-count assertion removed
# from the checker, this same tree passes every other assertion the arm makes. Proved by running the
# smoke's own three-way by hand and observing a clean, complete, id-preserving merge.
Q=$(mktemp -d); printf -- '- TOOL-001 | base\n' > "$Q/o"
printf -- '- TOOL-001 | base\n- TOOL-002 | ours\n' > "$Q/a"; printf -- '- TOOL-001 | base\n- TOOL-003 | theirs\n' > "$Q/b"
qerr=$(bash $KIT_REL/${LIB}/pyrun.sh $KIT_REL/${MT_KIT}/merge-rows.py "$Q/o" "$Q/a" "$Q/b" x 2>&1 >/dev/null); qrc=$?
qn=0; for i in 001 002 003; do [ "$(grep -c -- "^- TOOL-$i |" "$Q/a")" = 1 ] && qn=$((qn+1)); done
{ [ "$qrc" = 0 ] && [ "$qn" = 3 ] && printf '%s' "$qerr" | grep -q '(0 keyed, 3 hashed)'; } \
  && ck "AC10 the dead grammar still merges cleanly (0 keyed, 3 hashed) — the channel is real and quiet" 1 \
  || ck "AC10 the dead grammar still merges cleanly (0 keyed, 3 hashed) — the channel is real and quiet [rc=$qrc ids=$qn err=$qerr]" 0
rm -rf "$Q"
git checkout -q -- $KIT_REL/${MT_KIT}/id_grammar.py 2>/dev/null || true
if grep -q 'def anchor_at(line, g=None):' $KIT_REL/${MT_KIT}/id_grammar.py; then
  cp "$(src_of "${ROOTPFX}${MT_KIT}/id_grammar.py")" $KIT_REL/${MT_KIT}/id_grammar.py
fi
out=$(chk --check); rc=$?
{ [ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'ok       merge'; } \
  && ck "AC10 restoring the real grammar goes green again" 1 || ck "AC10 restoring the real grammar goes green again" 0

# state 5f — the driver EXITS 0 having written %O over %A, so the rc test passes and only the
# missing-id list can red. No other state reaches that list with a driver that exits 0, so this is
# the arm that holds the one-awk count (TOOL-aBriskPreflight-1 S5). TWO families, so the list's
# family-then-id ORDER is graded too; state 6 below needs the real driver, and reds without it.
cp $KIT_REL/${MT_KIT}/merge-rows.py $KIT_REL/${MT_KIT}/merge-rows.py.away
printf 'import shutil, sys\nshutil.copyfile(sys.argv[1], sys.argv[2])\n' > ${KP}${MT_KIT}/merge-rows.py
cp .memory-tree.conf .memory-tree.conf.away
printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL playbook:PLAY"\n' > .memory-tree.conf
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'cannot merge' \
  && printf '%s' "$out" | grep -qF 'missing or duplicated: TOOL-002 TOOL-003 PLAY-002 PLAY-003 ('; } \
  && ck "AC10 a driver that exits 0 and drops the new rows -> UNWIRED naming every -002 and -003, exit 1" 1 \
  || ck "AC10 a driver that exits 0 and drops the new rows -> UNWIRED naming every -002 and -003, exit 1" 0
mv -f .memory-tree.conf.away .memory-tree.conf
mv -f $KIT_REL/${MT_KIT}/merge-rows.py.away $KIT_REL/${MT_KIT}/merge-rows.py

# state 6 — a value somebody else set is REPORTED and never clobbered (the check_hooks rule)
git config merge.rows.driver 'bash vendor/other-driver.sh %O %A %B %P'
out=$(chk --check); rc=$?
{ [ "$rc" = 1 ] && printf '%s' "$out" | grep -q 'NOT overwriting'; } \
  && ck "AC10 a foreign driver -> UNWIRED, exit 1" 1 || ck "AC10 a foreign driver -> UNWIRED, exit 1" 0
before=$(git config merge.rows.driver); chk --fix >/dev/null; after=$(git config merge.rows.driver)
{ [ "$after" = "$before" ] && [ "$after" != "$WANT" ]; } \
  && ck "AC10 --fix never clobbers a set driver" 1 || ck "AC10 --fix never clobbers a set driver" 0

# state 7 — --session wires the unset case too. Setting a repo-local config is exactly the class of
# act --session exists for; the eol arm's session exemption is not copied because that one rewrites
# file bytes.
n0=$(measure_health_lines --class merge-driver-set)
git config --unset merge.rows.driver
chk --session >/dev/null; rc=$?; got=$(git config merge.rows.driver)
{ [ "$rc" = 0 ] && [ "$got" = "$WANT" ]; } \
  && ck "AC10 --session wires the driver + exit 0" 1 || ck "AC10 --session wires the driver + exit 0" 0
# TOOL-aGraftedHelix-8 AC4, the merge arm: one merge-driver-set line naming the session mode, and a
# second --session over the wired driver appends none.
n1=$(measure_health_lines --class merge-driver-set)
last=$(read_health_lines --class merge-driver-set --last 1 | read_health_detail)
chk --session >/dev/null
n2=$(measure_health_lines --class merge-driver-set)
ck "U8 AC4 --session's merge auto-wire appends one merge-driver-set line, and a second run none" \
   "$([ "$n1" = "$((n0 + 1))" ] && [ "$n2" = "$n1" ] && [ "$last" = "merge.rows.driver · mode session" ] && echo 1 || echo 0)"
cleanup

# AC11 — the `merge=rows` ATTRIBUTE, asserted against THIS repo's REAL tree.
# The attribute is what actually ROUTES a conflict through the driver. Without it git falls back to
# its built-in line merge — the one measured introducing a duplicate id in 147 of 151 historical
# DECISIONS.md conflicts — and nothing said so: deleting both `.gitattributes` lines left every leg
# on the bar green, the driver's own replay test included, because that test writes its OWN
# `.gitattributes` inside a scratch repo and therefore proves the driver works against an attribute
# it invented rather than against this repo's.
#
# WHY THIS FILE and not the driver's replay test: that file owns the driver's BEHAVIOUR over fixtures
# it controls, and every fixture it merges is one it wrote. This file owns whether the wiring in the
# real tree is real — the question every arm above asks — and it already holds `$REPO` for exactly
# that reason. It is also already a gate leg, so the attribute becomes gated without a new leg.
#
# Read through `git check-attr`, never by grepping `.gitattributes`: attributes come from several
# files and git is the only authority on the answer. That is the same rule check_eol and
# check_merge_rows already follow, and the rule the end-to-end merge fixture applies to its own tree.
cd "$REPO"
ATTR_DRV=""; for c in "$ROOT_ABS/$MT_KIT_DIR/merge-rows.py"; do
  [ -f "$c" ] && { ATTR_DRV="$c"; break; }
done
if [ -z "$ATTR_DRV" ]; then
  echo "skip merge-attribute case — the row-keyed driver is not installed in this repo"
else
  MROOT=$(sed -n 's/^[[:space:]]*MEMORY_ROOT=//p' "$REPO/.memory-tree.conf" 2>/dev/null \
          | head -1 | tr -d '"'"'"'\r')
  [ -n "$MROOT" ] || MROOT=memory
  POP=$(git ls-files -- "$MROOT/DECISIONS.md" "$MROOT/backlog/*.md" | grep . || true)
  # POP GUARD. "Every governed index declares merge=rows" is vacuously true over zero of them, and a
  # gate that passes by finding nothing is the failure class this repo catalogues. The population is
  # asserted non-empty FIRST, and it is derived from the conf rather than listed here, so a
  # MEMORY_ROOT rename reds instead of quietly emptying the set.
  n=$(printf '%s\n' "$POP" | grep -c . || true)
  [ "${n:-0}" -ge 2 ] && ck "AC11 the governed indexes exist ($n tracked)" 1 \
                      || ck "AC11 the governed indexes exist ($n tracked)" 0
  BAD=$(printf '%s\n' "$POP" | grep . | git check-attr --stdin merge | grep -v ': merge: rows$' || true)
  if [ -z "$BAD" ]; then
    ck "AC11 every governed index declares merge=rows" 1
  else
    ck "AC11 every governed index declares merge=rows" 0
    printf '     %s\n' "$BAD"
  fi
fi

# AC12 — the PUBLISHED wiring command, DERIVED rather than proof-read.
# The kit README used to publish ONE literal that mixed the two install prefixes, naming a driver
# that exists in NEITHER layout. Configuring it verbatim reproduced the whole failure end to end:
# `can't open file '<prefix>/memory-tree/merge-rows.py'`, git printing `CONFLICT (content)`, and the path
# left holding ours-only content with `grep -c '<<<<<<<'` = 0 and status UU. Nothing gated the
# string, because the only other places the command appears either hand-type the correct one inside a
# fixture or BUILD it at runtime.
#
# So this arm does not proof-read the README. It DERIVES both spellings by running `--fix` in a
# complete fixture of each layout, then requires the README to publish exactly those two and no
# third one. A future prefix change moves the derived strings and reds the doc automatically.
newrepo wired; install_driver "${KP}"
chk --fix >/dev/null; S_TOOLS=$(git config merge.rows.driver 2>/dev/null || true); cleanup
# The ROOT layout's command comes from a checker installed AT the root. The checker finds a kit at
# its own prefix or through the receipt and no longer guesses the root from another prefix
# (TOOL-aRepatriatedFork-24 S8), so a root-layout fixture holds its own root copy of the checker.
newrepo wired; install_driver ""; cp "$SCRIPT" ./check-wiring.sh
bash ./check-wiring.sh --fix >/dev/null 2>&1; S_ROOT=$(git config merge.rows.driver 2>/dev/null || true); cleanup
cd "$REPO"
# LIVENESS, before anything is compared against the doc: two layouts that produced the SAME string,
# or no string at all, would turn the two greps below into one assertion wearing two hats.
{ [ -n "$S_TOOLS" ] && [ -n "$S_ROOT" ] && [ "$S_TOOLS" != "$S_ROOT" ]; } \
  && ck "AC12 the two layouts yield two distinct commands" 1 \
  || ck "AC12 the two layouts yield two distinct commands" 0
# Beside this suite first, the way `src_of` and ATTR_DRV above resolve a kit file, so a `scripts/`
# install finds its own README instead of skipping with a false reason (TOOL-aRepatriatedFork-24 S5).
RDM=""; for c in "$ROOT_ABS/$MT_KIT_DIR/README.md"; do
  [ -f "$c" ] && { RDM="$c"; break; }
done
if [ -z "$RDM" ]; then
  echo "skip README-command case — the memory-tree kit README is not installed in this repo"
else
  # The README spells the command ONCE, with the `<prefix>/` prose token (TOOL-aRepatriatedFork-26
  # S9), so each layout's command is that line with the token read as the fixture's prefix or as
  # nothing. Both must come out equal to what `--fix` derived, or the doc names a third command.
  PUB=$(grep -oE 'bash <prefix>/[A-Za-z0-9_./-]*merge-rows\.sh %O %A %B %P' "$RDM" | head -1)
  { [ -n "$PUB" ] && [ "${PUB//<prefix>\//${KP}}" = "$S_TOOLS" ]; } \
    && ck "AC12 README publishes the ${KP}-prefix command" 1 \
    || ck "AC12 README publishes the ${KP}-prefix command" 0
  { [ -n "$PUB" ] && [ "${PUB//<prefix>\//}" = "$S_ROOT" ]; } \
    && ck "AC12 README publishes the root-prefix command" 1 \
    || ck "AC12 README publishes the root-prefix command" 0
  # ...and NO third spelling. This is the half that fires on a mixed-prefix literal, which is a
  # command both greps above are perfectly happy to coexist with.
  STRAY=$(grep -oE 'bash [A-Za-z0-9_./-]*pyrun\.sh [A-Za-z0-9_./-]*merge-rows\.py %O %A %B %P' "$RDM" \
          | grep -vxF "$S_TOOLS" | grep -vxF "$S_ROOT" || true)
  if [ -z "$STRAY" ]; then
    ck "AC12 README publishes no third, unstartable spelling" 1
  else
    ck "AC12 README publishes no third, unstartable spelling" 0
    printf '     stray: %s\n' "$STRAY"
  fi
fi

# ---- the machine-global /session-kickoff install ------------------------------------------------
# Every arm drives HOME at a scratch dir, so nothing reads or writes the operator's real install.
# The tracked side is faked inside the throwaway repo, which is what makes the adopter arm (AC7)
# reachable at all: an adopter has the install and NO tracked kit source.
skill_fixture() {   # $1=1 to lay a tracked skills/session-kickoff/ into the repo
  FAKEHOME=$(mktemp -d); mkdir -p "$FAKEHOME/.claude/skills/session-kickoff"
  if [ "${1:-0}" = 1 ]; then
    mkdir -p skills/session-kickoff
    printf 'engine\n' > skills/session-kickoff/SKILL.md
    printf 'template\n' > skills/session-kickoff/MANIFEST-TEMPLATE.md
    printf 'checker\n' > skills/session-kickoff/manifest-check.sh
    git add -A >/dev/null 2>&1; git commit -q -m skill
  fi
}
install_engine() {  # $1=SKILL.md body
  printf '%s' "$1" > "$FAKEHOME/.claude/skills/session-kickoff/SKILL.md"
  printf 'template\n'  > "$FAKEHOME/.claude/skills/session-kickoff/MANIFEST-TEMPLATE.md"
  printf 'checker\n'   > "$FAKEHOME/.claude/skills/session-kickoff/manifest-check.sh"
}
skill_run() { HOME="$FAKEHOME" bash "$SCRIPT" --check 2>/dev/null | grep ' skill  ' || true; }

newrepo; skill_fixture 1; rm -rf "$FAKEHOME/.claude/skills/session-kickoff"
out=$(skill_run)
case "$out" in "skip     skill"*"not installed on this machine"*) r=1 ;; *) r=0 ;; esac
ck "AC1 no install on this machine -> skip" "$r"; rm -rf "$FAKEHOME"; cleanup

newrepo; skill_fixture 1; install_engine 'engine
'
out=$(skill_run)
case "$out" in "ok       skill"*"matches tracked"*) r=1 ;; *) r=0 ;; esac
ck "AC3 installed engine matches tracked -> ok" "$r"; rm -rf "$FAKEHOME"; cleanup

newrepo; skill_fixture 1; install_engine 'DIFFERENT
'
out=$(skill_run)
case "$out" in "UNWIRED  skill"*"differs from tracked in: SKILL.md"*) r=1 ;; *) r=0 ;; esac
ck "AC2 installed SKILL.md differs -> UNWIRED naming the file" "$r"
case "$out" in *"Fix:"*) r=1 ;; *) r=0 ;; esac
ck "AC2 the UNWIRED line carries a Fix remedy" "$r"; rm -rf "$FAKEHOME"; cleanup

# AC4 — CRLF on the installed side must NOT read as drift. This is the arm that fails if either half
# of the normalisation is dropped, and the one the repo's own trap says a byte-compare always needs.
newrepo; skill_fixture 1; install_engine 'engine
'
printf 'engine\r\n' > "$FAKEHOME/.claude/skills/session-kickoff/SKILL.md"
out=$(skill_run)
case "$out" in "ok       skill"*) r=1 ;; *) r=0 ;; esac
ck "AC4 a CRLF installed copy is not reported as drift" "$r"; rm -rf "$FAKEHOME"; cleanup

newrepo; skill_fixture 1; install_engine 'engine
'
rm -f "$FAKEHOME/.claude/skills/session-kickoff/manifest-check.sh"
out=$(skill_run)
case "$out" in "UNWIRED  skill"*"missing manifest-check.sh"*) r=1 ;; *) r=0 ;; esac
ck "a shipped file absent from the install -> UNWIRED naming it" "$r"; rm -rf "$FAKEHOME"; cleanup

# A LINKED worktree whose own branch edits the engine, while the install matches the primary
# checkout: a note, never UNWIRED, or a build editing the engine can never re-preflight. And the same
# worktree with the install drifting from the primary too: still UNWIRED.
newrepo; skill_fixture 1; install_engine 'engine
'
# A bare origin with its HEAD set, so the note's merge base resolves (TOOL-aGraftedHelix-36 S6).
SKOR=$(mktemp -d); git init -q --template= --bare "$SKOR"; git -C "$SKOR" symbolic-ref HEAD refs/heads/main
git remote add origin "$SKOR"; git push -q origin main >/dev/null 2>&1
git fetch -q origin >/dev/null 2>&1; git remote set-head origin main >/dev/null 2>&1
SKWT=$(mktemp -d); rmdir "$SKWT"; git worktree add -q -b skbr "$SKWT" >/dev/null 2>&1
( cd "$SKWT" && printf 'edited\n' > skills/session-kickoff/SKILL.md && git commit -q -am edit )
out=$(cd "$SKWT" && skill_run)
case "$out" in "note     skill"*"branch edits the engine in: SKILL.md"*) r=1 ;; *) r=0 ;; esac
ck "a linked worktree's own engine edit, install matching the primary -> note" "$r"
case "$out" in *UNWIRED*) r=0 ;; *) r=1 ;; esac
ck "...and never UNWIRED" "$r"
install_engine 'DIFFERENT
'
out=$(cd "$SKWT" && skill_run)
case "$out" in "UNWIRED  skill"*"differs from tracked in: SKILL.md"*) r=1 ;; *) r=0 ;; esac
ck "the same worktree with the install drifting from the primary too -> UNWIRED" "$r"
# ...with no remote HEAD to take a merge base from, the editing worktree cannot earn its note.
install_engine 'engine
'
git remote set-head origin -d >/dev/null 2>&1
out=$(cd "$SKWT" && skill_run)
case "$out" in "UNWIRED  skill"*"no single remote's HEAD resolves"*) r=1 ;; *) r=0 ;; esac
ck "an engine-editing worktree with no remote HEAD -> UNWIRED" "$r"
git remote set-head origin main >/dev/null 2>&1
# ...and a landing declaration nobody can follow is that line's cause, in place of the pointer's
# (TOOL-aNamedLanding-1); the fetch below puts the tracking ref back.
write_landing_ref origin 'land\nmain\n'
out=$(cd "$SKWT" && skill_run)
case "$out" in *"set-head"*) r=0 ;; "UNWIRED  skill"*".governance/landing-branch at refs/remotes/origin/main does not hold one line"*) r=1 ;; *) r=0 ;; esac
ck "NL1 an engine-editing worktree under a two-line landing declaration -> UNWIRED naming the file" "$r"
# ...and a worktree branched from an origin/main whose engine edit the primary never took, with no
# engine edit of its own, while the install matches the lagging primary: UNWIRED, naming the
# fast-forward. RED with the branch-change condition cut: the lagging worktree read the note.
SKCL=$(mktemp -d); rmdir "$SKCL"; git clone -q "$SKOR" "$SKCL" >/dev/null 2>&1
( cd "$SKCL" \
    && printf 'upstream\n' > skills/session-kickoff/SKILL.md && git commit -q -am upstream && git push -q origin main ) >/dev/null 2>&1
git fetch -q origin >/dev/null 2>&1
SKLG=$(mktemp -d); rmdir "$SKLG"; git worktree add -q -b sklag "$SKLG" origin/main >/dev/null 2>&1
out=$(cd "$SKLG" && skill_run)
case "$out" in "UNWIRED  skill"*"in: SKILL.md"*"pull --ff-only"*) r=1 ;; *) r=0 ;; esac
ck "a worktree off an origin/main the primary lags, no engine edit of its own -> UNWIRED, fast-forward the primary" "$r"
git worktree remove --force "$SKLG" >/dev/null 2>&1
git worktree remove --force "$SKWT" >/dev/null 2>&1; rm -rf "$SKWT" "$SKLG" "$SKCL" "$SKOR" "$FAKEHOME"; cleanup

# AC7 — the adopter shape: the install exists, the repo tracks no kit source. Without this state the
# check is a permanent false alarm in every adopting repo.
newrepo; skill_fixture 0; install_engine 'engine
'
out=$(skill_run)
case "$out" in "skip     skill"*"not adopted in this repo"*) r=1 ;; *) r=0 ;; esac
ck "AC7 install present, kit not adopted here -> skip (not a false alarm)" "$r"; rm -rf "$FAKEHOME"; cleanup

# AC5 — --fix must NOT touch the install. The out-of-repo write is refused by design, so the bytes
# are compared before and after rather than the refusal being argued in prose.
newrepo; skill_fixture 1; install_engine 'DIFFERENT
'
before=$(cat "$FAKEHOME/.claude/skills/session-kickoff/SKILL.md")
HOME="$FAKEHOME" bash "$SCRIPT" --fix >/dev/null 2>&1 || true
after=$(cat "$FAKEHOME/.claude/skills/session-kickoff/SKILL.md")
ck "AC5 --fix leaves the out-of-repo install byte-identical" "$([ "$before" = "$after" ] && echo 1 || echo 0)"
rm -rf "$FAKEHOME"; cleanup

# ---- S4: the settings file is RESOLVED, and an unresolvable one REFUSES (TOOL-dRetiredFork-8) -----
# Three arms, because the three outcomes are three different facts and the defect this unit removes
# was exactly that two of them looked the same. The pre-change script had NO settings file in these
# trees and graded the wiring anyway, reporting ok for every settings-dependent arm.
newrepo
mkdir -p .claude
printf '{"hooks":{}}\n' > .claude/settings.json
out=$(chke --check); ck "S4 in-tree settings resolve and are reported" \
  "$(printf '%s' "$out" | grep -qF 'settings  — resolved' && echo 1 || echo 0)"
ck "S4 an in-tree file is reported as INSIDE the root" \
  "$(printf '%s' "$out" | grep -qF '(inside the repo root)' && echo 1 || echo 0)"

# OUT OF TREE: reported, never failed. This is the layout at least one adopter runs deliberately,
# and it is also the shape in which the hardcoded path silently graded nothing.
OOTS=$(mktemp -d); printf '{"hooks":{}}\n' > "$OOTS/settings.json"
out=$(GOV_SETTINGS_JSON="$OOTS/settings.json" chke --check)
ck "S4 an out-of-tree settings file is REPORTED, not failed" \
  "$(printf '%s' "$out" | grep -qF 'OUTSIDE the repo root' && echo 1 || echo 0)"
ck "S4 ...and the wiring is still graded" \
  "$(printf '%s' "$out" | grep -qE '^(ok|UNWIRED|note) +(hooks|spawn|scratch|recall|merge)' && echo 1 || echo 0)"

# UNRESOLVABLE: a REFUSAL, not a non-match. An empty string here is what let every arm pass by
# absence, so this is the arm the whole unit exists for.
rm -f .claude/settings.json
# NOT exit 2. The refusal belongs to the ARMS that need the file, not to the run: a repo with no
# settings file is legal and its hooks, skills and eol wiring must still be graded. Measured: an
# eager whole-run refusal killed 45 of 76 arms, not one of which was about settings. What the
# refusal buys is that no arm reads "no file" as "nothing to check".
chk --check >/dev/null 2>&1; rc=$?
ck "S4 no settings file -> non-zero, the run still grading" "$([ "$rc" != 0 ] && echo 1 || echo 0)"
out=$(chke --check)
ck "S4 ...and the run names the failed resolution" \
  "$(printf '%s' "$out" | grep -qF 'no settings file resolved' && echo 1 || echo 0)"
# THE ARM NEEDS AN ADOPTED KIT. With no kit installed every settings arm reports `skip — not
# adopted`, which is correct and says nothing about this unit; the false-green case is a kit
# that IS installed while the settings file cannot be found.
seed_spawn_guard "${KP}${ROLES}"
out=$(chke --check)
ck "S4 an ADOPTED kit with no settings file says UNWIRED, not ok" \
  "$(printf '%s' "$out" | grep -qE '^UNWIRED +spawn' && echo 1 || echo 0)"

# A DECLARED path that is not there is also a refusal, never a silent fallthrough to the preference
# rung — resolving a DIFFERENT file than the operator named would make every arm confidently wrong.
chk --check >/dev/null 2>&1 || true
out=$(GOV_SETTINGS_JSON="$OOTS/nope.json" chke --check)
ck "S4 a declared path that is absent does NOT fall back to the rung" \
  "$(printf '%s' "$out" | grep -qF 'which is not a file' && echo 1 || echo 0)"
rm -rf "$OOTS"; cleanup

# ---- TOOL-aWeldedTribunal-7: WHICH HOOK WILL ACTUALLY RUN --------------------------------------
# The shared `core.hooksPath` applies unless a worktree's config.worktree sets its own, and the
# value in effect decides which hook files run: an ABSOLUTE value runs the hooks of the checkout it
# names, the relative `.githooks` check-wiring writes runs each worktree's own — so under an
# absolute value a sibling checkout supplies the hook that gates
# your push. The check REPORTS that as a `note` and must never gate on it: `unwired` decides this
# script's exit code and `.unattended.conf` makes `--check` an unattended run's precondition, so an
# UNWIRED line would refuse every unattended run whenever another checkout moved.
#
# ARMS PER HOOK AND PER STATE, derived from the same list the check walks, so a third hook added to
# `GOV_WIRING_HOOKS` arrives with its arms demanded rather than remembered.
newrepo
printf '#!/bin/sh\nexit 0\n' > .githooks/pre-push; chmod +x .githooks/pre-push
git add -A; git commit -q -m "track both hooks"
OOT=$(mktemp -d); cp .githooks/pre-commit .githooks/pre-push "$OOT/"
git config core.hooksPath "$OOT"
out=$(bash "$SCRIPT" --check 2>&1); rc=$?
ck "hooks: identical blobs report no divergence" \
   "$([ "$(printf '%s' "$out" | grep -c 'DIVERGES')" = 0 ] && [ "$rc" = 0 ] && echo 1 || echo 0)"
printf '# planted\n' >> "$OOT/pre-push"
out=$(bash "$SCRIPT" --check 2>&1); rc=$?
ck "hooks: a diverging pre-push is REPORTED, naming both blobs" \
   "$(printf '%s' "$out" | grep -q 'pre-push DIVERGES' && echo 1 || echo 0)"
# THE ONE THAT CARRIES THE FORK RESOLUTION. A report that changes the exit code is the option the
# spec vetoed, shipped under the accepted option's name.
ck "hooks: a divergence does NOT gate — --check still exits 0" "$([ "$rc" = 0 ] && echo 1 || echo 0)"
printf '# planted\n' >> "$OOT/pre-commit"
out=$(bash "$SCRIPT" --check 2>&1); rc=$?
ck "hooks: the pre-commit half is reported too" \
   "$(printf '%s' "$out" | grep -q 'pre-commit DIVERGES' && echo 1 || echo 0)"
ck "hooks: two divergences still exit 0" "$([ "$rc" = 0 ] && echo 1 || echo 0)"
# TOOL-dDerivedDocket-9 — THE THIRD HOOK. `commit-msg` carries hygiene check 26 at the moment
# a merge is CONCLUDED, so a sibling checkout supplying somebody else's copy of it is exactly
# the divergence this check exists to report — and until `commit-msg` joined
# `GOV_WIRING_HOOKS` it could never report one. A FIXTURE arm, because an adopter's hook
# population is theirs; the both-ways comparison against THIS repo's tracked hooks lives in
# the memory-tree kit's transition-audit suite, which is gov-only.
printf '#!/bin/sh\nexit 0\n' > .githooks/commit-msg; chmod +x .githooks/commit-msg
git add -A; git commit -q -m "track the commit-msg hook"
cp .githooks/commit-msg "$OOT/"
out=$(bash "$SCRIPT" --check 2>&1)
ck "hooks: an identical commit-msg reports no divergence" \
   "$(printf '%s' "$out" | grep -q 'commit-msg DIVERGES' && echo 0 || echo 1)"
printf '# planted\n' >> "$OOT/commit-msg"
out=$(bash "$SCRIPT" --check 2>&1); rc=$?
ck "hooks: a diverging commit-msg is REPORTED" \
   "$(printf '%s' "$out" | grep -q 'commit-msg DIVERGES' && echo 1 || echo 0)"
ck "hooks: the commit-msg divergence does not gate either" "$([ "$rc" = 0 ] && echo 1 || echo 0)"
rm -f "$OOT/pre-push"
out=$(bash "$SCRIPT" --check 2>&1)
ck "hooks: an unreadable side is UNKNOWN, never ok" \
   "$(printf '%s' "$out" | grep -q 'pre-push: UNKNOWN' && echo 1 || echo 0)"
cleanup
# A hook this tree does not TRACK is a SKIP. An adopter owning its own pre-commit and shipping no
# pre-push must not acquire a permanent finding it has no action to clear.
newrepo
OOT=$(mktemp -d); cp .githooks/pre-commit "$OOT/"
git config core.hooksPath "$OOT"
out=$(bash "$SCRIPT" --check 2>&1); rc=$?
ck "hooks: an untracked hook announces a skip" \
   "$(printf '%s' "$out" | grep -q 'pre-push is not tracked here' && echo 1 || echo 0)"
ck "hooks: a tracked-pre-commit-only adopter still exits 0" "$([ "$rc" = 0 ] && echo 1 || echo 0)"
cleanup

# TOOL-cMendedVintage-3 — THE INSTALL PREFIX IS DERIVED, and the ROOT install was the one case the
# derivation could not reach. The `.git` boundary walk appended `basename "$_p"` to KIT_REL BEFORE it
# tested the PARENT for `.git`, so `$_p` was never tested as the repo root: a root install walked
# past the repository to the filesystem root and handed every rung a prefix of directories ABOVE the
# tree. Measured RED against base 859daa67 with these three arms — the probe path read
# `at c/Temp/kw3/repo/hooks/`, and with the guard actually shipped the arm still printed
# `skip — not adopted` over it. The two-segment arm is the CONTROL: it is the case every other rung
# in the file already depends on, and the reorder had to leave it exactly where it was. It is green
# on BOTH sides of the fix, which is what makes the other two mean something.
newrepo
cp "$SCRIPT" ./check-wiring.sh
mkdir -p scripts/gov; cp "$SCRIPT" scripts/gov/check-wiring.sh
git add -A; git commit -q -m "installs at the root and at a two-segment prefix"
out=$(bash ./check-wiring.sh --check 2>&1)
ck "prefix: a ROOT install probes the spawn guard at 'roles/', carrying no prefix segment" \
   "$(printf '%s' "$out" | grep -q 'and none at roles/)' && echo 1 || echo 0)"
out=$(bash ./scripts/gov/check-wiring.sh --check 2>&1)
ck "prefix: a two-segment install still carries both segments" \
   "$(printf '%s' "$out" | grep -q 'and none at scripts/gov/roles/)' && echo 1 || echo 0)"
# THE SECURITY SHAPE, which the path string on its own does not show: with the hook actually THERE, a
# root install reported the fan-out guard as not adopted. A skip that reads as a pass, over the one
# arm in this file where a false skip has a security shape.
seed_spawn_guard "./${ROOTPFX}${ROLES}"
git add -A; git commit -q -m "ship the spawn guard at the root install"
out=$(bash ./check-wiring.sh --check 2>&1)
ck "prefix: a ROOT install FINDS a shipped spawn guard instead of skipping it" \
   "$(printf '%s' "$out" | grep -q 'UNWIRED  spawn' && echo 1 || echo 0)"
# TOOL-cMendedVintage-4 — AND THE REMEDY IT PRINTS HAS TO BE RUNNABLE WHERE IT IS PRINTED. `SMERGE`
# used to fall back to a hardcoded `<prefix>/` prefix, so an install at any other prefix with no merger
# beside it handed the operator a command naming a file their tree does not contain. The two-segment
# install is the discriminating one: the old spelling and the new differ in both directions here, so
# the second assertion is not a restatement of the first — it reds if the literal comes back beside
# a derived one. No merger is installed anywhere in this fixture, which is the fallback's own case.
# That second pattern deliberately stops before the extension: spelled whole it would be a carried
# `<prefix>/` literal in this file's own bytes, which the install-prefix ban reds on with no waiver to
# take. Truncated it still matches the dead spelling and nothing else. Do not "complete" it.
seed_spawn_guard "scripts/gov/$ROLES"
git add -A; git commit -q -m "ship the spawn guard at the two-segment install"
out=$(bash ./scripts/gov/check-wiring.sh --check 2>&1)
ck "prefix: the spawn guard's remedy names the INSTALL PREFIX's merger" \
   "$(printf '%s' "$out" | grep -q 'scripts/gov/settings-merge.py' && echo 1 || echo 0)"
ck "prefix: no remedy in that install still names the dead ${KP} merger" \
   "$(printf '%s' "$out" | grep -q ''"${KP}settings-merge"'' && echo 0 || echo 1)"
cleanup

# ---- closing review round 1 M6 (TOOL-aRepatriatedFork-46): NO PYTHON, AND THE HOOK IS THERE ------
# This runs as a SessionStart hook on a host that may have no python. The probe rung went through the
# python resolver and was simply lost without one, so the hook's arm printed `not adopted` over a
# hook that sat beside the checker, naming a place nothing had probed. Every launcher name is
# shadowed by a stub that exits non-zero, the way the Microsoft Store stub does.
newrepo
OOT=$(mktemp -d)
for _n in python3 python py; do printf '#!/bin/sh\nexit 9\n' > "$OOT/$_n"; chmod +x "$OOT/$_n"; done
mkdir -p "./${KP}$HOOKS"; cp "$SCRIPT" "./${KP}check-wiring.sh"; seed_spawn_guard "./${KP}$ROLES"
git add -A; git commit -q -m "a shipped spawn guard, and no usable python"
out=$(PATH="$OOT:$PATH" GOV_PYTHON= bash "./${KP}check-wiring.sh" --check 2>&1)
ck "M6 with no usable python the probe rung still finds a shipped spawn guard" \
   "$(printf '%s' "$out" | grep -q 'UNWIRED  spawn' && ! printf '%s' "$out" | grep -q 'skip     spawn' && echo 1 || echo 0)"
cleanup

# ---- Check T: local branches that still owe a backlog relocation (TOOL-dDerivedDocket-13) -------
# The fixture below publishes a bare origin and observes `origin/HEAD`, so an ambient
# GOV_DEFAULT_BRANCH is machine state that changes what it measures: the inventory's own
# resolver REFUSES when the declared name disagrees with the observed default.
unset GOV_DEFAULT_BRANCH
# The step is REPORT-ONLY by construction: `unwired` decides this script's exit code and
# `.unattended.conf` makes `--check` an unattended run's precondition, so a straggler reported as
# UNWIRED would refuse every unattended run on this node for a branch somebody else owns. These arms
# hold that severity, the mode gate in front of it, and the fact that it names the branch at all.
seed_relocation_kit() { # $1 = install prefix ("" here, the copy-installed adopter layout)
  local p="$1" rel src
  for rel in "${ROOTPFX}${MT_KIT}" "${ROOTPFX}${LIB}"; do
    src=$(src_of "$rel")
    [ -n "$src" ] || { ck "seed_relocation_kit: $rel is not installed in $REPO" 0; return 1; }
    cp -r "$src" "${p}${rel}"
  done
  rm -rf "${p}${ROOTPFX}${MT_KIT}/__pycache__"
}
# A SHARDS-mode tree first: the step must be silent about stragglers where no branch can be one.
newrepo
seed_relocation_kit "" || true
mkdir -p memory/backlog memory/builds/aSeed
printf 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nROTATION_MODE="cut"\nBACKLOG_MODE="shards"\n' > .memory-tree.conf
printf '# the seed build\n' > memory/builds/aSeed/README.md
printf '# decisions\n\n- TOOL-aSeed-9 - a decision\n' > memory/DECISIONS.md
printf '# TOOL backlog\n\n- TOOL-aSeed-1 - the first ask\n' > memory/backlog/TOOL.md
printf '__pycache__/\n' > .gitignore
git add -A; git commit -q -m "a shards-mode memory tree"
out=$(chke --session)
ck "straggler: a shards-mode tree reports no straggler line" \
   "$(printf '%s' "$out" | grep -q '^note     straggler' && echo 0 || echo 1)"
ck "straggler: and says which condition held it back" \
   "$(printf '%s' "$out" | grep -q "^skip     straggler — BACKLOG_MODE is not 'builds'" && echo 1 || echo 0)"
# Now the flip, a bare origin so the default branch is OBSERVABLE, and one local straggler.
git checkout -q -b strag
printf '# TOOL backlog\n\n- TOOL-aSeed-1 - the first ask, REWORDED by the straggler\n' > memory/backlog/TOOL.md
git commit -q -am "the straggler edits a row"
git checkout -q main
printf 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nROTATION_MODE="cut"\nBACKLOG_MODE="builds"\n' > .memory-tree.conf
mkdir -p memory/builds/aFlip
printf '# aFlip\n\n## Asks\n\n## Dispositions\n' > memory/builds/aFlip/BACKLOG.md
git add -A; git commit -q -m "flip to builds"
OOT=$(mktemp -d); git init -q --template= --bare -b main "$OOT/origin.git"
git remote add origin "$OOT/origin.git"; git push -q origin main
git remote set-head origin -a >/dev/null 2>&1
out=$(chke --session); rc=$?
ck "straggler: --session exits 0 over a tree holding one" "$([ "$rc" = 0 ] && echo 1 || echo 0)"
ck "straggler: exactly one note line" \
   "$([ "$(printf '%s\n' "$out" | grep -c '^note     straggler')" = 1 ] && echo 1 || echo 0)"
ck "straggler: and it names the branch" \
   "$(printf '%s' "$out" | grep -q 'refs/heads/strag' && echo 1 || echo 0)"
# UNDER --check THE SEVERITY IS UNCHANGED AND THE EXIT IGNORES IT. This is the load-bearing arm:
# anything reading a non-zero exit as a refusal must not learn about stragglers that way.
out=$(chke --check); rc=$?
ck "straggler: --check reports it at note severity, never UNWIRED" \
   "$(printf '%s' "$out" | grep -q '^UNWIRED  straggler' && echo 0 || echo 1)"
ck "straggler: --check still names it" \
   "$(printf '%s' "$out" | grep -q '^note     straggler' && echo 1 || echo 0)"
ck "straggler: and the straggler alone does not decide the exit" \
   "$([ "$rc" = 0 ] && echo 1 || echo 0)"
# ONE CONF GRAMMAR (closing diff review round 1, F6): the step's mode read and the kit's own
# `tree_lib.parse_conf` agree over every legal spelling of the flip. The step's answer is read off its
# own line, and an answer that is neither the mode skip nor a straggler line is its own value, so a
# step that printed nothing cannot agree. The pipeline this step used read the commented and the
# exported spellings as not flipped and skipped a flipped tree.
cat > "$D/.git/mode-kit.py" <<'PYEOF'
import sys

sys.path.insert(0, sys.argv[1])
import tree_lib  # noqa: E402  the kit's ONE conf parser

with open(".memory-tree.conf", encoding="utf-8", newline="") as fh:
    conf = tree_lib.parse_conf(fh.read(), {})
sys.stdout.write("builds" if conf.get("BACKLOG_MODE") == "builds" else "not-builds")
PYEOF
for spell in 'absent|' 'blank|BACKLOG_MODE=""' 'quoted|BACKLOG_MODE="builds"' \
             'commented|BACKLOG_MODE=builds   # flipped by the switch-over' \
             'exported|export BACKLOG_MODE=builds' "single|BACKLOG_MODE='builds'" \
             'quoted-commented|BACKLOG_MODE="builds"  # flipped'; do
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nROTATION_MODE="cut"\n%s\n' "${spell#*|}" > .memory-tree.conf
  kitmode=$("$py" "$D/.git/mode-kit.py" "$D/memory-tree" 2>&1)
  out=$(chke --session)
  if printf '%s' "$out" | grep -q "^skip     straggler — BACKLOG_MODE is not 'builds'"; then shmode=not-builds
  elif printf '%s' "$out" | grep -qE '^(note|ok) +straggler '; then shmode=builds
  else shmode="no straggler line"; fi
  ck "straggler F6: the '${spell%%|*}' spelling reads '$kitmode' to the kit's parser and '$shmode' to the step" \
     "$([ "$shmode" = "$kitmode" ] && echo 1 || echo 0)"
done
rm -f "$D/.git/mode-kit.py"
cleanup

# ---- TOOL-aBriskPreflight-2 AC9: the launcher is resolved ONCE, and a run with none still probes ----
# Every arm that needs python reads `PY_OK`, set beside `PY`, instead of RUNNING the candidates again.
# Every launcher name is shadowed by a stub that exits 9 and GOV_PYTHON names a fourth, so a memo that
# read a launcher as resolved hands a stub to the kit resolver and to the straggler inventory: the
# spawn arm then skips a hook that is there, and the straggler line names an exit status. The
# engine is a stub too, because a run with no python stops before it starts it.
newrepo
OOT=$(mktemp -d)
for _n in python3 python py gov-py; do printf '#!/bin/sh\nexit 9\n' > "$OOT/$_n"; chmod +x "$OOT/$_n"; done
mkdir -p "./${KP}$HOOKS" "./${KP}${MT_KIT}"; cp "$SCRIPT" "./${KP}check-wiring.sh"; seed_spawn_guard "./${KP}$ROLES"
printf '# a stub engine\n' > "${KP}${MT_KIT}/migrate_backlog.py"
printf 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nROTATION_MODE="cut"\nBACKLOG_MODE="builds"\n' > .memory-tree.conf
git add -A; git commit -q -m "no usable python, and a builds-mode memory tree"
out=$(PATH="$OOT:$PATH" GOV_PYTHON="$OOT/gov-py" bash "./${KP}check-wiring.sh" --check 2>"$OOT/err")
ck "BP2 AC9 no launcher runs -> stderr carries the resolver's bash-probe note" \
   "$(grep -q '^note     resolver  — no usable python' "$OOT/err" && echo 1 || echo 0)"
ck "BP2 AC9 ...stdout says the straggler inventory did not run" \
   "$(printf '%s' "$out" | grep -q '^note     straggler — no usable python launcher resolved' && echo 1 || echo 0)"
ck "BP2 AC9 ...and the bash probe rung still finds the shipped spawn guard" \
   "$(printf '%s' "$out" | grep -q '^UNWIRED  spawn' && ! printf '%s' "$out" | grep -q '^skip     spawn' && echo 1 || echo 0)"
cleanup

# ---- TOOL-aBriskPreflight-2 AC12: KIT_FILE_PAIRS lists every pair a call site passes -----------------
# A pair the list lacks still resolves, through a python start of its own, so a stale list is slower
# and never wrong — which is why nothing but this comparison would ever see it go stale. The literal
# pairs are the two words after each `resolve_kit_file` outside a comment.
_kfp='FNR == NR { if (sub(/^KIT_FILE_PAIRS=\(/, "")) { sub(/\).*$/, ""); n = split($0, w, " "); for (i = 1; i < n; i += 2) have[w[i] " " w[i+1]] = 1 }; next }
  /^[[:space:]]*#/ { next }
  { s = $0; while (match(s, /resolve_kit_file [A-Za-z0-9_.-]+ [A-Za-z0-9_.-]+/)) { p = substr(s, RSTART + 17, RLENGTH - 17); print ((p in have) ? "listed " : "unlisted ") p; s = substr(s, RSTART + RLENGTH) } }'
_pairs=$(awk "$_kfp" "$SCRIPT" "$SCRIPT")
ck "BP2 AC12 every literal pair a resolve_kit_file call site passes is in KIT_FILE_PAIRS" \
   "$([ -n "$_pairs" ] && ! printf '%s\n' "$_pairs" | grep -q '^unlisted ' && echo 1 || echo 0)"
_kfd=$(mktemp -d)
sed '/^KIT_FILE_PAIRS=(/s/ memory-tree merge-rows\.py//' "$SCRIPT" > "$_kfd/cw.sh"
ck "BP2 AC12 LIVENESS ...and with one pair taken out of the list, the comparison names it" \
   "$(awk "$_kfp" "$_kfd/cw.sh" "$_kfd/cw.sh" | grep -qx 'unlisted memory-tree merge-rows.py' && echo 1 || echo 0)"
rm -rf "$_kfd"

# ---- TOOL-dFairHearing-16 AC9: the review kit's spec-audit opt-in pack, graded by the shared loop ----
# Rule 0 left the agent limit hook for the review kit's spec-audit-optin.js, wired through its fragment, and the
# scratch arm's per-fragment grading is the one function both arms call. The pack is a row of the table at
# the target root (TOOL-dWellOiledMachine-993 S3), so the break is that row: a shared clone of THIS tree
# whose table lacks the spec-audit-optin row must read UNWIRED naming the pack, and the tree itself must
# read the pack ok, so the arm cannot pass on a checker that reds every pack or none.
_sao=$(mktemp -d)
git clone -q --shared "$ROOT_ABS" "$_sao/c" 2>/dev/null
"$py" -c 'import json,sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
d["events"] = {ev: [r for r in rs if r.get("name") != "spec-audit-optin"] for ev, rs in d["events"].items()}
json.dump(d, open(p, "w", encoding="utf-8"), indent=2)' "$_sao/c/.claude/hook-packs.json" 2>/dev/null
out=$(cd "$_sao/c" && bash "$SCRIPT" --check 2>/dev/null)
_re=$'(^|\n)UNWIRED  spec-audit — [^\n]*spec-audit-optin\\.js'
_hit=0; [[ $out =~ $_re ]] && _hit=1
ck "FH16 AC9 the pack's row removed from a shared clone's root table -> UNWIRED naming spec-audit-optin.js" "$_hit"
out=$(cd "$ROOT_ABS" && bash "$SCRIPT" --check 2>/dev/null)
_re=$'(^|\n)ok       spec-audit — PreToolUse entry'
_hit=0; [[ $out =~ $_re ]] && _hit=1
ck "FH16 AC9 LIVENESS ...and over the tree's own settings the pack reads ok" "$_hit"
rm -rf "$_sao"

# ---- TOOL-aRepatriatedFork-19: the install RECEIPT is the first rung -----------------------------
# An adopter that homes a kit somewhere no probe spells — the merge driver flat under `scripts/`, the
# recall kit at `scripts/recall/`, the scratch guard in `.claude/hooks/` — got `skip … not adopted`
# over a kit that was installed and wired. The receipt records where every file landed, and these
# arms put each kit ONLY where the receipt says, so a probe cannot be what finds it. The receipt is
# written with the writer's own call, `json.dumps(indent=2)`, and every `source` carries a head that
# is not gov's tool root: the join is on the trailing `<kit-home>/<file>`, and a reader keyed on the
# whole source would miss here exactly as it would at an adopter.
write_receipt() { # <path>=<kit-home/file> ... -> .governance/install.json in the cwd
  mkdir -p .governance
  "$py" -c 'import json, sys
rows = [{"path": a.split("=", 1)[0], "role": "engine", "kit": "fixture", "source": "upstream/" + a.split("=", 1)[1]} for a in sys.argv[1:]]
open(".governance/install.json", "w", newline="\n").write(json.dumps({"schema": 3, "prefix": "scripts", "files": rows}, indent=2) + "\n")' "$@"
}
if [ -f "$SMERGE" ] && [ -f "$SGFRAG" ] && [ -n "$FRAG" ]; then
  newrepo wired   # isolate: hooks wired, so only the arms under test move
  mkdir -p scripts/memory-recall scripts/recall .claude/hooks memory/backlog ${KIT_REL:-.}
  _flat="${ROOTPFX}${MT_KIT}/merge-rows.py ${ROOTPFX}${MT_KIT}/merge-rows.sh"  # src_of keys under the tool root; the scratch repo lays them FLAT under scripts/, where no probe looks
  for rel in $_flat; do cp "$(src_of "$rel")" "scripts/${rel#*/}"; done
  seed_driver_kit scripts   # FLAT as well: the driver imports its siblings, its grammar included, from its own directory
  printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n' > .memory-tree.conf
  printf '# tooling backlog\n\n- TOOL-001 | a landed row, so the family harvest has a population\n' > memory/backlog/TOOL.md
  printf 'memory/backlog/*.md merge=rows\n' > .gitattributes
  cp "$SGFRAG" .claude/hooks/scratch-guard.fragment.json; printf '// stub\n' > .claude/hooks/scratch-guard.js
  cp "$FRAG" scripts/recall/recall-opened.fragment.json; printf '// stub\n' > scripts/recall/recall-opened.js
  cp "$SMERGE" ${KP}settings-merge.py; seed_runtime_kit "./${KIT_REL:-.}"
  _rows="scripts/merge-rows.py=${ROOTPFX}${MT_KIT}/merge-rows.py scripts/merge-rows.sh=${ROOTPFX}${MT_KIT}/merge-rows.sh"  # receipt source suffixes, the join key, not install paths
  _rows="$_rows .claude/hooks/scratch-guard.fragment.json=${ROOTPFX}${HOOKS}/scratch-guard.fragment.json"  # receipt source suffix, the join key, not an install path
  _rows="$_rows scripts/recall/recall-opened.fragment.json=${ROOTPFX}${MEMORY_RECALL}/recall-opened.fragment.json"  # receipt source suffix, the join key, not an install path
  write_receipt $_rows
  "$py" ${KP}settings-merge.py --fragment .claude/hooks/scratch-guard.fragment.json >/dev/null 2>&1
  "$py" ${KP}settings-merge.py --fragment scripts/recall/recall-opened.fragment.json >/dev/null 2>&1
  git add -A; git commit -q -m receipted

  # AC1 — the flat driver is FOUND through its receipt row, and --fix wires the launcher beside it.
  # The second half is the positive artifact: `FIXED` is reachable only after the no-op three-way
  # ran, so the arm proves the driver it found is the one that merges, not merely a line that moved.
  out=$(chk --check)
  line=$(printf '%s\n' "$out" | grep -E '^[A-Za-z]+ +merge ' || true)
  ck "U19 AC1 a receipted flat merge driver is found, not skipped as not adopted" \
     "$([ -n "$line" ] && ! printf '%s' "$line" | grep -q 'not adopted' && echo 1 || echo 0)"
  chk --fix >/dev/null; got=$(git config merge.rows.driver 2>/dev/null || true)
  ck "U19 AC1 ...and --fix wires the flat driver's own launcher" \
     "$([ "$got" = "bash scripts/merge-rows.sh %O %A %B %P" ] && echo 1 || echo 0)"

  # AC2 — the scratch guard receipted into .claude/hooks/, and the recall kit homed at scripts/recall/.
  out=$(chk --check)
  ck "U19 AC2 a receipted, wired scratch guard reads ok" \
     "$(printf '%s' "$out" | grep -q '^ok       scratch' && echo 1 || echo 0)"
  ck "U19 AC2 a receipted, wired recall hook at a renamed kit dir reads ok" \
     "$(printf '%s' "$out" | grep -q '^ok       recall' && echo 1 || echo 0)"

  # S5 parity — the awk rung and the canonical Python reader answer one receipt identically. The
  # Python side is the `resolve_kit_dir` the memory-tree kit carries inline, in `backlog.py` since
  # PLAY-dOrderedCharter-18 took it out of the merge driver (TOOL-dMendedShelf-3), so this compares
  # against the reader that ships rather than a third spelling of it. Each answer must be NON-EMPTY:
  # two readers agreeing on nothing is the vacuous pass this repo refuses.
  eval "$(sed -n '/^resolve_receipt_path() {/,/^}/p' "$SCRIPT")"
  for pair in memory-tree:merge-rows.py hooks:scratch-guard.fragment.json memory-recall:recall-opened.fragment.json; do
    h=${pair%%:*}; a=${pair#*:}
    sh_ans=$(resolve_receipt_path "$h" "$a"); sh_ans=${sh_ans%/*}
    py_ans=$("$py" -c 'import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location("backlog", "scripts/backlog.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print(m.resolve_kit_dir(sys.argv[1], sys.argv[2], ".").relative_to(pathlib.Path(".").resolve()).as_posix())' "$h" "$a" 2>/dev/null | tr -d '\r')
    ck "U19 S5 resolve_receipt_path and resolve_kit_dir agree on $h/$a ($sh_ans)" \
       "$([ -n "$sh_ans" ] && [ "$sh_ans" = "$py_ans" ] && echo 1 || echo 0)"
  done

  # AC4 — the receipt names the driver and the file is gone: still a skip (a missing installed file
  # is the receipt leg's red), but one that names the row and the path instead of "not adopted".
  rm -f scripts/merge-rows.py
  _miss_row="install.json row for ${ROOTPFX}${MT_KIT}/merge-rows.py names scripts/merge-rows.py, which is absent"  # the receipt key the checker prints, not a path
  out=$(chk --check)
  line=$(printf '%s\n' "$out" | grep -E '^skip +merge ' || true)
  ck "U19 AC4 a receipted-but-missing driver skips naming the receipt and the path" \
     "$(printf '%s' "$line" | grep -qF "$_miss_row" && echo 1 || echo 0)"
  cleanup
else
  echo "skip receipt cases — settings-merge.py, scratch-guard.fragment.json or recall-opened.fragment.json not found"
fi

# ---- merge-2 skeptic F4: the STRAGGLER arm takes the receipt rung too ------------------------------
# It auto-merged without it, the one arm left finding its kit file by gov's layout alone, so an engine
# homed where no probe spells it read `not installed here` over an installed kit. The engine sits ONLY
# where the receipt says. Whether it then RUNS in this bare fixture is not this arm's question, so the
# first arm asserts only that the line stops calling it missing. Observed RED against the arm without
# the rung, on a scratch copy.
_tk=memory-tree; _te=migrate_backlog.py
if [ -n "$(src_of "$_tk/$_te")" ]; then
  newrepo; mkdir -p scripts
  cp "$(src_of "$_tk/$_te")" "scripts/$_te"
  write_receipt "scripts/$_te=$_tk/$_te"
  printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\nBACKLOG_MODE="builds"\n' > .memory-tree.conf
  git add -A; git commit -q -m "a receipted straggler engine"
  line=$(chk --check | grep -E '^[A-Za-z]+ +straggler ' || true)
  ck "F4 a receipted straggler engine is found, not skipped as not installed" \
     "$([ -n "$line" ] && ! printf '%s' "$line" | grep -q 'is not installed here' && echo 1 || echo 0)"
  rm -f "scripts/$_te"
  line=$(chk --check | grep -E '^skip +straggler ' || true)
  ck "F4 ...and a receipted-but-missing engine skips naming the receipt row and the path" \
     "$(printf '%s' "$line" | grep -qF "install.json row for $_tk/$_te names scripts/$_te, which is absent" && echo 1 || echo 0)"
  cleanup
else
  echo "skip F4 straggler receipt cases — no $_te beside this suite"
fi

# AC5 — the eol arm's SECOND named glob: a tracked, pinned `.claude/workflows/*.js` holding CR bytes
# is named. The bound half rides along: a pinned `.claude/hooks/*.js` with the same CR bytes is NOT,
# because the population is two named globs and never "every eol=lf path under .claude/".
newrepo wired
mkdir -p .claude/skills/y .claude/workflows .claude/hooks
printf '.claude/skills/**/*.md eol=lf\n.claude/workflows/*.js eol=lf\n.claude/hooks/*.js eol=lf\n' > .gitattributes
printf 'a\nb\n' > .claude/skills/y/SKILL.md
printf 'x;\n' > .claude/workflows/harness.js
printf 'x;\n' > .claude/hooks/other.js
git add -A; git commit -q -m pins
printf 'x;\r\n' > .claude/workflows/harness.js
printf 'x;\r\n' > .claude/hooks/other.js
out=$(chk --check); rc=$?
ck "U19 AC5 a CR-carrying pinned workflow script is named by the eol arm" \
   "$([ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'note     eol       — .claude/workflows/harness.js' && echo 1 || echo 0)"
ck "U19 AC5 ...and a pinned .claude/ file outside both globs is not" \
   "$(printf '%s' "$out" | grep -q 'other.js' && echo 0 || echo 1)"
cleanup

# U22 AC3 — the merge=ours arm. git ships `ours` as a strategy, not a driver, so the attribute alone
# falls back to a text merge; the arm names the unset driver, wires `true` under --fix and --session,
# and never overwrites a value somebody else set. The baseline rc is 0 (hooks wired, no other kit
# adopted), so each rc=1 below is this arm's own. Global and system config are cut off for the arm:
# git reads `merge.ours.driver` from them too, so a node that set it globally would make "unset"
# unreachable here and red the arm for the machine's reasons.
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
newrepo wired
mkdir -p memory; printf 'x\n' > memory/LIVE.md
out=$(chk --check); rc=$?
ck "U22 AC3 no path declares merge=ours -> skip, exit 0" \
   "$([ "$rc" = 0 ] && printf '%s' "$out" | grep -q 'skip     merge     — merge=ours is declared on no tracked path' && echo 1 || echo 0)"
printf 'memory/LIVE.md merge=ours\n' > .gitattributes
git add -A; git commit -q -m ours
out=$(chk --check); rc=$?
ck "U22 AC3 merge=ours with the driver unset -> UNWIRED naming merge.ours.driver, exit 1" \
   "$([ "$rc" = 1 ] && printf '%s' "$out" | grep -q '^UNWIRED  merge     — .*merge\.ours\.driver is unset' && echo 1 || echo 0)"
chk --fix >/dev/null; got=$(git config merge.ours.driver 2>/dev/null || true); out=$(chk --check); rc=$?
ck "U22 AC3 ...--fix sets it to true, and the re-check is ok, exit 0" \
   "$([ "$got" = true ] && [ "$rc" = 0 ] && printf '%s' "$out" | grep -q '^ok       merge     — merge.ours.driver wired' && echo 1 || echo 0)"
git config merge.ours.driver false
chk --fix >/dev/null; got=$(git config merge.ours.driver 2>/dev/null || true); out=$(chk --check); rc=$?
ck "U22 AC3 ...a value already set is never overwritten and stays UNWIRED" \
   "$([ "$got" = false ] && [ "$rc" = 1 ] && printf '%s' "$out" | grep -q "merge.ours.driver='false', not 'true'; NOT overwriting" && echo 1 || echo 0)"
git config --unset merge.ours.driver
chk --session >/dev/null; rc=$?; got=$(git config merge.ours.driver 2>/dev/null || true)
ck "U22 AC3 ...--session wires the unset driver, exit 0" \
   "$([ "$rc" = 0 ] && [ "$got" = true ] && echo 1 || echo 0)"
cleanup
unset GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM

# TOOL-aLevelledCopy-8 S1 — a set-when-unset write that FAILS is UNWIRED, logs no event, and --fix
# exits 1. "The lock" is an empty config.lock beside the fixture's own config: it fails every local
# `git config` write on every OS, where chmod is unreliable on MSYS. The ssh arm's half is LC8 AC1.
for t in hooks ours rows; do
  newrepo
  export GIT_CONFIG_GLOBAL="$D/.git/fixture-global" GIT_CONFIG_NOSYSTEM=1; : > "$GIT_CONFIG_GLOBAL"
  case $t in
    hooks) key=core.hooksPath; lbl='hooks    ' ;;
    ours)  key=merge.ours.driver; lbl='merge    '; git config core.hooksPath .git/gov/hooks
           printf 'x\n' > ours.txt; printf 'ours.txt merge=ours\n' > .gitattributes; git add -A; git commit -q -m ours ;;
    rows)  key=merge.rows.driver; lbl='merge    '; git config core.hooksPath .git/gov/hooks; install_driver "${KP}" ;;
  esac
  : > .git/config.lock
  out=$(chk --fix); rc=$?
  rm -f .git/config.lock
  got=$(git config "$key" 2>/dev/null || true)
  n1=$(( $(measure_health_lines --class hookspath-set) + $(measure_health_lines --class merge-driver-set) ))
  ck "LC8 AC2-3 $key write fails under --fix -> UNWIRED 'could not set $key', exit 1, no event, nothing set" \
     "$([ "$rc" = 1 ] && [ -z "$got" ] && [ "${n1:-0}" = 0 ] && printf '%s' "$out" | grep -qF "UNWIRED  $lbl — could not set $key" \
        && ! printf '%s' "$out" | grep -q '^FIXED' && echo 1 || echo 0)"
  cleanup
done
unset GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM

# TOOL-aLevelledCopy-2 — the ssh arm. core.sshCommand is DERIVED from push-main.sh's one
# GOV_SSH_KEEPALIVE line and set only when no scope sets it. Each fixture's global config is a file of
# its own and system config is cut off, so this node's config cannot decide an arm; the remote is
# example.invalid, never contacted, and nothing pushes. WANT is the definition line run alone.
PM=$(src_of "${ROOTPFX}push-main.sh")
seed_ssh_fixture() {  # $1 = origin URL ("" = no remote) -> a wired repo holding a copy of push-main.sh
  newrepo wired
  export GIT_CONFIG_GLOBAL="$D/.git/fixture-global" GIT_CONFIG_NOSYSTEM=1; : > "$GIT_CONFIG_GLOBAL"
  unset GIT_SSH GIT_SSH_VARIANT   # an operator's SSH choice makes the arm stand back (TOOL-aLevelledCopy-7 S5)
  mkdir -p "${KP:-.}"; cp "$PM" "${KP}push-main.sh"
  [ -z "$1" ] || git remote add origin "$1"
}
if [ -z "$PM" ]; then
  echo "skip LC2 arms — push-main.sh is not installed beside this suite, so the ssh arm has nothing to derive from"
# Kit skew is an adopter's state only: a tree with an install receipt whose push-main.sh has no
# definition line updated check-wiring alone. gov's tree has no receipt, so there a lost line still reds.
elif [ -f "$REPO/.governance/install.json" ] && [ "$(grep -c '^GOV_SSH_KEEPALIVE=' "$PM")" = 0 ]; then
  echo "skip LC2 arms — the installed push-main.sh predates GOV_SSH_KEEPALIVE (kit skew); check-wiring --check reports it UNWIRED with the remedy"
else
WANT=$(eval "$(grep '^GOV_SSH_KEEPALIVE=' "$PM" | tr -d '\r')"; printf '%s' "${GOV_SSH_KEEPALIVE:-}")
SSHURL=git@example.invalid:o/r.git

# LC2 AC1 — unset: --session sets the derived value byte-for-byte, logs one event; a re-run is ok, silent.
# The suite's caller is modelled as a plink node: the fixture must cut that off, or AC1 and AC7 go red
# on exactly the machines TOOL-aLevelledCopy-7 protects (its S5; removing the seed's unset reds them).
export GIT_SSH=/bin/false GIT_SSH_VARIANT=plink
seed_ssh_fixture "$SSHURL"
out=$(chk --session); got=$(git config --local core.sshCommand 2>/dev/null || true)
n1=$(measure_health_lines --class sshcommand-set); out2=$(chk --session)
n2=$(measure_health_lines --class sshcommand-set)
ck "LC2 AC1 unset -> --session sets the derived value, prints FIXED, logs one sshcommand-set" \
   "$([ -n "$WANT" ] && [ "$got" = "$WANT" ] && [ "${n1:-0}" = 1 ] && printf '%s' "$out" | grep -q '^FIXED    ssh' && echo 1 || echo 0)"
ck "LC2 AC1 ...a second --session prints ok and logs nothing more" \
   "$([ "${n2:-0}" = 1 ] && printf '%s' "$out2" | grep -q '^ok       ssh' && echo 1 || echo 0)"
cleanup

# LC2 AC2 — the value is a DERIVATION: an edited definition line moves what gets set.
seed_ssh_fixture "$SSHURL"
sed -i '/^GOV_SSH_KEEPALIVE=/s/ServerAliveInterval=30/ServerAliveInterval=31/' "${KP}push-main.sh"
chk --session >/dev/null; got=$(git config core.sshCommand 2>/dev/null || true)
ck "LC2 AC2 an edited definition line is what gets set (31, not a second literal 30)" \
   "$(case "$got" in *ServerAliveInterval=31*) echo 1 ;; *) echo 0 ;; esac)"
cleanup

# LC2 AC3 — an operator value at local OR global scope is never overwritten nor shadowed.
for sc in local global; do
  seed_ssh_fixture "$SSHURL"
  git config --$sc core.sshCommand 'ssh -i ~/.ssh/id_test'
  chk --fix >/dev/null; out=$(chk --session)
  got=$(git config --show-scope --get-all core.sshCommand 2>/dev/null | tr -d '\r')
  ck "LC2 AC3 a $sc operator value stays the only value and the run notes its scope" \
     "$([ "$got" = "$sc"$'\t''ssh -i ~/.ssh/id_test' ] && printf '%s' "$out" | grep -q "^note     ssh       — core.sshCommand is the operator's ($sc)" && echo 1 || echo 0)"
  cleanup
done

# LC2 AC4 — an operator value carrying its own keepalive is ok, named as the operator's.
seed_ssh_fixture "$SSHURL"
git config core.sshCommand 'ssh -o ServerAliveInterval=15'
out=$(chk --check)
ck "LC2 AC4 an operator value with its own keepalive -> ok, named the operator's" \
   "$(printf '%s' "$out" | grep -q "^ok       ssh       — core.sshCommand is the operator's" && echo 1 || echo 0)"
cleanup

# LC2 AC5 — an https remote, and no remote at all, skip and set nothing.
for url in https://example.invalid/o/r.git ""; do
  seed_ssh_fixture "$url"
  out=$(chk --session); got=$(git config core.sshCommand 2>/dev/null || true)
  ck "LC2 AC5 remote '${url:-none}' -> skip, nothing set" \
     "$([ -z "$got" ] && printf '%s' "$out" | grep -q '^skip     ssh       — no remote pushes over ssh' && echo 1 || echo 0)"
  cleanup
done

# LC2 AC6 — a deleted or duplicated definition line cannot be derived from, and that gates.
for edit in '/^GOV_SSH_KEEPALIVE=/d' '/^GOV_SSH_KEEPALIVE=/p'; do
  seed_ssh_fixture "$SSHURL"
  sed -i "$edit" "${KP}push-main.sh"
  out=$(chk --check); rc=$?
  ck "LC2 AC6 definition line edited by '$edit' -> UNWIRED naming the file, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s' "$out" | grep -q "^UNWIRED  ssh       — cannot derive the keepalive from ${KP}push-main.sh" && echo 1 || echo 0)"
  cleanup
done

# LC2 AC7 — --check on an unset ssh tree reports the fix and writes nothing.
seed_ssh_fixture "$SSHURL"
out=$(chk --check); rc=$?; got=$(git config core.sshCommand 2>/dev/null || true)
ck "LC2 AC7 --check unset -> UNWIRED with a Fix naming git config core.sshCommand, exit 1, nothing written" \
   "$([ "$rc" = 1 ] && [ -z "$got" ] && printf '%s' "$out" | grep -q '^UNWIRED  ssh .*Fix: git config core.sshCommand' && echo 1 || echo 0)"
cleanup

# LC2 AC8 — the option string is spelled ONCE, in push-main.sh's definition line.
ck "LC2 AC8 one literal, on the GOV_SSH_KEEPALIVE line; the default reads it; none in the checker" \
   "$([ "$(grep -c ServerAliveInterval "$PM")" = 1 ] && grep ServerAliveInterval "$PM" | grep -q '^GOV_SSH_KEEPALIVE=' \
      && [ "$(grep -c 'GIT_SSH_COMMAND:=\$GOV_SSH_KEEPALIVE' "$PM")" = 1 ] \
      && [ "$(grep -c ServerAliveInterval "$SCRIPT")" = 0 ] && echo 1 || echo 0)"

# LC2 AC10 — no push-main.sh: no pre-push bar to outlast, so skip and set nothing.
seed_ssh_fixture "$SSHURL"; rm -f "${KP}push-main.sh"
out=$(chk --session); got=$(git config core.sshCommand 2>/dev/null || true)
ck "LC2 AC10 no push-main.sh -> skip naming push-main, nothing set" \
   "$([ -z "$got" ] && printf '%s' "$out" | grep -q '^skip     ssh       — push-main is not adopted' && echo 1 || echo 0)"
cleanup

# TOOL-aLevelledCopy-7 — the operator chose the SSH program: a GIT_SSH, a GIT_SSH_VARIANT or an
# ssh.variant makes the arm note it and write nothing, under --session and --check alike. Each
# variable is exported inside the run's own subshell, so the next seed starts from none.
for t in GIT_SSH GIT_SSH_VARIANT ssh.variant; do
  seed_ssh_fixture "$SSHURL"
  case $t in
    GIT_SSH) ev=GIT_SSH=/bin/false ;;
    GIT_SSH_VARIANT) ev=GIT_SSH_VARIANT=ssh ;;
    *) ev=""; git config --global ssh.variant plink ;;
  esac
  out=$([ -z "$ev" ] || export "$ev"; chk --session); got=$(git config core.sshCommand 2>/dev/null || true)
  n1=$(measure_health_lines --class sshcommand-set)
  ck "LC7 AC1-3 $t -> --session notes $t as the operator's choice, sets nothing, logs nothing" \
     "$([ -z "$got" ] && [ "${n1:-0}" = 0 ] && printf '%s' "$out" | grep -q "^note     ssh       — $t is the operator's choice of SSH program" \
        && ! printf '%s' "$out" | grep -q '^FIXED    ssh' && echo 1 || echo 0)"
  out=$([ -z "$ev" ] || export "$ev"; chk --check); rc=$?; got=$(git config core.sshCommand 2>/dev/null || true)
  ck "LC7 AC4 $t -> --check exits 0 with the note, no UNWIRED ssh, no Fix, nothing written" \
     "$([ "$rc" = 0 ] && [ -z "$got" ] && printf '%s' "$out" | grep -q "^note     ssh       — $t is the operator's choice" \
        && ! printf '%s' "$out" | grep -q -e '^UNWIRED  ssh' -e 'Fix: git config core.sshCommand' && echo 1 || echo 0)"
  cleanup
done

# LC7 AC5 — a failed ssh.variant read is not an absence: git exits 3 for that one read, and the arm
# notes it and writes nothing rather than taking it as unset. The failing git is a shim first on the
# run's PATH, not a shell function, because a function named `git` is a definition the lexicon grades.
seed_ssh_fixture "$SSHURL"
mkdir "$D/.git/shim"
printf '#!/bin/sh\n[ "$*" = "config --get ssh.variant" ] && exit 3\nexec "%s" "$@"\n' "$(command -v git)" > "$D/.git/shim/git"
chmod +x "$D/.git/shim/git"
out=$(export PATH="$D/.git/shim:$PATH"; chk --session)
got=$(git config core.sshCommand 2>/dev/null || true)
ck "LC7 AC5 ssh.variant read exits 3 -> note 'cannot read ssh.variant', nothing set" \
   "$([ -z "$got" ] && printf '%s' "$out" | grep -q '^note     ssh       — cannot read ssh.variant (git config exit 3)' && echo 1 || echo 0)"
cleanup

# TOOL-aLevelledCopy-8 — the ssh arm's failure states. LC8 AC1: the lock (an empty config.lock, see
# LC8 AC2-3) fails the write, which is UNWIRED under --fix (exit 1) and --session (exit 0) alike.
seed_ssh_fixture "$SSHURL"
: > .git/config.lock
out=$(chk --fix); rc=$?; out2=$(chk --session); rc2=$?
rm -f .git/config.lock
got=$(git config core.sshCommand 2>/dev/null || true); n1=$(measure_health_lines --class sshcommand-set)
ck "LC8 AC1 core.sshCommand write fails -> UNWIRED 'could not set', --fix exit 1, --session exit 0, no event, nothing set" \
   "$([ "$rc" = 1 ] && [ "$rc2" = 0 ] && [ -z "$got" ] && [ "${n1:-0}" = 0 ] \
      && printf '%s' "$out" | grep -q '^UNWIRED  ssh       — could not set core.sshCommand' \
      && printf '%s' "$out2" | grep -q '^UNWIRED  ssh       — could not set core.sshCommand' && echo 1 || echo 0)"
cleanup

# LC8 AC4-5 — set or unset is the read's exit status. A git shim first on PATH fails one read: the
# scope read (129) only relabels an operator's value; the value read (3) is a note, never an absence.
for t in scope value; do
  seed_ssh_fixture "$SSHURL"; mkdir "$D/.git/shim"
  if [ "$t" = scope ]; then
    git config --global core.sshCommand 'ssh -i ~/.ssh/id_test'
    printf '#!/bin/sh\ncase " $* " in *" --show-scope "*) exit 129 ;; esac\nexec "%s" "$@"\n' "$(command -v git)" > "$D/.git/shim/git"
  else
    printf '#!/bin/sh\n[ "$*" = "config --get core.sshCommand" ] && exit 3\nexec "%s" "$@"\n' "$(command -v git)" > "$D/.git/shim/git"
  fi
  chmod +x "$D/.git/shim/git"
  out=$(export PATH="$D/.git/shim:$PATH"; chk --check); out2=$(export PATH="$D/.git/shim:$PATH"; chk --session)
  got=$(git config --local core.sshCommand 2>/dev/null || true)
  if [ "$t" = scope ]; then
    ck "LC8 AC4 the scope read fails on an operator's global value -> 'scope unread' note, nothing local" \
       "$([ -z "$got" ] && printf '%s' "$out2" | grep -qF "note     ssh       — core.sshCommand is the operator's (scope unread)" && echo 1 || echo 0)"
  else
    ck "LC8 AC5 the core.sshCommand read exits 3 -> note 'cannot read', no UNWIRED ssh, --session writes nothing" \
       "$([ -z "$got" ] && printf '%s' "$out" | grep -q '^note     ssh       — cannot read core.sshCommand' \
          && ! printf '%s%s' "$out" "$out2" | grep -q '^UNWIRED  ssh' && echo 1 || echo 0)"
  fi
  cleanup
done

# LC8 AC6 — no definition line is kit skew: still UNWIRED, and the line names the remedy.
seed_ssh_fixture "$SSHURL"; sed -i '/^GOV_SSH_KEEPALIVE=/d' "${KP}push-main.sh"
out=$(chk --check); rc=$?
line=$(printf '%s\n' "$out" | grep '^UNWIRED  ssh       — cannot derive the keepalive from ')
ck "LC8 AC6 no definition line -> UNWIRED naming ${KP}push-main.sh as predating it, remedy 'update the push-main kit', exit 1" \
   "$(case "$rc:$line" in "1:"*"${KP}push-main.sh"*predates*"update the push-main kit"*) echo 1 ;; *) echo 0 ;; esac)"
cleanup

# LC8 AC9 — the definition line is READ with sed, never evaluated: a command substitution in it would
# create a marker file if any eval or source reached it.
seed_ssh_fixture "$SSHURL"; sed -i '/^GOV_SSH_KEEPALIVE=/d' "${KP}push-main.sh"
printf "GOV_SSH_KEEPALIVE='ssh'\$(touch \"%s/ran\")\n" "$D" >> "${KP}push-main.sh"
out=$(chk --session); got=$(git config core.sshCommand 2>/dev/null || true)
ck "LC8 AC9 a command substitution in the definition line never runs -> no marker, UNWIRED cannot derive, nothing set" \
   "$([ ! -e "$D/ran" ] && [ -z "$got" ] && printf '%s' "$out" | grep -q '^UNWIRED  ssh       — cannot derive' && echo 1 || echo 0)"
cleanup

# LC8 AC10 — the classifier's two untested branches: a drive path is a path, ssh:// is ssh.
for url in C:/x/origin.git ssh://git@example.invalid/o/r.git; do
  seed_ssh_fixture "$url"
  out=$(chk --session); got=$(git config --local core.sshCommand 2>/dev/null || true)
  case $url in
    ssh://*) v=$([ -n "$WANT" ] && [ "$got" = "$WANT" ] && printf '%s' "$out" | grep -q '^FIXED    ssh' && echo 1 || echo 0) ;;
    *)       v=$([ -z "$got" ] && printf '%s' "$out" | grep -q '^skip     ssh       — no remote pushes over ssh' && echo 1 || echo 0) ;;
  esac
  ck "LC8 AC10 remote '$url' -> ${url%%:*} classified right (ssh:// set, drive path skipped)" "$v"
  cleanup
done
unset GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM
fi

# ---- TOOL-aLevelledCopy-3: a tracked hook's INDEX mode -----------------------------------------
# Every mode below is STAGED (`git add --chmod`, `update-index --chmod`), never taken from the
# filesystem, so the fixture is the same on a core.fileMode=false host and on a POSIX one. Each arm
# greps the `hooks` lines: other arms print their own lines in these fixtures.
seed_mode_fixture() {   # hooks pre-commit + post-merge at 100644, pre-push 100755, two non-hooks 100644
  newrepo wired
  printf '#!/bin/sh\nexit 0\n' > .githooks/post-merge; printf '#!/bin/sh\nexit 0\n' > .githooks/pre-push
  printf 'x=1\n' > .githooks/gate-env.sh; printf '#!/bin/sh\nexit 0\n' > .githooks/pre-commit.test.sh
  git add --chmod=-x .githooks/post-merge .githooks/gate-env.sh .githooks/pre-commit.test.sh
  git add --chmod=+x .githooks/pre-push; git update-index --chmod=-x .githooks/pre-commit
  git commit -q -m modes
}
read_mode_lines() { printf '%s\n' "$1" | grep '^UNWIRED  hooks.*tracked 100644'; }

newrepo
ck "LC3 AC9 newrepo stages its pre-commit 100755 whatever core.fileMode says" \
   "$(git ls-files -s .githooks/pre-commit | grep -q '^100755 ' && echo 1 || echo 0)"
cleanup

seed_mode_fixture
m=$(read_mode_lines "$(chk --check)")
ck "LC3 AC2 --check names exactly the two 100644 hooks, pre-commit and post-merge" \
   "$([ "$(printf '%s\n' "$m" | grep -c .)" = 2 ] && printf '%s' "$m" | grep -q '\.githooks/pre-commit is' \
      && printf '%s' "$m" | grep -q '\.githooks/post-merge is' \
      && ! printf '%s' "$m" | grep -q -e pre-push -e gate-env -e '\.test\.sh' && echo 1 || echo 0)"
# AC3: --fix over a hook carrying an UNSTAGED edit moves the mode and nothing else.
read_hook_oids() { git ls-files -s .githooks/pre-commit .githooks/post-merge | awk '{print $2}' | tr '\n' ' '; }
o_before=$(read_hook_oids); printf '# unstaged\n' >> .githooks/pre-commit
out=$(chk --fix); n1=$(measure_health_lines --class hookmode-set)
modes=$(git ls-files -s .githooks/pre-commit .githooks/post-merge | awk '{print $1}' | tr '\n' ' ')
cached=$(git diff --cached --numstat -- .githooks | awk '{print $1 $2}' | tr '\n' ' ')
ck "LC3 AC3 --fix stages 100755 for both, oids unmoved, numstat 0 0, the edit unstaged, two hookmode-set" \
   "$([ "$modes" = '100755 100755 ' ] && [ "$(read_hook_oids)" = "$o_before" ] && [ "$cached" = '00 00 ' ] \
      && git diff --numstat -- .githooks/pre-commit | grep -q $'^1\t0\t' && [ "${n1:-0}" = 2 ] \
      && [ "$(printf '%s\n' "$out" | grep -c '^FIXED    hooks')" = 2 ] && echo 1 || echo 0)"
out2=$(chk --fix); n2=$(measure_health_lines --class hookmode-set)
ck "LC3 AC3 ...a second --fix repairs nothing and logs nothing" \
   "$([ "${n2:-0}" = 2 ] && ! printf '%s' "$out2" | grep -q '^FIXED    hooks' && echo 1 || echo 0)"
cleanup

seed_mode_fixture
out=$(chk --session); rc=$?; n1=$(measure_health_lines --class hookmode-set)   # no log at all is zero
ck "LC3 AC4 --session reports both, exits 0, stages no mode and logs no event" \
   "$([ "$rc" = 0 ] && [ "$(read_mode_lines "$out" | grep -c .)" = 2 ] \
      && git ls-files -s .githooks/pre-commit | grep -q '^100644 ' && [ "${n1:-0}" = 0 ] && echo 1 || echo 0)"
cleanup

# AC5: a linked worktree whose core.hooksPath names the PRIMARY's directory runs another checkout's
# hooks, which TOOL-dWellOiledMachine-10 S13 reds: UNWIRED naming that checkout, never a mode line.
seed_mode_fixture
OOT=$(mktemp -d); git worktree add -q -b wt "$OOT/wt" 2>/dev/null
git config core.hooksPath "$D/.githooks"; top=$(git rev-parse --show-toplevel)
out=$(cd "$OOT/wt" && chk --check)
ck "LC3 AC5 another checkout's hooks dir is UNWIRED naming that checkout, and no mode line" \
   "$(printf '%s\n' "$out" | grep '^UNWIRED  hooks' | grep -qF "resolves into the checkout $top" \
      && [ -z "$(read_mode_lines "$out")" ] && echo 1 || echo 0)"
cleanup

# AC6: the defect itself, on a filesystem that honours the exec bit. A Windows git runs a 100644
# hook anyway, so there the dormancy is not observable and the arm says so instead of passing.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*)
    echo "skip LC3 AC6 — $(uname -s) runs a 100644 hook anyway, so a dormant hook cannot be observed here; no pass counted" ;;
  *)
    newrepo; printf '#!/bin/sh\nexit 1\n' > .githooks/pre-commit; chmod -x .githooks/pre-commit
    git add --chmod=-x .githooks/pre-commit; git commit -q -m dormant; git config core.hooksPath .githooks
    git commit -q --allow-empty -m before >/dev/null 2>&1; rc1=$?
    chk --fix >/dev/null; git commit -q --allow-empty -m after >/dev/null 2>&1; rc2=$?
    ck "LC3 AC6 a 100644 hook that exits 1 is skipped by git, and refuses the commit after --fix" \
       "$([ "$rc1" = 0 ] && [ "$rc2" != 0 ] && echo 1 || echo 0)"
    cleanup ;;
esac

newrepo; OOT=$(mktemp -d); printf '#!/bin/sh\nexit 0\n' > "$OOT/pre-commit"; git config core.hooksPath "$OOT"
out=$(chk --check)
ck "LC3 AC7 a hooks dir no checkout tracks is an announced skip, never an ok about modes" \
   "$(printf '%s' "$out" | grep -q '^skip     hooks     — .*tracked by no checkout' \
      && ! printf '%s' "$out" | grep -q '^ok .*executable' && echo 1 || echo 0)"
cleanup

# ---- TOOL-aOrientedCast-8 AC6 — the roles arm. An installed kit left unrendered is UNWIRED under
# ---- --check and printed the same under --session; a rendered one reads ok with one note per harness
# ---- the role index names and the tree lacks; a CR-carrying pinned agent type is named by the eol
# ---- arm's third glob; and a tree without the kit skips. The checker is COPIED into each fixture, so
# ---- the probe rung resolves the fixture's own kit, never this repository's. The arm grades
# ---- presence, so the fixture writes each artifact itself rather than running the adopter.
ROLES_DIR=$(resolve_kit_dir "$_rkd_py" roles workflows.toml "$HERE" 2>/dev/null) || ROLES_DIR=""
if [ -n "$ROLES_DIR" ]; then
  RL="${ROLES_DIR##*/}"
  newrepo wired
  mkdir -p "./${KP}$RL/agents"
  cp "$SCRIPT" "./${KP}check-wiring.sh"
  cp "$REPO/$ROLES_DIR/workflows.toml" "./${KP}$RL/"
  cp "$REPO/$ROLES_DIR"/agents/*.agent.md "./${KP}$RL/agents/"
  # A conf whose CHARTER names no file, with a trailing comment the shell read must strip (AC13).
  printf 'MEMORY_ROOT=memory\nCHARTER="DOC.md"  # the governing doc\n' > .memory-tree.conf
  git add -A; git commit -q -m "the roles kit, unrendered"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "OC8 AC13 no doc at CHARTER -> UNWIRED roles naming the doc, the key and the scaffold, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s\n' "$out" | grep '^UNWIRED  roles ' \
        | grep -F 'CHARTER in .memory-tree.conf names DOC.md, which is not a file' \
        | grep -qF "${KP}$RL/adopt-roles.sh --scaffold" && echo 1 || echo 0)"
  ck "OC8 AC13 ...read first, so the line names the cause and not the artifacts it left unrendered" \
     "$(printf '%s\n' "$out" | grep '^UNWIRED  roles ' | grep -qF 'roles.json' && echo 0 || echo 1)"
  printf 'doc\n' > DOC.md; git add -A; git commit -q -m "the governing doc"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "OC8 AC6 an installed, unrendered roles kit -> UNWIRED roles naming the index and the scaffold, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s\n' "$out" | grep '^UNWIRED  roles ' | grep -F '.claude/roles.json' \
        | grep -qF "${KP}$RL/adopt-roles.sh --scaffold" && echo 1 || echo 0)"
  out=$(bash "./${KP}check-wiring.sh" --session 2>/dev/null); rc=$?
  ck "OC8 AC6 ...and --session prints the same line and exits 0" \
     "$([ "$rc" = 0 ] && printf '%s' "$out" | grep -q '^UNWIRED  roles     — .*\.claude/roles\.json' && echo 1 || echo 0)"
  mkdir -p .claude/agents .claude/skills/build
  _n=0
  for _f in "./${KP}$RL"/agents/*.agent.md; do
    tr -d '\r' < "$_f" | sed -n '2,/^---$/p' | grep -qE '^agent:[[:space:]]*false' && continue
    _b=${_f##*/}; printf 'x\n' > ".claude/agents/${_b%.agent.md}.md"; _n=$((_n+1))
  done
  printf '{"harnesses": ["nowhere/absent-harness.js"], "roles": {}}\n' > .claude/roles.json
  printf 'x\n' > .claude/skills/build/SKILL.md
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "OC8 AC6 LIVENESS a rendered install reads ok roles, counting its agent types" \
     "$([ "$rc" = 0 ] && [ "$_n" -gt 0 ] && printf '%s' "$out" | grep -q "^ok       roles     — $_n agent types" && echo 1 || echo 0)"
  ck "OC8 AC6 ...with one note for the harness the role index names and the tree lacks" \
     "$([ "$(printf '%s\n' "$out" | grep -c '^note     roles     — nowhere/absent-harness.js is named by the role index')" = 1 ] && echo 1 || echo 0)"
  # TOOL-dRenderedAnchor-3 S11: the note's whole remedy tail, read on the printed line, as the UNWIRED
  # arms read `--scaffold`, so a tail dropped from the echo or an empty kit path reds here.
  _nl=$(printf '%s\n' "$out" | grep '^note     roles     — nowhere/absent-harness.js is named by the role index')
  ck "OC8 AC6 ...and the note ends with the remedy naming the adopter's --check" \
     "$([[ $_nl == *"; bash ${KP}$RL/adopt-roles.sh --check says whether its kit holds it elsewhere" ]] && echo 1 || echo 0)"
  ck "OC8 AC6 ...and an absent harness never reads UNWIRED" \
     "$(printf '%s' "$out" | grep -q '^UNWIRED  roles' && echo 0 || echo 1)"
  # TOOL-aOrientedCast-15 S7 — an index every hook refuses is UNWIRED, never ok with a note. RED
  # against the base check_roles, which noted the parse failure and fell through to its ok line.
  cp .claude/roles.json .claude/roles.json.good; printf '{' > .claude/roles.json
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "OC15 AC6 a truncated role index -> one UNWIRED roles line naming it and the scaffold, exit 1" \
     "$([ "$rc" = 1 ] && [ "$(printf '%s\n' "$out" | grep '^UNWIRED  roles ' | grep -F '.claude/roles.json' \
        | grep -cF "${KP}$RL/adopt-roles.sh --scaffold")" = 1 ] && echo 1 || echo 0)"
  ck "OC15 AC6 ...and no ok roles line" "$(printf '%s' "$out" | grep -q '^ok       roles' && echo 0 || echo 1)"
  mv .claude/roles.json.good .claude/roles.json
  # TOOL-dBoundRoles-92 AC17 - the return check's fragment, graded by the arm's last branch. With that branch cut,
  # or its fragment filter misspelled, both rows red: neither line is printed.
  # The fragment's keys are read through the merger's --resolve-pack (TOOL-dWellOiledMachine-10), so the
  # merger goes beside the copied checker, or the ok half reads nothing (TOOL-dMendedShelf-3).
  cp "$REPO/$ROLES_DIR/return-check.fragment.json" "$REPO/$ROLES_DIR/return-check.sh" "./${KP}$RL/"
  cp "$SMERGE" "./${KP}settings-merge.py"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "BR92 AC17 the return check present with no SubagentStop entry -> UNWIRED roles naming its fragment, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s\n' "$out" | grep '^UNWIRED  roles ' | grep -qF "${KP}$RL/return-check.fragment.json" && echo 1 || echo 0)"
  printf '{"hooks": {"SubagentStop": [{"matcher": "*", "hooks": [{"type": "command", "command": "bash \\"${CLAUDE_PROJECT_DIR}/%s\\""}]}]}}\n' \
    "${KP}$RL/return-check.sh" > .claude/settings.json
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "BR92 AC17 ...and ok naming the entry once the settings hold it" \
     "$([ "$rc" = 0 ] && printf '%s' "$out" | grep -q '^ok       roles .*SubagentStop entry wired' && echo 1 || echo 0)"
  rm -f .claude/settings.json "./${KP}$RL/return-check.fragment.json" "./${KP}$RL/return-check.sh"
  # TOOL-dFurnishedOrders-6 AC9 - the answered-call hook's fragment, graded by a call of its own in that arm. With the
  # call cut, or its fragment filter misspelled, both rows red. NOT CHECKED HERE: that settings-merge.py writes the entry.
  cp "$REPO/$ROLES_DIR/answered-calls.fragment.json" "$REPO/$ROLES_DIR/answered-calls.js" "./${KP}$RL/"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "FO6 AC9 the answered-call hook present with no PreToolUse entry -> UNWIRED roles naming its fragment, exit 1" \
     "$([ "$rc" = 1 ] && printf '%s\n' "$out" | grep '^UNWIRED  roles ' | grep -qF "${KP}$RL/answered-calls.fragment.json" && echo 1 || echo 0)"
  printf '{"hooks": {"PreToolUse": [{"matcher": "Read|Grep|Bash", "hooks": [{"type": "command", "command": "node \\"${CLAUDE_PROJECT_DIR}/%s\\""}]}]}}\n' \
    "${KP}$RL/answered-calls.js" > .claude/settings.json
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null); rc=$?
  ck "FO6 AC9 ...and ok naming the entry once the settings hold it" \
     "$(re=$'\n''ok       roles [^'$'\n'']*PreToolUse entry wired'; [ "$rc" = 0 ] && [[ $'\n'"$out" =~ $re ]] && echo 1 || echo 0)"
  rm -f .claude/settings.json "./${KP}$RL/answered-calls.fragment.json" "./${KP}$RL/answered-calls.js" "./${KP}settings-merge.py"
  printf '.claude/agents/*.md eol=lf\n.claude/roles.json eol=lf\n' > .gitattributes
  git add -A; git commit -q -m rendered
  for _a in .claude/agents/*.md; do break; done
  printf 'x\r\n' > "$_a"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null)
  ck "OC8 AC6 a CR-carrying pinned agent type is named by the eol arm" \
     "$(printf '%s' "$out" | grep -qF "note     eol       — $_a" && echo 1 || echo 0)"
  cleanup
  newrepo wired; mkdir -p "./${KP}"; cp "$SCRIPT" "./${KP}check-wiring.sh"
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null)
  ck "OC8 AC6 a tree without the roles kit skips the arm" \
     "$(printf '%s' "$out" | grep -q '^skip     roles     — the roles kit is not installed here' && echo 1 || echo 0)"
  cleanup
else
  echo "skip OC8 AC6 roles cases — no roles kit resolves beside this suite; no pass counted"
fi

# ---- TOOL-dWellOiledMachine-10 AC4 AC5 AC9 AC10 AC13: the packs behind the dispatcher, and the trusted copy
# ---- One rendered install, a scratch-guard pack behind the runtime kit's dispatcher, then one planted defect
# ---- per case, each restored before the next: a stray entry, an undeclared foreign entry and its row, an
# ---- orphan foreign row, an orphan pack row, an empty table, an allow rule, a second PermissionRequest hook
# ---- and a missing witness row. Each reds a `packs` line; the clean render reads ok. The checker and the
# ---- kits are COPIED into the fixture, so the probe rung resolves the fixture's own, never this tree's.
SGFRAG_K="$REPO/$HOOKS_DIR/scratch-guard.fragment.json"
if [ -f "$SGFRAG_K" ] && [ -f "$SMERGE" ] && [ -f "$REPO/$RUNTIME_DIR/witnesses.toml" ]; then
  newrepo wired
  mkdir -p "./${KP}runtime" "./${KP}$HOOKS" .claude .governance
  cp "$SCRIPT" "$SMERGE" "./${KP}"
  cp "$REPO/$RUNTIME_DIR/dispatch.js" "$REPO/$RUNTIME_DIR/witnesses.toml" "$REPO/$RUNTIME_DIR/baseline.settings.json" "./${KP}runtime/"
  # The stub hook spells one rule line per rule the fragment declares (TOOL-dWellOiledMachine-31 S4).
  cp "$SGFRAG_K" "./${KP}$HOOKS/"
  "$py" -c 'import json,sys
f=json.load(open(sys.argv[1],encoding="utf-8")); open(sys.argv[2],"w",encoding="utf-8",newline="\n").write("".join("x(\"rule \u2014 %s\\n\")\n" % d["rule"] for d in f["refusal"]))' \
    "./${KP}$HOOKS/scratch-guard.fragment.json" "./${KP}$HOOKS/scratch-guard.js"
  "$py" "./${KP}settings-merge.py" --fragment "./${KP}$HOOKS/scratch-guard.fragment.json" >/dev/null 2>&1
  git add -A; git commit -q -m "one pack, rendered"
  read_pack_lines() { bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '  packs  '; }
  write_json_edit() { # file, python statements over `d` -> the file rewritten
    "$py" -c 'import json,sys
p=sys.argv[1]; d=json.load(open(p,encoding="utf-8")); exec(sys.argv[2]); json.dump(d,open(p,"w",encoding="utf-8"),indent=2)' "$1" "$2"
  }
  out=$(read_pack_lines)
  ck "DW10 AC4 a clean render reads ok packs, one pack over one event, and fails closed" \
     "$(grep -q '^ok       packs     — 1 pack(s) over 1 event(s) · 0 foreign' <<<"$out" \
        && grep -q '^ok       packs     — hook-failure — closed' <<<"$out" \
        && ! grep -q '^UNWIRED' <<<"$out" && echo 1 || echo 0)"
  # TOOL-dWellOiledMachine-993 AC2: the same render read through GOV_SETTINGS_JSON from a relocated copy grades
  # the table at the target root, where settings-merge wrote it. RED while the checker reads a table beside
  # the settings file: config/ holds none, so the dispatcher entry has no pack and the line reads UNWIRED.
  mkdir -p config; cp .claude/settings.json config/settings.json
  out=$(GOV_SETTINGS_JSON=config/settings.json bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '  packs  ')
  ck "DW993 AC2 the clean render read through GOV_SETTINGS_JSON from config/settings.json grades the root table" \
     "$(grep -q '^ok       packs     — 1 pack(s) over 1 event(s)' <<<"$out" \
        && ! grep -q '^UNWIRED' <<<"$out" && echo 1 || echo 0)"
  rm -rf config
  # TOOL-dWellOiledMachine-31 AC1 AC3: the refusal fields. RED against the base reader, which reads no
  # `refusal`: it counts no rule, and neither one-sided miss reds.
  _nr=$("$py" -c 'import json,sys; print(len(json.load(open(sys.argv[1],encoding="utf-8"))["refusal"]))' "./${KP}$HOOKS/scratch-guard.fragment.json")
  ck "DW31 AC3 a clean render counts the refusing pack's rules, every one spelled" \
     "$(grep -q "^ok       packs     — $_nr refusal rule(s) over 1 refusing pack(s)" <<<"$out" && echo 1 || echo 0)"
  write_json_edit .claude/hook-packs.json 'd["events"]["PreToolUse"][0]["refusal"].append({"rule":"ghost-rule","remedy":"r","actor":"self"})'
  ck "DW31 AC3 a declared rule no source line spells is UNWIRED, naming the pack and the rule" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'pack scratch-guard declares refusal rule ghost-rule, which no source' && echo 1 || echo 0)"
  git checkout -q -- .claude/hook-packs.json
  printf 'x("rule \342\200\224 stray-rule%s")\n' '\n' >> "./${KP}$HOOKS/scratch-guard.js"  # the escape as an argument: printf would read it
  ck "DW31 AC3 a source line naming an undeclared rule is UNWIRED, naming the rule and the pack" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'scratch-guard.js spells refusal rule stray-rule, which no refusing pack .*(scratch-guard) declares' && echo 1 || echo 0)"
  git checkout -q -- "./${KP}$HOOKS/scratch-guard.js"
  # TOOL-dWellOiledMachine-21 AC8: the stub spells each rule as the key of a renderRefusal call, a site segment
  # after the rule, and no rule line. RED against the base check, which reads rule lines only: every declared
  # rule reads unspelled, and the undeclared call reads nothing.
  "$py" -c 'import json,sys
f=json.load(open(sys.argv[1],encoding="utf-8")); open(sys.argv[2],"w",encoding="utf-8",newline="\n").write("".join("x(renderRefusal(\"hooks.scratch-guard.%s.site\", {}, d))\n" % d["rule"] for d in f["refusal"]))' \
    "./${KP}$HOOKS/scratch-guard.fragment.json" "./${KP}$HOOKS/scratch-guard.js"
  ck "DW21 AC8 every rule spelled only as a renderRefusal key reads ok, each counted" \
     "$(out=$(read_pack_lines); ! grep -q '^UNWIRED' <<<"$out" \
        && grep -q "^ok       packs     — $_nr refusal rule(s) over 1 refusing pack(s)" <<<"$out" && echo 1 || echo 0)"
  write_json_edit .claude/hook-packs.json 'd["events"]["PreToolUse"][0]["refusal"].append({"rule":"ghost-rule","remedy":"r","actor":"self"})'
  ck "DW21 AC8 a declared rule no renderRefusal call names is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'pack scratch-guard declares refusal rule ghost-rule, which no source' && echo 1 || echo 0)"
  printf 'x(renderMessage("hooks.scratch-guard.ghost-rule", {}, d))\n' >> "./${KP}$HOOKS/scratch-guard.js"
  ck "DW21 AC8 ...and stays UNWIRED where only a renderMessage call names it" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'pack scratch-guard declares refusal rule ghost-rule, which no source' && echo 1 || echo 0)"
  git checkout -q -- .claude/hook-packs.json
  printf 'x(renderRefusal("hooks.scratch-guard.stray-call.site", {}, d))\n' >> "./${KP}$HOOKS/scratch-guard.js"
  ck "DW21 AC8 a renderRefusal call naming an undeclared rule is UNWIRED, naming the rule" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'scratch-guard.js spells refusal rule stray-call, which no refusing pack .*(scratch-guard) declares' && echo 1 || echo 0)"
  git checkout -q -- "./${KP}$HOOKS/scratch-guard.js"
  # TOOL-aSkippedRung-2 AC2 AC3 AC4: the stub holds each rule once as a quoted string and composes its rule line,
  # in each of the four spellings. RED against the base check, which reads a literal line or a key only: every
  # rule reads unspelled. Not seen here: a fifth spelling, which reads UNWIRED.
  write_composing_stub() { # <composed line, empty for none> [rule left out] -> the stub, each other rule quoted once
    "$py" -c 'import json,sys
f=json.load(open(sys.argv[1],encoding="utf-8")); open(sys.argv[2],"w",encoding="utf-8",newline="\n").write("".join("deny(\"%s\")\n" % d["rule"] for d in f["refusal"] if d["rule"] != sys.argv[4])+sys.argv[3].replace("@","rule \u2014 ")+"\n")' \
      "./${KP}$HOOKS/scratch-guard.fragment.json" "./${KP}$HOOKS/scratch-guard.js" "$1" "${2:-}"
  }
  for _c in 'x("@" + d.rule)' 'x("@%s" % r)' 'x(f"@{r}")' 'x(`@${d.rule}`)'; do
    write_composing_stub "$_c"
    ck "SR2 AC2 every rule quoted beside the composed line $_c reads ok, each counted" \
       "$(out=$(read_pack_lines); ! grep -q '^UNWIRED' <<<"$out" \
          && grep -q "^ok       packs     — $_nr refusal rule(s) over 1 refusing pack(s)" <<<"$out" && echo 1 || echo 0)"
  done
  printf 'x("rule \342\200\224 stray-rule%s")\n' '\n' >> "./${KP}$HOOKS/scratch-guard.js"
  ck "SR2 AC4 a literal line naming an undeclared rule in a composing source is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'scratch-guard.js spells refusal rule stray-rule, which no refusing pack .*(scratch-guard) declares' && echo 1 || echo 0)"
  _r1=$("$py" -c 'import json,sys; sys.stdout.write(json.load(open(sys.argv[1],encoding="utf-8"))["refusal"][0]["rule"])' "./${KP}$HOOKS/scratch-guard.fragment.json")
  write_composing_stub 'x("@" + d.rule)' "$_r1"
  ck "SR2 AC3 a declared rule the composing source does not hold is the one UNWIRED line" \
     "$(out=$(read_pack_lines | grep '^UNWIRED'); [ "$(grep -c '' <<<"$out")" = 1 ] && [[ $out == *"declares refusal rule $_r1, which no source"* ]] && echo 1 || echo 0)"
  printf 'deny("%s")\n' "$_r1" > "./${KP}$HOOKS/sibling.js"; git add "./${KP}$HOOKS/sibling.js"
  ck "SR2 AC3 ...and stays so where only a sibling that composes no line quotes it" \
     "$(out=$(read_pack_lines | grep '^UNWIRED'); [ "$(grep -c '' <<<"$out")" = 1 ] && [[ $out == *"declares refusal rule $_r1, which no source"* ]] && echo 1 || echo 0)"
  git rm -q -f "./${KP}$HOOKS/sibling.js"
  write_composing_stub ''
  ck "SR2 AC3 a source that quotes every rule and composes no line spells none" \
     "$([ "$(read_pack_lines | grep -c '^UNWIRED  packs .*, which no source')" = "$_nr" ] && echo 1 || echo 0)"
  git checkout -q -- "./${KP}$HOOKS/scratch-guard.js"
  # AC1: five malformed declarations each refused at --resolve-pack, naming the file and the field; a sound
  # one prints one refusal line per rule.
  _bad="./${KP}$HOOKS/bad.fragment.json"
  for _c in 'none:refusal:d.pop("refusal")' 'boss:actor:d["refusal"][0]["actor"]="boss"' \
            'newline:remedy:d["refusal"][0]["remedy"]="a\nb"' 'repeat:rule:d["refusal"].append(d["refusal"][0])' \
            'warn:refusal:d["class"]="warn"'; do
    cp "./${KP}$HOOKS/scratch-guard.fragment.json" "$_bad"; write_json_edit "$_bad" "${_c#*:*:}"
    _o=$("$py" "./${KP}settings-merge.py" --resolve-pack "$_bad" 2>&1); _rc=$?
    _f=${_c#*:}; _f=${_f%%:*}
    ck "DW31 AC1 a refusal declaration broken by ${_c%%:*} exits 2 naming the file and the field $_f" \
       "$([ "$_rc" = 2 ] && [[ $_o == *bad.fragment.json*"field $_f"* ]] && echo 1 || echo 0)"
  done
  rm -f "$_bad"
  ck "DW31 AC1 a sound declaration prints one refusal line per rule" \
     "$([ "$("$py" "./${KP}settings-merge.py" --resolve-pack "./${KP}$HOOKS/scratch-guard.fragment.json" | grep -c '^refusal\.')" = "$_nr" ] && echo 1 || echo 0)"
  write_json_edit .claude/settings.json 'd["hooks"].setdefault("PostToolUse",[]).append({"matcher":"Bash","hooks":[{"type":"command","command":"node \"${CLAUDE_PROJECT_DIR}/k/stray.js\""}]})'
  ck "DW10 AC4 a stray settings entry is UNWIRED: neither a dispatcher entry nor declared" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'PostToolUse k/stray.js is a hook entry .* neither a dispatcher entry nor declared' && echo 1 || echo 0)"
  printf '[[foreign-hook]]\nevent = "PostToolUse"\nscript = "k/stray.js"\nowner = "TOOL-x-1"\nwhy = "a fixture"\n' > .governance/deploy.toml
  ck "DW10 AC4 ...and declared by a [[foreign-hook]] row it is kept and counted" \
     "$(out=$(read_pack_lines); ! grep -q '^UNWIRED' <<<"$out" && grep -q '1 foreign entr(ies) declared' <<<"$out" && echo 1 || echo 0)"
  printf '[[foreign-hook]]\nevent = "Stop"\nscript = "k/gone.js"\nowner = "TOOL-x-2"\nwhy = "an orphan"\n' >> .governance/deploy.toml
  ck "DW10 AC4 an orphan [[foreign-hook]] row is UNWIRED: it names no wired entry" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'Stop k/gone.js (TOOL-x-2) names no wired entry' && echo 1 || echo 0)"
  rm -f .governance/deploy.toml; git checkout -q -- .claude/settings.json
  write_json_edit .claude/hook-packs.json 'd["events"]["PreToolUse"].append(dict(d["events"]["PreToolUse"][0], name="ghost"))'
  ck "DW10 AC4 a pack row whose fragment is not installed is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'pack ghost in .* names no installed fragment' && echo 1 || echo 0)"
  printf '{"schema": 1, "events": {}}\n' > .claude/hook-packs.json
  ck "DW10 AC4 an empty table is unarmed, never ok" \
     "$(out=$(read_pack_lines); grep -q '^UNWIRED  packs     — unarmed' <<<"$out" && ! grep -q '^ok       packs     — 0 pack' <<<"$out" && echo 1 || echo 0)"
  git checkout -q -- .claude/hook-packs.json
  write_json_edit .claude/settings.json 'd["permissions"]={"allow":["Bash(*)"]}'
  ck "DW10 AC9 an allow rule on a gated tool in tracked settings is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'permissions.allow holds Bash(\*), an allow rule on a gated tool' && echo 1 || echo 0)"
  git checkout -q -- .claude/settings.json
  write_json_edit .claude/settings.json 'd["hooks"]["PermissionRequest"].append({"matcher":"Bash","hooks":[{"type":"command","command":"node \"${CLAUDE_PROJECT_DIR}/k/other.js\""}]})'
  ck "DW10 AC9 a second PermissionRequest hook is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'carries 2 PermissionRequest hooks' && echo 1 || echo 0)"
  git checkout -q -- .claude/settings.json
  "$py" -c 'import re,sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read(); i=s.index("event = \"Stop\""); a=s.rindex("[[witness]]",0,i); b=s.index("[[witness]]",i)
open(p,"w",encoding="utf-8").write(s[:a]+s[b:])' "./${KP}${RT_KIT}/witnesses.toml"
  ck "DW10 AC10 an event that cannot fail closed with no witness row is UNWIRED" \
     "$(read_pack_lines | grep '^UNWIRED  packs' | grep -q 'has no \[\[witness\]\] row for Stop, an event that cannot fail closed' && echo 1 || echo 0)"
  git checkout -q -- "./${KP}${RT_KIT}/witnesses.toml"
  # AC5: an entry with no onFailure fails open, and the session arm names the policy in force.
  write_json_edit .claude/settings.json 'd["hooks"]["PreToolUse"][0]["hooks"][0].pop("onFailure",None)'
  ck "DW10 AC5 --session over an entry with no onFailure prints hook-failure — open" \
     "$(bash "./${KP}check-wiring.sh" --session 2>/dev/null | grep -q 'hook-failure — open · 1 entr(ies) fail open' && echo 1 || echo 0)"
  git checkout -q -- .claude/settings.json
  # AC13: --fix in the PRIMARY tree, while a linked worktree's branch edits the hook, copies the DEFAULT
  # branch's bytes and points core.hooksPath at the copy; --session in that linked worktree moves neither.
  OOT=$(mktemp -d); git worktree add -q -b feat13 "$OOT/wt" 2>/dev/null; git config --unset core.hooksPath
  ( cd "$OOT/wt" && printf '#!/bin/sh\necho BRANCH\nexit 0\n' > .githooks/pre-commit && git commit -qam "the branch's hook" )
  bash "./${KP}check-wiring.sh" --fix >/dev/null 2>&1
  hp=$(git config core.hooksPath)
  ck "DW10 AC13 --fix in the primary tree copies the default branch's hook, never the branch's, and points core.hooksPath at it" \
     "$([ "$hp" = "$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks" ] \
        && cmp -s "$hp/pre-commit" .githooks/pre-commit && ! grep -q BRANCH "$hp/pre-commit" && echo 1 || echo 0)"
  # TOOL-aSingleRefusal-7 AC1 AC2: a refresh moves whole new files over the copy, so a hook that is running keeps
  # the file it opened, which the hard link stands for. The fixture is put back afterwards for the arms below.
  # On Windows `[ -x ]` is true of any file with a shebang, so there only the refused chmod below shows a lost one.
  _base=$(git rev-parse HEAD); _held=${hp%/*}/held; _was=${hp%/*}/was
  ln "$hp/pre-commit" "$_held"
  printf '#!/bin/sh\n# second\nexit 0\n' > .githooks/pre-commit; git commit -qam "the hook changes"
  bash "./${KP}check-wiring.sh" --fix >/dev/null 2>&1
  ck "ASR7 AC1 a refresh replaces a hook whole: a hard link keeps the old bytes, the copy is the new file, executable, no folder left" \
     "$(printf '#!/bin/sh\nexit 0\n' | cmp -s - "$_held" && cmp -s "$hp/pre-commit" .githooks/pre-commit \
        && [ -x "$hp/pre-commit" ] && ! compgen -G "$hp.*" >/dev/null && echo 1 || echo 0)"
  cp -R "$hp" "$_was"
  printf '#!/bin/sh\n# third\nexit 0\n' > .githooks/pre-commit; printf '#!/bin/sh\n# last\n' > .githooks/zz-last
  git add .githooks; git commit -qm "a hook that will not read"
  _oid=$(git hash-object .githooks/zz-last); rm -f ".git/objects/${_oid:0:2}/${_oid:2}"
  out=$(bash "./${KP}check-wiring.sh" --fix 2>/dev/null)
  ck "ASR7 AC2 a hook that cannot be read refreshes nothing: the note says so, the copy is as it was, no folder left" \
     "$(grep -q 'the trusted copy was NOT refreshed: cannot write' <<<"$out" && diff -r "$_was" "$hp" >/dev/null \
        && ! compgen -G "$hp.*" >/dev/null && echo 1 || echo 0)"
  git hash-object -w .githooks/zz-last >/dev/null
  # Every blob reads now, and the copy is still behind: a stub first on PATH refuses the chmod, then the move.
  for _c in "chmod cannot write" "mv cannot move"; do
    mkdir .git/stub; printf '#!/bin/sh\nexit 1\n' > ".git/stub/${_c%% *}"; chmod +x ".git/stub/${_c%% *}"
    out=$(PATH="$PWD/.git/stub:$PATH" bash "./${KP}check-wiring.sh" --fix 2>/dev/null); rm -rf .git/stub
    ck "ASR7 S2 a refused ${_c%% *} refreshes nothing: the note says ${_c#* }, the copy is as it was, no folder left" \
       "$(grep -q "the trusted copy was NOT refreshed: ${_c#* }" <<<"$out" && diff -r "$_was" "$hp" >/dev/null \
          && ! compgen -G "$hp.*" >/dev/null && echo 1 || echo 0)"
  done
  git reset -q --hard "$_base"; mv -f "$_held" "$hp/pre-commit"; rm -rf "$_was"
  git config --unset core.hooksPath; printf '# planted\n' >> "$hp/pre-commit"
  ( cd "$OOT/wt" && bash "./${KP}check-wiring.sh" --session >/dev/null 2>&1 )
  ck "DW10 AC13 --session in a linked worktree writes neither core.hooksPath nor the copy" \
     "$([ -z "$(git config core.hooksPath)" ] && grep -q '^# planted' "$hp/pre-commit" && echo 1 || echo 0)"
  git config core.hooksPath "$hp"
  git config core.hooksPath "$OOT/wt/.githooks"
  ck "DW10 AC13 a core.hooksPath planted at another checkout is UNWIRED" \
     "$(bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '^UNWIRED  hooks' | grep -q 'resolves into the checkout' && echo 1 || echo 0)"
  # TOOL-dWellOiledMachine-69 AC1-AC4: with extensions.worktreeConfig true, the linked worktree's own
  # config.worktree value, pre-seeded into the primary's .githooks, overrides the shared key. Its session arm
  # moves that one value to the copy, and never the shared key, the copy, a deliberate value, or ahead of the copy.
  _prim=$(pwd); git config core.hooksPath "$hp"; git config extensions.worktreeConfig true
  read_wt_hooks_path() { git -C "$OOT/wt" config --worktree --get core.hooksPath; }
  # Each "kept" value is compared as git read it back once set, never as the shell spelled it: an MSYS
  # git stores `/tmp/...` as `D:/tmp/...`, and the spelling then differs from a value nothing moved
  # (TOOL-dMendedShelf-3).
  git -C "$OOT/wt" config --worktree core.hooksPath "$_prim/.githooks"; _dw_set=$(read_wt_hooks_path)
  mv "$hp" "$hp.away"
  ( cd "$OOT/wt" && bash "./${KP}check-wiring.sh" --session >/dev/null 2>&1 )
  ck "DW69 AC4 with no trusted copy yet, --session in a linked worktree moves nothing and writes no copy" \
     "$([ -n "$_dw_set" ] && [ "$(read_wt_hooks_path)" = "$_dw_set" ] && [ ! -d "$hp" ] && echo 1 || echo 0)"
  mv "$hp.away" "$hp"
  ( cd "$OOT/wt" && bash "./${KP}check-wiring.sh" --session >/dev/null 2>&1 )
  ck "DW69 AC1 --session in a linked worktree moves its config.worktree value to the copy, the shared key and the copy untouched" \
     "$(git -C "$OOT/wt" config --show-origin core.hooksPath | grep 'config.worktree' | grep -qF "$hp" \
        && [ "$(git config --file "$(git rev-parse --git-common-dir)/config" core.hooksPath)" = "$hp" ] \
        && grep -q '^# planted' "$hp/pre-commit" && echo 1 || echo 0)"
  mkdir -p "$OOT/deliberate"; cp "$hp/pre-commit" "$OOT/deliberate/"
  git -C "$OOT/wt" config --worktree core.hooksPath "$OOT/deliberate"; _dw_set=$(read_wt_hooks_path)
  ( cd "$OOT/wt" && bash "./${KP}check-wiring.sh" --session >/dev/null 2>&1 )
  ck "DW69 AC3 a config.worktree value naming a directory outside every checkout is kept" \
     "$([ -n "$_dw_set" ] && [ "$(read_wt_hooks_path)" = "$_dw_set" ] && echo 1 || echo 0)"
  git config --unset extensions.worktreeConfig; git config core.hooksPath "$_prim/.githooks"; _dw_set=$(git config core.hooksPath)
  out=$(cd "$OOT/wt" && bash "./${KP}check-wiring.sh" --session 2>/dev/null)
  ck "DW69 AC2 with extensions.worktreeConfig unset, --session in a linked worktree leaves the shared key and prints the note" \
     "$([ -n "$_dw_set" ] && [ "$(git config core.hooksPath)" = "$_dw_set" ] \
        && grep -q '^note     hooks     — a linked worktree' <<<"$out" && echo 1 || echo 0)"
  git worktree remove --force "$OOT/wt" 2>/dev/null
  cleanup
else
  echo "skip DW10 pack and trusted-copy cases — the scratch-guard fragment, settings-merge.py or the runtime kit's witnesses.toml is not beside this suite; no pass counted"
fi

# ---- TOOL-aSkippedRung-2 AC1 AC4: the REAL packs whose sources compose the rule line, act-binding.js and
# ---- inflight.py, merged as an adopter merges them. RED against the base check: each of their rules reads
# ---- unspelled. The count is read from the fragments. Not seen here: a pack this list does not name.
# ---- breaker.py and act_binding.py stand beside the scripts that refuse: each composes a line and quotes a
# ---- sibling's rules, so the two loss cases are RED against the check of ff05716b37, which read any source.
_missing=""
for _f in dispatch.js witnesses.toml baseline.settings.json pyrun.sh act-binding.js act_binding.py inflight.py \
          breaker-gate.js breaker.py act-binding.fragment.json act-binding-early.fragment.json \
          inflight-admit.fragment.json breaker-gate.fragment.json; do
  [ -f "$REPO/$RUNTIME_DIR/$_f" ] || _missing="$_missing $_f"
done
if [ -f "$SMERGE" ] && [ -z "$_missing" ]; then
  newrepo wired
  mkdir -p "./${KP}$RT_KIT" .claude; cp "$SCRIPT" "$SMERGE" "./${KP}"
  for _f in dispatch.js witnesses.toml baseline.settings.json pyrun.sh act-binding.js act_binding.py inflight.py \
            breaker-gate.js breaker.py; do
    cp "$REPO/$RUNTIME_DIR/$_f" "./${KP}$RT_KIT/"
  done
  for _f in act-binding act-binding-early inflight-admit breaker-gate; do
    cp "$REPO/$RUNTIME_DIR/$_f.fragment.json" "./${KP}$RT_KIT/"
    "$py" "./${KP}settings-merge.py" --fragment "./${KP}$RT_KIT/$_f.fragment.json" >/dev/null 2>&1
  done
  git add -A; git commit -q -m "the composing packs, rendered"
  _nr=$("$py" -c 'import json,sys; print(sum(len(json.load(open(p,encoding="utf-8"))["refusal"]) for p in sys.argv[1:]))' "./${KP}$RT_KIT/"*.fragment.json)
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '  packs  ')
  ck "SR2 AC1 the real act-binding, inflight-admit and breaker packs read ok, each declared rule counted" \
     "$(! grep -q '^UNWIRED' <<<"$out" \
        && grep -q "^ok       packs     — $_nr refusal rule(s) over 4 refusing pack(s)" <<<"$out" && echo 1 || echo 0)"
  write_source_edit() { # file, regex, replacement -> the file rewritten; no match writes nothing, so its case fails
    "$py" -c 'import re,sys
p=sys.argv[1]; s,n=re.subn(sys.argv[2],sys.argv[3],open(p,encoding="utf-8").read()); assert n
open(p,"w",encoding="utf-8",newline="\n").write(s)' "./${KP}$RT_KIT/$1" "$2" "$3"
  }
  write_source_edit inflight.py '"held-past-hold"' '"another-rule"'
  ck "SR2 AC4 a rule the real inflight.py no longer holds is UNWIRED, naming it" \
     "$(bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '^UNWIRED  packs' | grep -q 'pack inflight-admit declares refusal rule held-past-hold, which no source' && echo 1 || echo 0)"
  git checkout -q -- "./${KP}$RT_KIT"
  write_source_edit breaker-gate.js '.nrule . breaker-open' ''
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '^UNWIRED  packs')
  ck "SR2 the rule line gone from the real breaker-gate.js is the one UNWIRED line, though breaker.py quotes the rule" \
     "$([ "$(grep -c '' <<<"$out")" = 1 ] && [[ $out == *"pack breaker declares refusal rule breaker-open, which no source"* ]] && echo 1 || echo 0)"
  git checkout -q -- "./${KP}$RT_KIT"
  write_source_edit act-binding.js 'buildDeny\("agent-call"' 'buildDeny("renamed-call"'
  out=$(bash "./${KP}check-wiring.sh" --check 2>/dev/null | grep '^UNWIRED  packs')
  ck "SR2 a deny renamed in the real act-binding.js is UNWIRED for both packs, though act_binding.py quotes the rule" \
     "$([ "$(grep -c 'declares refusal rule agent-call, which no source' <<<"$out")" = 2 ] && [ "$(grep -c '' <<<"$out")" = 2 ] && echo 1 || echo 0)"
  cleanup
else
  echo "skip SR2 AC1 the real composing packs — settings-merge.py or, in the runtime kit,${_missing:- nothing} is not beside this suite; no pass counted"
fi

# ---- TOOL-aNamedLanding-1 AC6: THE TRUSTED COPY COMES FROM THE DECLARED LANDING BRANCH -------------
# The remote's main tracks no hook and declares `land`, which alone tracks one. Red with the remote's HEAD
# read by itself, which reports that main tracks no file. A file naming two lines copies nothing and says so.
newrepo
git remote add proj ../proj.git; git symbolic-ref refs/remotes/proj/HEAD refs/remotes/proj/main
git update-ref refs/remotes/proj/land HEAD; write_landing_ref proj 'land\n'; rm -rf .git/gov/hooks
out=$(env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH bash "$SCRIPT" --fix 2>/dev/null)
ck "NL1 AC6 --fix copies the hook of the declared landing branch" \
   "$(cmp -s .git/gov/hooks/pre-commit .githooks/pre-commit && grep -q 'the hooks of refs/remotes/proj/land' <<<"$out" && echo 1 || echo 0)"
write_landing_ref proj 'land\nmain\n'; rm -rf .git/gov/hooks
out=$(env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH bash "$SCRIPT" --fix 2>/dev/null)
ck "NL1 AC6 a two-line declaration copies nothing, and the note names the file" \
   "$([ ! -e .git/gov/hooks/pre-commit ] && grep -qF 'NOT refreshed: .governance/landing-branch at refs/remotes/proj/main does not hold one line' <<<"$out" && echo 1 || echo 0)"
cleanup

# TOOL-dWellOiledMachine-12 AC2 — every SessionStart source reaches a pack: the runtime kit's shipped
# session-binding fragment, merged into a fresh settings file, gives the SessionStart dispatcher entry a
# matcher holding `fork`, which no shipped fragment matched before it.
SBFRAG="$REPO/$RUNTIME_DIR/session-binding.fragment.json"
if [ -f "$SMERGE" ] && [ -f "$SBFRAG" ]; then
  newrepo
  mkdir -p "${KIT_REL:-.}/$RT_KIT"; cp "$SMERGE" "${KP}settings-merge.py"; seed_runtime_kit "./${KIT_REL:-.}"
  cp "$SBFRAG" "${KP}$RT_KIT/"; printf '# stub\n' > "${KP}$RT_KIT/session-binding.sh"
  "$py" "${KP}settings-merge.py" --fragment "${KP}$RT_KIT/session-binding.fragment.json" >/dev/null 2>&1
  _sbm=$("$py" -c 'import json, sys; print(" ".join(e.get("matcher", "") for e in json.load(open(sys.argv[1]))["hooks"]["SessionStart"]))' \
    .claude/settings.json 2>/dev/null)
  ck "DW12 AC2 the merged SessionStart dispatcher entry matches fork (matcher: ${_sbm:-none})" \
     "$(tr ' |' '\n\n' <<<"$_sbm" | grep -qx fork && echo 1 || echo 0)"
  cleanup
else
  echo "skip DW12 AC2 — settings-merge.py or the runtime kit's session-binding.fragment.json is not beside this suite; no pass counted"
fi

# DEPL-dShippedRelease-24 AC7 — the guards arm: under a landed `install.guards = managed` the checker prints what
# settings-merge.py --check-guards prints, and an UNWIRED line of it reds the run. The managed directory is a scratch
# one, which the fixture's runtime kit names, so no case reads the machine's own. RED against a checker with no such
# arm, and against one that counts a `note`.
# The guard is the hooks kit's format-guard, copied whole, so its rules are spelled and the clean fixture exits 0.
FGFRAG="$REPO/$HOOKS_DIR/format-guard.fragment.json"
_policy=$(resolve_kit_dir "$_rkd_py" policy policy.py "$HERE" 2>/dev/null) || _policy=""
if [ -f "$SMERGE" ] && [ -f "$FGFRAG" ] && [ -n "$_policy" ]; then
  newrepo wired
  mkdir -p "./${KP}$RT_KIT" "./${KP}$HOOKS" .governance
  cp "$SCRIPT" "$SMERGE" "./${KP}"; cp "$REPO/$RUNTIME_DIR/dispatch.js" "./${KP}$RT_KIT/"
  cp "$FGFRAG" "$REPO/$HOOKS_DIR/format-guard.js" "./${KP}$HOOKS/"
  cp -r "$REPO/$_policy" "./${KP}${_policy##*/}"; rm -rf "./${KP}${_policy##*/}/__pycache__"
  _sm="./${KP}settings-merge.py"; _mc="$D/.git/machine"
  "$py" -c 'import sys
p = sys.argv[2] + "/managed-settings.json"
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("MANAGED_SETTINGS = %r\n" % {k: (p,) for k in ("win32", "darwin", "linux")})' \
    "./${KP}$RT_KIT/preflight.py" "$_mc"
  read_guards() { # -> OUT, the guards lines; RC, the checker's exit
    OUT=$(env -u GOV_SETTINGS_JSON GOV_DEFAULT_BRANCH=main bash "./${KP}check-wiring.sh" --check 2>/dev/null); RC=$?
    OUT=$(grep '  guards  ' <<<"$OUT" || :)
  }
  env -u GOV_SETTINGS_JSON "$py" "$_sm" --fragment "./${KP}$HOOKS/format-guard.fragment.json" >/dev/null 2>&1
  git add -A; git commit -q -m "one guard, the key unset"
  read_guards; _rc0=$RC
  ck "DEPL24 AC7 under project the guards arm says nothing" "$([ -z "$OUT" ] && echo 1 || echo 0)"
  printf '[install]\nguards = "managed"\n' > .governance/policy.toml
  git add -A; git commit -q -m "guards = managed"
  read_guards
  ck "DEPL24 AC7 with no managed file the guard is a note and the exit is the one under project" \
     "$([ "$RC" = "$_rc0" ] && [ "$(grep -c '' <<<"$OUT")" = 1 ] && [[ $OUT == "note     guards    — format-guard Stop · "* ]] && echo 1 || echo 0)"
  env -u GOV_SETTINGS_JSON GOV_DEFAULT_BRANCH=main "$py" "$_sm" --install-guards >/dev/null 2>&1
  read_guards
  ck "DEPL24 AC7 installed, it is ok" \
     "$([ "$RC" = "$_rc0" ] && [ "$(grep -c '' <<<"$OUT")" = 1 ] && [[ $OUT == "ok       guards    — format-guard Stop · "* ]] && echo 1 || echo 0)"
  _mf="$_mc/managed-settings.d/gov-guards.json"
  sed "s#/dispatch.js#/other/dispatch.js#" "$_mf" > "$_mf.new" && mv "$_mf.new" "$_mf"
  read_guards
  ck "DEPL24 AC7 one entry's command changed, the guard is UNWIRED and the checker exits 1" \
     "$([ "$RC" = 1 ] && [ "$_rc0" = 0 ] && [ "$(grep -c '' <<<"$OUT")" = 1 ] && [[ $OUT == "UNWIRED  guards    — format-guard Stop · "* ]] && echo 1 || echo 0)"
  # The closing review's round 1, M6 and L2: a verb that dies is one UNWIRED and never clean, and a settings-merge with
  # no such verb is a note. The stub hands every other verb to the real file, so the guards line alone tells them apart.
  mv "$_sm" "./${KP}real-merge.py"
  write_merge_stub() { # the flag it answers, and the exit it answers with
    printf '%s\n' 'import pathlib, runpy, sys' "if \"$1\" in sys.argv: sys.exit($2)" \
      'sys.argv[0] = str(pathlib.Path(__file__).with_name("real-merge.py"))' \
      'runpy.run_path(sys.argv[0], run_name="__main__")' > "$_sm"
  }
  for _x in 1 2; do
    write_merge_stub --check-guards "$_x"
    read_guards
    ck "DEPL24 M6 a --check-guards that exits $_x and prints nothing is NOT graded, one UNWIRED and exit 1" \
       "$([ "$RC" = 1 ] && [ "$OUT" = "UNWIRED  guards    — settings-merge.py --check-guards exited $_x, so the managed guards were NOT graded" ] && echo 1 || echo 0)"
  done
  write_merge_stub --no-such-verb 2
  read_guards
  ck "DEPL24 L2 a settings-merge older than the verb is one note, and the exit is unchanged" \
     "$([ "$RC" = "$_rc0" ] && [ "$(grep -c '' <<<"$OUT")" = 1 ] && [[ $OUT == "note     guards    — "*"settings-merge.py is older than its --check-guards verb, so install.guards was not read" ]] && echo 1 || echo 0)"
  cleanup
else
  echo "skip DEPL24 AC7 — settings-merge.py, the format-guard fragment or the policy kit is not beside this suite; no pass counted"
fi

echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ]
