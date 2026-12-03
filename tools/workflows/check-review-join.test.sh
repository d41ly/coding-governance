#!/usr/bin/env bash
# check-review-join.test.sh — self-test for BOTH U6 gates: the ref-keyed-join ban and the workflow
# syntax parser. Exit 0 = every arm held · 1 = an arm failed.
#
#   bash <prefix>/workflows/check-review-join.test.sh
#
# DISCIPLINES THIS FILE OBEYS (ported with the build, TOOL-aFoldedQuarry-7):
#  * Every arm asserts the SPECIFIC MESSAGE the branch emits, never the process exit code alone. A
#    probe that only reads `$?` reports success while exercising nothing — six of them did upstream.
#  * Fixtures are BATCHED into one scratch directory and one invocation per arm, not a fresh scratch
#    repo per assertion.
#  * `PASS` prints after the LAST arm. Upstream printed it ~150 lines early and landed a red bar
#    because the head of the output said success.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-review-join.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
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
_rkd_py=$(resolve_python) || { echo "check-review-join.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
HOOKS_DIR=$(resolve_kit_dir "$_rkd_py" hooks scratch-guard.js "$HERE") || exit 2
HOOKS="${HOOKS_DIR##*/}"
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
GATE="$KIT_REL/check-review-join.sh"
SYNTAX="$KIT_REL/check-workflow-syntax.js"
fails=0
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

arm() { # label · expected-substring · command…
  local label=$1 want=$2; shift 2
  local out; out=$("$@" 2>&1)
  case "$out" in
    *"$want"*) printf 'arm ok    %s\n' "$label" ;;
    *) fails=$((fails+1)); printf 'arm FAIL  %s — expected to see: %s\n' "$label" "$want"
       printf '%s\n' "$out" | sed 's/^/      /' ;;
  esac
}

# ---- fixtures (batched: written once, each arm points at the one it needs) ----------------------
cat >"$TMP/bracket.js" <<'EOF'
const verdicts = {}
for (const v of all) verdicts[v.ref] = v
EOF
cat >"$TMP/mapset.js" <<'EOF'
const u = "https://example.com/a//b"
const m = new Map()
m.set(f.ref, v)
EOF
cat >"$TMP/identifier.js" <<'EOF'
const verdictByRef = Object.create(null)
EOF
# The GREEN comment fixture is the whole point of stripping comments: tier2-review.js itself
# DOCUMENTS the retired join, and a whole-file-text absence assertion would red on that prose.
cat >"$TMP/comment-only.js" <<'EOF'
// The retired join was `verdicts[v.ref] = v`, which collided on a shared file:line.
/* verdictByRef was the identifier; m.set(f.ref, v) was the Map spelling of the same defect. */
const verdictById = new Map()
verdictById.set(f.id, v)
EOF
# A `//` inside a STRING must not end the code line — otherwise the ban after it goes unseen.
cat >"$TMP/url-then-ban.js" <<'EOF'
const doc = "see https://example.com/x"; const m = {}; m[f.ref] = v
EOF
cat >"$TMP/broken-syntax.js" <<'EOF'
export const meta = { name: 'broken' }
const x = (1 + 2
EOF
# The runtime dialect: module export + top-level await + top-level return, all three at once.
cat >"$TMP/dialect-ok.js" <<'EOF'
export const meta = { name: 'ok', description: 'd', phases: [] }
const r = await agent('x', { schema: {} })
if (!r) return { note: 'dead' }
log('fine')
return { ok: true }
EOF

# ---- RED arms: each ban fires with its OWN message ----------------------------------------------
arm 'ban: object literal keyed by .ref' 'object/Map literal keyed by a .ref string' \
  bash "$GATE" "$TMP/bracket.js"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fails:-0}" = 0 ] && echo "PASS (${probe_n:-1} assertions)" || echo "FAIL (${probe_n:-1} assertions)"; [ "${fails:-0}" = 0 ] && exit 0; exit 1; fi
arm 'ban: Map keyed by .ref'            'Map keyed by a .ref string' \
  bash "$GATE" "$TMP/mapset.js"
arm 'ban: retired identifier'           'the retired verdictByRef identifier' \
  bash "$GATE" "$TMP/identifier.js"
arm 'ban: url in a string does not hide a later ban' 'object/Map literal keyed by a .ref string' \
  bash "$GATE" "$TMP/url-then-ban.js"
