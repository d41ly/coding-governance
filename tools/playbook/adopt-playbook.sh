#!/usr/bin/env bash
# adopt-playbook.sh — render the governance charter into a target, and verify it later.
#
#   bash <prefix>/playbook/adopt-playbook.sh --target <repo>            # write the region
#   bash <prefix>/playbook/adopt-playbook.sh --target <repo> --check    # assert it still matches
#   bash <prefix>/playbook/adopt-playbook.sh --selftest                 # the engine's own arms
#
# This is the shape every other adopter in this repo has, which is why the playbook entry no longer
# carries a `why_no_adopter` reason: installation stopped being a copy an operator finishes by hand.
#
# `--check` asserts TWO things with SEPARATE messages, because they are two questions: that the
# rendered region still equals a fresh render, and that no placeholder survived it. A target whose
# descriptor declares nothing for a key renders a region that is perfectly in sync and still tells
# the agent to invoke a placeholder's name.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)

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

PY_BIN=$(resolve_python "${PLAYBOOK_PY:-}") || exit 2

# The verbs this shim accepts, spelled here rather than only in the engine, so a reader of the
# adopter can see that `--check` exists without opening the Python. The engine parses argv itself;
# this case is a declaration, not a second parser.
case " $* " in
  *" --selftest "*) : ;;   # the engine's arms, over its own temp fixtures — no target is read
  *" --check "*)    : ;;   # the charter scope's compare: the region matches a fresh render, none survived
  *" --check-render "*) : ;;  # with --scope, one scope's compare; bare, the render gate over every scope
  *" --render-scope "*) : ;;  # write one scope: charter, or entry-files
  *)                : ;;   # write the region
esac

case " $* " in
  *" --selftest "*) ;;
  *) exec "$PY_BIN" "$HERE/render_playbook.py" "$@" ;;
esac

# THE PLANT TABLES' ROW RUNNER (TOOL-aHonedLegs-5). A table's rows start concurrently, `_pj` at a time, and
# are graded in table order, so every line printed and its order are those of a one-row-at-a-time run.
# init_plant_rows: sets the job bound `_pj` from the host's processor count, the chain run-gates.sh's
# `det_cores` reads, 1 where none reads and never above 8; makes the directory `_pd` the children write
# into, removed on every exit path by a trap that runs no `exit`; and zeroes the table sequence `_pt`.
init_plant_rows() {
  _pj=$(nproc 2>/dev/null)
  case "$_pj" in ''|0|*[!0-9]*) _pj=$(getconf _NPROCESSORS_ONLN 2>/dev/null) ;; esac
  case "$_pj" in ''|0|*[!0-9]*) _pj=${NUMBER_OF_PROCESSORS:-} ;; esac
  case "$_pj" in [1-8]) ;; ''|0*|*[!0-9]*) _pj=1 ;; *) _pj=8 ;; esac
  _pd=$(mktemp -d) || { echo "adopt-playbook: mktemp -d failed, and the plant rows keep each child's output in a file"; exit 2; }
  trap 'rm -rf "$_pd"' EXIT
  _pt=0
}
# run_plant_rows <label> <script> [<control plant>]: one `<plant and flags>|<exit>|<must print>|<must not
# print>` row per stdin line, each started as `<script> --fixture --plant <plant and flags>`, a row whose
# plant word is the control plant with `--fixture` alone, its output and exit code in files of its own under `_pd`. The table is
# waited for whole, then graded in table order; every failed row adds one to `_tf`. A child that wrote no
# exit code grades as a failed row. What this does not check: that two children share no path.
run_plant_rows() {
  _pt=$((_pt+1)); _pn=0
  while IFS='|' read -r _tp _trc _twant _tnot; do
    [ -n "$_tp" ] || continue
    _pn=$((_pn+1)); _pps[_pn]=$_tp; _prcs[_pn]=$_trc; _pwants[_pn]=$_twant; _pnots[_pn]=$_tnot
    _pa="--plant $_tp"; [ "${_tp%% *}" != "${3:-}" ] || _pa=
    # shellcheck disable=SC2086  # the plant field carries its own flags, word-split on purpose
    ( "$PY_BIN" "$2" --fixture $_pa >"$_pd/$_pt-$_pn.out" 2>&1; echo $? >"$_pd/$_pt-$_pn.rc" ) &
    [ $((_pn % _pj)) != 0 ] || wait
  done
  wait
  _pi=0
  while [ "$_pi" -lt "$_pn" ]; do
    _pi=$((_pi+1)); _tp=${_pps[_pi]}; _trc=${_prcs[_pi]}; _twant=${_pwants[_pi]}; _tnot=${_pnots[_pi]}
    _tout=$(<"$_pd/$_pt-$_pi.out"); _tgot=$(<"$_pd/$_pt-$_pi.rc")
    case "$_tgot:$_tout" in
      "$_trc:"*"$_twant"*)
        case "$_tout" in
          *"${_tnot:-<none>}"*) _tf=$((_tf+1)); printf 'arm FAIL  %s plant %s — printed %s\n' "$1" "$_tp" "$_tnot" ;;
          *) printf 'arm ok    %s plant %s\n' "$1" "$_tp" ;;
        esac ;;
      *) _tf=$((_tf+1)); printf 'arm FAIL  %s plant %s — wanted rc=%s + %s, got rc=%s\n' "$1" "$_tp" "$_trc" "$_twant" "$_tgot"
         printf '      %s\n' "${_tout//$'\n'/$'\n'      }" ;;
    esac
  done
}
"$PY_BIN" "$HERE/render_playbook.py" "$@" || exit $?
init_plant_rows

# THE SIBLING KITS EACH PLANT BLOCK REACHES (PLAY-dOrderedCharter-77 S11). A block's arms reach a kit this
# one does not carry: the layer and tag blocks `memory-tree`, the edge block `roles`, the load-set block
# `roles` and `policy`, the kit-factory block `memory-tree` and `policy`, the policy-namespace block `memory-tree` and `policy`, the number-arm block
# `memory-tree`, `roles` and `govkit`. Where one does not resolve, as at a `playbook-render` install without it, the
# block prints `UNARMED — the <block> plants: no <home> kit in this install` and runs none of its arms;
# at gov every kit resolves and every arm runs. What this does not check: a block whose arms reach a kit
# only on some plants is unarmed whole where that kit is absent.
# check_sibling_kit <home> <anchor>: 0 where this kit's own policy_value.resolve_kit_dir finds the kit.
check_sibling_kit() {
  "$PY_BIN" -I -c 'import sys; sys.path.insert(0, sys.argv[1]); from policy_value import resolve_kit_dir
resolve_kit_dir(sys.argv[2], sys.argv[3], sys.argv[1])' "$HERE" "$1" "$2" >/dev/null 2>&1
}

