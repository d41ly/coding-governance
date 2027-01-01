#!/usr/bin/env bash
# check-pass-order.test.sh - arms for the pass-order history leg. TOOL-dBriefedPass-3.
#
# EVERY ARM DRIVES A REAL FIXTURE REPOSITORY with real commits, because the whole subject of the leg
# is COMMIT ORDER and a fixture that fakes the history proves nothing about a check that reads it.
# The two arms that matter are a matched pair: the same build, once with the spec commit BEFORE the
# build commit and once after. An arm for the refusal alone would not distinguish a leg that reds
# correctly from one that reds on everything.
# NO KIT_REL SWEEP IN THIS FILE, DELIBERATELY. Every path below is INSIDE the fixture tree this
# suite builds with `mkdir -p <prefix>/unattended`, so `<prefix>/` here is the FIXTURE's own layout
# and not gov's install prefix -- a fixture value, not a path to derive. Sweeping it broke 14
# of 19 arms: the `.unattended.conf` heredoc is `<<'CONF'`, which is QUOTED, so the config got
# the four literal bytes `$KIT_REL` and the generated-index claim pointed at nothing. This
# suite is not on the bar, so nothing would have reported it.
set -u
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-pass-order.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
KIT_NAME="${KIT_REL##*/}"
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
_rkd_py=$(resolve_python) || { echo "check-pass-order.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
MT_KIT_DIR=$(resolve_kit_dir "$_rkd_py" memory-tree gen_build_index.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
st=0; n=0
# THE LEG'S FIXTURE-RELATIVE PATH, written ONCE. Every arm below runs it from inside the fixture
# tree this suite builds, so `<prefix>/` here is the FIXTURE's own layout and is correct at any
# install prefix -- the file header says why sweeping it to a derived prefix broke 14 of 19 arms.
# What this variable changes is only that the path is spelled once rather than in every arm: the
# carried-prefix BAN counts literals, and thirty copies of a correct literal are still thirty.
LEG="${PFX}${KIT_NAME}/check-pass-order.sh"
SCRIPT="$(cd "$(dirname "$0")" && pwd)/check-pass-order.sh"
KIT="$(cd "$(dirname "$0")" && pwd)"
[ -f "$SCRIPT" ] || { echo "FAIL cannot find check-pass-order.sh beside this test"; exit 2; }

# The kits a fixture's reads load come from the one helper (TOOL-dRedeemedHarness-1). It is asked once here, over
# a tree thrown away, because every `mkfixture` runs in a subshell: the derived list then reaches each of them,
# and a kit that does not answer stops the suite with its own line instead of redding every arm.
. "$KIT/fixture-kits.sh"
FXK_PRIME=$(mktemp -d) || exit 2
seed_fixture_kits "$FXK_PRIME/${PFX}$KIT_NAME" memory-tree || exit 2
rm -rf "$FXK_PRIME"

same() { n=$((n+1)); if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 -- got '$2' want '$3'"; st=1; fi }
has()  { n=$((n+1)); case "$2" in *"$3"*) echo "ok   $1" ;; *) echo "FAIL $1 -- output did not carry '$3'"; st=1 ;; esac }
hasnt(){ n=$((n+1)); case "$2" in *"$3"*) echo "FAIL $1 -- output carried '$3' and must not"; st=1 ;; *) echo "ok   $1" ;; esac }

# ---------------------------------------------------------------------------------------------
# THE FIXTURE. One build, one unit, and the ORDER of two commits is the only thing that varies.
# `order` is the argument: `spec-first` or `build-first`.
mkfixture() { # run-state-mode · staging-order -> prints the fixture root
  local RUNMODE="$1" ord="$2" T
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q .
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    mkdir -p ${PFX}unattended memory/builds/tOrder/spec
    cp "$KIT/lib-unattended.sh" ${PFX}${KIT_NAME}/ 2>/dev/null || true
    cp "$KIT/unattended.sh"     ${PFX}${KIT_NAME}/
    cp "$KIT/check-pass-order.sh" ${PFX}${KIT_NAME}/
    seed_fixture_kits "${PFX}$KIT_NAME" memory-tree || exit 2
    cat > .unattended.conf <<'CONF'
MEMORY_ROOT=memory
PASS_ORDER_CUTOFF="2026-01-01"
GENERATED_INDEXES="memory/LIVE.md:{PFX}{MT_KIT}/gen_build_index.py"
SHARED_RECORDS="memory/DECISIONS.md memory/backlog"
CONF
    sed -i "s#{PFX}#${PFX}#; s#{MT_KIT}#${MT_KIT}#" .unattended.conf   # the quoted heredoc cannot expand either
    cat > memory/builds/tOrder/README.md <<'RM'
---
slug: tOrder
opened: 2026-06-01
ids: ARCH-tOrder-1
---
# tOrder
<!-- gen:build-index -->
<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [ARCH-tOrder-1 — the unit](spec/one.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
RM
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    BASE=$(git rev-parse HEAD)
    # TOOL-aStagedLane-1 - `norun` and `badbase` skip or corrupt the run-state file. The leg used to
    # exclude those builds outright; it now derives their range from the build folder's own history,
    # so they are the population every arm below this line exercises.
    case "$RUNMODE" in
      norun|preanchor|preanchor-record|first-commit|parent-commit|no-closed) ;;
      badbase)
        printf '# tOrder\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: not-a-sha\n## Parked\n' > memory/builds/tOrder/RUN.md
        git add -A >/dev/null; git commit -q -m "run state" --no-verify ;;
      *)
        cat > memory/builds/tOrder/RUN.md <<RUNMD
# tOrder — run state
<!-- run:generated -->
<!-- /run:generated -->
## Run facts
base: $BASE
## Parked
RUNMD
        git add -A >/dev/null; git commit -q -m "run state" --no-verify ;;
    esac

    write_spec() {
      cat > memory/builds/tOrder/spec/one.md <<'SPEC'
# ARCH-tOrder-1 — the unit

**Status:** CLOSED · rev-1 · 2026-06-02 · node t · Tier-2 · base 0123abcd

## 2. Scope (IN)

- S1 a real scope item.

## 6. Acceptance criteria

- AC1 something observable.

## 7. Gates

- a gate.

## 8. Open questions

none
SPEC
    }
    # ---- TOOL-aStagedLane-1 stagings. Each builds the SAME violation at a different position
    # ---- relative to the build folder's first commit, which is what the derived range hangs on.
    if [ "$ord" = "no-closed" ]; then
      # AC17 - a build whose units region carries no CLOSED row contributes nothing.
      sed -i 's/ CLOSED / OPEN /' memory/builds/tOrder/README.md
      write_spec
      git add -A >/dev/null; git commit -q -m "spec ARCH-tOrder-1 authored" --no-verify
    elif [ "$ord" = "preanchor" ] || [ "$ord" = "preanchor-record" ] || [ "$ord" = "parent-commit" ]; then
      # The build folder does NOT exist yet at this point: it is created by the spec commit below.
      # So the product commit here is strictly earlier than the folder's first commit, which is the
      # flagrant case an anchored range cannot see. `preanchor-record` makes the early commit touch
      # ONLY a shared record, which must NOT be reported.
      # THE FOLDER MUST NEVER HAVE EXISTED. `rev-list HEAD -- <dir>` reaches the ORIGINAL creation
      # commit, so deleting and recreating the folder leaves its first commit back at the fixture
      # base and the violation lands inside the derived range after all — the arm would then pass
      # while testing nothing. Rewriting the base commit without the folder is the only staging that
      # actually puts the product commit before the folder's history begins.
      git rm -r -q --cached memory/builds/tOrder >/dev/null 2>&1 || true
      rm -rf memory/builds/tOrder
      git add -A >/dev/null; git commit -q -m "drop the build folder" --no-verify
      git checkout -q --orphan clean-base
      git rm -r -q --cached . >/dev/null 2>&1 || true
      git add "./${PFX}" .unattended.conf >/dev/null 2>&1
      git commit -q -m "fixture base without the build folder" --no-verify
      git branch -q -D master main 2>/dev/null || true
      if [ "$ord" = "preanchor-record" ]; then
        mkdir -p memory/backlog; printf 'a row\n' > memory/backlog/ARCH.md; git add -A >/dev/null
        git commit -q -m "backlog(ARCH-tOrder-1): open the row" --no-verify
      else
        printf 'the product\n' > ${PFX}product.sh; git add -A >/dev/null
        git commit -q -m "ARCH-tOrder-1: build the thing" --no-verify
      fi
      # `preanchor` puts FILLER between the product commit and the folder, so the violation sits
      # strictly earlier than `<first>^`; `parent-commit` leaves it exactly AT `<first>^`. Two
      # positions, two arms — otherwise both would test the same commit and one would prove nothing.
      if [ "$ord" = "preanchor" ]; then
        printf 'filler
