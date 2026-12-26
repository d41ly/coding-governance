#!/usr/bin/env bash
# Arms for <prefix>/check-hook-destinations.sh — TOOL-dRetiredFork-21.
#
#   bash <prefix>/check-hook-destinations.test.sh
#
# Every arm here was observed RED before the gate was wired, which is the rule: a gate whose failing
# case nobody has watched fire is an assertion about nothing. The two positive breaks are staged
# into COPIES of the real tree rather than the tree itself, so a killed run cannot leave gov with a
# reverted fragment.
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
check_suite_grant "${0##*/}" "the hook destinations self-test leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-hook-destinations.test: not inside a git repository"; exit 2; }
# KP is this kit dir as a path head: empty at a root install, where `$KIT_REL/` named `/` (VERIFYING repair).
KP="${KIT_REL:+$KIT_REL/}"
ROOT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)" || exit 2
GATE="$ROOT/${KP}check-hook-destinations.sh"
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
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
_rkd_py=$(resolve_python) || { echo "check-hook-destinations.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
HOOKS_DIR=$(resolve_kit_dir "$_rkd_py" hooks scratch-guard.js "$HERE") || exit 2
HOOKS="${HOOKS_DIR##*/}"
MEMORY_RECALL_DIR=$(resolve_kit_dir "$_rkd_py" memory-recall extract.py "$HERE") || exit 2
MEMORY_RECALL="${MEMORY_RECALL_DIR##*/}"
# The destination TOOL-dRetiredFork-14 withdrew: the harness's own hook directory, which is no kit.
WITHDRAWN=.claude/hooks/scratch-guard.js
n=0; st=0
ok()  { n=$((n+1)); echo "ok   $1"; }
bad() { n=$((n+1)); echo "FAIL $1"; st=1; }

# A scratch clone of the tracked tree. `git archive` gives the INDEX, so a staged edit is included
# and an unstaged scratch file is not — which is what makes these arms reproducible.
#
# BUILT ONCE PER RUN, reset per arm (TOOL-aSparedSpawn-11 S4). Each arm used to extract the whole tree
# again — 3633 files, 78 MB — to edit one file in it. The first call builds the tree and records its
# fixture commit; every call then restores that commit with `reset --hard` and drops whatever an arm
# left untracked with `clean -fdx`, and leaves the tree in `d`. The reset names the RECORDED commit and
# never `HEAD`, because arms commit their breaks and HEAD moves. No arm writes inside `.git` beyond
# its own commits, which the reset leaves unreachable and harmless; an arm that did would survive it.
# Called in the arm's own shell, never through `$(…)`, which would build the tree in a subshell and
# lose both globals.
SCR=""; FIX=""
trap '[ -n "$SCR" ] && rm -rf "$SCR"' EXIT
scratch() {
  if [ -z "$SCR" ]; then
    SCR=$(mktemp -d)
    ( cd "$ROOT" && git archive HEAD ) | tar -x -C "$SCR" 2>/dev/null
    # overlay anything staged-but-uncommitted, so the arms grade what is about to land
    ( cd "$ROOT" && git diff --cached --name-only 2>/dev/null ) | while IFS= read -r f; do
      [ -n "$f" ] && [ -f "$ROOT/$f" ] && { mkdir -p "$SCR/$(dirname "$f")"; cp "$ROOT/$f" "$SCR/$f"; }
    done
    ( cd "$SCR" && git init -q . && git config user.email t@t && git config user.name t \
        && git add -A && git commit -q -m fixture --no-verify ) >/dev/null 2>&1
    FIX=$(git -C "$SCR" rev-parse HEAD)
  fi
  git -C "$SCR" reset -q --hard "$FIX" && git -C "$SCR" clean -qfdx
  d=$SCR
}

# ---- ARM 1: the shipped tree is clean ------------------------------------------------------------
if bash "$GATE" >/dev/null 2>&1; then ok "the shipped tree passes"; else bad "the shipped tree does not pass"; fi
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi

# ---- ARM 2: a fragment naming an undeclared destination REDS (AC4) -------------------------------
scratch
sed -i 's|{kit}/hooks/scratch-guard.js|'"$WITHDRAWN"'|' "$d/$HOOKS_DIR/scratch-guard.fragment.json"
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "a fragment naming a withdrawn path REDS (rc=$rc)" \
               || bad "a fragment naming a withdrawn path was accepted"
case "$out" in *"scratch-guard.fragment.json"*".claude/hooks/scratch-guard.js"*)
  ok "and the refusal names BOTH the fragment and the destination" ;;
  *) bad "the refusal does not name both: $(printf '%s' "$out" | head -2)" ;; esac

