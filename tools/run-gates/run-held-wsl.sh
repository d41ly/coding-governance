#!/usr/bin/env bash
# run-held-wsl.sh — the held self-test tier split in two: the Linux-safe legs in WSL2 from a mirror on
# WSL's own ext4 disk, the declared Windows-only legs natively, one combined verdict. TOOL-aSparedSpawn-5.
#
#   bash <prefix>/run-gates/run-held-wsl.sh            # one combined run; held-green once parity holds
#   bash <prefix>/run-gates/run-held-wsl.sh --paired   # the WSL legs on BOTH hosts; records parity only
#   bash <prefix>/run-gates/run-held-wsl.sh --setup    # clone this node's WSL mirror, once
#   bash <prefix>/run-gates/run-held-wsl.sh --native   # this host's own half, on any host a platform runner's row names
#
# Three internal modes. The runner row `linux` reaches the first by its `launch`, the others are reached through the modes above:
#   --bar                     the plain bar in the WSL mirror at HEAD, less the leg `platform matrix` that asks for it
#   --half <S> <tree> <out> [bar]   the WSL half, or the plain bar, run INSIDE WSL from the worktree at S
#   --leg <argv…>             every partition row's leg: GATE_LEGS unset, then exec. Its second
#                             caller is the pass-leg adapter, pass-legs.sh, for each declared row
#
# Exit: the combiner's. 0 GREEN, 1 RED, 2 REFUSED, 3 TREE MOVED, 4 HOST; 77 before any half when a
# held leg lacks the owner's opt-in under an agent (TOOL-aWarnedSuite-2 S9, help/slow-suites.md).
# `--native` and `--bar` exit by the one verdict they record: 0 GREEN, 1 RED, 2 none reached, 3 and 4 as above.
#
# EACH HALF'S VERDICT IS FILED FOR ITS PLATFORM (DEPL-dShippedRelease-26), by `held_halves.py --record`, a red one too, under
# `<git-common-dir>/platform-verdict/<sha>/<platform>`, where `platform_matrix.py verify` reads it. `--native` runs in a scratch
# clone as the Windows half does, never in this worktree: a partition's green in this clone's git dir would read as a whole bar's.
# `--bar` runs no held suite, so the owner's opt-in is not asked for it.
#
# THE HOST is resolved by `held_halves.py --host`, never typed here: a node's distro and mirror from
# `<git-common-dir>/gate-wsl.conf`, else WSL's default distro and the shared default mirror in
# `.githooks/gate-env.sh`, each printed with its source on every run.
#
# EACH HALF IS AN ORDINARY RUNNER INVOCATION over a partition manifest through `GATE_LEGS`, with
# `GATE_FULL=1 GATE_SELFTESTS=1`, in a tree whose git dir no boundary reads: the Windows half in a
# scratch `git clone --local` of S, the WSL half in a detached worktree of the mirror. So neither half
# can write this clone's `gate-full-green`, and only the combiner writes `held-green` here.
#
# WSL NEVER WRITES THE WINDOWS `.git`. The mirror's remote `win` is a FETCH source only, every
# `wsl.exe` runs with `WSLENV` empty so no `GIT_DIR` crosses, and MSYS path conversion is off for
# those calls so a Linux path reaches WSL as written.
#
# WHAT THIS DOES NOT CHECK. It does not prove a WSL green means what a Windows green means — the
# paired runs and the combiner's parity record do that, for the legs both hosts ran. It does not set
# up a node: `--setup` clones, and a distro, a writable mirror parent and git's ownership rules for
# `/mnt/c` are the owner's to provide. No boundary reads `held-green`.
set -u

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

# THE LEG SHIM, first and cheap: the runner exports GATE_LEGS to every leg, and both canaries read it
# as their subject, so a leg of a partition must not inherit the partition. The runner maps a python
# launcher at argv[0] to its resolved one, and argv[0] is now `bash`, so the shim maps it instead.
if [ "${1:-}" = --leg ]; then
  shift
  unset GATE_LEGS
  case "${1:-}" in
    python|python3) PYBIN=$(resolve_python) || exit 127; set -- "$PYBIN" "${@:2}" ;;
  esac
  exec "$@"