# THE LAYER CHECK'S ARMS (PLAY-dOrderedCharter-16 S9). Each row plants one case into the check's own
# scratch tree, `<plant>|<exit>|<a line it must print>`; the exit and the named line are asserted
# together, so a check turned into a printer reds here. `none` is the control, green with no edge.
_uk=; check_sibling_kit memory-tree import_walk.py || _uk=memory-tree
if [ -n "$_uk" ]; then echo "UNARMED — the layer check's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows layers "$HERE/check_layers.py" none <<'PLANTS'
none|0|0 allowed, 0 red; 0 contract red(s)
import|1|tools/corekit/core.py:9 · import · core kit corekit depends on non-core kit mapkit
dynamic|1|tools/corekit/core.py:10 · dynamic · core kit corekit depends on non-core kit mapkit
dynamic|1|tools/corekit/core.py:11 · dynamic · core kit corekit depends on non-core kit mapkit
probe|1|tools/corekit/core.py:9 · probe · core kit corekit depends on non-core kit mapkit
copy|1|tools/corekit/core.py:10 · copy · core kit corekit depends on non-core kit mapkit
shell|1|tools/corekit/run.sh:4 · shell · core kit corekit depends on non-core kit expkit
requires-if|1|tools/corekit/kit.toml:4 · requires-if · core kit corekit depends on non-core kit expkit
unslotted|1|tools/corekit/core.py:7 · import · core kit corekit depends on non-core kit mapkit
slotted --list|0|layers: edge tools/corekit/core.py:7 · import · corekit -> mapkit · allowed
flat-slotted --list|0|layers: edge tools/flatgo:2 · shell · flatkit -> expkit · allowed
flat-literal|1|optional row part 'tools/flatgo' spells the tool root literally: spell it {prefix}/flatgo
ex1-pair|1|row 'layer.exp' uses point.exp.hook, which 'layer.exp2' declares
no-layer|1|descriptor tools/mapkit/kit.toml declares no layer
no-layer|1|0 allowed, 0 red; 1 contract red(s)
shared-layer|1|sits in a shared directory, which holds no layer, and names layer 'layer.core'
unknown-layer|1|descriptor tools/mapkit/kit.toml names layer 'layer.nowhere', which no row holds
undeclared-point|1|row 'layer.exp' uses point.core.missing, which 0 core row(s) declare
quoted|1|tools/corekit/run.sh:6 · probe · core kit corekit depends on non-core kit expkit
quoted|1|0 allowed, 1 red;
unshipped|1|tools/corekit/core.py:9 · probe · core kit corekit depends on non-core kit mapkit
unshipped|1|0 allowed, 1 red;
unparsable|2|layers: UNREADABLE tools/corekit/core.py (SyntaxError
role-on-expansion|1|layers: RED role gov-builder: a role file at layer 'layer.core', a slot the expansion row(s) 'layer.exp' register
roles-on-core|1|layers: RED row 'layer.core': a core row carries a `roles` list
core-programs|1|layers: RED row 'layer.core': a core row carries a `programs` list
bad-program|1|layers: RED row 'layer.exp': its `programs` entry 'item.kits' is not a
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf layer-check arm(s) failed"; exit 1; fi
echo "PASS — the layer check's plants"
fi

# THE KIT FACTORY'S ARMS (DEPL-dShippedRelease-10, its New arm line). Each row runs `kit_factory.py --fixture` over
# one plant in its own scratch tree, the same row shape: each conformance arm's failing case, an empty population
# refused, a tree holding neither registry not red, `none` admitted only on a kit shipping nothing, a sibling
# edge graded both ways and so a policy key, the factory's kit passing its own gate and its refusals, a kit with no purpose, a kit
# marked not installable that ships a file, says no reason or declares a leg, and one that does none of those, a `requires` cycle
# named, and a floor declaration of one number refused. `none` is the control.
_uk=; check_sibling_kit memory-tree import_walk.py || _uk=memory-tree
check_sibling_kit policy policy.py || _uk=${_uk:-policy}
if [ -n "$_uk" ]; then echo "UNARMED — the kit factory's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows kit-factory "$HERE/kit_factory.py" none <<'PLANTS'
none|0|conform · green · 2 descriptor(s) graded, 0 red
unknown-key|1|red · unknown-key · kit beta (
missing-required|1|key `scope` is absent, and every row carries it
no-purpose|1|red · required · kit beta (tools/beta/kit.toml) · key `purpose` is absent
blank-purpose|1|red · required · kit beta (tools/beta/kit.toml) · key `purpose` does not read: it is blank
wrong-type|1|key `requires` is str 'alpha', not list
no-descriptors|2|refused · no kit descriptor under
unresolved-record|1|records names 'no-such-record', which no row of record-kinds.toml holds
unresolved-policy|1|policies names 'no.such.key', which no row of catalogue.toml holds
undeclared-policy|1|tools/beta/part.py line 5 quotes the policy key a.b, which `policies` leaves out
declared-policy|0|conform · green
undeclared-policy-lib|1|tools/lib/reader.py line 4 quotes the policy key a.b, which `policies` leaves out
no-registries|0|not graded here · arm records
no-registries|0|not graded here · arm policies|kit-factory: red ·
none-version|1|version_from declares none and the kit ships
none-no-files|0|conform · green
lib-kept|0|conform · green · 3 descriptor(s) graded, 0 red
lib-landable|1| · installable is false and a [[files]] row '**' lands in a target
lib-no-reason|1| · installable is false and `why_not_installable` says nothing
lib-gate-leg|1|it declares the gate leg 'fixture leg', which only an install receives
undeclared-edge|1|probes for the kit alpha, which requires, requires_if and resolves leave out
resolved-edge|0|conform · green
stale-resolves|1|resolves names alpha, which no file it ships probes for
requires-cycle|2|alpha -> beta -> alpha
malformed-floor|2|the interpreter floor does not read
new-kit|0|conform · green · 3 descriptor(s) graded, 0 red
new-kit|0|added the [[entry]] row to
new-taken|2|fixture-kit is taken
new-layer|2|'layer.nosuch' is no layer of layers.toml
new-name|2|'Bad_Name' is outside
new-purpose|2|--purpose says in one line what the kit is for, and it is blank
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf kit-factory arm(s) failed"; exit 1; fi
echo "PASS — the kit factory's plants"
fi

# THE TAG RESOLVER'S ARMS (PLAY-dOrderedCharter-19 S13, S14). Each row runs `gov_tag.py --fixture` over one
# plant in its own scratch repository, `<plant and --set flags>|<exit>|<a line it must print>|<a line it
# must not print>`, the last field optional; exit and lines are asserted together. Every policy key a plant
# reads is `--set`, so no row reads a policy file. The two `unclosed-` rows are PLAY-dOrderedCharter-68's: a
# fence that never closes is red on a live page and printed on a frozen record. The rows from `bad-ns` on are
# PLAY-dOrderedCharter-10's nine plants, the shape check and the joins; `dead-selector` and `file-name` print their second half's
# exit on a `rc=` line, read here as a line. PLAY-dOrderedCharter-75's `unscoped-unit`, beside them, leaves
# the `reader` join unarmed under a unit row with no `scope`; PLAY-dOrderedCharter-88's `every-selector` reads a
# unit scoped `reader.every` as selected by every reader. Then four are PLAY-dOrderedCharter-44's: the index's
# freshness keyed on blob, extractor and version, and its schema stamp. Then three rows are
# PLAY-dOrderedCharter-51's two plants: worktrees whose extractor bytes differ, three of them since
# PLAY-dOrderedCharter-55, keep their rows apart,
# re-parse nothing on a second alternating round, and `--gc` collects the pruned one's version; a worktree
# is never served another version's rows of a tree already built. Then TOOL-dBridgedDrive-1's: what a kit outside the
# repository builds first is served to no kit inside it. Then PLAY-dOrderedCharter-55's four: a
# helper's edit re-runs the extractor importing it, a schema rebuild completes in place under a held
# reader, a removed extractor's stored rows are never served, and a worktree read under a second spelling
# of its path keeps its dirty rows while a pruned one's leave. The rows after them are
# PLAY-dOrderedCharter-22's `purpose` arm: the namespace rows' `owner` and `purpose-source`, and the chain
# registry joined to the fixture design's view; `pending-source` and `new-no-purpose` print their second
# half's exit on a `rc=` line. An owner the chain registry lacks prints unarmed and is never red, and a
# native class of such an owner too, beside a held owner's class that still reds (PLAY-dOrderedCharter-78).
# Then PLAY-dOrderedCharter-69's `git-env`: the `two-versions` and the edge
# grammar's `resolve-tag` fixtures, run as children under an exported `GIT_DIR`, touch only their scratch. The
# next six rows are PLAY-dOrderedCharter-70's: a TOML row placed on its own `tag =` line, a staged rename
# serving the new name alone, and a charter moved by a committed and by an uncommitted conf edit; between
# them, PLAY-dOrderedCharter-49's two: a dirty row leaves with its reverted edit, and a worktree re-created at
# a gone one's path inherits none of its rows. The last six rows are TOOL-dTotalRecall-9's `memory-records`:
# the five memory namespaces over a fixture build record whose untagged `## Findings` repeats, a legacy spec
# whose `## 1. Goal` maps to `section.goal`, a pocket kind's `record.<kind>` citation resolved by its
# registry row and an empty `feature` namespace printed unarmed. The two rows before them are TOOL-dTotalRecall-10's `repeat-heading`: a
# repeated `##` heading derives `-2`, a later heading folding to that suffix searches past it to `-2-2`, the
# second section serves its own text, and `check` grades no derived anchor for uniqueness. What they do not
# check: a repeat across `##` and `###`, which the `doc` namespace does not derive. The last eight rows are
# TOOL-dWellOiledMachine-20's: `hook` members from a core kit's and an expansion kit's fragment, the row minted
# anywhere so neither reds `owned` and its path-only purpose source reds nothing; a `point` member shown and
# its purpose read, beside an unregistered citation that reds; a `declares` word of the layer register red
# until its registry row lands, a `uses` word never graded; and `hook.sh` read as a file name, never a citation.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
if [ -n "$_uk" ]; then echo "UNARMED — the tag resolver's plants: no $_uk kit in this install"; else
_tk="--set tags.bare-refs=charter-only --set tags.retired-cites=refuse-new"
_tf=0
run_plant_rows tags "$HERE/gov_tag.py" <<PLANTS
none $_tk|0|tags: green · 0 red
rebuild|0|dumps equal
two-paths|0|incremental rows equal a cold build's
dirty|0|both worktrees share one index|SERVES ANOTHER'S
one-commit|0|built, 1 blob parsed
slice --set tags.slice=leaf|0|tags: layer.memory · tools/corekit/core.tags:3|layer.memory.recall
slice --set tags.slice=subtree|0|tags: layer.memory.recall · tools/corekit/core.tags:4
retired $_tk|1|new text cites retired practice.old
retired --set tags.retired-cites=warn --set tags.bare-refs=charter-only|0|tags: WARN memory/guides/ALPHA.md:11 · new text cites retired practice.old
retired --set tags.retired-cites=allow --set tags.bare-refs=charter-only|0|tags: green · 0 red|cites retired
retired-old $_tk|0|tags: green · 0 red
retired-reminted $_tk|1|retired name minted again · practice.old
retired-reminted --set tags.retired-cites=warn --set tags.bare-refs=charter-only|1|retired name minted again · practice.old
retired-reminted --set tags.retired-cites=allow --set tags.bare-refs=charter-only|1|retired name minted again · practice.old
bare $_tk|0|bare \`land\` -> practice.land
bare --set tags.bare-refs=unique --set tags.retired-cites=refuse-new|1|bare \`memory\` is ambiguous: layer.memory and practice.memory
bare --set tags.bare-refs=never --set tags.retired-cites=refuse-new|1|bare \`land\` outside the charter
bare-charter --set tags.bare-refs=never --set tags.retired-cites=refuse-new|0|tags: green · 0 red
owned $_tk|1|kit expkit (layer.exp) mints layer.fixture-x in core namespace layer
owned-core $_tk|0|tags: green · 0 red
scope $_tk|0|tags: unarmed unit (1 not graded)|· unresolved ·
scope-guide $_tk|1|memory/guides/ALPHA.md:13 · unresolved · \`doc.nope\` names no row
unclosed-fence $_tk|1|· unclosed fence ·|· unresolved ·
unclosed-record $_tk|0|unclosed fence, frozen record, printed
bad-ns $_tk|1|· shape · step.build · namespace 'step' is not registered
bad-seg $_tk|1|· shape · layer.Memory · segment 'Memory' is outside
long-tag $_tk|1|· over 64 bytes (66)
ns-word $_tk|1|· shape · practice.repo.x · first segment 'repo' is a namespace word
none $_tk|0|tags: green · 0 red|namespace word
policy-ns-word $_tk|1|· shape · policy.step.timeout · first segment 'step' is a namespace word
loop-rows $_tk|0|tags: plant loop-rows · where: rc=0 0, check: rc=0
loop-bad-seg $_tk|1|· shape · step.Plan · segment 'Plan' is outside
command-rows $_tk|1|\`command.corekit.old\` is cited and undeclared in command|\`command.corekit.new\`
ns-word-leaf $_tk|0|tags: green · 0 red|namespace word
leg-rows $_tk|0|tags: plant leg-rows · where: rc=0, check: rc=0
pack-rows $_tk|0|tags: plant pack-rows · members pack.ratchet pack.tags, check: rc=0
check-rows $_tk|0|members check.memory-tree.23 check.unattended.23, check: rc=0
check-rows $_tk|0|tags: unarmed check (0 not graded)
escaped-word $_tk|1|namespace row 'a.b' is outside seg, so no tag is graded against it
escaped-word $_tk|1|· shape · a.b.c · namespace 'a' is not registered
unregistered-cite $_tk|1|\`layer.nowhere\` is cited and undeclared in layer
dead-selector $_tk|1|\`reader.ghost\` is declared and selects no unit
dead-selector $_tk|1|unused, a descriptor (not red): layer.memory layer.memory.lexicon
dead-selector $_tk|1|without reader.ghost: rc=0
unscoped-unit $_tk|0|tags: join reader · selects · unarmed|is declared and selects no unit
every-selector $_tk|0|tags: green · 0 red|is declared and selects no unit
empty-ns $_tk|0|tags: join kind · unarmed|\`kind.x\`
file-name $_tk|0|1 file names not graded
file-name $_tk|0|· unresolved · \`kit.toml\` names no row
file-name $_tk|0|no tracked kit.toml: rc=1
new-extractor|0|incremental rows equal a cold build's|old blobs: 0
extractor-edit|0|the others ran 0 times, 4 skipped as fresh; 0 rows of the old version
tagless|0|1 blob parsed after one file changed, 0 on a build with no change
schema|0|tag-index — rebuilt: schema 0 to
two-versions|0|round 2 parsed 0 and 0 and 0 blobs; 3 versions of fixture_tags:extract_declared held side by side|DIFFER
two-versions|0|--gc left 0 rows of its version; the live dump unchanged
served-across|0|served 0 rows of one's version, and one serves 1
outside-kit|0|each kit served its own build|FAILED
helper-edit|0|after the helper edit fixture_tags:extract_declared re-ran over 2 blobs, 0 skipped as fresh
held-open|0|the rebuild completed under a held reader|DIFFER
held-open|0|the file is index-s
queued-writers|0|both writers green|DIFFER
extractor-removed|0|the removed extractor's stored rows: 4, served: 0;|DIFFER
worktree-spelling|0|served its own edit · 1 dirty rows kept under its key after the sweep, 0 of the pruned worktree's left
none $_tk|0|tags: purpose · no chain to read
no-owner $_tk|2|namespace row 1 lacks owner
ghost-owner $_tk|0|tags: purpose · owner 'dGhost' · unarmed|names no build of
foreign-native $_tk|0|family-id (owner dGhost) · unarmed|resolves nothing
held-native $_tk|1|family-id (owner fixture) · resolves nothing
no-purpose-source $_tk|2|namespace row 1 lacks purpose-source
bad-purpose-source $_tk|1|namespace 'doc' · purpose-source 'AGENTS.md#practices' reads a field in a .md file
member-no-field $_tk|1|namespace 'doc' · member doc.beta (memory/guides/BETA.md) lacks h1
kit-no-purpose $_tk|1|namespace 'kit' · member kit.expkit (tools/expkit/kit.toml) lacks purpose|member kit.corekit
pending-source $_tk|0|tags: purpose · pending reader · {prefix}/playbook/readers.toml#why
pending-source $_tk|0|members, 3 path-only, pending 1
pending-source $_tk|0|/readers.toml) lacks why
pending-source $_tk|0|readers.toml landed with a member lacking why: rc=1
registry-ghost $_tk|1|registry row 'dGhost' names no build of the design view
registry-missing $_tk|1|chain build 'dFixtureTwo' of the design view has no registry row
registry-joined $_tk|0|2 registry rows joined to 2 view builds, 2 rows awaiting PM-5's review
new-no-purpose $_tk|1|registry row 'dFixtureNew' carries no purpose, and no baseline [chain] row names it
new-no-purpose $_tk|1|with a purpose: rc=0
git-env|0|tags: plant git-env · both children green, core.bare false, the outer index unchanged
toml-row|0|tags: plant toml-row · rows [('practice.a', 'tag', 4, 5), ('practice.b', 'tag', 8, 9)] on their own lines
dirty-rename|0|doc.alpha resolves to [] and doc.beta to ['memory/guides/BETA.md']
dirty-revert|0|the committed text served once reverted|STILL SERVED
worktree-recreate|0|the re-created worktree serves the committed text|INHERITS
charter-warm|0|incremental rows equal a cold build's
charter-warm|0|doc.charter resolves to ['CHARTER2.md']
charter-dirty|0|incremental rows equal a cold build's
charter-dirty|0|doc.charter resolves to ['CHARTER2.md']
reference-row $_tk|0|h1 = "The fixture's reference page"|lacks h1
reference-row $_tk|0|show: rc=0, check: rc=0
reference-no-h1 $_tk|1|member doc.reference.fixture (|resolves to no row
reference-no-h1 $_tk|1|/references.toml) lacks h1
repeat-heading $_tk|0|tags: plant repeat-heading · sections findings findings-2 findings-2-2
repeat-heading $_tk|0|tags: green · 0 red|doc.repeat#findings
memory-records $_tk|0|section 5 feature 0 class 1 marker 1
memory-records $_tk|0|tags: plant memory-records · record rows record.research=2026-01-01-build-TOOL-bFix-1-research-1
memory-records $_tk|0|tags: plant memory-records · section.goal memory/builds/bFix/spec/2026-01-01-spec-TOOL-bFix-1.md
memory-records $_tk|0|tags:   the second findings|tags:   the first findings
memory-records $_tk|0|tags: record.witness · |resolves to no row
memory-records $_tk|0|tags: unarmed feature (0 not graded)
hook-member $_tk|0|members hook.exp-hook hook.scratch-guard, show: rc=0, check: rc=0|· owned ·
hook-member $_tk|0|tags: hook.scratch-guard · tools/corekit/scratch-guard.fragment|namespace 'hook'
hook-member $_tk|0|json:2-2 · tag
point-member $_tk|1|members point.spawn-backends, show: rc=0, check: rc=1|point.spawn-backends (
point-member $_tk|1|· unresolved · \`point.nowhere\` names no row
layer-point $_tk|1|toml:4 · unresolved · \`point.memory.record-home\` names no row|point.memory.nowhere
layer-point $_tk|1|tags: plant layer-point · with its row added: rc=0
hook-filename $_tk|0|1 file names not graded|\`hook.sh\` names no row
hook-filename $_tk|0|tags: green · 0 red
PLANTS
# THE NAMESPACES VERB (TOOL-dFurnishedOrders-73 S6), outside the plant rows since it takes no fixture. The roles kit
# reads it by subprocess and its own suite stands a stub in for it, so the real verb's output shape is held here: run
# in the scratch directory, which no repository holds, it prints each registry row's `ns` in order and exits 0, and
# without `--json` it exits 2 naming the flag. What this does not check: any other key of a row.
(cd "$_pd" && "$PY_BIN" - "$HERE") <<'NAMESPACES' || _tf=$((_tf+1))
import json, pathlib, subprocess, sys, tomllib
sys.stdout.reconfigure(encoding="utf-8")
kit = pathlib.Path(sys.argv[1])
def ask(*flags):
    return subprocess.run([sys.executable, "-B", str(kit / "gov_tag.py"), "namespaces", *flags], capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=120)
said, bare = ask("--json"), ask()
want = [r["ns"] for r in tomllib.loads((kit / "namespaces.toml").read_text(encoding="utf-8"))["namespace"]]
try:
    got = [r["ns"] for r in json.loads(said.stdout)]
except (ValueError, KeyError, TypeError) as e:
    got = "no list of ns rows, %s %s" % (type(e).__name__, e)
bad = []
if said.returncode != 0 or got != want or not want:
    bad.append("--json exited %d with %s, wanted %s %s" % (said.returncode, got, want, said.stderr.strip()[-300:]))
if bare.returncode != 2 or "--json" not in bare.stderr.splitlines()[-1]:
    bad.append("without --json it exited %d saying %s" % (bare.returncode, bare.stderr.strip()[-300:]))
print("\n".join("arm FAIL  tags namespaces — " + b for b in bad) or "arm ok    tags namespaces")
sys.exit(1 if bad else 0)
NAMESPACES
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf tag-resolver arm(s) failed"; exit 1; fi
echo "PASS — the tag resolver's plants"
fi

# THE POLICY NAMESPACE'S ARMS (TOOL-dDeclaredLoop-18 S6). Two tag-resolver plants that reach the policy kit:
# the installed catalogue's literal names all members and its placeholder prefixes all families, counted
# against the plant's own parse; and a citation under a family declared only where the policy kit's matcher
# finds its row. What this does not check: what a placeholder segment stands for.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
check_sibling_kit policy policy.py || _uk=${_uk:-policy}
if [ -n "$_uk" ]; then echo "UNARMED — the policy namespace's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows tags "$HERE/gov_tag.py" <<PLANTS
policy-catalogue $_tk|0|tags: plant policy-catalogue ·
policy-family $_tk|1|\`policy.review.build.nope\` is cited and undeclared in policy|\`policy.review.build\`
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf policy-namespace arm(s) failed"; exit 1; fi
echo "PASS — the policy namespace's plants"
fi

# THE NUMBER ARM'S ARMS (TOOL-aScopedCheck-1, its closing review's M3). Two plants of `writing_practice.py`, each
# its own judge: a run over named files, and one figure beside and inside a saved prompt log. Their fixture reads
# gov's `[[ledger]]` tables, so an install without the deployer runs neither. What this does not check: the
# module's other plants, which no row runs.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
check_sibling_kit roles roles_lib.py || _uk=${_uk:-roles}
check_sibling_kit govkit registry.toml || _uk=${_uk:-govkit}
if [ -n "$_uk" ]; then echo "UNARMED — the number arm's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows writing-practice "$HERE/writing_practice.py" <<'PLANTS'
named-files|0|the untracked record: rc=1, its figure red
log-fact|0|the red files are the 5 beside the log, the log counted as passed over
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf number-arm arm(s) failed"; exit 1; fi
echo "PASS — the number arm's plants"
fi

# THE ROLE AND FIELD NAMESPACES' ARMS (TOOL-dBoundRoles-14 S8). Three tag-resolver plants that reach the roles
# kit's `check_roles.py --print-tag-rows` by subprocess: two role files as `role` members beside a guide whose
# misspelt citation alone reds; the role binding join red both ways over one manifest whose second unit
# puts `scope` before `tag`, then green with gov-builder citing yagni alone; and the installed read-key
# literal and workflow table as `field` members, each once, beside a misspelt citation. The `workflow-rows`
# rows (TOOL-dBoundRoles-20 AC1): the installed workflow table's entries as `workflow` members tagged from
# their names, and the fixture overlay's `[[workflow]]` row as `workflow.adopter.triage`, beside a misspelt
# citation; red where the extractor reads gov's table alone. What this does not check: whether a role's
# `rules` suits the units it binds, only that the two name each other.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
check_sibling_kit roles check_roles.py || _uk=${_uk:-roles}
if [ -n "$_uk" ]; then echo "UNARMED — the role and field namespaces' plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows tags "$HERE/gov_tag.py" <<PLANTS
role-rows $_tk|1|members role.gov-builder role.gov-skeptic, check: rc=1
role-rows $_tk|1|\`role.gov-buildr\` is cited and undeclared in role|\`role.gov-builder\` is cited
role-binding $_tk|1|instructions.toml:5 · role binding · unit unit.alpha binds yagni to role.gov-builder|unit unit.beta
role-binding $_tk|1|gov-builder.agent.md:2 · role binding · role.gov-builder cites verify, and no role-bound unit
role-binding $_tk|1|with gov-builder citing yagni alone: rc=0
field-rows $_tk|1|\`field.task.titel\` is cited and undeclared in field|\`field.task.title\` is cited
field-rows $_tk|1|field.task.title 1 · field.input.spec 1 · field.stage.spec-writer 1 · field.stage.skeptic 1
workflow-rows $_tk|1|members workflow.adopter.triage workflow.bookkeeping
workflow-rows $_tk|1|workflow.spec-review workflow.spec-write, check: rc=1
workflow-rows $_tk|1|\`workflow.spec-wrte\` is cited and undeclared in workflow|\`workflow.spec-write\` is cited
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf role and field namespace arm(s) failed"; exit 1; fi
echo "PASS — the role and field namespaces' plants"
fi

# THE TYPED-EDGE SITES' ARMS (TOOL-dLinkedLibrary-17 S7, its New arm line). Four tag-resolver plants, each the edges
# `read_tree_edges` reads at one site over memory-tree's and codebase-map's verbs run as processes: a note's span to
# its `gov:end` as `part-of` with its end line and an anchor as `implements` sourced at its definition; a class's
# three `from:` items as one `found-by` edge to the two review records, resolved, and `none — x` as none; a
# dossier's claimed key and attributed path as `part-of` its feature and its decision as none; and a log row's
# `decides=` targets with its first commit as one `decides` edge, listed by `bundle feature.alpha`. What this
# does not check: a site whose verb prints nothing at a tree it cannot read, which yields no edge.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
check_sibling_kit codebase-map gen_map.py || _uk=${_uk:-codebase-map}
if [ -n "$_uk" ]; then echo "UNARMED — the typed-edge sites' plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows tags "$HERE/gov_tag.py" <<PLANTS
edges-annotation|0|annotation · part-of · src/alpha.py · src/alpha.py lines 1-4 · feature.alpha
edges-annotation|0|tags: plant edges-annotation · annotation edges as expected
edges-class-from|0|tags: plant edges-class-from · class edges as expected
edges-dossier|0|tags: plant edges-dossier · dossier edges as expected
edges-decision-row|0|lists memory/DECISIONS.md:whole · decides ·
edges-decision-row|0|tags: plant edges-decision-row · decision edges as expected
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf typed-edge site arm(s) failed"; exit 1; fi
echo "PASS — the typed-edge sites' plants"
fi

# THE EDGE GRAMMAR'S ARMS (PLAY-dOrderedCharter-24 §4). Each row runs `edge_grammar.py --fixture` over one
# plant, the same row shape as the tag resolver's: the two-line block and a fenced line green, each
# malformed plant naming both its bad lines in one refusal, the closed set's reds, and a selector a fixture
# registry adds admitted with `edges.toml` unchanged. The rows from `promoted-elsewhere` on are
# PLAY-dOrderedCharter-28's §4 plants: the one-writer type, the pin reds, and each address form resolved
# over a scratch repository whose unit and clause texts moved under a second commit, beside the malformed
# section, block and note refs segment. The `leg-` rows are TOOL-dWitnessedBar-22's leg-row site, each its
# site named `gate-legs.json`: a `tests` target in a namespace the shipped registry lacks marked `unarmed`
# and counted, one in a registered namespace no tag is defined in read `unarmed`, a row's two edges resolved, and a
# rule-member `enforces` target marked and never resolved.
# The `cardinality-` rows are TOOL-dTotalRecall-22's: a declared row with its bound cut refused, the kind
# registry's mirror differing from the bounds in memory, and two branches each superseding one node, clean
# alone and red once merged clean; `cardinality-refused` is TOOL-dTotalRecall-53's refused record, and
# `prose-pass` a prose `Pass:` value that refuses no read. The join under the rows (TOOL-dTotalRecall-121 S11) fails where
# a plant `edge_grammar.py` admits opens no row of this block. What they do not check: a bound above 1, which
# no row declares; and what a joined row asserts.
_uk=; check_sibling_kit roles roles_lib.py || _uk=roles
if [ -n "$_uk" ]; then echo "UNARMED — the edge grammar's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows edges "$HERE/edge_grammar.py" <<'PLANTS'
good-block|0|edges: site.md:6 · tests · kit.y, kit.z
good-block|0|edges: inverse · feature.x implemented-by site.md:5
good-block|0|edges: inverse · kit.z tested-by site.md:6
good-block|0|edges: green · 2 edge(s)
fenced-edge|0|edges: green · 0 edge(s)|site.md:4
space-target|1|site.md:1: `**Edges:** tests=kit.y kit.z` holds the target 'kit.y kit.z', and a target holds no space; the grammar is
space-target|1|site.md:3: `**Edges:** tests=kit.y, kit.z` holds the target ' kit.z'
comma-in-pair|1|site.md:1: `**Edges:** tests,implements=kit.y` names the type 'tests,implements'
comma-in-pair|1|site.md:3: `**Edges:** tests=kit.y,,kit.z` holds an empty target
bracket-target|1|site.md:1: `**Edges:** tests=[kit.y]` holds the target '[kit.y]', and a target holds no bracket
bracket-target|1|site.md:3: `**Edges:** tests=kit.y,kit.z]` holds the target 'kit.z]'
two-types-one-line|1|site.md:1: `**Edges:** tests=kit.y tests=kit.z` carries a second `type=` pair
two-types-one-line|1|site.md:3: `**Edges:** implements=kit.y · tests=kit.z` carries a second `type=` pair
no-equals|1|site.md:1: `**Edges:** tests kit.y` holds no `type=` pair
no-equals|1|site.md: 2 edge line(s) refused
unregistered-type|1|edges: site.md:1 · frobs · is no type of edges.toml's closed set
declared-inverse|1|edges: site.md:1 · implemented-by · is the inverse of implements
declared-cites|1|edges: site.md:1 · cites · is derived
outside-to|1|edges: site.md:1 · layer=kit.x · is outside layer's to [layer]
pin-on-none|1|part-of=kit.x@1a2b3c4d · pins a target, and part-of's row says pin = "none"
selector-registered|0|edges: green · 1 edge(s)
selector-registered|0|edges: edges.toml unchanged
selector-describes|1|edges: site.md:1 · instructs=feature.x · is outside instructs's to [selects]
promoted-elsewhere|1|is written by instructions.edit alone, its one writer
pin-no-at|1|holds the target 'practice.land:1a2b3c4d', and a pin is written `@<hash8>`
pin-bad-hash|1|holds the target 'practice.land@1a2b3c', whose pin hash is not eight hex digits
pin-no-text|1|pins 00000000, which matches no text in its unit's history
pin-other-type|1|part-of=kit.x@1a2b3c4d · pins a target, and part-of's row says pin = "none": a pin on a type whose row admits none
resolve-pinned-tag|0|edges: green · 1 edge(s)|matches no text
clause-no-rev|1|pins cl-dAlpha-0001@00000000, which matches no revision of its clause
resolve-pinned-clause|0|edges: resolved · spec.md:3 · carries-clause=cl-dAlpha-0001@|matches no revision
resolve-tag|0|edges: resolved · site.md:1 · layer=layer.memory · layer.memory · tools/corekit/core.tags:3
resolve-section|0|edges: resolved · site.md:1 · part-of=doc.build-method#m5-recall-and-reuse · doc.build-method#m5-recall-and-reuse · memory/guides/BUILD-METHOD.md
resolve-family|0|edges: resolved · site.md:1 · serves=PLAY-dOrderedCharter-28 · family-id PLAY-dOrderedCharter-28 (owner dOrderedCharter)
resolve-clause|0|edges: resolved · site.md:1 · carries-clause=cl-dAlpha-0001 · clause-id cl-dAlpha-0001
spec-implements-clause|1|edges: site.md:3 · implements · cl-dFix-0001@1a2b3c4d|edges: site.md:3 · implements=
spec-implements-clause|1|edges: site.md:5 · tests=cl-dFix-0001@1a2b3c4d · pins a target, and tests's row says pin = "none"|edges: site.md:4 · implements=
spec-implements-clause|1|edges: 3 edge(s), 1 red
bad-section|1|site.md:5: `**Edges:** implements=doc.build-method#` holds the target 'doc.build-method#', a malformed section target
bad-block|1|site.md:5: `**Edges:** tests=kit.y implements=kit.z` carries a second `type=` pair
bad-note-refs|1|site.py:1: refs= holds the ref 'a b', and a ref holds no space, comma or bracket
leg-unregistered|0|edges: leg rows · 1 tests target(s) unarmed until their namespace is registered|is not registered
leg-unregistered|0|edges: green · 1 edge(s)
leg-unarmed|0|edges: green · 1 edge(s)|resolves to no row
leg-unarmed|0| · tests · feature.x|leg rows
leg-resolved|0|edges: resolved · gate-legs.json:
leg-resolved|0|· tests=layer.memory · layer.memory
leg-resolved|0|· enforces=practice.land · practice.land
leg-resolved|0|edges: green · 2 edge(s)|leg rows
leg-rule-member|0|edges: leg rows · 1 enforces target(s) unarmed, practice rules core meta-check grades|=practice.land.paths ·
leg-rule-member|0|edges: resolved · gate-legs.json:
leg-rule-member|0|· enforces=practice.land · practice.land
cardinality-missing|2|edge 'part-of' (row 1) lacks cardinality|NOT refused
cardinality-mirror|1|cardinality: registry · deviation · caused-by per-source is "many" here, "1" in edges.toml
cardinality-branch|0|cardinality: read 1 edges of 1 types, 0 line(s) refused and not counted; 0 violations|exceeded at
cardinality-merge|1|edges: plant cardinality-merge · git merge was clean
cardinality-merge|1|cardinality: supersedes per-target 1 exceeded at PLAY-xDec-1 by memory/builds/xAlpha/build/2026-11-22-build-PLAY-xAlpha-1-note.md:5, memory/builds/xBeta/build/2026-11-22-build-PLAY-xBeta-1-note.md:5
cardinality-refused|0|edges: plant cardinality-refused · PASS
prose-pass|0|edges: plant prose-pass · edges ['PLAY-dOrderedCharter-28'] · 2 unread · as expected
PLANTS
"$PY_BIN" - "$HERE" "$HERE/adopt-playbook.sh" <<'JOIN' || _tf=$((_tf+1))
import pathlib, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import edge_grammar
text = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").replace("\r\n", "\n")
block = text.partition("\nrun_plant_rows edges ")[2].partition("\nPLANTS\n")[0]
unrun = [p for p in edge_grammar.FIXTURE_PLANTS if not re.search("^" + re.escape(p) + "[ |]", block, re.M)]
print("arm ok    edges join" if not unrun else "arm FAIL  edges join — no row opens with: " + ", ".join(unrun))
sys.exit(1 if unrun else 0)
JOIN
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf edge-grammar arm(s) failed"; exit 1; fi
echo "PASS — the edge grammar's plants"
fi

# THE LOAD SETS' ARMS (PLAY-dOrderedCharter-11, its New arm line). Each row runs `load_sets.py --fixture` over one plant in
# its own scratch repository, the same row shape: a unit required by the builder and scoped only to the
# skeptic refused under `refuse`, the builder's handoff writing no prompt file, `budgets.enforce`'s `warn`
# leaving that refusal standing, and the gap printed under `warn` and `record`; a unit scoped
# `role.gov-builder` selected only once a `role` row selects, and one scoped `feature.roles` only once a
# `feature` row does, each unregistered part printed `unarmed`, and once registered the feature part's one line
# per unit it adds, none for a unit `reader.every` also selects (TOOL-dFurnishedOrders-18); a 40000-byte charter under a 50000 cap
# refused on CODEX_MAX under `warn`; a role block ten bytes past its ceiling warned under `warn` and
# refused under `refuse`. PLAY-dOrderedCharter-27's rows: every role's set lists its `code` slot, a stand-in
# budget prices it, a malformed one and a committed value the catalogue row refuses each refuse naming
# `memory.code-budget`, the derivation and the measure alike, and a code block one byte over the budget warns or refuses while one at it is quiet.
_uk=; check_sibling_kit roles check_roles.py || _uk=roles
check_sibling_kit policy budgets.py || _uk=${_uk:-policy}
if [ -n "$_uk" ]; then echo "UNARMED — the load sets' plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows load-sets "$HERE/load_sets.py" <<'PLANTS'
required-away --checks refuse|1|handoff: no prompt file written
required-away --checks refuse --budgets-enforce warn|1|missing unit.needed · instructions.checks=refuse
required-away --checks warn|0|Missing required unit: unit.needed|refused
required-away --checks record|0|**Load gaps:** role.gov-builder · unit.needed|Missing required unit
role-unregistered|0|role — unarmed — role.*|unit.builder
role-unregistered|0|item — unarmed|unit.skeptic
role-registered|0|  unit.builder|unit.skeptic
feature-unregistered|0|feature — unarmed — feature.*|selected: unit.roles
feature-registered|0|selected: unit.roles|unarmed — feature.*
feature-registered|0|feature · unit.roles · Read the role file first.|feature · unit.shared
charter-over --budgets-enforce warn|1|over CODEX_MAX 32768
role-block-over --budgets-enforce warn|0|BUDGET WARN · role.gov-builder
role-block-over --budgets-enforce refuse|1|BUDGET REFUSE · role.gov-builder
code-every-role|0|code slot listed for every role|NO code slot
role-unregistered --code-budget 4k|0|code — slot · budget 4000 · --code-budget 4k
role-unregistered --code-budget 16|1|memory.code-budget is '16', not <n>k
code-refused|1|refused · role.gov-builder · memory.code-budget did not read|budget 16000
code-refused-check|1|refused · memory.code-budget did not read|bytes of
code-over --budgets-enforce warn|0|BUDGET WARN · code ·
code-over --budgets-enforce refuse|1|BUDGET REFUSE · code ·
code-at --budgets-enforce refuse|0|bytes of|BUDGET
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf load-set arm(s) failed"; exit 1; fi
echo "PASS — the load sets' plants"
fi

# THE ADOPTER'S OWN CHANGES (DEPL-dShippedRelease-28, its New arm line). Each row runs `adopt_declarations.py --fixture` over
# one plant in a scratch adopter: every input proposed and landed, the legs held while no schema takes them, a house effort
# above gov's and one below the floor, the run conf's terms, a role file, an accept that dies at each of its steps, and an
# adopter with none of it, who is also refused a ruling from no terminal. `--stub terminal` stages the owner. The rows of
# gov's it reads are the roles and loop kits', and a ruling goes through memory-tree and policy.
_uk=; check_sibling_kit memory-tree gov_record.py || _uk=memory-tree
check_sibling_kit policy policy.py || _uk=${_uk:-policy}
check_sibling_kit roles roles_lib.py || _uk=${_uk:-roles}
check_sibling_kit loop policy_edit.py || _uk=${_uk:-loop}
if [ -n "$_uk" ]; then echo "UNARMED — the declarations' arms: no $_uk kit in this install"; else
_tf=0
run_plant_rows "adopt declarations" "$HERE/adopt_declarations.py" <<'PLANTS'
all-inputs --stub terminal|0|fixture · all-inputs · held|MISSED
leg-kind-unregistered --stub terminal|0|fixture · leg-kind-unregistered · held|MISSED
house-default --stub terminal|0|fixture · house-default · held|MISSED
house-low --stub terminal|0|fixture · house-low · held|MISSED
value-changed --stub terminal|0|fixture · value-changed · held|MISSED
conf-vocab --stub terminal|0|fixture · conf-vocab · held|MISSED
role-file --stub terminal|0|fixture · role-file · held|MISSED
dies --stub terminal|0|fixture · dies · held|MISSED
clean|0|fixture · clean · held|MISSED
PLANTS
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf arm(s) of the adopter's own changes failed"; exit 1; fi
echo "PASS — the adopter's own changes' plants"
fi

# THE UPDATE'S REPORT (DEPL-dShippedRelease-29, its New arm line). Each row runs `update_report.py` over one plant in a scratch
# adopter with a release staged over it: the six states, a repository row of each of two kinds, a new row that a repository row
# needs, the repository left as it was, a run killed inside included, the render refused where a widening is dropped or invented,
# each lost change printed once, and `delta`, `composition.py`'s own plant of the same words. Then `govkit update` itself, its exit
# the row's: 3 where a change is gone, 1 over a hole alone. Those four need the deployer, which no adopter receives.
_uk=; check_sibling_kit memory-tree build_records.py || _uk=memory-tree
check_sibling_kit policy policy.py || _uk=${_uk:-policy}
if [ -n "$_uk" ]; then echo "UNARMED — the update report's plants: no $_uk kit in this install"; else
_tf=0
run_plant_rows composition "$HERE/fixtures/composition.py" <<'PLANTS'
delta|0|ok · one state line per S22 state|FAILED
PLANTS
run_plant_rows "update report" "$HERE/fixtures/update_report.py" <<'PLANTS'
states|0|states · held|FAILED
upstream-new|0|upstream-new · held|FAILED
killed|0|killed · held|FAILED
drop-add|1|report — missing widening fixture.adopter.alpha-tuned grants add write|FAILED
drop-remove|1|report — missing widening fixture.adopter.alpha-tuned needs remove fixture.beta|FAILED
drop-raise|1|report — missing widening fixture.adopter.beta-tuned ceiling set high|FAILED
invented|1|report — invented widening fixture.adopter.alpha-tuned|FAILED
all-three|0|all-three · held|FAILED
lost-once|0|lost-once · held|FAILED
head-refused|0|head-refused · held|FAILED
refused|1|refused · held|FAILED
PLANTS
if check_sibling_kit govkit kit_walk.py; then
run_plant_rows "update report" "$HERE/fixtures/update_report.py" <<'PLANTS'
repository-rows|0|repository-rows · held|FAILED
lost-orphaned|3|lost-orphaned · held|FAILED
lost-restored|3|lost-restored · held|FAILED
unrelated-hole|1|unrelated-hole · held|FAILED
PLANTS
else echo "UNARMED — the update report's four runs of an update: no govkit kit in this install"; fi
if [ "$_tf" != 0 ]; then echo "FAIL — $_tf arm(s) of the update's report failed"; exit 1; fi
echo "PASS — the update report's plants"
fi

# THE CODE RECORD'S ARMS (TOOL-dTotalRecall-8, its New arm line). `code_record.py --selftest` runs every fixture
# of that spec's acceptance but the adopter-scale one over its own scratch repositories: definitions, calls,
# mentions, the ambiguity test, invocations and registry edges, the neighbourhood, the cache, the ceiling, the
# bounds and the ctags pack. Its blobs are read through memory-tree and its one key through the policy kit.
_uk=; check_sibling_kit memory-tree tree_lib.py || _uk=memory-tree
check_sibling_kit policy policy.py || _uk=${_uk:-policy}
if [ -n "$_uk" ]; then echo "UNARMED — the code record's arms: no $_uk kit in this install"; else
# The script's last command, whose status is the script's.
"$PY_BIN" "$HERE/code_record.py" --selftest
fi