' > ${PFX}filler.sh; git add -A >/dev/null
        git commit -q -m "unrelated filler" --no-verify
      fi
      mkdir -p memory/builds/tOrder/spec
      cat > memory/builds/tOrder/README.md <<'RM2'
---
slug: tOrder
opened: 2026-06-01
ids: ARCH-tOrder-1
---
# tOrder
<!-- gen:build-index -->
<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [ARCH-tOrder-1 — the unit](spec/one.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
RM2
      write_spec
      git add -A >/dev/null; git commit -q -m "spec ARCH-tOrder-1 authored" --no-verify
    elif [ "$ord" = "first-commit" ]; then
      # AC8 - the violating commit IS the build folder's own first commit: it creates the folder and
      # writes product code in one act. An exclusive range anchor drops exactly this commit.
      git rm -r -q --cached memory/builds/tOrder >/dev/null 2>&1 || true
      rm -rf memory/builds/tOrder
      git add -A >/dev/null; git commit -q -m "drop the build folder" --no-verify
      mkdir -p memory/builds/tOrder/spec
      cat > memory/builds/tOrder/README.md <<'RM3'
---
slug: tOrder
opened: 2026-06-01
ids: ARCH-tOrder-1
---
# tOrder
<!-- gen:build-index -->
<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [ARCH-tOrder-1 — the unit](spec/one.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
RM3
      printf 'the product\n' > ${PFX}product.sh; git add -A >/dev/null
      git commit -q -m "ARCH-tOrder-1: build the thing" --no-verify
      write_spec
      git add -A >/dev/null; git commit -q -m "spec ARCH-tOrder-1 written afterwards" --no-verify
    elif [ "$ord" = "spec-first" ]; then
      # THE SPEC COMMIT WRITES WHAT A REAL SPEC PASS WRITES, and this is load-bearing rather than
      # realism for its own sake. A spec pass regenerates the index, touches the build README and the
      # run-state file, and its SUBJECT names the unit id. With the exclusion set to `spec/` and
      # `reviews/` alone, all of those sit outside it, so this commit won the build-commit selection
      # and the leg graded ITS parent — reporting "the spec was written after the code" about a run
      # that did the opposite. A fixture whose spec commit touched only `spec/` could not see it.
      write_spec
      printf 'regenerated index
' > memory/LIVE.md
      git add -A >/dev/null; git commit -q -m "spec ARCH-tOrder-1 authored" --no-verify
      printf 'the product\n' > ${PFX}product.sh; git add -A >/dev/null
      git commit -q -m "ARCH-tOrder-1: build the thing" --no-verify
    else
      printf 'the product\n' > ${PFX}product.sh; git add -A >/dev/null
      git commit -q -m "ARCH-tOrder-1: build the thing" --no-verify
      write_spec
      printf 'regenerated index
' > memory/LIVE.md
      git add -A >/dev/null; git commit -q -m "spec ARCH-tOrder-1 written afterwards" --no-verify
    fi
  ) >/dev/null 2>&1
  printf '%s' "$T"
}