fi

print_refusal() { echo "run-held-wsl: REFUSED — $*" >&2; exit 2; }

# The remote --setup names as the mirror's hosted origin, by the lander's ladder: a literal remote
# name is what the remote-literals gate bans in kit code.
# >>> remote_ladder_sh -- canonical copy: resolve-remote.sh in the gov lib dir (byte-identical; gated)
# resolve_remote_sh -> RR_REMOTE RR_BRANCH RR_OBSERVED RR_WHY, rc 0; rc 1 with RR_WHY on a refusal.
# The ladder, row for row, is resolve_remote.py in the gov lib dir: GOV_REMOTE, else the current
# branch remote unless it is ".", else the ONLY remote; several and none chosen, or a name that is
# no remote here, refuses naming GOV_REMOTE; no remote at all is RR_REMOTE="" and rc 0. RR_OBSERVED
# is what <remote>/HEAD names; RR_BRANCH is GOV_DEFAULT_BRANCH, else RR_OBSERVED. Fetches nothing.
# RR_GIT names the git command, so a caller holding a pinned wrapper function passes it.
read_landing_sh() { # <rev> -> rc 0 and RR_LANDING, the branch .governance/landing-branch names at <rev>, empty where it holds no file
  # rc 1 on a refusal, RR_LANDING empty and the reason in RR_WHY. A failed read is never "no file", and a
  # refusal never prints the content.
  local _rl_git=${RR_GIT:-git} _rl_row _rl_oid _rl_text _rl_eol _rl_at=".governance/landing-branch at $1"
  RR_LANDING=""; RR_WHY="$_rl_at cannot be read in this clone. Fetch that commit first."
  # --full-tree: without it the path is taken from the current directory, and a subdirectory reads "no file".
  _rl_row=$("$_rl_git" ls-tree --full-tree "$1" -- .governance/landing-branch 2>/dev/null) || return 1
  [ -n "$_rl_row" ] || { RR_WHY=""; return 0; }
  case "$_rl_row" in
    100*" blob "*)
      _rl_oid=${_rl_row#* blob }; _rl_oid=${_rl_oid%%[[:space:]]*}; _rl_text=""
      # Bash drops a NUL byte from what it captures, so one is counted first, and leaves the text empty to be refused.
      if [ "$("$_rl_git" cat-file blob "$_rl_oid" 2>/dev/null | tr -dc "\\0" | wc -c)" -eq 0 ]; then
        _rl_text=$("$_rl_git" cat-file blob "$_rl_oid" 2>/dev/null) || return 1
      fi ;;
    *) _rl_text="" ;;
  esac
  printf -v _rl_eol "\r\n"
  _rl_text=${_rl_text%"${_rl_text##*[!"$_rl_eol"]}"}
  # The comparison matters: check-ref-format expands @{-1} to another branch and exits 0.
  if [ -z "$_rl_text" ] || [ "$("$_rl_git" check-ref-format --branch "$_rl_text" 2>/dev/null)" != "$_rl_text" ]; then
    RR_WHY="$_rl_at does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches."
    return 1
  fi
  RR_LANDING=$_rl_text; RR_WHY=""
}
resolve_remote_sh() {
  local _rr_git=${RR_GIT:-git} _rr_names _rr_n _rr_list _rr_cur _rr_where _rr_how=GOV_REMOTE _rr_head _rr_bad
  RR_REMOTE=${GOV_REMOTE:-}; RR_BRANCH=""; RR_OBSERVED=""; RR_HEAD=""; RR_LANDING=""; RR_WHY=""
  _rr_names=$("$_rr_git" remote 2>/dev/null) || _rr_names=""
  _rr_n=$(printf "%s" "$_rr_names" | grep -c . || true)
  _rr_list=$(printf "%s" "$_rr_names" | tr "\n" " ")
  [ -n "$_rr_list" ] || _rr_list=none
  # FULL refs, never `--short`: a tag or branch sharing the name makes the short form ambiguous.
  _rr_cur=$("$_rr_git" symbolic-ref --quiet HEAD 2>/dev/null) || _rr_cur=""
  case "$_rr_cur" in refs/heads/?*) _rr_cur=${_rr_cur#refs/heads/} ;; *) _rr_cur="" ;; esac
  if [ -z "$RR_REMOTE" ] && [ -n "$_rr_cur" ]; then
    RR_REMOTE=$("$_rr_git" config "branch.$_rr_cur.remote" 2>/dev/null) || RR_REMOTE=""
    _rr_how="branch.$_rr_cur.remote"
    [ "$RR_REMOTE" != . ] || RR_REMOTE=""
  fi
  if [ -z "$RR_REMOTE" ] && [ "$_rr_n" -eq 1 ]; then RR_REMOTE=$_rr_names; fi
  if [ -z "$RR_REMOTE" ] && [ "$_rr_n" -gt 1 ]; then
    _rr_where="a detached HEAD"; [ -z "$_rr_cur" ] || _rr_where="branch $_rr_cur"
    RR_WHY="cannot choose a remote: GOV_REMOTE is unset, $_rr_where has no configured remote, and this repository has $_rr_n remotes ($_rr_list). Name it: export GOV_REMOTE=<remote>."
    return 1
  fi
  # A name holding whitespace is no remote: `grep -F` would split it into several patterns.
  case "$RR_REMOTE" in *[[:space:]]*) _rr_bad=1 ;; *) _rr_bad=0 ;; esac
  if [ -n "$RR_REMOTE" ] && { [ "$_rr_bad" = 1 ] || ! printf "%s\n" "$_rr_names" | grep -qxF -- "$RR_REMOTE"; }; then
    RR_WHY="$_rr_how names $RR_REMOTE, which is no remote of this repository ($_rr_list). Name one that is: export GOV_REMOTE=<remote>."
    RR_REMOTE=""
    return 1
  fi
  if [ -n "$RR_REMOTE" ]; then
    _rr_head=$("$_rr_git" symbolic-ref --quiet "refs/remotes/$RR_REMOTE/HEAD" 2>/dev/null) || _rr_head=""
    # RR_HEAD is the tracking ref <remote>/HEAD names, a declaration there or not, for a caller that fetches it.
    case "$_rr_head" in "refs/remotes/$RR_REMOTE"/?*) RR_HEAD=$_rr_head; RR_OBSERVED=${_rr_head#"refs/remotes/$RR_REMOTE"/} ;; esac
  fi
  # THE ONE HOP: the branch .governance/landing-branch names at that ref is the observed one in its place, and
  # RR_LANDING is it, else empty. The copy of the file on the named branch is never read.
  if [ -n "$RR_OBSERVED" ]; then
    if read_landing_sh "$_rr_head"; then
      if [ -n "$RR_LANDING" ] && ! "$_rr_git" rev-parse --verify --quiet "refs/remotes/$RR_REMOTE/$RR_LANDING^{commit}" >/dev/null 2>&1; then
        RR_WHY=".governance/landing-branch at $_rr_head names $RR_LANDING, and this clone holds no refs/remotes/$RR_REMOTE/$RR_LANDING. Fetch it: git fetch $RR_REMOTE +refs/heads/$RR_LANDING:refs/remotes/$RR_REMOTE/$RR_LANDING."
      fi
      RR_OBSERVED=${RR_LANDING:-$RR_OBSERVED}
    elif ! "$_rr_git" rev-parse --verify --quiet "$_rr_head^{commit}" >/dev/null 2>&1; then
      RR_WHY=""   # a default branch this clone never fetched declares nothing here, and its readers say the ref is missing
    fi
    if [ -n "$RR_WHY" ]; then RR_REMOTE=""; RR_OBSERVED=""; RR_LANDING=""; return 1; fi
  fi
  RR_BRANCH=${GOV_DEFAULT_BRANCH:-$RR_OBSERVED}
  return 0
}
# <<< remote_ladder_sh

