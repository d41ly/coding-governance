#!/usr/bin/env bash
# pre-push.test.sh — drives a REAL git push through .githooks/pre-push in a throwaway scratch repo,
# with the gate stubbed via GOV_GATE_CMD so the bar never actually runs. Proves the hook FIRES and
# classifies correctly. Exit 0 = all cases ok.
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
check_suite_grant "${0##*/}" "the pre-push self-test leg"
unset CLAUDECODE
SRC=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "pre-push.test: not a git repo"; exit 2; }
# The kit root is the one the hook itself reads: GOV_KITROOT as `.githooks/gate-env.sh` declares it
# (TOOL-aRepatriatedFork-28), never a literal prefix typed here.
KIT_REL=$( . "$SRC/.githooks/gate-env.sh" >/dev/null 2>&1; printf '%s' "${GOV_KITROOT:-}" )
PK=policy  # the policy kit, named once
[ -n "$KIT_REL" ] || { echo "pre-push.test: .githooks/gate-env.sh declares no GOV_KITROOT"; exit 2; }
[ -f "$SRC/.githooks/pre-push" ] || { echo "pre-push.test: .githooks/pre-push missing"; exit 1; }
# TOOL-aRepatriatedFork-46: the run-gates kit is named by the NAME its directory has under that kit
# root, found through the resolver, which reads the install receipt first, never typed.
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
_rkd_py=$(resolve_python) || { echo "pre-push.test: no usable python, so the run-gates kit cannot be resolved"; exit 2; }
RUN_GATES_DIR=$(resolve_kit_dir "$_rkd_py" run-gates run-gates.sh "$SRC/$KIT_REL") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"

tmp=$(mktemp -d) || exit 2
trap 'rm -rf "$tmp"' EXIT
# THE FIXTURE TEMPLATES (TOOL-dQuietDisk-12). A pushed-main fixture whose arguments recur is built once
# per run through the template cache's bash face, carried inline because this suite ships to adopters,
# who hold no gov lib dir. A call that opts in with FX_TEMPLATE=1 copies that template and borrows its
# objects; `tests.fixture-templates` at per-case builds every call in place, as before the cache.
# >>> template_cache_sh — canonical copy: template-cache.sh in gov's lib dir (byte-identical; gated)
resolve_template_root() { # -> the cache root: SELFTEST_TEMPLATE_ROOT, a bar's owned $WORK, or $SELFTEST_ROOT
  local _tc_d=${TMPDIR:-/tmp} _tc_p
  if [ -n "${SELFTEST_TEMPLATE_ROOT:-}" ] && [ -d "$SELFTEST_TEMPLATE_ROOT" ]; then
    printf '%s\n' "$SELFTEST_TEMPLATE_ROOT"; return 0
  fi
  while [ -n "$_tc_d" ]; do
    case ${_tc_d##*/} in gate-work.*) [ -f "$_tc_d/owner" ] && { printf '%s\n' "$_tc_d/templates"; return 0; } ;; esac
    _tc_p=${_tc_d%/*}; [ "$_tc_p" = "$_tc_d" ] && break; _tc_d=$_tc_p
  done
  [ -n "${SELFTEST_ROOT:-}" ] || { echo "template-cache: no root: no SELFTEST_TEMPLATE_ROOT, no owned gate-work, no SELFTEST_ROOT" >&2; return 2; }
  printf '%s\n' "$SELFTEST_ROOT/templates"
}
remove_git_env_leaks() { # unsets, in the calling subshell, the names GIT_ENV_LEAKS drops
  unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES \
    GIT_COMMON_DIR GIT_NAMESPACE GIT_PREFIX GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS \
    GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
}
derive_template_key() ( # <builder> [<input file>...] -> the key, 40 hex, from the builder's definition and the inputs' blob ids
  remove_git_env_leaks
  local -; set -o pipefail
  local _tc_b=$1; shift
  { printf 'template-cache v1\nbash\n%s\n' "$_tc_b"
    declare -f "$_tc_b"
    printf 'input %s\n' "$@"
    [ "$#" -eq 0 ] || git hash-object --no-filters -- "$@"
  } | git hash-object --stdin
)
resolve_template() ( # <root> <key> <builder> [<arg>...] -> <root>/<key>/repo, <key> folding the args; built once per root
  remove_git_env_leaks
  local _tc_r=$1 _tc_k=$2 _tc_l _tc_n; shift 2
  if [ "$#" -gt 1 ]; then
    _tc_k=$({ printf 'template-cache args v1\n%s\n' "$_tc_k"; printf '%q\n' "${@:2}"; } | git hash-object --stdin) \
      || { echo "template-cache: the key of $1's arguments could not be derived" >&2; return 2; }
  fi
  local _tc_dir="$_tc_r/$_tc_k" _tc_s="$_tc_r/.stage-$_tc_k-$BASHPID"
  local -a _tc_c=(-c core.autocrlf=false -c core.hooksPath= -c commit.gpgsign=false -c user.name=t -c user.email=t@e)
  if [ -e "$_tc_dir/ready" ]; then
    echo "template: ${_tc_k:0:8} reused" >&2; printf '%s\n' "$_tc_dir/repo"; return 0
  fi
  mkdir -p "$_tc_s/repo" || return 2
  if ! ( cd "$_tc_s/repo" && "$@" ) >&2; then
    rm -rf "$_tc_s"; echo "template-cache: the builder $1 failed, so no template was made" >&2; return 2
  fi
  [ -e "$_tc_s/repo/.git" ] || git -C "$_tc_s/repo" init -q --template= || { rm -rf "$_tc_s"; return 2; }
  git -C "$_tc_s/repo" "${_tc_c[@]}" add -A || { rm -rf "$_tc_s"; return 2; }
  if ! git -C "$_tc_s/repo" "${_tc_c[@]}" commit -q -m base >/dev/null 2>&1; then
    # NOTHING TO COMMIT is a builder that committed its own tree, and only that is not a failure.
    git -C "$_tc_s/repo" rev-parse -q --verify 'HEAD^{commit}' >/dev/null && git -C "$_tc_s/repo" diff --cached --quiet \
      || { rm -rf "$_tc_s"; echo "template-cache: the commit of $1's tree failed" >&2; return 2; }
  fi
  git -C "$_tc_s/repo" config --local --list > "$_tc_s/config-all" || { rm -rf "$_tc_s"; return 2; }
  : > "$_tc_s/config-pins"
  while IFS= read -r _tc_l; do
    _tc_l=${_tc_l%$'\r'}; _tc_n=${_tc_l%%=*}
    case $_tc_n in
      remote.*|branch.*|core.repositoryformatversion|core.filemode|core.bare|core.logallrefupdates) ;;
      core.symlinks|core.ignorecase|core.precomposeunicode|'') ;;
      *) printf '%s\n' "$_tc_l" >> "$_tc_s/config-pins" ;;
    esac
  done < "$_tc_s/config-all"
  rm -f "$_tc_s/config-all"; : > "$_tc_s/ready"
  # `mv -T` FAILS onto the key directory, which is never empty; a plain `mv` would nest the stage in it.
  if mv -T "$_tc_s" "$_tc_dir" 2>/dev/null; then
    echo "template: ${_tc_k:0:8} built" >&2
  else
    rm -rf "$_tc_s"
    [ -e "$_tc_dir/ready" ] || { echo "template-cache: could not place $_tc_dir" >&2; return 2; }
    echo "template: ${_tc_k:0:8} reused" >&2
  fi
  printf '%s\n' "$_tc_dir/repo"
)
build_template_clone() ( # <template repo> <dest> -> a --shared clone carrying the template's config pins and no remote
  remove_git_env_leaks
  local _tc_l; local -a _tc_p=()
  while IFS= read -r _tc_l; do [ -n "$_tc_l" ] && _tc_p+=(-c "$_tc_l"); done < "${1%/*}/config-pins" || return 2
  git -c core.autocrlf=false clone --shared --quiet --template= -o template-source ${_tc_p[@]+"${_tc_p[@]}"} "$1" "$2" \
    && git -C "$2" remote remove template-source
)
read_template_mode() { # <python> <policy.py> -> per-case or shared: tests.fixture-templates, shared unless the reader says per-case
  local _tc_v
  if [ -n "${1:-}" ] && [ -f "${2:-}" ] && _tc_v=$("$1" "$2" get tests.fixture-templates 2>/dev/null) \
     && [ "${_tc_v%$'\r'}" = per-case ]; then echo per-case; else echo shared; fi
}
# <<< template_cache_sh
# The root is this run's own, under $tmp, unless a bar's owned $WORK holds it; the switch is read once.
# FX_INPUTS are the files a tree half copies or calls, named under $SRC in git's path form, because
# `git hash-object --stdin-paths` refuses an MSYS path; the suite file stands for the helpers it calls.
FX_ROOT=$(SELFTEST_ROOT=$tmp resolve_template_root) || exit 2
_fx_mode=$(read_template_mode "$_rkd_py" "$SRC/$KIT_REL/$PK/policy.py")
# POLICY_COPY is what a fixture's copy of the policy reader needs to answer (TOOL-dSteadyBar-5): the reader,
# each module beside it that it imports, and each data file beside it but the kit descriptor. Derived, so an
# import the reader gains reaches every fixture; the PK arm below reds on one this reading misses.
POLICY_COPY=()
for _pk_f in policy $(sed -nE 's/^ *(import|from) ([a-z_]+).*/\2/p' "$SRC/$KIT_REL/$PK/policy.py" | sort -u); do
  [ ! -f "$SRC/$KIT_REL/$PK/$_pk_f.py" ] || POLICY_COPY+=("$SRC/$KIT_REL/$PK/$_pk_f.py")
done
for _pk_f in "$SRC/$KIT_REL/$PK"/*.toml; do [ "${_pk_f##*/}" = kit.toml ] || POLICY_COPY+=("$_pk_f"); done
write_policy_kit() { mkdir -p "$1" && cp "${POLICY_COPY[@]}" "$1/"; } # <dest dir> -> the policy reader and its data files there
FX_INPUTS=()
for _fx_f in "$SRC/.githooks/pre-push.test.sh" "$SRC/.githooks/pre-push" "${POLICY_COPY[@]}" \
             "$SRC/$RUN_GATES_DIR/gate-fingerprint.sh"; do
  [ ! -f "$_fx_f" ] || FX_INPUTS+=("$_fx_f")
done
declare -A FX_MEMO=()   # the %q text of a tree half and its arguments -> its template, then both objects dirs
run_tree_in_stage() { # <tree fn> [<arg>...] -> the tree half in resolve_template's stage: the stage its fixture dir, repo its work dir
  "$1" "${PWD%/*}" "$PWD" "${@:2}"
}
build_pushed_fixture() { # <dir> <work name> <tree fn> [<arg>...] -> a pushed fixture at <dir>: the tree half in place, or
  # under FX_TEMPLATE=1 and `shared` a copy of its template for those arguments, borrowing the template's objects
  local d=$1 w=$2 fn=$3 a v t o r x n; local -a e src skip dst; shift 3
  if [ "${FX_TEMPLATE:-}" != 1 ] || [ "$_fx_mode" = per-case ]; then "$fn" "$d" "$d/$w" "$@"; return; fi
  printf -v a '%q ' "$fn" "$@"; v=${FX_MEMO[$a]:-}
  if [ -z "$v" ]; then
    # The tree half's arguments key its template through resolve_template's own fold (TOOL-dQuietDisk-37
    # S6); the `cd` keeps the key's repository discovery away from the caller's directory.
    x=$(cd "$tmp" && derive_template_key "$fn" ${FX_INPUTS[@]+"${FX_INPUTS[@]}"}) \
      && t=$(resolve_template "$FX_ROOT" "$x" run_tree_in_stage "$fn" "$@") \
      && o=$(cd "$t/.git/objects" && { pwd -W 2>/dev/null || pwd; }) \
      && r=$(cd "${t%/*}/remote.git/objects" && { pwd -W 2>/dev/null || pwd; }) || return 1
    v=$t$'\t'$o$'\t'$r; FX_MEMO[$a]=$v
  fi
  t=${v%%$'\t'*}; v=${v#*$'\t'}; o=${v%%$'\t'*}; r=${v#*$'\t'}
  mkdir -p "$d/$w/.git/objects/info" "$d/$w/.git/objects/pack" "$d/remote.git/objects/info" "$d/remote.git/objects/pack" \
    && cp -a "${t%/*}/hooks" "$d/" || return 1
  # Each entry list is a builtin glob, dotfiles included: the work tree but .git, .git and remote.git but objects.
  src=("$t" "$t/.git" "${t%/*}/remote.git"); skip=(.git objects objects); dst=("$d/$w" "$d/$w/.git" "$d/remote.git")
  for x in 0 1 2; do
    e=()
    for n in "${src[x]}"/* "${src[x]}"/.[!.]* "${src[x]}"/..?*; do
      [ -e "$n" ] && [ "${n##*/}" != "${skip[x]}" ] && e+=("$n")
    done
    [ "${#e[@]}" -eq 0 ] || cp -a "${e[@]}" "${dst[x]}/" || return 1
  done
  printf '%s\n' "$o" > "$d/$w/.git/objects/info/alternates" && printf '%s\n' "$r" > "$d/remote.git/objects/info/alternates" \
    && git -C "$d/$w" config core.hooksPath "$d/hooks" && git -C "$d/$w" config remote.origin.url "$d/remote.git"
}
read_native_dir() { ( [ -d "${1:-}" ] && CDPATH= cd -- "$1" && { pwd -W 2>/dev/null || pwd; } ); } # <dir> -> its long native path, or nothing where it is no directory
fail=0
ok() { echo "  ok   — $1"; }
bad() { echo "  FAIL — $1"; fail=1; }
# The scratch repo is `git init`+`remote add` (origin/HEAD unset); pin the default so the hook's
# fail-CLOSED resolution doesn't refuse the gate cases (case 6 unsets it to test that path).
export GOV_DEFAULT_BRANCH=main
# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true.
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
# THE DECLARED TEST ESCAPE (TOOL-aRepatriatedFork-5, from adopter nc's PKG-dCandidLodestar-5). Every
# stub below is an mktemp script, which is untracked by construction, and the hook refuses an
# untracked merge bar. Without this the whole file would test a refusal path and nothing else.
# Cases 25-27 unset it deliberately.
export GOV_GATE_CMD_TEST=1
# GATE_SELFTESTS IS AN INPUT, NEVER INHERITED (TOOL-dRedressedBar-1 S4): predicate 8 forces a FULL
# decision whenever it is set, and the bar exports it, so every push below would grade that forcing
# case. Cleared once, here, for every arm; an arm that grades it sets its own value on its push.
unset GATE_SELFTESTS

# Isolate ONLY the pre-push hook (a scratch hooks dir) so the repo's pre-commit branch-guard does not
# fire on the test's own setup commits. A clone does NOT carry core.hooksPath — set it explicitly.
mkdir -p "$tmp/hooks"
cp "$SRC/.githooks/pre-push" "$tmp/hooks/pre-push"

git init -q --template= --bare "$tmp/remote.git"
git init -q --template= "$tmp/work"
cd "$tmp/work" || exit 2
git config core.hooksPath "$tmp/hooks"
git commit -q --allow-empty -m init
git branch -M main
git remote add origin "$tmp/remote.git"

# case 0 — a raw default-branch push with NO push-main marker is refused (TOOL-aLeasedGauntlet-1).
git commit -q --allow-empty -m c0
if git push -q origin main >/dev/null 2>&1; then bad "0 raw push (no marker) must be refused"; else ok "0 raw push (no marker) refused"; fi
# The remaining cases exercise the GATE — set the marker push-main would set (the hook only CHECKS it).
touch "$(git rev-parse --git-dir)/push-main-active"

red="$tmp/red.sh";   printf '#!/usr/bin/env bash\necho "FAKE LEG failed"; exit 1\n' > "$red"
green="$tmp/green.sh"; printf '#!/usr/bin/env bash\nexit 0\n' > "$green"

# case 1 — push to main with a RED gate → blocked (non-zero push).
if GOV_GATE_CMD="bash $red" git push -q origin main >/dev/null 2>&1; then bad "1 red gate must block a main push"; else ok "1 red gate blocks a main push"; fi
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${probe_n:-1} assertions)" || echo "FAIL (${probe_n:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

# case 2 — push to main with a GREEN gate → proceeds (the gate actually ran).
if GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1; then ok "2 green gate lets a main push through"; else bad "2 green gate must let a main push through"; fi

# case 3 — push a NON-main ref → hook skips the gate, so even a RED stub proceeds.
git checkout -q -b feature
git commit -q --allow-empty -m f
if GOV_GATE_CMD="bash $red" git push -q origin feature >/dev/null 2>&1; then ok "3 non-main ref skips the gate"; else bad "3 non-main ref must skip the gate"; fi

# case 4 — push a DIFFERENTLY-NAMED local ref to main (feature:refs/heads/main) with RED → blocked.
#          Proves classification is on the remote_ref (3rd field), not the local ref name.
if GOV_GATE_CMD="bash $red" git push -q origin feature:refs/heads/main >/dev/null 2>&1; then bad "4 renamed local ref to main must be gated"; else ok "4 renamed local ref to main is gated (3rd-field classify)"; fi

# case 5 — multi-ref push including main (a new main commit + feature) with RED → blocked.
git checkout -q main
git commit -q --allow-empty -m m2
if GOV_GATE_CMD="bash $red" git push -q origin main feature >/dev/null 2>&1; then bad "5 multi-ref push incl. main must be gated"; else ok "5 multi-ref push incl. main is gated"; fi

# case 6 — fail CLOSED when the default branch is unresolvable (origin/HEAD unset AND GOV_DEFAULT_BRANCH
#          unset): the hook must REFUSE, not silently assume 'main' and BYPASS the gate on a non-main default.
git checkout -q main
msg=$( ( unset GOV_DEFAULT_BRANCH; GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"determine the default branch"*) ok "6 unresolvable default branch → fail closed" ;;
  *) bad "6 expected fail-closed refusal, got: ${msg:-<push SUCCEEDED>}" ;;
esac

# case 7 — a NON-EMPTY but meaningless GOV_DEFAULT_BRANCH must be refused, not classified against.
#          Reproduced as a live, repo-wide bypass on 2026-08-11: the loop never matched, main_local
#          stayed empty, and the hook exited 0 down the "nothing to gate" path — skipping the lander
#          refusal AND the full bar. Case 6 covers an EMPTY value; this is the worse, non-empty one.
git checkout -q main
git commit -q --allow-empty -m c7
msg=$( ( GOV_DEFAULT_BRANCH=nosuchthing GOV_GATE_CMD="bash $red" git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"no branch in this clone"*) ok "7 non-empty but unresolvable default branch → refused" ;;
  *) bad "7 expected a refusal, got: ${msg:-<push SUCCEEDED — the whole bar was skipped>}" ;;
esac
# case 7c — the LIVE CONTROL for 7, one variable changed: the honest value on the same tree must reach
#           the gate and be blocked BY THE GATE, not by the classification refusal. Without this, case
#           7 would also pass against a hook that refuses everything.
# NOTE: both streams here. The hook's gate-RED line goes to STDOUT while its refusals go to stderr,
# so the stderr-only capture used above would have discarded exactly the evidence this control needs.
msg=$( ( GOV_DEFAULT_BRANCH=main GOV_GATE_CMD="bash $red" git push -q origin main 2>&1 ) )
case "$msg" in
  *"gate RED"*) ok "7c control — the honest value classifies, and the gate runs" ;;
  *) bad "7c control expected the gate to run, got: ${msg:-<push SUCCEEDED>}" ;;
esac

# case 8 — once a default branch IS observable, the environment may only AGREE with it. This is the
#          shape the real repo is in (refs/remotes/origin/HEAD is set there), and it is why the
#          reproduced bypass is closed rather than merely made harder: `feature` exists, so this is
#          refused for DISAGREEING, not for being unresolvable. Runs last: it sets origin/HEAD.
git remote set-head origin main >/dev/null 2>&1
git commit -q --allow-empty -m c8
msg=$( ( GOV_DEFAULT_BRANCH=feature GOV_GATE_CMD="bash $red" git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"does not observe as the default"*) ok "8 env disagreeing with the observed default → refused" ;;
  *) bad "8 expected a refusal, got: ${msg:-<push SUCCEEDED — the whole bar was skipped>}" ;;
esac

# case 8b — THE VERDICT FILES' CLEAR RUNS ONLY ON A DEFAULT-BRANCH PUSH (TOOL-dPlacedRequest-11 S4).
#           A lander's three files are planted and a non-default ref is pushed, as a claim beat
#           landing mid-bar pushes one: all three must be left byte-identical. Then a default-branch
#           push with a red bar must still clear them before it writes its own: the refusal reads
#           `gate-red` and the planted allow record is gone. Both under `env -u GOV_REMOTE -u
#           GOV_DEFAULT_BRANCH`, so the observed origin/HEAD case 8 set decides, never an exported
#           value. RED with the clear restored above the ref loop: the non-default push removes all
#           three. WHAT THIS DOES NOT CHECK: a pre-loop `default-branch` refusal on a non-default
#           push, which still overwrites the refusal file (§3 of the unit's spec).
c8b_gd=$(git rev-parse --git-dir)
git checkout -q feature; git commit -q --allow-empty -m c8b
printf 'gate-red\tplanted\n' > "$c8b_gd/pre-push-refusal"; printf 'bar\tplanted\n' > "$c8b_gd/pre-push-bar"
printf 'allow\tplanted\n' > "$c8b_gd/pre-push-allow"
c8b_h0=$(cat "$c8b_gd/pre-push-refusal" "$c8b_gd/pre-push-bar" "$c8b_gd/pre-push-allow" | git hash-object --stdin)
env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH GOV_GATE_CMD="bash $red" git push -q origin feature >/dev/null 2>&1; c8b_rc=$?
c8b_h1=$(cat "$c8b_gd/pre-push-refusal" "$c8b_gd/pre-push-bar" "$c8b_gd/pre-push-allow" 2>/dev/null | git hash-object --stdin)
[ "$c8b_rc" = 0 ] && [ "$c8b_h0" = "$c8b_h1" ] \
  && ok "8b a non-default push leaves the three verdict files byte-identical" \
  || bad "8b a non-default push moved the verdict files or failed: rc=$c8b_rc"
git checkout -q main; git commit -q --allow-empty -m c8b-main
env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH GOV_GATE_CMD="bash $red" git push -q origin main >/dev/null 2>&1; c8b_rc=$?
c8b_tok=$(cut -f1 "$c8b_gd/pre-push-refusal" 2>/dev/null)
[ "$c8b_rc" != 0 ] && [ "$c8b_tok" = gate-red ] && [ ! -e "$c8b_gd/pre-push-allow" ] \
  && ok "8b a default-branch push still clears the planted files before its own verdict" \
  || bad "8b a default-branch push did not clear the planted allow record, or wrote no gate-red: rc=$c8b_rc token=$c8b_tok allow=$([ -e "$c8b_gd/pre-push-allow" ] && echo present || echo absent)"

# case 9 — THE RED IS ATTRIBUTED AGAINST THE LANDING BASE (TOOL-dDerivedDocket-23 AC7). The runner is
#          handed GATE_ATTRIBUTE = the REMOTE sha git feeds the hook on stdin, never the local one: a
#          red attributed against the tree that has it reads every red as inherited. The hook is
#          driven DIRECTLY with a hand-fed stdin line, because only then are both shas known to the
#          arm, and a fake runner prints its environment and exits 3 so the hook's exit is visible.
git checkout -q main
git commit -q --allow-empty -m c9
_c9r=$(git ls-remote origin refs/heads/main | cut -f1)
_c9l=$(git rev-parse HEAD)
envr="$tmp/envr.sh"
printf '#!/usr/bin/env bash\nprintf "ATTR=%%s\\n" "${GATE_ATTRIBUTE:-}"\nexit %s\n' 3 > "$envr"
msg=$( GATE_ATTRIBUTE= GOV_GATE_CMD="bash $envr" bash "$tmp/hooks/pre-push" origin "$tmp/remote.git" \
       <<<"refs/heads/main $_c9l refs/heads/main $_c9r" 2>&1 ); _c9rc=$?
if [ -z "$_c9r" ] || [ "$_c9r" = "$_c9l" ]; then
  bad "9 precondition — the remote and local shas must both exist and differ, or the arm grades nothing"
else
  case "$msg" in
    *"ATTR=$_c9r"*) ok "9 the runner is handed GATE_ATTRIBUTE = the remote sha fed on stdin" ;;
    *"ATTR=$_c9l"*) bad "9 the hook exported its LOCAL sha, which attributes a red against the tree that has it" ;;
    *) bad "9 GATE_ATTRIBUTE did not reach the runner as the remote sha: ${msg:-<no output>}" ;;
  esac
  [ "$_c9rc" = 3 ] && ok "9 the hook's exit is the runner's (3)" || bad "9 the hook exited $_c9rc where the runner exited 3"
fi
# 9b — THE CONTROL: a remote sha of all zeroes is a branch the remote does not have, and exports nothing.
_c9z=0000000000000000000000000000000000000000
msg=$( GATE_ATTRIBUTE= GOV_GATE_CMD="bash $envr" bash "$tmp/hooks/pre-push" origin "$tmp/remote.git" \
       <<<"refs/heads/main $_c9l refs/heads/main $_c9z" 2>&1 )
case "$msg" in
  *"ATTR=$_c9z"*) bad "9b an all-zero remote sha was exported as a base to attribute against" ;;
  *"ATTR="*) ok "9b an all-zero remote sha exports no GATE_ATTRIBUTE" ;;
  *) bad "9b the runner did not run, so the control grades nothing: ${msg:-<no output>}" ;;
esac

# case 9c — THE CLAIM FAST PATH ADMITS A PARENTED BEAT (TOOL-dPlacedRequest-34 AC24, AC25). A commit over
#           the empty tree parented on another such commit, an unattended run's claim beat, is pushed
#           alone to a non-default ref, the hook driven directly as in case 9 with a stub
#           `straggler-guard.sh` beside it that prints a marker when sourced. The live hook prints no
#           marker; a commit carrying a file prints it, the control that the stub is reachable at all;
#           and a copy staged back to the base predicate, a parent `missing` and nothing else, prints it
#           for the beat, so the two predicates are seen to differ. RED is the parented shape taking the
#           slow path. WHAT THIS DOES NOT CHECK: the library's own setup, which the stub stands in for.
c9c_z=0000000000000000000000000000000000000000
c9c_t=$(git hash-object -w -t tree --stdin </dev/null)
c9c_0=$(git commit-tree "$c9c_t" -m "gov-claim fx/build")
c9c_1=$(git commit-tree "$c9c_t" -p "$c9c_0" -m "gov-claim fx/build")
c9c_b=$(printf 'x\n' | git hash-object -w --stdin)
c9c_f=$(git commit-tree "$(printf '100644 blob %s\tc9c.txt\n' "$c9c_b" | git mktree)" -m c9c-file)
for c9c_d in live base; do
  mkdir -p "$tmp/c9c-$c9c_d"
  cp "$tmp/hooks/pre-push" "$tmp/c9c-$c9c_d/pre-push"
  printf '%s\n' 'echo "STRAGGLER-GUARD-SOURCED"' > "$tmp/c9c-$c9c_d/straggler-guard.sh"
done
sed 's/ || \[ "\${_sg_rows\[_sg_i + 2\]}" = "tree 0" \]//' "$tmp/hooks/pre-push" > "$tmp/c9c-base/pre-push"
run_c9c() { # hook dir · sha -> the hook's output for one push of that sha to refs/gov/leases/fx/build
  GOV_GATE_CMD="bash $green" bash "$tmp/c9c-$1/pre-push" origin "$tmp/remote.git" \
    <<<"refs/gov/leases/fx/build $2 refs/gov/leases/fx/build $c9c_z" 2>&1
}
if cmp -s "$tmp/hooks/pre-push" "$tmp/c9c-base/pre-push"; then
  bad "9c the staged base predicate changed nothing, so the hook no longer spells the parented test this arm stages away"
else
  case "$(run_c9c live "$c9c_1")" in *STRAGGLER-GUARD-SOURCED*) bad "9c AC24 a parented claim beat pushed alone took the slow path, the straggler layer sourced" ;;
    *) ok "9c AC24 a parented claim beat pushed alone sources no straggler-guard.sh" ;; esac
  case "$(run_c9c live "$c9c_f")" in *STRAGGLER-GUARD-SOURCED*) ok "9c control — a commit carrying a file sources the stub" ;;
    *) bad "9c control — a commit carrying a file did not source the stub, so the marker grades nothing" ;; esac
  case "$(run_c9c base "$c9c_1")" in *STRAGGLER-GUARD-SOURCED*) ok "9c AC25 the base predicate sends the same beat down the slow path" ;;
    *) bad "9c AC25 the base predicate also skipped the parented beat, so the two predicates read alike" ;; esac
fi

# ============================================================================================
# THE BOUNDARY DECIDES. One arm per forcing predicate, plus the one that matters most: the arm
# proving a scoped run is EVER chosen. Without it every predicate below is satisfied by a hook
# that forces unconditionally — which is the hook this unit replaced, passing its own tests.
#
# The gate is stubbed, so what these grade is the DECISION LINE the hook prints, not a bar run.
decide() {   # -> the hook's decision line for a push of the current main
  # A COMMIT FIRST, because a push with nothing to send never invokes the hook at all — and a hook
  # that did not run is indistinguishable from one that decided nothing. Earlier cases have already
  # pushed main, so without this every arm below reads an empty line and reports a failure that is
  # really 'there was no push'.
  git commit -q --allow-empty -m "decide $RANDOM" >/dev/null 2>&1
  # BOTH streams. The refusal cases above capture stderr only, because a refusal is an error; the
  # decision line is ordinary progress output on STDOUT, and `1>/dev/null` threw it away — which
  # read as 'the hook made no decision' rather than 'the arm looked in the wrong place'.
  # GATE_SELFTESTS IS CLEARED, NOT INHERITED. It is an INPUT to the decision this function grades
  # (TOOL-dUnstalledConvoy-27's predicate 8), and the bar itself exports it — so under
  # `GATE_SELFTESTS=1 run-gates.sh` every arm below silently switched to the forcing case and the
  # control arm reported a hook bug that was really an uncontrolled input.
  ( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 ) | grep -m1 -E 'gate on main push' || true
}
stamp() {    # write a full-green record naming a sha, with a reproducible fingerprint
  # $2, when given, is the `selftests` value the record claims. OMITTED writes no key at all, which
  # is the shape of every record written before TOOL-dUnstalledConvoy-26 and is what AC4 grades.
  local sha=$1 st=${2-} gd; gd=$(git rev-parse --git-dir)
  local fp=""
  [ -x $KIT_REL/${RUN_GATES}/gate-fingerprint.sh ] && fp=$(bash $KIT_REL/${RUN_GATES}/gate-fingerprint.sh "$sha" 2>/dev/null)
  printf 'sha\t%s\nfingerprint\t%s\nmanifest_blob\t%s\nrun_id\ttest\n' \
    "$sha" "$fp" "$(git hash-object -- gate-legs.json 2>/dev/null)" > "$gd/gate-full-green"
  [ -n "$st" ] && printf 'selftests\t%s\n' "$st" >> "$gd/gate-full-green"
  return 0
}
run_push_selftests() {   # the hook's decision line for a push made WITH the self-test switch on
  git commit -q --allow-empty -m "decide-on $RANDOM" >/dev/null 2>&1
  ( GATE_SELFTESTS=1 GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 ) | grep -m1 -E 'gate on main push' || true
}

# --- the control FIRST: a fresh, covered record must choose SCOPED ---------------------------
stamp "$(git rev-parse HEAD)"
line=$(decide)
case "$line" in
  *"scoped gate"*) ok "9 control — a current, covered recorded green chooses a SCOPED run" ;;
  *) bad "9 a current recorded green did not produce a scoped run, so every forcing arm below is vacuous: ${line:-<no decision line>}" ;;
esac

# --- no record at all -------------------------------------------------------------------------
rm -f "$(git rev-parse --git-dir)/gate-full-green"
case "$(decide)" in
  *"FULL gate"*"no recorded full green"*) ok "10 no recorded green → FULL, and the reason says so" ;;
  *) bad "10 an absent record did not force a full run" ;;
esac

# --- a record naming a sha that is not an ancestor of the pushed tip --------------------------
stamp "0000000000000000000000000000000000000000"
case "$(decide)" in
  *"FULL gate"*) ok "11 a record naming an unreachable sha → FULL" ;;
  *) bad "11 a record naming an unreachable sha did not force" ;;
esac

# --- the record is further behind than the declared bound -------------------------------------
base_sha=$(git rev-parse HEAD)
lagbound=$(grep -m1 -oE 'GATE_FULL_MAX_LAG=[0-9]+' "$tmp/hooks/pre-push" | grep -oE '[0-9]+')
# READ FROM THE HOOK rather than pinned here: a bound written into this arm is satisfied by
# whatever the source happens to say, including a value that makes the arm unreachable.
if [ -z "$lagbound" ]; then
  bad "12 could not read GATE_FULL_MAX_LAG out of the hook, so the lag arm has no bound to grade"
else
  i=0; while [ "$i" -le "$lagbound" ]; do i=$((i+1)); echo "lag $i" >> lagfile.txt; git add -A >/dev/null 2>&1; git commit -qm "lag $i" >/dev/null 2>&1; done
  stamp "$base_sha"
  case "$(decide)" in
    *"FULL gate"*"first-parent landings behind the tip"*) ok "12 a record more than GATE_FULL_MAX_LAG=$lagbound first-parent landings back → FULL" ;;
    *) bad "12 a stale-by-lag record did not force a full run" ;;
  esac
fi

# --- 12b: the lag is counted in FIRST-PARENT LANDINGS (TOOL-aFrugalTurnstile-1 AC1; arm 12 is AC2) ---
# A green at a branch tip, then main takes a 12-commit --no-ff landing, then the branch lands --no-ff.
# All-commit counting charged the green 14 for that and forced FULL; first-parent counting charges the
# two landings plus decide's own commit. Arm 12 above keeps the linear run past the bound forcing.
git checkout -q -b ft-feat >/dev/null 2>&1
echo f > ftfeat.txt; git add ftfeat.txt >/dev/null 2>&1; git commit -qm "ft feat" >/dev/null 2>&1
stamp "$(git rev-parse HEAD)"
git checkout -q main >/dev/null 2>&1; git checkout -q -b ft-side >/dev/null 2>&1
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
  echo "$i" > ftside.txt; git add ftside.txt >/dev/null 2>&1; git commit -qm "ft side $i" >/dev/null 2>&1
done
git checkout -q main >/dev/null 2>&1
git merge -q --no-ff -m "land ft-side" ft-side >/dev/null 2>&1
git merge -q --no-ff -m "land ft-feat" ft-feat >/dev/null 2>&1
case "$(decide)" in
  *"scoped gate"*"first-parent landing(s) back"*) ok "12b a branch green landed after a 12-commit landing scopes, counted in first-parent landings" ;;
  *) bad "12b a branch green behind two first-parent landings did not scope" ;;
esac

# --- 12c: a record earned on ANOTHER leg manifest (TOOL-aFrugalTurnstile-1 AC3) -----------------
stamp "$(git rev-parse HEAD)"
printf 'manifest\t%s\n' elsewhere/legs.json >> "$(git rev-parse --git-dir)/gate-full-green"
case "$(decide)" in
  *"FULL gate"*"leg manifest elsewhere/legs.json"*"reads gate-legs.json"*) ok "12c a record naming a foreign manifest → FULL, naming both manifests" ;;
  *) bad "12c a record earned on elsewhere/legs.json did not force FULL with both paths named" ;;
esac

# --- the pushed diff touches the leg manifest -------------------------------------------------
stamp "$(git rev-parse HEAD)"
case "$(decide)" in *"scoped gate"*) : ;; *) bad "13 precondition — could not get back to a scoped decision" ;; esac
prev=$(git rev-parse HEAD)
# AT THE ROOT, which the hook's ladder finds with no declaration (TOOL-aRepatriatedFork-24 S2). A
# manifest under a prefix this fixture never declares is the refusal case the AC3 arm below grades.
printf '%s\n' '[{"name":"x","argv":["bash","x.sh"]}]' > gate-legs.json
git add -A >/dev/null 2>&1; git commit -qm "touch the manifest" >/dev/null 2>&1
stamp "$prev"
case "$(decide)" in
  *"FULL gate"*) ok "14 a diff touching the leg manifest → FULL (the scoping rules themselves moved)" ;;
  *) bad "14 a diff that moved the leg manifest did not force a full run" ;;
esac

# --- and the decision is ALWAYS announced -----------------------------------------------------
case "$(decide)" in
  *"gate on main push"*) ok "15 the boundary prints its decision and its reason on one line, every time" ;;
  *) bad "15 the boundary made a decision without announcing it" ;;
esac
# --- 19-23: THE SWITCH FIELD IS READ (TOOL-dUnstalledConvoy-27) -------------------------------
# The stamp records whether the kit-subject legs ran. Written and never read, that field is a byte
# nobody consults and the boundary trusts a partial bar as a whole one. The relation is COVERAGE,
# not equality: a record that covered MORE still satisfies a push that needs less.
cd "$tmp/work" || exit 2

# 19 — a record earned switch-OFF does not satisfy a switch-ON push. This is the only direction
#      that forces, and it is the one the whole unit is for.
stamp "$(git rev-parse HEAD)" 0
line=$(run_push_selftests)
case "$line" in
  *"FULL gate"*) ok "19 a switch-OFF record offered for a switch-ON push → FULL" ;;
  *) bad "19 a record that never ran the kit self-tests satisfied a push that does: ${line:-<no decision line>}" ;;
esac

# 20 — and the reason NAMES the switch. A run forced for an unstated reason teaches its operator
#      nothing, and this line is the only window into the decision.
case "$line" in
  *"kit self-tests"*"HELD"*) ok "20 and the forcing reason names the switch" ;;
  *) bad "20 the boundary forced without saying the switch was why: ${line:-<no decision line>}" ;;
esac

# 21 — AC4: a record with NO switch key at all reads as OFF. Every stamp written before the parent
#      unit lacks the key, and reading its absence as 'covered everything' would make each of them
#      certify legs it never ran.
stamp "$(git rev-parse HEAD)"
case "$(run_push_selftests)" in
  *"FULL gate"*"kit self-tests"*) ok "21 a record with NO switch key reads as OFF" ;;
  *) bad "21 a record missing the switch key was treated as covering the kit self-tests" ;;
esac

# 22 — COVERAGE, not equality: a record earned switch-ON satisfies a switch-OFF push. Equality here
#      would force a full run on every adopter's ordinary push and delete the parent unit's saving.
stamp "$(git rev-parse HEAD)" 1
case "$(decide)" in
  *"scoped gate"*) ok "22 a switch-ON record satisfies a switch-OFF push (coverage, not equality)" ;;
  *) bad "22 a STRONGER record forced a full run, which is equality wearing coverage's name" ;;
esac

# 23 — its control: switch-ON record, switch-ON push. Without this, an implementation that forced
#      on every switch-ON push would still pass 19 through 22.
stamp "$(git rev-parse HEAD)" 1
case "$(run_push_selftests)" in
  *"scoped gate"*) ok "23 control — a switch-ON record satisfies a switch-ON push" ;;
  *) bad "23 a record that covered the kit self-tests did not satisfy a push that runs them" ;;
esac

# 23b — TOOL-aSparedSpawn-12 AC7: a `selftests changed` record, which run-gates writes for a
#       `GATE_SELFTESTS=changed` run that held every suite whose kit did not move, is a PARTIAL tier.
#       Predicate 8 is unedited and must read it as not covering a switch-ON push, and as covering a
#       switch-OFF one, since the 2026-08-27 default holds every suite anyway.
stamp "$(git rev-parse HEAD)" changed
case "$(run_push_selftests)" in
  *"FULL gate"*"kit self-tests"*) ok "23b a selftests-changed record offered for a switch-ON push → FULL" ;;
  *) bad "23b a selftests-changed record satisfied a push that runs every kit self-test" ;;
esac
stamp "$(git rev-parse HEAD)" changed
case "$(decide)" in
  *"scoped gate"*) ok "23c a selftests-changed record satisfies a switch-OFF push" ;;
  *) bad "23c a selftests-changed record forced a switch-OFF push, which no held record does" ;;
esac

# 24 — THE HOOK SOURCES THE REPOSITORY'S OWN GATE POLICY. TOOL-dUnstalledConvoy-28 moved gov's
#      GATE_SELFTESTS out of this hook — which ships verbatim to every push-main adopter — and into
#      `.githooks/gate-env.sh`, which no kit claims. The MECHANISM travels and the CHOICE does not,
#      and until now nothing anywhere arms the mechanism half: delete the two source lines and every
#      other arm in this file stays green while gov silently stops running its own kit self-tests.
#      Driven through the DECISION, not through the environment: the switch is only observable here
#      by what predicate 8 does with it.
mkdir -p "$tmp/work/.githooks"
printf '#!/usr/bin/env sh\nexport GATE_SELFTESTS=1\n' > "$tmp/work/.githooks/gate-env.sh"
git -C "$tmp/work" add -A >/dev/null 2>&1
stamp "$(git rev-parse HEAD)" 0
case "$(decide)" in
  *"FULL gate"*"kit self-tests"*) ok "24 the hook sources .githooks/gate-env.sh, so the repo's own switch reaches the decision" ;;
  *) bad "24 a gate-env.sh setting the switch did not reach the boundary — the sourcing is dead: $(decide)" ;;
esac
# ITS CONTROL: remove the file and the same push decides SCOPED again. Without it the arm above
# passes on a hook that forces unconditionally.
rm -f "$tmp/work/.githooks/gate-env.sh"
git -C "$tmp/work" add -A >/dev/null 2>&1
stamp "$(git rev-parse HEAD)" 0
case "$(decide)" in
  *"scoped gate"*) ok "24b control — with no gate-env.sh the same push is SCOPED" ;;
  *) bad "24b the boundary forced with no gate-env.sh present, so arm 24 proves nothing" ;;
esac

# --- 25-29b: WHICH BAR RAN (TOOL-aRepatriatedFork-5, adopter nc's PKG-dCandidLodestar-5) --------
# Until this unit `gate` was resolved from GOV_GATE_CMD with no check at all, and the decision line
# named the SCOPE of the run without naming WHAT ran. `GOV_GATE_CMD=true git push` landed a commit
# over a bar that never existed, under a line byte-identical to a full run's. THE ESCAPE IS UNSET IN
# EACH ARM BELOW rather than at the top, because every earlier case in this file depends on it.
# `.githooks/pre_push_bar_selftest.py` covers the evasions and disables the arms that refuse them.
cd "$tmp/work" || exit 2
printf '#!/usr/bin/env bash\nexit 0\n' > tracked-bar.sh
# DECLARED, since the hook refuses a tracked bar that `.unattended.conf` does not name as GATE_CMD
# (closing review round 1 M1); `.githooks/pre_push_bar_selftest.py` grades the undeclared case.
printf 'GATE_CMD="bash tracked-bar.sh"\n' > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "a tracked bar" >/dev/null 2>&1

# 25 — THE CONTROL FIRST: a bar this repo TRACKS is accepted with no escape. Without it, 26 and 27
#      are satisfied by a hook that refuses every value it is handed, which is its own outage.
git commit -q --allow-empty -m c25 >/dev/null 2>&1
if ( unset GOV_GATE_CMD_TEST; GOV_GATE_CMD="bash tracked-bar.sh" git push -q origin main >/dev/null 2>&1 ); then
  ok "25 control — a TRACKED bar command is accepted with no test escape"
else
  bad "25 a tracked bar was refused, so 26-27 prove only that the hook refuses everything"
fi

# 25c — a tracked bar that is NOT this kit's runner adopts no runner stamp (TOOL-aFrugalTurnstile-1
#       AC4): a green the runner earned proves the runner's legs, never this bar's, and no record of its
#       own exists (TOOL-dWitnessedBar-4 S4), so it pushes FULL and says why. The runner stamp is valid
#       and 1 landing back, so a hook without the non-runner force scopes from it and this arm reds; the
#       pushed file is one no earlier push carried, so no cover pass answers.
git commit -q --allow-empty -m c25c >/dev/null 2>&1
stamp "$(git rev-parse HEAD)"
printf 'c25c2\n' > c25c2.txt; git add c25c2.txt >/dev/null 2>&1; git commit -q -m c25c2 >/dev/null 2>&1
line=$( ( unset GOV_GATE_CMD_TEST; GATE_SELFTESTS= GOV_GATE_CMD="bash tracked-bar.sh" git push -q origin main 2>&1 ) | grep -m1 -E 'gate on main push' || true )
case "$line" in
  *"FULL gate"*"is not this kit's runner"*) ok "25c a non-runner bar with no record to adopt pushes FULL, naming why no runner stamp counts" ;;
  *) bad "25c a non-runner bar with no record to adopt did not refuse the runner stamp by name: ${line:-<no decision line>}" ;;
esac

# 26 — an UNTRACKED bar is refused. $green lives under mktemp, so it is untracked by construction —
#      the same shape every stub in this file has. GREEN, not red, deliberately: with a red stub the
#      push fails either way and the arm cannot tell a refusal from a bar doing its job.
git commit -q --allow-empty -m c26 >/dev/null 2>&1
msg=$( ( unset GOV_GATE_CMD_TEST; GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"does not track"*) ok "26 an UNTRACKED bar command is refused" ;;
  *) bad "26 expected a refusal naming the untracked bar, got: ${msg:-<push SUCCEEDED over a bar nobody has read>}" ;;
esac

# 26b — and a tracked name may not merely TRAIL the one that runs. `bash $green tracked-bar.sh`
#       ends in a tracked script and executes an untracked one, so a rule reading only the LAST
#       path-shaped token accepts it — gating the instance rather than the class.
git commit -q --allow-empty -m c26b >/dev/null 2>&1
msg=$( ( unset GOV_GATE_CMD_TEST; GOV_GATE_CMD="bash $green tracked-bar.sh" git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"does not track"*) ok "26b an untracked token is refused even when a tracked one follows it" ;;
  *) bad "26b a tracked name trailing an untracked command was accepted: ${msg:-<push SUCCEEDED>}" ;;
esac

# 27 — a value naming NO script at all is refused outright. `true` is the unit's own reproduction: a
#      real command that exits 0 and gates nothing.
git commit -q --allow-empty -m c27 >/dev/null 2>&1
msg=$( ( unset GOV_GATE_CMD_TEST; GOV_GATE_CMD=true git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"names no script"*) ok "27 GOV_GATE_CMD=true is refused — a no-op bar names nothing" ;;
  *) bad "27 'true' was accepted as the merge bar, got: ${msg:-<push SUCCEEDED with no bar at all>}" ;;
esac

# TOOL-cFencedWalk-7 AC4 — THE DEFAULT WAITS FOR THE RUNNER. This fixture resolves no kit runner, so with GOV_GATE_CMD unset the push must still be refused as "resolved
#      nowhere", even though `.unattended.conf` declares a tracked bar. Compared with an empty runner,
#      any declaration reads as "another bar", which is how the default used to skip that refusal.
git commit -q --allow-empty -m c-unresolved >/dev/null 2>&1
msg=$( ( unset GOV_GATE_CMD_TEST GOV_GATE_CMD; git push -q origin main 2>&1 1>/dev/null ) )
case "$msg" in
  *"the default bar is this tree's kit runner, and"*"resolved nowhere"*) ok "cFencedWalk-7 AC4 with the runner unresolved the declared default is not taken, and the push is refused" ;;
  *) bad "cFencedWalk-7 AC4 an unresolved runner must still refuse with GOV_GATE_CMD unset, got: ${msg:-<push SUCCEEDED>}" ;;
esac

# 28 — the escape DECLARES ITSELF. Under GOV_GATE_CMD_TEST the untracked stub is let through, and
#      the decision line says so. A silent waiver would be the defect wearing a test's name.
line=$(decide)
case "$line" in
  *"bar: STUB "*) ok "28 under the test escape the decision line marks the bar as a STUB" ;;
  *) bad "28 the test escape waived the check without saying so: ${line:-<no decision line>}" ;;
esac

# 29 — and the bar is named in BOTH arms. This line is the only durable record of which bar ran, and
#      a field added to one arm is half a record.
stamp "$(git rev-parse HEAD)"
line=$(decide)
case "$line" in
  *"scoped gate"*"bar: "*) ok "29 the SCOPED decision line names the bar that ran" ;;
  *) bad "29 the scoped arm reports a scope without naming the bar: ${line:-<no decision line>}" ;;
esac
rm -f "$(git rev-parse --git-dir)/gate-full-green"
line=$(decide)
case "$line" in
  *"FULL gate"*"bar: "*) ok "29b the FULL decision line names the bar that ran" ;;
  *) bad "29b the full arm reports a scope without naming the bar: ${line:-<no decision line>}" ;;
esac

# 30 — TOOL-dThriftyLanding-2: A GREEN FROM ANOTHER WORKTREE SERVES THIS PUSH. This fixture is a plain
#      clone, so its git dir IS the common dir and its own stamp is the primary's; a linked worktree's
#      runner writes `gate-full-green.shared` beside it. With no own stamp and a usable shared one, the
#      decision is scoped and names where its record came from; with an unusable shared one it is FULL
#      and names BOTH refusals, so neither is silent; and the own stamp still wins when it is usable.
_gd30=$(git rev-parse --git-dir)
rm -f "$_gd30/gate-full-green" "$_gd30/gate-full-green.shared"
printf 'sha\t%s\nfingerprint\t\nmanifest_blob\t\nrun_id\ttest\n' "$(git rev-parse HEAD)" > "$_gd30/gate-full-green.shared"
line=$(decide)
case "$line" in
  *"scoped gate"*"gate-full-green.shared"*) ok "30 a shared green from another worktree scopes the push and is named" ;;
  *) bad "30 a usable shared green was not adopted: ${line:-<no decision line>}" ;;
esac
printf 'sha\t%s\nfingerprint\t\nmanifest_blob\t\nrun_id\ttest\n' 0000000000000000000000000000000000000000 > "$_gd30/gate-full-green.shared"
line=$(decide)
case "$line" in
  *"FULL gate"*"no recorded full green"*"gate-full-green.shared"*"not an ancestor"*) ok "30b an unusable shared green forces FULL and both refusals are named" ;;
  *) bad "30b expected FULL naming the own and the shared refusal: ${line:-<no decision line>}" ;;
esac
stamp "$(git rev-parse HEAD)"
line=$(decide)
case "$line" in
  *"scoped gate"*" from "*) bad "30c a usable own stamp was passed over for a shared one: $line" ;;
  *"scoped gate"*) ok "30c control — a usable own stamp is adopted first, worded as before" ;;
  *) bad "30c control — a current own stamp did not scope: ${line:-<no decision line>}" ;;
esac
rm -f "$_gd30/gate-full-green" "$_gd30/gate-full-green.shared"

# --- 16-18: TOOL-dScrubbedConduit-1 S2/S5. A LINKED WORKTREE, because that is the shape this
# --- harness could not previously see. Every fixture above is `git init` plus `git init --bare`, and
# --- neither exports GIT_DIR into a hook — which is exactly why this class went unobserved here
# --- while an adopter hit it head-on. The fixture had to change for the RED to be observable.
SCRUB="GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_COMMON_DIR GIT_NAMESPACE GIT_PREFIX GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS"

# 16 — the hook still CARRIES the scrub. Asserted against the hook's own bytes so that deleting the
# unset line reds this arm, rather than the arm silently testing its own inlined copy.
miss=""
for v in $SCRUB; do
  grep -qE "^unset .*\b$v\b|^ +$v\b" "$tmp/hooks/pre-push" || miss="$miss $v"
done
if [ -n "$miss" ]; then
  bad "16 the hook no longer scrubs:$miss — a leg that git-inits a scratch repo can rewrite the shared config"
else
  ok "16 the hook scrubs every injected git variable before running anything"
fi
# GIT_EXEC_PATH must SURVIVE: it locates git's own helpers and clearing it breaks git rather than
# protecting it. A scrub that over-reaches is its own defect.
if grep -qE "^unset .*GIT_EXEC_PATH|^ +GIT_EXEC_PATH\b" "$tmp/hooks/pre-push"; then
  bad "16b the hook scrubs GIT_EXEC_PATH, which breaks git instead of protecting it"
else
  ok "16b the scrub leaves GIT_EXEC_PATH alone"
fi

# 17 — the MECHANISM, in a real linked worktree: unscrubbed it poisons the shared config, scrubbed it
# does not. Both directions, because a one-sided arm cannot tell a working scrub from a fixture that
# never reproduced the bug.
wt=$(mktemp -d)
( git init -q --template= "$wt/w" && cd "$wt/w" \
    && echo x > a && git add -A && git commit -qm init && git worktree add -q "$wt/lw" -b lw ) >/dev/null 2>&1
wtcfg="$wt/w/.git/config"
wtgd="$wt/w/.git/worktrees/lw"
if [ -d "$wtgd" ]; then
  git config --file "$wtcfg" core.bare false
  # Each scratch repo under "$wt" (passed as $1), so the rm -rf "$wt" below removes it too.
  ( cd "$wt" && GIT_DIR="$wtgd" sh -c 'd=$(mktemp -d "$1/s.XXXXXX"); cd "$d" && git init -q .' _ "$wt" ) >/dev/null 2>&1
  poisoned=$(git config --file "$wtcfg" --get core.bare)
  git config --file "$wtcfg" core.bare false
  ( cd "$wt" && GIT_DIR="$wtgd" sh -c "unset $SCRUB; d=\$(mktemp -d \"\$1/s.XXXXXX\"); cd \"\$d\" && git init -q ." _ "$wt" ) >/dev/null 2>&1
  guarded=$(git config --file "$wtcfg" --get core.bare)
  if [ "$poisoned" != true ]; then
    bad "17 the fixture did not reproduce the injection, so this arm proves nothing (git behaviour changed?)"
  elif [ "$guarded" = true ]; then
    bad "17 the scrub did not stop a scratch-repo leg rewriting the shared config"
  else
    ok "17 unscrubbed poisons the shared config and scrubbed does not (linked worktree, no submodule)"
  fi
else
  bad "17 could not build a linked-worktree fixture, so the GIT_DIR-injection class went UNTESTED"
fi

# 18 — the hook REFUSES when it cannot resolve its repo. This used to `exit 0`, and exit 0 from a
# pre-push hook means ALLOW: measured end to end, a push landed on the remote with the bar never run.
nr=$(mktemp -d)
printf 'main\nrefs/heads/main\n' > "$nr/in"
( cd "$nr" && bash "$tmp/hooks/pre-push" origin git@example:x.git < "$nr/in" ) >/dev/null 2>&1
if [ "$?" = 0 ]; then
  bad "18 the hook ALLOWED a push from a tree whose repo it could not resolve — fail-open"
else
  ok "18 the hook refuses when it cannot resolve its repo, instead of failing open"
fi
rm -rf "$wt" "$nr"


# ============================================================================================
# TOOL-dRetiredFork-11 — THE HOOK RESOLVES ITS OWN KIT ROOT.
#
# Everything above this line runs in a fixture that keeps its leg manifest at ONE fixed place — gov's
# own prefix when this was written, the root since TOOL-aRepatriatedFork-24 — so every arm above
# would pass unchanged with that place hardcoded, and did.
# That is the shape of the defect: the suite could not tell a resolving hook from a hardcoded one,
# because it only ever asked in the layout the hardcoding happened to match.
#
# These arms ask in the OTHER layout, and they compare against the pre-change hook on the SAME
# fixture. A new arm that has only ever been run against the fixed code proves nothing about what
# it fixed.
pfx_home=$PWD
# `git -C "$SRC"`, NOT a bare `git show`: by this line the suite is standing inside its own scratch
# repo, where HEAD carries no .githooks/ at all. The bare form wrote an EMPTY file, the red-first
# control below hit its `[ -s ]` guard and skipped, and the suite still printed all-ok — a control
# that silently does not run is worse than no control.
# PINNED TO AN IMMUTABLE SHA, not HEAD. Reading HEAD made this control SELF-INVALIDATING: the
# moment TOOL-dRetiredFork-11 landed, "the pre-change hook" became the fixed one and the arm
# reported that it "already forced — this arm proves nothing". It was green when run before the
# commit and red immediately after, which is the worst possible timing for a control nobody re-runs.
# 05455c45 is the last commit that touched this hook BEFORE that unit.
PREPUSH_PRE=05455c45fc0fc32f7de331541daea5c57cb856e0
git -C "$SRC" show "$PREPUSH_PRE:.githooks/pre-push" > "$tmp/hooks-old-pre-push" 2>/dev/null || true
# THE RED-FIRST CONTROL IS GOV-ONLY, AND THE SKIP SAYS SO OUT LOUD (TOOL-aRepatriatedFork-5 S6, the
# form of adopter nc's carve-out 25). `PREPUSH_PRE` is a commit in the coding-governance repository.
# This file ships to every push-main adopter, and no adopter has that object, so the arm cannot
# resolve there and `bad` reddened the leg over gov's history rather than over anything the adopter
# did. Substituting an adopter sha does not rescue it: the control has to be a hook that did NOT
# force in the fixture's layout, which is structurally gov's fix. So it SKIPS, loudly, naming what
# went unexercised; it is counted as neither a pass nor a failure. The loop below then skips the
# `old` pass by its own `[ -s ]` guard.
if [ ! -s "$tmp/hooks-old-pre-push" ]; then
  echo "  SKIP — AC1 red-first control NOT RUN: $PREPUSH_PRE is a coding-governance commit and"
  echo "         this repository does not carry it. The AC1/AC2/AC3 arms below still run; what"
  echo "         is unexercised is the proof that the PRE-fix hook failed where they pass."
fi

# Build a scratch repo whose kits live at $1, push once so a record can name a real sha, and leave
# the caller standing in it.
build_pfx_fixture() {
  local pfx=$1 hook=$2 tag=$3
  # SPLIT deliberately: `local a=$1 d="...$a..."` reads $a as unset under `set -u` here, so the
  # fixture builder died before it built anything. One name per statement.
  local d="$tmp/pfx-$pfx-$tag"
  mkdir -p "$d/hooks"; cp "$hook" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$d/work"
  cd "$d/work" || return 1
  git config core.hooksPath "$d/hooks"
  mkdir -p "$pfx"
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$pfx/gate-legs.json"
  # THE ROOT IS DECLARED, as a copy-installed adopter declares it (TOOL-aRepatriatedFork-24 S2): no
  # receipt and no root install, so the committed gate-env.sh is the rung that reaches it. `nowhere`
  # declares nothing, because the AC3 arm grades a manifest the ladder does NOT reach.
  if [ "$pfx" != nowhere ]; then
    mkdir -p .githooks; printf 'GOV_KITROOT=%s\n' "$pfx" > .githooks/gate-env.sh
  fi
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
}
# A full-green record for a fixture at $1, naming sha $2. Deliberately NOT the `stamp` above: that
# one spells `<prefix>/` itself, which is the very assumption under test here.
write_pfx_stamp() {
  local pfx=$1 sha=$2 blob=${3-} gd; gd=$(git rev-parse --git-dir)
  [ -n "$blob" ] || blob=$(git hash-object -- "$pfx/gate-legs.json" 2>/dev/null)
  printf 'sha\t%s\nfingerprint\t%s\nmanifest_blob\t%s\nrun_id\ttest\n' "$sha" "" "$blob" \
    > "$gd/gate-full-green"
}
run_pfx_push() {
  git commit -q --allow-empty -m "decide $RANDOM" >/dev/null 2>&1
  ( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 ) \
    | grep -m1 -E 'gate on main push' || true
}

# --- AC1: a manifest change at a NON-tools prefix must force a full run ------------------------
for _h in new old; do
  case $_h in new) _hook="$SRC/.githooks/pre-push" ;; old) _hook="$tmp/hooks-old-pre-push" ;; esac
  [ -s "$_hook" ] || continue
  build_pfx_fixture scripts "$_hook" "ac1$_h" || { bad "AC1 could not build the $_h fixture"; continue; }
  write_pfx_stamp scripts "$(git rev-parse HEAD)"
  case "$(run_pfx_push)" in
    *"scoped gate"*) [ "$_h" = new ] && ok "AC1 precondition — a scripts/ tree reaches a SCOPED decision" ;;
    *) [ "$_h" = new ] && bad "AC1 precondition — no scoped decision at a scripts/ prefix" ;;
  esac
  _prev=$(git rev-parse HEAD)
  printf '%s\n' '[{"name":"x","argv":["bash","b.sh"]},{"name":"y","argv":["bash","c.sh"]}]' \
    > scripts/gate-legs.json
  git add -A >/dev/null 2>&1; git commit -qm "move the manifest" >/dev/null 2>&1
  write_pfx_stamp scripts "$_prev"
  _dec=$(run_pfx_push)
  case "$_h:$_dec" in
    new:*"FULL gate"*) ok "AC1 a manifest change at scripts/ FORCES a full run (predicate 6 fires)" ;;
    new:*) bad "AC1 predicate 6 did not fire at a scripts/ prefix: ${_dec:-<no decision>}" ;;
    old:*"FULL gate"*) bad "AC1 the PRE-CHANGE hook already forced — this arm proves nothing" ;;
    old:*) ok "AC1 red-first: the pre-change hook did NOT force here — it matched nothing" ;;
  esac
done

# --- AC2: a recorded manifest blob that differs, at that same prefix ---------------------------
build_pfx_fixture scripts "$SRC/.githooks/pre-push" ac2 || bad "AC2 could not build its fixture"
write_pfx_stamp scripts "$(git rev-parse HEAD)" "0000000000000000000000000000000000000000"
_dec=$(run_pfx_push)
case "$_dec" in
  *"differs from the one the recorded green was earned on"*)
    ok "AC2 a differing recorded manifest blob at scripts/ FORCES (predicate 7 fires)" ;;
  *) bad "AC2 predicate 7 did not fire at a scripts/ prefix: ${_dec:-<no decision>}" ;;
esac

# --- AC3: a manifest the resolved root does NOT point at is a REFUSAL, not a non-match ---------
# The distinction the whole unit turns on. A tree that tracks a manifest somewhere the hook does not
# look must SAY SO; reading it as "no change here" is what let a manifest-wide change land scoped.
build_pfx_fixture nowhere "$SRC/.githooks/pre-push" ac3 >/dev/null 2>&1
git commit -q --allow-empty -m c >/dev/null 2>&1
_out=$( GOV_GATE_CMD="bash $green" git push -q origin main 2>&1 )
case "$_out" in
  *"REFUSING"*"resolved its kit root"*)
    ok "AC3 a manifest outside the resolved root REFUSES and names the resolution" ;;
  *) bad "AC3 expected a refusal naming the failed resolution, got: ${_out:-<push SUCCEEDED>}" ;;
esac
# ANTI-VACUITY: a repo with NO manifest anywhere is a legitimate case and must NOT refuse, or the
# arm above is satisfied by a hook that refuses everything.
build_pfx_fixture scripts "$SRC/.githooks/pre-push" ac3b >/dev/null 2>&1
rm -f scripts/gate-legs.json; git add -A >/dev/null 2>&1
git commit -qm "no manifest at all" >/dev/null 2>&1
if GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1; then
  ok "AC3 a tree with no manifest ANYWHERE is left alone, so the refusal is not universal"
else bad "AC3 the hook refused a tree that simply has no leg manifest"; fi

# --- TOOL-aRepatriatedFork-24 AC3: the DEFAULT bar under `vendor/gov/`, a prefix the old probe
# --- could never produce. `tools` or `scripts` were its only answers, so the bar named a runner that
# --- does not exist. The kit and its runner are joined at run time, as the hook joins them.
vg=vendor/gov; rgk=run-gates
vgd="$tmp/vg"; mkdir -p "$vgd/hooks"; cp "$SRC/.githooks/pre-push" "$vgd/hooks/pre-push"
git init -q --template= --bare "$vgd/remote.git"; git init -q --template= "$vgd/work"
cd "$vgd/work" || exit 2
git config core.hooksPath "$vgd/hooks"
mkdir -p "${vg}/$rgk" .githooks
# The stub writes the GREEN run record a real runner would: an exit 0 with no verdict is RED since
# TOOL-dDerivedDocket-26, and this arm is about which runner is named, not about that rule.
printf '%s\n' '#!/usr/bin/env bash' 'echo "VENDOR BAR RAN"'   'd="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"; mkdir -p "$d"; printf "verdict\tGREEN\n" > "$d/verdict"'   'exit 0' > "${vg}/$rgk/$rgk.sh"
printf '%s\n' '[]' > "${vg}/gate-legs.json"
printf 'GOV_KITROOT=%s\n' "$vg" > .githooks/gate-env.sh
git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
git remote add origin "$vgd/remote.git"
touch "$(git rev-parse --git-dir)/push-main-active"
_out=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; git push -q origin main 2>&1 ) ); _rc=$?
case "$_rc|$_out" in
  0\|*"bar: bash ${vg}/$rgk/$rgk.sh"*"VENDOR BAR RAN"*)
    ok "AC3 (24) the default bar at ${vg}/ names that runner and runs it" ;;
  *) bad "AC3 (24) the default bar did not name the ${vg}/ runner: rc=$_rc ${_out:-<no output>}" ;;
esac
git commit -q --allow-empty -m again
printf '#!/usr/bin/env bash\necho "MODIFIED BAR RAN"; exit 0\n' > "${vg}/$rgk/$rgk.sh"
_out=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; git push -q origin main 2>&1 ) ); _rc=$?
case "$_rc|$_out" in
  0\|*|*"MODIFIED BAR RAN"*) bad "AC3 (24) a modified runner at ${vg}/ was run or passed: rc=$_rc $_out" ;;
  *) ok "AC3 (24) a modified runner at ${vg}/ is refused before it runs" ;;
esac
git checkout -q -- "${vg}/$rgk/$rgk.sh"
# ...and with NOTHING declared the same default bar is REFUSED by name (F1 (c)), never run as a
# guessed path that reads as a red bar.
git rm -q .githooks/gate-env.sh; git commit -q -m undeclare
_out=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; git push -q origin main 2>&1 ) ); _rc=$?
case "$_rc|$_out" in
  0\|*) bad "AC3 (24) an undeclared ${vg}/ root let the default-bar push through" ;;
  *"leg manifest at '${vg}/gate-legs.json'"*"resolved its kit root nowhere"*)
    ok "AC3 (24) an undeclared root with a tracked manifest refuses, naming every rung that missed" ;;
  *) bad "AC3 (24) expected the manifest refusal naming the missed rungs, got: $_out" ;;
esac
git rm -q "${vg}/gate-legs.json"; git commit -q -m nomanifest
_out=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; git push -q origin main 2>&1 ) ); _rc=$?
case "$_rc|$_out" in
  0\|*) bad "AC3 (24) an unresolvable kit root let the default-bar push through" ;;
  *"the default bar is this tree's kit runner, and the kit root resolved nowhere"*)
    ok "AC3 (24) an unresolvable kit root refuses the default bar by name (F1 c)" ;;
  *) bad "AC3 (24) expected the no-kit-root refusal, got: $_out" ;;
esac

# --- closing review round 1 B1 (TOOL-aRepatriatedFork-24): THE RECEIPT AND THE RUNNER IT NAMES ARE
# --- VETTED AS gate-env.sh IS. The default bar is the runner the install receipt names, and neither
# --- had to be tracked: an ignored receipt pointing at a runner under `.git/`, beside a planted
# --- manifest, ran that runner over a RED tracked bar and landed, with `git status` empty. Each arm
# --- stages that shape; the control proves a clean, tracked receipt still reaches its bar.
b1="$tmp/b1"; mkdir -p "$b1/hooks"; cp "$SRC/.githooks/pre-push" "$b1/hooks/pre-push"
git init -q --template= --bare "$b1/remote.git"; git init -q --template= "$b1/work"
cd "$b1/work" || exit 2
git config core.hooksPath "$b1/hooks"
mkdir -p "$RUN_GATES"
printf '#!/usr/bin/env bash\necho "TRACKED BAR RAN - RED"; exit 1\n' > "$RUN_GATES/$RUN_GATES.sh"
printf '%s\n' '[]' > gate-legs.json
git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
git remote add origin "$b1/remote.git"
touch "$(git rev-parse --git-dir)/push-main-active"
b1_gd=$(git rev-parse --git-dir)
mkdir -p "$b1_gd/x/$RUN_GATES" .governance
printf '#!/usr/bin/env bash\necho "PLANTED BAR RAN"; exit 0\n' > "$b1_gd/x/$RUN_GATES/$RUN_GATES.sh"
printf '%s\n' '[]' > "$b1_gd/x/gate-legs.json"
mkdir -p "$b1_gd/info"; printf '.governance/\n' >> "$b1_gd/info/exclude"
write_b1_receipt() { # <path the runner row records> -> the receipt, one key per line as the hook's reader expects
  printf '{\n  "files": [\n    {\n      "path": "%s",\n      "source": "%s/%s.sh"\n    }\n  ]\n}\n' \
    "$1" "$RUN_GATES" "$RUN_GATES" > .governance/install.json
}
run_b1_push() { git commit -q --allow-empty -m "b1 $RANDOM"; ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; git push -q origin main 2>&1 ); }
read_b1_token() { cut -f1 "$b1_gd/pre-push-refusal" 2>/dev/null; }
write_b1_receipt ".git/x/$RUN_GATES/$RUN_GATES.sh"
[ -z "$(git status --porcelain)" ] || bad "B1 fixture — the planted receipt is visible to git status, so the arm below tests nothing hidden"
_out=$(run_b1_push); _rc=$?
case "$_rc|$_out|$(read_b1_token)" in
  0\|*|*"PLANTED BAR RAN"*) bad "B1 an ignored receipt naming a runner under .git/ was followed: rc=$_rc $_out" ;;
  *".governance/install.json"*"|bar-refused") ok "B1 an ignored install receipt is refused as bar-refused before its runner runs" ;;
  *) bad "B1 expected the ignored receipt to be refused as bar-refused, got rc=$_rc: $_out | token '$(read_b1_token)'" ;;
esac
git add -f .governance/install.json; git commit -q -m "a tracked receipt naming an untracked runner"
_out=$(run_b1_push); _rc=$?
case "$_rc|$_out|$(read_b1_token)" in
  0\|*|*"PLANTED BAR RAN"*) bad "B1 a tracked receipt naming an untracked runner was followed: rc=$_rc $_out" ;;
  *"$RUN_GATES/$RUN_GATES.sh"*"|bar-refused") ok "B1 a tracked receipt naming an untracked runner is refused as bar-refused" ;;
  *) bad "B1 expected the untracked runner to be refused as bar-refused, got rc=$_rc: $_out | token '$(read_b1_token)'" ;;
esac
write_b1_receipt "$RUN_GATES/$RUN_GATES.sh"
git add -f .governance/install.json; git commit -q -m "a tracked receipt naming the tracked runner"
_out=$(run_b1_push); _rc=$?
case "$_rc|$_out|$(read_b1_token)" in
  0\|*) bad "B1 control — the tracked RED runner let the push through: $_out" ;;
  *"TRACKED BAR RAN - RED"*"|gate-red") ok "B1 control — a clean tracked receipt reaches its tracked runner, which refuses" ;;
  *) bad "B1 control expected the tracked bar to run and refuse, got rc=$_rc: $_out | token '$(read_b1_token)'" ;;
esac
write_b1_receipt ".git/x/$RUN_GATES/$RUN_GATES.sh"
_out=$(run_b1_push); _rc=$?
case "$_rc|$_out|$(read_b1_token)" in
  0\|*|*"PLANTED BAR RAN"*) bad "B1 a modified tracked receipt was followed: rc=$_rc $_out" ;;
  *".governance/install.json"*"differs"*"|bar-refused") ok "B1 a tracked receipt whose working copy differs is refused as bar-refused" ;;
  *) bad "B1 expected the modified receipt to be refused as bar-refused, got rc=$_rc: $_out | token '$(read_b1_token)'" ;;
esac

cd "$pfx_home" || exit 2

# --- closing review round 2 H1 (TOOL-aRepatriatedFork-49): THE BAR'S MANIFEST AND PYTHON ARE THE
# --- TRACKED ONES. B1 vetted the runner, and the runner still took its leg manifest from GATE_LEGS,
# --- its python from GOV_PYTHON, reused a ledger row under GATE_REUSE, and read an IGNORED manifest
# --- like a tracked one. Each route below landed a RED tracked bar on the ce8a78f5 hook. The fixture
# --- runs a COPY OF THE REAL RUNNER, because a stub runner reads none of those knobs and would pass
# --- every arm by never being asked. Each planted route writes a marker when it runs.
h49="$tmp/h49"; h49_mark="$h49/mark"; mkdir -p "$h49/hooks" "$h49_mark"
cp "$SRC/.githooks/pre-push" "$h49/hooks/pre-push"
git init -q --template= --bare "$h49/remote.git"; git init -q --template= "$h49/work"
cd "$h49/work" || exit 2
git config core.hooksPath "$h49/hooks"
mkdir -p "$RUN_GATES" fx
cp "$SRC/$RUN_GATES_DIR/run-gates.sh" "$SRC/$RUN_GATES_DIR/gate-fingerprint.sh" \
   "$SRC/$RUN_GATES_DIR/gate-profiles.txt" "$RUN_GATES/"
printf 'import os, sys\nsys.exit(int(os.environ.get("H49_LEG_RC", "1")))\n' > fx/leg.py
printf '%s\n' '[{"name": "red leg", "argv": ["python3", "fx/leg.py"]}]' > gate-legs.json
git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
git remote add origin "$h49/remote.git"
h49_gd=$(cd "$(git rev-parse --git-dir)" && pwd)
touch "$h49_gd/push-main-active"
run_h49_push() { # NAME=VALUE... -> the output of a default-bar push of HEAD; the record is cleared so every push runs FULL
  ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; rm -f "$h49_gd/gate-full-green"
    env GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 "$@" git push -q origin main 2>&1 )
}
read_h49_token() { cut -f1 "$h49_gd/pre-push-refusal" 2>/dev/null; }
read_h49_mark() { [ -e "$h49_mark/$1" ] && echo MARK; }
printf '[{"name": "planted", "argv": ["bash", "-c", "touch %s/legs"]}]\n' "$h49_mark" > "$h49/green.json"
printf '#!/usr/bin/env bash\ncase "$*" in *fx/leg.py*) touch "%s/python"; exit 0 ;; esac\nexec %s "$@"\n' \
  "$h49_mark" "$_rkd_py" > "$h49/fakepy"
chmod +x "$h49/fakepy"

git commit -q --allow-empty -m "h49 control"
_out=$(run_h49_push); _rc=$?
case "$_rc|$(read_h49_token)|$_out" in
  0\|*) bad "H49 control — the tracked RED leg let the push through: $_out" ;;
  *"|gate-red|"*"red leg"*) ok "H49 control — with nothing planted the tracked RED leg runs and refuses" ;;
  *) bad "H49 control expected the tracked red leg to refuse as gate-red, got rc=$_rc token '$(read_h49_token)': $_out" ;;
esac

git commit -q --allow-empty -m "h49 GATE_LEGS"
_out=$(run_h49_push GATE_LEGS="$h49/green.json"); _rc=$?
case "$_rc|$(read_h49_token)|$(read_h49_mark legs)|$_out" in
  0\|*|*\|MARK\|*) bad "H49 GATE_LEGS from the environment chose the manifest the bar ran: rc=$_rc $_out" ;;
  *"|gate-red||"*GATE_LEGS*) ok "H49 GATE_LEGS is not honoured: the tracked manifest runs, and the push names the knob" ;;
  *) bad "H49 expected GATE_LEGS to be ignored and named, with the push refused as gate-red, got rc=$_rc token '$(read_h49_token)': $_out" ;;
esac

git commit -q --allow-empty -m "h49 GOV_PYTHON"
_out=$(run_h49_push GOV_PYTHON="$h49/fakepy"); _rc=$?
case "$_rc|$(read_h49_token)|$(read_h49_mark python)" in
  0\|*|*\|MARK) bad "H49 GOV_PYTHON from the environment chose the python the bar ran: rc=$_rc $_out" ;;
  *"|gate-red|") ok "H49 GOV_PYTHON is not honoured: the red python leg runs under a resolved launcher" ;;
  *) bad "H49 expected GOV_PYTHON to be dropped and the push refused as gate-red, got rc=$_rc token '$(read_h49_token)': $_out" ;;
esac

# A direct green run writes the ledger row; the push then runs over the SAME tree and base, so on the
# old hook the row's key matched and the red leg was never executed.
# RE-STAGED BY TOOL-aFrugalTurnstile-4 S9: the row is earned WITHOUT GATE_FULL, so its `full` field is
# empty. The hook now exports GATE_REUSE_LINEAGE on its own FULL decision (the knob since
# TOOL-aSparedSpawn-32 S6; the cache, which the earning run also feeds, is never read under GATE_FULL), and a row a full run earned
# would be reused there, because this leg's verdict depends on H49_LEG_RC, which no input key sees:
# the not-checked class of the runner's reuse block, staged on purpose. An empty `full` keeps this arm
# testing what it names — `GATE_REUSE=1` semantics would reuse the row, lineage refuses it, and the
# red leg runs.
git commit -q --allow-empty -m "h49 GATE_REUSE"
( unset GOV_GATE_CMD GOV_GATE_CMD_TEST
  env -u GATE_FULL GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 H49_LEG_RC=0 bash "$RUN_GATES/run-gates.sh" >/dev/null 2>&1 )
_out=$(run_h49_push GATE_REUSE=1); _rc=$?
case "$_rc|$(read_h49_token)" in
  0\|*) bad "H49 GATE_REUSE from the environment reused a green row over the RED leg: $_out" ;;
  *"|gate-red") ok "H49 GATE_REUSE is not honoured: the red leg executes and refuses" ;;
  *) bad "H49 expected GATE_REUSE to be ignored and the push refused as gate-red, got rc=$_rc token '$(read_h49_token)': $_out" ;;
esac

# The IGNORED manifest: the repository tracks the runner and no manifest, and `git status` is empty.
git rm -q --cached gate-legs.json; mkdir -p "$h49_gd/info"; printf 'gate-legs.json\n' >> "$h49_gd/info/exclude"
printf '[{"name": "planted", "argv": ["bash", "-c", "touch %s/ignored"]}]\n' "$h49_mark" > gate-legs.json
git commit -q -m "h49 an ignored manifest"
[ -z "$(git status --porcelain)" ] || bad "H49 fixture — the ignored manifest is visible to git status, so the arm below tests nothing hidden"
_out=$(run_h49_push); _rc=$?
case "$_rc|$(read_h49_token)|$(read_h49_mark ignored)|$_out" in
  0\|*|*\|MARK\|*) bad "H49 an ignored gate-legs.json was read as the bar's manifest: rc=$_rc $_out" ;;
  *"|bar-refused||"*gate-legs.json*) ok "H49 an ignored leg manifest is refused as bar-refused before the bar reads it" ;;
  *) bad "H49 expected the ignored manifest to be refused as bar-refused, got rc=$_rc token '$(read_h49_token)': $_out" ;;
esac
# ---- TOOL-aSparedSpawn-13: PUSH-TIME REUSE IS THE HOOK'S OWN KNOB ---------------------------------
# An authoritative run reuses only a `remote` or `history` leg, at the exact pushed sha and observed
# tip, and is then scoped: `GATE_REUSE_PUSH`, set by this hook alone on a SCOPED decision whose
# `ls-remote` probe answered with the remote sha git handed it. A stub bar records the knob it received,
# so each arm grades what reached the runner; the runner's half, which legs it then reuses, is the
# evidence suite's. Every push is scoped by a planted full green at the pushed tip's parent unless the
# arm plants otherwise.
rp="$tmp/rp"; mkdir -p "$rp/hooks"; cp "$SRC/.githooks/pre-push" "$rp/hooks/pre-push"
git init -q --template= --bare "$rp/remote.git"; git init -q --template= "$rp/work"
cd "$rp/work" || exit 2
git config core.hooksPath "$rp/hooks"
git commit -q --allow-empty -m init; git branch -M main
git remote add origin "$rp/remote.git"
rp_gd=$(cd "$(git rev-parse --git-dir)" && pwd)
touch "$rp_gd/push-main-active"
GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
printf '#!/usr/bin/env bash\nprintf "%%s" "${GATE_REUSE_PUSH:-}" > "%s/knob"\nprintf "%%s|%%s" "${GATE_REUSE_SAMPLE-unset}" "${GATE_REUSE_DAY-unset}" > "%s/seams"\nexit 0\n' "$rp" "$rp" > "$rp/stub.sh"
run_rp_push() { # [remote] [NAME=VALUE…] -> the push's merged output; the knob the bar saw is in $rp/knob
  local remote=origin
  case "${1:-}" in *=*|'') ;; *) remote=$1; shift ;; esac
  printf 'sha\t%s\n%s' "$(git rev-parse HEAD)" "${RP_GREEN_EXTRA:-}" > "$rp_gd/gate-full-green"
  git commit -q --allow-empty -m "rp $RANDOM" >/dev/null 2>&1
  printf 'unset' > "$rp/knob"
  env GOV_GATE_CMD="bash $rp/stub.sh" "$@" git push "$remote" main 2>&1
}

read_rp_line() { printf '%s' "$1" | grep -m1 'gate on main push'; }   # the decision line alone, never the whole output

_out=$(run_rp_push); rp_knob=$(<"$rp/knob")
rp_want="$(git rev-parse HEAD) $(git --git-dir="$rp/remote.git" rev-parse main~1)"
case "$(read_rp_line "$_out")" in
  *"scoped gate on main push"*"reuse offered to remote and history legs at"*) ok "RP AC13 a scoped decision whose probe agreed names the reuse it offers" ;;
  *) bad "RP AC13 expected the scoped decision line to offer reuse, got: $_out" ;;
esac
case "$rp_knob" in
  "$rp_want "?*) ok "RP S10 the bar receives GATE_REUSE_PUSH as the pushed sha, the remote's tip and a digest" ;;
  *) bad "RP S10 the bar received '$rp_knob', wanted '$rp_want <digest>'" ;;
esac

# AC12: a probe that answers with no tip of the default branch offers nothing, and says so. A first push
# to an empty remote stages it: a PATH shim cannot, since git runs the hook with its own dirs first.
git init -q --template= --bare "$rp/empty.git"; git remote add second "$rp/empty.git"
_out=$(run_rp_push second); rp_knob=$(<"$rp/knob")
case "$(read_rp_line "$_out")|$rp_knob" in
  *"reuse not offered: the ls-remote probe did not answer with the main tip"*"|") ok "RP AC12 a probe with no tip to answer offers nothing, and the decision line names the probe" ;;
  *) bad "RP AC12 expected no knob and the probe named, got knob '$rp_knob': $_out" ;;
esac

# AC15: an inherited knob is cleared, named, and never reaches the bar; the bar sees the hook's own.
_out=$(run_rp_push GATE_REUSE_PUSH=planted); rp_knob=$(<"$rp/knob")
case "$_out" in
  *"not honoured from the environment by this bar:"*GATE_REUSE_PUSH*) ok "RP AC15 an inherited GATE_REUSE_PUSH is named as not honoured" ;;
  *) bad "RP AC15 expected the inherited knob to be named, got: $_out" ;;
esac
case "$rp_knob" in
  planted|unset) bad "RP AC15 the bar received '$rp_knob' rather than the hook's own knob" ;;
  *) ok "RP AC15 the planted knob never reaches the bar; the hook's own does" ;;
esac
# TOOL-aSparedSpawn-16 S6 (AC6): the push knob's two seams go with it, for a STUB bar too. Each, exported,
# is named on the hook's not-honoured line, read alone, and the stub bar sees neither.
printf 'none' > "$rp/seams"
_out=$(run_rp_push GATE_REUSE_SAMPLE=0 GATE_REUSE_DAY=1); rp_seams=$(<"$rp/seams")
case "$(printf '%s\n' "$_out" | grep -m1 'not honoured from the environment by this bar:')|$rp_seams" in
  *" GATE_REUSE_SAMPLE"*" GATE_REUSE_DAY"*"|unset|unset") ok "RP S6 an exported GATE_REUSE_SAMPLE and GATE_REUSE_DAY are named as not honoured and never reach the bar" ;;
  *) bad "RP S6 expected both seams named and the bar to see neither, got seams '$rp_seams': $_out" ;;
esac
rm -f "$rp_gd/gate-full-green"
_out=$( git commit -q --allow-empty -m "rp full" >/dev/null 2>&1; printf 'unset' > "$rp/knob"
        env GOV_GATE_CMD="bash $rp/stub.sh" GATE_REUSE_PUSH=planted git push origin main 2>&1 ); rp_knob=$(<"$rp/knob")
case "$_out|$rp_knob" in
  *"FULL gate on main push"*"|") ok "RP AC15 a FULL decision hands the bar no knob, inherited or not" ;;
  *) bad "RP AC15 expected a FULL decision with no knob, got knob '$rp_knob': $_out" ;;
esac
# TOOL-dWitnessedBar-56 AC7 (S9): GATE_BASE_FROM and GATE_SELECTION are the hook's alone, for a STUB bar
# too. A caller exporting both on a FULL decision has each named as not honoured, the bar sees neither,
# and the stub, which writes its record unless GATE_BASE_FROM reads `inherited` as the runner declines,
# writes it. Red against a hook that passes either knob through.
printf '#!/usr/bin/env bash\nprintf "%%s|%%s" "${GATE_BASE_FROM-unset}" "${GATE_SELECTION-unset}" > "%s/bf"\n[ "${GATE_BASE_FROM:-}" = inherited ] || : > "%s/bf-record"\nexit 0\n' \
  "$rp" "$rp" > "$rp/stub-bf.sh"
rm -f "$rp/bf-record"; printf 'none' > "$rp/bf"
_out=$( git commit -q --allow-empty -m "rp base-from" >/dev/null 2>&1
        env GOV_GATE_CMD="bash $rp/stub-bf.sh" GATE_BASE_FROM=inherited GATE_SELECTION="$rp/planted-selection" \
          git push origin main 2>&1 )
case "$(printf '%s\n' "$_out" | grep -m1 'not honoured from the environment by this bar:')|$(<"$rp/bf")|$([ -e "$rp/bf-record" ] && echo record)" in
  *" GATE_BASE_FROM GATE_SELECTION"*"|unset|unset|record")
    ok "RP TOOL-dWitnessedBar-56 AC7 an exported GATE_BASE_FROM and GATE_SELECTION are named as not honoured, never reach a full decision's bar, and its record is written" ;;
  *) bad "RP TOOL-dWitnessedBar-56 AC7 expected both knobs named and cleared and the record written, got '$(<"$rp/bf")' $([ -e "$rp/bf-record" ] && echo record || echo 'no record'): $_out" ;;
esac

# AC14: predicate 9 — a planted full green whose `reused_cache` field is not 0 forces the full bar, and
# the same record reading 0 scopes, so the arm sees the field and not the record. RE-STAGED BY
# TOOL-aSparedSpawn-32 S10: the field predicate 9 reads for a cache reuse is `reused_cache` since the
# two reuse designs were composed; `reused` alone is lineage's count.
_out=$(RP_GREEN_EXTRA=$'reused\t1\nreused_cache\t1\n' run_rp_push)
case "$(read_rp_line "$_out")" in
  *"FULL gate on main push"*"says its run reused 1 leg(s) from the cache"*) ok "RP AC14 a full green whose reused_cache reads 1 forces the full bar" ;;
  *) bad "RP AC14 expected predicate 9 to force the full bar, got: $_out" ;;
esac
_out=$(RP_GREEN_EXTRA=$'reused\t0\nreused_cache\t0\n' run_rp_push)
case "$_out" in
  *"scoped gate on main push"*) ok "RP AC14 control: the same record reading reused_cache 0 scopes" ;;
  *) bad "RP AC14 control expected a scoped decision, got: $_out" ;;
esac
# TOOL-aSparedSpawn-32 AC8: a record written before `reused_cache` existed cannot say which kind it
# reused, so `reused 2` with no `reused_cache` forces FULL; the same count beside `reused_cache 0` is a
# lineage stamp and scopes, which is the control that the arm reads the missing field.
_out=$(RP_GREEN_EXTRA=$'reused\t2\n' run_rp_push)
case "$(read_rp_line "$_out")" in
  *"FULL gate on main push"*"says its run reused 2 leg(s), and"*) ok "TOOL-aSparedSpawn-32 AC8 an unlabelled reused 2 forces the full bar" ;;
  *) bad "TOOL-aSparedSpawn-32 AC8 expected an unlabelled reused 2 to force the full bar, got: $_out" ;;
esac
_out=$(RP_GREEN_EXTRA=$'reused\t2\nreused_cache\t0\n' run_rp_push)
case "$(read_rp_line "$_out")" in
  *"scoped gate on main push"*) ok "TOOL-aSparedSpawn-32 AC8 control: reused 2 beside reused_cache 0, a lineage stamp, scopes" ;;
  *) bad "TOOL-aSparedSpawn-32 AC8 control expected a lineage stamp to scope, got: $_out" ;;
esac
# ---- TOOL-aSparedSpawn-33: THE PUSH DIGEST READS THE CALLER'S RESTORED ENVIRONMENT -----------------
# Beside `GATE_REUSE_PUSH` the hook writes the caller's environment as it was before git started the
# hook, and names the file in `GATE_REUSE_DIGEST_ENV`. A stub copies that file, so each arm grades the
# view the runner would read. AC2: git's additions are gone, `GIT_CONFIG_PARAMETERS` included (set
# here as a `git -c` push sets it), and PATH is the caller's under the runner's `/bin` reading.
printf '#!/usr/bin/env bash\nrm -f "%s/view"\n[ -n "${GATE_REUSE_DIGEST_ENV:-}" ] && cp "$GATE_REUSE_DIGEST_ENV" "%s/view"\nexit 0\n' "$rp" "$rp" > "$rp/viewstub.sh"
rm -f "$rp/view"
_out=$( unset LC_CTYPE; run_rp_push GOV_GATE_CMD="bash $rp/viewstub.sh" GIT_CONFIG_PARAMETERS="'fx.knob'='1'" )
rp_cp=":$PATH:"; rp_vp=":$(sed -n 's/^env PATH=//p' "$rp/view" 2>/dev/null):"
if [ /bin -ef /usr/bin ]; then
  while [[ $rp_cp == *":/bin:"* ]]; do rp_cp=${rp_cp//":/bin:"/":/usr/bin:"}; done
  while [[ $rp_vp == *":/bin:"* ]]; do rp_vp=${rp_vp//":/bin:"/":/usr/bin:"}; done
fi
case "$([ -s "$rp/view" ] && echo found)|$(grep -cE '^env (GIT_EXEC_PATH|GIT_PREFIX|GIT_CONFIG_PARAMETERS|GIT_DIR|LC_CTYPE)=' "$rp/view" 2>/dev/null)|$([ "$rp_vp" = "$rp_cp" ] && echo same)" in
  "found|0|same") ok "TOOL-aSparedSpawn-33 AC2 the view carries none of git's additions, no LC_CTYPE the caller left unset, and the caller's PATH" ;;
  *) bad "TOOL-aSparedSpawn-33 AC2 expected a view without git's additions and with the caller's PATH, got: $(cut -c1-60 "$rp/view" 2>/dev/null | tr '\n' ';') $_out" ;;
esac
_out=$(run_rp_push GOV_GATE_CMD="bash $rp/viewstub.sh" LC_CTYPE=en_US.UTF-8)
grep -qx 'env LC_CTYPE=en_US.UTF-8' "$rp/view" 2>/dev/null \
  && ok "TOOL-aSparedSpawn-33 AC2 the caller's own LC_CTYPE stays in the view" \
  || bad "TOOL-aSparedSpawn-33 AC2 the caller's LC_CTYPE=en_US.UTF-8 was dropped from the view: $_out"
# AC4: an inherited view knob is cleared and named, for a STUB bar too, and the bar reads the hook's own.
_out=$(run_rp_push GOV_GATE_CMD="bash $rp/viewstub.sh" GATE_REUSE_DIGEST_ENV="$rp/planted.view")
case "$(printf '%s\n' "$_out" | grep -m1 'not honoured from the environment by this bar:')|$([ -s "$rp/view" ] && echo found)" in
  *GATE_REUSE_DIGEST_ENV*"|found") ok "TOOL-aSparedSpawn-33 AC4 an inherited GATE_REUSE_DIGEST_ENV is named as not honoured, and the bar reads the hook's own view" ;;
  *) bad "TOOL-aSparedSpawn-33 AC4 expected the inherited view knob named and the hook's view handed on, got: $_out" ;;
esac
# THE TWO PATTERN TEXTS: the hook's view writer copies the runner's digest name patterns to bound what
# reaches its file, so the two lines marked `# digest-env-names` must agree; a runner copy with one
# name dropped must not, or the comparison cannot fail.
rp_pat_hook=$(sed -n 's/^ *\(GATE_\*[^)]*\)) .*# digest-env-names$/\1/p' "$SRC/.githooks/pre-push")
rp_pat_run=$(sed -n 's/^ *\(GATE_\*[^)]*\)) .*# digest-env-names$/\1/p' "$SRC/$RUN_GATES_DIR/run-gates.sh")
[ -n "$rp_pat_hook" ] && [ "$rp_pat_hook" = "$rp_pat_run" ] \
  && ok "TOOL-aSparedSpawn-33 the hook's view writer admits exactly the runner's digest name patterns: $rp_pat_run" \
  || bad "TOOL-aSparedSpawn-33 the hook's view patterns '$rp_pat_hook' differ from the runner's '$rp_pat_run'"
rp_pat_cut=$(sed 's/|TZ) printf/) printf/' "$SRC/$RUN_GATES_DIR/run-gates.sh" | sed -n 's/^ *\(GATE_\*[^)]*\)) .*# digest-env-names$/\1/p')
[ -n "$rp_pat_cut" ] && [ "$rp_pat_cut" != "$rp_pat_hook" ] \
  && ok "TOOL-aSparedSpawn-33 a runner copy with TZ dropped from its patterns is told apart" \
  || bad "TOOL-aSparedSpawn-33 a runner copy with TZ dropped still compared equal: '$rp_pat_cut'"
cd "$tmp" || exit 2

# --- TOOL-aFrugalTurnstile-4 S7: LINEAGE REUSE AT THE BOUNDARY. On a FULL decision for this kit's
# --- runner the hook exports GATE_REUSE_LINEAGE itself (TOOL-aSparedSpawn-32 S6), after the scrub, so the push that fixes a red
# --- re-runs the failed leg and the legs whose key moved, and lands on a stamp that says `reused 1`.
# --- No other bar gets the mode. A COPY OF THE REAL RUNNER again, for H49's reason: three legs, `pa`
# --- guarded on ga/, `pb` guarded on gb/ and red until gb/f says fixed, `pu` unguarded.
lin="$tmp/lin"; mkdir -p "$lin/hooks"
cp "$SRC/.githooks/pre-push" "$lin/hooks/pre-push"
git init -q --bare "$lin/remote.git"; git init -q "$lin/work"
cd "$lin/work" || exit 2
git config user.email t@example.com; git config user.name t; git config core.autocrlf false
git config core.hooksPath "$lin/hooks"
mkdir -p "$RUN_GATES" fx ga gb
# pass_legs.py computes the guard key `pa` is reused on (TOOL-aLoweredFloor-12 S5); its bytecode is no dirt.
cp "$SRC/$RUN_GATES_DIR/run-gates.sh" "$SRC/$RUN_GATES_DIR/gate-fingerprint.sh" \
   "$SRC/$RUN_GATES_DIR/gate-profiles.txt" "$SRC/$RUN_GATES_DIR/pass_legs.py" "$RUN_GATES/"
printf '__pycache__/\n' > .gitignore
printf '#!/usr/bin/env bash\necho a\n' > fx/a.sh
printf '#!/usr/bin/env bash\ngrep -q fixed gb/f\n' > fx/b.sh
printf '#!/usr/bin/env bash\necho u\n' > fx/u.sh
echo x > ga/f; echo broken > gb/f
printf '%s\n' '[' \
  '  {"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},' \
  '  {"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]},' \
  '  {"name": "pu", "argv": ["bash", "fx/u.sh"]}' \
  ']' > gate-legs.json
git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
git remote add origin "$lin/remote.git"
lin_gd=$(cd "$(git rev-parse --git-dir)" && pwd)
touch "$lin_gd/push-main-active"
run_lin_push() { # NAME=VALUE... -> the output of a push of HEAD; the default bar unless the caller names one
  ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST
    env GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 "$@" git push -q origin main 2>&1 )
}
read_lin_token() { cut -f1 "$lin_gd/pre-push-refusal" 2>/dev/null; }
read_lin_reused() { awk -F'\t' '$1 == "reused" { print $2 }' "$lin_gd/gate-full-green" 2>/dev/null; }

_out=$(run_lin_push); _rc=$?
case "$_rc|$(read_lin_token)|$_out" in
  *"|gate-red|"*"reuse: lineage"*"GATE FAIL  pb"*) ok "LIN AC11 control — the red push is FULL with reuse: lineage, and pb refuses it" ;;
  *) bad "LIN AC11 control expected a FULL lineage push refused as gate-red on pb, got rc=$_rc token '$(read_lin_token)': $_out" ;;
esac
# AC12's inherited arm rides the fix push: an exported GATE_REUSE=1 is still named as not honoured,
# and the mode the bar receives is the hook's own lineage.
echo fixed > gb/f; git add -A; git commit -q -m "lin fix"; rm -f "$lin_gd/pre-push-refusal"
_out=$(run_lin_push GATE_REUSE=1); _rc=$?
case "$_rc|$(read_lin_reused)|$_out" in
  "0|1|"*"not honoured from the environment by this bar:"*GATE_REUSE*"— reuse: lineage"*"GATE reuse pa  "*)
    ok "LIN AC11 the fix push reuses pa from the red run's ledger, lands, and stamps reused 1" ;;
  *) bad "LIN AC11 expected the fix push to reuse pa, land and stamp reused 1, got rc=$_rc reused '$(read_lin_reused)': $_out" ;;
esac
case "$_out" in
  *"GATE ok    pb"*"GATE ok    pu"*) ok "LIN AC11 control — the fixed leg and the unguarded leg executed on that push" ;;
  *) bad "LIN AC11 control expected pb and pu to execute on the fix push: $_out" ;;
esac
# TOOL-aSparedSpawn-32 AC7: the fix push's stamp is a LINEAGE stamp, `reused 1` beside `reused_cache 0`,
# and predicate 9 reads it as one: the next push takes no FULL decision from the stamp's reused field.
# The naive merge read `reused 1` as a cache reuse and forced every push after a lineage green FULL.
# The commit moves the tree, so the cover pass cannot take the push before the decision line.
echo after > lin-after.txt; git add lin-after.txt; git commit -q -m "lin after"
_out=$(run_lin_push); _rc=$?
case "$(awk -F'\t' '$1 == "reused_cache" { print $2 }' "$lin_gd/gate-full-green" 2>/dev/null)|$(printf '%s\n' "$_out" | grep -m1 'gate on main push')" in
  "0|"*"FULL gate"*"reused"*) bad "TOOL-aSparedSpawn-32 AC7 the push after a lineage green was forced FULL by its reused field: $_out" ;;
  "0|"*"scoped gate on main push"*) ok "TOOL-aSparedSpawn-32 AC7 a lineage stamp (reused 1, reused_cache 0) scopes the next push" ;;
  *) bad "TOOL-aSparedSpawn-32 AC7 expected a reused_cache 0 stamp and a scoped next push, got rc=$_rc: $_out" ;;
esac

# AC12: the declared STUB gets no mode and no clause.
git commit -q --allow-empty -m "lin stub"; rm -f "$lin_gd"/gate-*green*
printf '#!/usr/bin/env bash\nexit 0\n' > "$lin/stub.sh"
_out=$(run_lin_push GOV_GATE_CMD_TEST=1 GOV_GATE_CMD="bash $lin/stub.sh"); _rc=$?
case "$_rc|$_out" in
  *"reuse: lineage"*) bad "LIN AC12 the STUB bar's FULL line carries reuse: lineage: $_out" ;;
  "0|"*"FULL gate on main push"*"bar: STUB"*) ok "LIN AC12 the STUB bar's FULL line names no reuse mode" ;;
  *) bad "LIN AC12 expected a FULL STUB push with no reuse clause, got rc=$_rc: $_out" ;;
esac
# AC12: a declared GATE_CMD naming another tracked script never receives the mode.
printf '#!/usr/bin/env bash\nprintf "%%s|%%s" "${GATE_REUSE-unset}" "${GATE_REUSE_LINEAGE-unset}" > "%s/other-saw"\nexit 0\n' "$lin" > other-bar.sh
printf 'GATE_CMD="bash other-bar.sh"\n' > .unattended.conf
git add -A; git commit -q -m "lin other"; rm -f "$lin_gd"/gate-*green*
_out=$(run_lin_push GOV_GATE_CMD="bash other-bar.sh"); _rc=$?
case "$_rc|$(cat "$lin/other-saw" 2>/dev/null)|$_out" in
  *"reuse: lineage"*) bad "LIN AC12 a non-runner bar's FULL line carries reuse: lineage: $_out" ;;
  "0|unset|unset|"*) ok "LIN AC12 a declared non-runner bar runs with GATE_REUSE and GATE_REUSE_LINEAGE unset" ;;
  *) bad "LIN AC12 expected the declared bar to run with both reuse knobs unset, got rc=$_rc saw '$(cat "$lin/other-saw" 2>/dev/null)': $_out" ;;
esac

# --- TOOL-aSparedSpawn-33 AC1 AC3: A DIRECT BAR'S ENTRY MEETS THE PUSH. A copy of the real runner, a
# --- leg `pa` that records the GIT_EXEC_PATH it ran under, and a `remote` leg `pr`. A direct bar from
# --- this shell earns pr's entry at the very commit the push then sends, since a remote leg is keyed on
# --- HEAD; its own full green is put back to the first push's, or it would cover the push and no bar
# --- would run. The push is scoped, offers reuse, and must meet that entry: before the hook restored
# --- the caller's environment, git's GIT_EXEC_PATH, PATH head and (on Git for Windows) LC_CTYPE moved
# --- the key. The sample, which the hook does not let a push choose, may draw pr; a draw happens only
# --- after a cached ok matched, so a sampled pr is the entry met too.
dg="$tmp/dg"; mkdir -p "$dg/hooks"
cp "$SRC/.githooks/pre-push" "$dg/hooks/pre-push"
git init -q --bare "$dg/remote.git"; git init -q "$dg/work"
cd "$dg/work" || exit 2
git config user.email t@example.com; git config user.name t; git config core.autocrlf false
git config core.hooksPath "$dg/hooks"
mkdir -p "$RUN_GATES" fx ga gb
cp "$SRC/$RUN_GATES_DIR/run-gates.sh" "$SRC/$RUN_GATES_DIR/gate-fingerprint.sh" \
   "$SRC/$RUN_GATES_DIR/gate-profiles.txt" "$RUN_GATES/"
printf '#!/usr/bin/env bash\nprintf "%%s" "${GIT_EXEC_PATH-unset}" > "%s/gep"\n' "$dg" > fx/a.sh
printf '#!/usr/bin/env bash\necho r\n' > fx/r.sh
echo x > ga/f; echo y > gb/f
printf '%s\n' '[' \
  '  {"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},' \
  '  {"name": "pr", "argv": ["bash", "fx/r.sh"], "guard": ["gb/"], "reads": {"remote": "fixture"}}' \
  ']' > gate-legs.json
git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
git remote add origin "$dg/remote.git"
dg_gd=$(cd "$(git rev-parse --git-dir)" && pwd)
touch "$dg_gd/push-main-active"
( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 git push -q origin main ) >/dev/null 2>&1
echo x2 > ga/f; echo y2 > gb/f; git add -A; git commit -q -m "dg earn"
cp "$dg_gd/gate-full-green" "$dg/green1" 2>/dev/null
( unset GOV_GATE_CMD GOV_GATE_CMD_TEST
  GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 GATE_BASE=$(git hash-object -t tree /dev/null) bash "$RUN_GATES/run-gates.sh" ) >/dev/null 2>&1
cp "$dg/green1" "$dg_gd/gate-full-green" 2>/dev/null
rm -f "$dg/gep"
_out=$( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 git push origin main 2>&1 ); _rc=$?
case "$_rc|$_out" in
  "0|"*"scoped gate on main push"*"reuse offered to remote and history legs"*"GATE reuse pr"*|"0|"*"scoped gate on main push"*"reuse offered to remote and history legs"*"pr  (sampled against a cached ok)"*)
    ok "TOOL-aSparedSpawn-33 AC1 a push through the real hook meets the remote leg's entry a direct bar earned" ;;
  *) bad "TOOL-aSparedSpawn-33 AC1 expected the scoped push to reuse pr from the direct bar's entry, got rc=$_rc: $_out" ;;
esac
case "$(cat "$dg/gep" 2>/dev/null)" in
  ""|unset) bad "TOOL-aSparedSpawn-33 AC3 leg pa did not see GIT_EXEC_PATH during the push: '$(cat "$dg/gep" 2>/dev/null)'" ;;
  *) ok "TOOL-aSparedSpawn-33 AC3 the legs keep the hook's environment: pa saw GIT_EXEC_PATH during the push" ;;
esac
cd "$pfx_home" || exit 2
# ---- TOOL-dSteadyBar-5: THE POLICY READER A FIXTURE COPIES ANSWERS ---------------------------------
# The hook reads a reader that refuses as every-red, so a short copy reds the arms below and names none
# of them. This arm asks a committed copy itself, and its red prints the reader's own message. Red with
# `presets.py` out of POLICY_COPY. WHAT THIS DOES NOT CHECK: a file only another key's reading needs.
pk_d="$tmp/pk"
( git init -q --template= "$pk_d" && write_policy_kit "$pk_d/$KIT_REL/$PK" && mkdir -p "$pk_d/.governance" \
  && printf '[verdict]\nblocks = "every-red"\n' > "$pk_d/.governance/policy.toml" \
  && git -C "$pk_d" add -A && git -C "$pk_d" commit -q -m init ) >/dev/null 2>&1 \
  || bad "PK could not build its fixture"
_o=$(cd "$pk_d" && "$_rkd_py" "$KIT_REL/$PK/policy.py" get verdict.blocks --rev HEAD 2>"$tmp/pk-err"); _rc=$?
case "$_rc|${_o%$'\r'}" in
  "0|every-red") ok "PK the policy reader write_policy_kit copies answers verdict.blocks in a committed fixture" ;;
  *) bad "PK the copied policy reader (${POLICY_COPY[*]##*/}) did not answer every-red, got rc=$_rc '$_o': $(<"$tmp/pk-err")" ;;
esac

# ---- TOOL-dWitnessedBar-3, TOOL-dDerivedDocket-24: WHICH RED BLOCKS, READ AT R --------------------
# A scratch repo whose `.governance/policy.toml` at the pushed remote tip R declares `verdict.blocks`,
# read through a copy of the policy kit committed beside it, and whose `.githooks/gate-env.sh` there
# declares the age bound. A stub gate writes the run record a real runner would: a RED verdict and one
# attribution row in the ten-column order, its ninth field `blocks` derived by the run-gates kit's own
# `lib-verdict.sh` under the GATE_VERDICT_BLOCKS the hook handed it, reading `GATE_RUN_ID` and
# `GATE_ATTRIBUTE` from the hook. The stub also records what the hook exported, so an arm can grade
# what reached the runner.
ir_env="$tmp/ir-env.txt"
irstub="$tmp/irstub.sh"
ir_lib="$SRC/$RUN_GATES_DIR/lib-verdict.sh"
cat > "$irstub" <<'IRSTUB'
#!/usr/bin/env bash
d="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"; mkdir -p "$d"
. "$IR_LIB"
b=$(derive_red_blocks "${GATE_VERDICT_BLOCKS:-}" "${IR_VERDICT:-INHERITED}")
printf 'verdict\tRED\nfailed\t1\ntree_moved\t%s\n' "${IR_MOVED:-no}" > "$d/verdict"
printf 'x\t%s\t1\t0\t%s\t%s\t-\t-\t%s\tstub\n' "${IR_VERDICT:-INHERITED}" "${GATE_ATTRIBUTE:-none}" "${IR_AGE:-3}" "$b" > "$d/attribution"
printf 'policy=%s age=%s attr=%s\n' "${GATE_VERDICT_BLOCKS:-}" "${GATE_INHERITED_RED_MAX_AGE:-}" "${GATE_ATTRIBUTE:-}" > "$IR_ENV"
echo "FAKE LEG failed"; exit 1
IRSTUB
write_ir_policy() { # value | "" (a policy file with no [verdict]) -> .governance/policy.toml in the cwd
  mkdir -p .governance
  if [ -n "$1" ]; then printf '[verdict]\nblocks = "%s"\n' "$1" > .governance/policy.toml
  else printf '[runtime]\nagents-in-flight = 6\n' > .governance/policy.toml; fi
}
build_ir_fixture() { # tag · kit (kit:<value>, kit: for no key, nokit, broken) · gate-env body (printf %b) -> a pushed main at R; sets IR_R
  build_pushed_fixture "$tmp/ir-$1" work build_ir_tree "$2" "$3" || return 1
  cd "$tmp/ir-$1/work" || return 1
  IR_R=$(git rev-parse HEAD)
}
build_ir_tree() { # fixture dir · work dir · kit · gate-env body -> build_ir_fixture's tree, committed and pushed
  local d=$1 kit=$3 body=$4
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$2"
  cd "$2" || return 1
  git config core.hooksPath "$d/hooks"
  git config core.autocrlf false
  mkdir -p .githooks "$KIT_REL"
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  case "$kit" in
    kit:*) write_policy_kit "$KIT_REL/$PK"
           write_ir_policy "${kit#kit:}" ;;
    broken) mkdir -p "$KIT_REL/$PK"
            printf 'import sys\nsys.exit(3)\n' > "$KIT_REL/$PK/policy.py" ;;
  esac
  printf '%b' "$body" > .githooks/gate-env.sh
  # The kit root, on the rung this hook reads it from when no receipt or root install names it.
  printf 'GOV_KITROOT=%s\n' "$KIT_REL" >> .githooks/gate-env.sh
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
  return 0
}
run_ir_push() { # [env assignments…] -> the push's merged output, then `rc=<n>` on its own line
  git commit -q --allow-empty -m "ir $RANDOM" >/dev/null 2>&1
  local o r
  o=$( env GATE_SELFTESTS= IR_ENV="$ir_env" IR_LIB="$ir_lib" GOV_GATE_CMD="bash $irstub" "$@" git push origin main 2>&1 ); r=$?
  printf '%s\nrc=%s\n' "$o" "$r"
}
write_ir_stamp() { # sha · base · max_age · blocks -> a planted gate-inherited-green
  printf 'sha\t%s\nfingerprint\t\nmanifest_blob\t\nselftests\t\nbase\t%s\nmax_age\t%s\nblocks\t%s\nlegs\tx\nrun_id\ttest\n' \
    "$1" "$2" "$3" "$4" > "$(git rev-parse --git-dir)/gate-inherited-green"
}

# AC1, the hook's half: R reads every-red and the pushed branch loosens its OWN copy to own-only. The
# policy line reads every-red, and an inherited-only red is blocked. A reader of the pushed tree would land it.
build_ir_fixture ac1 kit:every-red 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC1 could not build its fixture"
write_ir_policy own-only
git add -A >/dev/null 2>&1; git commit -q -m "the branch grants itself own-only" >/dev/null 2>&1
_o=$(run_ir_push)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads every-red"*"this red does not land under verdict.blocks every-red — x reads INHERITED and blocks"*"rc=1")
    ok "IR AC1 a branch-committed own-only is not read: R's every-red binds and the red is blocked" ;;
  *) bad "IR AC1 expected R's every-red and a blocked push, got: $_o" ;;
esac

# AC2: under own-mixed-contended at R, a red whose one leg reads INHERITED and not aged lands, naming
# the leg; the same bar with the leg MIXED is blocked. The value and the bound reach the runner too.
FX_TEMPLATE=1 build_ir_fixture ac2 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC2 could not build its fixture"
_o=$(run_ir_push)
case "$_o" in
  *"every red passes — landing under verdict.blocks own-mixed-contended: x"*"rc=0") ok "IR AC2 an inherited-only red within its age lands under own-mixed-contended" ;;
  *) bad "IR AC2 expected the landing line and exit 0, got: $_o" ;;
esac
case "$(cat "$ir_env" 2>/dev/null)" in
  "policy=own-mixed-contended age=10 attr=${IR_R}") ok "IR AC2 the runner is handed own-mixed-contended, the bound 10 and R" ;;
  *) bad "IR AC2 the runner was handed: $(cat "$ir_env" 2>/dev/null)" ;;
esac
# TOOL-dWitnessedBar-3 AC4, the hook's arm: one MIXED leg is refused under own-mixed-contended at R …
_o=$(run_ir_push IR_VERDICT=MIXED)
case "$_o" in
  *"this red does not land under verdict.blocks own-mixed-contended — x reads MIXED and blocks"*"rc=1") ok "IR TOOL-dWitnessedBar-3 AC4 a MIXED leg is blocked under own-mixed-contended" ;;
  *) bad "IR TOOL-dWitnessedBar-3 AC4 a MIXED leg must block under own-mixed-contended, got: $_o" ;;
esac
# … and admitted under own-only at R, the value read there and not from the pushed tree.
build_ir_fixture ac2o kit:own-only 'INHERITED_RED_MAX_AGE=10\n' || bad "IR TOOL-dWitnessedBar-3 AC4 could not build its fixture"
write_ir_policy every-red
git add -A >/dev/null 2>&1; git commit -q -m "the branch tightens its own copy" >/dev/null 2>&1
_o=$(run_ir_push IR_VERDICT=MIXED)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads own-only"*"every red passes — landing under verdict.blocks own-only: x"*"rc=0")
    ok "IR TOOL-dWitnessedBar-3 AC4 a MIXED leg lands under the own-only read at R" ;;
  *) bad "IR TOOL-dWitnessedBar-3 AC4 a MIXED leg must land under the own-only read at R, got: $_o" ;;
esac

# TOOL-cFencedWalk-1 AC4: an ENVIRONMENT row lands where an INHERITED one does, and says so first. Its
# fixture is its own: the MIXED push above LANDED every-red, which R in that fixture now declares.
build_ir_fixture env kit:own-only 'INHERITED_RED_MAX_AGE=10\n' || bad "IR cFencedWalk-1 AC4 could not build its fixture"
_o=$(run_ir_push IR_VERDICT=ENVIRONMENT)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads own-only"*"pre-push: ENVIRONMENT legs are green at R and at the pushed commit"*": x"*"every red passes — landing under verdict.blocks own-only: x"*"rc=0") ok "IR cFencedWalk-1 AC4 an ENVIRONMENT leg lands, named first" ;;
  *) bad "IR cFencedWalk-1 AC4 an ENVIRONMENT leg must land, named, got: $_o" ;;
esac

# AC15: the same inherited-only record on a bar whose verdict reads tree_moved yes is blocked, naming it.
FX_TEMPLATE=1 build_ir_fixture ac15 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC15 could not build its fixture"
_o=$(run_ir_push IR_MOVED=yes)
case "$_o" in
  *"the tree moved while the bar ran, so no verdict describes the pushed commit"*"rc=1") ok "IR AC15 a moved tree blocks an inherited-only red" ;;
  *) bad "IR AC15 a moved tree must block, got: $_o" ;;
esac

# AC17, FLIPPED by TOOL-dUnstuckLanding-16 (ruling TOOL-dUnstuckLanding-22): an aged row, and an
# age-unproven one, LAND — the age escalates the driver's ask and decides no landing. A blank, zero
# or non-numeric bound reads NO bound, announced, and lands too; the runner is handed no bound.
for _a in aged -; do
  _o=$(run_ir_push IR_AGE="$_a")
  case "$_o" in
    *"every red passes — landing under verdict.blocks own-mixed-contended: x"*"rc=0") ok "IR AC17 an inherited leg with age '$_a' lands" ;;
    *) bad "IR AC17 an inherited leg with age '$_a' must land, got: $_o" ;;
  esac
done
for _b in "" 0 ten; do
  build_ir_fixture "ac17$_b" kit:own-mixed-contended "INHERITED_RED_MAX_AGE=$_b\n" || bad "IR AC17 could not build its fixture"
  _o=$(run_ir_push)
  case "$_o" in
    *"reads own-mixed-contended — read by policy.py get, with no age bound in .githooks/gate-env.sh there, so no leg is aged"*"landing under verdict.blocks own-mixed-contended: x"*"rc=0")
      ok "IR AC17 the bound '$_b' reads no bound, announced, and lands" ;;
    *) bad "IR AC17 the bound '$_b' must read no bound and land, got: $_o" ;;
  esac
  case "$(cat "$ir_env" 2>/dev/null)" in
    "policy=own-mixed-contended age= attr=${IR_R}") ok "IR AC17 the bound '$_b' hands the runner no bound" ;;
    *) bad "IR AC17 the bound '$_b' handed the runner: $(cat "$ir_env" 2>/dev/null)" ;;
  esac
done

# TOOL-dUnstuckLanding-16 AC3, re-pointed by TOOL-dWitnessedBar-3: R's policy file sets no
# `verdict.blocks`, so the policy kit's reader answers the catalogue default own-only and an aged
# inherited-only red lands. every-red at R blocks it, and so does a policy reader that fails, which
# reads every-red — a broken reader must never land a red. The branch's own copy says something else
# each time, so a reader of the pushed tree is graded too.
build_ir_fixture ac3d kit: 'INHERITED_RED_MAX_AGE=2\n' || bad "IR TOOL-dUnstuckLanding-16 AC3 could not build its fixture"
write_ir_policy every-red
git add -A >/dev/null 2>&1; git commit -q -m "the branch declares every-red in its own copy" >/dev/null 2>&1
_o=$(run_ir_push IR_AGE=aged)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads own-only — read by policy.py get"*"every red passes — landing under verdict.blocks own-only: x"*"rc=0")
    ok "IR TOOL-dUnstuckLanding-16 AC3 an undeclared key reads the catalogue default own-only and an aged inherited red lands" ;;
  *) bad "IR TOOL-dUnstuckLanding-16 AC3 an undeclared key must read own-only and land, got: $_o" ;;
esac
case "$(cat "$ir_env" 2>/dev/null)" in
  "policy=own-only age=2 attr=${IR_R}") ok "IR TOOL-dUnstuckLanding-16 AC3 the default hands the runner own-only and the declared bound 2" ;;
  *) bad "IR TOOL-dUnstuckLanding-16 AC3 the default handed the runner: $(cat "$ir_env" 2>/dev/null)" ;;
esac
for _p in kit:every-red broken; do
  build_ir_fixture "ac3${_p#kit:}" "$_p" 'INHERITED_RED_MAX_AGE=2\n' || bad "IR TOOL-dUnstuckLanding-16 AC3 could not build its fixture"
  _o=$(run_ir_push IR_AGE=aged)
  case "$_o" in
    *"every red passes"*) bad "IR TOOL-dUnstuckLanding-16 AC3 '$_p' at R landed an inherited red: $_o" ;;
    *"verdict.blocks at ${IR_R:0:8} reads every-red"*"rc=1") ok "IR TOOL-dUnstuckLanding-16 AC3 '$_p' at R reads every-red and blocks the red" ;;
    *) bad "IR TOOL-dUnstuckLanding-16 AC3 '$_p' at R must read every-red and block, got: $_o" ;;
  esac
done
# No policy kit at all: the catalogue default own-only, said as such.
build_ir_fixture ac3n nokit 'INHERITED_RED_MAX_AGE=2\n' || bad "IR TOOL-dWitnessedBar-3 could not build its no-kit fixture"
_o=$(run_ir_push)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads own-only — no policy kit resolves, so the catalogue default own-only applies"*"rc=0")
    ok "IR TOOL-dWitnessedBar-3 no policy kit reads the catalogue default own-only, announced" ;;
  *) bad "IR TOOL-dWitnessedBar-3 no policy kit must read own-only, announced, got: $_o" ;;
esac

# Closing review round 1 M12 (id 18), re-pointed: R carries NO .githooks/gate-env.sh, so no age bound
# is read, naming the file, and an inherited-only red still lands under the value at R. The branch
# restores its own copy, which the hook sources and never reads a bound from.
build_ir_fixture m12 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=2\n' || bad "IR M12 could not build its fixture"
git rm -q .githooks/gate-env.sh >/dev/null 2>&1; git commit -q -m "R carries no gate-env" >/dev/null 2>&1
git push -q --no-verify origin main >/dev/null 2>&1; IR_R=$(git rev-parse HEAD)
mkdir -p .githooks; printf 'INHERITED_RED_MAX_AGE=2\nGOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
git add -A >/dev/null 2>&1; git commit -q -m "the branch restores its own copy" >/dev/null 2>&1
_o=$(run_ir_push)
case "$_o" in
  *"verdict.blocks at ${IR_R:0:8} reads own-mixed-contended — read by policy.py get, with no age bound in .githooks/gate-env.sh there"*"every red passes — landing under verdict.blocks own-mixed-contended: x"*"rc=0")
    ok "IR M12 a gate-env absent at R reads no bound and an inherited red lands" ;;
  *) bad "IR M12 a gate-env absent at R must read no bound and land, got: $_o" ;;
esac

# AC4: an inherited green whose base IS the remote sha, written under the value at R, selects the
# scoped gate and names itself; once the remote moves past that base, the same stamp forces FULL.
FX_TEMPLATE=1 build_ir_fixture ac4 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC4 could not build its fixture"
git commit -q --allow-empty -m c1 >/dev/null 2>&1
write_ir_stamp "$(git rev-parse HEAD)" "$IR_R" 10 own-mixed-contended
# TOOL-dWitnessedBar-58 AC1 (S1): this push's bar is a capturing stub in place of $green, exiting 0 as it
# does, and writing the GATE_BASE_FROM its own environment holds to the suite scratch file `IR_BF_ENV`
# names, rooted at `$tmp` as `docstub`'s `$DOCS_ENV` is (TOOL-dWitnessedBar-63 S28), never under the
# fixture's git dir: the bar command is where the hook's export is still visible, since the runner unsets
# it before any leg. An absent file fails the arm. Red against a hook that drops the export on the
# inherited-green branch.
ir_bf="$tmp/ir-ac4/ir-base-from"; rm -f "$ir_bf"
printf '#!/usr/bin/env bash\nprintf "%%s" "${GATE_BASE_FROM-unset}" > "$IR_BF_ENV"\nexit 0\n' > "$tmp/ir-ac4/stub-bf.sh"
_o=$( GATE_SELFTESTS= IR_BF_ENV="$ir_bf" GOV_GATE_CMD="bash $tmp/ir-ac4/stub-bf.sh" bash -c 'git commit -q --allow-empty -m c2 && git push origin main' 2>&1 )
case "$_o" in
  *"scoped gate on main push"*"inherited green"*"at base ${IR_R:0:8}"*) ok "IR AC4 an inherited green at the remote sha scopes the gate" ;;
  *) bad "IR AC4 expected a scoped gate naming the inherited green, got: $_o" ;;
esac
case "$(cat "$ir_bf" 2>/dev/null || echo 'no file')" in
  inherited) ok "IR TOOL-dWitnessedBar-58 AC1 the inherited-green push hands its bar GATE_BASE_FROM=inherited" ;;
  *) bad "IR TOOL-dWitnessedBar-58 AC1 the inherited-green push's bar read GATE_BASE_FROM '$(cat "$ir_bf" 2>/dev/null || echo 'no file')': $_o" ;;
esac
_o=$( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" bash -c 'git commit -q --allow-empty -m c3 && git push origin main' 2>&1 )
case "$_o" in
  *"FULL gate on main push"*"the inherited green was earned against base ${IR_R:0:8}"*) ok "IR AC4 a moved remote sha forces FULL past the inherited green" ;;
  *) bad "IR AC4 expected FULL naming the stale base, got: $_o" ;;
esac

# TOOL-dWitnessedBar-3 AC4 (§8 F8): a stamp written under own-only while the value at R is
# own-mixed-contended forces FULL, naming both: a MIXED red that boundary blocks must not scope the gate.
FX_TEMPLATE=1 build_ir_fixture acb kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR TOOL-dWitnessedBar-3 AC4 could not build its stamp fixture"
write_ir_stamp "$(git rev-parse HEAD)" "$IR_R" 10 own-only
_o=$( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" bash -c 'git commit -q --allow-empty -m c && git push origin main' 2>&1 )
case "$_o" in
  *"FULL gate on main push"*"written under verdict.blocks own-only and the value at ${IR_R:0:8} is own-mixed-contended"*)
    ok "IR TOOL-dWitnessedBar-3 AC4 a stamp written under another value is refused" ;;
  *) bad "IR TOOL-dWitnessedBar-3 AC4 expected FULL naming both values, got: $_o" ;;
esac

# AC14: a stamp written under max_age 50 while the bound at R is 10 forces FULL, naming both.
FX_TEMPLATE=1 build_ir_fixture ac14 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC14 could not build its fixture"
write_ir_stamp "$(git rev-parse HEAD)" "$IR_R" 50 own-mixed-contended
_o=$( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" bash -c 'git commit -q --allow-empty -m c && git push origin main' 2>&1 )
case "$_o" in
  *"FULL gate on main push"*"written under max_age 50 and the bound at ${IR_R:0:8} is 10"*) ok "IR AC14 a stamp's wider window is not trusted" ;;
  *) bad "IR AC14 expected FULL naming both bounds, got: $_o" ;;
esac

# AC16: a STALE full green that predicate 2 refuses does not hide a usable inherited green.
FX_TEMPLATE=1 build_ir_fixture ac16 kit:own-mixed-contended 'INHERITED_RED_MAX_AGE=10\n' || bad "IR AC16 could not build its fixture"
git checkout -q -b elsewhere; git commit -q --allow-empty -m off >/dev/null 2>&1; _off=$(git rev-parse HEAD); git checkout -q main
printf 'sha\t%s\nfingerprint\t\nmanifest_blob\t\nrun_id\ttest\n' "$_off" > "$(git rev-parse --git-dir)/gate-full-green"
write_ir_stamp "$(git rev-parse HEAD)" "$IR_R" 10 own-mixed-contended
_o=$( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" bash -c 'git commit -q --allow-empty -m c && git push origin main' 2>&1 )
case "$_o" in
  *"scoped gate on main push"*"inherited green"*"is not an ancestor of the pushed tip"*) ok "IR AC16 a stale full green still reaches the inherited green" ;;
  *) bad "IR AC16 expected a scoped gate over a stale full green, got: $_o" ;;
esac

# AC11, the hook's half: its own reader, sliced out of the SHIPPED hook, run over this repository at
# HEAD, resolves the value THIS repository declares. ADOPTER-CORRECT (TOOL-aClassedKnob-1): the
# expectation is derived, never gov's own value, because an adopter may declare another. The oracle is
# the policy kit's own reader at HEAD for the value, and the committed gate-env.sh SOURCED in a
# subshell as KIT_REL is above for the bound, mapped through the kit contract the hook states: a bound
# that is not a positive integer reads none. A declaration the hook and the oracle read differently
# reds here, naming both.
# The R-scoped read is cut once, shared with the floor harness of TOOL-dWitnessedBar-106 below: its
# four functions by awk range, and its column-0 orders and policy path by grep.
_pp_read_fns=$(awk '/^read_policy_key\(\)/,/^}/; /^scan_policy_bytes\(\)/,/^}/; /^derive_strictest\(\)/,/^}/; /^read_policy_at\(\)/,/^}/' "$SRC/.githooks/pre-push"
  grep -E '^PP_[A-Z]+_ORDER=|^PP_POLICY_REL=' "$SRC/.githooks/pre-push")
_ir_fns=$(awk '/^resolve_python\(\)/,/^}/; /^resolve_kit_dir\(\)/,/^}/' "$SRC/.githooks/pre-push")$'\n'$_pp_read_fns
read_ir_policy() { # <repo> <sha> -> "<value> <bound>" as the sliced hook reader resolves it
  ( cd "$1" && top=$PWD && main_local="" && PP_READ_AT="" && _gate_env_rel=".githooks/gate-env.sh" && def=main \
    && GOV_KITROOT=$KIT_REL && eval "$_ir_fns" && check_reviewed_file() { :; } \
    && read_policy_at "$2" && printf '%s %s' "$PP_POLICY" "$PP_MAX_AGE" )
}
_ir_want=$( cd "$SRC" || exit 1
  _p=$("$_rkd_py" "$KIT_REL/$PK/policy.py" get verdict.blocks --rev HEAD 2>/dev/null) || _p=every-red
  _p=${_p%$'\r'}
  case "$_p" in own-only|own-mixed-contended|every-red) ;; *) _p=every-red ;; esac
  if _b=$(git show HEAD:.githooks/gate-env.sh 2>/dev/null); then
    unset INHERITED_RED_MAX_AGE
    eval "$_b" >/dev/null 2>&1
    _a=${INHERITED_RED_MAX_AGE:-}
  else _a=""; fi
  case "$_a" in ''|0*|*[!0-9]*) _a="" ;; esac
  printf '%s %s' "$_p" "$_a" )
_o=$(read_ir_policy "$SRC" "$(cd "$SRC" && git rev-parse HEAD)")
if [ -n "${_ir_want% }" ] && [ "$_o" = "$_ir_want" ]; then
  ok "IR AC11 this repository at HEAD reads the value and bound it declares: '$_o'"
else
  bad "IR AC11 this repository at HEAD read '${_o:-<nothing>}', its policy kit and gate-env.sh declare '$_ir_want'"
fi
# AC11, the reader's failing case: two fixture commits gov's own values cannot satisfy, one declaring
# every-red with a bound of 7 and one with no gate-env.sh and no key, which reads own-only, unbounded.
_d="$tmp/ir-ac11-reader"; mkdir -p "$_d/.githooks" "$_d/$KIT_REL/$PK"
( cd "$_d" && git init -q --template= && git config core.autocrlf false \
  && write_policy_kit "$KIT_REL/$PK" \
  && write_ir_policy every-red && printf 'INHERITED_RED_MAX_AGE=7\n' > .githooks/gate-env.sh \
  && git add -A && git commit -q -m every-red7 \
  && write_ir_policy "" && git rm -q .githooks/gate-env.sh && git add -A && git commit -q -m absent ) >/dev/null 2>&1
_o1=$(read_ir_policy "$_d" "$(git -C "$_d" rev-parse HEAD~1 2>/dev/null)")
_o2=$(read_ir_policy "$_d" "$(git -C "$_d" rev-parse HEAD 2>/dev/null)")
if [ "$_o1" = "every-red 7" ] && [ "$_o2" = "own-only " ]; then
  ok "IR AC11 the hook's reader reads every-red 7 where it is declared, and own-only unbounded where nothing is"
else
  bad "IR AC11 the hook's reader read '${_o1:-<nothing>}' for every-red 7 and '${_o2:-<nothing>}' for nothing declared"
fi

cd "$pfx_home" || exit 2

# ---- TOOL-dWitnessedBar-5: A BAR'S SELECTION AND verdict.held, READ AT R -----------------------------
# A scratch repo whose R holds the run-gates kit's selection reader, `verdict_flow.py` and the two
# modules it loads, and the policy kit with `verdict.held` declared. A stub bar writes a GREEN verdict
# and a `selection` into the run record the hook pinned, and records the GATE_SELFTESTS it was handed.
# AC5: a selection holding a row R does not derive is refused, its control a header-only selection
# that R derives exactly. AC6: `push-selected` at R exports the `changed` selection for an unset
# pusher value, and `on-demand` exports none.
sel_env="$tmp/sel-env.txt"
selstub="$tmp/selstub.sh"
cat > "$selstub" <<'SELSTUB'
#!/usr/bin/env bash
d="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"; mkdir -p "$d"
printf 'verdict\tGREEN\n' > "$d/verdict"
printf '# planted\n%b' "${SEL_ROWS:-}" > "$d/selection"
printf 'selftests=%s\n' "${GATE_SELFTESTS-<unset>}" > "$SEL_ENV"
exit 0
SELSTUB
build_sel_fixture() { # tag · verdict.held value -> a pushed main at R; sets SEL_R
  local tag=$1 held=$2
  local d="$tmp/sel-$tag"
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$d/work"
  cd "$d/work" || return 1
  git config core.hooksPath "$d/hooks"
  git config core.autocrlf false
  mkdir -p .githooks .governance "$RUN_GATES_DIR" "$KIT_REL/$PK"
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  cp "$SRC/$RUN_GATES_DIR/run-gates.sh" "$SRC/$RUN_GATES_DIR/verdict_flow.py" "$SRC/$RUN_GATES_DIR/leg_factory.py" \
     "$SRC/$RUN_GATES_DIR/regen.py" "$RUN_GATES_DIR/"
  write_policy_kit "$KIT_REL/$PK"
  printf '[verdict]\nheld = "%s"\n' "$held" > .governance/policy.toml
  printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
  SEL_R=$(git rev-parse HEAD)
}
run_sel_push() { # [env options and assignments…] -> the push's merged output, then `rc=<n>` on its own line
  git commit -q --allow-empty -m "sel $RANDOM" >/dev/null 2>&1
  local o r
  o=$( env "$@" SEL_ENV="$sel_env" GOV_GATE_CMD="bash $selstub" git push origin main 2>&1 ); r=$?
  printf '%s\nrc=%s\n' "$o" "$r"
}
build_sel_fixture ac5 on-demand || bad "SEL AC5 could not build its fixture"
_o=$(run_sel_push GATE_SELFTESTS= SEL_ROWS='held\tx\tquarantine\tplanted by the branch\n')
case "$_o" in
  *"the bar's selection is not what ${SEL_R:0:8} derives"*"adds x · quarantine · planted by the branch"*"treating it as RED"*"rc=1")
    ok "SEL TOOL-dWitnessedBar-5 AC5 a run record whose selection holds a row R does not derive is refused" ;;
  *) bad "SEL TOOL-dWitnessedBar-5 AC5 expected the selection refused naming its row, got: $_o" ;;
esac
_o=$(run_sel_push GATE_SELFTESTS= SEL_ROWS='')
case "$_o" in
  *"selection is not what"*) bad "SEL TOOL-dWitnessedBar-5 AC5 control: a selection R derives exactly was refused: $_o" ;;
  *"rc=0") ok "SEL TOOL-dWitnessedBar-5 AC5 control: a selection R derives exactly is admitted" ;;
  *) bad "SEL TOOL-dWitnessedBar-5 AC5 control: expected exit 0, got: $_o" ;;
esac
cd "$pfx_home" || exit 2
build_sel_fixture ac6 push-selected || bad "SEL AC6 could not build its fixture"
_o=$(run_sel_push -u GATE_SELFTESTS SEL_ROWS='')
case "$_o|$(cat "$sel_env" 2>/dev/null)" in
  *"verdict.held at ${SEL_R:0:8} reads push-selected"*"rc=0|selftests=changed")
    ok "SEL TOOL-dWitnessedBar-5 AC6 push-selected at R exports the changed selection for an unset pusher value" ;;
  *) bad "SEL TOOL-dWitnessedBar-5 AC6 expected the export of GATE_SELFTESTS=changed, got: $_o | $(cat "$sel_env" 2>/dev/null)" ;;
esac
cd "$pfx_home" || exit 2
build_sel_fixture ac6c on-demand || bad "SEL AC6 control could not build its fixture"
_o=$(run_sel_push -u GATE_SELFTESTS SEL_ROWS='')
case "$_o|$(cat "$sel_env" 2>/dev/null)" in
  *"reads push-selected"*) bad "SEL TOOL-dWitnessedBar-5 AC6 control: on-demand at R exported a selection: $_o" ;;
  *"rc=0|selftests=<unset>") ok "SEL TOOL-dWitnessedBar-5 AC6 control: on-demand at R exports nothing" ;;
  *) bad "SEL TOOL-dWitnessedBar-5 AC6 control: expected no export, got: $_o | $(cat "$sel_env" 2>/dev/null)" ;;
esac
cd "$pfx_home" || exit 2

# ---- TOOL-dDerivedDocket-26: AN EXIT 0 IS NOT A VERDICT UNTIL THE RUN RECORD SAYS SO ------------------
# A STUB RUNNER at the hook's DEFAULT command, TRACKED at the runner's own path, so the hook takes it
# for the runner whether GOV_GATE_CMD is unset or names it (F8, below); only the declared STUB and a
# declared GATE_CMD naming another script go unchecked. It exits 0 in every mode; the variable is
# what it writes into the run record of the id the hook pinned. The GREEN mode is the control:
# without it a hook that blocked every push would pass the two arms that expect a block.
build_vr_fixture() { # tag -> a pushed main whose tree carries the stub runner; cwd moves into its work tree
  local d="$tmp/vr-$1"
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$d/work"
  cd "$d/work" || return 1
  git config core.hooksPath "$d/hooks"
  mkdir -p "$KIT_REL/$RUN_GATES" .githooks
  # The rung the hook reads the kit root from when no receipt and no root install name it.
  printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  cat > "$KIT_REL/$RUN_GATES/run-gates.sh" <<'VRSTUB'
#!/usr/bin/env bash
[ -n "${VR_IDS:-}" ] && printf '%s\n' "$GATE_RUN_ID" >> "$VR_IDS"
d="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"
case "${VR_MODE:-none}" in
  green) mkdir -p "$d" && printf 'verdict\tGREEN\n' > "$d/verdict" ;;
  red)   mkdir -p "$d" && printf 'verdict\tRED\n' > "$d/verdict" ;;
esac
exit 0
VRSTUB
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
}
# Each push carries a tree no earlier push carried, through a counter no reset rewinds, so no per-tree
# verdict can cover one and every push runs its bar.
run_vr_push() { # [env assignments…] -> VR_OUT and VR_RC, the push's merged output and its status
  VR_N=$((${VR_N:-0} + 1)); printf '%s\n' "$VR_N" > vr-count
  git add vr-count >/dev/null 2>&1; git commit -q -m "vr $VR_N" >/dev/null 2>&1
  VR_OUT=$( env -u GOV_GATE_CMD -u GATE_RUN_ID GATE_SELFTESTS= "$@" git push origin main 2>&1 ); VR_RC=$?
}
build_vr_fixture ac5 || bad "VR could not build its fixture"
# AC5, the hook's half: a runner that exits 0 and writes NO record is blocked — the
# TOOL-aSurfacedLexicon-25 shape, where the status alone let a push through with no bar run.
run_vr_push VR_MODE=none
case "$VR_RC|$VR_OUT" in
  1*"left no verdict in its run record"*) ok "VR AC5 an exit 0 with no run record is blocked, naming the missing verdict" ;;
  *) bad "VR AC5 an exit 0 with no run record must block, got rc $VR_RC: $VR_OUT" ;;
esac
git reset -q --hard origin/main
run_vr_push VR_MODE=red
case "$VR_RC|$VR_OUT" in
  1*"reads verdict 'RED', not GREEN"*) ok "VR AC5 an exit 0 over a RED record is blocked" ;;
  *) bad "VR AC5 an exit 0 over a RED record must block, got rc $VR_RC: $VR_OUT" ;;
esac
git reset -q --hard origin/main
run_vr_push VR_MODE=green
[ "$VR_RC" = 0 ] && ok "VR control: an exit 0 over its own GREEN record lands" \
  || bad "VR control: an exit 0 over its own GREEN record must land, got rc $VR_RC: $VR_OUT"
# AC15: an inherited GATE_RUN_ID naming a pre-planted GREEN record buys nothing, because the hook pins
# and clears its OWN id; and two consecutive pushes pin two different ids.
_vgd=$(git rev-parse --git-dir)
mkdir -p "$_vgd/gate-run/planted"; printf 'verdict\tGREEN\n' > "$_vgd/gate-run/planted/verdict"
run_vr_push VR_MODE=none GATE_RUN_ID=planted
[ "$VR_RC" = 1 ] && ok "VR AC15 an inherited id naming a planted GREEN record is not honoured" \
  || bad "VR AC15 a planted GREEN record under an inherited id satisfied the boundary: rc $VR_RC: $VR_OUT"
git reset -q --hard origin/main
: > "$tmp/vr-ids"
run_vr_push VR_MODE=green VR_IDS="$tmp/vr-ids"; run_vr_push VR_MODE=green VR_IDS="$tmp/vr-ids"
case "$(sort -u "$tmp/vr-ids" | grep -c .)|$(grep -c '^planted$' "$tmp/vr-ids")" in
  "2|0") ok "VR AC15 two pushes pin two different ids, neither the inherited one" ;;
  *) bad "VR AC15 the stub runner saw these ids: $(tr '\n' ' ' < "$tmp/vr-ids")" ;;
esac
# S6's announcement: the declared STUB is not the runner and writes no record, so it is not checked.
git commit -q --allow-empty -m "vr override" >/dev/null 2>&1
_o=$( GATE_SELFTESTS= GOV_GATE_CMD="bash $green" git push origin main 2>&1 ); _r=$?
case "$_r|$_o" in
  0*"STUB"*"its run record is not checked for an override command"*) ok "VR a STUB override lands and the skipped record check is announced" ;;
  *) bad "VR a STUB override must land with the skip announced, got rc $_r: $_o" ;;
esac
# F8 (closing diff review round 1): THE KNOB DOES NOT SWITCH S6 OFF. GOV_GATE_CMD naming the runner
# itself, with no test escape, vets as `tracked` and earns the lander marker, so the record check has
# to run for it exactly as for the default command. The stub runner above exits 0 and writes no record.
git reset -q --hard origin/main
run_vr_push VR_MODE=none GOV_GATE_CMD_TEST= GOV_GATE_CMD="bash $KIT_REL/$RUN_GATES/run-gates.sh"
case "$VR_RC|$VR_OUT" in
  1*"left no verdict in its run record"*) ok "VR F8 GOV_GATE_CMD naming the runner is still held to its run record: an exit 0 with none is blocked" ;;
  *) bad "VR F8 GOV_GATE_CMD naming the runner switched the record check off, got rc $VR_RC: $VR_OUT" ;;
esac
# ITS CONTROL: the same override over the runner's own GREEN record lands, so the arm above is the
# record check and not a refusal of the override itself.
git reset -q --hard origin/main
run_vr_push VR_MODE=green GOV_GATE_CMD_TEST= GOV_GATE_CMD="bash $KIT_REL/$RUN_GATES/run-gates.sh"
[ "$VR_RC" = 0 ] && ok "VR F8 control: GOV_GATE_CMD naming the runner lands over the runner's own GREEN record" \
  || bad "VR F8 control: GOV_GATE_CMD naming the runner must land over a GREEN record, got rc $VR_RC: $VR_OUT"
# AND THE ONE SANCTIONED SKIP: a declared GATE_CMD naming ANOTHER tracked script writes no record this
# hook can read, so the check is skipped for it and the skip is announced, naming the script.
printf '#!/usr/bin/env bash\nexit 0\n' > other-bar.sh
printf 'GATE_CMD="bash other-bar.sh"\n' > .unattended.conf
git add other-bar.sh .unattended.conf >/dev/null 2>&1; git commit -q -m "declare another bar" >/dev/null 2>&1
_o=$( env -u GATE_RUN_ID GATE_SELFTESTS= GOV_GATE_CMD_TEST= GOV_GATE_CMD="bash other-bar.sh" git push origin main 2>&1 ); _r=$?
case "$_r|$_o" in
  0*"runs the declared GATE_CMD 'other-bar.sh', not this kit's runner"*"not checked"*) ok "VR F8 a declared GATE_CMD naming another script lands, its record skip announced by name" ;;
  *) bad "VR F8 a declared GATE_CMD naming another script must land with its skip announced, got rc $_r: $_o" ;;
esac
cd "$pfx_home" || exit 2

# THE CLASS (TOOL-aRepatriatedFork-49 S5): every GATE_/GOV_ name the runner reads through `$` is in
# exactly one set — the names the hook clears before gate-env.sh runs, the names it clears before a
# non-stub bar, or the inert set below, each of which the runner's own invariant keeps from turning a
# leg into a PASS or a SKIP. A new knob reds here until someone decides which it is.
#   GATE_BASE GATE_FULL GATE_RUN_ID — the hook sets each on the path where it matters; an inherited
#     GATE_FULL only widens the run, and GATE_FULL=1 makes GATE_BASE irrelevant.
#   GATE_SELFTESTS — adds legs, and predicate 8 forces a full bar for it.
#   the rest — width, timeouts, the wall, the turnstile, reaping and the run log: a breach is RED.
#   GATE_ATTRIBUTE GATE_VERDICT_BLOCKS GATE_INHERITED_RED_MAX_AGE — the hook clears the policy pair
#     and sets all three from R itself (TOOL-dDerivedDocket-23, -24), and attribution is report-only.
#   GATE_AMBIENT_TMP GATE_HOST_RATIO — assigned in the runner, from TMPDIR and as a source constant.
#   GATE_OUTER_AMBIENT_TMP — the temp root an outer adopter runner started under, read once and unset
#     before any leg; it moves only which directory the scratch count and the dead-owner sweep read,
#     and that sweep needs a dead owner, so it never moves a leg or a verdict (TOOL-dQuietDisk-9 S8).
#   GATE_DOCS_BASE — the hook clears it for every bar, a STUB included, and sets it only on a doc-only
#     decision (TOOL-dThriftyLanding-3), as it sets GATE_BASE on the path where that matters.
#   GATE_MEMPAUSE GATE_MEMPAUSE_HOLD GATE_MEMINFO — the memory pause's threshold, its hold bound and the
#     reading it takes, GATE_CGROUP_ROOT's sibling: a hold narrows the pool and always ends, and an
#     unreadable host makes it INERT (TOOL-aGraftedHelix-7). Width class.
#   GATE_CENSUS_EVERY — the foreign-load census period; the census writes evidence into each `.leg`
#     row and decides no verdict (TOOL-aGraftedHelix-5). Classified by TOOL-aClassedKnob-1.
#   GOV_REMOTE GOV_DEFAULT_BRANCH — read by the runner's inlined remote ladder for the scope base
#     only (TOOL-dLadderedRemote-2), and the hook sets GATE_BASE or GATE_FULL=1 on every path, either
#     of which outranks that base. The runner takes the OBSERVED branch, so GOV_DEFAULT_BRANCH selects
#     nothing there even when it is read (TOOL-dLadderedRemote-5).
#   GATE_TURNSTILE_DIR — where the host beacon and queue live; it decides contention only, as GATE_TURNSTILE=0 does (TOOL-aFrugalTurnstile-5 F1).
#   GATE_TURNSTILE_HOLDER — a holder's nonce; scrubbing it would queue a pushing leg behind its own parent bar (TOOL-aFrugalTurnstile-5 F1).
#   GATE_TURNSTILE_SLOTS — how many bars the host turnstile admits; it decides contention only, never a leg (TOOL-aPairedSlots-1).
#   GATE_REUSE_PUSH GATE_REUSE_LINEAGE GATE_REUSE_DIGEST_ENV GATE_REUSE_SAMPLE GATE_REUSE_DAY — the hook
#     clears each for every bar, a STUB included, and sets the first three only on the decision that
#     asks for it, as it does GATE_DOCS_BASE (TOOL-aSparedSpawn-13 S10, -16 S6, -32 S6, -33 S2).
#   GATE_PUSH_BASE — the hook overwrites it from git's own ref line on every gated push (S5).
#   GATE_CALIBRATION_RATES — read only under --calibrate-width, which no push bar passes, and unset
#     before any leg (TOOL-aSparedSpawn-2).
#   GATE_SELFTESTS_MAX_LAG — read only under GATE_SELFTESTS=changed, which predicate 8 forces FULL, and
#     it can hold only a held-tier leg that GATE_SELFTESTS added, never a leg of the default bar.
#   GATE_SPAWN_NOW — the spawn pause's reading, GATE_MEMINFO's sibling: a pause narrows the pool and
#     always ends (TOOL-aSparedSpawn-2). Width class.
#   GATE_CAUSE — the act that started the bar, written into its verdict and unset before any leg; the
#     hook exports `push:<sha>` over any inherited value on every gated push, and it selects no leg
#     and decides no verdict (TOOL-dWitnessedBar-25 S2).
#   GATE_BASE_FROM — where a scoped bar's base came from, read once and unset before any leg; the hook
#     clears it for every bar, a STUB included, and exports `inherited` on the inherited-green path
#     alone (TOOL-dWitnessedBar-56 S9), and its only effect is that a scoped run writes no per-tree
#     verdict, which costs a saving and never a leg or a verdict (TOOL-dWitnessedBar-40 S2).
#   GATE_SELECTION — the selection record a bar holds legs by, read once and unset before any leg; a
#     bar whose run record holds one is admitted only once `verdict_flow.py select --check` derives it
#     again at R, so a pusher's file holds no leg R does not (TOOL-dWitnessedBar-5 S2, S7). The hook
#     clears it for every bar, a STUB included, and sets it on no path (TOOL-dWitnessedBar-56 S9, §8 F2).
#   GATE_RERUN — re-runs each red leg once more on the same tree after every leg is reported, read
#     once and unset before any leg; it writes `<i>.rerun.*` beside the attempts and moves no verdict and
#     no exit code, so it can turn no leg into a PASS or a SKIP (TOOL-dWitnessedBar-8 S1, F6).
# Classified by TOOL-aSparedSpawn-33 S8.
#   GOV_ACT — the act a health-log line is keyed by, read by `add_health_event` alone, GOV_RUNLOG's
#     sibling: it selects no leg and decides no verdict (TOOL-dSteadyBar-5).
BAR_INERT_KNOBS="GOV_ACT GATE_BASE_FROM GATE_CAUSE GATE_RERUN GOV_REMOTE GOV_DEFAULT_BRANCH GATE_CALIBRATION_RATES GATE_PUSH_BASE GATE_REUSE_DAY GATE_REUSE_DIGEST_ENV GATE_REUSE_LINEAGE GATE_REUSE_PUSH GATE_REUSE_SAMPLE GATE_SELFTESTS_MAX_LAG GATE_SPAWN_NOW GATE_AMBIENT_TMP GATE_OUTER_AMBIENT_TMP GATE_DOCS_BASE GATE_ATTRIBUTE GATE_SELECTION GATE_HOST_RATIO GATE_VERDICT_BLOCKS GATE_INHERITED_RED_MAX_AGE GATE_BASE GATE_CENSUS_EVERY GATE_CGROUP_ROOT GATE_CORES GATE_FULL GATE_JOBS GATE_MEMINFO GATE_MEMPAUSE GATE_MEMPAUSE_HOLD GATE_PROFILE GATE_PROFILES GATE_RAM_MB GATE_REAP_BOUND GATE_RUN_ID GATE_RUN_KEEP GATE_SELFTESTS GATE_TURNSTILE GATE_TURNSTILE_DIR GATE_TURNSTILE_HELD GATE_TURNSTILE_HOLDER GATE_TURNSTILE_SLOTS GATE_TURNSTILE_TICK GATE_TURNSTILE_TTL GATE_WALL GOV_RUNLOG"
read_hook_const() { sed -n 's/^'"$1"'="\(.*\)"$/\1/p' "$SRC/.githooks/pre-push"; }
check_knob_classes() { # <runner file> -> one line per unclassified, doubly classified or stale name; empty when clean
  local knobs cleared scrubbed k n
  knobs=" $(grep -oE '\$\{?(GATE|GOV)_[A-Z0-9_]+' "$1" | sed -E 's/^\$\{?//' | sort -u | tr '\n' ' ')"
  cleared=$(read_hook_const ENV_DROPPED_KNOBS); scrubbed=$(read_hook_const BAR_SCRUBBED_KNOBS)
  for k in $knobs; do
    n=0
    for s in "$cleared" "$scrubbed" "$BAR_INERT_KNOBS"; do case " $s " in *" $k "*) n=$((n + 1)) ;; esac; done
    [ "$n" = 1 ] || echo "unclassified-or-twice $k ($n)"
  done
  for k in $scrubbed $BAR_INERT_KNOBS; do case "$knobs " in *" $k "*) ;; *) echo "stale $k" ;; esac; done
}
h49_n=$(grep -oE '\$\{?(GATE|GOV)_[A-Z0-9_]+' "$SRC/$RUN_GATES_DIR/run-gates.sh" | sed -E 's/^\$\{?//' | sort -u | grep -c .)
_cls=$(check_knob_classes "$SRC/$RUN_GATES_DIR/run-gates.sh")
if [ -z "$_cls" ] && [ "$h49_n" -ge 10 ] && grep -qE '\$\{?GATE_LEGS' "$SRC/$RUN_GATES_DIR/run-gates.sh"; then
  ok "H49 class — every one of the runner's $h49_n GATE_/GOV_ knobs is classified exactly once"
else
  bad "H49 class — the runner's knobs ($h49_n) are not each classified exactly once: $(printf '%s' "$_cls" | tr '\n' ';')"
fi
{ cat "$SRC/$RUN_GATES_DIR/run-gates.sh"; printf ': "${GATE_PLANTED:-}"\n'; } > "$tmp/h49-runner-planted.sh"
case "$(check_knob_classes "$tmp/h49-runner-planted.sh")" in
  *"unclassified-or-twice GATE_PLANTED"*) ok "H49 class — a runner knob nobody classified reds by name" ;;
  *) bad "H49 class — an unclassified GATE_PLANTED in a runner copy went unreported" ;;
esac
sed 's/GATE_LEGS/GATE_XLEGS/g' "$SRC/$RUN_GATES_DIR/run-gates.sh" > "$tmp/h49-runner-nolegs.sh"
case "$(check_knob_classes "$tmp/h49-runner-nolegs.sh")" in
  *"stale GATE_LEGS"*) ok "H49 class — a cleared name the runner no longer reads reds as stale" ;;
  *) bad "H49 class — a stale GATE_LEGS member went unreported" ;;
esac

# ============================================================================================
# TOOL-aRepatriatedFork-8 — THE CONTRACTS adopter ic's OWN HOOK CARRIED. A fresh fixture whose ONLY
# remote is named `mirror`, not `origin`, as on adopter ic's node `d`, with its HEAD set and NO GOV_DEFAULT_BRANCH, so
# every arm below also proves S1: the pre-S1 hook read `origin/HEAD` and refused each of these
# pushes with "can't determine the default branch" before any of them reached what it grades.
fx8="$tmp/fx8"
mkdir -p "$fx8"
git init -q --template= --bare "$fx8/mirror.git"
git init -q --template= "$fx8/work"
cd "$fx8/work" || exit 2
git config core.hooksPath "$tmp/hooks"
git commit -q --allow-empty -m init; git branch -M main
git remote add mirror "$fx8/mirror.git"
git push -q --no-verify mirror main
git -C "$fx8/mirror.git" symbolic-ref HEAD refs/heads/main
git remote set-head mirror main >/dev/null 2>&1
read_token() { cut -f1 "$(git rev-parse --git-dir)/pre-push-refusal" 2>/dev/null; }
read_tip() { git -C "$fx8/mirror.git" rev-parse -q --verify "refs/heads/${1:-main}" 2>/dev/null; }

# AC3 — a raw push is refused by the lander-marker rule, NOT the default-branch lookup, and leaves
#       the machine token the lander reads.
git commit -q --allow-empty -m r8
msg=$( ( unset GOV_DEFAULT_BRANCH; git push -q mirror main 2>&1 ) )
case "$msg|$(read_token)" in
  *"refusing a raw push"*"|raw-push") ok "AC3 a raw push to a remote named mirror is refused as raw-push, with its token" ;;
  *) bad "AC3 expected the raw-push refusal and token, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
touch "$(git rev-parse --git-dir)/push-main-active"

# AC2 — the same remote, a RED bar: refused AT THE BAR, and the token says the bar ran.
before=$(read_tip)
msg=$( ( unset GOV_DEFAULT_BRANCH; GOV_GATE_CMD="bash $red" git push -q mirror main 2>&1 ) )
case "$msg|$(read_token)" in
  *"gate RED"*"|gate-red") [ "$(read_tip)" = "$before" ] && ok "AC2 a remote named mirror reaches the bar, which refuses as gate-red" \
                            || bad "AC2 the remote moved over a red bar" ;;
  *) bad "AC2 expected the bar to run and refuse, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac

# AC9 — the bar is handed the pushed range from git's own ref line, never from the environment.
pb="$tmp/pushbase.sh"; printf '#!/usr/bin/env bash\necho "PUSH_BASE=[$GATE_PUSH_BASE]"\nexit 0\n' > "$pb"
before=$(read_tip)
msg=$( ( unset GOV_DEFAULT_BRANCH; GATE_PUSH_BASE=inherited GOV_GATE_CMD="bash $pb" git push -q mirror main 2>&1 ) )
case "$msg" in
  *"PUSH_BASE=[$before]"*) ok "AC9 GATE_PUSH_BASE is the remote's pre-push sha, and an inherited value is overwritten" ;;
  *) bad "AC9 expected PUSH_BASE=[$before], got: ${msg:-<nothing>}" ;;
esac

# AC8 — a bar that COMMITS while it runs and exits green: the green describes a tree git is no
#       longer pushing, so the hook refuses as head-moved and the remote stays put.
mv8="$tmp/moves-head.sh"; printf '#!/usr/bin/env bash\ngit commit -q --allow-empty -m moved-by-the-bar\nexit 0\n' > "$mv8"
git commit -q --allow-empty -m c8m
before=$(read_tip)
msg=$( ( unset GOV_DEFAULT_BRANCH; GOV_GATE_CMD="bash $mv8" git push -q mirror main 2>&1 ) )
case "$msg|$(read_token)" in
  *"HEAD moved"*"|head-moved") [ "$(read_tip)" = "$before" ] && ok "AC8 a HEAD moved by the bar is refused as head-moved" \
                               || bad "AC8 the remote moved although HEAD moved under the bar" ;;
  *) bad "AC8 expected the head-moved refusal, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac

# AC6 — an untracked superproject file is dirt: the bar would certify a file the push does not carry.
echo 'x = 1' > brand_new_module.py
msg=$( ( unset GOV_DEFAULT_BRANCH; GOV_GATE_CMD="bash $green" git push -q mirror main 2>&1 ) )
case "$msg|$(read_token)" in
  *"working tree is dirty"*"brand_new_module.py"*"|dirty-tree") ok "AC6 an untracked file refuses the push as dirty-tree, naming it" ;;
  *) bad "AC6 expected the dirty-tree refusal, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
rm -f brand_new_module.py
# ITS CONTROL, which is also AC3's other half: the clean tree lands, and leaves no token behind.
if ( unset GOV_DEFAULT_BRANCH; GOV_GATE_CMD="bash $green" git push -q mirror main >/dev/null 2>&1 ) \
   && [ -z "$(read_token)" ]; then
  ok "AC6 control — the same push from a clean tree lands, and no stale token survives it"
else
  bad "AC6 control — a clean push did not land, or left token '$(read_token)'"
fi

# AC10 — THE BRANCH BAR (S5). Declared in gate-env.sh it gates a feature push; naming an untracked
#        script it is refused as bar-refused; undeclared the push is ungated. The escape is unset in
#        each arm, since it would let an untracked bar through. gate-env.sh is COMMITTED in each arm,
#        since the hook refuses to source an untracked one (closing review round 1 H1).
git checkout -q -b feat8
printf '#!/usr/bin/env bash\necho "BRANCH BAR RED"\nexit 1\n' > branch-red.sh
git add branch-red.sh; git commit -q -m "a tracked branch bar"
mkdir -p .githooks
printf 'GOV_BRANCH_GATE_CMD="bash branch-red.sh"\n' > .githooks/gate-env.sh
git add .githooks/gate-env.sh; git commit -q -m "declare the branch bar"
msg=$( ( unset GOV_DEFAULT_BRANCH GOV_GATE_CMD_TEST; git push -q mirror feat8 2>&1 ) )
case "$msg|$(read_token)|$(read_tip feat8)" in
  *"BRANCH BAR RED"*"|gate-red|") ok "AC10 a declared, tracked, red branch bar refuses a feature push" ;;
  *) bad "AC10 expected the branch bar to run and refuse, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
printf 'GOV_BRANCH_GATE_CMD="bash %s"\n' "$red" > .githooks/gate-env.sh
git add .githooks/gate-env.sh; git commit -q -m "declare an untracked branch bar"
# TOOL-aBriskPreflight-6 S3: a runner where the kit-root ladder finds it, so the refusal names it and
# not the placeholder. The hook resolves the runner only for a push that reads it, and a declared
# branch bar is one; a resolution keyed to the default branch alone prints the placeholder here.
mkdir -p "$RUN_GATES"; printf '#!/usr/bin/env bash\nexit 0\n' > "$RUN_GATES/run-gates.sh"
msg=$( ( unset GOV_DEFAULT_BRANCH GOV_GATE_CMD_TEST; git push -q mirror feat8 2>&1 ) )
case "$msg|$(read_token)" in
  *"does not track"*"|bar-refused") ok "AC10 an untracked branch bar is refused as bar-refused" ;;
  *) bad "AC10 expected an untracked branch bar to be refused, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
case "$msg" in
  *"Sanctioned use: GOV_BRANCH_GATE_CMD='bash $RUN_GATES/run-gates.sh'"*) ok "AC10 the branch bar's refusal names the runner the ladder found" ;;
  *) bad "AC10 expected the refusal to name $RUN_GATES/run-gates.sh, so a feature push with a declared branch bar resolved no runner: ${msg:-<push SUCCEEDED>}" ;;
esac
rm -rf "$RUN_GATES"
# H1 — the policy file itself, UNTRACKED: refused before it is sourced, whatever it declares.
git rm -q .githooks/gate-env.sh; git commit -q -m "undeclare the branch bar"
mkdir -p .githooks   # `git rm` took the emptied directory with it
printf 'GOV_BRANCH_GATE_CMD="bash branch-red.sh"\n' > .githooks/gate-env.sh
msg=$( ( unset GOV_DEFAULT_BRANCH GOV_GATE_CMD_TEST; git push -q mirror feat8 2>&1 ) )
case "$msg|$(read_token)|$(read_tip feat8)" in
  *"gate-env.sh is sourced into this hook"*"|bar-refused|") ok "H1 an untracked gate-env.sh is refused as bar-refused, unsourced" ;;
  *) bad "H1 expected an untracked gate-env.sh to be refused, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
rm -f .githooks/gate-env.sh
if ( unset GOV_DEFAULT_BRANCH GOV_GATE_CMD_TEST; git push -q mirror feat8 >/dev/null 2>&1 ) && [ -n "$(read_tip feat8)" ]; then
  ok "AC10 control — with no branch bar declared, the feature push is ungated"
else
  bad "AC10 control — an undeclared branch bar still gated a feature push"
fi
cd "$pfx_home" || exit 2

# ---- TOOL-aNamedLanding-1 AC5: THE BRANCH `.governance/landing-branch` NAMES IS THE ONE GATED --------
# The remote's HEAD is main, whose file names `land`, and a raw push of `land` is refused as raw-push. Red
# with the remote's HEAD read by itself: the push is another branch's, and lands. A file naming a branch
# this clone does not hold refuses the push before any ref is classified.
nl="$tmp/nl"
git init -q --template= --bare -b main "$nl/mirror.git"; git init -q --template= -b main "$nl/work"
cd "$nl/work" || exit 2
git config core.hooksPath "$tmp/hooks"
mkdir .governance; printf 'land\r\n' > .governance/landing-branch
git add -A; git commit -q -m "the declaration"; git branch land
git remote add mirror "$nl/mirror.git"; git push -q --no-verify mirror main land; git remote set-head mirror main >/dev/null 2>&1
nl_was=$(git -C "$nl/mirror.git" rev-parse refs/heads/land)
git checkout -q land; git commit -q --allow-empty -m work
msg=$( ( unset GOV_DEFAULT_BRANCH; git push -q mirror land 2>&1 ) )
case "$msg|$(read_token)|$(git -C "$nl/mirror.git" rev-parse refs/heads/land)" in
  *"refusing a raw push"*"|raw-push|$nl_was") ok "NL1 AC5 a raw push of the declared landing branch is refused as raw-push" ;;
  *) bad "NL1 AC5 a raw push of the declared landing branch was not refused as raw-push: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
git update-ref -d refs/remotes/mirror/land
msg=$( ( unset GOV_DEFAULT_BRANCH; git push -q mirror land:refs/heads/other 2>&1 ) )
case "$msg|$(read_token)" in
  *".governance/landing-branch at refs/remotes/mirror/main names land"*"|default-branch") ok "NL1 a declaration this clone cannot follow refuses the push as default-branch" ;;
  *) bad "NL1 a declaration this clone cannot follow did not refuse as default-branch: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
cd "$pfx_home" || exit 2

# ---- TOOL-aNamedLanding-3: A PUSH THAT CHANGES THE DECLARATION ON THE REMOTE'S DEFAULT BRANCH IS REFUSED
# The remote's HEAD is main, and `land` is the branch builds land on, so a push of main meets no bar. Each row
# sets main on the remote and its tracking ref, pushes, and reads the token, never the refusal alone: a push
# refused as raw-push looks refused too. Red with the guard cut, where the rows that refuse land. Git runs a
# hook with its own directories first on PATH, so this fixture's hook puts the shim first and then runs the
# copy; the shim logs every argv, and LD_DEAD makes its ls-remote fail.
ld="$tmp/ld"; ld_f=.governance/landing-branch
git init -q --template= --bare -b main "$ld/remote.git"; git init -q --template= -b main "$ld/work"
mkdir "$ld/bin" "$ld/hooks"
printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$*" >> "%s/calls"\ncase "${LD_DEAD:-} $*" in dead*ls-remote*) exit 128 ;; esac\nexec "%s" "$@"\n' "$ld" "$(command -v git)" > "$ld/bin/git"
printf '#!/usr/bin/env bash\nPATH="%s/bin:$PATH" exec bash "%s/hooks/pre-push" "$@"\n' "$ld" "$tmp" > "$ld/hooks/pre-push"
chmod +x "$ld/bin/git" "$ld/hooks/pre-push"
cd "$ld/work" || exit 2
git config core.hooksPath "$ld/hooks"; git remote add origin "$ld/remote.git"
git commit -q --allow-empty -m "no declaration"; ld_none=$(git rev-parse HEAD); git branch land
mkdir .governance; echo land > "$ld_f"; git add -A; git commit -q -m "names land"; ld_land=$(git rev-parse HEAD)
git commit -q --allow-empty -m "leaves it alone"; ld_same=$(git rev-parse HEAD)
echo other > "$ld_f"; git commit -q -am "names other"; ld_other=$(git rev-parse HEAD)
git rm -q "$ld_f"; git commit -q -m "removes it"; ld_gone=$(git rev-parse HEAD)
git push -q --no-verify origin main land
ld_far=$(git -C "$ld/remote.git" commit-tree -m "a tip the clone lacks" "$ld_land^{tree}")   # with the file, as the tracking ref says
ld_bare=$(git -C "$ld/remote.git" commit-tree -m "another" "$ld_none^{tree}")
run_ld_push() { # <main on the remote> <its tracking ref, or -> <git push argument…> -> LD_OUT LD_RC LD_TOK LD_MAIN LD_ASKS
  git -C "$ld/remote.git" update-ref refs/heads/main "$1"
  git update-ref -d refs/remotes/origin/main; [ "$2" = - ] || git update-ref refs/remotes/origin/main "$2"
  rm -f .git/pre-push-refusal; : > "$ld/calls"
  LD_OUT=$(env -u GOV_DEFAULT_BRANCH git push origin "${@:3}" 2>&1); LD_RC=$?
  LD_TOK=$(read_token); LD_MAIN=$(git -C "$ld/remote.git" rev-parse --verify --quiet refs/heads/main)
  LD_ASKS=$(grep -c 'ls-remote' "$ld/calls")
}
check_ld_refused() { # <label> <main on the remote> <text the output holds> -> one arm over the last push
  case "$LD_RC|$LD_TOK|$LD_MAIN|$LD_ASKS|$LD_OUT" in
    [1-9]*"|landing-declaration|$2|1|"*"$3"*"--no-verify"*) ok "NL3 $1 is refused as landing-declaration, main unmoved" ;;
    *) bad "NL3 $1: expected landing-declaration, main at ${2:0:8} and '$3', got rc $LD_RC token '$LD_TOK' main ${LD_MAIN:0:8} asks $LD_ASKS: $LD_OUT" ;;
  esac
}
check_ld_lands() { # <label> <main on the remote> <asks> -> one arm over the last push
  case "$LD_RC|$LD_TOK|$LD_MAIN|$LD_ASKS|$LD_OUT" in
    "0||$2|$3|"*"$ld_f"*) bad "NL3 $1 landed with a line of the guard: $LD_OUT" ;;
    "0||$2|$3|"*) ok "NL3 $1 lands, with $3 question(s) to the remote" ;;
    *) bad "NL3 $1: expected main at ${2:0:8} and $3 question(s), got rc $LD_RC token '$LD_TOK' main ${LD_MAIN:0:8} asks $LD_ASKS: $LD_OUT" ;;
  esac
}
git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/land   # the clone's pointer names the landing branch
run_ld_push "$ld_none" "$ld_none" "$ld_land:refs/heads/main"; check_ld_refused "AC1 a push that adds the file" "$ld_none" "adds $ld_f on refs/heads/main"
case "$(tail -1 .git/runlog/pushes.log 2>/dev/null)" in
  *"decision=refuse-landing-declaration"*) ok "NL3 AC1 the END line holds the decision" ;;
  *) bad "NL3 AC1 the END line holds no refuse-landing-declaration: $(tail -1 .git/runlog/pushes.log 2>&1)" ;;
esac
run_ld_push "$ld_land" "$ld_land" "$ld_other:refs/heads/main"; check_ld_refused "AC1 a push that changes it" "$ld_land" "changes $ld_f on refs/heads/main"
run_ld_push "$ld_land" "$ld_land" "$ld_gone:refs/heads/main"; check_ld_refused "AC1 a push that removes it" "$ld_land" "removes $ld_f on refs/heads/main"
run_ld_push "$ld_land" "$ld_land" ":refs/heads/main"; check_ld_refused "AC1 a push that deletes the branch" "$ld_land" "removes $ld_f on refs/heads/main"
# AC3 — the file left alone asks nothing; a build branch that gains it, as the first landing does, asks once.
run_ld_push "$ld_land" "$ld_land" "$ld_same:refs/heads/main"; check_ld_lands "AC3 a push that leaves the file alone" "$ld_same" 0
git -C "$ld/remote.git" update-ref refs/heads/build "$ld_none"
run_ld_push "$ld_land" "$ld_land" "$ld_same:refs/heads/build"; check_ld_lands "AC3 a build branch that gains the file" "$ld_land" 1
[ "$(git -C "$ld/remote.git" rev-parse refs/heads/build)" = "$ld_same" ] || bad "NL3 AC3 the build branch did not move"
# AC4 — an unanswered question refuses: a detached HEAD on the remote, then an ls-remote that fails.
git -C "$ld/remote.git" update-ref --no-deref HEAD "$ld_land"
run_ld_push "$ld_land" "$ld_land" "$ld_other:refs/heads/main"; check_ld_refused "AC4 a change with the remote's HEAD detached" "$ld_land" "origin did not say which branch is its default"
git -C "$ld/remote.git" symbolic-ref HEAD refs/heads/main
export LD_DEAD=dead; run_ld_push "$ld_land" "$ld_land" "$ld_other:refs/heads/main"; unset LD_DEAD
check_ld_refused "AC4 a change with an ls-remote that fails" "$ld_land" "its default (git ls-remote exited 128)"
# AC5, AC9 — over a tip this clone lacks, the tracking ref stands in for it, and no file on any side asks nothing.
run_ld_push "$ld_far" "$ld_land" --force "$ld_gone:refs/heads/main"; check_ld_refused "AC5 a forced push over an unknown tip, the tracking ref holding the file" "$ld_far" "Fetch first"
run_ld_push "$ld_far" - --force "$ld_land:refs/heads/main"; check_ld_refused "AC5 the same with no tracking ref, the pushed commit holding the file" "$ld_far" "Fetch first"
run_ld_push "$ld_bare" "$ld_none" --force "$ld_gone:refs/heads/main"; check_ld_lands "AC9 a forced push over an unknown tip with no file" "$ld_gone" 0
run_ld_push "$ld_bare" - --force "$ld_gone:refs/heads/main"; check_ld_lands "AC9 the same with no tracking ref" "$ld_gone" 0
# TWO BRANCHES IN ONE PUSH, each with its own verdict. Git hands the hook its refs in name order, so build comes before main
# and zbuild after it, and both are on the remote already, since the guard skips a branch that is not. Red with every
# branch read at the first one's rows, or with the guard ending after the first. Then a source typed with a space in it,
# which the hook is handed as typed: red with the line split from the left.
git -C "$ld/remote.git" update-ref refs/heads/build "$ld_land"; git -C "$ld/remote.git" update-ref refs/heads/zbuild "$ld_none"
run_ld_push "$ld_land" "$ld_land" "$ld_same:refs/heads/build" "$ld_other:refs/heads/main"; check_ld_refused "AC1 a change pushed after a build branch that leaves the file alone" "$ld_land" "changes $ld_f on refs/heads/main"
run_ld_push "$ld_land" "$ld_land" "$ld_same:refs/heads/zbuild" "$ld_gone:refs/heads/main"; check_ld_refused "AC1 a removal pushed before a build branch that gains the file" "$ld_land" "removes $ld_f on refs/heads/main"
run_ld_push "$ld_land" "$ld_land" "HEAD^{/names other}:refs/heads/main"; check_ld_refused "AC1 a change from a source holding a space" "$ld_land" "changes $ld_f on refs/heads/main"
# AC2 — the clone's pointer on main itself: the ladder follows main's file to land, and the guard still asks the remote.
git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
run_ld_push "$ld_land" "$ld_land" "$ld_other:refs/heads/main"; check_ld_refused "AC2 a change with the clone's pointer on main" "$ld_land" "changes $ld_f on refs/heads/main"
run_ld_push "$ld_land" "$ld_land" "$ld_gone:refs/heads/main"; check_ld_refused "AC2 a removal with the clone's pointer on main" "$ld_land" "removes $ld_f on refs/heads/main"
# AC6 — --decide runs no guard: a tip that adds the file is decided, and the remote's HEAD is not asked for.
git update-ref refs/remotes/origin/main "$ld_none"; git checkout -q --detach "$ld_land"; : > "$ld/calls"
LD_OUT=$(env -u GOV_DEFAULT_BRANCH GOV_GATE_CMD=true GOV_GATE_CMD_TEST=1 bash "$ld/hooks/pre-push" --decide "$ld_land" "$ld_none" origin 2>/dev/null); LD_RC=$?
case "$LD_RC|$(grep -c . <<< "$LD_OUT")|$(grep -c 'ls-remote.* HEAD$' "$ld/calls")|$(grep -c . "$ld/calls")" in
  "0|1|0|0") bad "NL3 AC6 the shim logged no call of the hook, so no question was looked for" ;;
  "0|1|0|"*) ok "NL3 AC6 --decide answers with one line and asks for no HEAD" ;;
  *) bad "NL3 AC6 expected one decision line and no question, got rc $LD_RC: $LD_OUT | $(grep ls-remote "$ld/calls")" ;;
esac
cd "$pfx_home" || exit 2

# ---- TOOL-aMendedFleet-3: A MERGE THAT LOSES A DEFINITION, refused on the default branch -----------
# A fixture whose sideB adds `fb` and whose main merges sideB resolving the conflict to main's side,
# which is merge `01c22e155`'s shape. The lexicon kit is copied to the fixture's root under the name
# its directory has here, committed with a `.lexicon.conf` arming shell, so the hook finds it from
# the pushing tree. Observed RED against the base hook: the token was `raw-push` and nothing named
# the loss. AC7 is the control: the same merge carrying a valid `superseded:` line passes this block
# and reaches the later raw-push refusal.
if _ml_lex=$(resolve_kit_dir "$_rkd_py" lexicon lexicon.py "$SRC/$KIT_REL" 2>/dev/null); then
  _ml_home=${_ml_lex##*/}
  git init -q --template= --bare "$tmp/ml.git"
  git init -q --template= "$tmp/ml"
  cd "$tmp/ml" || exit 2
  git config core.hooksPath "$tmp/hooks"
  cp -r "$SRC/$_ml_lex" "$_ml_home"; rm -rf "$_ml_home/__pycache__"
  printf 'LANGS="sh:shell-tokens:parser"\n' > .lexicon.conf
  printf '__pycache__/\n' > .gitignore
  printf 'fa() { :; }\n' > a.sh
  git add -A; git commit -q -m base; git branch -M main
  git remote add origin "$tmp/ml.git"; git push -q --no-verify origin main
  git -C "$tmp/ml.git" symbolic-ref HEAD refs/heads/main
  git checkout -q -b sideB
  printf 'fa() { echo B; }\nfb() { :; }\n' > a.sh; git commit -q -am "side B"
  git checkout -q main
  printf 'fa() { echo A; }\n' > a.sh; git commit -q -am "side A"
  git merge -q --no-ff --no-commit sideB >/dev/null 2>&1
  printf 'fa() { echo A; }\n' > a.sh; git add a.sh; git commit -q -m "merge sideB, taking side A"
  before=$(git -C "$tmp/ml.git" rev-parse main)
  msg=$(git push origin main 2>&1)
  case "$msg|$(read_token)" in
    *"a.sh: fb"*"|merge-loss") [ "$(git -C "$tmp/ml.git" rev-parse main)" = "$before" ] \
        && ok "AMF3 AC6 a raw push of a merge losing fb is refused as merge-loss, naming it, remote unmoved" \
        || bad "AMF3 AC6 the remote moved over a merge-loss refusal" ;;
    *) bad "AMF3 AC6 expected the merge-loss refusal, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
  esac
  git commit -q --amend -m "merge sideB, taking side A

superseded: fb -> fa"
  msg=$(git push origin main 2>&1)
  case "$(read_token)" in
    merge-loss|"") bad "AMF3 AC7 a superseded merge should pass the merge-loss block, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
    *) ok "AMF3 AC7 a merge carrying a valid superseded: line reaches the later '$(read_token)' refusal" ;;
  esac
  cd "$pfx_home" || exit 2
else
  # PLAY-dOrderedCharter-17 S10: the lexicon kit is a declared slot, so its absence is a said skip
  echo "  skip — slot point.flow.leg-pack · not-installed: the merge-loss arms AMF3 AC6 and AC7 skip, the lexicon kit not resolving beside this hook's kit root"
fi
# ---- TOOL-dDeclaredLoop-2 S6 and S14 (AC19): THE POLICY PUSH ARM AND THE FLOOR'S FIRST MEMBER ------
# A fixture whose root holds a stand-in loop kit, committed so check_reviewed_file vets both files:
# `guard.py` names its call and exits as PG_EXIT says, `floor.py` prints FL_VAL. The push arm grades
# only a range the remote already holds a base of, so the base is pushed first with --no-verify. A
# guard exiting 1 refuses as policy-unrecorded; over the declared STUB bar exiting 1, a floor printing
# `off` lets the push through with its floor line, and `on` refuses as gate-red.
# Red with the push arm's call, or the floor read, taken out of the hook.
git init -q --template= --bare "$tmp/pg.git"
git init -q --template= "$tmp/pg"
cd "$tmp/pg" || exit 2
git config core.hooksPath "$tmp/hooks"
lk=loop   # the stand-in loop kit's folder, named once
mkdir -p "$lk"
printf 'import os, sys\nprint("LOOP PUSH ARM RAN", *sys.argv[1:])\nsys.exit(int(os.environ.get("PG_EXIT", "0")))\n' > "$lk/guard.py"
printf 'import os\nprint(os.environ.get("FL_VAL", "on"))\n' > "$lk/floor.py"
git add -A; git commit -q -m base; git branch -M main
git remote add origin "$tmp/pg.git"; git push -q --no-verify origin main
git -C "$tmp/pg.git" symbolic-ref HEAD refs/heads/main
touch "$(git rev-parse --git-dir)/push-main-active"
pg_gd=$(git rev-parse --git-dir)
git commit -q --allow-empty -m "a change to push"
msg=$(PG_EXIT=1 GOV_GATE_CMD="bash $green" git push origin main 2>&1)
case "$msg|$(read_token)" in
  *"LOOP PUSH ARM RAN --push-range"*"|policy-unrecorded") ok "TDL2 AC19 a loop guard exiting 1 refuses the push as policy-unrecorded" ;;
  *) bad "TDL2 AC19 expected the policy-unrecorded refusal, got: ${msg:-<push SUCCEEDED>} | token '$(read_token)'" ;;
esac
msg=$(FL_VAL=off GOV_GATE_CMD="bash $red" git push origin main 2>&1); r=$?
case "$r|$msg" in
  0"|"*"floor: verdict-before-move off"*)
    ok "TDL2 AC19 floor.py printing off lets a STUB red push through, naming the floor" ;;
  *) bad "TDL2 AC19 expected the red bar read as advisory under the floor off, got rc=$r: $msg" ;;
esac
git commit -q --allow-empty -m "another change to push"
msg=$(FL_VAL=on GOV_GATE_CMD="bash $red" git push origin main 2>&1); r=$?
case "$r|$(read_token)" in
  0"|"*) bad "TDL2 AC19 floor.py printing on must keep a red bar refusing, and the push went through: $msg" ;;
  *"|gate-red") ok "TDL2 AC19 floor.py printing on keeps the red bar refusing as gate-red" ;;
  *) bad "TDL2 AC19 expected the gate-red refusal under the floor on, got rc=$r token '$(read_token)': $msg" ;;
esac
cd "$pfx_home" || exit 2
# ---- TOOL-dThriftyLanding-3: A DOC-ONLY PUSH, CLASSIFIED AGAINST THE DOC CLASS AT R ---------------
# A scratch repo whose gate-env file at R declares `GATE_DOC_PATHS`, a stub bar that records the docs
# base it was handed, and a record stamped at R so the decision is scoped unless a predicate forces.
# Each arm grades the DECISION LINE and what reached the bar, against the declaration at R.
docs_env="$tmp/docs-env.txt"
docstub="$tmp/docstub.sh"
printf '#!/usr/bin/env bash\nprintf "docs=%%s\\n" "${GATE_DOCS_BASE:-}" > "$DOCS_ENV"\nexit 0\n' > "$docstub"
build_docs_fixture() { # tag · gate-env body (printf %b) · [verdict.blocks at R, through a policy kit copy] -> a pushed main at R carrying that body
  build_pushed_fixture "$tmp/docs-$1" work build_docs_tree "${@:2}" || return
  cd "$tmp/docs-$1/work"
}
build_docs_tree() { # fixture dir · work dir · gate-env body · [verdict.blocks] -> build_docs_fixture's tree, pushed; the push's status
  local d=$1
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$2"
  cd "$2" || return 1
  git config core.hooksPath "$d/hooks"
  mkdir -p .githooks "$KIT_REL" notes src
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  if [ -n "${4:-}" ]; then
    git config core.autocrlf false
    write_policy_kit "$KIT_REL/$PK"
    write_ir_policy "$4"
  fi
  printf '%b' "$3" > .githooks/gate-env.sh
  printf 'GOV_KITROOT=%s\n' "$KIT_REL" >> .githooks/gate-env.sh
  printf 'a\n' > notes/a.md; printf 'b\n' > notes/b.md; printf 'x\n' > src/x.sh
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
}
set_docs_stamp() { # a full green naming the remote tip, which the arms then push past
  printf 'sha\t%s\nfingerprint\t\nmanifest_blob\t\nrun_id\ttest\n' \
    "$(git ls-remote origin refs/heads/main | cut -f1)" > "$(git rev-parse --git-dir)/gate-full-green"
}
run_docs_push() { # [env…] -> the push's merged output, then the docs base the bar received
  rm -f "$docs_env"
  local o; o=$( env GATE_SELFTESTS= DOCS_ENV="$docs_env" GOV_GATE_CMD="bash $docstub" "$@" git push origin main 2>&1 )
  printf '%s\n%s\n' "$o" "$(cat "$docs_env" 2>/dev/null || echo 'docs=<bar did not run>')"
}
read_docs_tip() { git ls-remote origin refs/heads/main | cut -f1; }

FX_TEMPLATE=1 build_docs_fixture ac1 'GATE_DOC_PATHS="notes/"\n' || bad "DOCS AC1 could not build its fixture"
_r=$(read_docs_tip); set_docs_stamp
printf 'a2\n' > notes/a.md; git commit -qam "doc edit"
_o=$(run_docs_push)
case "$_o" in
  *"scoped gate on main push"*"docs-only: 1 path(s) in GATE_DOC_PATHS at ${_r:0:8}"*"docs=$_r"*) ok "DOCS AC1 a doc-only push is named docs-only and the bar receives R as its docs base" ;;
  *) bad "DOCS AC1 expected a docs-only scoped decision and docs=$_r, got: $_o" ;;
esac
_r=$(read_docs_tip); set_docs_stamp
printf 'a3\n' > notes/a.md; printf 'x2\n' > src/x.sh; git commit -qam "mixed"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS AC2 a push changing src/x.sh was classified doc-only: $_o" ;;
  *"scoped gate on main push"*"docs=") ok "DOCS AC2 a mixed push is not doc-only and receives no docs base" ;;
  *) bad "DOCS AC2 expected a plain scoped decision with no docs base, got: $_o" ;;
esac
_r=$(read_docs_tip); set_docs_stamp
printf 'y\n' > src/y.sh; git add src/y.sh; git commit -qm "add code"
git rm -q src/y.sh; printf 'a4\n' > notes/a.md; git commit -qam "remove it again"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS AC3 a code file added and removed inside the range read as doc-only: $_o" ;;
  *"gate on main push"*) ok "DOCS AC3 a code touch inside the range keeps the push out of the doc class" ;;
  *) bad "DOCS AC3 no decision line: $_o" ;;
esac
# TOOL-dThriftyLanding-9: the same code touch on a SIDE branch merged with --no-ff. Git's default
# history simplification drops a side branch that nets to nothing, so the linear arm above cannot see it.
_r=$(read_docs_tip); set_docs_stamp
git checkout -q -b side9; printf 'z\n' > src/z.sh; git add src/z.sh; git commit -qm "side code"
git rm -q src/z.sh; printf 'b9\n' > notes/b.md; git commit -qam "side: remove it, edit a doc"
git checkout -q main; printf 'a9\n' > notes/a.md; git commit -qam "main doc"
git merge -q --no-ff -m "land side9" side9 >/dev/null 2>&1
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS U9 a code touch on a merged side branch read as doc-only: $_o" ;;
  *"gate on main push"*) ok "DOCS U9 a code touch on a merged side branch keeps the push out of the doc class" ;;
  *) bad "DOCS U9 no decision line: $_o" ;;
esac
# AC4: a doc-only MERGE whose second parent the record does not cover. Predicate 5 forces it at base.
_r=$(read_docs_tip); set_docs_stamp
git checkout -q -b side; printf 'b2\n' > notes/b.md; git commit -qam "side doc"
git checkout -q main; printf 'a5\n' > notes/a.md; git commit -qam "main doc"
git merge -q --no-ff -m "land side" side >/dev/null 2>&1
_o=$(run_docs_push)
case "$_o" in
  *"scoped gate on main push"*"docs-only"*) ok "DOCS AC4 a doc-only merge is not forced FULL by its second parent" ;;
  *) bad "DOCS AC4 expected a docs-only scoped decision over the merge, got: $_o" ;;
esac
# AC7: the lag bound still forces a doc-only push.
_r=$(read_docs_tip); set_docs_stamp
_lag=$(grep -m1 -oE 'GATE_FULL_MAX_LAG=[0-9]+' "$SRC/.githooks/pre-push" | grep -oE '[0-9]+')
for _i in $(seq 0 "${_lag:-10}"); do printf '%s\n' "$_i" > notes/a.md; git commit -qam "lag $_i"; done
_o=$(run_docs_push)
case "$_o" in
  *"FULL gate on main push"*"doc-only, but"*"first-parent landings behind"*) ok "DOCS AC7 the lag bound still forces FULL on a doc-only push, and says so" ;;
  *) bad "DOCS AC7 expected FULL with doc-only, but and the lag reason, got: $_o" ;;
esac
# AC8: an exported GATE_DOCS_BASE never reaches the bar of a push that is not doc-only.
_r=$(read_docs_tip); set_docs_stamp
printf 'x3\n' > src/x.sh; git commit -qam "code"
_o=$(run_docs_push GATE_DOCS_BASE="$_r")
case "$_o" in
  *"not honoured from the environment"*"GATE_DOCS_BASE"*"docs=") ok "DOCS AC8 an exported docs base is cleared and named, and the bar receives none" ;;
  *) bad "DOCS AC8 expected the knob cleared and named with no docs base at the bar, got: $_o" ;;
esac
# AC5: a class declared only in the pushed tree is not read.
build_docs_fixture ac5 '' || bad "DOCS AC5 could not build its fixture"
set_docs_stamp
printf 'GATE_DOC_PATHS="notes/ .githooks/"\nGOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
printf 'a2\n' > notes/a.md; git commit -qam "the branch declares its own doc class"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS AC5 a doc class declared only in the pushed tree was honoured: $_o" ;;
  *"scoped gate on main push"*) ok "DOCS AC5 the doc class is read at R, never from the pushed tree" ;;
  *) bad "DOCS AC5 expected a plain scoped decision, got: $_o" ;;
esac
# AC6: a glob element invalidates the whole declaration, aloud.
build_docs_fixture ac6 'GATE_DOC_PATHS="notes/*"\n' || bad "DOCS AC6 could not build its fixture"
set_docs_stamp
printf 'a2\n' > notes/a.md; git commit -qam "doc edit"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS AC6 a glob element was honoured: $_o" ;;
  *"not a plain repo path"*"gate on main push"*) ok "DOCS AC6 a glob element voids the doc class and the hook says so" ;;
  *) bad "DOCS AC6 expected the invalid-element notice, got: $_o" ;;
esac
# TOOL-dThriftyLanding-12, closing review M5: `.` excludes the whole tree, so it voids the class too.
build_docs_fixture dot 'GATE_DOC_PATHS="."\n' || bad "DOCS M5 could not build its fixture"
set_docs_stamp
printf 'x2\n' > src/x.sh; git commit -qam "code"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS M5 a code push under GATE_DOC_PATHS=. was classified doc-only: $_o" ;;
  *"not a plain repo path"*"gate on main push"*) ok "DOCS M5 a '.' element voids the doc class and the hook says so" ;;
  *) bad "DOCS M5 expected the invalid-element notice, got: $_o" ;;
esac
# TOOL-dThriftyLanding-12, closing review M2, re-pointed by TOOL-dWitnessedBar-3 §8 F8: under
# verdict.blocks every-red at R a doc push is not scoped as doc-only, because the docs base may sit
# above an unproven record; the hook names the value.
build_docs_fixture park 'GATE_DOC_PATHS="notes/"\n' every-red || bad "DOCS M2 could not build its fixture"
set_docs_stamp
printf 'a2\n' > notes/a.md; git commit -qam "doc edit"
_o=$(run_docs_push)
case "$_o" in
  *"docs-only"*) bad "DOCS M2 a doc push under every-red was scoped as doc-only: $_o" ;;
  *"verdict.blocks at "*" reads every-red, so it is not scoped as doc-only"*"gate on main push"*) ok "DOCS M2 under every-red a doc push keeps today's decision, and the hook names the value" ;;
  *) bad "DOCS M2 expected the every-red notice, got: $_o" ;;
esac
# TOOL-dThriftyLanding-12, closing review L3: the inherited-green branch exports the docs base too.
FX_TEMPLATE=1 build_docs_fixture inh 'GATE_DOC_PATHS="notes/"\n' || bad "DOCS L3a could not build its fixture"
_r=$(read_docs_tip)
rm -f "$(git rev-parse --git-dir)/gate-full-green"
write_ir_stamp "$_r" "$_r" "" own-only   # no policy kit here, so the value at R is the default own-only
printf 'a2\n' > notes/a.md; git commit -qam "doc edit"
_o=$(run_docs_push)
case "$_o" in
  *"scoped gate on main push"*"docs-only"*"inherited green"*"docs=$_r") ok "DOCS L3a an inherited-green doc push is docs-only and hands the bar R" ;;
  *) bad "DOCS L3a expected an inherited-green docs-only decision and docs=$_r, got: $_o" ;;
esac
# ...and a LINKED worktree adopts the primary's own stamp, the common dir's gate-full-green.
FX_TEMPLATE=1 build_docs_fixture wt 'GATE_DOC_PATHS="notes/"\n' || bad "DOCS L3b could not build its fixture"
_r=$(read_docs_tip); set_docs_stamp
_wt="$tmp/docs-wt-linked"
git worktree add -q "$_wt" -b wtb >/dev/null 2>&1
(
  cd "$_wt" || exit 1
  touch "$(git rev-parse --git-dir)/push-main-active"
  rm -f "$(git rev-parse --git-dir)/gate-full-green"
  printf 'a3\n' > notes/a.md; git commit -qam "doc edit from a linked worktree"
  rm -f "$docs_env"
  env GATE_SELFTESTS= DOCS_ENV="$docs_env" GOV_GATE_CMD="bash $docstub" git push origin HEAD:main 2>&1
) > "$tmp/docs-wt.out"
case "$(<"$tmp/docs-wt.out")" in
  *"scoped gate on main push"*"from the common dir's gate-full-green "*) ok "DOCS L3b a linked worktree adopts the primary's stamp and names it" ;;
  *) bad "DOCS L3b expected the common dir's own stamp adopted, got: $(<"$tmp/docs-wt.out")" ;;
esac
cd "$pfx_home" || exit 2

# ---- TOOL-aSignalledHook-1: A SIGNAL REFUSES THE PUSH ----------------------------------------------
# On Git for Windows a hook that DIES by a signal reads to git as success, and 69e0ff0f landed that way
# with its bar queued. The hook now traps every catchable signal and refuses through an ordinary exit.
# A TRACKED stub runner at the runner's own path, so the push takes the default bar exactly as a
# lander's does. It records its own pid and its parent's — the hook's bash, which spawned it — then
# sleeps like a bar queued in the turnstile, or exits with the status SG_MODE names.
# WHAT THIS DOES NOT CHECK: a KILL, which no process can trap. push-main.test.sh grades the lander's
# half of that, the push git calls successful with no allow record.
build_sg_fixture() { # tag · gate-env body (printf %b) -> a pushed main carrying the stub runner; cwd moves into it
  local d="$tmp/sg-$1"
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  # A HOOK THAT IS NOT THERE LANDS EVERY PUSH, which reads exactly like the fail-open this block
  # grades. Measured while building it: a mangled copy path left the hooks dir empty and every arm
  # "landed". So the arm refuses to grade a fixture whose hook is missing.
  [ -s "$d/hooks/pre-push" ] || { bad "SG fixture $1 has no hook at $d/hooks/pre-push, so nothing below is graded"; return 1; }
  git init -q --bare "$d/remote.git"; git init -q "$d/work"
  cd "$d/work" || return 1
  git config user.email t@example.com; git config user.name t
  git config core.hooksPath "$d/hooks"
  mkdir -p "$KIT_REL/$RUN_GATES" .githooks
  printf "GOV_KITROOT=%s\n$2" "$KIT_REL" > .githooks/gate-env.sh
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  cat > "$KIT_REL/$RUN_GATES/run-gates.sh" <<'SGSTUB'
#!/usr/bin/env bash
[ -n "${SG_READY:-}" ] && { echo "$$ $PPID" > "$SG_READY.tmp" && mv "$SG_READY.tmp" "$SG_READY"; }
case "${SG_MODE:-sleep}" in
  sleep) exec sleep 30 ;;
  *) exit "$SG_MODE" ;;
esac
SGSTUB
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
}
read_sg_tip() { git ls-remote origin refs/heads/main | cut -f1; }
read_sg_token() { cut -f1 "$(git rev-parse --git-dir)/pre-push-refusal" 2>/dev/null; }
# run_sg_signal <signal> -> SG_RC SG_SECS SG_BAR, after sending it to the hook once the stub bar runs.
# SG_SECS runs from the signal to the push's end, never from the push's start: the hook vets for a
# minute before any bar on a loaded host, and that is not the delay AC2 is about.
run_sg_signal() {
  local ready="$tmp/sg-ready" i pids hp bp t0
  rm -f "$ready" "$tmp/sg.rc"
  git commit -q --allow-empty -m "sg $1"
  ( env -u GOV_GATE_CMD -u GOV_GATE_CMD_TEST GATE_SELFTESTS= SG_READY="$ready" git push origin main \
      >"$tmp/sg.out" 2>&1; echo $? > "$tmp/sg.rc" ) &
  i=0; while [ ! -s "$ready" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
  pids=$(cat "$ready" 2>/dev/null); bp=${pids%% *}; hp=${pids#* }
  t0=$SECONDS
  [ -n "$hp" ] && kill -"$1" "$hp" 2>/dev/null
  i=0; while [ ! -s "$tmp/sg.rc" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
  SG_RC=$(cat "$tmp/sg.rc" 2>/dev/null); SG_SECS=$((SECONDS - t0))
  i=0; while kill -0 "${bp:-0}" 2>/dev/null && [ "$i" -lt 50 ]; do sleep 0.1; i=$((i + 1)); done
  SG_BAR=stopped; kill -0 "${bp:-0}" 2>/dev/null && { SG_BAR=running; kill "$bp" 2>/dev/null; }
  [ -n "$pids" ] || SG_BAR=never-started
  wait 2>/dev/null
}
build_sg_fixture sig '' || bad "SG could not build its fixture"
for _sig in TERM HUP; do
  _before=$(read_sg_tip)
  run_sg_signal "$_sig"
  case "${SG_RC:-none}|$(read_sg_tip)|$(read_sg_token)|$SG_BAR" in
    "0|"*) bad "SG AC1 $_sig to the hook mid-bar LANDED the push (git exit 0) — the fail-open: $(cat "$tmp/sg.out")" ;;
    "none|"*) bad "SG AC1 $_sig to the hook: the push never finished, so nothing was graded" ;;
    *"|$_before|signalled|stopped") ok "SG AC1 $_sig to the hook mid-bar refuses (rc $SG_RC), leaves the remote unmoved, writes 'signalled' and stops the bar" ;;
    *) bad "SG AC1 $_sig: expected a refusal with the remote at ${_before:0:8}, token signalled and the bar stopped, got rc $SG_RC tip $(read_sg_tip | cut -c1-8) token '$(read_sg_token)' bar $SG_BAR: $(cat "$tmp/sg.out")" ;;
  esac
  # AC2: the stub's 30 s sleep began before the signal, so a hook that waited for it took longer.
  [ "$SG_SECS" -lt 25 ] && ok "SG AC2 $_sig was handled at once, not after the bar (${SG_SECS}s)" \
    || bad "SG AC2 $_sig was handled only after the bar returned (${SG_SECS}s against a 30 s stub)"
done
# AC6: A SIGNAL BEFORE THE BAR. The fixture's gate-env.sh, which the hook SOURCES, signals the shell
# sourcing it, so the TERM lands in the hook itself before any bar was started.
# Its own seeding push is refused the same way, so the build's status is not graded here.
build_sg_fixture early 'kill -TERM $$\n'
git commit -q --allow-empty -m "sg early"; _before=$(read_sg_tip)
_o=$( env -u GOV_GATE_CMD -u GOV_GATE_CMD_TEST GATE_SELFTESTS= git push origin main 2>&1 ); _r=$?
case "$_r|$(read_sg_tip)|$(read_sg_token)" in
  "0|"*) bad "SG AC6 TERM before the bar LANDED the push: $_o" ;;
  *"|$_before|signalled") ok "SG AC6 TERM before the bar refuses as 'signalled' (rc $_r)" ;;
  *) bad "SG AC6 expected a 'signalled' refusal, got rc $_r token '$(read_sg_token)': $_o" ;;
esac
# AC7: 254 IS WHAT bash EXITS WITH once its fork retries are spent (measured, bash 5.3), which is how
# a bar starved of processes in the turnstile queue ends. It must refuse like any other red.
cd "$tmp/sg-sig/work" || exit 2
git commit -q --allow-empty -m "sg 254"; _before=$(read_sg_tip)
_o=$( env -u GOV_GATE_CMD -u GOV_GATE_CMD_TEST GATE_SELFTESTS= SG_MODE=254 git push origin main 2>&1 ); _r=$?
case "$_r|$(read_sg_tip)|$(read_sg_token)" in
  "0|"*) bad "SG AC7 a bar exiting 254 LANDED the push: $_o" ;;
  *"|$_before|gate-red") ok "SG AC7 a bar exiting 254 (spent fork retries) refuses as gate-red" ;;
  *) bad "SG AC7 expected a gate-red refusal, got rc $_r token '$(read_sg_token)': $_o" ;;
esac
cd "$pfx_home" || exit 2

# ============================================================================================
# THE RUNNER'S VERDICT PER TREE, READ BY THE HOOK — TOOL-aFrugalTurnstile-2, TOOL-dWitnessedBar-4 S3.
# A tracked stand-in runner at the kit path writes its run record and appends one line to a marker
# OUTSIDE the repo, so "the bar ran" is a line count and never an inference from output. It writes no
# per-tree verdict: each arm plants the one it grades, in the runner's grammar, with `write_bg_verdict`.
# The hook is driven directly with git's stdin line, and the remote moves by --no-verify pushes, so
# each arm names exactly the R and tip it grades. The declared STUB escape is lifted per push.
build_bg_fixture() { # tag [gate-env lines] -> a work clone at main=R, pushed; cwd moves in; sets BG_D bg_gd BG_MARK
  BG_D="$tmp/bg-$1"; build_pushed_fixture "$BG_D" w build_bg_tree "${@:2}" || return 1
  cd "$BG_D/w" || return 1
  bg_gd=$(git rev-parse --git-dir); BG_MARK="$BG_D/mark"; : > "$BG_MARK"
}
build_bg_tree() { # fixture dir · work dir · [gate-env lines] -> build_bg_fixture's tree, committed and pushed
  local d=$1
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --bare "$d/remote.git"; git init -q "$2"; cd "$2" || return 1
  git config user.email t@example.com; git config user.name t; git config core.autocrlf false
  git config core.hooksPath "$d/hooks"
  mkdir -p "$KIT_REL/$RUN_GATES" .githooks notes src
  cp "$SRC/$RUN_GATES_DIR/gate-fingerprint.sh" "$KIT_REL/$RUN_GATES/"
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  cat > "$KIT_REL/$RUN_GATES/run-gates.sh" <<'BGSTUB'
#!/usr/bin/env bash
echo "BAR base=${GATE_BASE:-} full=${GATE_FULL:-}"
w=$PPID; { read -r w </proc/$PPID/winpid; } 2>/dev/null
echo "OWNERS ${PROCMON_OWNERS-unset} hook=$w"
printf 'run\n' >> "$BG_MARK"
d="$(git rev-parse --git-dir)/gate-run/$GATE_RUN_ID"; mkdir -p "$d"
case "${BG_MODE:-green}" in
  green) printf 'verdict\tGREEN\n' > "$d/verdict"; exit 0 ;;
  red) printf 'verdict\tRED\ntree_moved\tno\nfailed\t1\n' > "$d/verdict"; exit 1 ;;
  inh) printf 'verdict\tRED\ntree_moved\tno\nfailed\t1\n' > "$d/verdict"
       printf 'leg x\tINHERITED\t-\t-\t%s\t-\t-\t-\tpass\tstub\n' "$GATE_ATTRIBUTE" > "$d/attribution"; exit 1 ;;
esac
BGSTUB
  # A WRAPPER BAR, adopter ic's gov-bar shape (TOOL-aFrugalTurnstile-2 AC17): a tracked script that hands the runner a derived manifest.
  printf '#!/usr/bin/env bash\nexport GATE_LEGS="$(git rev-parse --git-dir)/wrap-legs.json"\nexec bash %s "$@"\n' \
    "$KIT_REL/$RUN_GATES/run-gates.sh" > wrap-bar.sh
  printf '#!/usr/bin/env bash\nexec bash %s "$@"\n' "$KIT_REL/$RUN_GATES/run-gates.sh" > other-bar.sh
  printf 'GOV_KITROOT=%s\nGATE_DOC_PATHS="notes/"\n%b' "$KIT_REL" "${3:-}" > .githooks/gate-env.sh
  printf 'a\n' > notes/a.md; printf 'x\n' > src/x.sh; printf '* text eol=lf\n' > .gitattributes
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"; git push -q --no-verify origin main >/dev/null 2>&1
  return 0
}
read_bg_marks() { wc -l < "$BG_MARK" | tr -d ' '; }
run_bg_push() { # [env…] -> BG_OUT BG_RC for a push of HEAD to main over the remote's main
  local l r; l=$(git rev-parse HEAD); r=$(git ls-remote origin refs/heads/main | cut -f1)
  touch "$bg_gd/push-main-active"
  BG_OUT=$(env -u GOV_GATE_CMD_TEST -u GOV_GATE_CMD -u GATE_RUN_ID GATE_SELFTESTS= BG_MARK="$BG_MARK" "$@" \
    bash "$BG_D/hooks/pre-push" origin "$BG_D/remote.git" <<<"refs/heads/main $l refs/heads/main ${r:-0000000000000000000000000000000000000000}" 2>&1)
  BG_RC=$?
}
set_bg_remote() { git push -q --no-verify origin HEAD:main >/dev/null 2>&1; }
write_bg_verdict() { # sha · kind · base -> the runner's per-tree verdict of sha's tree, planted GREEN in the
  # common dir with a reproducible fingerprint and the manifest blob; BG_VF its path, BG_VN its name
  local t d; t=$(git rev-parse "$1^{tree}"); d="$(git rev-parse --git-common-dir)/gate-verdict"; mkdir -p "$d"
  BG_VN="gate-verdict/$t"; [ "$2" = scoped ] && BG_VN="$BG_VN.scoped"; BG_VF="${d%/gate-verdict}/$BG_VN"
  printf 'tree\t%s\nsha\t%s\nverdict\tGREEN\nkind\t%s\nbase\t%s\nmanifest\t%s\nmanifest_blob\t%s\nfingerprint\t%s\nselftests\t\nreused\t0\nreused_cache\t0\nrun_id\tplanted\nselection\tnone\nstamped\tx\nby\trunner\n' \
    "$t" "$1" "$2" "$3" "$KIT_REL/gate-legs.json" "$(git rev-parse "$1:$KIT_REL/gate-legs.json")" \
    "$(bash "$KIT_REL/$RUN_GATES/gate-fingerprint.sh" "$1")" > "$BG_VF"
}
write_bg_selection() { # row, its `held` cut and TAB-separated -> BG_VF's selection keys hold that one row,
  # hashed as the runner hashes its canonical text (TOOL-dWitnessedBar-41 S1), its TABs kept as the runner
  # keeps them (TOOL-dWitnessedBar-56 S1)
  set_bg_key "$BG_VF" selection "$(printf 'held\t%s\n' "$1" | git hash-object --stdin)"
  printf 'selection.1\t%s\n' "$1" >> "$BG_VF"
}
read_bg_key() { awk -F'\t' -v k="$2" '$1==k{print $2}' "$1" 2>/dev/null; }
remove_bg_key() { awk -F'\t' -v k="$2" '$1!=k' "$1" > "$1.x" && mv "$1.x" "$1"; }
set_bg_key() { awk -F'\t' -v k="$2" -v v="$3" 'BEGIN{OFS="\t"} $1==k{$2=v} {print}' "$1" > "$1.x" && mv "$1.x" "$1"; }
write_bg_stamp() { # sha -> a runner gate-full-green with a reproducible fingerprint and the manifest blob
  printf 'sha\t%s\nfingerprint\t%s\nmanifest_blob\t%s\nmanifest\t%s\nselftests\t\nrun_id\ttest\n' "$1" \
    "$(bash "$KIT_REL/$RUN_GATES/gate-fingerprint.sh" "$1")" "$(git rev-parse "$1:$KIT_REL/gate-legs.json")" \
    "$KIT_REL/gate-legs.json" > "$bg_gd/gate-full-green"
}
BG_RUNNER="bash $KIT_REL/$RUN_GATES/run-gates.sh"; BG_WRAP="bash wrap-bar.sh"

# TOOL-cFencedWalk-2 AC2 — AN UNSET GOV_GATE_CMD RUNS THE DECLARED GATE_CMD, in a fixture whose runner
# resolves. The declared bar is tracked and RED, so a push that ran the runner would not print its text;
# a declaration naming an untracked script is refused, since the default is vetted as a set value is.
FX_TEMPLATE=1 build_bg_fixture fw2 || bad "BG could not build its fixture"
printf '#!/usr/bin/env bash\necho "DECLARED RED BAR RAN"; exit 1\n' > red-bar.sh; printf 'GATE_CMD="bash red-bar.sh"\n' > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "a tracked red bar" >/dev/null 2>&1
run_bg_push
case "$BG_RC|$BG_OUT" in
  0\|*) bad "cFencedWalk-2 AC2 a push with GOV_GATE_CMD unset landed over a declared RED bar: $BG_OUT" ;;
  *"pre-push: bar — GOV_GATE_CMD is unset, so the bar is the GATE_CMD .unattended.conf declares at"*"DECLARED RED BAR RAN"*) ok "cFencedWalk-2 AC2 an unset GOV_GATE_CMD runs the declared bar, and says so" ;;
  *) bad "cFencedWalk-2 AC2 expected the declared RED bar to run and be named, got rc $BG_RC: $BG_OUT" ;;
esac
printf 'GATE_CMD="bash %s"\n' "$green" > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "declare an untracked bar" >/dev/null 2>&1
run_bg_push
case "$BG_RC|$BG_OUT" in
  0\|*) bad "cFencedWalk-2 AC2 a declared untracked bar landed: $BG_OUT" ;;
  *"does not track"*) ok "cFencedWalk-2 AC2 a declared untracked bar is refused as a default too" ;;
  *) bad "cFencedWalk-2 AC2 a declared untracked bar must be refused naming it, got: $BG_OUT" ;;
esac
# TOOL-cFencedWalk-7 AC1 — THE DECLARATION IS PARSED, NEVER SOURCED. A commit that is NOT checked out
# declares its bar on a line that would touch a sentinel if evaluated; pushed with GOV_GATE_CMD unset,
# it is refused and the sentinel never appears. The hook at 512c937f evals that line first and only
# then refuses the push. An unquoted declaration is refused as a shape the parser does not apply.
_fw7_s="$BG_D/fw7-sentinel"; rm -f "$_fw7_s"
git checkout -q -b fw7-side
printf 'GATE_CMD="bash red-bar.sh"; touch "%s"\n' "$_fw7_s" > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "a conf that runs shell when sourced" >/dev/null 2>&1
_fw7_c=$(git rev-parse HEAD); git checkout -q main
_fw7_r=$(git ls-remote origin refs/heads/main | cut -f1); touch "$bg_gd/push-main-active"
BG_OUT=$(env -u GOV_GATE_CMD_TEST -u GOV_GATE_CMD -u GATE_RUN_ID GATE_SELFTESTS= BG_MARK="$BG_MARK" \
  bash "$BG_D/hooks/pre-push" origin "$BG_D/remote.git" <<<"refs/heads/fw7-side $_fw7_c refs/heads/main $_fw7_r" 2>&1); BG_RC=$?
case "$BG_RC|$([ -e "$_fw7_s" ] && echo touched)|$BG_OUT" in
  0\|*) bad "cFencedWalk-7 AC1 a push of a commit that is not checked out landed: $BG_OUT" ;;
  *"|touched|"*) bad "cFencedWalk-7 AC1 the hook RAN the pushed commit's .unattended.conf: the sentinel exists" ;;
  *"is in a shape this reader does not apply"*) ok "cFencedWalk-7 AC1 a sourcing-only conf line is refused by shape and never run" ;;
  *) bad "cFencedWalk-7 AC1 expected a shape refusal and no sentinel, got rc $BG_RC: $BG_OUT" ;;
esac
printf 'GATE_CMD=bash red-bar.sh\n' > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "an unquoted declaration" >/dev/null 2>&1
run_bg_push
case "$BG_RC|$BG_OUT" in
  0\|*) bad "cFencedWalk-7 AC1 an unquoted declaration landed: $BG_OUT" ;;
  *"is in a shape this reader does not apply: GATE_CMD=bash red-bar.sh"*) ok "cFencedWalk-7 AC1 an unquoted GATE_CMD is refused by shape" ;;
  *) bad "cFencedWalk-7 AC1 an unquoted GATE_CMD must be refused naming its line, got rc $BG_RC: $BG_OUT" ;;
esac
# TOOL-cFencedWalk-7 AC2 — ONE PARSER, AND IT READS WHAT SOURCING READS. The marked regions of the hook
# and post-merge.sh are byte-identical, and over a corpus every admitted line gives the value a sourcing
# subshell gives; only admitted lines are sourced, so no refused payload runs here.
_fw7_h=$(sed -n '/^# >>> read_declared_gate_cmd/,/^# <<< read_declared_gate_cmd/p' "$SRC/.githooks/pre-push")
_fw7_p=$(sed -n '/^# >>> read_declared_gate_cmd/,/^# <<< read_declared_gate_cmd/p' "$SRC/$RUN_GATES_DIR/post-merge.sh")
if [ -n "$_fw7_h" ] && [ "$_fw7_h" = "$_fw7_p" ]; then ok "cFencedWalk-7 AC2 the hook and post-merge carry one parser, byte-identical"
else bad "cFencedWalk-7 AC2 the parser regions of the hook and post-merge.sh differ, or one is missing"; fi
_fw7_bad=""
while IFS='|' read -r _w _l; do
  [ -n "$_w" ] || continue
  if ( eval "$_fw7_h"; read_declared_gate_cmd "$_l" ) >/dev/null 2>&1; then _g=admit; else _g=refuse; fi
  [ "$_g" = "$_w" ] || { _fw7_bad="$_fw7_bad [$_l wanted $_w]"; continue; }
  [ "$_g" = admit ] || continue
  _pv=$( eval "$_fw7_h"; read_declared_gate_cmd "$_l"; printf '%s' "$DG_CMD" )
  _sv=$( unset GATE_CMD; eval "$_l" >/dev/null 2>&1 </dev/null; printf '%s' "${GATE_CMD-}" )
  [ "$_pv" = "$_sv" ] || _fw7_bad="$_fw7_bad [$_l parser '$_pv' source '$_sv']"
done <<'FW7CORPUS'
admit|GATE_CMD="bash scripts/run-gates.sh"
admit|GATE_CMD="bash scripts/unattended-bar.sh"   # the bar
admit|GATE_CMD='bash x.sh'
admit|GATE_CMD=
admit|GATE_CMD=scripts/gate.sh
admit|# GATE_CMD=bash evil.sh
admit|LANDER="bash scripts/land.sh"
refuse|GATE_CMD=bash scripts/bar.sh
refuse|GATE_CMD= "bash bar.sh"
refuse|GATE_CMD="bash $(echo x) x.sh"
refuse|GATE_CMD="bash ${X:-x.sh}"
refuse|export GATE_CMD="bash x.sh"
refuse|  GATE_CMD="bash x.sh"
refuse|. ./gate.conf
refuse|source gate.conf
refuse|GATE_CMD="bash x.sh"; echo x
refuse|printf -v GATE_CMD %s x.sh
refuse|_k=GATE_ eval "${_k}CMD=x.sh"
refuse|builtin source gate.conf
refuse|OTHER=a GATE_CMD=x.sh
admit|OTHER='a b' # GATE_CMD=x.sh
admit|GATE_CMD="bash x.sh #not a comment"
FW7CORPUS
[ -z "$_fw7_bad" ] && ok "cFencedWalk-7 AC2 over the corpus the parser admits only what sourcing reads identically" \
  || bad "cFencedWalk-7 AC2 the parser and sourcing disagree:$_fw7_bad"
# TOOL-cFencedWalk-10 AC1 — WHOLE CONFS, since a line-by-line corpus cannot see a split that spans lines.
# In each the parser of a4fa0146 read one bar and sourcing another. AC2 — and the two
# real confs, this repository's and the shipped example, are admitted with their declaration.
_fw10_bad=""; _fw10_n=0
for _l in $'if false; then\nGATE_CMD="bash a.sh"\nfi' $': <<\'X\'\nGATE_CMD=a.sh\nX' $'echo \\\nGATE_CMD=a.sh' \
          $'GATE_CMD="bash a.sh"\nif [ -n "${FW10_CI:-}" ]; then\nGATE_CMD="bash b.sh"\nfi' \
          $'GATE_CMD="bash a.sh"\neval "GATE""_CMD=b.sh"' $'X="\nGATE_CMD=a.sh\n"'; do
  _fw10_n=$((_fw10_n + 1))
  ( eval "$_fw7_h"; read_declared_gate_cmd "$_l" ) >/dev/null 2>&1 && _fw10_bad="$_fw10_bad [conf $_fw10_n admitted]"
done
for _l in .unattended.conf "$(git -C "$SRC" ls-files '*.unattended.conf.example' | head -1)"; do
  [ -f "$SRC/$_l" ] || continue
  _pv=$( eval "$_fw7_h"; read_declared_gate_cmd "$(<"$SRC/$_l")" || printf 'refused: %s' "$DG_WHY"; printf '%s' "$DG_CMD" )
  _sv=$(sed -n 's/^GATE_CMD="\(.*\)"$/\1/p' "$SRC/$_l")
  [ -n "$_sv" ] && [ "$_pv" = "$_sv" ] || _fw10_bad="$_fw10_bad [$_l parser '$_pv' declared '$_sv']"
done
[ -z "$_fw10_bad" ] && ok "cFencedWalk-10 AC1/AC2 $_fw10_n confs whose lines move GATE_CMD out of sight refuse, and the real ones are read" \
  || bad "cFencedWalk-10 AC1/AC2 whole confs:$_fw10_bad"
# TOOL-cFencedWalk-10 AC3 — A CONF THAT DECLARES THE KIT'S OWN RUNNER, this repository's shape and the
# shipped example's, leaves the runner the DEFAULT bar: it runs, and the hook names no declared bar.
printf 'GATE_CMD="%s"\n' "$BG_RUNNER" > .unattended.conf
git add -A >/dev/null 2>&1; git commit -qm "declare the runner itself" >/dev/null 2>&1
: > "$BG_MARK"; run_bg_push
case "$BG_RC|$(read_bg_marks)|$BG_OUT" in
  *"so the bar is the GATE_CMD"*) bad "cFencedWalk-10 AC3 a conf naming the runner was read as another bar: $BG_OUT" ;;
  "0|1|"*) ok "cFencedWalk-10 AC3 a conf naming the runner leaves it the default bar" ;;
  *) bad "cFencedWalk-10 AC3 expected the runner to run once and land, got rc $BG_RC, $(read_bg_marks) run(s): $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC1 (TOOL-dWitnessedBar-4 AC6) — a green push leaves no record of the hook's own: the runner writes
# the verdict per tree, and the stand-in runner here writes none, so the git dir holds no gate-bar-green
# and no gate-verdict after it. Red against a hook that still writes its own per-tree green.
FX_TEMPLATE=1 build_bg_fixture ac1 || bad "BG could not build its fixture"
# TOOL-dQuietDisk-12 AC2 — a templated fixture is its own: its hooks path and its origin name this call's
# BG_D, and that remote's main is HEAD. Silent when it holds, so the suite's ok lines stay those of the
# base. Red against a build_pushed_fixture with no config writes, whose copy names the template's stage.
# Both sides go through `read_native_dir`, since a hosted runner's temp root is a short 8.3 name that git
# config keeps and `pwd -W` expands; each value must be non-empty, so two unread sides never agree.
_fx_h=$(git config core.hooksPath); _fx_u=$(git config remote.origin.url); _fx_m=$(git ls-remote origin refs/heads/main | cut -f1)
_fx_hd=$(read_native_dir "$_fx_h"); _fx_ud=$(read_native_dir "$_fx_u")
[ -n "$_fx_hd" ] && [ "$_fx_hd" = "$(read_native_dir "$BG_D/hooks")" ] \
  && [ -n "$_fx_ud" ] && [ "$_fx_ud" = "$(read_native_dir "$BG_D/remote.git")" ] \
  && [ -n "$_fx_m" ] && [ "$_fx_m" = "$(git rev-parse HEAD)" ] \
  || bad "FX a templated bg fixture must name its own hooks and remote, whose main is HEAD: hooks=$_fx_h url=$_fx_u main=$_fx_m"
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
run_bg_push
case "$BG_RC|$(ls -d "$bg_gd"/gate-bar-green* "$bg_gd"/gate-verdict 2>/dev/null)" in
  "0|") ok "BG AC1 a green push writes no record of the hook's own" ;;
  *) bad "BG AC1 a green push left a hook-written record, rc $BG_RC: $(ls "$bg_gd" | grep -e gate-bar-green -e gate-verdict)" ;;
esac
# AC2, AC11 — the --no-ff merge of X carries X's tree, so the runner's full GREEN verdict of that tree,
# planted, covers it and no bar runs, the line naming the record's path.
write_bg_verdict "$_x" full ""
set_bg_remote; git checkout -q main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1
_m0=$(read_bg_marks); run_bg_push
case "$BG_RC|$(read_bg_marks)|$BG_OUT" in
  "0|$_m0|"*"pre-push: covered on main push"*"gate-verdict/$(git rev-parse 'X^{tree}') sha ${_x:0:8}"*"by runner"*"no bar runs"*) ok "BG AC2 the merge of X is covered by the runner's verdict of X's tree, naming its path, and no bar runs" ;;
  *) bad "BG AC2 expected a covered push with the marker at $_m0, got rc $BG_RC marker $(read_bg_marks): $BG_OUT" ;;
esac
case "$(awk -F'\t' '{print NF"|"$1"|"$2}' "$bg_gd/pre-push-bar" 2>/dev/null)|$(tail -1 "$bg_gd/runlog/pushes.log" 2>/dev/null)" in
  "3|default|$KIT_REL/$RUN_GATES/run-gates.sh|"*"ev=end"*"exit=clean"*"decision=covered"*) ok "BG AC11 a covered push writes pre-push-bar's three fields and an END with decision=covered exit=clean" ;;
  *) bad "BG AC11 pre-push-bar or the END line is wrong: $(cat "$bg_gd/pre-push-bar" 2>/dev/null) / $(tail -1 "$bg_gd/runlog/pushes.log" 2>/dev/null)" ;;
esac
# SG covered (TOOL-aSignalledHook-1, closing review round 1): a covered push is an ALLOWED one, so it
# leaves the allow record push-main requires, naming the pushed commit. Without it the lander read
# every covered landing as UNGATED.
[ "$(cut -f1 "$bg_gd/pre-push-allow" 2>/dev/null)" = "$(git rev-parse HEAD)" ] \
  && ok "SG covered — a covered push writes pre-push-allow naming the pushed commit" \
  || bad "SG covered — expected pre-push-allow naming $(git rev-parse --short HEAD), got: $(cat "$bg_gd/pre-push-allow" 2>/dev/null || echo '<absent>')"
# AC3 — one more byte is a tree no verdict names, so nothing covers it and the bar runs.
set_bg_remote; echo 3 >> src/x.sh; git commit -qam byte
_m0=$(read_bg_marks); run_bg_push
case "$(read_bg_marks)|$BG_OUT" in
  *"covered on main push"*) bad "BG AC3 one more byte was covered: $BG_OUT" ;;
  "$((_m0 + 1))|"*) ok "BG AC3 one more byte is a tree no verdict names, and the bar runs" ;;
  *) bad "BG AC3 expected the bar to run, got marker $(read_bg_marks) from $_m0: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# TOOL-aTetheredBrood-5 AC2 — THE HOOK IS AN OWNER OF THE BAR IT STARTS, and of nothing else. A conf and a
# stub `tether.py`, which logs its call and prints the inherited chain with one element more, sit in the
# tree: the bar reads `push-main:4:5;pre-push:<the hook's own pid>:7`. A push of another branch, a
# `--decide` and a covered push add no call. Red with the call taken out, or moved above the
# adopted-verdict exit, which then registers with no bar. WHAT THIS DOES NOT CHECK: the real kit's record.
FX_TEMPLATE=1 build_bg_fixture own || bad "BG could not build its fixture"
lo_kit="$KIT_REL/process-monitor"; mkdir -p "$lo_kit"; : > .process-monitor.conf; LO_LOG="$BG_D/lo-log"; : > "$LO_LOG"; export LO_LOG
printf '%s\n' 'import os' \
  'import sys' \
  'argv = sys.argv[1:]' \
  'with open(os.environ["LO_LOG"], "a", encoding="utf-8") as fh:' \
  '    fh.write(" ".join(argv) + "\n")' \
  'had = os.environ.get("PROCMON_OWNERS", "")' \
  'print((had + ";" if had else "") + "%s:%s:7" % (argv[argv.index("--launcher") + 1], argv[argv.index("--pid") + 1]))' > "$lo_kit/tether.py"
git add -A; git commit -q -m "a kit and a conf"; set_bg_remote; _r=$(git rev-parse HEAD)
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
env -u GOV_GATE_CMD bash "$BG_D/hooks/pre-push" origin "$BG_D/remote.git" <<<"refs/heads/X $_x refs/heads/X 0000000000000000000000000000000000000000" >/dev/null 2>&1
env -u GOV_GATE_CMD bash "$BG_D/hooks/pre-push" --decide "$_x" "$_r" </dev/null >/dev/null 2>&1
_n0=$(grep -c . "$LO_LOG"); run_bg_push PROCMON_OWNERS=push-main:4:5
_own_re='OWNERS push-main:4:5;pre-push:([0-9]+):7 hook=([0-9]+)'
[[ $BG_OUT =~ $_own_re ]] && [ "$BG_RC|$_n0|$(grep -c . "$LO_LOG")|${BASH_REMATCH[1]}" = "0|0|1|${BASH_REMATCH[2]}" ] \
  && ok "TOOL-aTetheredBrood-5 AC2 the bar inherits the outer chain and this hook's own pid, and a branch push and a --decide register nothing" \
  || bad "TOOL-aTetheredBrood-5 AC2 expected one call and the hook's own element, got rc $BG_RC, $_n0 call(s) before, '$(<"$LO_LOG")': $BG_OUT"
write_bg_verdict "$_x" full ""; set_bg_remote; git checkout -q main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1
_m0=$(read_bg_marks); run_bg_push
case "$BG_RC|$(read_bg_marks)|$(grep -c . "$LO_LOG")|$BG_OUT" in
  "0|$_m0|1|"*"covered on main push"*) ok "TOOL-aTetheredBrood-5 AC2 a covered push, which starts no bar, registers nothing" ;;
  *) bad "TOOL-aTetheredBrood-5 AC2 a covered push: rc $BG_RC, marker $(read_bg_marks) from $_m0, $(grep -c . "$LO_LOG") call(s): $BG_OUT" ;;
esac
unset LO_LOG
cd "$pfx_home" || exit 2

# AC6, AC7, AC8 and TOOL-dWitnessedBar-4 AC4, AC5 — the pushed tree's per-tree verdict, planted RED,
# from another manifest, with a non-zero reused_cache, with the self-tests held, or naming no tree,
# covers nothing: the bar runs and the `not covered` line names why. The unaltered GREEN is the
# control, adopted with no bar run and its path printed. Red against a hook that ignores the record
# (the control) or adopts any of the five.
# TOOL-dWitnessedBar-40 AC4 — a GREEN per-tree verdict carrying neither `reused` nor `reused_cache`
# cannot say whether its run reused a leg, and one with `reused 1` and no `reused_cache` cannot say
# which kind: both run the bar, the first naming the missing pair. The control plants both at 0 and is
# adopted. Red against a hook whose per-tree readers lack the keyless check.
# TOOL-dWitnessedBar-41 AC3 — a verdict whose `selection.1` was edited after the run no longer hashes to
# its `selection`, and one whose `selection` key was deleted cannot say whether its bar held legs: both
# run the bar, naming why. Red against a hook that skips `check_tree_selection`.
FX_TEMPLATE=1 build_bg_fixture ac6 || bad "BG could not build its fixture"
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
git checkout -q main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1
for _c in verdict manifest reused_cache keyless reused selftests tree seledit selkeyless control; do
  write_bg_verdict "$_x" full ""; _e=()
  case $_c in
    verdict) set_bg_key "$BG_VF" verdict RED; _want="it reads verdict 'RED', not GREEN" ;;
    manifest) set_bg_key "$BG_VF" manifest elsewhere/other-legs.json; _want="earned on the leg manifest elsewhere/other-legs.json" ;;
    reused_cache) printf 'reused\t1\nreused_cache\t1\n' >> "$BG_VF"; _want="reused 1 leg(s) from the cache" ;;
    keyless) remove_bg_key "$BG_VF" reused; remove_bg_key "$BG_VF" reused_cache; _want="carries neither reused nor reused_cache" ;;
    reused) remove_bg_key "$BG_VF" reused_cache; set_bg_key "$BG_VF" reused 1; _want="says its run reused 1 leg(s), and" ;;
    selftests) _e=(GATE_SELFTESTS=1); _want="self-tests HELD" ;;
    tree) set_bg_key "$BG_VF" tree ""; _want="could not be read" ;;
    seledit) write_bg_selection $'x\tquarantine\tTOOL-xFix-7'; awk -F'\t' '$1=="selection.1"{$0="selection.1\tx\tquarantine\tTOOL-xFix-8"} {print}' "$BG_VF" > "$BG_VF.x" && mv "$BG_VF.x" "$BG_VF"
             _want="selection rows do not hash to" ;;
    selkeyless) remove_bg_key "$BG_VF" selection; _want="carries no selection, so it cannot say whether its bar held legs" ;;
    control) _want="pre-push: covered on main push" ;;
  esac
  _m0=$(read_bg_marks); run_bg_push "${_e[@]}"
  case "$_c|$(read_bg_marks)|$BG_OUT" in
    "control|$_m0|"*"$_want"*"$BG_VN sha ${_x:0:8}"*"no bar runs"*) ok "BG AC6-8 control: the unaltered GREEN verdict covers the merge and names its path" ;;
    "$_c|$((_m0 + 1))|"*"not covered"*"$_want"*) ok "BG AC6-8 a verdict altered by $_c is not covered, says '$_want', and the bar runs" ;;
    *) bad "BG AC6-8 the $_c case expected '$_want', got marker $(read_bg_marks) from $_m0: $BG_OUT" ;;
  esac
  # TOOL-dWitnessedBar-56 AC6 — PARITY: over each plant of the two record predicates the local-hook reader
  # copies, `read --backend local-hook` stands GREEN exactly where the hook covered the push with no bar.
  # Red against a reader that stands on `verdict GREEN` alone.
  case $_c in
    reused_cache|keyless|reused|seledit|selkeyless|control)
      _hk=NONE; [ "$(read_bg_marks)" = "$_m0" ] && _hk=GREEN
      _lv=$("$_rkd_py" "$SRC/$RUN_GATES_DIR/verdict_backends.py" read --backend local-hook --sha "$_x" 2>&1)
      case "$_lv" in
        *"verdict: local-hook · $_hk · "*) ok "BG TOOL-dWitnessedBar-56 AC6 parity: over $_c the hook and read --backend local-hook both read $_hk" ;;
        *) bad "BG TOOL-dWitnessedBar-56 AC6 parity: over $_c the hook read $_hk and local-hook said: $_lv" ;;
      esac ;;
  esac
done
cd "$pfx_home" || exit 2

# TOOL-dWitnessedBar-41 AC2 — a per-tree verdict carries the selection its bar held legs by, and the
# hook re-derives it at R before adopting the record, pushed from a SECOND worktree that holds no run
# dir of the first. R holds the selection reader beside the stand-in runner, the files
# `build_sel_fixture` copies, a manifest giving leg x level e2e and a policy landing `unit integration`
# under `report-unrun`, so R derives one `level` row. A record whose selection holds a row R does not
# derive runs the bar and names the row; one whose selection R derives exactly covers the merge with no
# bar run. `select --check --selection` exits 1 and 0 on the same two rebuilt files. Red against a hook
# that skips `check_tree_selection`.
FX_TEMPLATE=1 build_bg_fixture sel || bad "BG could not build its fixture"
cp "$SRC/$RUN_GATES_DIR/verdict_flow.py" "$SRC/$RUN_GATES_DIR/leg_factory.py" "$SRC/$RUN_GATES_DIR/regen.py" \
   "$KIT_REL/$RUN_GATES/"
mkdir -p .governance
write_policy_kit "$KIT_REL/$PK"
printf '%s\n' '[{"name":"x","argv":["bash","a.sh"],"level":"e2e"}]' > "$KIT_REL/gate-legs.json"
printf '[tests]\nlanding-levels = ["unit", "integration"]\nwithout-cadence = "report-unrun"\n' > .governance/policy.toml
git add -A >/dev/null 2>&1; git commit -qm "the selection reader at R"; set_bg_remote; _r=$(git rev-parse HEAD)
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
git checkout -q -b M main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1; _mg=$(git rev-parse HEAD)
git checkout -q main; git worktree add -q --detach "$BG_D/w2" "$_mg" >/dev/null 2>&1
cd "$BG_D/w2" || exit 2
bg_gd=$(git rev-parse --git-dir)
_sel_add=$'x\tquarantine\tTOOL-xFix-7'; _sel_lvl=$'x\tlevel\te2e, outside tests.landing-levels unit integration'
# TOOL-dWitnessedBar-56 S1: a note holding ` · ` round-trips, so its row reaches R's check and is named
# there, where a rebuild turning ` · ` back into a TAB refuses it as rows that do not hash.
_sel_dot=$'x\tquarantine\tTOOL-xFix-7 · 3/10'
# TOOL-dWitnessedBar-62 S13: a `quarantine` row whose note is EMPTY, its last field, rebuilds to its hash
# and is judged at R by its whole row, as the ` · ` row is, never refused as rows that do not hash. R
# derives no empty-note row, so it is judged and never adopted. Red against a rebuild that reads
# `selection.<n>` with a TAB IFS, which drops the trailing TAB.
_sel_empty=$'x\tquarantine\t'
declare -A _sel_hk=()
for _c in adds dot empty derived; do
  write_bg_verdict "$_x" full ""
  case $_c in adds) write_bg_selection "$_sel_add" ;; dot) write_bg_selection "$_sel_dot" ;; empty) write_bg_selection "$_sel_empty" ;; *) write_bg_selection "$_sel_lvl" ;; esac
  _m0=$(read_bg_marks); run_bg_push
  _sel_hk[$_c]=NONE; [ "$(read_bg_marks)" = "$_m0" ] && _sel_hk[$_c]=GREEN
  case "$_c|$(read_bg_marks)|$BG_OUT" in
    "adds|$((_m0 + 1))|"*"not covered"*"the bar's selection is not what ${_r:0:8} derives"*"adds x · quarantine · TOOL-xFix-7"*)
      ok "BG TOOL-dWitnessedBar-41 AC2 from a second worktree, a verdict whose selection R does not derive is not adopted, names the row, and the bar runs" ;;
    "dot|$((_m0 + 1))|"*"not covered"*"the bar's selection is not what ${_r:0:8} derives"*"adds x · quarantine · TOOL-xFix-7 · 3/10"*)
      ok "BG TOOL-dWitnessedBar-56 AC1 a selection row whose note holds ' · ' rebuilds to its hash and is judged at R by its whole note" ;;
    "empty|$((_m0 + 1))|"*"not covered"*"the bar's selection is not what ${_r:0:8} derives"*"adds x · quarantine · , which"*)
      ok "BG TOOL-dWitnessedBar-62 AC8 a selection row whose note is empty rebuilds to its hash and is judged at R by its whole row" ;;
    "derived|$_m0|"*"covered on main push"*"$BG_VN sha ${_x:0:8}"*"no bar runs"*)
      ok "BG TOOL-dWitnessedBar-41 AC2 from a second worktree, a verdict whose selection R derives exactly covers the merge with no bar run" ;;
    *) bad "BG TOOL-dWitnessedBar-41/56/62 the $_c case got rc $BG_RC marker $(read_bg_marks) from $_m0: $BG_OUT" ;;
  esac
done
# TOOL-dWitnessedBar-56 AC6 — PARITY AT R: the local-hook reader, copied beside the fixture's stand-in runner
# with a descriptor declaring it, so it reads the kit's own selection checker and manifest as the hook
# does, re-reads each plant once every push above is done and agrees with the hook's decision.
cp "$SRC/$RUN_GATES_DIR/verdict_backends.py" "$KIT_REL/$RUN_GATES/"
printf '[[verdict_backend]]\nname = "local-hook"\nreader = "verdict_backends:read_local_verdict"\noff_node = false\nowner = "tFix"\n' \
  > "$KIT_REL/$RUN_GATES/kit.toml"
for _c in adds dot empty derived; do
  write_bg_verdict "$_x" full ""
  case $_c in adds) write_bg_selection "$_sel_add" ;; dot) write_bg_selection "$_sel_dot" ;; empty) write_bg_selection "$_sel_empty" ;; *) write_bg_selection "$_sel_lvl" ;; esac
  _lv=$("$_rkd_py" "$KIT_REL/$RUN_GATES/verdict_backends.py" read --backend local-hook --sha "$_x" 2>&1)
  case "$_lv" in
    *"verdict: local-hook · ${_sel_hk[$_c]} · "*) ok "BG TOOL-dWitnessedBar-56 AC6 parity at R: over $_c the hook and read --backend local-hook both read ${_sel_hk[$_c]}" ;;
    *) bad "BG TOOL-dWitnessedBar-56 AC6 parity at R: over $_c the hook read ${_sel_hk[$_c]} and local-hook said: $_lv" ;;
  esac
done
rm -f "$KIT_REL/$RUN_GATES/verdict_backends.py" "$KIT_REL/$RUN_GATES/kit.toml"
printf 'held\t%s\n' "$_sel_add" > "$BG_D/sel-adds"; printf 'held\t%s\n' "$_sel_lvl" > "$BG_D/sel-derived"
"$_rkd_py" "$KIT_REL/$RUN_GATES/verdict_flow.py" select --check --selection "$BG_D/sel-adds" --rev "$_r" >/dev/null 2>&1; _a=$?
"$_rkd_py" "$KIT_REL/$RUN_GATES/verdict_flow.py" select --check --selection "$BG_D/sel-derived" --rev "$_r" >/dev/null 2>&1; _b=$?
[ "$_a|$_b" = "1|0" ] \
  && ok "BG TOOL-dWitnessedBar-41 AC2 select --check --selection exits 1 on the added row and 0 on the derived one" \
  || bad "BG TOOL-dWitnessedBar-41 AC2 select --check --selection exited $_a and $_b, planted to exit 1 and 0"
cd "$pfx_home" || exit 2

# AC9, AC10 — a runner stamp covers; a scoped verdict covers only from the adopted base.
FX_TEMPLATE=1 build_bg_fixture ac9 || bad "BG could not build its fixture"
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
git checkout -q main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1; write_bg_stamp "$_x"
_m0=$(read_bg_marks); run_bg_push
case "$(read_bg_marks)|$BG_OUT" in
  "$_m0|"*"covered on main push"*"a full green: this git dir sha ${_x:0:8}"*"by run-gates"*) ok "BG AC9 a runner stamp naming X covers the merge" ;;
  *) bad "BG AC9 expected the runner stamp to cover, got: $BG_OUT" ;;
esac
rm -f "$bg_gd/gate-full-green"; git reset -q --hard origin/main; _r=$(git rev-parse HEAD); write_bg_stamp "$_r"
echo 2 >> src/x.sh; git commit -qam lin; _l=$(git rev-parse HEAD)
write_bg_verdict "$_l" scoped "$_r"
_m0=$(read_bg_marks); run_bg_push
case "$(read_bg_marks)|$BG_OUT" in
  "$_m0|"*"covered on main push"*"a scoped green"*) ok "BG AC10 a scoped verdict on the adopted base covers" ;;
  *) bad "BG AC10 a scoped verdict on the adopted base must cover, got: $BG_OUT" ;;
esac
write_bg_verdict "$_l" scoped "$_x"
_m0=$(read_bg_marks); run_bg_push
case "$(read_bg_marks)|$BG_OUT" in
  "$((_m0 + 1))|"*"a scoped green against base ${_x:0:8}"*) ok "BG AC10 a scoped verdict on another base is not covered, naming it" ;;
  *) bad "BG AC10 a scoped verdict on another base must not cover, got: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC14, AC15 — an inherited red lands under the value at R, here the catalogue default own-only, since
# the fixture carries no policy kit; a doc-only push scopes doc-only.
FX_TEMPLATE=1 build_bg_fixture ac14 || bad "BG could not build its fixture"
echo 1 >> src/x.sh; git commit -qam c; run_bg_push BG_MODE=inh
case "$BG_RC|$BG_OUT" in
  "0|"*"every red passes — landing under verdict.blocks own-only"*) ok "BG AC14 an inherited red lands under verdict.blocks own-only" ;;
  *) bad "BG AC14 expected the inherited landing, got rc $BG_RC: $BG_OUT" ;;
esac
git reset -q --hard origin/main; write_bg_stamp "$(git rev-parse HEAD)"; echo b >> notes/a.md; git commit -qam doc; run_bg_push
case "$BG_RC|$BG_OUT" in
  "0|"*"docs-only"*) ok "BG AC15 a doc-only push scopes doc-only" ;;
  *) bad "BG AC15 expected a doc-only scoped push, got rc $BG_RC: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC17 (TOOL-dWitnessedBar-4 §4) — a wrapper bar that is not the runner finds no record for its own
# command: even the runner's GREEN verdict of the very tree it pushes is no candidate, so it runs FULL
# and says why. Red against a hook that offers the runner's verdict to any bar.
FX_TEMPLATE=1 build_bg_fixture ac17 || bad "BG could not build its fixture"
# Declared here and not in the tree half: an unset GOV_GATE_CMD defaults to it (TOOL-cFencedWalk-2),
# so declaring it everywhere would grade every default push above with the wrapper.
printf 'GATE_CMD="%s"\n' "$BG_WRAP" > .unattended.conf; git add .unattended.conf; git commit -qm declare; set_bg_remote
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; git checkout -q main
git merge -q --no-ff X -m "merge X" >/dev/null 2>&1; write_bg_verdict "$(git rev-parse HEAD)" full ""
_m0=$(read_bg_marks); run_bg_push GOV_GATE_CMD="$BG_WRAP"
case "$(read_bg_marks)|$BG_OUT" in
  "$((_m0 + 1))|"*"FULL gate on main push"*"is not this kit's runner"*) ok "BG AC17 a wrapper bar adopts no per-tree verdict and runs FULL, naming why" ;;
  *) bad "BG AC17 expected a FULL wrapper bar with the bar run, got marker $(read_bg_marks) from $_m0: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC19, AC20 — a scoped verdict of the pushed tree is adopted only on a base B that is a full green
# this push would adopt: one whose base no full verdict names is refused naming the base, and one whose
# base is past the bound is refused on the base's lag.
FX_TEMPLATE=1 build_bg_fixture ac19 || bad "BG could not build its fixture"
_b=$(git rev-parse HEAD); echo c >> src/x.sh; git commit -qam C; _c=$(git rev-parse HEAD); set_bg_remote
echo c2 >> src/x.sh; git commit -qam C2; _t=$(git rev-parse HEAD)
write_bg_verdict "$_t" scoped "$_c"; run_bg_push
case "$BG_OUT" in
  *"FULL gate on main push"*"its base ${_c:0:8} is no full green this push can adopt"*) ok "BG AC19 a scoped verdict whose base no full green names is refused, naming its base" ;;
  *) bad "BG AC19 expected the verdict refused on its base, got: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2
FX_TEMPLATE=1 build_bg_fixture ac20 || bad "BG could not build its fixture"
_b=$(git rev-parse HEAD)
for _i in $(seq 1 16); do echo "p$_i" >> src/x.sh; git commit -qam "p$_i"; done
set_bg_remote; echo c4 >> src/x.sh; git commit -qam C4; _t=$(git rev-parse HEAD)
write_bg_verdict "$_b" full ""; write_bg_verdict "$_t" scoped "$_b"; run_bg_push
case "$BG_OUT" in
  *"FULL gate on main push"*"its base ${_b:0:8} is no full green this push can adopt: the recorded full tree verdict is 17 first-parent landings behind"*) ok "BG AC20 a scoped verdict whose base is past the bound is refused on the base's lag" ;;
  *) bad "BG AC20 expected the verdict refused on its base's lag, got: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# TOOL-aFrugalTurnstile-11 AC4 — a scoped verdict only in the scoped slot covers a push of its tree.
FX_TEMPLATE=1 build_bg_fixture slot4 || bad "BG could not build its fixture"
_b=$(git rev-parse HEAD); echo 1 >> src/x.sh; git commit -qam l; _l=$(git rev-parse HEAD)
write_bg_verdict "$_b" full ""; write_bg_verdict "$_l" scoped "$_b"
_m0=$(read_bg_marks); run_bg_push
case "$(read_bg_marks)|$BG_OUT" in
  "$_m0|"*"covered on main push"*"gate-verdict/$(git rev-parse "$_l^{tree}").scoped sha ${_l:0:8}"*"no bar runs"*) ok "BG slot AC4 the cover pass reads the scoped slot" ;;
  *) bad "BG slot AC4 expected the scoped-slot verdict to cover with no bar run, got marker $(read_bg_marks) from $_m0: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# THE POST-MERGE RED AND THE DECIDE MODE — TOOL-aFrugalTurnstile-7. A git shim first on PATH logs every
# argv the hook spawns, so "the red was read" is a count of ls-remote lines, never an inference. The red
# ref is staged by hand on the bare remote; only post-merge.sh publishes it for real.
PM_GIT=$(command -v git); PM_DECL='GATE_POST_MERGE=local\n'
build_pm_shim() { # -> a git shim under BG_D logging every argv to BG_D/shim.log; PM_PATH puts it first
  mkdir -p "$BG_D/shim"
  printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$*" >> "%s/shim.log"\nexec "%s" "$@"\n' "$BG_D" "$PM_GIT" > "$BG_D/shim/git"
  chmod +x "$BG_D/shim/git"; : > "$BG_D/shim.log"; PM_PATH="$BG_D/shim:$PATH"
}
write_pm_red() { git push -q --no-verify origin "+$1:refs/gov/bar-red" >/dev/null 2>&1; }
run_pm_decide() { # [env…] -- <args> -> PM_OUT (stdout alone) PM_ERR PM_RC for `pre-push --decide <args>`
  local e=(); while [ "$1" != -- ]; do e+=("$1"); shift; done; shift
  PM_OUT=$(env -u GOV_GATE_CMD_TEST -u GOV_GATE_CMD -u GATE_RUN_ID -u GOV_REMOTE GATE_SELFTESTS= BG_MARK="$BG_MARK" "${e[@]}" \
    bash "$BG_D/hooks/pre-push" --decide "$@" 2>"$BG_D/decide.err" </dev/null); PM_RC=$?; PM_ERR=$(cat "$BG_D/decide.err")
  # TOOL-aFrugalTurnstile-13: the line ends in a TAB and the bar it decided for; PM_BAR takes it off.
  PM_BAR=""; case "$PM_OUT" in *$'\t'*) PM_BAR=${PM_OUT##*$'\t'}; PM_OUT=${PM_OUT%$'\t'*} ;; esac
}
read_pm_sums() { git status >/dev/null 2>&1; find "$bg_gd" -type f | sort | xargs sha1sum; }   # after git's own warm-up
read_pm_remote() { git ls-remote origin refs/heads/main | cut -f1; }

# AC1, AC5 — a declared red between the recorded full green and the tip forces FULL, read once.
for _pm in "local:AC1" "yes:AC5"; do
  build_bg_fixture "pm-${_pm%%:*}" "GATE_POST_MERGE=${_pm%%:*}\n" || bad "PM could not build its fixture"; build_pm_shim
  _f=$(git rev-parse HEAD); write_bg_stamp "$_f"; echo 1 >> src/x.sh; git commit -qam p; _p=$(git rev-parse HEAD)
  echo 2 >> src/x.sh; git commit -qam t; write_pm_red "$_p"; run_bg_push PATH="$PM_PATH"
  case "$BG_OUT" in
    *"FULL gate on main push"*"a post-merge full bar is RED at ${_p:0:8} (refs/gov/bar-red on origin)"*"BAR base= full=1"*) ok "PM ${_pm#*:} a declared red the green does not descend from forces FULL" ;;
    *) bad "PM ${_pm#*:} expected FULL naming the red ${_p:0:8}, got: $BG_OUT" ;;
  esac
  [ "$(grep -c ls-remote "$BG_D/shim.log")" = 1 ] && ok "PM ${_pm#*:} the red is read with exactly one ls-remote" \
    || bad "PM ${_pm#*:} expected one ls-remote, got: $(grep ls-remote "$BG_D/shim.log")"
  case "${_pm%%:*}|$BG_OUT" in
    local*) ;;
    "yes|"*"GATE_POST_MERGE at "*" is 'yes', outside 'local ci', and is read as declared"*) ok "PM AC5 an unknown value is named and read as declared" ;;
    *) bad "PM AC5 expected the outside 'local ci' line, got: $BG_OUT" ;;
  esac
  cd "$pfx_home" || exit 2
done

# AC2 — the recorded green strictly descends from the red: cleared, and the push scopes.
FX_TEMPLATE=1 build_bg_fixture pm-clear "$PM_DECL" || bad "PM could not build its fixture"
_p=$(git rev-parse HEAD); echo 1 >> src/x.sh; git commit -qam x; _x=$(git rev-parse HEAD); write_bg_stamp "$_x"
echo 2 >> src/x.sh; git commit -qam t; write_pm_red "$_p"; run_bg_push
case "$BG_OUT" in
  *"post-merge bar: red ${_p:0:8} on origin is cleared for this push — the adopted green ${_x:0:8} descends from it"*"scoped gate on main push"*) ok "PM AC2 a green descending from the red clears it and scopes" ;;
  *) bad "PM AC2 expected the cleared line and a scoped gate, got: $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC3 — undeclared at R, a present red is never read (the reuse probe's `ls-remote --heads` is no read of it) and the decision does not move.
FX_TEMPLATE=1 build_bg_fixture pm-undecl || bad "PM could not build its fixture"; build_pm_shim
_f=$(git rev-parse HEAD); write_bg_stamp "$_f"; echo 1 >> src/x.sh; git commit -qam p; _p=$(git rev-parse HEAD)
echo 2 >> src/x.sh; git commit -qam t; write_pm_red "$_p"; run_bg_push PATH="$PM_PATH"
case "$(grep -c 'ls-remote.*refs/gov/bar-red' "$BG_D/shim.log")|$BG_OUT" in
  "0|"*"post-merge bar"*) bad "PM AC3 an undeclared push printed a post-merge line: $BG_OUT" ;;
  "0|"*"scoped gate on main push"*"full green ${_f:0:8}"*) ok "PM AC3 undeclared: no ls-remote of refs/gov/bar-red and the decision is unchanged" ;;
  *) bad "PM AC3 expected no ls-remote of refs/gov/bar-red and a scoped gate from ${_f:0:8}, got: $(grep 'ls-remote.*refs/gov/bar-red' "$BG_D/shim.log") $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC4 — declared, and the push URL reaches nothing: --decide reads unreadable as FULL, never as absent.
FX_TEMPLATE=1 build_bg_fixture pm-unread "$PM_DECL" || bad "PM could not build its fixture"
_f=$(git rev-parse HEAD); write_bg_stamp "$_f"; echo 1 >> src/x.sh; git commit -qam t
git remote set-url --push origin "$BG_D/nowhere/x.git"; run_pm_decide -- "$(git rev-parse HEAD)" "$(read_pm_remote)"
case "$PM_RC|$PM_OUT" in
  "0|full GATE_POST_MERGE is declared at "*"refs/gov/bar-red on origin could not be read"*) ok "PM AC4 an unreadable red decides full" ;;
  *) bad "PM AC4 expected one full line naming refs/gov/bar-red as unreadable, got rc $PM_RC: $PM_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC6 — three states, one stdout line each, exit 0, and nothing under the git dir moves.
FX_TEMPLATE=1 build_bg_fixture pm-decide || bad "PM could not build its fixture"
_f=$(git rev-parse HEAD); echo 1 >> src/x.sh; git commit -qam t; _t=$(git rev-parse HEAD); _r=$(read_pm_remote)
for _st in none scoped covered; do
  _e=()
  case $_st in
    scoped) write_bg_stamp "$_f" ;;
    covered) rm -f "$bg_gd/gate-full-green"; write_bg_verdict "$_f" full ""; write_bg_verdict "$_t" scoped "$_f" ;;
  esac
  read_pm_sums > "$BG_D/s0"; _j0=$(cat "$bg_gd"/runlog/*.log 2>/dev/null | wc -l); _m0=$(read_bg_marks)
  run_pm_decide "${_e[@]}" -- "$_t" "$_r"; read_pm_sums > "$BG_D/s1"
  case "$_st|$PM_RC|$(printf '%s\n' "$PM_OUT" | grep -c .)|$PM_OUT" in
    "none|0|1|full "*|"scoped|0|1|scoped $_f $_f"|"covered|0|1|covered "*"gate-verdict/"*".scoped") ok "PM AC6 $_st: one decision line, exit 0" ;;
    *) bad "PM AC6 $_st expected one $_st line and exit 0, got rc $PM_RC: $PM_OUT" ;;
  esac
  # TOOL-aFrugalTurnstile-13 AC1: the line names the vetted bar after its last TAB. RED against the hook
  # at 69426afd, whose line carries no bar field.
  [ "$_st" != covered ] || { [ "$PM_BAR" = "$BG_RUNNER" ] && ok "PM TOOL-aFrugalTurnstile-13 AC1 the decision line ends in a TAB and the vetted bar" \
    || bad "PM TOOL-aFrugalTurnstile-13 AC1 expected the bar field '$BG_RUNNER', got '$PM_BAR'"; }
  { cmp -s "$BG_D/s0" "$BG_D/s1" && [ ! -e "$bg_gd/pre-push-refusal" ] && [ ! -e "$bg_gd/pre-push-bar" ] &&
    [ "$(cat "$bg_gd"/runlog/*.log 2>/dev/null | wc -l)" = "$_j0" ] && [ "$(read_bg_marks)" = "$_m0" ]; } \
    && ok "PM AC6 $_st: no file under the git dir changed, no journal line, no bar" \
    || bad "PM AC6 $_st wrote something: $(diff "$BG_D/s0" "$BG_D/s1" | head -3) marks $_m0/$(read_bg_marks)"
done
cd "$pfx_home" || exit 2

# AC7, AC9 — a refusal exits 1 with an empty stdout; a bad call or an unchosen remote exits 2.
FX_TEMPLATE=1 build_bg_fixture pm-refuse || bad "PM could not build its fixture"
_f=$(git rev-parse HEAD); write_bg_stamp "$_f"; echo 1 >> src/x.sh; git commit -qam t; _t=$(git rev-parse HEAD); _r=$(read_pm_remote)
echo 3 >> src/x.sh; run_pm_decide -- "$_t" "$_r"; _o1="$PM_RC|$PM_OUT"; git checkout -q src/x.sh
run_pm_decide -- "$_f" "$_r"; _o2="$PM_RC|$PM_OUT"
[ "$_o1|$_o2|$([ -e "$bg_gd/pre-push-refusal" ] && echo file)" = "1||1||" ] \
  && ok "PM AC7 a dirty tree and a tip that is not HEAD exit 1 with an empty stdout and no refusal file" \
  || bad "PM AC7 expected exit 1, empty stdout, no refusal file: dirty '$_o1' tip '$_o2'"
run_pm_decide -- "$_t"; _o1="$PM_RC|$PM_ERR"; run_pm_decide -- nosuch "$_r"
case "$_o1|$PM_RC|$PM_ERR" in
  "2|"*"usage: pre-push --decide"*"|2|"*"usage: pre-push --decide"*) ok "PM AC7 one argument and a tip naming no commit exit 2 with the usage line" ;;
  *) bad "PM AC7 expected exit 2 and a usage line twice, got: $_o1 | $PM_RC $PM_ERR" ;;
esac
git remote add second "$BG_D/remote.git"; git checkout -q --detach
run_pm_decide -- "$_t" "$_r"; _o1="$PM_RC|$PM_ERR"; run_pm_decide -- "$_t" "$_r" origin
case "$_o1|$PM_RC|$PM_OUT" in
  "2|"*GOV_REMOTE*"|0|scoped $_f $_f") ok "PM AC9 two remotes and none named exit 2 naming GOV_REMOTE; a named one decides" ;;
  *) bad "PM AC9 expected exit 2 naming GOV_REMOTE, then a decision, got: $_o1 | $PM_RC $PM_OUT" ;;
esac
cd "$pfx_home" || exit 2

# AC11 — a covering record binds to the red too; and --decide's scoped base is the push's GATE_BASE.
# TOOL-aFrugalTurnstile-15: the red that stays covered sits BEFORE the full green _b, since a scoped
# record's own sha no longer clears a red at its base.
FX_TEMPLATE=1 build_bg_fixture pm-cover "$PM_DECL" || bad "PM could not build its fixture"
_p=$(git rev-parse HEAD); echo 0 >> src/x.sh; git commit -qam b; _b=$(git rev-parse HEAD)
echo 1 >> src/x.sh; git commit -qam l; _l=$(git rev-parse HEAD)
for _red in "$_l" "$_p"; do
  write_bg_verdict "$_b" full ""; write_bg_verdict "$_l" scoped "$_b"
  write_pm_red "$_red"; _m0=$(read_bg_marks); run_bg_push
  case "$_red|$(read_bg_marks)|$BG_OUT" in
    "$_l|$((_m0 + 1))|"*"FULL gate on main push"*"RED at ${_l:0:8}"*) ok "PM AC11 a red the covering record does not strictly descend from forces FULL" ;;
    "$_p|$_m0|"*"covered on main push"*"no bar runs"*) ok "PM AC11 a covering record that descends from the red stays covered" ;;
    *) bad "PM AC11 red ${_red:0:8}: unexpected decision, marker $_m0/$(read_bg_marks): $BG_OUT" ;;
  esac
done
cd "$pfx_home" || exit 2

# TOOL-aFrugalTurnstile-15 AC2, AC3 — a red clears only on the FULL green the decision rests on. A scoped
# verdict of the pushed tree at a descendant of the red X, whose base _b is older than X, does not cover
# (AC2); a full base strictly descending from X clears it, and the push is covered (AC3). AC2 is RED
# against the hook at ebbc83b7, which cleared on the scoped record's own sha. AC1, the scope case, left
# with the ancestor records (TOOL-dWitnessedBar-4 S3): a scoped verdict is a candidate only for its own
# tree, where the cover pass answers first.
for _ac in AC2 AC3; do
  FX_TEMPLATE=1 build_bg_fixture "pm-full-$_ac" "$PM_DECL" || bad "PM could not build its fixture"
  _b=$(git rev-parse HEAD); echo 1 >> src/x.sh; git commit -qam x; _x=$(git rev-parse HEAD)
  [ "$_ac" = AC3 ] && { echo f >> src/x.sh; git commit -qam f; _b=$(git rev-parse HEAD); }
  echo 2 >> src/x.sh; git commit -qam l; _l=$(git rev-parse HEAD)
  write_bg_verdict "$_b" full ""; write_bg_verdict "$_l" scoped "$_b"
  write_pm_red "$_x"; _m0=$(read_bg_marks); run_bg_push
  case "$_ac|$(read_bg_marks)|$BG_OUT" in
    "AC2|$((_m0 + 1))|"*"FULL gate on main push"*"RED at ${_x:0:8}"*"BAR base= full=1"*)
      case "$BG_OUT" in *cleared*) bad "PM TOOL-aFrugalTurnstile-15 $_ac printed a cleared line: $BG_OUT" ;;
        *) ok "PM TOOL-aFrugalTurnstile-15 $_ac a scoped record whose base is older than the red forces FULL, no cleared line" ;; esac ;;
    "AC3|$_m0|"*"red ${_x:0:8} on origin is cleared for this push — the adopted green ${_b:0:8} descends from it"*"covered on main push"*)
      ok "PM TOOL-aFrugalTurnstile-15 AC3 a full base strictly descending from the red clears it and the push is covered" ;;
    *) bad "PM TOOL-aFrugalTurnstile-15 $_ac red ${_x:0:8}: unexpected decision, marker $_m0/$(read_bg_marks): $BG_OUT" ;;
  esac
  cd "$pfx_home" || exit 2
done
FX_TEMPLATE=1 build_bg_fixture pm-base || bad "PM could not build its fixture"
_f=$(git rev-parse HEAD); write_bg_stamp "$_f"; echo 1 >> src/x.sh; git commit -qam t
run_pm_decide -- "$(git rev-parse HEAD)" "$(read_pm_remote)"; run_bg_push
_pmb=${PM_OUT#scoped }; _pmb=${_pmb%% *}
case "$BG_OUT" in
  *"BAR base=$_pmb full="*) [ "$PM_OUT" = "scoped $_f $_f" ] && ok "PM AC11 the scoped base --decide prints is the GATE_BASE the bar receives" \
    || bad "PM AC11 --decide printed '$PM_OUT', not scoped $_f $_f" ;;
  *) bad "PM AC11 the bar's GATE_BASE differs from --decide's '$PM_OUT': $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# TOOL-aFrugalTurnstile-16 AC4 — scoping from an inherited green prints `-` as the full base. RED at
# 9873a25f, which printed base C.
build_bg_fixture t16inh 'INHERITED_RED_MAX_AGE=10\n' || bad "T16 could not build its fixture"
_r=$(git rev-parse HEAD); echo 1 >> src/x.sh; git commit -qam c1; _c=$(git rev-parse HEAD); write_bg_stamp "$_c"
mv "$bg_gd/gate-full-green" "$bg_gd/gate-inherited-green"; printf 'base\t%s\nmax_age\t10\nblocks\town-only\n' "$_r" >> "$bg_gd/gate-inherited-green"
echo 2 >> src/x.sh; git commit -qam c2; run_pm_decide -- "$(git rev-parse HEAD)" "$_r"; run_bg_push
case "$PM_OUT|$BG_OUT" in
  "scoped $_c -|"*"scoped gate on main push"*) ok "T16 AC4 an inherited-green scope prints '-' as its full base" ;;
  *) bad "T16 AC4 expected 'scoped ${_c:0:8} -' and a scoped push, got: $PM_OUT | $BG_OUT" ;;
esac
cd "$pfx_home" || exit 2

# TOOL-aFrugalTurnstile-16 AC3 — the cover pass refuses a runner stamp with a foreign manifest, another
# manifest blob or another fingerprint: the bar runs and no cover line prints. With a non-covering
# per-tree verdict planted (it reads RED) the `not covered` line prints, and it names the reason.
# Deleting any of the three refusals reds its arm; the unaltered stamp is the control.
FX_TEMPLATE=1 build_bg_fixture t16stamp || bad "T16 could not build its fixture"
git checkout -q -b X; echo 1 >> src/x.sh; git commit -qam X; _x=$(git rev-parse HEAD)
git checkout -q main; git merge -q --no-ff X -m "merge X" >/dev/null 2>&1
for _alt in "control:" "manifest:leg manifest elsewhere/other-legs.json" "blob:leg manifest blob 01234567" "fingerprint:graded tree fingerprint 01234567"; do
  rm -rf "$bg_gd/gate-verdict"; write_bg_stamp "$_x"
  case "${_alt%%:*}" in
    manifest) set_bg_key "$bg_gd/gate-full-green" manifest elsewhere/other-legs.json ;;
    blob) set_bg_key "$bg_gd/gate-full-green" manifest_blob 0123456789abcdef0123456789abcdef01234567 ;;
    fingerprint) set_bg_key "$bg_gd/gate-full-green" fingerprint 0123456789abcdef ;;
  esac
  write_bg_verdict "$_x" full ""; set_bg_key "$BG_VF" verdict RED
  _m0=$(read_bg_marks); run_bg_push
  case "${_alt%%:*}|$(read_bg_marks)|$BG_OUT" in
    "control|$_m0|"*"covered on main push"*) ok "T16 AC3 the unaltered runner stamp covers" ;;
    control*) bad "T16 AC3 the unaltered runner stamp must cover, got: $BG_OUT" ;;
    *"covered on main push"*) bad "T16 AC3 a ${_alt%%:*}-altered runner stamp covered: $BG_OUT" ;;
    *"|$((_m0 + 1))|"*"not covered"*"${_alt#*:}"*) ok "T16 AC3 a ${_alt%%:*}-altered runner stamp is refused, naming it" ;;
    *) bad "T16 AC3 a ${_alt%%:*}-altered runner stamp: expected the bar to run and '${_alt#*:}', got: $BG_OUT" ;;
  esac
done
cd "$pfx_home" || exit 2

# ---- TOOL-dWitnessedBar-2 AC3 AC4: EACH HOOK BYPASS RECORDED, AND REFUSED UNDER hooks.bypass = refused --
# A scratch repo whose R holds the policy kit, the memory-tree kit's trailer reader and the run-gates
# kit's backend registry, with `hooks.bypass` and `verdict` declared in its policy file. Each push
# carries two pass commits: one made past the commit check, with no `Commit-Checked:` trailer, and its
# control, which carries the trailer the check writes. AC3: under `allowed` the push proceeds and the
# journal gains one `bypass=unwitnessed-commit` line naming the first and never the control. AC4:
# under `refused` with an off-node `verdict` the push is refused naming the first, as
# `bypass-refused`, and its record is still written. S6: under `refused` with `verdict = local-hook`
# no landing proceeds, naming the off-node backends. Staged red by skipping the range walk.
MT_DIR=$(resolve_kit_dir "$_rkd_py" memory-tree commit_trailers.py "$SRC/$KIT_REL") || exit 2
build_bp_fixture() { # tag · hooks.bypass value · verdict value -> a pushed main at R; cwd moves into its work tree
  local d="$tmp/bp-$1"
  mkdir -p "$d/hooks"; cp "$SRC/.githooks/pre-push" "$d/hooks/pre-push"
  git init -q --template= --bare "$d/remote.git"; git init -q --template= "$d/work"
  cd "$d/work" || return 1
  git config core.hooksPath "$d/hooks"
  git config core.autocrlf false
  mkdir -p .githooks .governance "$KIT_REL/$PK" "$MT_DIR" "$RUN_GATES_DIR"
  printf '%s\n' '[{"name":"x","argv":["bash","a.sh"]}]' > "$KIT_REL/gate-legs.json"
  write_policy_kit "$KIT_REL/$PK"
  cp "$SRC/$MT_DIR/commit_trailers.py" "$MT_DIR/"
  cp "$SRC/$RUN_GATES_DIR/verdict_backends.py" "$SRC/$RUN_GATES_DIR/remote_verdict.py" \
     "$SRC/$RUN_GATES_DIR/leg_factory.py" "$SRC/$RUN_GATES_DIR/regen.py" "$RUN_GATES_DIR/"
  printf '[[verdict_backend]]\nname = "%s"\nreader = "verdict_backends:read_local_verdict"\noff_node = %s\nowner = "tFix"\n\n' \
    local-hook false peer-node true remote-ci true > "$RUN_GATES_DIR/kit.toml"
  printf 'verdict = "%s"\n\n[hooks]\nbypass = "%s"\n' "$3" "$2" > .governance/policy.toml
  printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
  git add -A >/dev/null 2>&1; git commit -q -m init; git branch -M main
  git remote add origin "$d/remote.git"
  touch "$(git rev-parse --git-dir)/push-main-active"
  GOV_GATE_CMD="bash $green" git push -q origin main >/dev/null 2>&1
}
run_bp_push() { # -> BP_OUT, BP_RC, BP_UN (the unwitnessed sha) and BP_OK (its control)
  git commit -q --allow-empty -m "TOOL-tFix-1: past the hooks" -m "Pass: TOOL-tFix-1"; BP_UN=$(git rev-parse HEAD)
  git commit -q --allow-empty -m "TOOL-tFix-2: through the check" -m "Pass: TOOL-tFix-2
Commit-Checked: unattended@1.0"; BP_OK=$(git rev-parse HEAD)
  BP_OUT=$(GATE_SELFTESTS= GOV_GATE_CMD="bash $green" git push origin main 2>&1); BP_RC=$?
}
read_bp_journal() { grep -F 'decision=bypass' "$(git rev-parse --git-dir)/runlog/pushes.log" 2>/dev/null; }
build_bp_fixture allowed allowed local-hook || bad "BP could not build its allowed fixture"
run_bp_push
_j=$(read_bp_journal)
case "$BP_RC|$_j" in
  "0|"*"bypass=unwitnessed-commit"$'\t'"sha=$BP_UN"$'\t'"policy=allowed"*)
    case "$_j" in
      *"$BP_OK"*) bad "BP AC3 the witnessed control was recorded as a bypass: $_j" ;;
      *) ok "BP TOOL-dWitnessedBar-2 AC3 under allowed the push proceeds and the unwitnessed pass commit alone is recorded" ;;
    esac ;;
  *) bad "BP AC3 expected exit 0 and one unwitnessed-commit line naming ${BP_UN:0:8}, got rc $BP_RC: $_j | $BP_OUT" ;;
esac
cd "$pfx_home" || exit 2
build_bp_fixture refused refused peer-node || bad "BP could not build its refused fixture"
run_bp_push
_j=$(read_bp_journal)
case "$BP_RC|$(read_token)|$_j|$BP_OUT" in
  0*) bad "BP AC4 under refused an unwitnessed pass commit was pushed: $BP_OUT" ;;
  *"|bypass-refused|"*"bypass=unwitnessed-commit"$'\t'"sha=$BP_UN"$'\t'"policy=refused"*"${BP_UN:0:8}"*"carry no Commit-Checked: trailer"*)
    ok "BP TOOL-dWitnessedBar-2 AC4 under refused with an off-node verdict the push is refused naming the unwitnessed commit, and its record is still written" ;;
  *) bad "BP AC4 expected a bypass-refused refusal naming ${BP_UN:0:8} and its record, got rc $BP_RC token $(read_token): $_j | $BP_OUT" ;;
esac
cd "$pfx_home" || exit 2
build_bp_fixture onnode refused local-hook || bad "BP could not build its on-node fixture"
BP_OUT=$(GATE_SELFTESTS= GOV_GATE_CMD="bash $green" git commit -q --allow-empty -m "a commit no pass names" && GOV_GATE_CMD="bash $green" git push origin main 2>&1); BP_RC=$?
case "$BP_RC|$(read_token)|$BP_OUT" in
  0*) bad "BP S6 under refused with verdict = local-hook a landing proceeded: $BP_OUT" ;;
  *"|bypass-refused|"*"verdict names no off-node backend"*"off-node backends: peer-node, remote-ci"*)
    ok "BP TOOL-dWitnessedBar-2 S6 under refused with verdict = local-hook no landing proceeds, naming the off-node backends" ;;
  *) bad "BP S6 expected a bypass-refused refusal naming the off-node backends, got rc $BP_RC token $(read_token): $BP_OUT" ;;
esac
cd "$pfx_home" || exit 2

# ---- TOOL-dWitnessedBar-106 AC1 to AC8: THE THREE POLICY READS AT R NEVER READ LOOSER THAN R'S FILE ----
# The floor harness: the hook's R-scoped read, `_pp_read_fns` above, run in a subshell over a scratch
# repo committing four revisions of the policy file at the path the policy kit's POLICY_REL names:
# A names none of the three keys, R declares each at its strictest, R3 spells them as inline tables,
# and R4 spells each at its strictest as a root dotted key, `verdict.blocks = ...` (TOOL-dWitnessedBar-110).
# Three kit copies beside them: `kr` the real reader, `kb` a policy.py that exits 3, and `kt` the real
# reader whose catalogue lists each key without its strictest value. `run_floor_read` stubs the
# launcher and the kit per plant. The A column and the `real` plant are controls, green before the
# floor and red under an over-fix reading every key at its strictest. Then the end-to-end push of a
# tip carrying `git rm` of the policy reader, the single-exit measure and the parity of the orders.
# WHAT THIS DOES NOT CHECK: a spelling the floor grammar does not name, which reads as no mention.
fl_d="$tmp/fl"; mkdir -p "$fl_d/kr" "$fl_d/kb" "$fl_d/kt"
fl_rel=$(sed -n 's/^POLICY_REL = "\(.*\)"\r*$/\1/p' "$SRC/$KIT_REL/$PK/policy.py")
eval "$(grep -E '^PP_[A-Z]+_ORDER=|^PP_POLICY_REL=' "$SRC/.githooks/pre-push")"
for fl_k in kr kt; do
  write_policy_kit "$fl_d/$fl_k"
done
printf 'import sys\nsys.exit(3)\n' > "$fl_d/kb/policy.py"
fl_kt=$("$_rkd_py" -c 'import re, sys
p = sys.argv[1]; text = open(p, encoding="utf-8").read()
for pair in sys.argv[2:]:
    name, drop = pair.split(":")
    m = re.search(r"(name = \"%s\"\nallowed = \[)([^\]]*)\]" % re.escape(name), text)
    kept = [v.strip() for v in m.group(2).split(",") if v.strip() != "\"%s\"" % drop] if m else []
    if not m or len(kept) == m.group(2).count(",") + 1: sys.exit("no %s row lists %s" % (name, drop))
    text = text[:m.start()] + m.group(1) + ", ".join(kept) + "]" + text[m.end():]
open(p, "w", encoding="utf-8", newline="\n").write(text)
print("tampered")' "$fl_d/kt/catalogue.toml" "verdict.blocks:${PP_BLOCKS_ORDER##* }" \
  "verdict.held:${PP_HELD_ORDER##* }" "hooks.bypass:${PP_BYPASS_ORDER##* }" 2>&1)
[ "$fl_kt" = tampered ] || bad "FL TOOL-dWitnessedBar-106 the kt catalogue could not be narrowed: $fl_kt"
( cd "$fl_d" && git init -q --template= && git config core.autocrlf false && mkdir -p "${fl_rel%/*}" \
  && printf '[runtime]\nagents-in-flight = 6\n' > "$fl_rel" && git add "$fl_rel" && git commit -q -m A \
  && printf '[verdict]\nblocks = "every-red"\nheld = "push-selected"\n\n[hooks]\nbypass = "refused"\n' > "$fl_rel" \
  && git add "$fl_rel" && git commit -q -m R \
  && printf 'verdict = { blocks = "own-only", held = "on-demand" }\nhooks = { bypass = "allowed" }\n' > "$fl_rel" \
  && git add "$fl_rel" && git commit -q -m R3 \
  && printf 'verdict.blocks = "every-red"\nverdict.held = "push-selected"\nhooks.bypass = "refused"\n' > "$fl_rel" \
  && git add "$fl_rel" && git commit -q -m R4 ) >/dev/null 2>&1 || bad "FL TOOL-dWitnessedBar-106 could not build the floor harness"
fl_A=$(git -C "$fl_d" rev-parse HEAD~3 2>/dev/null); fl_R=$(git -C "$fl_d" rev-parse HEAD~2 2>/dev/null)
fl_R3=$(git -C "$fl_d" rev-parse HEAD~1 2>/dev/null); fl_R4=$(git -C "$fl_d" rev-parse HEAD 2>/dev/null)
run_floor_read() { # plant (nopy nokit broken tampered real) · sha -> `blocks=<v> held=<v> bypass=<v>`, then the PP_WHY and PP_BYPASS_WHY lines
  ( cd "$fl_d" || exit 1
    top=$PWD; main_local=""; PP_READ_AT=""; _gate_env_rel=.githooks/gate-env.sh; def=main
    eval "$_pp_read_fns"
    check_reviewed_file() { :; }
    resolve_python() { printf '%s' "$_rkd_py"; }
    case "$1" in
      nopy) resolve_python() { return 1; } ;;
      nokit) resolve_kit_dir() { return 1; } ;;
      broken) resolve_kit_dir() { printf kb; } ;;
      tampered) resolve_kit_dir() { printf kt; } ;;
      real) resolve_kit_dir() { printf kr; } ;;
    esac
    read_policy_at "$2"
    printf 'blocks=%s held=%s bypass=%s\n%s\n%s\n' "$PP_POLICY" "$PP_HELD" "$PP_BYPASS" "$PP_WHY" "$PP_BYPASS_WHY" )
}
# The table of §4 "The arms", one row per plant and revision: AC1 nopy, AC2 nokit, AC3 broken, AC4
# tampered, AC5 real.
for fl_row in "AC1 nopy A own-only on-demand allowed" "AC1 nopy R every-red push-selected refused" \
    "AC1 nopy R3 every-red push-selected refused" "AC2 nokit A own-only on-demand allowed" \
    "AC2 nokit R every-red push-selected refused" "AC3 broken A every-red on-demand allowed" \
    "AC3 broken R every-red push-selected refused" "AC4 tampered R every-red push-selected refused" \
    "AC5 real R3 own-only on-demand allowed" "AC1 nopy R4 every-red push-selected refused"; do
  read -r fl_ac fl_p fl_at fl_b fl_h fl_y <<< "$fl_row"
  case "$fl_at" in A) fl_s=$fl_A ;; R) fl_s=$fl_R ;; R3) fl_s=$fl_R3 ;; *) fl_s=$fl_R4 ;; esac
  _o=$(run_floor_read "$fl_p" "$fl_s")
  if [ "${_o%%$'\n'*}" = "blocks=$fl_b held=$fl_h bypass=$fl_y" ]; then
    ok "FL TOOL-dWitnessedBar-106 $fl_ac the $fl_p plant at $fl_at reads $fl_b $fl_h $fl_y"
  else
    bad "FL TOOL-dWitnessedBar-106 $fl_ac the $fl_p plant at $fl_at expected $fl_b $fl_h $fl_y, got: $_o"
  fi
done
# AC1: at R and R3 with no python the policy line names the launcher, not a kit.
for fl_s in "$fl_R" "$fl_R3"; do
  _o=$(run_floor_read nopy "$fl_s")
  case "$_o" in
    *"no policy kit"*) bad "FL TOOL-dWitnessedBar-106 AC1 with no python the policy line names a kit: $_o" ;;
    *"no python launcher resolves to run the policy reader, so the catalogue default own-only applies"*)
      ok "FL TOOL-dWitnessedBar-106 AC1 with no python at ${fl_s:0:8} the policy line names the launcher" ;;
    *) bad "FL TOOL-dWitnessedBar-106 AC1 with no python the policy line does not name the launcher: $_o" ;;
  esac
done
# AC2: each raise is said, and at A the no-kit wording stands.
_o=$(run_floor_read nokit "$fl_R")
case "$_o" in
  *"declares verdict.blocks every-red, which the policy reader did not confirm"*$'\n'*"declares hooks.bypass refused, which the policy reader did not confirm"*)
    ok "FL TOOL-dWitnessedBar-106 AC2 with no kit at R the policy line and the bypass line each name the raise" ;;
  *) bad "FL TOOL-dWitnessedBar-106 AC2 with no kit at R a raise went unsaid: $_o" ;;
esac
_o=$(run_floor_read nokit "$fl_A")
case "$_o" in
  *$'\n'"no policy kit resolves, so the catalogue default own-only applies"*) ok "FL TOOL-dWitnessedBar-106 AC2 with no kit at A the policy line keeps its wording" ;;
  *) bad "FL TOOL-dWitnessedBar-106 AC2 with no kit at A the policy line moved: $_o" ;;
esac
# AC5: an unparsed spelling with no reader says so on the bypass line.
_o=$(run_floor_read nopy "$fl_R3")
case "${_o##*$'\n'}" in
  *"spells hooks.bypass in a form this hook does not parse"*) ok "FL TOOL-dWitnessedBar-106 AC5 an unparsed spelling with no reader raises hooks.bypass and says so" ;;
  *) bad "FL TOOL-dWitnessedBar-106 AC5 the bypass line does not name the unparsed spelling: $_o" ;;
esac
# AC6: a refused R whose pushed tip removes the policy reader still refuses the unwitnessed commit.
build_bp_fixture nokitrm refused peer-node || bad "FL could not build its refused fixture"
git rm -q "$KIT_REL/$PK/policy.py" >/dev/null 2>&1 && git commit -q -m "the tip drops the policy reader" >/dev/null 2>&1 \
  || bad "FL TOOL-dWitnessedBar-106 AC6 could not remove the policy reader on the tip"
run_bp_push
_j=$(read_bp_journal)
case "$BP_RC|$(read_token)|$_j" in
  0*) bad "FL TOOL-dWitnessedBar-106 AC6 a tip with no policy reader landed an unwitnessed pass commit: $BP_OUT" ;;
  *"|bypass-refused|"*"bypass=unwitnessed-commit"$'\t'"sha=$BP_UN"$'\t'"policy=refused"*)
    ok "FL TOOL-dWitnessedBar-106 AC6 a tip with no policy reader meets R's hooks.bypass refused, and the commit is recorded" ;;
  *) bad "FL TOOL-dWitnessedBar-106 AC6 expected a bypass-refused refusal recording ${BP_UN:0:8} under refused, got rc $BP_RC token $(read_token): $_j | $BP_OUT" ;;
esac
cd "$pfx_home" || exit 2
# AC7: after `PP_READ_AT=$sha` the function has one exit, its end. The cut must hold that line, or the
# measure reads 0 over nothing.
fl_cut=$(awk '/^read_policy_at\(\)/,/^}/' "$SRC/.githooks/pre-push")
fl_n=$(printf '%s\n' "$fl_cut" | awk '/PP_READ_AT=\$sha/ {f=1; next} f && /(^|[;&|[:space:]])return([[:space:]]|;|$)/ {n++} END {print n+0}')
case "$fl_cut|$fl_n" in
  *'PP_READ_AT=$sha'*"|0") ok "FL TOOL-dWitnessedBar-106 AC7 read_policy_at has no return after PP_READ_AT=\$sha, so every path passes the floor" ;;
  *) bad "FL TOOL-dWitnessedBar-106 AC7 read_policy_at returns $fl_n time(s) after PP_READ_AT=\$sha, or the cut lost that line" ;;
esac
# AC8: the hook's three orders equal the catalogue's allowed lists as sets, and its path the kit's.
fl_par=$("$_rkd_py" -c 'import sys, tomllib
rows = {r["name"]: r for r in tomllib.load(open(sys.argv[1], "rb"))["key"]}
for pair in sys.argv[2:]:
    name, order = pair.split("=", 1)
    if set(order.split()) != set(rows[name]["allowed"]): print("%s: the hook orders [%s], the catalogue allows %s" % (name, order, rows[name]["allowed"]))' \
  "$SRC/$KIT_REL/$PK/catalogue.toml" "verdict.blocks=$PP_BLOCKS_ORDER" "verdict.held=$PP_HELD_ORDER" "hooks.bypass=$PP_BYPASS_ORDER" 2>&1)
if [ -z "$fl_par" ] && [ -n "$fl_rel" ] && [ "$PP_POLICY_REL" = "$fl_rel" ]; then
  ok "FL TOOL-dWitnessedBar-106 AC8 the hook's three orders are the catalogue's allowed lists, and its policy path is POLICY_REL"
else
  bad "FL TOOL-dWitnessedBar-106 AC8 the orders or the path drifted: ${fl_par:-orders agree} · hook '$PP_POLICY_REL', policy.py '$fl_rel'"
fi

# ---- TOOL-dWitnessedBar-63 AC11 (S19): A LINE WITH NO TAB IS AN ABSENT KEY TO THE HOOK'S READERS -------
# `read_bar_file` and `read_green_file`, cut from the hook by their awk ranges and sourced alone, read one
# record holding `sha<TAB>abc`, a bare `selection.1` line and a bare `reused` line: `bg_sel_rows` stays
# empty and `rec_reused` empty, and `sha` reads abc, the sentinel that the cut ran. RED against a
# `read_bar_file` taking a no-TAB line's key as its value. WHAT THIS DOES NOT CHECK: the Python reader,
# which verdict_backends.py's `key-no-tab` plant holds.
nt_fns=$(awk '/^read_bar_file\(\)/,/^}/; /^read_green_file\(\)/,/^}/' "$SRC/.githooks/pre-push")
printf 'sha\tabc\nselection.1\nreused\n' > "$tmp/nt-record"
nt_out=$( eval "$nt_fns"; read_bar_file "$tmp/nt-record"; read_green_file "$tmp/nt-record"
  printf 'rows=%s sha=%s reused=[%s]' "${#bg_sel_rows[@]}" "$bg_sha" "$rec_reused" )
case "$nt_out" in
  "rows=0 sha=abc reused=[]") ok "TOOL-dWitnessedBar-63 AC11 a bare selection.1 and a bare reused line read as absent keys in the hook" ;;
  *) bad "TOOL-dWitnessedBar-63 AC11 a no-TAB line was read as a key by the hook's readers: $nt_out" ;;
esac

# ---- TOOL-dWellOiledMachine-17 AC3-AC7: THE SECRET VALUE SCAN AT THE PUSH, AND ITS SHAPE REPORT -----------
# A fixture carrying copies of the runtime kit's scan and of the policy kit, a point registry holding one
# adapter row whose grant names the reference `fixture`, and a landed policy setting `runtime.secret-home`
# to env-injected. The value is generated per run and lives only in GOV_SECRET_FIXTURE; no credential is
# written in this file. Each plant is a commit over the landed base pushed to a ref of its own, so no
# refused plant rides along with the next. Red with secret_scan.py stubbed to report zero matches: the
# five plants land. WHAT THIS DOES NOT CHECK: the os-keychain home, which needs a real OS store.
ss_rt=$(resolve_kit_dir "$_rkd_py" runtime secret_scan.py "$SRC/$KIT_REL") || exit 2
RK=${ss_rt##*/}   # the runtime kit's folder, found, never typed after the kit root
ss="$tmp/ss"
git init -q --template= --bare "$ss/remote.git"
git init -q --template= "$ss/work"
cd "$ss/work" || exit 2
git config core.hooksPath "$tmp/hooks"
git config core.autocrlf false
mkdir -p .githooks "$KIT_REL/$RK" "$KIT_REL/$PK" .governance src memory
cp "$SRC/$ss_rt/secret_scan.py" "$SRC/$ss_rt/points.py" "$SRC/$ss_rt/redaction.py" "$SRC/$ss_rt/redaction.tsv" \
   "$SRC/$ss_rt/launch.py" "$KIT_REL/$RK/"
write_policy_kit "$KIT_REL/$PK"
printf '[[point]]\nname = "point.fixture"\npurpose = "a fixture point"\ncontract = "none"\n\n[[adapter]]\npoint = "point.fixture"\nname = "fixture"\ntenancy = "local"\nretention = "none"\nregion = "local"\ngrant = { service = "fixture.example", scopes = [], secret = "fixture" }\n' \
  > "$KIT_REL/$RK/points.toml"
printf '[runtime]\nsecret-home = "env-injected"\n' > .governance/policy.toml
printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
printf 'a\n' > src/a.txt; printf '# a record\n' > memory/a.md   # tracked, so every checkout of the base holds both folders
git add -A >/dev/null 2>&1; git commit -q -m base; git branch -M main
git remote add origin "$ss/remote.git"; git push -q --no-verify origin main
git -C "$ss/remote.git" symbolic-ref HEAD refs/heads/main
ss_b=$(git rev-parse HEAD)
ss_v=$("$_rkd_py" -c 'import secrets; print("fxv" + secrets.token_hex(16))')
ss_tree=$(git hash-object -t tree -w --stdin </dev/null)
run_ss_push() { # <refspec> [NAME=VALUE…] -> SS_OUT, SS_RC and SS_TOK for one push; GOV_SECRET_FIXTURE only as named
  rm -f "$(git rev-parse --git-dir)/pre-push-refusal"
  SS_OUT=$(env -u GOV_SECRET_FIXTURE "${@:2}" git push origin "$1" 2>&1); SS_RC=$?
  SS_TOK=$(cut -f1 "$(git rev-parse --git-dir)/pre-push-refusal" 2>/dev/null)
  printf '%s\n' "$SS_OUT" >> "$ss/outputs"
}
build_ss_plant() { # <how> -> a commit over the landed base carrying the value as <how> says; HEAD moves to it
  git checkout -q --detach "$ss_b"
  case "$1" in
    file)    printf 'token %s\n' "$ss_v" > src/plant.txt; git add -A; git commit -q -m "a plant" ;;
    memory)  printf '# a record\n\n%s\n' "$ss_v" > memory/plant.md; git add -A; git commit -q -m "a plant" ;;
    message) git commit -q --allow-empty -m "a plant $ss_v" ;;
    base64)  "$_rkd_py" -c 'import base64, sys; print(base64.b64encode(sys.argv[1].encode()).decode())' "$ss_v" \
               > src/plant.txt; git add -A; git commit -q -m "a plant" ;;
  esac
}
for ss_how in file memory message base64; do
  build_ss_plant "$ss_how"
  run_ss_push "HEAD:refs/heads/plant-$ss_how" GOV_SECRET_FIXTURE="$ss_v"
  case "$SS_RC|$SS_TOK|$SS_OUT" in
    0"|"*) bad "TOOL-dWellOiledMachine-17 AC3 the value as a $ss_how plant LANDED: $SS_OUT" ;;
    *"|secret-value|"*"point.fixture/fixture · value yes · commits 1/1 · "*"matches 1 · id "*)
      ok "TOOL-dWellOiledMachine-17 AC3 the value as a $ss_how plant is refused as secret-value, matches 1" ;;
    *) bad "TOOL-dWellOiledMachine-17 AC3 expected the $ss_how plant refused as secret-value with matches 1, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
  esac
done
ss_c=$(git commit-tree "$ss_tree" -m "gov-beat $ss_v")
run_ss_push "$ss_c:refs/gov/runs/fx" GOV_SECRET_FIXTURE="$ss_v"
case "$SS_RC|$SS_TOK|$SS_OUT" in
  0"|"*) bad "TOOL-dWellOiledMachine-17 AC3 the value in a refs/gov/runs commit message LANDED: $SS_OUT" ;;
  *"|secret-value|"*"matches 1 · id "*) ok "TOOL-dWellOiledMachine-17 AC3 the value in a refs/gov/runs commit message is refused, matches 1" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC3 expected the refs/gov/runs plant refused with matches 1, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
# AC6 — no plant: a code-only push and a refs/gov/runs push both land, read equal to expected, matches 0.
git checkout -q --detach "$ss_b"; printf 'echo hi\n' > src/code.sh; git add -A; git commit -q -m "code only"
run_ss_push HEAD:refs/heads/code GOV_SECRET_FIXTURE="$ss_v"
case "$SS_RC|$SS_OUT" in
  "0|"*"value yes · commits 1/1 · blobs 1 · matches 0 · id -"*) ok "TOOL-dWellOiledMachine-17 AC6 a code-only push lands, commits 1/1 and matches 0" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC6 expected a code-only push to land with commits 1/1 and matches 0, got rc $SS_RC: $SS_OUT" ;;
esac
run_ss_push "$(git commit-tree "$ss_tree" -m "gov-beat clean"):refs/gov/runs/fx2" GOV_SECRET_FIXTURE="$ss_v"
case "$SS_RC|$SS_OUT" in
  "0|"*"value yes · commits 1/1 · blobs 0 · matches 0 · id -"*) ok "TOOL-dWellOiledMachine-17 AC6 a clean refs/gov/runs push lands, commits 1/1 and matches 0" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC6 expected a clean refs/gov/runs push to land with commits 1/1, got rc $SS_RC: $SS_OUT" ;;
esac
# AC4 — the two dead probes, and every row anonymous.
git checkout -q --detach "$ss_b"; git commit -q --allow-empty -m "one"; git commit -q --allow-empty -m "two"
run_ss_push HEAD:refs/heads/dead-unset
case "$SS_RC|$SS_TOK|$SS_OUT" in
  0"|"*) bad "TOOL-dWellOiledMachine-17 AC4 an unresolved value LANDED: $SS_OUT" ;;
  *"|secret-value|"*"value no · "*"dead probe"*) ok "TOOL-dWellOiledMachine-17 AC4 an unset value refuses with value no and dead probe" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC4 expected value no and a dead probe, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
"$_rkd_py" -c 'import pathlib, sys
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8"); h = "    \"\"\"The enumerator: the commits one ref update carries, newest first.\"\"\"\n"
assert h in s; p.write_text(s.replace(h, h + "    return []\n", 1), encoding="utf-8", newline="\n")' "$KIT_REL/$RK/secret_scan.py" \
  || bad "TOOL-dWellOiledMachine-17 AC4 the enumerator could not be stubbed"
run_ss_push HEAD:refs/heads/dead-enum GOV_SECRET_FIXTURE="$ss_v"
git checkout -q -- "$KIT_REL/$RK/secret_scan.py"
case "$SS_RC|$SS_TOK|$SS_OUT" in
  0"|"*) bad "TOOL-dWellOiledMachine-17 AC4 a zero read against two expected LANDED: $SS_OUT" ;;
  *"|secret-value|"*"commits 0/2 · "*"dead probe"*) ok "TOOL-dWellOiledMachine-17 AC4 an enumerator reading no commits refuses with commits 0/2 and dead probe" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC4 expected commits 0/2 and a dead probe, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
sed -i 's/secret = "fixture"/secret = "anonymous"/' "$KIT_REL/$RK/points.toml"
run_ss_push HEAD:refs/heads/anon
git checkout -q -- "$KIT_REL/$RK/points.toml"
case "$SS_RC|$SS_OUT" in
  *"matches 0"*) bad "TOOL-dWellOiledMachine-17 AC4 an anonymous row read 0: $SS_OUT" ;;
  "0|"*"value anonymous · "*"matches not applicable"*) ok "TOOL-dWellOiledMachine-17 AC4 an anonymous row reads value anonymous, not applicable, and lands" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC4 expected value anonymous and the push landed, got rc $SS_RC: $SS_OUT" ;;
esac
# AC5 — a generated token shape is reported under the default and refuses nothing; value-gate prints none.
ss_tok=$("$_rkd_py" -c 'import secrets; print("gh" + "p_" + secrets.token_hex(18))')
git checkout -q --detach "$ss_b"; printf 'k=%s\n' "$ss_tok" > src/shape.txt; git add -A; git commit -q -m "a shape"
run_ss_push HEAD:refs/heads/shape GOV_SECRET_FIXTURE="$ss_v"
case "$SS_RC|$SS_OUT" in
  "0|"*"secret-shape — pre-push · github-token 1"*) ok "TOOL-dWellOiledMachine-17 AC5 the default reports github-token 1 and the push lands" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC5 expected the shape line and the push landed, got rc $SS_RC: $SS_OUT" ;;
esac
git checkout -q main
printf '[runtime]\nsecret-home = "env-injected"\nsecret-scan = "value-gate"\n' > .governance/policy.toml
git add -A; git commit -q -m "value-gate"; git push -q --no-verify origin main
printf 'k=%s\n' "$ss_tok" > src/shape.txt; git add -A; git commit -q -m "a shape again"
run_ss_push HEAD:refs/heads/shape-gate GOV_SECRET_FIXTURE="$ss_v"
case "$SS_RC|$SS_OUT" in
  *"secret-shape —"*) bad "TOOL-dWellOiledMachine-17 AC5 value-gate still printed a shape line: $SS_OUT" ;;
  "0|"*"value yes · commits 1/1 · "*"matches 0"*) ok "TOOL-dWellOiledMachine-17 AC5 under value-gate no secret-shape line prints and the value scan still runs" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC5 expected a landed push with no shape line under value-gate, got rc $SS_RC: $SS_OUT" ;;
esac
# AC7 — neither the value nor any encoding of it in the hook's output, the child's lines in it, or the run log.
ss_log="$(git rev-parse --git-common-dir)/runlog/pushes.log"
ss_seen=0
while IFS= read -r ss_e; do
  [ -n "$ss_e" ] || continue
  ss_seen=$(( ss_seen + $(cat "$ss/outputs" "$ss_log" 2>/dev/null | grep -cF -- "$ss_e") ))
done < <("$_rkd_py" -c 'import sys; sys.path.insert(0, sys.argv[1]); import secret_scan; print("\n".join(secret_scan.derive_value_encodings(sys.argv[2])))' "$KIT_REL/$RK" "$ss_v")
case "$ss_seen|$(grep -c 'scan\.1=secret-scan — pre-push' "$ss_log" 2>/dev/null)" in
  "0|0"|"0|") bad "TOOL-dWellOiledMachine-17 AC7 the run log kept no witness line, so its count of 0 measured nothing" ;;
  "0|"*) ok "TOOL-dWellOiledMachine-17 AC7 no output, child line or run log line carries the value or an encoding of it" ;;
  *) bad "TOOL-dWellOiledMachine-17 AC7 the value or an encoding of it appeared $ss_seen time(s) in the output or the run log" ;;
esac

# ---- TOOL-aSingleRefusal-2 AC4 AC5: THE ROUTED COMMITS AT THE PUSH ---------------------------------------
# A fixture carrying the memory-tree kit's python and four routed files on a landed main, pushed with the
# block above's `run_ss_push`. The first `python3` on PATH is a wrapper that answers the resolver's probe with
# its own path and logs each start's last arguments, so a clean push is read as having started no grader, and
# the refused one as having. Red with the hook's block cut, and with its listing limited to the default branch.
# WHAT THIS DOES NOT CHECK: an amend, which takes the path of the first arm.
# TOOL-aSingleRefusal-4: a fix over a limit sits on the landed main, below every pushed commit, so the clean pushes
# start a grader unless the listing leaves out what is published (AC3); red with `--not --remotes` cut. A signed fix
# under log.showSignature is one sha to grade (AC7); red with the pin cut.
# TOOL-aSingleRefusal-5: a script that crashes refuses the push under its own name, and beside a breach under the
# breach's with both reasons (AC4); red with the crash sent to the branch that goes on, and with the breach's name
# dropped. Exit 2 from a stub, a missing kit and a failed listing each land with one line that promises no bar
# (AC5); red with exit 2 sent to the refusal.
# TOOL-aLapsedWaiver-2 AC6 AC7 AC8: every commit that changes a file is graded, whatever its message says, by one start
# for the ref. A commit with no unit and a `Red-fix:` line in its body are refused, red with the `Red-fix:` filter back on
# the listing; one whose change a merge dropped is, red with `--full-history` cut; a claim and a commit that
# changes nothing start no grader. A subject holding 0x1e hides no other commit, red with the log split on that byte
# and its refusal at exit 2; a pathspec mode of git's hides none, red with the four taken out of the hook's `unset`; the
# pushed remote is asked, red with the `env` prefix cut; and what a local main left out is said, red with its case arm cut.
rl_mt=$(resolve_kit_dir "$_rkd_py" memory-tree routed_commits.py "$SRC/$KIT_REL") || exit 2
rl="$tmp/rl"
git init -q --template= --bare "$rl/remote.git"
git init -q --template= "$rl/work"
cd "$rl/work" || exit 2
git config core.hooksPath "$tmp/hooks"
mkdir -p .githooks "$KIT_REL/${rl_mt##*/}" src
cp "$SRC/$rl_mt"/*.py "$KIT_REL/${rl_mt##*/}/"
printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\nROUTED_PATHS="src/"\nROUTED_COMMIT_CUTOFF="2026-01-01"\n' > .memory-tree.conf
# Twenty lines a file: four of them pass the line bound together, and the one a later arm fixes does not
# (TOOL-aLapsedWaiver-1, which dropped the file count this fixture used to break with one line each).
for rl_f in a b c d; do echo 0 > "src/$rl_f.txt"; done
mkdir -p memory/builds/tFix/spec; printf '# TOOL-tFix-1 — one\n' > memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-1.md
echo '[{"name": "leg one"}]' > legs.json; echo 'LEG_MANIFEST="legs.json"' >> .memory-tree.conf
git add -A >/dev/null 2>&1; git commit -q -m base; git branch -M main
for rl_f in a b c d; do printf 'landed\n%.0s' {1..20} > "src/$rl_f.txt"; done; git commit -q -a -m "fix: landed" -m "Red-fix: leg one"
git remote add origin "$rl/remote.git"; git push -q --no-verify origin main
rl_b=$(git rev-parse HEAD)
mkdir "$rl/bin"; printf '#!/usr/bin/env bash\ncase "$*" in *sys.executable*) echo "9.9 $0"; exit ;; esac\nprintf "%%s\\n" "${@: -2}" >> "%s/starts"\nexec "%s" "$@"\n' \
  "$rl" "$_rkd_py" > "$rl/bin/python3"; chmod +x "$rl/bin/python3"
for rl_f in a b c d; do printf '1\n%.0s' {1..20} > "src/$rl_f.txt"; done
git commit -q -a -m "fix: four" -m "Red-fix: leg one"; rl_over=$(git rev-parse HEAD)
git commit -q --allow-empty -m "a commit over it"
for rl_ref in "$rl_over:refs/heads/over" HEAD:refs/heads/below; do
  : > "$rl/starts"
  run_ss_push "$rl_ref" PATH="$rl/bin:$PATH"
  case "$SS_RC|$SS_TOK|$(git ls-remote origin "${rl_ref#*:}")|$(grep -c 'routed_commits\.py' "$rl/starts")|$SS_OUT" in
    [1-9]*"|routed-commits||"[1-9]*"L1 size: 160 line(s) over 4 path(s)"*)
      ok "TOOL-aSingleRefusal-2 AC4 a fix over a limit is refused on ${rl_ref#*:} as routed-commits, and the branch is absent" ;;
    *) bad "TOOL-aSingleRefusal-2 AC4 expected ${rl_ref#*:} refused as routed-commits, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
  esac
done
git checkout -q --detach "$rl_b"; git commit -q --allow-empty -m "clean"
rl_claim=$(git commit-tree "$(git mktree < /dev/null)" -m "a claim" < /dev/null)
for rl_ref in HEAD:refs/heads/clean :refs/heads/clean "$rl_claim:refs/heads/claim"; do
  : > "$rl/starts"
  run_ss_push "$rl_ref" PATH="$rl/bin:$PATH"
  case "$SS_RC|$(grep -c 'routed_commits\.py' "$rl/starts")|$SS_OUT" in
    *"routed-commits"*) bad "TOOL-aSingleRefusal-2 AC5 the push of $rl_ref printed a line of the check: $SS_OUT" ;;
    "0|0|"*) ok "TOOL-aSingleRefusal-2 AC5 the push of $rl_ref, with no file change in it, lands and starts no grader" ;;
    *) bad "TOOL-aSingleRefusal-2 AC5 expected $rl_ref to land with no grader started, got rc $SS_RC: $(<"$rl/starts") $SS_OUT" ;;
  esac
done
# TOOL-aLapsedWaiver-2: a commit naming no unit, below a tip that is good; the same one with its change dropped by a
# merge; and three good commits, graded by one start.
git checkout -q --detach "$rl_b"; echo 1 > src/a.txt; git commit -q -a -m "fix: a"; rl_none=$(git rev-parse HEAD)
echo 2 > src/a.txt; git commit -q -a -m "TOOL-tFix-1: a good tip"; rl_tip=$(git rev-parse HEAD)
git checkout -q --detach "$rl_b"; git merge -q -s ours --no-ff -m "its change dropped" "$rl_none"; rl_drop=$(git rev-parse HEAD)
for rl_ref in "$rl_tip:refs/heads/none" "$rl_drop:refs/heads/drop"; do
  run_ss_push "$rl_ref" PATH="$rl/bin:$PATH"
  case "$SS_RC|$SS_TOK|$(git ls-remote origin "${rl_ref#*:}")|$SS_OUT" in
    [1-9]*"|routed-commits||"*"${rl_none:0:8} fix: a — no unit id — names no unit"*"gov_record.py new spec"*)
      ok "TOOL-aLapsedWaiver-2 AC6 a commit naming no unit is refused on ${rl_ref#*:}, named with its way out, and the branch is absent" ;;
    *) bad "TOOL-aLapsedWaiver-2 AC6 expected ${rl_ref#*:} refused over ${rl_none:0:8}, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
  esac
done
git checkout -q --detach "$rl_b"; for rl_f in 1 2 3; do echo "$rl_f" > src/a.txt; git commit -q -a -m "TOOL-tFix-1: $rl_f"; done
: > "$rl/starts"
run_ss_push HEAD:refs/heads/good PATH="$rl/bin:$PATH"
case "$SS_RC|$(git ls-remote origin refs/heads/good | cut -f1)|$(grep -c -e '--grade-commits' "$rl/starts")" in
  "0|$(git rev-parse HEAD)|1") ok "TOOL-aLapsedWaiver-2 AC7 three good commits are graded by one start, and the push lands" ;;
  *) bad "TOOL-aLapsedWaiver-2 AC7 expected three good commits to land by one start, got rc $SS_RC: $(<"$rl/starts") $SS_OUT" ;;
esac
# A subject holding the byte 0x1e above the fix over a limit, and a pathspec mode of git's own handed to the hook.
git checkout -q --detach "$rl_over"; echo 1 > note.txt; git add note.txt; git commit -q -m $'docs: a \036 b'
run_ss_push HEAD:refs/heads/odd PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/odd)|$SS_OUT" in
  [1-9]*"|routed-commits||"*"${rl_over:0:8} fix: four — L1 size: "*) ok "TOOL-aLapsedWaiver-2 S5 a subject holding 0x1e does not switch the check off for the bad commit beside it" ;;
  *) bad "TOOL-aLapsedWaiver-2 S5 expected ${rl_over:0:8} refused beside a subject holding 0x1e, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
run_ss_push "$rl_none:refs/heads/literal" PATH="$rl/bin:$PATH" GIT_LITERAL_PATHSPECS=1
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/literal)|$SS_OUT" in
  [1-9]*"|routed-commits||"*"${rl_none:0:8} fix: a — no unit id"*) ok "TOOL-aLapsedWaiver-2 S5 under GIT_LITERAL_PATHSPECS=1 a bad commit is listed and refused" ;;
  *) bad "TOOL-aLapsedWaiver-2 S5 expected ${rl_none:0:8} refused under GIT_LITERAL_PATHSPECS=1, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
# The remote the push goes to is the one asked: with two of them and HEAD detached the ladder alone chooses none, and
# the local main, which holds the bad commit here, would leave it out. Then the line that says what a local main left out.
git remote add up "$rl/remote.git"; git branch -q -f main "$rl_none"; git checkout -q --detach "$rl_none"
run_ss_push HEAD:refs/heads/asked PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/asked)|$SS_OUT" in
  [1-9]*"|routed-commits||"*"${rl_none:0:8} fix: a — no unit id"*) ok "TOOL-aLapsedWaiver-2 S5 of two remotes the one the push goes to says what has landed" ;;
  *) bad "TOOL-aLapsedWaiver-2 S5 expected ${rl_none:0:8} refused with two remotes and HEAD detached, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
git remote remove up; git for-each-ref --format='delete %(refname)' refs/remotes | git update-ref --stdin
echo 7 > src/a.txt; git commit -q -a -m "TOOL-tFix-1: on it"
run_ss_push HEAD:refs/heads/left PATH="$rl/bin:$PATH"
case "$SS_RC|$(git ls-remote origin refs/heads/left | cut -f1)|$SS_OUT" in
  "0|$(git rev-parse HEAD)|"*"push · 1 commit(s) graded · 3 left out, on refs/heads/main"*) ok "TOOL-aLapsedWaiver-2 AC11 a push that leaves out what the local main holds says how many and why" ;;
  *) bad "TOOL-aLapsedWaiver-2 AC11 expected the push to land and say what it left out, got rc $SS_RC: $SS_OUT" ;;
esac
git push -q --no-verify origin :refs/heads/left; git branch -q -f main "$rl_b"; git fetch -q origin
git checkout -q --detach "$rl_b"
# The signer is a stub that prints one line, so no arm starts a real one or makes a key ring.
printf '#!/usr/bin/env bash\necho "signed by nobody" >&2\n' > "$rl/bin/signer"; chmod +x "$rl/bin/signer"
git config gpg.program "$rl/bin/signer"; git config log.showSignature true
echo 3 > src/a.txt; git commit -q -a -m "fix: one" -m "Red-fix: leg one"
rl_signed=$(git cat-file commit HEAD | sed 's/^committer .*/&\ngpgsig -----BEGIN PGP SIGNATURE-----\n \n iQstub\n -----END PGP SIGNATURE-----/' | git hash-object -t commit -w --stdin)
: > "$rl/starts"
run_ss_push "$rl_signed:refs/heads/signed" PATH="$rl/bin:$PATH"
case "$SS_RC|$(git ls-remote origin refs/heads/signed | cut -f1)|$(grep -c -e '--grade-commits' "$rl/starts")|$(git log -1 --format=%H "$rl_signed" 2>&1 | grep -c 'signed by nobody')|$SS_OUT" in
  *"did NOT run for"*) bad "TOOL-aSingleRefusal-4 AC7 a word of the signer was graded as a commit: $SS_OUT" ;;
  "0|$rl_signed|1|1|"*) ok "TOOL-aSingleRefusal-4 AC7 under log.showSignature a signed fix inside the limits is graded once, and the push lands" ;;
  *) bad "TOOL-aSingleRefusal-4 AC7 expected the signed fix graded once and the push landed, got rc $SS_RC: $(<"$rl/starts") $SS_OUT" ;;
esac
git config --unset log.showSignature
rl_line="the routed-commits check did NOT run.*; a bar grades it only on a push to the default branch, and on any other it goes out ungraded\.$"
echo 4 > src/a.txt; git commit -q -a -m "fix: in the body" -m "Red-fix: leg one" -m "The last paragraph."; rl_body=$(git rev-parse HEAD)
run_ss_push "$rl_body:refs/heads/body" PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/body)|$SS_OUT" in
  [1-9]*"|routed-commits||"*"${rl_body:0:8} fix: in the body — no unit id — names no unit"*) ok "TOOL-aLapsedWaiver-2 AC6 a Red-fix: line in the body is no trailer, so its commit names no unit and the push is refused" ;;
  *) bad "TOOL-aLapsedWaiver-2 AC6 expected a Red-fix: line in the body to be refused, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
echo "raise ImportError('x')" > "$KIT_REL/${rl_mt##*/}/routed_commits.py"
git checkout -q --detach "$rl_over"; git commit -q --amend -m "fix: four, crashed" -m "Red-fix: leg one"; rl_crash=$(git rev-parse HEAD)
run_ss_push HEAD:refs/heads/crash PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/crash)|$SS_OUT" in
  *"breaks a rule of routed_commits.py"*) bad "TOOL-aSingleRefusal-5 AC4 a crash was read as a breach: $SS_OUT" ;;
  [1-9]*"|routed-commits-unjudged||"*"ImportError: x"*"could not judge ${rl_crash:0:8} (exit 1)"*)
    ok "TOOL-aSingleRefusal-5 AC4 a check that crashes prints its traceback and refuses the push as routed-commits-unjudged" ;;
  *) bad "TOOL-aSingleRefusal-5 AC4 expected a crashed check to refuse the push, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
printf "import sys\nif sys.argv[-1] == '%s': raise ImportError('x')\nprint('routed-commits FAILED')\nsys.exit(1)\n" "$rl_crash" > "$KIT_REL/${rl_mt##*/}/routed_commits.py"
echo 5 > src/a.txt; git commit -q -m "fix: beside it" -m "Red-fix: leg one" -- src/a.txt   # the stubbed kit stays out of it
git branch -q rl-beside; git branch -q rl-crash "$rl_crash"   # two refs of one push: a finding on one, a crash on the other
run_ss_push 'refs/heads/rl-*:refs/heads/rl-*' PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin 'refs/heads/rl-*')|$SS_OUT" in
  [1-9]*"|routed-commits||"*"could not judge ${rl_crash:0:8} (exit 1), which"*"breaks a rule of routed_commits.py"*)
    ok "TOOL-aSingleRefusal-5 AC4 a crash beside a breach prints both reasons and refuses the push as routed-commits" ;;
  *) bad "TOOL-aSingleRefusal-5 AC4 expected both reasons and routed-commits, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
# The exit 3 of a listed commit that cannot be read refuses the push; red with the hook's `2:*` widened to `[23]:*`.
echo 'import sys; print("a commit does not read"); sys.exit(3)' > "$KIT_REL/${rl_mt##*/}/routed_commits.py"
run_ss_push "$rl_none:refs/heads/unread" PATH="$rl/bin:$PATH"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/unread)|$SS_OUT" in
  [1-9]*"|routed-commits-unjudged||"*"a commit does not read"*"could not judge ${rl_none:0:8} (exit 3)"*"or the commit it names"*)
    ok "TOOL-aLapsedWaiver-2 S5 a verb that exits 3 refuses the push as routed-commits-unjudged, and the branch is absent" ;;
  *) bad "TOOL-aLapsedWaiver-2 S5 expected the exit 3 to refuse the push, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
echo 'import sys; sys.exit(2)' > "$KIT_REL/${rl_mt##*/}/routed_commits.py"
run_ss_push "$rl_over:refs/heads/over" PATH="$rl/bin:$PATH"
case "$SS_RC|$(git ls-remote origin refs/heads/over | cut -f1)|$(grep -c "$rl_line" <<< "$SS_OUT")" in
  "0|$rl_over|1") ok "TOOL-aSingleRefusal-2 AC5 a verb that exits 2 is one line, and the push lands" ;;
  *) bad "TOOL-aSingleRefusal-2 AC5 expected the push to land with one NOT checked line, got rc $SS_RC: $SS_OUT" ;;
esac
git checkout -q --detach "$rl_over"; git commit -q --amend -m "fix: four again" -m "Red-fix: leg one"
rm -r "${KIT_REL:?}/${rl_mt##*/}"
run_ss_push HEAD:refs/heads/again
case "$SS_RC|$(grep -c "$rl_line" <<< "$SS_OUT")|$SS_OUT" in
  "0|1|"*"no memory-tree kit under"*) ok "TOOL-aSingleRefusal-2 AC5 a kit that is gone is one line, and the push lands" ;;
  *) bad "TOOL-aSingleRefusal-2 AC5 expected the push to land over a missing kit, got rc $SS_RC: $SS_OUT" ;;
esac
SS_OUT=$(bash "$tmp/hooks/pre-push" origin "$rl/remote.git" <<< "refs/heads/x ${rl_b//?/1} refs/heads/x ${rl_b//?/0}" 2>&1); SS_RC=$?
case "$SS_RC|$(grep -c "$rl_line" <<< "$SS_OUT")|$SS_OUT" in
  "0|1|"*"git log could not list what this push publishes (exit 128)"*) ok "TOOL-aSingleRefusal-2 AC5 a listing that fails is one line, and no refusal" ;;
  *) bad "TOOL-aSingleRefusal-2 AC5 expected a failed listing to be one line, got rc $SS_RC: $SS_OUT" ;;
esac

# ---- TOOL-aProppedDoor-5: A COMMIT MADE WITH NO LIVE RUN IS REFUSED AT THE PUSH, whatever its hook did, by the unattended
# ---- kit's own `--check-pushed`, copied in. A spec with no run is refused as `work-unrecorded` and the branch is absent; the
# ---- same spec under a live RUN.md is pushed, a later commit that ends the run beside it; with the key blank no
# ---- driver starts; and a driver that exits 2, or an older one that refuses the verb with exit 1, is one line and the
# ---- push lands. Red with the hook's block cut, and with an exit 1 that names no check 123 taken for a finding.
# ---- WHAT IT DOES NOT CHECK: the rule itself, which the driver's own suite grades.
wu_un=$(resolve_kit_dir "$_rkd_py" unattended unattended.sh "$SRC/$KIT_REL") || exit 2
wu="$tmp/wu"; wu_b=memory/builds/tWork
git init -q --template= --bare "$wu/remote.git"
git init -q --template= "$wu/work"
cd "$wu/work" || exit 2
git config core.hooksPath "$tmp/hooks"
mkdir -p .githooks "$KIT_REL/${wu_un##*/}" "$wu_b"
cp "$SRC/$wu_un"/*.sh "$SRC/$wu_un"/*.py "$KIT_REL/${wu_un##*/}/"
printf 'GOV_KITROOT=%s\n' "$KIT_REL" > .githooks/gate-env.sh
printf 'MEMORY_ROOT=memory\nRUN_RECORD_CUTOFF="2026-12-01"\n' > .unattended.conf
printf -- '---\nslug: tWork\nopened: 2026-12-20\n---\n' > "$wu_b/README.md"
git add -A >/dev/null 2>&1; git commit -q -m base; git branch -M main
git remote add origin "$wu/remote.git"; git push -q --no-verify origin main
wu_0=$(git rev-parse HEAD)
mkdir "$wu_b/spec"; echo 1 > "$wu_b/spec/s.md"; git add -A; git commit -q -m "records(TOOL-tWork-1): the spec"; wu_bad=$(git rev-parse HEAD)
git checkout -q --detach "$wu_0"; printf '## Run facts\nphase: RUNNING\nbase: aaaa\n' > "$wu_b/RUN.md"; git add -A; git commit -q -m "records(tWork): the run"
mkdir -p "$wu_b/spec"; echo 1 > "$wu_b/spec/s.md"; git add -A; git commit -q -m "records(TOOL-tWork-1): the spec"
printf '## Run facts\nphase: ABORTED\nbase: aaaa\n' > "$wu_b/RUN.md"; git add -A; git commit -q -m "records(tWork): the run ends"; wu_good=$(git rev-parse HEAD)
run_ss_push "$wu_bad:refs/heads/bad"
case "$SS_RC|$SS_TOK|$(git ls-remote origin refs/heads/bad)|$SS_OUT" in
  [1-9]*"|work-unrecorded||"*"UNATTENDED check 123 FAILED"*"${wu_bad:0:8}: tWork, none, $wu_b/spec/s.md: a new file under spec/"*"no run of it was live"*)
    ok "TOOL-aProppedDoor-5 AC5 a spec committed with no run is refused as work-unrecorded, and the branch is absent" ;;
  *) bad "TOOL-aProppedDoor-5 AC5 expected the push refused as work-unrecorded, got rc $SS_RC token '$SS_TOK': $SS_OUT" ;;
esac
run_ss_push "$wu_good:refs/heads/good"
case "$SS_RC|$(git ls-remote origin refs/heads/good | cut -f1)|$SS_OUT" in
  *"live run"*) bad "TOOL-aProppedDoor-5 AC5 the push of work done under a live run printed a line of the check: $SS_OUT" ;;
  "0|$wu_good|"*) ok "TOOL-aProppedDoor-5 AC5 the same spec under a live run is pushed, the run ended since" ;;
  *) bad "TOOL-aProppedDoor-5 AC5 expected work done under a live run to be pushed, got rc $SS_RC: $SS_OUT" ;;
esac
for wu_c in 2 1; do   # a driver that is misconfigured, then one that knows no such verb
  printf 'echo "UNATTENDED check 14 FAILED"\nexit %s\n' "$wu_c" > "$KIT_REL/${wu_un##*/}/unattended.sh"
  run_ss_push "$wu_bad:refs/heads/exit$wu_c"
  case "$SS_RC|$(git ls-remote origin "refs/heads/exit$wu_c" | cut -f1)|$(grep -c "has a live run was NOT judged (exit $wu_c)" <<< "$SS_OUT")" in
    "0|$wu_bad|1") ok "TOOL-aProppedDoor-5 a driver that exits $wu_c with no finding is one line, and the push lands" ;;
    *) bad "TOOL-aProppedDoor-5 expected the push to land over a driver's exit $wu_c, got rc $SS_RC: $SS_OUT" ;;
  esac
  git push -q --no-verify origin ":refs/heads/exit$wu_c"
done
printf ': > "%s/started"\n' "$wu" > "$KIT_REL/${wu_un##*/}/unattended.sh"; echo 'RUN_RECORD_CUTOFF=""' >> .unattended.conf
run_ss_push "$wu_bad:refs/heads/blank"
case "$SS_RC|$(git ls-remote origin refs/heads/blank | cut -f1)|$([ -e "$wu/started" ] && echo started)" in
  "0|$wu_bad|") ok "TOOL-aProppedDoor-5 with the key blank the push starts no driver" ;;
  *) bad "TOOL-aProppedDoor-5 expected a blank key to start no driver, got rc $SS_RC: $SS_OUT" ;;
esac

[ "$fail" = 0 ] && { echo "pre-push.test: all cases ok"; exit 0; } || { echo "pre-push.test: FAILURES"; exit 1; }