# ---- ARM 3: an adopter installing into an undeclared destination REDS ----------------------------
# This is the state that actually existed: `adopt-memory-recall.sh --with-hook` re-created the copy
# TOOL-dRetiredFork-14 withdrew. Arm 2 alone would NOT have caught it, because that installer reads
# no fragment — a gate over declarations cannot see an installer.
scratch
printf '\ncp "$HERE/recall-opened.js" "$ROOT/.claude/hooks/recall-opened.js"\n' \
  >> "$d/$MEMORY_RECALL_DIR/adopt-memory-recall.sh"
( cd "$d" && git add -A && git commit -q -m break --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "an adopter writing into .claude/hooks/ REDS (rc=$rc)" \
               || bad "an adopter re-creating the withdrawn copy was accepted"
case "$out" in *"adopt-memory-recall.sh installs a hook"*) ok "and names the installer" ;;
  *) bad "the refusal does not name the installer" ;; esac

# ---- ARM 4: an EMPTY fragment population REFUSES (AC5) -------------------------------------------
# Zero fragments and a clean tree print the same thing unless the gate says otherwise, and the
# fragments are tracked, so zero means the selector broke.
scratch
( cd "$d" && git rm -q $(git ls-files '*.fragment.json') && git commit -q -m nofrags --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "an empty fragment population REFUSES (rc=$rc)" \
               || bad "a gate with no subject reported success"
case "$out" in *"REFUSING"*"no subject"*) ok "and says it has no subject rather than printing a zero" ;;
  *) bad "the refusal does not explain itself: $(printf '%s' "$out" | head -2)" ;; esac

# ---- ARM 5: ANTI-VACUITY — the clean and broken trees must differ --------------------------------
# Every arm above would also pass if the gate refused unconditionally. This pins that the verdicts
# actually diverge on the same fixture shape.
scratch
a=$(cd "$d" && bash "${KP}check-hook-destinations.sh" >/dev/null 2>&1; echo $?)
sed -i 's|{kit}/hooks/scratch-guard.js|'"$WITHDRAWN"'|' "$d/$HOOKS_DIR/scratch-guard.fragment.json"
b=$(cd "$d" && bash "${KP}check-hook-destinations.sh" >/dev/null 2>&1; echo $?)
[ "$a" = 0 ] && [ "$b" != 0 ] && ok "the same fixture passes clean and reds broken ($a then $b)" \
                              || bad "the gate does not discriminate (clean=$a broken=$b)"

# ---- ARM 6: a {here} fragment in a directory NO descriptor homes REFUSES (AC6) -------------------
# TOOL-aReplayedCard-2, narrowed by TOOL-aRepatriatedFork-2 (gate repair at VERIFYING): a fragment
# under a directory NO descriptor homes ships from nowhere, and the leg must say which directory.
# Under a DIRECTORY kit's home, `{here}` is the kit dir at every prefix, so a shipped file passes
# and an unshipped one reds — the memory-recall fragment is that shape in the shipped tree.
scratch
mkdir -p "$d/${KP}nohome"
printf '{"name": "orphan", "event": "E", "matcher": "M", "marker": "scratch-guard.js", "hook_path": "{here}/scratch-guard.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/${KP}nohome/orphan.fragment.json"
( cd "$d" && git add -A && git commit -q -m orphan --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "a {here} fragment under no descriptor's home REDS (rc=$rc)" \
               || bad "a {here} fragment under no descriptor's home was accepted"
case "$out" in *"orphan.fragment.json"*"'${KP}nohome' is the home of NO descriptor"*)
  ok "and the refusal names the directory" ;;
  *) bad "the refusal does not name the directory: $(printf '%s' "$out" | grep orphan | head -2)" ;; esac