KITDIR=$(cd "$(dirname "$0")" && pwd) || print_refusal "cannot resolve this script's directory"
KITREL=$(unset GIT_DIR GIT_WORK_TREE; cd "$KITDIR" && git rev-parse --show-prefix 2>/dev/null) \
  || print_refusal "this script's directory $KITDIR is not inside a git work tree"
KITREL=${KITREL%/}
[ -n "$KITREL" ] || print_refusal "this script sits at its repository's root, so no kit path derives"
MANIFEST_REL="$(dirname "$KITREL")/gate-legs.json"

# One half: partition, run, collect. The run record is copied out of the half's own git dir, so the
# combiner never reads a git dir it did not ask about.
run_half() { # <host> <tree> <half dir> <partition half> <run id>
  local host=$1 tree=$2 hd=$3 part=$4 id=$5 full=1 kind=held s gd rc
  [ "$part" != bar ] || { full=""; kind=bar; }
  mkdir -p "$hd" || return 2
  s=$EPOCHSECONDS
  ( cd "$tree" && "$PYBIN" "$KITREL/held_halves.py" --partition --half "$part" --out "$hd/partition.json" ) \
    > "$hd/partition.log" 2>&1 || { cat "$hd/partition.log" >&2; return 2; }
  # The whole manifest holds the currency leg, which grades a record that this tree's own clone keeps. It has none for this commit
  # until something measures it. No exit of the measure ends the half: the leg grades what it left.
  if [ "$kind" = bar ] && [ -f "$tree/$KITREL/check_currency.py" ]; then
    ( cd "$tree" && unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE \
        && "$PYBIN" "$KITREL/check_currency.py" measure --record-only ) > "$hd/currency.log" 2>&1 < /dev/null || :
  fi
  ( cd "$tree" && unset GATE_REUSE GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE \
      && GOV_PYTHON=$PYBIN GATE_LEGS="$hd/partition.json" GATE_FULL=$full GATE_SELFTESTS=$full GATE_RUN_ID="$id" \
         bash "$KITREL/run-gates.sh" ) > "$hd/stdout" 2> "$hd/stderr" < /dev/null
  rc=$?
  gd=$(git -C "$tree" rev-parse --absolute-git-dir 2>/dev/null) || gd=""
  [ -n "$gd" ] && cp "$gd/gate-run/$id/verdict" "$gd/gate-run/$id/header" "$hd/" 2>/dev/null
  printf 'host\t%s\nrun_id\t%s\nkind\t%s\nsha\t%s\nmanifest_blob\t%s\nwall_s\t%s\nrunner_rc\t%s\n' \
    "$host" "$id" "$kind" "$(git -C "$tree" rev-parse HEAD 2>/dev/null)" \
    "$(git -C "$tree" rev-parse "HEAD:$MANIFEST_REL" 2>/dev/null)" "$((EPOCHSECONDS - s))" "$rc" > "$hd/meta"
  return 0
}