# ---- AC6: THE PASSING CASE, first. A refusal with no observed passing case is a gate that cannot be
# ---- satisfied, and it is the arm most often missing.
T=$(mkfixture run spec-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "spec BEFORE build: the leg is green" "$rc" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
has  "spec BEFORE build: the unit was graded" "$o" "graded 1 closed unit"
hasnt "spec BEFORE build: nothing is reported as a violation" "$o" "FAILED"
rm -rf "$T"

# ---- AC5: THE FAILING CASE, OBSERVED. This is the arm the whole leg exists for, and until it has
# ---- been seen RED the leg is an assertion about nothing.
T=$(mkfixture run build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "build BEFORE spec: the leg REDS" "$rc" "1"
has  "build BEFORE spec: the message names the unit" "$o" "ARCH-tOrder-1"
has  "build BEFORE spec: the message says what happened" "$o" "pass-order FAILED — a unit was BUILT before a conforming spec for it existed"
has  "build BEFORE spec: the unit was graded, not skipped" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- AC7: THE CUTOFF, both directions. Blank ANNOUNCES rather than passing silently; set, the
# ---- liveness line names all three populations this leg walks.
T=$(mkfixture run build-first)
( cd "$T" && sed -i 's/^PASS_ORDER_CUTOFF=.*/PASS_ORDER_CUTOFF=""/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff BLANK: exits 0 over a tree that would otherwise RED" "$rc" "0"
has  "cutoff BLANK: the skip ANNOUNCES itself" "$o" "the ORDER term is OFF"
# The grandfathering direction: a build OPENED before the cutoff is skipped and counted.
( cd "$T" && sed -i 's/^PASS_ORDER_CUTOFF=.*/PASS_ORDER_CUTOFF="2026-12-01"/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff AFTER the build opened: grandfathered, exits 0" "$rc" "0"
has  "cutoff AFTER: the skipped build is COUNTED, not silent" "$o" "1 build(s) skipped by the"
rm -rf "$T"

# ---- THE HOSTILE CONF, both shapes, and this is the arm the fix exists for. `$CONF` is a TRACKED
# ---- file the graded run commits, so a leg that SOURCES it lets its own subject end or hijack it.
# ---- Both shapes were reproduced against this leg before the import was hardened: `exit 0` gave rc 0
# ---- with zero output, byte-indistinguishable from a clean tree, and `trap` was worse — the leg
# ---- PRINTED its own FAILED line and still exited 0. Both siblings met these one incident at a time.
T=$(mkfixture run build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "hostile-conf control: the fixture reds BEFORE the conf is touched" "$rc" "1"
( cd "$T" && printf '
exit 0
' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); [ "$rc" != 0 ] && echo "ok   hostile conf: an appended \`exit 0\` cannot end the leg at 0"   || { echo "FAIL an appended exit 0 ended the leg at 0 -- the subject silenced its own gate"; st=1; }
rm -rf "$T"

# ---- THE VECTOR THE SPLICE MISSED, and the reason the import assigns an ALLOW-LIST rather than the
# ---- sibling's uppercase glob. This leg sets DRIVER above the import — the path it eval's its
# ---- classifier out of — so one tracked conf line redirected it at an attacker-chosen file. The
# ---- sibling is safe with a glob because it sets nothing it cares about above its own import; a
# ---- block copied verbatim between two scripts is not the same block.
T=$(mkfixture run build-first)
( cd "$T" && printf 'echo OWNED; plan_state() { echo READY; }
' > ${PFX}${KIT_NAME}/evil.sh    && printf '
DRIVER="'"${PFX}${KIT_NAME}/evil.sh"'"
' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); case "$o" in *OWNED*) echo "FAIL a conf line redirected DRIVER, so the leg eval'd a file the graded run chose"; st=1 ;; *) echo "ok   hostile conf: DRIVER is not assignable from the conf" ;; esac
same "hostile conf: the honest verdict survives the DRIVER line" "$rc" "1"
rm -rf "$T"

T=$(mkfixture run build-first)
( cd "$T" && printf "
trap 'exit 0' EXIT
" >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); [ "$rc" != 0 ] && echo "ok   hostile conf: an appended EXIT trap cannot force rc 0"   || { echo "FAIL an appended EXIT trap forced rc 0 -- the worse shape, where the leg prints FAILED and exits green"; st=1; }
rm -rf "$T"

# ---- THE LIVENESS PROBE. A leg whose classifier cannot be sliced must SAY so and exit 2, never
# ---- report a clean bill. Staged by breaking the driver's function header in a copy.
T=$(mkfixture run spec-first)
( cd "$T" && sed -i 's/^plan_state()/plan_state_renamed()/' ${PFX}${KIT_NAME}/unattended.sh )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "unsliceable classifier: exits 2 rather than reporting clean" "$rc" "2"
has  "unsliceable classifier: it says which predicate it lost" "$o" "plan_state"
rm -rf "$T"

# ---- THE WHOLE-TOKEN ID JOIN. `ARCH-tOrder-1` must not match a commit naming `ARCH-tOrder-11`.
# ---- Every id ending in a 1-up sequence is a prefix of nine others, and an unanchored match would
# ---- attribute the wrong commit -- which on this leg means grading the wrong parent.
T=$(mkfixture run spec-first)
( cd "$T" && printf 'x\n' > ${PFX}other.sh && git add -A >/dev/null \
    && git commit -q -m "ARCH-tOrder-11: a different unit entirely" --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "id join is whole-token: a -11 commit does not disturb -1's verdict" "$rc" "0"
rm -rf "$T"

# =============================================================== TOOL-aStagedLane-1 — THE WIDENING
# Every arm below drives a build with NO usable run-state file, which is the population this unit
# added. The matched pair is kept: the same violation observed RED, and the conforming order green.

# ---- AC1: a run-state-free build whose unit was built before its spec REDS. Observed before the
# ---- code that greens it, per the rule that a gate never seen failing is an assertion about nothing.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "no RUN.md, build BEFORE spec: the leg REDS" "$rc" "1"
has  "no RUN.md, build BEFORE spec: the unit is named" "$o" "ARCH-tOrder-1"
has  "no RUN.md: the build was GRADED, not skipped" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- AC2: the same build, spec first, is green AND graded. A refusal with no observed passing case
# ---- is a gate that cannot be satisfied.
T=$(mkfixture norun spec-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "no RUN.md, spec BEFORE build: the leg is green" "$rc" "0"
has  "no RUN.md, spec BEFORE build: the unit was graded" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- AC3/AC11: the liveness line names the new count and no longer carries the retired one. A field
# ---- with no reachable increment site is a dead probe whatever value it prints.
T=$(mkfixture norun spec-first)
o=$(cd "$T" && bash "$LEG" 2>&1)
has   "liveness: the run-state-free population is counted by name" "$o" "graded with no run-state file"
hasnt "liveness: the retired skip count is GONE, not pinned at zero" "$o" "with no pinned run BASE"
has   "liveness: the pre-anchor population is counted" "$o" "pre-anchor violation"
has   "liveness: the waiver population is counted" "$o" "waived by"
rm -rf "$T"

# ---- AC9: a RUN.md whose `base:` is garbage falls back to the folder anchor rather than exempting
# ---- the build. Otherwise a build with a broken run-state file is MORE exempt than one with none.
T=$(mkfixture badbase build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "garbage RUN.md base: still graded, and the violation still REDS" "$rc" "1"
has  "garbage RUN.md base: graded through the folder anchor" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- AC7: the flagrant case. Product code lands BEFORE the build folder exists, so it sits outside
# ---- any folder-derived range. It must RED, not fall into the unbuilt-in-range tally this file's own
# ---- liveness block warns is not benign.
T=$(mkfixture preanchor preanchor)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "pre-anchor build commit: the leg REDS" "$rc" "1"
has  "pre-anchor: the message says the folder did not exist yet" "$o" "BEFORE this build's folder existed"
has  "pre-anchor: it is counted as its own population" "$o" "1 pre-anchor violation"
rm -rf "$T"

# ---- AC12: the false-positive arm, and the reason the pre-anchor probe reuses the WHOLE build-commit
# ---- predicate. A backlog row naming the unit ordinarily lands before the build folder exists.
T=$(mkfixture preanchor-record preanchor-record)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "pre-anchor RECORD-only commit: green, because the exclusion still applies" "$rc" "0"
has  "pre-anchor record-only: reported as unbuilt-in-range, not as a violation" "$o" "unbuilt-in-range"
rm -rf "$T"

# ---- AC8: the violating commit IS the build folder's first commit. `rev-list A..HEAD` excludes A, so
# ---- an exclusive anchor drops exactly this one — the boundary the unit exists to police.
T=$(mkfixture first-commit first-commit)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "violation AT the folder's first commit: the leg REDS" "$rc" "1"
rm -rf "$T"

# ---- AC16: one commit earlier — the immediate PARENT of the folder's first commit. S2's anchor is
# ---- `<first>^`, so a pre-anchor window described as "strictly before the anchor" would exclude it
# ---- twice and leave a one-commit hole. Both ends of the range now have an arm.
T=$(mkfixture parent-commit parent-commit)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "violation at the PARENT of the folder's first commit: the leg REDS" "$rc" "1"
rm -rf "$T"

# ---- AC17: a build with no CLOSED unit contributes nothing and must not pass silently.
T=$(mkfixture no-closed no-closed)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "no CLOSED unit: exits 0" "$rc" "0"
has  "no CLOSED unit: graded nothing, and says so" "$o" "graded 0 closed unit"
rm -rf "$T"

# ---- AC14/AC15: the waiver registry. A waived violation is green and COUNTED; a row matching nothing
# ---- REDS, because an exemption that has outlived its reason widens the surface it was written to
# ---- narrow. The control comes first: the same fixture reds before the registry exists.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "waiver control: the fixture REDS with no registry" "$rc" "1"
# COMMITTED, because the registry is read from the graded commit. An arm leaving it untracked
# would exercise the uncommitted path H3 closed, and would pass either way.
( cd "$T" && mkdir -p memory/project && printf 'ARCH-tOrder-1\t1\tabcdef12\tseeded\n' > memory/project/pass-order-waiver.txt \
    && git add -A >/dev/null && git commit -q -m 'waive it' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "waived violation: green" "$rc" "0"
has  "waived violation: COUNTED, not silent" "$o" "1 waived by"
# TWO ROWS, and this arm exists because a ONE-row registry cannot tell a working membership test from
# one that only ever matches the last line. The shipped registry has two rows and waived NOTHING
# until the id list was flattened, while the single-row arm above passed throughout — the instance
# was covered and the class was not.
( cd "$T" && printf 'ARCH-tOrder-2\t1\tabcdef12\tseeded\nARCH-tOrder-1\t1\tabcdef12\tseeded\n' > memory/project/pass-order-waiver.txt \
    && git add -A >/dev/null && git commit -q -m 'two rows' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
hasnt "MULTI-row waiver: a row that is not the last still waives its unit" "$o" "BUILT at"
has   "MULTI-row waiver: the stale sibling is still named" "$o" "ARCH-tOrder-2"
( cd "$T" && printf 'ARCH-tOrder-99\t1\tabcdef12\tseeded\n' > memory/project/pass-order-waiver.txt \
    && git add -A >/dev/null && git commit -q -m 'stale row' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "STALE waiver row: REDS" "$rc" "1"
has  "stale waiver: names the row that matched nothing" "$o" "ARCH-tOrder-99"
rm -rf "$T"

# ---- AC13/S2f: `--preview` prints what it finds and sets NO exit status, which is what lets a
# ---- candidate predicate be run over a real tree before it is wired.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" --preview 2>&1); rc=$?
same "--preview: exit 0 over a tree that REDS without it" "$rc" "0"
has  "--preview: the violation is still printed" "$o" "ARCH-tOrder-1"
has  "--preview: it says the status is not set" "$o" "exit status is NOT set"
rm -rf "$T"

# ---- AC13: the pre-anchor probe's cap, exercised by DECLARING a cap of 1 rather than by building a
# ---- 400-commit fixture. The conf key is the seam that makes this arm affordable; a probe that gave
# ---- up and a probe that found nothing print the same thing without the count.
# The RECORD-only fixture, not the violating one: with a cap of 1 the probe's first look at a
# violating fixture MATCHES, so it returns a hit and never truncates — the arm would then assert on a
# path it does not take. Here the first look legitimately misses, which is the only way a probe can
# reach its cap. Written the other way first, and it failed honestly.
T=$(mkfixture preanchor-record preanchor-record)
( cd "$T" && printf '
PASS_ORDER_PREANCHOR_CAP="1"
' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
has  "pre-anchor cap: the truncation is COUNTED" "$o" "1 probe(s) truncated"
has  "pre-anchor cap: the cap it stopped at is named" "$o" "1-commit cap"
same "pre-anchor cap: a truncated probe does not invent a violation" "$rc" "0"
rm -rf "$T"

# ---- S6: the cutoff is read from the COMMIT, so editing the working copy cannot exempt a build.
# ---- Control first — the same fixture reds before the working tree is touched.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff control: reds before the working copy is edited" "$rc" "1"
( cd "$T" && sed -i 's/^opened: .*/opened: 2020-01-01/' memory/builds/tOrder/README.md )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "working-tree opened: back-date does NOT exempt the build" "$rc" "1"
# AC10 - the COMMITTED value still grandfathers, which is the narrowing this unit makes and not a
# removal. The header says so; this arm proves the residual is real rather than theoretical.
( cd "$T" && git add -A >/dev/null && git commit -q -m "back-date the build" --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "COMMITTED opened: back-date still exempts — the declared residual" "$rc" "0"
rm -rf "$T"

# ============================================ THE CLOSING REVIEW'S FINDINGS — B1, H1, H2, H3
# Every arm below covers a defect the closing diff review found in code this build had already
# committed and self-tested. They share one shape: a read that should come from the graded COMMIT was
# coming from the working tree, or a bound was tested one step too early.

# ---- B1: an UNTRACKED RUN.md must not change the verdict. S6 moved the `opened:` read to HEAD and
# ---- left `base:` on the filesystem, so dropping an untracked run-state file naming HEAD emptied the
# ---- range and greened the leg. Control first, then the bypass attempt.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "B1 control: the fixture REDS before the bypass is attempted" "$rc" "1"
( cd "$T" && mkdir -p memory/builds/tOrder && printf '# tOrder\nbase: %s\n' "$(cd "$T" && git rev-parse HEAD)" > memory/builds/tOrder/RUN.md )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "B1: an UNTRACKED RUN.md does not exempt the build" "$rc" "1"
rm -rf "$T"

# ---- B1, second read: an UNCOMMITTED deletion of a CLOSED row must not drop the unit from grading.
# ---- That read selects the POPULATION, so it is earlier and worse than the range read.
T=$(mkfixture norun build-first)
( cd "$T" && sed -i 's/ CLOSED / OPEN /' memory/builds/tOrder/README.md )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "B1: an UNCOMMITTED CLOSED-row edit does not drop the unit" "$rc" "1"
has  "B1: the unit is still graded from the committed region" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- H3: an UNCOMMITTED waiver must not waive. Otherwise the waiver works for whoever wrote it and
# ---- its stale-row red can never fire for anybody else, because the file is not in the pushed tree.
T=$(mkfixture norun build-first)
( cd "$T" && mkdir -p memory/project && printf 'ARCH-tOrder-1\t1\tabcdef12\tseeded\n' > memory/project/pass-order-waiver.txt )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "H3: an UNCOMMITTED waiver does not waive" "$rc" "1"
rm -rf "$T"

# ---- H1: the violation sits AT the anchor with a cap SMALLER than the window behind it. `--reverse`
# ---- puts the anchor LAST, so testing the cap at the top of the loop consumed the anchor as the
# ---- truncation sentinel and the probe could never grade the one commit it exists to reach.
T=$(mkfixture parent-commit parent-commit)
( cd "$T" && printf '\nPASS_ORDER_PREANCHOR_CAP="1"\n' >> .unattended.conf && git add -A >/dev/null && git commit -q -m 'cap 1' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "H1: the violation AT the anchor is graded, not eaten by the cap" "$rc" "1"
has  "H1: it is reported as a pre-anchor violation" "$o" "1 pre-anchor violation"
rm -rf "$T"

# ---- H2: the cap is validated before it reaches arithmetic. A tracked conf the graded run commits
# ---- reached `$(( ))` unchecked, which is code execution in this leg's own shell, and a non-numeric
# ---- value disabled the whole pre-anchor class while reporting zero truncations.
T=$(mkfixture preanchor preanchor)
( cd "$T" && printf '\nPASS_ORDER_PREANCHOR_CAP="not-a-number"\n' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "H2: a non-numeric cap is a REFUSAL, not a silent green" "$rc" "2"
has  "H2: it says what the value must be" "$o" "must be a non-negative integer"
( cd "$T" && sed -i 's/^PASS_ORDER_PREANCHOR_CAP=.*/PASS_ORDER_PREANCHOR_CAP="1+1"/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "H2: an arithmetic EXPRESSION is refused rather than evaluated" "$rc" "2"
rm -rf "$T"

# ---- ROUND 2's BLOCKER: the POPULATION SELECTOR. The round-1 fold moved four record READS to the
# ---- graded commit and left the selector that decides which builds are read at all on `git ls-files`,
# ---- which enumerates the INDEX. THE MUTATION HERE IS `git rm --cached`, not `sed -i`: the existing
# ---- B1 arms change file CONTENT, which leaves the path in the index and cannot reach this line. An
# ---- arm that cannot see the defect it is written for is the whole reason this one is spelled out.
T=$(mkfixture norun build-first)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "R2 control: the fixture REDS before the index is touched" "$rc" "1"
( cd "$T" && git rm -q --cached memory/builds/tOrder/README.md >/dev/null )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "R2: an UNCOMMITTED index removal does not drop the build" "$rc" "1"
has  "R2: the build is still graded from the commit" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- The same mutation must not silence the DEAD PROBE guard either — that guard exists to say the
# ---- leg graded nothing, and it was enumerated the same way.
T=$(mkfixture norun build-first)
( cd "$T" && git rm -q -r --cached memory/builds >/dev/null )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "R2: an index-wide removal does not silence the leg" "$rc" "1"
rm -rf "$T"

# ---- ROUND 2's HIGH: the cap must be validated for RANGE, not only for digits. An all-digit
# ---- out-of-range value passed the character class, git refused the --max-count into a 2>/dev/null,
# ---- and the leg exited 0 with both counters at zero — the silent green the check was added to close.
T=$(mkfixture preanchor preanchor)
( cd "$T" && printf '
PASS_ORDER_PREANCHOR_CAP="99999999999999999999"
' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "R2: an all-digit OUT-OF-RANGE cap is refused, not silently accepted" "$rc" "2"
has  "R2: the refusal says it is a range problem" "$o" "out of range"
rm -rf "$T"

# ---- ROUND 2's LOW: truncation must be EXACT. `--max-count=cap` cannot tell "exactly cap exist" from
# ---- "cap shown, more behind", so a complete walk of an exactly-cap-deep window reported TRUNCATED.
# ---- cap+1 is fetched and the extra one is the sentinel.
T=$(mkfixture preanchor-record preanchor-record)
( cd "$T" && printf '
PASS_ORDER_PREANCHOR_CAP="2"
' >> .unattended.conf && git add -A >/dev/null && git commit -q -m 'cap 2' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1)
hasnt "R2: a COMPLETE walk of a cap-deep window is not called truncated" "$o" "1 probe(s) truncated"
rm -rf "$T"

# ---- RANGE MODE (TOOL-dUnstuckLanding-17 S2/S3, AC2 and AC5). A violation already on the tip the remote
# ---- advertises was graded when it landed, so a closing run grades only what it adds. The fixture is
# ---- a clone of a bare origin whose tip carries ARCH-tRange-1 BUILT BEFORE ITS SPEC, and the unpushed
# ---- run adds ARCH-tRange-2, specced first. `write_range_spec <n>` writes a conforming spec for unit n.
seed_range_fixture() { # -> prints the fixture root; the clone is <root>/work, its origin <root>/origin.git
  local T
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q --bare origin.git
    git --git-dir=origin.git symbolic-ref HEAD refs/heads/main
    git init -q work && cd work || exit 2
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    git checkout -q -b main
    mkdir -p ${PFX}${KIT_NAME} memory/builds/tRange/spec
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-pass-order.sh" ${PFX}${KIT_NAME}/
    seed_fixture_kits "${PFX}$KIT_NAME" memory-tree || exit 2
    printf 'MEMORY_ROOT=memory\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
    { printf -- '---\nslug: tRange\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tRange-1\n---\n# tRange\n'
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      for u in 1 2 3; do printf '| [ARCH-tRange-%s — unit](spec/s%s.md) | %s | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$u" "$u" "$u"; done
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tRange/README.md
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    printf 'one\n' > ${PFX}p1.sh; git add -A >/dev/null; git commit -q -m "ARCH-tRange-1: build the thing" --no-verify
    write_range_spec 1; git add -A >/dev/null; git commit -q -m "spec ARCH-tRange-1 written afterwards" --no-verify
    git remote add origin ../origin.git; git push -q origin main
    write_range_spec 2; git add -A >/dev/null; git commit -q -m "spec ARCH-tRange-2 authored" --no-verify
    printf 'two\n' > ${PFX}p2.sh; git add -A >/dev/null; git commit -q -m "ARCH-tRange-2: build the thing" --no-verify
  ) >/dev/null 2>&1
  printf '%s' "$T"
}
write_range_spec() { # unit number -> a conforming CLOSED spec for it
  printf '# ARCH-tRange-%s — the unit\n\n**Status:** CLOSED · rev-1 · 2026-06-02 · node t · Tier-2 · base 0123abcd\n\n## 2. Scope (IN)\n\n- S1 a real scope item.\n\n## 6. Acceptance criteria\n\n- AC1 something observable.\n\n## 7. Gates\n\n- a gate.\n\n## 8. Open questions\n\nnone\n' "$1" > memory/builds/tRange/spec/s$1.md
}
T=$(seed_range_fixture)
RG_TIP=$(git -C "$T/work" rev-parse origin/main)
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range: a violation on the advertised tip is not re-graded, exit code" "$rc" "0"
has   "range: the summary names the mode and the tip" "$o" "range ${RG_TIP:0:8}.."
hasnt "range: the pushed unit is not named" "$o" "ARCH-tRange-1 —"
# ...a second, UNPUSHED, built-before-specced unit is graded and named, and the pushed one still is not
( cd "$T/work" && printf 'three\n' > ${PFX}p3.sh && git add -A >/dev/null && git commit -q -m "ARCH-tRange-3: build the thing" --no-verify \
  && write_range_spec 3 && git add -A >/dev/null && git commit -q -m "spec ARCH-tRange-3 written afterwards" --no-verify ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range: an unpushed violation reds, exit code" "$rc" "1"
has   "range: the unpushed violation is named" "$o" "ARCH-tRange-3 — BUILT at"
hasnt "range: the pushed violation is still not named" "$o" "ARCH-tRange-1 — BUILT at"
# AC5 - an UNRESOLVED tip widens to the whole history and never narrows to nothing: the pushed unit reds
git --git-dir="$T/origin.git" symbolic-ref HEAD refs/heads/nothing-here
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range unresolved: WHOLE mode reds the pushed unit, exit code" "$rc" "1"
has   "range unresolved: the summary says WHOLE and why" "$o" "range whole (the tip did not resolve: "
has   "range unresolved: the pushed unit is graded as it always was" "$o" "ARCH-tRange-1 — BUILT at"
# ...and HEAD reset to the tip is WHOLE too, for the other reason
git --git-dir="$T/origin.git" symbolic-ref HEAD refs/heads/main
( cd "$T/work" && git reset -q --hard "$RG_TIP" ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range nothing-unpushed: WHOLE mode, exit code" "$rc" "1"
has   "range nothing-unpushed: the summary says WHOLE and why" "$o" "range whole (HEAD carries nothing the tip ${RG_TIP:0:8} lacks)"
rm -rf "$T"
# ...a WAIVER ROW naming the pushed unit is NOT JUDGED stale in RANGE mode, and is counted
T=$(seed_range_fixture)
( cd "$T/work" && git reset -q --hard origin/main && mkdir -p memory/project \
  && printf 'ARCH-tRange-1\t1\tabcdef12\tseeded\n' > memory/project/pass-order-waiver.txt \
  && git add -A >/dev/null && git commit -q -m "waive ARCH-tRange-1" --no-verify && git push -q origin main \
  && write_range_spec 2 && git add -A >/dev/null && git commit -q -m "spec ARCH-tRange-2 authored" --no-verify \
  && printf 'two\n' > ${PFX}p2.sh && git add -A >/dev/null && git commit -q -m "ARCH-tRange-2: build the thing" --no-verify ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range waiver: a row naming a pushed unit is not judged stale, exit code" "$rc" "0"
has   "range waiver: the row is counted as not judged" "$o" "1 waivers not judged"
rm -rf "$T"

# ---- closing review round 1 M13 (id 20): EVERY refusal of the tip observation widens to WHOLE and
# ---- grades the pushed unit, not only the no-HEAD one above. Each arm was RED against a library copy
# ---- with its own refusal removed. M6 (id 4): a fetch URL that differs from the push URL, and a tip
# ---- that differs from the push's own ref line, are refusals too.
check_range_whole() { # arm label · the reason's leading text -> WHOLE named with it, and the pushed unit graded
  o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
  same  "range $1: WHOLE mode reds the pushed unit, exit code" "$rc" "1"
  has   "range $1: the summary names the reason" "$o" "range whole (the tip did not resolve: $2"
  has   "range $1: the pushed unit is graded" "$o" "ARCH-tRange-1 — BUILT at"
}
T=$(seed_range_fixture)
sed -i 's/^REMOTE_BOUND=".*"$/REMOTE_BOUND="0"/' "$T/work/${PFX}${KIT_NAME}/unattended.sh"
check_range_whole "zero bound" "the driver's REMOTE_BOUND is not a positive integer a bound can use"
rm -rf "$T"
T=$(seed_range_fixture)
sed -i 's/^REMOTE_BOUND=".*"$/REMOTE_BOUND="ten"/' "$T/work/${PFX}${KIT_NAME}/unattended.sh"
check_range_whole "non-integer bound" "the driver's REMOTE_BOUND does not read as a single integer"
rm -rf "$T"
T=$(seed_range_fixture)
git -C "$T/work" remote add second ../origin.git
check_range_whole "two remotes" "this clone declares 2 remotes"
rm -rf "$T"
T=$(seed_range_fixture)
( git clone -q "$T/origin.git" "$T/other" && cd "$T/other" && git config user.email t@t && git config user.name t \
  && git commit -q --allow-empty -m "a landing this clone never fetched" --no-verify && git push -q origin main ) >/dev/null 2>&1
check_range_whole "unheld tip" "the remote origin advertises"
rm -rf "$T"
T=$(seed_range_fixture)
mkdir -p "$T/bin"; printf '#!/bin/sh\nexit 1\n' > "$T/bin/timeout"; chmod +x "$T/bin/timeout"
RG_BIN=$(cd "$T/bin" && pwd)   # the POSIX spelling: a drive-letter colon would split PATH
o=$(cd "$T/work" && PATH="$RG_BIN:$PATH" bash "$LEG" 2>&1); rc=$?
same  "range no timeout: WHOLE mode reds the pushed unit, exit code" "$rc" "1"
has   "range no timeout: the summary names the reason" "$o" "range whole (the tip did not resolve: this node has no working 'timeout -k'"
rm -rf "$T"
T=$(seed_range_fixture)
( cd "$T" && git clone -q --bare origin.git seed.git ) >/dev/null 2>&1
git -C "$T/work" remote set-url --push origin ../origin.git
git -C "$T/work" remote set-url origin ../seed.git
check_range_whole "fetch URL is not the push URL" "the remote origin is read from ../seed.git and pushed to ../origin.git"
rm -rf "$T"
T=$(seed_range_fixture)
RG_TIP=$(git -C "$T/work" rev-parse origin/main)
o=$(cd "$T/work" && GATE_PUSH_BASE=0000000000000000000000000000000000000000 bash "$LEG" 2>&1); rc=$?
same  "range push line disagrees: WHOLE mode reds the pushed unit, exit code" "$rc" "1"
has   "range push line disagrees: the summary names the reason" "$o" "range whole (the tip did not resolve: the remote advertises ${RG_TIP:0:8} and the push's own ref line names 00000000"
o=$(cd "$T/work" && GATE_PUSH_BASE=$RG_TIP bash "$LEG" 2>&1); rc=$?
same  "range push line agrees: RANGE mode, exit code" "$rc" "0"
has   "range push line agrees: the summary names the mode and the tip" "$o" "range ${RG_TIP:0:8}.."
rm -rf "$T"

# ---- TOOL-aNamedLanding-2: where the commit the remote advertises for its HEAD declares a landing branch, the
# ---- range starts at THAT branch's tip, and the push's ref line is compared with it. The remote's HEAD moves to
# ---- `front`, an unrelated commit holding the declaration alone, so a reader that starts there grades the pushed
# ---- unit and reds. A declaration nobody can follow widens, as every other refusal of the tip does.
T=$(seed_range_fixture)
RG_TIP=$(git -C "$T/work" rev-parse origin/main)
write_front() { # the declaration's bytes, for printf %b, or none for no file -> the remote's HEAD branch holds it, fetched; its commit
  ( cd "$T/work" || exit 2
    b=""
    if [ "$#" -gt 0 ]; then
      b=$(printf '%b' "$1" | git hash-object -w --stdin); b=$(printf '100644 blob %s\tlanding-branch\n' "$b" | git mktree)
      printf -v b '040000 tree %s\t.governance\n' "$b"
    fi
    b=$(printf '%s' "$b" | git mktree); b=$(git commit-tree "$b" -m "the default branch")
    git push -q -f origin "$b":refs/heads/front; git --git-dir=../origin.git symbolic-ref HEAD refs/heads/front; printf '%s' "$b" ) 2>/dev/null
}
RG_FRONT=$(write_front 'main\n')
o=$(cd "$T/work" && env -u GATE_PUSH_BASE bash "$LEG" 2>&1); rc=$?
same  "range declared: the pushed unit is not re-graded, exit code" "$rc" "0"
has   "range declared: the range starts at the landing branch's tip" "$o" "range ${RG_TIP:0:8}..$(git -C "$T/work" rev-parse --short=8 HEAD)"
o=$(cd "$T/work" && GATE_PUSH_BASE=$RG_TIP bash "$LEG" 2>&1); rc=$?
same  "range declared, push line at the landing branch: exit code" "$rc" "0"
has   "range declared, push line at the landing branch: the same range" "$o" "range ${RG_TIP:0:8}.."
o=$(cd "$T/work" && GATE_PUSH_BASE=$RG_FRONT bash "$LEG" 2>&1)
has   "range declared, push line at the default branch: WHOLE, the two disagree" "$o" "range whole (the tip did not resolve: the remote advertises ${RG_TIP:0:8} and the push's own ref line names ${RG_FRONT:0:8}"
write_front 'main\nfront\n' >/dev/null
check_range_whole "declared in two lines" ".governance/landing-branch at "
write_front 'gone\n' >/dev/null
check_range_whole "declared and not held" ".governance/landing-branch at "
# ...and where `front` moved inside the bare remote alone, so its tip is not here and its declaration cannot be read.
# The last fetched copy holding the file, the reason says the declaration went unread, whatever the push line names;
# holding none, each reason is the one it always was.
write_front_ahead() { # -> RG_FRONT, a commit on the remote's `front` that this clone does not hold
  RG_FRONT=$(git --git-dir="$T/origin.git" -c user.name=t -c user.email=t@t commit-tree 'front^{tree}' -p front -m "front moved in the remote alone")
  git --git-dir="$T/origin.git" update-ref refs/heads/front "$RG_FRONT"
}
unset GATE_PUSH_BASE   # a bar under the push hook exports it, and it would decide the two arms below that set none
write_front 'main\n' >/dev/null; write_front_ahead
check_range_whole "declared and unread" "the remote origin advertises ${RG_FRONT:0:8} for its own HEAD, a commit this clone does not have, so the .governance/landing-branch it may hold could not be read; fetch front and read again)"
o=$(cd "$T/work" && GATE_PUSH_BASE=$RG_TIP bash "$LEG" 2>&1)
has   "range declared and unread, push line at the landing branch: the same reason" "$o" "range whole (the tip did not resolve: the remote origin advertises ${RG_FRONT:0:8} for its own HEAD, a commit this clone does not have"
write_front >/dev/null; write_front_ahead
check_range_whole "undeclared and unheld" "the remote origin advertises ${RG_FRONT:0:8}, a tip this clone does not hold; fetch and read again)"
o=$(cd "$T/work" && GATE_PUSH_BASE=$RG_TIP bash "$LEG" 2>&1)
has   "range undeclared and unheld, push line elsewhere: the two disagree, as they did" "$o" "range whole (the tip did not resolve: the remote advertises ${RG_FRONT:0:8} and the push's own ref line names ${RG_TIP:0:8}"
rm -rf "$T"

# ---- TOOL-dWitnessedBar-2 AC6: THE UNWITNESSED PASS COMMIT, under each value of `hooks.bypass`. The
# ---- fixture's base commit adds the driver, so it carries `Commit-Checked` and is the anchor F8
# ---- derives; the run's pinned BASE is that commit. Past it, one pass commit carries no
# ---- `Commit-Checked:` trailer and one, the control, carries it. `refused` at HEAD exits 1 naming the
# ---- first and never the second; `allowed` lists it as a note and exits 0; `--preview` lists it under
# ---- either and exits 0. Staged red by deleting the policy read, so `refused` reads as `allowed`.
PK_DIR=$(resolve_kit_dir "$_rkd_py" policy policy.py "$HERE") || exit 2
seed_witness_fixture() { # hooks.bypass value · [noanchor] -> prints the fixture root; sets nothing else
  local T
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q . && git checkout -q -b main
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    mkdir -p ${PFX}${KIT_NAME} "${PFX}${PK_DIR##*/}" .governance memory/builds/tWit/spec
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-pass-order.sh" "$KIT/commit_trailers.py" ${PFX}${KIT_NAME}/
    # A driver that never carried the trailer: no commit of this history adds it, so no anchor.
    [ "${2:-}" != noanchor ] || sed -i 's/Commit-Checked/Commit-Unchecked/g' "${PFX}${KIT_NAME}/unattended.sh"
    cp "$SRC_ROOT/$PK_DIR"/*.py "$SRC_ROOT/$PK_DIR"/*.toml "${PFX}${PK_DIR##*/}/"
    rm -f "${PFX}${PK_DIR##*/}/kit.toml"
    printf '[hooks]\nbypass = "%s"\n' "$1" > .governance/policy.toml
    printf 'MEMORY_ROOT=memory\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
    { printf -- '---\nslug: tWit\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tWit-1\n---\n# tWit\n'
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      printf '| [ARCH-tWit-1 — unit](spec/s1.md) | 1 | 2 | OPEN | rev-1 | 2026-06-01 |\n'
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tWit/README.md
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    printf '# tWit\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\n## Parked\n' \
      "$(git rev-parse HEAD)" > memory/builds/tWit/RUN.md
    git add -A >/dev/null; git commit -q -m "run state" --no-verify
    printf 'one\n' > ${PFX}w1.sh; git add -A >/dev/null
    git commit -q -m "ARCH-tWit-1: past the hooks" -m "Pass: ARCH-tWit-1" --no-verify
    printf 'two\n' > ${PFX}w2.sh; git add -A >/dev/null
    git commit -q -m "ARCH-tWit-1: through the check" -m "Pass: ARCH-tWit-1
Commit-Checked: unattended@1.0" --no-verify
  ) >/dev/null 2>&1
  printf '%s' "$T"
}
SRC_ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)
for wv in refused allowed; do
  T=$(seed_witness_fixture "$wv")
  W_UN=$(git -C "$T" rev-parse --short=12 HEAD~1); W_OK=$(git -C "$T" rev-parse --short=12 HEAD)
  o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
  if [ "$wv" = refused ]; then
    _v=0; [ -f "$T/${PFX}${PK_DIR##*/}/presets.py" ] && [ ! -e "$T/${PFX}${PK_DIR##*/}/kit.toml" ] && _v=1
    same  "fixture: the policy kit's copy holds presets.py and no kit.toml" "$_v" "1"
    same  "unwitnessed under refused: the leg reds" "$rc" "1"
    has   "unwitnessed under refused: it names the commit made past the hooks" "$o" "$W_UN — a pass commit naming ARCH-tWit-1"
    has   "unwitnessed under refused: the FAILED line says why" "$o" "pass-order FAILED — hooks.bypass is refused at HEAD, and these pass commits carry no Commit-Checked: trailer, so each was made past the commit check"
  else
    same  "unwitnessed under allowed: the leg stays green" "$rc" "0"
    has   "unwitnessed under allowed: it lists the commit as a note" "$o" "pass-order: note — hooks.bypass is allowed at HEAD"
    has   "unwitnessed under allowed: the note names the commit" "$o" "$W_UN — a pass commit naming ARCH-tWit-1"
  fi
  hasnt "unwitnessed under $wv: the witnessed control is never listed" "$o" "$W_OK"
  has   "unwitnessed under $wv: the summary counts the range past the anchor" "$o" "1 unwitnessed pass commit(s) in 1 build range(s) past the Commit-Checked anchor"
  o=$(cd "$T" && bash "$LEG" --preview 2>&1); rc=$?
  same  "unwitnessed under $wv, --preview: exit status is not set" "$rc" "0"
  has   "unwitnessed under $wv, --preview: the commit is listed" "$o" "pass-order --preview: unwitnessed pass commits, under hooks.bypass $wv:"
  rm -rf "$T"
done
# ...and a history whose driver never carried the trailer has no anchor: no range is graded, and the
# summary says so rather than reporting a clean count.
T=$(seed_witness_fixture refused noanchor)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
has   "no anchor: the summary says no range is graded" "$o" "no Commit-Checked anchor in HEAD's history"
same  "no anchor: nothing is refused, exit code" "$rc" "0"
rm -rf "$T"

# ---- TOOL-dQuietDisk-2 AC2 AC3 AC7: THE HISTORY VERDICT STORE serves an outcome only while its key
# ---- holds. A warm store then gains, past its tip, a commit moving one unit's candidates, a moved
# ---- run-state `base:`, and a new build; each reds as a cold leg would. Items cut one byte short
# ---- regrade, so the output equals the run with no store at all. Staged red by serving the stored
# ---- outcome without the key: drop the candidate list and the base from the unit item's fields.
T=$(mktemp -d) || exit 2
( cd "$T" || exit 2
  git init -q . && git checkout -q -b main
  git config user.email t@t; git config user.name t; git config commit.gpgsign false
  mkdir -p ${PFX}${KIT_NAME} memory/builds/tQ/spec
  cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-pass-order.sh" "$KIT/commit_trailers.py" \
     "$KIT/history_store.py" ${PFX}${KIT_NAME}/
  printf 'MEMORY_ROOT=memory\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
  git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
  printf 'early\n' > ${PFX}q0.sh; git add -A >/dev/null; git commit -q -m "ARCH-tQ-1: early product" --no-verify
  { printf -- '---\nslug: tQ\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tQ-1\n---\n# tQ\n'
    printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
    for u in 1 2; do printf '| [ARCH-tQ-%s — unit](spec/q%s.md) | %s | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$u" "$u" "$u"; done
    printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tQ/README.md
  printf '# ARCH-tQ-1 — the unit\n\n**Status:** CLOSED · rev-1 · 2026-06-02 · node t · Tier-2 · base 0123abcd\n\n## 2. Scope (IN)\n\n- S1 a real scope item.\n\n## 6. Acceptance criteria\n\n- AC1 something observable.\n\n## 7. Gates\n\n- a gate.\n\n## 8. Open questions\n\nnone\n' > memory/builds/tQ/spec/q1.md
  git add -A >/dev/null; git commit -q -m "records(tQ): open the build" --no-verify
  printf '# tQ\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\n## Parked\n' "$(git rev-parse HEAD)" > memory/builds/tQ/RUN.md
  git add -A >/dev/null; git commit -q -m "run state" --no-verify
  printf 'one\n' > ${PFX}q1.sh; git add -A >/dev/null; git commit -q -m "ARCH-tQ-1: build the thing" --no-verify
) >/dev/null 2>&1
HS_DIR="$T/.git/history-verdicts/v1/pass-order"
( cd "$T" && bash "$LEG" ) >/dev/null 2>&1; o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store warm: a conforming history stays green, exit code" "$rc" "0"
q_n=$(find "$HS_DIR/items" -type f 2>/dev/null | grep -c .)
same  "store warm: the cold run wrote unit items" "$([ "$q_n" -gt 0 ] && echo some)" "some"
Q_EARLY=$(git -C "$T" log --format=%h --grep='early product' -1)
# AC3 - one unit's candidates move: an unbuilt unit gains a product commit past the stored tip
( cd "$T" && printf 'two\n' > ${PFX}q2.sh && git add -A >/dev/null && git commit -q -m "ARCH-tQ-2: build the thing" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store moved candidates: the unit is regraded and reds, exit code" "$rc" "1"
has   "store moved candidates: the unit built with no spec is named" "$o" "ARCH-tQ-2 — BUILT at"
hasnt "store moved candidates: the unit whose key held is not named" "$o" "ARCH-tQ-1 — BUILT at"
# AC3 - the build's base moves earlier, past a commit that named a unit before its spec existed
( cd "$T" && sed -i "s/^base: .*/base: $(git rev-parse HEAD~5)/" memory/builds/tQ/RUN.md && git add -A >/dev/null \
  && git commit -q -m "run state: an earlier base" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store moved base: exit code" "$rc" "1"
has   "store moved base: the early build commit is named" "$o" "ARCH-tQ-1 — BUILT at $Q_EARLY with NO tracked spec"
# AC2 - a new build folder past the stored tip, its one CLOSED unit built with no spec
( cd "$T" && mkdir -p memory/builds/tR && sed 's/tQ/tR/g; /tR-2/d' memory/builds/tQ/README.md > memory/builds/tR/README.md \
  && git add -A >/dev/null && git commit -q -m "records(tR): open the build" --no-verify \
  && printf 'r\n' > ${PFX}r1.sh && git add -A >/dev/null && git commit -q -m "ARCH-tR-1: build the thing" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store new build: exit code" "$rc" "1"
has   "store new build: its unit is named" "$o" "ARCH-tR-1 — BUILT at"
# dBoundRoles' reconcile - the fork record's cutoff is an input of the grade (TOOL-dBoundRoles-11 S3), so a key
# without it serves a verdict graded under another cutoff: a warm store over a tree whose cutoff moves, and
# nothing else, writes new items. Staged red on the key with FORK_RECORD_CUTOFF dropped, where the count holds.
( cd "$T" && bash "$LEG" ) >/dev/null 2>&1; q_n=$(find "$HS_DIR/items" -type f 2>/dev/null | grep -c .)
printf 'FORK_RECORD_CUTOFF="2026-01-01"
' > "$T/.memory-tree.conf"
( cd "$T" && bash "$LEG" ) >/dev/null 2>&1; q_m=$(find "$HS_DIR/items" -type f 2>/dev/null | grep -c .)
same  "store moved record cutoff: the units are regraded under the new cutoff" "$([ "$q_m" -gt "$q_n" ] && echo some)" "some"
rm -f "$T/.memory-tree.conf"
# AC7 - every item cut one byte short regrades: the output equals a run with no store at all
o=$(cd "$T" && bash "$LEG" 2>&1)
for f in $(find "$HS_DIR/items" -type f 2>/dev/null); do truncate -s -1 "$f"; done
o2=$(cd "$T" && bash "$LEG" 2>&1)
rm -rf "$HS_DIR"; o3=$(cd "$T" && bash "$LEG" 2>&1)
same  "store torn: items cut short read as a regrade" "$o2" "$o3"
same  "store torn: the warm output equals the storeless one" "$o" "$o3"
rm -rf "$T"

# ---- TOOL-aIndexedAnchor-2 AC2 AC3 AC4: ANOTHER BUILD'S BACKLOG ROW AND README ARE RECORDS. A spec
# ---- commit that also writes a sibling build's `BACKLOG.md` row and `README.md` is not the unit's
# ---- build commit, while a commit naming the unit that touches a sibling `BACKLOG.md` AND a product
# ---- file still is. Staged red by deleting the two sibling patterns from `build_commit`'s grep: the
# ---- spec half then names its spec commit, and the product half stays red either way.
for half in spec product; do
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q . && git checkout -q -b main
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    mkdir -p ${PFX}${KIT_NAME} memory/builds/tS/spec memory/builds/tP
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-pass-order.sh" "$KIT/commit_trailers.py" ${PFX}${KIT_NAME}/
    printf 'MEMORY_ROOT=memory\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
    printf -- '---\nslug: tP\nnode: t\nopened: 2025-06-01\nstreams: tooling\nroster: ARCH\n---\n# tP\n' > memory/builds/tP/README.md
    printf '# tP backlog\n' > memory/builds/tP/BACKLOG.md
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    { printf -- '---\nslug: tS\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tS-1\n---\n# tS\n'
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      printf '| [ARCH-tS-1 — unit](spec/s1.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |\n'
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tS/README.md
    S1_FMT='# ARCH-tS-1 — the unit\n\n**Status:** CLOSED · rev-1 · 2026-06-02 · node t · Tier-2 · base 0123abcd\n\n## 2. Scope (IN)\n\n- S1 a real scope item.\n\n## 6. Acceptance criteria\n\n- AC1 something observable.\n\n## 7. Gates\n\n- a gate.\n\n## 8. Open questions\n\nnone\n'
    if [ "$half" = spec ]; then
      printf "$S1_FMT" > memory/builds/tS/spec/s1.md; printf -- '- ARCH-tS-1 the ask\n' >> memory/builds/tP/BACKLOG.md; printf 'one line\n' >> memory/builds/tP/README.md
      git add -A >/dev/null; git commit -q -m "spec ARCH-tS-1 authored" --no-verify
      printf 'one\n' > ${PFX}s1.sh; git add -A >/dev/null; git commit -q -m "ARCH-tS-1: build the thing" --no-verify
    else
      git add -A >/dev/null; git commit -q -m "records(tS): open the build" --no-verify
      printf 'one\n' > ${PFX}s1.sh; printf -- '- ARCH-tS-1 the ask\n' >> memory/builds/tP/BACKLOG.md
      git add -A >/dev/null; git commit -q -m "ARCH-tS-1: build the thing" --no-verify
      printf "$S1_FMT" > memory/builds/tS/spec/s1.md; git add -A >/dev/null; git commit -q -m "spec ARCH-tS-1 written afterwards" --no-verify
    fi
  ) >/dev/null 2>&1
  o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
  if [ "$half" = spec ]; then
    same  "sibling records: a spec commit writing them is not the build commit, exit code" "$rc" "0"
    has   "sibling records: the one closed unit is graded" "$o" "graded 1 closed unit"
    hasnt "sibling records: nothing is reported as a violation" "$o" "FAILED"
    has   "sibling records: the exclusion line names the surface" "$o" "<build folder> <every build's BACKLOG.md and README.md>"
  else
    S_BUILT=$(git -C "$T" log --format=%h --grep='build the thing' -1)
    same  "sibling records: a product commit touching one is still the build commit, exit code" "$rc" "1"
    has   "sibling records: the product commit is named" "$o" "ARCH-tS-1 — BUILT at $S_BUILT"
  fi
  rm -rf "$T"
done

# ---- TOOL-aForeignRunner-3 AC6: THE FILE LISTS COME IN ONE READ. Every candidate commit of a unit the store did
# ---- not answer is asked of one `git show`, so the leg starts no `git show --name-only` per unit. A `git`
# ---- first on PATH logs each such call, over a build of two units and over one of four. Staged red by
# ---- taking the leg's call of `read_commit_paths` out: the lone reads then grow with the units.
L_TREES=()
for k in 2 4; do
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q . && git checkout -q -b main
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    mkdir -p ${PFX}${KIT_NAME} memory/builds/tL/spec .git/po
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-pass-order.sh" "$KIT/commit_trailers.py" ${PFX}${KIT_NAME}/
    printf 'MEMORY_ROOT=memory\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    { printf -- '---\nslug: tL\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tL-1..%s\n---\n# tL\n' "$k"
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      for ((u = 1; u <= k; u++)); do printf '| [ARCH-tL-%s — unit](spec/s%s.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$u" "$u"; done
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tL/README.md
    git add -A >/dev/null; git commit -q -m "records(tL): open the build" --no-verify
    for ((u = 1; u <= k; u++)); do
      printf '%s\n' "$u" > "${PFX}l$u.sh"; git add -A >/dev/null; git commit -q -m "ARCH-tL-$u: build the thing" --no-verify
    done
    L_GIT=$(command -v git)
    printf '#!/usr/bin/env bash\ncase " $* " in *" show "*" --name-only --stdin "*) echo batch >> "%s" ;; *" show "*" --name-only "*) echo lone >> "%s" ;; esac\nexec "%s" "$@"\n' \
      "$T/.git/po/log" "$T/.git/po/log" "$L_GIT" > .git/po/git
    chmod +x .git/po/git ) >/dev/null 2>&1
  o=$(cd "$T" && PATH="$T/.git/po:$PATH" bash "$LEG" 2>&1)
  has   "file lists: a build of $k units is graded" "$o" "graded $k closed unit"
  has   "file lists: its last unit is named at its build commit" "$o" "ARCH-tL-$k — BUILT at"
  same  "file lists: $k units take one batch and no lone read" "$(<"$T/.git/po/log")" "batch"
  L_TREES+=("$T")
done
# ...and nothing in the library forks more over four units than over two, with every walk through the candidate map
# (TOOL-aForeignRunner-1, the closing review's M7). The leg's own total grows per unit by design, so a site of
# its own must show as grown, which proves the reading can move. Staged red by a process put into
# `build_commit`'s visit, and by the map declared under another name.
_fcdir=$(resolve_kit_dir "$_rkd_py" gate-lint fork-count.sh "$HERE" 2>/dev/null) || _fcdir=""
if [ -n "$_fcdir" ]; then
  o=$(measure_leg_cost "${HERE%"$KIT_REL"}$_fcdir/fork-count.sh" "$LEG" "${L_TREES[@]}")
  has   "walk cost: the leg's own sites grow with the units" "$o" " check-pass-order.sh:"
  hasnt "walk cost: no site of the library grows with the units" "$o" " lib-unattended.sh:"
  same  "walk cost: every walk took the map and visited its unit's candidates alone" "${o##*$'\n'}" "walk ok"
else
  echo "skip walk cost: the library's fork sites and the walks' visits — no gate-lint kit holding fork-count.sh resolves here; no arm counted"
fi
rm -rf "${L_TREES[@]}"

echo "--- $n arms, exit $st"
exit $st