arm 'ban: the failure names the remedy' 'Key the join on the integer id' \
  bash "$GATE" "$TMP/bracket.js"

# ---- GREEN arms ---------------------------------------------------------------------------------
arm 'comments describing the retired join are prose, not code' 'clean — no ref-keyed verdict join' \
  bash "$GATE" "$TMP/comment-only.js"
arm 'the shipped tree is clean' 'clean — no ref-keyed verdict join' \
  bash "$GATE"

# ---- D7: a status this gate cannot interpret is a REFUSAL, never a verdict -----------------------
# Both halves of one root: the loop read "the pipeline exited non-zero" as "rule 5 fired".
# The false RED. The agent limit hook exited 2 on its own environment refusal BEFORE any rule ran, and that
# message has no line starting with two spaces and L, so the sed emptied it and the gate reported a
# ref-keyed verdict join with a blank body - sending an operator off to rewrite a join that is not
# there. Reproduced exactly this way against the shipped tree, through a set `AGENT_CAP`. That
# refusal retired in TOOL-dGroundRules-10, so a stub predicate stands in for any
# exit 2 that names no line, beside the stub for an unclassifiable status below. Since TOOL-dBoundRoles-25
# the predicate reads its views from script-views.js beside it, so the stub is that module.
ER="$TMP/envrefusal"; mkdir -p "$ER/${KIT_REL}"
( cd "$ER" && git init -q . && git config user.email t@t.test && git config user.name t
  printf "export const meta = { name: 'x' }
await log('hi')
" > $KIT_REL/w.js
  printf 'process.stderr.write("BLOCKED by script-views: a refusal of its own environment\\n")
process.exit(2)
' > $KIT_REL/script-views.js
  git add -A && git commit -qm envrefusal --no-verify )
cp "$GATE" "$ER/${KIT_REL}/gate.sh"; cp "$KIT_REL/check-review-join.js" "$ER/${KIT_REL}/"
arm 'a predicate refusing its ENVIRONMENT is not a join report' 'is its own refusal and not a join'   bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$ER"

# The false GREEN, and the reason `set -o pipefail` is now set beside `set -u`: only the hook's
# status was read, so a builder that threw fed empty stdin to a JSON.parse whose catch exits 0 and
# the file was recorded clean. A stub predicate returning an unclassifiable status stands in for
# every such shape. The gate's own header preaches that a probe which cannot move must say so.
BS="$TMP/badstatus"; mkdir -p "$BS/${KIT_REL}"
( cd "$BS" && git init -q . && git config user.email t@t.test && git config user.name t
  printf "export const meta = { name: 'x' }
await log('hi')
" > $KIT_REL/w.js
  printf 'process.exit(3)
' > $KIT_REL/script-views.js
  git add -A && git commit -qm badstatus --no-verify )
# TOOL-dRetiredFork-10: the gate resolves its predicate RELATIVE TO ITSELF now, so these
# fixtures place it where an install actually puts it. They previously dropped it at the
# fixture ROOT and worked only because the gate hard-coded `$ROOT/<prefix>/hooks/` -- the very
# literal this unit removes. No kit installs a workflow gate at a repository root, so the old
# shape described a layout that has never existed in any adopter.
cp "$GATE" "$BS/${KIT_REL}/gate.sh"; cp "$KIT_REL/check-review-join.js" "$BS/${KIT_REL}/"
arm 'a status the gate cannot classify is a refusal, not a pass' 'neither clean nor a rule hit'   bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$BS"

# ---- the gate cannot pass by looking at nothing --------------------------------------------------
arm 'an empty scan is not a pass' 'nothing was scanned, which is not a pass' \
  bash "$GATE" "$TMP/does-not-exist.js"

# ---- syntax gate --------------------------------------------------------------------------------
arm 'syntax: a real parse failure is reported' 'SyntaxError' \
  node "$SYNTAX" "$TMP/broken-syntax.js"
arm 'syntax: export + top-level await + top-level return all parse' 'parsed clean' \
  node "$SYNTAX" "$TMP/dialect-ok.js"
arm 'syntax: the shipped harness parses' 'workflow script(s) parsed clean' \
  node "$SYNTAX"