# The verdict of one half, filed for the platform whose runner row names it. Its exit is the verdict's.
write_platform_record() { # <partition half> <half dir>
  "$PYBIN" "$KITDIR/held_halves.py" --record --half "$1" --dir "$2" --root "$ROOT"
}

# ---- THE WSL HALF, inside WSL ---------------------------------------------------------------------
if [ "${1:-}" = --half ]; then
  { [ "$#" = 4 ] || { [ "$#" = 5 ] && [ "$5" = bar ]; }; } || print_refusal "--half takes <S> <tree> <out>, then bar or nothing"
  S=$2 TREE=$3 OUT=$4
  case "$TREE" in /mnt/*) print_refusal "the half's tree $TREE is on a Windows drive, not WSL's ext4 disk" ;; esac
  # S8: no Windows binary on PATH, scratch on the mirror's own filesystem, no git location inherited.
  _p=""; IFS=: read -ra _parts <<<"$PATH"
  for _d in "${_parts[@]}"; do case "$_d" in /mnt/*) ;; *) _p="${_p:+$_p:}$_d" ;; esac; done
  export PATH=$_p
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE GATE_LEGS GATE_REUSE
  export TMPDIR="$TREE.tmp"; mkdir -p "$TMPDIR" || print_refusal "cannot create $TMPDIR"
  if command -v tasklist.exe >/dev/null 2>&1; then print_refusal "a Windows binary is still reachable on PATH"; fi
  [ "$(git -C "$TREE" rev-parse HEAD 2>/dev/null)" = "$S" ] || print_refusal "the worktree $TREE is not at $S"
  PYBIN=$(resolve_python) || print_refusal "no usable python inside WSL"
  run_half wsl "$TREE" "$OUT" "${5:-wsl}" "held-wsl-${TREE##*/}"
  exit $?