scratch
printf '{"name": "dirkit", "event": "E", "matcher": "M", "marker": "scratch-guard.js", "hook_path": "{here}/scratch-guard.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/$HOOKS_DIR/dirkit.fragment.json"
( cd "$d" && git add -A && git commit -q -m dirkit --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" = 0 ] && ok "a {here} fragment under a directory kit's home naming a shipped file passes" \
              || bad "a {here} fragment under a directory kit's home was refused: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)"
printf '{"name": "dirkit", "event": "E", "matcher": "M", "marker": "nobody.js", "hook_path": "{here}/nobody.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/$HOOKS_DIR/dirkit.fragment.json"
( cd "$d" && git add -A && git commit -q -m dirkit-unshipped --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "a {here} fragment under a directory kit's home naming an unshipped file REDS (rc=$rc)" \
               || bad "a {here} fragment naming an unshipped file under a directory kit's home was accepted"
# TOOL-dFairHearing-45: the review kit's id differs from its home, so its destinations are spelled at
# the canonical `{kit}` and the in-tree path alone never joins them. RED against the gate at f4120c83,
# whose compare printed `NO kit.toml rule ships` for the shipped file.
WORKFLOWS_DIR=$(resolve_kit_dir "$_rkd_py" workflows spec-audit-optin.js "$HERE") || exit 2
scratch
printf '{"name": "fh45", "event": "E", "matcher": "M", "marker": "spec-audit-optin.js", "hook_path": "{here}/spec-audit-optin.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/$WORKFLOWS_DIR/fh45.fragment.json"
( cd "$d" && git add -A && git commit -q -m fh45 --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" = 0 ] && ok "FH45 AC3 a {here} fragment in a kit homed apart from its id passes at the canonical kit" \
              || bad "FH45 AC3 a {here} fragment naming a shipped file was refused: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)"
printf '{"name": "fh45", "event": "E", "matcher": "M", "marker": "nobody.js", "hook_path": "{here}/nobody.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/$WORKFLOWS_DIR/fh45.fragment.json"
( cd "$d" && git add -A && git commit -q -m fh45-unshipped --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
case "$rc:$out" in 0:*) bad "FH45 AC3 the same fragment naming an unshipped file was accepted" ;;
  *"NO kit.toml rule ships"*) ok "FH45 AC3 ...and the same fragment naming an unshipped file stays red" ;;
  *) bad "FH45 AC3 the unshipped fragment's refusal names no missing rule: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)" ;; esac

# DEPL-dShippedRelease-21 AC7: lib has a descriptor and no target receives it, so a {here} fragment beside a file
# it tracks ships from nowhere. The same tree with the mark taken off both spellings and its file rule landing
# passes, so the mark is what reds it.
LIB_DIR=$(resolve_kit_dir "$_rkd_py" lib region.js "$HERE") || exit 2
scratch
printf '{"name": "held", "event": "E", "matcher": "M", "marker": "region.js", "hook_path": "{here}/region.js", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/$LIB_DIR/held.fragment.json"
( cd "$d" && git add -A && git commit -q -m held --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
case "$rc:$out" in 0:*) bad "a {here} fragment under a not-installable kit's home was accepted" ;;
  *"held.fragment.json"*"'$LIB_DIR' is the home of NO descriptor a target receives"*) ok "a {here} fragment under a not-installable kit's home REDS, naming the directory" ;;
  *) bad "the refusal names no unreceived home: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)" ;; esac
sed -i '/^installable = false/d; s/^role = "project-owned"/role = "engine"/' "$d/$LIB_DIR/kit.toml"
( cd "$d" && git add -A && git commit -q -m received --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" = 0 ] && ok "...and the same fragment passes once the kit is one a target receives" \
              || bad "the fragment stayed red with the mark gone: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)"