# ---- the harness itself carries the indexed join --------------------------------------------------
# Positive assertions on the SHIPPED file: a source-level absence ban proves the old join is gone,
# and these prove the new one is present. Only both together mean "index-keyed".
H=''"${KIT_REL}/tier2-review.js"''
arm 'harness: orchestrator assigns the id' 'id: i + 1' grep -F 'id: i + 1' "$H"
arm 'harness: the verdict map is keyed on the integer' 'verdictById = new Map()' grep -F 'verdictById = new Map()' "$H"
arm 'harness: the schema demands an integer id' "id: { type: 'integer' }" grep -F "id: { type: 'integer' }" "$H"
arm 'harness: a conflicting repeat demotes to unverified' 'conflicts.add(v.id)' grep -F 'conflicts.add(v.id)' "$H"
# The pin is on the marker's SHAPE, not its value: a literal pin reds on every version bump, which
# makes the bump edit a test that is not about versions. The value lives in the file itself.
arm 'harness: the version marker is well-formed' "version: '" grep -E "version: '[0-9]+\.[0-9]+'" "$H"
# The bounded verifier count, asserted POSITIVELY. The absence ban proves the linear form is gone;
# only this proves the bounded one is present. Both, or "clean" means "empty".
arm 'harness: the verifier count is bounded' 'MAX_VERIFIERS' grep -F 'Math.ceil(verifyOrder.length / MAX_VERIFIERS)' "$H"
arm 'harness: the bounded split carries the marker' 'gov:fixed-verifiers' grep -F 'gov:fixed-verifiers' "$H"

# ---- THE DISCOVERY PATH ---------------------------------------------------------------------------
# Both gates take explicit paths and never touch git on that path, so every arm above exercises the
# scanner and none of them exercises the POPULATION. These four run each gate with NO arguments in a
# throwaway repo where the offending file is UNTRACKED — which is exactly the state the widening is
# about, and the state both gates were blind to.
D="$TMP/discover"
mkdir -p "$D/${KIT_REL}"
( cd "$D" && git init -q . && git config user.email t@t.test && git config user.name t \
  && git config core.autocrlf false && git config commit.gpgsign false
  # Two seeds, because the two gates have DIFFERENT populations: review-join scans every .js under
  # <prefix>/, while the syntax gate scans only files carrying the `export const meta` marker. With one
  # plain seed the ignored-file arm below would empty the syntax gate's population and red for the
  # opposite reason to the one it is testing — measured, not guessed.
  printf 'const x = 1\n' > $KIT_REL/seed.js
  printf "export const meta = { name: 'seed', description: 'a tracked workflow' }\nawait log('hi')\n" \
    > $KIT_REL/seed-workflow.js
  git add -A && git commit -qm seed --no-verify )
mkdir -p "$D/${KIT_REL}" && cp "$GATE" "$D/${KIT_REL}/gate.sh"; cp "$SYNTAX" "$D/syntax.js"; cp "$KIT_REL/check-review-join.js" "$KIT_REL/script-views.js" "$D/${KIT_REL}/"
# TOOL-dBoundRoles-25 §8 F8: the predicate reads nothing from a hook, so the scratch repo carries none.