fi

# ---- THE WINDOWS SIDE, and --native on any host a runner row names ---------------------------------
MODE=run
case "${1:-}" in
  "") ;;
  --paired) MODE=paired ;;
  --setup) MODE=setup ;;
  --native) MODE=native ;;
  --bar) MODE=bar ;;
  *) print_refusal "unknown argument '${1}'; the modes are --paired, --setup, --native and --bar, or none" ;;
esac
UNAME=$(uname -s)
case "$MODE:$UNAME" in
  native:*|*:MINGW*|*:MSYS*|*:CYGWIN*) ;;
  *) print_refusal "run this from the Windows side; elsewhere --native runs this host's own half, and inside WSL only --half and --leg apply" ;;
esac
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || print_refusal "not inside a git work tree"
cd "$ROOT" || exit 2
if [ "$MODE" = native ]; then
  PYBIN=$(resolve_python) || print_refusal "no usable python"
  # The row's name and its half; a host no row names is the reader's own refusal, printed with the rows.
  NATIVE=$("$PYBIN" "$KITDIR/platform_matrix.py" rows --host "$UNAME") || exit 2
  NATIVE=${NATIVE%$'\r'}
fi

# ---- THE OWNER'S OPT-IN, BEFORE ANY MIRROR, CLONE OR HALF (TOOL-aWarnedSuite-2 S9) ---------------
# The Windows half runs in a clone, whose git dir holds no grant, and the WSL half sees no CLAUDECODE
# at all, so a block inside either half could never refuse. Under an agent (`CLAUDECODE` set), in the
# run, paired and native modes, each held leg whose script carries the opt-in block is asked HERE, once per
# distinct script, in a subshell because the block exits 77 to refuse; any refusal refuses the whole
# run with 77. It sits before the dirty-tree refusal, so a probe in a dirty fixture can see it and a
# broken check falls to that refusal rather than to a run. With every carrier admitted it clears
# CLAUDECODE and the halves run as before. --leg, --half, --setup and --bar never reach it.
# The block, INLINED byte-identically from the canonical copy named on its marker line and gated by
# the resolve-python self-test.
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
if [ "$MODE" != setup ] && [ "$MODE" != bar ] && [ -n "${CLAUDECODE:-}" ]; then
  _oi_py=$(resolve_python) || print_refusal "no usable python to read the held legs for the owner's opt-in"
  case "$KITREL" in */*) _oi_tr=${KITREL%/*} ;; *) _oi_tr=. ;; esac
  mapfile -t _oi_legs < <("$_oi_py" - "$MANIFEST_REL" "$_oi_tr" <<'PY'
import json, sys
sys.stdout.reconfigure(newline="")
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token
troot = sys.argv[2]
for leg in json.load(open(sys.argv[1], encoding="utf-8")):
    if leg.get("subject") == "kit" or leg.get("chunk") == "selftests":
        w = next((a for a in leg.get("argv") or [] if "/" in a), "")
        if w:
            print(resolve_prefix_token(w, troot))
PY
)
  _oi_cr=()
  [ "${#_oi_legs[@]}" -eq 0 ] || mapfile -t _oi_cr < <(git grep -l -E '^# >>> (check_suite_grant|suite_grant_py) ' -- "${_oi_legs[@]}" 2>/dev/null)
  declare -A _oi_refused=()
  for _oi_c in "${_oi_cr[@]}"; do
    ( check_suite_grant "${_oi_c##*/}" "a held leg of the WSL run" ) || _oi_refused[$_oi_c]=1
  done
  if [ "${#_oi_refused[@]}" -gt 0 ]; then
    _oi_k=0
    for _oi_c in "${_oi_legs[@]}"; do [ -z "${_oi_refused[$_oi_c]+x}" ] || _oi_k=$((_oi_k + 1)); done
    echo "run-held-wsl: $_oi_k held leg(s) lack the owner's opt-in, so neither half runs"
    exit 77
  fi
  unset CLAUDECODE _oi_py _oi_tr _oi_legs _oi_cr _oi_refused _oi_c