# ---- ARM 7: a {here} fragment under a SHARED flat home is judged at its adopter path (AC6) --------
# `<prefix>/` is the home of several flat descriptors at once. That is not undecidable: the rule is "at
# least one flat descriptor homes the directory", and `{prefix}/<file>` is then compared against the
# WHOLE declared set. The fixture names a file a flat kit ships beside the fragment.
scratch
printf '{"name": "shared", "event": "E", "matcher": "M", "marker": "settings-merge.py", "hook_path": "{here}/settings-merge.py", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/${KP}shared-home.fragment.json"
( cd "$d" && git add -A && git commit -q -m shared --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" = 0 ] && ok "a {here} fragment under a shared flat home passes (rc=$rc)" \
              || bad "a {here} fragment under a shared flat home was refused: $(printf '%s' "$out" | grep -E 'FAIL|REFUS' | head -2)"
case "$out" in *"shared-home.fragment.json -> ${KP}settings-merge.py in the tree, ships as"*)
  ok "and the ok line prints both spellings" ;;
  *) bad "the ok line does not print both spellings: $(printf '%s' "$out" | grep shared-home | head -1)" ;; esac
# ...and the SAME shape naming a file the flat kits do NOT ship reds, both spellings printed: the
# flat-home test alone must not be enough.
printf '{"name": "unshipped", "event": "E", "matcher": "M", "marker": "nobody.sh", "hook_path": "{here}/nobody.sh", "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none", "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self", "remedy-call": "none"}]}\n' \
  > "$d/${KP}unshipped.fragment.json"
( cd "$d" && git add -A && git commit -q -m unshipped --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "a {here} fragment naming an unshipped file under a flat home REDS (rc=$rc)" \
               || bad "a {here} fragment naming an unshipped file was accepted"
case "$out" in *"unshipped.fragment.json"*"'${KP}nobody.sh' in the tree, which would ship as"*"'${KP}nobody.sh'"*)
  ok "and the refusal prints the in-tree and the adopter spelling" ;;
  *) bad "the refusal does not print both spellings: $(printf '%s' "$out" | grep unshipped | head -2)" ;; esac

# ---- ARM 8: the PARITY arm fires when the two readers disagree ----------------------------------
# The gate reads `{kit}`/`{here}` from `check-wiring.sh --resolve-fragment` and from
# `settings-merge.py --resolve-fragment` and refuses on a mismatch. Staged by breaking the shell
# reader's `{here}` expansion in a COPY of the tree, so the two answers differ on every {here}
# fragment and agree on every {kit} one.
scratch
sed -i 's#{here}/|${here:+$here/}|g#{here}/|elsewhere/|g#' "$d/${KP}check-wiring.sh"
grep -q 'elsewhere/' "$d/${KP}check-wiring.sh" || bad "the parity fixture did not stage its break (the resolver's {here} line moved)"
( cd "$d" && git add -A && git commit -q -m parity --no-verify ) >/dev/null 2>&1
out=$(cd "$d" && bash "${KP}check-hook-destinations.sh" 2>&1); rc=$?
[ "$rc" != 0 ] && ok "two readers disagreeing on a token REDS (rc=$rc)" \
               || bad "the gate accepted two readers that disagree"
case "$out" in *"the two readers DISAGREE"*"elsewhere/"*) ok "and the refusal prints both readers' answers" ;;
  *) bad "the refusal does not name the disagreement: $(printf '%s' "$out" | grep -E 'FAIL' | head -2)" ;; esac

# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not the written one. An arm stranded
# past an early exit disappears silently; the floor is what turns that into a failure instead of a
# smaller green number nobody reads.
FLOOR_ASSERTIONS=20
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; st=1; }
# The AGREED shape, anchored: check-testsuite-counts.sh matches this line to prove the count is
# actually printed rather than merely computed.
[ "$st" = 0 ] && echo "PASS ($n assertions)"
[ "$st" = 0 ] || echo "FAIL (check-hook-destinations: $n assertions, $st failing)"
exit $st