# never staged, never committed — visible to `git ls-files --others`, invisible to `git ls-files`
cat >"$D/${KIT_REL}/scratch-join.js" <<'EOF'
const verdicts = {}
for (const v of all) verdicts[v.ref] = v
EOF
arm 'discovery: an UNTRACKED banned join is caught' 'scratch-join.js' \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$D"
cat >"$D/${KIT_REL}/scratch-workflow.js" <<'EOF'
export const meta = { name: 'x', description: 'y' }
const a = (
EOF
arm 'discovery: an UNTRACKED workflow script is parsed' 'SyntaxError' \
  bash -c 'cd "$1" && node ./syntax.js' _ "$D"

# ...and IGNORED stays ignored, which is the escape hatch the widening leans on. Same two files, one
# .gitignore line: both gates must go quiet, or "untracked" would mean "unignorable".
printf ''"${KIT_REL}/scratch-"'*.js\n' > "$D/.gitignore"
arm 'discovery: a git-ignored file is not judged (review-join)' 'clean — no ref-keyed verdict join' \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$D"
arm 'discovery: a git-ignored file is not judged (syntax)' 'parsed clean' \
  bash -c 'cd "$1" && node ./syntax.js' _ "$D"

# ...and the widened population still FAILS on an empty selection. A gate that greens over nothing is
# the class this repo keeps a catalogue record about, and widening a selector is exactly when that
# protection is easiest to drop.
E="$TMP/emptyrepo"; mkdir -p "$E"
( cd "$E" && git init -q . && git config user.email t@t.test && git config user.name t
  printf 'x\n' > README.md && git add -A && git commit -qm empty --no-verify )
# TOOL-aMendedHold-3 - the views module is NOT copied here: it is kit JavaScript the gate judges, so
# one copy makes this population non-empty and the gate reads clean. The empty refusal fires before
# the predicate loads, so this arm never needs it.
mkdir -p "$E/${KIT_REL}" && cp "$GATE" "$E/${KIT_REL}/gate.sh"; cp "$KIT_REL/check-review-join.js" "$E/${KIT_REL}/"
# S8 - same reason as the $D site. `$E` and not `$D`: the scratch variable is per SITE, and `E` is
# not bound until this block, so a `$D` spelling here would judge the wrong repo.
arm 'discovery: an empty population is still not a pass' 'the population is empty, which is not a pass' \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$E"

# TOOL-dTieredTribunal-14 S8 - the missing-predicate refusal's own failing case, OBSERVED. A gate whose
# predicate is absent must SAY SO rather than pass, and a refusal nobody has watched fire is an
# assertion about nothing. Named `N` and not `D`, which is already bound to the discovery repo. Since
# TOOL-dBoundRoles-25 the predicate's views are script-views.js beside it, so that module is what is absent.
N="$TMP/nohook"; mkdir -p "$N/${KIT_REL}"
( cd "$N" && git init -q . && git config user.email t@t.test && git config user.name t
  printf "export const meta = { name: 'x' }\nawait log('hi')\n" > $KIT_REL/w.js
  git add -A && git commit -qm nohook --no-verify )
cp "$GATE" "$N/${KIT_REL}/gate.sh"; cp "$KIT_REL/check-review-join.js" "$N/${KIT_REL}/"
arm 'the predicate being absent is a refusal, not a pass' "cannot load the review kit's script-views.js" \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$N"
# TOOL-dFairHearing-16 - the ban table is check-review-join.js's, so a gate copied WITHOUT it, its hook
# beside it, refuses by name rather than scanning nothing. The same tree with the file restored is the
# control: it reads clean, so the refusal is the missing file's and not the tree's.
cp "$KIT_REL/script-views.js" "$N/${KIT_REL}/"
rm -f "$N/${KIT_REL}/check-review-join.js"
arm 'the ban table being absent is a refusal, not a pass' 'no check-review-join.js beside this gate' \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$N"
cp "$KIT_REL/check-review-join.js" "$N/${KIT_REL}/"
arm '...and restored beside it, the same tree reads clean' 'clean — no ref-keyed verdict join' \
  bash -c 'cd "$1" && bash ./'"${KIT_REL}/gate.sh"'' _ "$N"

# ---- TOOL-aRepatriatedFork-4: the population reaches .claude/workflows/, and only that ------------
# A kit at a `scripts/` prefix, as both adopters install it, with the adopter's harness under
# `.claude/workflows/`. The a7c78ad2 bytes answered this fixture with `no JavaScript under
# scripts/` (observed). The hook copy under `.claude/hooks/` carries the same banned join and must
# stay OUT: `.claude/` wholesale admits the hook ban tables.
# The kit segment is the DERIVED directory name, so the foreign layout types no kit name. The hook the
# gate resolves sits at the `.claude/hooks/` rung, outside the population (TOOL-dFairHearing-50 S4).
WFK=${KIT_REL##*/}
H4="$TMP/harnessdir"; mkdir -p "$H4/scripts/$WFK" "$H4/.claude/workflows" "$H4/.claude/hooks"
# TOOL-aMendedHold-3 - the views module arrives LATE, after the empty arm below: copied here it is
# committed into the population, which then holds one file and is no longer empty.
cp "$GATE" "$H4/scripts/$WFK/check-review-join.sh"; cp "$KIT_REL/check-review-join.js" "$H4/scripts/$WFK/"
cp "$ROOT/${HOOKS_DIR}/scratch-guard.js" "$H4/.claude/hooks/scratch-guard.js"
( cd "$H4" && git init -q . && git config user.email t@t.test && git config user.name t \
  && git add -A && git commit -qm h4 --no-verify ) >/dev/null 2>&1
out=$(cd "$H4" && bash "scripts/$WFK/check-review-join.sh" 2>&1); rc=$?
case "$rc:$out" in 1:*"no JavaScript under scripts/ or .claude/workflows/"*) printf 'arm ok    an empty refusal names both directories\n' ;;
  *) fails=$((fails+1)); printf 'arm FAIL  the empty refusal does not name both directories (rc=%s)\n%s\n' "$rc" "$out" ;; esac