fi
# AC6: a dirty tree refuses before anything else, because WSL sees committed objects only.
[ "$MODE" = setup ] || [ -z "$(git status --porcelain 2>/dev/null)" ] \
  || print_refusal "the tree is dirty, and a half can only see committed objects"
PYBIN=$(resolve_python) || print_refusal "no usable python"
S=$(git rev-parse HEAD) || exit 2
COMMON=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || print_refusal "no git common dir"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)-$$"
add_scratch_clone() { # the tree of a half that runs on this host, $SCR/w, whose git dir no boundary reads
  git clone -q --local --no-checkout "$COMMON" "$SCR/w" && git -C "$SCR/w" checkout -q --detach "$S" \
    || print_refusal "cannot make this host's scratch clone at $S"
}
if [ "$MODE" = native ]; then
  HALF=${NATIVE#*$'\t'}
  SCR=$(mktemp -d "${TMPDIR:-/tmp}/hh.XXXXXX") || print_refusal "cannot create a scratch dir"
  trap 'rm -rf "$SCR" 2>/dev/null' EXIT
  add_scratch_clone
  echo "run-held-wsl: native run at $S · platform ${NATIVE%%$'\t'*} · half $HALF"
  run_half "$HALF" "$SCR/w" "$SCR/h" "$HALF" "held-native-$STAMP"
  cat "$SCR/h/stdout" 2>/dev/null
  write_platform_record "$HALF" "$SCR/h"
  exit $?
fi
HOSTOUT=$("$PYBIN" "$KITDIR/held_halves.py" --host) || { printf '%s\n' "$HOSTOUT"; exit 2; }
printf '%s\n' "$HOSTOUT"
DISTRO=$(sed -n 's/^wsl host: distro \([^ ]*\) (.*/\1/p' <<<"$HOSTOUT")
DISTRO_FROM=$(sed -n 's/^wsl host: distro [^ ]* (\(.*\))$/\1/p' <<<"$HOSTOUT")
MIRROR=$(sed -n 's/^wsl host: mirror \([^ ]*\) (.*/\1/p' <<<"$HOSTOUT")
NODE_CONF=$(sed -n 's/^wsl host: node conf \(.*\) (\(declared\|absent\)).*/\1/p' <<<"$HOSTOUT")
[ "$DISTRO" = - ] && DISTRO=""
[ -n "$MIRROR" ] || print_refusal "held_halves.py --host named no mirror"
WSLX=(wsl.exe); [ -n "$DISTRO" ] && WSLX+=(-d "$DISTRO")
run_wsl() { WSLENV= MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' "${WSLX[@]}" -e "$@"; }
if ! run_wsl true >/dev/null 2>&1; then
  [ -n "$DISTRO" ] && print_refusal "wsl.exe cannot reach the distro '$DISTRO' that GATE_WSL_DISTRO declares in $NODE_CONF"
  print_refusal "wsl.exe cannot reach WSL's default distro, asked because $NODE_CONF declares no GATE_WSL_DISTRO ($DISTRO_FROM)"
fi

if [ "$MODE" = setup ]; then
  case "$COMMON" in */.git) PRIMARY=${COMMON%/.git} ;; *) print_refusal "the common git dir $COMMON is not a .git under a primary tree" ;; esac
  case "$PRIMARY" in
    [A-Za-z]:/*) _drv=${PRIMARY:0:1}; WINSRC="/mnt/${_drv,,}${PRIMARY:2}" ;;
    *) print_refusal "cannot spell the primary tree $PRIMARY as a WSL path" ;;
  esac
  resolve_remote_sh || print_refusal "$RR_WHY"
  [ -n "$RR_REMOTE" ] || print_refusal "this repository has no remote, so no hosted URL can name the mirror's origin"
  GH=$(git remote get-url "$RR_REMOTE" 2>/dev/null) || GH=""
  case "$GH" in https://*|ssh://*|git@*) ;; *) print_refusal "$RR_REMOTE is '$GH', not a hosted URL the mirror's origin can name" ;; esac
  run_wsl test -e "$MIRROR" && print_refusal "$MIRROR already exists inside WSL; --setup clones once"
  run_wsl git clone -q --no-checkout --origin win "$WINSRC" "$MIRROR" || print_refusal "the clone of $WINSRC into $MIRROR failed"
  run_wsl git -C "$MIRROR" remote add origin "$GH" || print_refusal "cannot add origin to $MIRROR"
  echo "run-held-wsl: mirror $MIRROR cloned from $WINSRC; remote win fetches, origin is $GH"
  exit 0
fi

FP=$(bash "$KITDIR/gate-fingerprint.sh") || FP=""
[ -n "$FP" ] || print_refusal "gate-fingerprint.sh gave no fingerprint for this tree"
BLOB=$(git rev-parse "$S:$MANIFEST_REL" 2>/dev/null) || print_refusal "$MANIFEST_REL is not tracked at $S"
SCR=$(mktemp -d "${TMPDIR:-/tmp}/hh.XXXXXX") || print_refusal "cannot create a scratch dir"
WT="$MIRROR.held/$STAMP"
remove_scratch() {
  rm -rf "$SCR" 2>/dev/null
  run_wsl git -C "$MIRROR" worktree remove --force "$WT" >/dev/null 2>&1
  run_wsl rm -rf "$WT.half" "$WT.tmp" >/dev/null 2>&1
}
trap remove_scratch EXIT
# The WSL half, or with `bar` the plain bar, and its half directory copied out of WSL into $SCR/lh.
run_wsl_half() { # [bar]
  run_wsl bash "$WT/$KITREL/run-held-wsl.sh" --half "$S" "$WT" "$WT.half" "$@" > "$SCR/wsl.log" 2>&1
  mkdir -p "$SCR/lh" && run_wsl tar -C "$WT.half" -cf - . | tar -xf - -C "$SCR/lh"
}
print_wsl_log() { [ ! -s "$SCR/wsl.log" ] || sed 's/^/  wsl half: /' "$SCR/wsl.log" | tail -n 20; }

run_wsl git -C "$MIRROR" fetch -q win || print_refusal "the mirror $MIRROR could not fetch from its remote win (has --setup run?)"
run_wsl git -C "$MIRROR" cat-file -e "$S^{commit}" \
  || print_refusal "$S is on no branch the mirror fetched, so the WSL half cannot see it"
run_wsl mkdir -p "$MIRROR.held" && run_wsl git -C "$MIRROR" worktree add -q --detach "$WT" "$S" \
  || print_refusal "cannot add a worktree at $S in the mirror"
[ "$MODE" = bar ] || add_scratch_clone

echo "run-held-wsl: $MODE run at $S · fingerprint $FP · manifest $BLOB"
if [ "$MODE" = bar ]; then
  run_wsl_half bar
  print_wsl_log
  cat "$SCR/lh/stdout" 2>/dev/null
  write_platform_record wsl "$SCR/lh"
  exit $?
fi
WPART=windows; [ "$MODE" = paired ] && WPART=all
run_half windows "$SCR/w" "$SCR/wh" "$WPART" "held-windows-$STAMP" & PW=$!
run_wsl_half & PL=$!
wait "$PW"; wait "$PL"
print_wsl_log
PAIRED=(); [ "$MODE" = paired ] && PAIRED=(--paired)
"$PYBIN" "$KITDIR/held_halves.py" --combine --windows "$SCR/wh" --wsl "$SCR/lh" --sha "$S" \
  --fingerprint "$FP" --manifest-blob "$BLOB" "${PAIRED[@]}"
RC=$?
write_platform_record windows "$SCR/wh"
write_platform_record wsl "$SCR/lh"
exit "$RC"