# TOOL-aMendedHold-3 - the next two arms run the predicate, so they need its views. Untracked, the
# population's --others read admits it, and it is judged clean.
cp "$KIT_REL/script-views.js" "$H4/scripts/$WFK/"
cp "$TMP/bracket.js" "$H4/.claude/workflows/review.js"
cp "$TMP/bracket.js" "$H4/.claude/hooks/ban-table.js"
out=$(cd "$H4" && bash "scripts/$WFK/check-review-join.sh" 2>&1); rc=$?
case "$rc:$out" in 1:*".claude/workflows/review.js:"*) printf 'arm ok    a join in a harness under .claude/workflows/ is caught\n' ;;
  *) fails=$((fails+1)); printf 'arm FAIL  a join under .claude/workflows/ was not caught (rc=%s)\n%s\n' "$rc" "$out" ;; esac
case "$out" in *ban-table.js*) fails=$((fails+1)); printf 'arm FAIL  a file under .claude/hooks/ was judged\n%s\n' "$out" ;;
  *) printf 'arm ok    a file under .claude/hooks/ is not judged\n' ;; esac

# ---- ARM 2: the agent wave that silently drops itself (TOOL-dRetiredFork-7) ----------------------
# Absorbed from adopter ic, REDUCED: its arms keyed on that repo's own record ids are left behind, because
# an arm keyed on a foreign corpus reds on absence rather than on behaviour.
#
# Each fixture is a whole scratch TREE, not a lone file, because arm 2's population and its liveness
# refusal are both properties of the scan, and an explicit file list bypasses the refusal by design.
a2tree() {  # $1 = dir · $2 = harness body
  mkdir -p "$1/${KIT_REL}"
  printf '%s\n' "$2" > "$1/${KIT_REL}/h.js"
  ( cd "$1" && git init -q . && git config user.email t@t.test && git config user.name t \
    && git add -A && git commit -q -m f --no-verify ) >/dev/null 2>&1
}

A2=$(mktemp -d)
a2tree "$A2/nocount" 'const LENSES = ["a","b","c"]
const raw = await Promise.all(LENSES.map((l) => agent(l)))
const live = raw.filter(Boolean)
return { note: "clean: 0 findings", findings: live }'
arm 'arm 2: a falsy-dropped wave with NO arity counter is caught' 'never counts them' \
  bash -c 'cd "$1" && bash "$2"' _ "$A2/nocount" "$ROOT/$GATE"

# THE FALSY DROP IS A FAMILY, not a spelling. `.filter((r) => r)` walked past the first version of
# this arm upstream, so it is fixtured here rather than trusted.
a2tree "$A2/arrow" 'const LENSES = ["a","b","c"]
const raw = await Promise.all(LENSES.map((l) => agent(l)))
const live = raw.filter((r) => r)
return { note: "clean", findings: live }'
arm 'arm 2: the arrow spelling of the falsy drop is judged too' 'never counts them' \
  bash -c 'cd "$1" && bash "$2"' _ "$A2/arrow" "$ROOT/$GATE"

# THE COUNTER NAME IS CAPTURED, NEVER MATCHED. A correct harness whose counter is spelled
# `deadLenses` rather than `lensesDead` went RED upstream; that regression is fixtured.
a2tree "$A2/named" 'const LENSES = ["a","b","c"]
const raw = await Promise.all(LENSES.map((l) => agent(l)))
const live = raw.filter(Boolean)
const deadLenses = LENSES.length - live.length
if (deadLenses) log("dead " + deadLenses)
return { note: deadLenses ? "PARTIAL" : "clean", dead: deadLenses }'
arm 'arm 2: an oddly-named counter that IS read passes' 'clean — no ref-keyed' \
  bash -c 'cd "$1" && bash "$2"' _ "$A2/named" "$ROOT/$GATE"

# A COUNT COMPUTED AND NEVER CONSULTED is the same silent pass wearing a number.
a2tree "$A2/unread" 'const LENSES = ["a","b","c"]
const raw = await Promise.all(LENSES.map((l) => agent(l)))
const live = raw.filter(Boolean)
const lensesDead = LENSES.length - live.length
return { note: "clean: 0 findings", findings: live }'
arm 'arm 2: a counter computed and never read is caught' 'never reads the count' \
  bash -c 'cd "$1" && bash "$2"' _ "$A2/unread" "$ROOT/$GATE"

# S3's LIVENESS REFUSAL: a scanned population that judges NOTHING is not a pass.
a2tree "$A2/vacuous" 'const LENSES = ["a","b","c"]
const raw = await Promise.all(LENSES.map((l) => agent(l)))
log(raw.length)'
arm 'arm 2: agents dispatched but nothing judged REFUSES' 'judged NONE of them' \
  bash -c 'cd "$1" && bash "$2"' _ "$A2/vacuous" "$ROOT/$GATE"

rm -rf "$A2"

# ---- closing review round 1 H1 (TOOL-aRepatriatedFork-46): run from ANOTHER checkout ------------
# Every `a2tree` fixture above copied the hook into its scratch tree, and that is what hid the
# defect: the resolver answers relative to the checkout holding THIS gate, and the gate joined that
# to the caller's root. This checkout carries no hooks kit, so only the gate's own one can answer.
H1R=$(mktemp -d)
mkdir -p "$H1R/.claude/workflows"
printf "export const meta = { name: 'x', description: 'y' }\nconst verdictById = new Map()\n" > "$H1R/.claude/workflows/x.js"
( cd "$H1R" && git init -q . && git add -A ) >/dev/null 2>&1
arm 'H1: run from a checkout holding no hooks kit, the gate runs its predicate beside itself' 'review-join: clean' \
  bash -c 'cd "$1" && bash "$2"' _ "$H1R" "$ROOT/$GATE"
# Closing review round 2 L1 (TOOL-aRepatriatedFork-46 S8): with `GIT_DIR` exported, as `git rebase
# --exec` and a merge driver export it, the second question to git answered the gate's own directory
# and node threw MODULE_NOT_FOUND on a hook path under this kit.
arm 'L1: with GIT_DIR exported, the gate still runs its predicate beside itself' 'review-join: clean' \
  bash -c 'cd "$1" && GIT_DIR="$1/.git" bash "$2"' _ "$H1R" "$ROOT/$GATE"
rm -rf "$H1R"

# ==== RULE 5'S OWN ARMS, moved from the hook's suite (TOOL-dFairHearing-16) ========================
# Rule 5 left the agent limit hook for check-review-join.js beside the gate, and its arms came with it, each
# keeping its label, its payload and the hook's verdict: 2 for a deny, 0 for an admit. Only the
# helpers below are new. `run_join` is the hook's interface over the rule's new home: the payload's
# script judged by check-review-join.js over a COPY of the hook beside scratch-guard.js, as the hook's
# suite judged it, the home's 1 (a join) and 2 (a refusal) reading as the hook's 2. The two selector
# arms run there too: `--only=join` named the one rule this home IS, so it passes no flag, and any
# other selector is an argument the home refuses, exit 2, as the hook refused a member outside its set.
# The arm that ran the hook UNFILTERED runs every script rule the hook ran, now both homes (`check_all`).
TESTPY=$_rkd_py
FANJS="$KIT_REL/check-verifier-fanout.js"; JOINJS="$KIT_REL/check-review-join.js"
ARMS_HOOKS="$TMP/arms-hooks/hooks"; mkdir -p "$ARMS_HOOKS"; cp "$ROOT/$HOOKS_DIR/scratch-guard.js" "$ARMS_HOOKS/"
HOOK="$ARMS_HOOKS/scratch-guard.js"
pass=0; fail=0
# ponytail: run_home is check-verifier-fanout.test.sh's twin; one suite library is the step if a third suite needs it.
run_home() { # <home.js> [arg...]; payload on stdin -> the hook's exit code for it; the home's stderr on stderr
  local src rc home=$1; shift
  src=$(node -e '
    const fs = require("fs")
    let d
    try { d = JSON.parse(fs.readFileSync(0, "utf8")) } catch { process.exit(3) }
    const ti = (d && d.tool_name === "Workflow" && d.tool_input) || {}
    let f = ""
    if (ti.script) { fs.writeFileSync(process.argv[1], ti.script); f = process.argv[1] } else if (ti.scriptPath) f = ti.scriptPath
    if (!f) process.exit(4)
    process.stdout.write((typeof d.cwd === "string" ? d.cwd : "") + "\n" + f)' "$TMP/join-arm.js") || return 0
  ( c=${src%%$'\n'*}; if [ -n "$c" ]; then cd "$c" || exit 3; fi; if [ "$home" = "$FANJS" ]; then set -- --hook "${ARM_HOOK:-$HOOK}" "$@"; fi; node "$ROOT/$home" "$@" "${src#*$'\n'}" 2>"$TMP/home.err" ); rc=$?
  cat "$TMP/home.err" >&2
  # A 1 or 2 is the hook's deny only when the home SAID so: node's own exit 1 on a crash, a home that
  # never loaded, is the hook's crash, which admits, so a deny arm cannot pass on it.
  case "$rc" in 1|2) grep -qE '^(BLOCKED by agent-cap:|check-verifier-fanout:|check-review-join:)' "$TMP/home.err" && return 2 ;; esac
  return "$rc"
}
run_join() { # [selector]: `--only=join` is this home's own rule, so it is dropped; any other is passed on
  if [ "${1:-}" = --only=join ]; then shift; fi
  run_home "$JOINJS" "$@"
}
check() { # name expected_exit json
  printf '%s' "$3" | (cd "$TMP" && run_join) >/dev/null 2>"$TMP/err"; local got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $got, want $2)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
js() { # name expected_exit  (script on stdin)
  local name=$1 want=$2
  local payload
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Workflow","tool_input":{"script":sys.stdin.read()}}))')
  case "$payload" in *'"script"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  check "$name" "$want" "$payload"
}
check_all() { # name expected_exit (script on stdin): the hook's unfiltered run, every script rule it ran
  local name=$1 want=$2 payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Workflow","tool_input":{"script":sys.stdin.read()}}))')
  case "$payload" in *'"script"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | (cd "$TMP" && run_home "$FANJS") >/dev/null 2>"$TMP/err"; got=$?
  if [ "$got" = 0 ]; then printf '%s' "$payload" | (cd "$TMP" && run_join) >/dev/null 2>"$TMP/err"; got=$?; fi
  if [ "$got" = "$want" ]; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, want $want)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}

# ---- the blanked view reports an unterminated scan (TOOL-aWeldedTribunal-3) ---------------------
# The blanked view carries its mode ACROSS lines, correctly, because a template literal spans them.
# That is also how one unterminated backtick blanked every line below it and the two rules reading
# that view went blind under it. Both now fall back to a PER-LINE blanked render.
#
# Rule 3 read the same view and retired in TOOL-dGroundRules-10 with its two arms here; rule 5's
# remain.
check "rule5: a ref-keyed join below an unterminated backtick → deny" 2 '{"tool_name":"Workflow","tool_input":{"script":"const note = `an unterminated template\nconst m = new Map()\nm.set(f.ref, v)"}}'
# THE NARROWING SURVIVES THE FALLBACK. `TOOL-dTieredTribunal-14 S2` chose the blanked view for rule 5
# so a banned pattern inside a STRING would not match; falling back to a view that keeps template
# contents would regain that false-positive class, and `runBothViews` unions the views so either one
# denying is a denial. The fallback is the same scan reset per line, so the narrowing holds.
check "rule5: banned text in a single-line terminated template → allow" 0 '{"tool_name":"Workflow","tool_input":{"script":"const p = `we never key a map by verdictByRef here`\nawait boundedParallel(T, 5)"}}'
# THE RESIDUAL, pinned rather than left unstated. A per-line view cannot know a line CONTINUES a
# template opened above it, so banned text on a continuation line reads as code and denies. It needs
# an unterminated backtick AND banned text, and it errs fail-CLOSED. Measured 0 before this unit and
# 2 after — an arm asserting the residual is how a trade stays priced instead of becoming folklore.
check "rule5: banned text on a continuation line → deny (stated residual)" 2 '{"tool_name":"Workflow","tool_input":{"script":"const note = `an unterminated template\nwe never key a map by verdictByRef here"}}'
check "rule5: a legal join under a terminated multi-line literal → allow" 0 '{"tool_name":"Workflow","tool_input":{"script":"const p = `line one\nline two`\nconst m = new Map()\nm.set(f.id, v)"}}'
# ---- rule 5: the ref-keyed verdict join -----------------------------------------------------------
# TOOL-dTieredTribunal-14's section 4 declared these ten arms as what "the failing case has been
# observed" means for that unit, and the unit landed WITHOUT them: `git show --stat fb2d692e` never
# touched this file, and no arm here named `join`, `.ref` or `--only`. Rule 5 was covered only
# INDIRECTLY, through check-review-join.sh delegating to this hook — so the hook's own suite could
# not tell whether its own rule worked. Written now, from that table, against the shipped rule.
#
# jso <name> <expected_exit> <flag> — like `js`, but passes a selector flag, which the three
# selector arms need and which `check`/`js` cannot express.
jso() { # name expected_exit flag  (script on stdin)
  local name=$1 want=$2 flag=$3 payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Workflow","tool_input":{"script":sys.stdin.read()}}))')
  case "$payload" in *'"script"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | (cd "$TMP" && run_join "$flag") >/dev/null 2>"$TMP/err"; got=$?
  if [ "$got" = "$want" ]; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, want $want)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}

# The three bans. Each fires with NO raw primitive anywhere in the fixture, which is the whole point
# of the port: the file gate could only ever see files, and the modality where this defect actually
# happens is an inline `script` string on a Workflow call.
js "rule5: the bracket ban fires with no raw primitive present" 2 <<'EOF'
const verdicts = {}
verdicts[v.ref] = v
EOF
js "rule5: the Map ban fires" 2 <<'EOF'
const m = new Map()
m.set(f.ref, v)
EOF
js "rule5: the retired identifier fires" 2 <<'EOF'
const verdictByRef = new Map()
EOF

# Prose is NOT code. This is the narrowing the port deliberately took over the awk it replaced, and
# it is load-bearing: `<prefix>/workflows/tier2-review.js` carries a comment that necessarily spells the
# banned expression while documenting the retired join, and a whole-file-text ban reds on it.
js "rule5: a comment documenting the join is prose" 0 <<'EOF'
// never key the join on m[f.ref] = v again; use the integer id
const r = 1
EOF
js "rule5: a string mentioning the join is prose" 0 <<'EOF'
const s = "do not write m[f.ref] = v"
EOF
js "rule5: a template mentioning the join is prose" 0 <<'EOF'
const prompt = `Never key a verdict join on verdictByRef; use the integer id.`
EOF

# The integer-keyed join is the SANCTIONED shape, and an arm that only proves denial is satisfied by
# a rule that denies everything.
js "rule5: the integer-keyed join is untouched" 0 <<'EOF'
const verdictById = new Map()
verdictById.set(f.id, v)
EOF

# The selector, as ONE arm set of three. The eighth alone proves only that the fixture is harmless;
# the ninth is what shows the flag actually narrowed something; the tenth is what stops the flag
# being a silent switch that disables the cap whenever it is misspelled.
jso "rule5: --only=join passes a rule-2 breach that carries no join" 0 --only=join <<'EOF'
const r = await parallel(D.map((d) => () => agent(d.p)))
EOF
check_all "rule5: the same script unfiltered still denies" 2 <<'EOF'
const r = await parallel(D.map((d) => () => agent(d.p)))
EOF
jso "rule5: an unrecognised selector refuses" 2 --only=bogus <<'EOF'
const r = 1
EOF

# Rule 5, the ref-keyed-join ban, is defeated by the same apostrophe and nobody had named it. Both
# of these ADMIT at the tip and deny after.
js "mispaired quote: rule 5 join hidden by an apostrophe -> deny" 2 <<'EOF'
const re = /won't/; m.get(f.ref); const s = 'x'
EOF

js "mispaired quote: rule 5 verdictByRef hidden by an apostrophe -> deny" 2 <<'EOF'
const re = /won't/; const verdictByRef = {}; const s = 'x'
EOF

js "mispaired quote: rule 5 control, no apostrophe -> deny" 2 <<'EOF'
const re = /wont/; m.get(f.ref); const s = 'x'
EOF


# ---- verdict, LAST -------------------------------------------------------------------------------
# Rule 5's moved arms count on their own pair, and fail the verdict like any other arm.
echo "---- rule 5's arms: $pass passed, $fail failed ----"
fails=$((fails+fail))
if [ "$fails" = 0 ]; then echo "PASS — review-join + workflow-syntax gates: all arms held"; exit 0; fi
echo "FAIL — $fails arm(s) failed"
exit 1
