#!/usr/bin/env bash
# Runnable check for stop-guard.js — the `Stop` hook that refuses the turn end of a session bound
# to a non-terminal unattended run, bounded between two commits, with a sidecar line per bound stop.
# Run: bash <prefix>/runtime/stop-guard.test.sh   (exit 0 = all pass)
#
# WITHHELD FROM THE BAR AND FROM ADOPTERS, like every suite in this kit (kit.toml `project-owned`):
# its subject is the hook's decision table and key, which move only when this file's siblings move.
# `run-unattended-gates.sh` enumerates it through its budget row; the main loop runs it at
# VERIFYING. A build pass never runs it — the pass observes each arm by feeding the copied hook
# the arm's payload directly instead (spec TOOL-aWokenSentinel-3 §6).
#
# WHAT THIS FILE DOES NOT CHECK, stated up front because a structural check reads as a semantic
# one to everybody who did not write it: it does not prove the hook is WIRED (the adopter's
# --check arm and check-hook-destinations.sh own that), it does not prove `--liveness` is right
# (unit 2's suite owns that — every arm but one runs a STUB driver that prints a chosen verdict),
# and it does not prove the harness delivers the block reason to the model (measured once in the
# research record, section 6, and not re-measured here).
#
# EVERY ARM DRIVES ITS OWN TREE. The hook keys on a `.git`, a conf and a run-state record, so every
# fixture is a scratch tree carrying exactly those and never the real tree: an arm that inherited
# the real repository would bind or not depending on which session ran it. The hook is COPIED to
# a scratch kit dir beside the stub driver, because the hook spawns `unattended.sh` from its own
# `__dirname` and the stub is what makes the decision observable in milliseconds.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "stop-guard.test: not inside a git repository"; exit 2; }
# STOP_GUARD_TEST_TMP is the pass's seam: a unit pass runs one arm at a time from a sourced copy of
# this prologue and must put its scratch under the session scratchpad, not /tmp.
TMP="${STOP_GUARD_TEST_TMP:-$(mktemp -d)}"; trap 'rm -rf "$TMP"' EXIT
pass=0; fail=0
print_ok()   { echo "ok   $1"; pass=$((pass+1)); }
print_bad()  { echo "FAIL $1"; fail=$((fail+1)); }
check_same() { if [ "$2" = "$3" ]; then print_ok "$1"; else print_bad "$1: expected [$3], got [$2]"; fi; }
check_hit()  { if grep -qF -- "$2" <<<"$1"; then print_ok "$3"; else print_bad "$3: missing [$2]"; fi; }
check_miss() { if grep -qF -- "$2" <<<"$1"; then print_bad "$3: found [$2]"; else print_ok "$3"; fi; }
check_line() { if grep -qxF -- "$2" <<<"${1//$'\r'/}"; then print_ok "$3"; else print_bad "$3: no line [$2]"; fi; }

# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
# The resolver is carried INLINE; it was sourced from a probe of the library directory beside
# this kit, which ships nowhere.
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
TESTPY=$(resolve_python) || { echo "stop-guard.test: no usable python"; exit 2; }
# The payload's `cwd` must be a path node resolves on this host: MSYS spells a scratch dir /tmp/x
# where node wants C:/..., and a cwd node cannot walk keys nothing, which passes every ALLOW arm
# for the wrong reason.
resolve_native() { cygpath -m "$1" 2>/dev/null || printf '%s' "$1"; }

# THE KIT COPY: the hook, its module and a STUB driver that prints the file
# STOP_GUARD_TEST_LIVENESS names on --liveness, exits STOP_GUARD_TEST_LIVENESS_RC, and sleeps
# STOP_GUARD_TEST_LIVENESS_SLEEP seconds first. The sleep's stdio is detached so the hook's bound
# kills the stub rather than waiting on a grandchild holding the pipe.
# SINCE TOOL-dWellOiledMachine-28 S3 the hook reaches the driver only through `driver.sh` beside it: `--dir` for the
# driver's directory, `<verb>` run there. The copy's `driver.sh` is a stub naming its own directory, so the stub
# driver beside it is the one the hook resolves; the AC4 arm below stages the two apart. The messages table is the
# driver kit's until TOOL-dWellOiledMachine-64 moves it, read from the directory `driver.sh --dir` names here.
DRV_HERE=$(bash "$HERE/driver.sh" --dir </dev/null) && DRV_HERE=$(cd "$DRV_HERE" && pwd) \
  || { echo "stop-guard.test: driver.sh --dir found no unattended kit beside $HERE"; exit 2; }
KIT="$TMP/kit"; mkdir -p "$KIT"
cp "$HERE/stop-guard.js" "$HERE/run-lease.js" "$KIT/" 2>/dev/null
# build_driver_stub <dir> <driver dir> — a `driver.sh` in <dir> whose `--dir` prints <driver dir> and whose every
# other verb runs `<driver dir>/unattended.sh`, the real one's two answers with no resolution behind them.
build_driver_stub() {
  printf '#!/usr/bin/env bash
[ "${1:-}" = --dir ] && { printf "%%s\n" %q; exit 0; }
exec bash %q "$@"
' "$2" "$2/unattended.sh" > "$1/driver.sh"
}
build_driver_stub "$KIT" "$KIT"
HOOK="$KIT/stop-guard.js"
# TOOL-dWellOiledMachine-966: the kit's messages.json beside the copy, and the hooks kit's render-message.js at
# the inner probe of run-lease.js's resolveKitDir, `<kit>/hooks/`, where the block's text is rendered from.
RM_KIT_DIR=$(resolve_kit_dir "$TESTPY" hooks render-message.js "$HERE") || exit 2
RM_COPY="$KIT/${RM_KIT_DIR##*/}"  # the copy's renderer directory, named as the hooks kit's own is
mkdir -p "$RM_COPY"; cp "$HERE/messages.json" "$KIT/"; cp "${HERE%/"$KIT_REL"}/$RM_KIT_DIR/render-message.js" "$RM_COPY/"
cat > "$KIT/unattended.sh" <<'EOF'
#!/usr/bin/env bash
[ -n "${STOP_GUARD_TEST_COUNT:-}" ] && printf x >> "$STOP_GUARD_TEST_COUNT"
[ -n "${STOP_GUARD_TEST_LIVENESS_SLEEP:-}" ] && sleep "$STOP_GUARD_TEST_LIVENESS_SLEEP" >/dev/null 2>&1 </dev/null
[ "${1:-}" = --liveness ] && [ -n "${STOP_GUARD_TEST_LIVENESS:-}" ] && cat "$STOP_GUARD_TEST_LIVENESS"
exit "${STOP_GUARD_TEST_LIVENESS_RC:-0}"
EOF
export STOP_GUARD_TEST_LIVENESS="$TMP/liveness.txt"
unset STOP_GUARD_TEST_LIVENESS_RC STOP_GUARD_TEST_LIVENESS_SLEEP STOP_GUARD_LIVENESS_BOUND_MS \
      STOP_GUARD_TEST_COUNT STOP_GUARD_LIVENESS_CACHE
SID="11111111-2222-3333-4444-555555555555"

# set_liveness <phase> <verdict> — what the stub prints, in the driver's own key: value shape.
set_liveness() { printf 'phase: %s\nstate: live\nsession: %s\nverdict: %s\n' "$1" "$SID" "$2" > "$STOP_GUARD_TEST_LIVENESS"; }
# build_fixture <phase> <session-fact> [conf-extra-line] -> a scratch tree: .git/HEAD, a conf, one
# record whose `## Run facts` region carries the phase and the session fact.
build_fixture() {
  local d; d=$(mktemp -d "$TMP/fxFix.XXXXXX")
  mkdir -p "$d/.git" "$d/memory/builds/fxFix"
  printf 'ref: refs/heads/fxFix\n' > "$d/.git/HEAD"
  { printf 'MEMORY_ROOT=memory\n'; [ -n "${3:-}" ] && printf '%s\n' "$3"; } > "$d/.unattended.conf"
  printf '# fxFix\n\n## Run facts\nwitness: abc\nphase: %s\nsession: %s\n\n## Parked\n' "$1" "$2" > "$d/memory/builds/fxFix/RUN.md"
  printf '%s' "$d"
}
# build_payload <fixture> [extra-json-object] — BUILT by python, never hand-spliced; the extra object is
# merged over the base so an arm adds `background_tasks`, `agent_id` or `session_crons`.
build_payload() {
  "$TESTPY" -c 'import json,sys
p={"session_id":sys.argv[2],"hook_event_name":"Stop","cwd":sys.argv[1],"stop_hook_active":False}
p.update(json.loads(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3] else {})
print(json.dumps(p))' "$(resolve_native "$1")" "$SID" "${2:-}"
}
# run_hook <payload> — runs the copied hook; OUT, ERR and RC are what it did. THE LIVENESS GUARD: the
# hook exits 0 silently on unparseable stdin by design, so a builder that produced nothing makes
# every ALLOW arm pass for the wrong reason; an empty payload is a failed assertion, never a feed.
run_hook() {
  case "$1" in *'"session_id"'*) ;; *) print_bad "the payload builder produced nothing"; OUT=""; ERR=""; RC=99; return;; esac
  OUT=$(printf '%s' "$1" | node "$HOOK" 2>"$TMP/err"); RC=$?; ERR=$(cat "$TMP/err")
}
# The sidecar path, printed and left in `_sidecar`: a call site reads the global and forks no
# subshell for a printf (TOOL-aSparedSpawn-8 S10).
derive_sidecar() { printf -v _sidecar '%s/.git/unattended/stop.fxFix.log' "$1"; printf '%s' "$_sidecar"; }
# read_field <file> <key> — the LAST line's value, parsed as JSON, never grepped over raw bytes.
read_field() { "$TESTPY" -c 'import json,sys
ls=[l for l in open(sys.argv[1],encoding="utf-8").read().splitlines() if l.strip()]
v=json.loads(ls[-1])[sys.argv[2]]
print(json.dumps(v) if isinstance(v,(dict,list,bool)) or v is None else v)' "$1" "$2"; }
measure_lines() { grep -c '' "$1" 2>/dev/null || echo 0; }
# extract_reason <stdout> — the `reason` string of the block JSON.
extract_reason() { printf '%s' "$1" | "$TESTPY" -c 'import json,sys;d=json.loads(sys.stdin.read() or "{}");print(d["reason"] if d.get("decision")=="block" else "")'; }
# read_reason <stdout> — the same string read by node, whose output is UTF-8 on every host, so a needle
# holding a non-ASCII character compares; read_message <key> — the text of <key> in the copy's messages.json.
read_reason() { printf '%s' "$1" | node -e 'let s = ""; process.stdin.on("data", (c) => { s += c }).on("end", () => { const d = JSON.parse(s || "{}"); process.stdout.write(d.decision === "block" ? d.reason : "") })'; }
read_message() { node -e 'const m = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8")).messages[process.argv[2]]; process.stdout.write(m ? m.text : "")' "$(resolve_native "$KIT/messages.json")" "$1"; }
read_now_ms() { "$TESTPY" -c 'import time;print(int(time.time()*1000))'; }
# run_fxgit <args> — git in the fixture `$F`, with no host config and no output.
run_fxgit() { GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -C "$F" -c user.name=t -c user.email=t@t "$@" >/dev/null 2>&1; }
# ---- arms ----------------------------------------------------------------------------------------

# ---- AC1: an unbound session — no record names it — exits 0 silently and writes nothing. The
# ---- record is at BUILDING with `session: absent`, the literal that must never bind.
F=$(build_fixture BUILDING absent); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
check_same "AC1 unbound rc" "$RC" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
check_same "AC1 unbound stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; [ ! -e "$_sidecar" ] && print_ok "AC1 unbound writes no sidecar" || print_bad "AC1 unbound wrote $_sidecar"
# the literal `absent` is the driver's spelling of "no lease", so a payload whose session_id IS that
# word must not bind the record that carries it
run_hook "$(build_payload "$F" '{"session_id":"absent"}')"
check_same "AC1 the literal absent never binds" "$OUT" ""
derive_sidecar "$F" >/dev/null; [ ! -e "$_sidecar" ] && print_ok "AC1 the literal absent writes no sidecar" || print_bad "AC1 the literal absent wrote a line"

# ---- AC2: a bound session on an open run is BLOCKED, the reason names the slug, the count and
# ---- next.py, and the sidecar holds one block line with blocks 1.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
check_same "AC2 bound rc" "$RC" "0"
R=$(extract_reason "$OUT")
# Re-pointed by TOOL-dWellOiledMachine-966: the slug, phase and verdict are slot lines of their own now.
check_line "$R" "fxFix" "AC2 reason names the slug"
check_hit "$R" "block 1/6" "AC2 reason counts 1 of the default 6"
# Re-pointed by TOOL-dWellOiledMachine-2 S9: the step to take is the runtime kit's next.py, never --plan.
check_hit "$R" "next.py fxFix" "AC2 reason names next.py"
check_miss "$R" "--plan" "AC2 reason never names --plan"
check_line "$R" "BUILDING" "AC2 reason names the phase"
check_line "$R" "LIVE" "AC2 reason names the verdict"
derive_sidecar "$F" >/dev/null; check_same "AC2 one sidecar line" "$(measure_lines "$_sidecar")" "1"
derive_sidecar "$F" >/dev/null; check_same "AC2 line decision" "$(read_field "$_sidecar" decision)" "block"
derive_sidecar "$F" >/dev/null; check_same "AC2 line blocks" "$(read_field "$_sidecar" blocks)" "1"
derive_sidecar "$F" >/dev/null; check_same "AC2 line reason" "$(read_field "$_sidecar" reason)" "run-open"
derive_sidecar "$F" >/dev/null; check_same "AC2 line phase" "$(read_field "$_sidecar" phase)" "BUILDING"
derive_sidecar "$F" >/dev/null; check_same "AC2 line session" "$(read_field "$_sidecar" session)" "$SID"
# the key order is the spec's table, asserted once on the raw line
derive_sidecar "$F" >/dev/null; check_same "AC2 key order" "$("$TESTPY" -c 'import json,sys;print(" ".join(json.loads(open(sys.argv[1]).read().splitlines()[0]).keys()))' "$_sidecar")" \
  "utc session decision reason phase verdict blocks background_tasks stop_hook_active head session_crons"
# a second stop counts 2, from the file
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 2/6" "AC2 the second stop counts from the sidecar"
derive_sidecar "$F" >/dev/null; check_same "AC2 two sidecar lines" "$(measure_lines "$_sidecar")" "2"

# ---- AC3: a TERMINAL verdict allows, and the allow still writes its line.
F=$(build_fixture LANDED "$SID"); set_liveness LANDED TERMINAL
run_hook "$(build_payload "$F")"
check_same "AC3 terminal rc" "$RC" "0"
check_same "AC3 terminal stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC3 line decision" "$(read_field "$_sidecar" decision)" "allow"
derive_sidecar "$F" >/dev/null; check_same "AC3 line reason" "$(read_field "$_sidecar" reason)" "terminal"
derive_sidecar "$F" >/dev/null; check_same "AC3 line blocks" "$(read_field "$_sidecar" blocks)" "0"

# ---- TOOL-dDerivedDocket-61 AC6: a HELD verdict ALLOWS with reason `held`, ahead of the pending
# ---- background task this payload carries, and spends no block: a session that held correctly and
# ---- stops is never told to --plan or --abort. The same record read BUILDING is blocked `run-open`.
F=$(build_fixture HELD "$SID"); set_liveness HELD HELD
run_hook "$(build_payload "$F" '{"background_tasks":[{"id":"t1"}]}')"
check_same "U61 held rc" "$RC" "0"
check_same "U61 held stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "U61 line decision" "$(read_field "$_sidecar" decision)" "allow"
derive_sidecar "$F" >/dev/null; check_same "U61 line reason is held, ahead of background-tasks" "$(read_field "$_sidecar" reason)" "held"
derive_sidecar "$F" >/dev/null; check_same "U61 line blocks" "$(read_field "$_sidecar" blocks)" "0"
set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
derive_sidecar "$F" >/dev/null; check_same "U61 the same record at BUILDING is blocked run-open" "$(read_field "$_sidecar" reason)" "run-open"
check_same "U61 REASONS carries held directly after terminal" \
  "$(node -e 'const m=require(process.argv[1]);console.log(m.REASONS.slice(0,2).join(" "))' "$(resolve_native "$HOOK")")" "terminal held"

# ---- TOOL-dDerivedDocket-62 AC7: an ELSEWHERE verdict ALLOWS with reason `elsewhere` and spends no
# ---- block: the payload's cwd is a worktree not on the run's branch, whose copy cannot say whether
# ---- the run is open, and a `run-open` block would send the session to --plan from a stale copy.
# ---- RED against a hook copy without the `elsewhere` row: the stop is blocked `run-open`.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING ELSEWHERE
run_hook "$(build_payload "$F")"
check_same "U62 elsewhere rc" "$RC" "0"
check_same "U62 elsewhere stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "U62 line reason is elsewhere" "$(read_field "$_sidecar" reason)" "elsewhere"
derive_sidecar "$F" >/dev/null; check_same "U62 line blocks" "$(read_field "$_sidecar" blocks)" "0"
check_same "U62 REASONS carries elsewhere directly after held" \
  "$(node -e 'const m=require(process.argv[1]);console.log(m.REASONS.slice(1,3).join(" "))' "$(resolve_native "$HOOK")")" "held elsewhere"

# ---- AC4: a pending background task allows — the harness re-invokes the session when it ends.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F" '{"background_tasks":[{"id":"t1"},{"id":"t2"}]}')"
check_same "AC4 background rc" "$RC" "0"
check_same "AC4 background stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC4 line reason" "$(read_field "$_sidecar" reason)" "background-tasks"
derive_sidecar "$F" >/dev/null; check_same "AC4 line background_tasks" "$(read_field "$_sidecar" background_tasks)" "2"
run_hook "$(build_payload "$F" '{"background_tasks":[]}')"
check_hit "$(extract_reason "$OUT")" "block 1/6" "AC4 an empty array blocks"

# ---- AC5: the count is read from the sidecar and from nothing else: two seeded block lines for
# ---- this session against a knob of 2 exhaust it; one seeded line blocks 2/2; another session's
# ---- lines never move this session's count.
render_seedline() { printf '{"utc":"2026-09-16T00:00:00Z","session":"%s","decision":"block","reason":"run-open","phase":"BUILDING","verdict":"LIVE","blocks":%s,"background_tasks":0,"stop_hook_active":false,"session_crons":null}\n' "$1" "$2"; }
F=$(build_fixture BUILDING "$SID" 'STOP_GUARD_BLOCKS="2"'); set_liveness BUILDING LIVE
derive_sidecar "$F" >/dev/null; mkdir -p "$F/.git/unattended"; { render_seedline "$SID" 1; render_seedline "$SID" 2; } > "$_sidecar"
run_hook "$(build_payload "$F")"
check_same "AC5 exhausted rc" "$RC" "0"
check_same "AC5 exhausted stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC5 line reason" "$(read_field "$_sidecar" reason)" "blocks-exhausted"
derive_sidecar "$F" >/dev/null; check_same "AC5 line blocks" "$(read_field "$_sidecar" blocks)" "2"
check_miss "$ERR" "declares no STOP_GUARD_BLOCKS" "AC5 a declared knob prints no NOTE"
derive_sidecar "$F" >/dev/null; render_seedline "$SID" 1 > "$_sidecar"
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 2/2" "AC5 one seeded line blocks 2/2"
derive_sidecar "$F" >/dev/null; { render_seedline other-session 1; render_seedline other-session 2; } > "$_sidecar"
# the seed is asserted before the feed: an empty seed reads 0 and passes the next line vacuously
derive_sidecar "$F" >/dev/null; check_same "AC5 two lines seeded for another session" "$(measure_lines "$_sidecar")" "2"
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 1/2" "AC5 another session's lines are not counted"
derive_sidecar "$F" >/dev/null; check_same "AC5 three lines after the third stop" "$(measure_lines "$_sidecar")" "3"

# ---- TOOL-aProppedDoor-8: the bound counts the refusals since the last commit. The fixture is made a
# ---- repository with a commit, because a `.git` holding only HEAD names no commit and tests the old
# ---- count alone. P8-AC1 and P8-AC2: six stops at one commit are refused, every later one there is
# ---- allowed, and the first stop at the next commit is `block 1/6` again. RED against a count that
# ---- ignores `head`, which allows it with `blocks-exhausted`.
F=$(build_fixture BUILDING "$SID" 'STOP_GUARD_BLOCKS="6"'); set_liveness BUILDING LIVE; rm -rf "$F/.git"
run_fxgit init -q -b main; run_fxgit add -A; run_fxgit commit -q -m seed
P=$(build_payload "$F"); derive_sidecar "$F" >/dev/null
for N in 1 2 3 4 5 6; do run_hook "$P"; done
check_hit "$(extract_reason "$OUT")" "block 6/6" "P8-AC2 the sixth stop at one commit is refused"
check_same "P8-AC1 the line's head is the commit" "$(read_field "$_sidecar" head)" "$(git -C "$F" rev-parse HEAD)"
for N in 7 8; do
  run_hook "$P"
  check_same "P8-AC2 stop $N at that commit is allowed" "$RC|$OUT|$(read_field "$_sidecar" reason)" "0||blocks-exhausted"
done
run_fxgit commit -q --allow-empty -m work
run_hook "$P"
check_hit "$(extract_reason "$OUT")" "block 1/6" "P8-AC1 the first stop after a commit is refused as 1 of 6"
check_same "P8-AC1 the line's head is the new commit" "$(read_field "$_sidecar" head)" "$(git -C "$F" rev-parse HEAD)"
# ---- P8-AC3: measureBlocks over the spec's five rows, then the row of a commit that cannot be read,
# ---- which counts every line. RED when lines at an older commit are summed with those at the current one.
check_same "P8-AC3 measureBlocks over the table's rows" "$(node -e 'const m=require(process.argv[1]),fs=require("fs"),f=process.argv[2]
const row=(...runs)=>runs.flatMap(([n,head])=>Array(n).fill({session:"s",decision:"block",head})).map((l)=>JSON.stringify(l)+"\n").join("")
const rows=[[row([6,"A"]),"A"],[row([6,"A"]),"B"],[row([6,"A"],[2,"B"]),"B"],[row([6]),"B"],[row([6],[1,"A"]),"B"],[row([6,"A"],[2,"B"]),""]]
console.log(rows.map(([text,head])=>{fs.writeFileSync(f,text);return m.measureBlocks(f,"s",head)}).join(" "))' \
  "$(resolve_native "$HOOK")" "$(resolve_native "$TMP/rows.log")")" "6 0 2 6 0 8"
# ---- P8-AC4: a `.git` holding no commit writes an empty head, and the stop after the bound is allowed.
# ---- RED when an empty head is read as a new commit: the guard then never lets go.
F=$(build_fixture BUILDING "$SID" 'STOP_GUARD_BLOCKS="6"'); set_liveness BUILDING LIVE
P=$(build_payload "$F"); derive_sidecar "$F" >/dev/null
for N in 1 2 3 4 5 6; do run_hook "$P"; done
check_same "P8-AC4 the sixth stop is refused with an empty head" "$(read_field "$_sidecar" decision)|$(read_field "$_sidecar" head)" "block|"
run_hook "$P"
check_same "P8-AC4 the stop after the bound is allowed" "$RC|$OUT|$(read_field "$_sidecar" reason)" "0||blocks-exhausted"

# ---- AC6: no knob declared — the NOTE once on stderr and the default 6 in the reason; a malformed
# ---- knob ALLOWS with knob-malformed at rc 0, never the driver's exit 2, which is a block.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
check_same "AC6 NOTE once" "$(printf '%s\n' "$ERR" | grep -c 'declares no STOP_GUARD_BLOCKS')" "1"
check_hit "$(extract_reason "$OUT")" "block 1/6" "AC6 the default is 6"
F=$(build_fixture BUILDING "$SID" 'STOP_GUARD_BLOCKS="zero"'); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
check_same "AC6 malformed rc" "$RC" "0"
check_same "AC6 malformed stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC6 line reason" "$(read_field "$_sidecar" reason)" "knob-malformed"
check_hit "$ERR" "not a positive integer" "AC6 malformed says so on stderr"
F=$(build_fixture BUILDING "$SID" 'export STOP_GUARD_BLOCKS=3 # a comment'); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 1/3" "AC6 an exported, commented knob line reads 3"

# ---- AC7: an unreadable liveness — a non-zero exit, then no verdict line — allows and says so.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
STOP_GUARD_TEST_LIVENESS_RC=1 run_hook "$(build_payload "$F")"
check_same "AC7 rc-1 rc" "$RC" "0"
check_same "AC7 rc-1 stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC7 rc-1 line reason" "$(read_field "$_sidecar" reason)" "liveness-unreadable"
derive_sidecar "$F" >/dev/null; check_same "AC7 rc-1 line verdict" "$(read_field "$_sidecar" verdict)" "unreadable"
derive_sidecar "$F" >/dev/null; check_same "AC7 rc-1 line phase" "$(read_field "$_sidecar" phase)" "unknown"
printf 'phase: BUILDING\nstate: live\n' > "$STOP_GUARD_TEST_LIVENESS"
run_hook "$(build_payload "$F")"
check_same "AC7 no-verdict rc" "$RC" "0"
check_same "AC7 no-verdict stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC7 no-verdict line reason" "$(read_field "$_sidecar" reason)" "liveness-unreadable"
# a missing stub is the same class: the spawn fails, the stop allows
mv "$KIT/unattended.sh" "$KIT/unattended.sh.aside"
run_hook "$(build_payload "$F")"
check_same "AC7 no-driver rc" "$RC" "0"
derive_sidecar "$F" >/dev/null; check_same "AC7 no-driver line reason" "$(read_field "$_sidecar" reason)" "liveness-unreadable"
mv "$KIT/unattended.sh.aside" "$KIT/unattended.sh"

# ---- AC8: session_crons is copied VERBATIM, and stop_hook_active appends the continuation.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
CRONS='[{"id":"c1","schedule":"*/10 * * * *","prompt":"tick"},{"id":"c2","schedule":"0 * * * *","prompt":"wake","extra":[1,2]}]'
run_hook "$(build_payload "$F" "{\"session_crons\":$CRONS,\"stop_hook_active\":true}")"
derive_sidecar "$F" >/dev/null; check_same "AC8 crons deep-equal" "$("$TESTPY" -c 'import json,sys
line=json.loads(open(sys.argv[1]).read().splitlines()[-1])
print("same" if line["session_crons"]==json.loads(sys.argv[2]) else "differs")' "$_sidecar" "$CRONS")" "same"
derive_sidecar "$F" >/dev/null; check_same "AC8 line stop_hook_active" "$(read_field "$_sidecar" stop_hook_active)" "true"
# Re-pointed by TOOL-dWellOiledMachine-966: the continuation is the table's run-open.continued section, the
# line before the rule line; read_reason and read_message read UTF-8 through node, so its em dash compares.
R=$(read_reason "$OUT")
SG_CONT=$(read_message hooks.stop-guard.run-open.continued)
_t=$(tail -n 2 <<<"$R" | head -n 1)
check_same "AC8 reason ends with the continuation, then its rule line" "${SG_CONT:+found}|$_t|${R##* }" "found|$SG_CONT|run-open"
run_hook "$(build_payload "$F")"
derive_sidecar "$F" >/dev/null; check_same "AC8 absent crons is null" "$(read_field "$_sidecar" session_crons)" "null"
check_miss "$(read_reason "$OUT")" "${SG_CONT:-no continuation row in the table}" "AC8 the first stop carries no continuation"

# ---- AC9: a sub-agent-shaped payload never binds: agent_id, then SubagentStop; and the fragment
# ---- registers Stop alone.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F" '{"agent_id":"a-1","agent_type":"worker"}')"
check_same "AC9 agent_id rc" "$RC" "0"
check_same "AC9 agent_id stdout empty" "$OUT" ""
run_hook "$(build_payload "$F" '{"hook_event_name":"SubagentStop"}')"
check_same "AC9 SubagentStop rc" "$RC" "0"
check_same "AC9 SubagentStop stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; [ ! -e "$_sidecar" ] && print_ok "AC9 neither wrote a line" || print_bad "AC9 a sub-agent payload wrote a line"
check_same "AC9 fragment event Stop" "$(grep -c '"event": "Stop"' "$HERE/stop-guard.fragment.json")" "1"
check_same "AC9 fragment never SubagentStop" "$(grep -c SubagentStop "$HERE/stop-guard.fragment.json")" "0"
# unparseable stdin and an empty session_id are the same silent exit
OUT=$(printf 'not json' | node "$HOOK" 2>/dev/null); RC=$?
check_same "AC9 unparseable stdin rc" "$RC" "0"
check_same "AC9 unparseable stdin stdout empty" "$OUT" ""

# ---- AC10: a worktree's `.git` FILE routes the sidecar to the per-worktree git dir it names.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
mkdir -p "$F/wt-git"; mv "$F/.git/HEAD" "$F/wt-git/HEAD"; rmdir "$F/.git"
printf 'gitdir: %s\n' "$(resolve_native "$F/wt-git")" > "$F/.git"
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 1/6" "AC10 the worktree fixture binds and blocks"
[ -f "$F/wt-git/unattended/stop.fxFix.log" ] && print_ok "AC10 the line landed under the named git dir" || print_bad "AC10 no line under $F/wt-git"
check_same "AC10 exactly one stop.fxFix.log under the fixture" "$(find "$F" -name 'stop.fxFix.log' | grep -c '')" "1"

# ---- THE `landing-unstamped` ROW (TOOL-aWokenSentinel-8). `--landed` runs after the lander, so its
# ---- refusals fire when the witness is already on the default branch and `--liveness` reads
# ---- FINISHED-UNSTAMPED; each ends the turn on the promise that this hook continues the session.
# ---- Spec 3's table ALLOWED that verdict, which wedged every wired landing at LANDING (audit B1).
# ---- A bound session at that verdict BLOCKS, bounded by the same knob as `run-open`, and is told
# ---- `--landed` is the one act left — never `--plan`, which sends a finished run to build nothing.
# ---- Observed RED first against the hook at this unit's base, where the stop is allowed.
# ---- U8-AC1: the block, its reason text, and the sidecar line carrying the listing verbatim.
F=$(build_fixture LANDING "$SID"); set_liveness LANDING FINISHED-UNSTAMPED
CRONS='[{"id":"f1209d79","schedule":"*/10 * * * *","prompt":"tick"}]'
run_hook "$(build_payload "$F" "{\"session_crons\":$CRONS}")"
check_same "U8-AC1 finished-unstamped rc" "$RC" "0"
check_same "U8-AC1 the stop is blocked" "$(printf '%s' "$OUT" | "$TESTPY" -c 'import json,sys;print(json.loads(sys.stdin.read() or "{}").get("decision",""))')" "block"
R=$(extract_reason "$OUT")
check_hit "$R" "finished and unstamped" "U8-AC1 reason says finished and unstamped"
check_hit "$R" "unattended.sh --landed fxFix" "U8-AC1 reason names --landed"
check_hit "$R" "block 1/6" "U8-AC1 reason counts 1 of the default 6"
check_line "$R" "LANDING" "U8-AC1 reason names the phase"
check_miss "$R" "--plan" "U8-AC1 reason never names --plan"
check_miss "$R" "--abort" "U8-AC1 reason never names --abort"
derive_sidecar "$F" >/dev/null; check_same "U8-AC1 line decision" "$(read_field "$_sidecar" decision)" "block"
derive_sidecar "$F" >/dev/null; check_same "U8-AC1 line reason" "$(read_field "$_sidecar" reason)" "landing-unstamped"
derive_sidecar "$F" >/dev/null; check_same "U8-AC1 line phase" "$(read_field "$_sidecar" phase)" "LANDING"
derive_sidecar "$F" >/dev/null; check_same "U8-AC1 line verdict" "$(read_field "$_sidecar" verdict)" "FINISHED-UNSTAMPED"
derive_sidecar "$F" >/dev/null; check_same "U8-AC1 line crons deep-equal" "$("$TESTPY" -c 'import json,sys
line=json.loads(open(sys.argv[1]).read().splitlines()[-1])
print("same" if line["session_crons"]==json.loads(sys.argv[2]) else "differs")' "$_sidecar" "$CRONS")" "same"
# ---- U8-AC2: the cap is the shared knob — two seeded landing-unstamped lines against 2 exhaust it,
# ---- one seeded line blocks 2/2; the seed is asserted before the feed.
render_landingline() { printf '{"utc":"2026-09-20T00:00:00Z","session":"%s","decision":"block","reason":"landing-unstamped","phase":"LANDING","verdict":"FINISHED-UNSTAMPED","blocks":%s,"background_tasks":0,"stop_hook_active":false,"session_crons":[]}\n' "$1" "$2"; }
F=$(build_fixture LANDING "$SID" 'STOP_GUARD_BLOCKS="2"'); set_liveness LANDING FINISHED-UNSTAMPED
derive_sidecar "$F" >/dev/null; mkdir -p "$F/.git/unattended"; { render_landingline "$SID" 1; render_landingline "$SID" 2; } > "$_sidecar"
derive_sidecar "$F" >/dev/null; check_same "U8-AC2 two lines seeded" "$(measure_lines "$_sidecar")" "2"
run_hook "$(build_payload "$F")"
check_same "U8-AC2 exhausted rc" "$RC" "0"
check_same "U8-AC2 exhausted stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "U8-AC2 line reason" "$(read_field "$_sidecar" reason)" "blocks-exhausted"
derive_sidecar "$F" >/dev/null; render_landingline "$SID" 1 > "$_sidecar"
run_hook "$(build_payload "$F")"
check_hit "$(extract_reason "$OUT")" "block 2/2" "U8-AC2 one seeded line blocks 2/2"
# ---- U8-AC3: a pending background task still allows at this verdict — the harness re-invokes.
F=$(build_fixture LANDING "$SID"); set_liveness LANDING FINISHED-UNSTAMPED
run_hook "$(build_payload "$F" '{"background_tasks":[{"id":"t1"}]}')"
check_same "U8-AC3 background rc" "$RC" "0"
check_same "U8-AC3 background stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "U8-AC3 line reason" "$(read_field "$_sidecar" reason)" "background-tasks"
# ---- U8-AC5: an UNBOUND record at LANDING never reaches the row — every pre-unit-1 record in the
# ---- tree keeps ending its turns silently.
F=$(build_fixture LANDING absent); set_liveness LANDING FINISHED-UNSTAMPED
run_hook "$(build_payload "$F")"
check_same "U8-AC5 unbound rc" "$RC" "0"
check_same "U8-AC5 unbound stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; [ ! -e "$_sidecar" ] && print_ok "U8-AC5 unbound writes no sidecar" || print_bad "U8-AC5 unbound wrote $_sidecar"

# ---- TOOL-dWellOiledMachine-966 AC4: both blocks and the continuation are the table's texts. A continued stop
# ---- of each reason class opens with its `.block` message's first line, holds its values as lines, and ends
# ---- with its rule's `.continued` message, then its rule line; with the copy's messages.json removed the stop
# ---- is still blocked, naming the key unavailable and keeping the rule line. RED against a block composed in
# ---- code, whose first line is no line of the table. WHAT THIS DOES NOT CHECK: the units' wording.
check_block() { # <name> <key> <rule> <reason> <line>... — the head of <key>, each line, its continuation, its rule
  local name=$1 key=$2 rule=$3 r=$4 head cont tok miss=""; shift 4
  head=$(read_message "hooks.stop-guard.$key.block" | head -n 1); cont=$(read_message "hooks.stop-guard.$key.continued")
  for tok in "$@"; do grep -qxF -- "$tok" <<<"$r" || miss="$miss [$tok]"; done
  if [ -n "$head" ] && [ -n "$cont" ] && [ -z "$miss" ] && [ "$(head -n 1 <<<"$r")" = "$head" ] \
    && [ "$(tail -n 2 <<<"$r" | head -n 1)" = "$cont" ] && [ "$(tail -n 1 <<<"$r")" = "rule — $rule" ]
  then print_ok "$name"; else print_bad "$name: missing${miss:- none}, or no table head, continuation or rule tail in [$r]"; fi
}
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
run_hook "$(build_payload "$F" '{"stop_hook_active":true}')"
check_block "DW966 AC4 a continued run-open stop is the table's block and continuation" run-open run-open \
  "$(read_reason "$OUT")" fxFix BUILDING LIVE "block 1/6"
F=$(build_fixture LANDING "$SID"); set_liveness LANDING FINISHED-UNSTAMPED
run_hook "$(build_payload "$F" '{"stop_hook_active":true}')"
check_block "DW966 AC4 a continued landing-unstamped stop is the table's block and continuation" landing-unstamped landing-unstamped \
  "$(read_reason "$OUT")" fxFix LANDING "block 1/6"
mv "$KIT/messages.json" "$KIT/messages.json.off"
F=$(build_fixture LANDING "$SID"); set_liveness LANDING FINISHED-UNSTAMPED
run_hook "$(build_payload "$F" '{"stop_hook_active":true}')"
R=$(read_reason "$OUT")
check_same "DW966 AC4 with no messages.json the stop is still blocked, naming the key, its rule line last" \
  "$(grep -c 'message hooks.stop-guard.landing-unstamped.block unavailable (no messages.json)' <<<"$R")|$(tail -n 1 <<<"$R")" \
  "1|rule — landing-unstamped"
mv "$KIT/messages.json.off" "$KIT/messages.json"
# TOOL-dWellOiledMachine-90 S40 (AC9): the hooks kit's renderer moved aside in the copy, the stop is still blocked
# by run-lease.js's stand-in, naming `render-message.js not loaded`, its rule line last.
mv "$RM_COPY/render-message.js" "$RM_COPY/render-message.js.off"
F=$(build_fixture LANDING "$SID"); set_liveness LANDING FINISHED-UNSTAMPED
run_hook "$(build_payload "$F" '{"stop_hook_active":true}')"
R=$(read_reason "$OUT")
check_same "DW90 AC9 with render-message.js absent the stop is still blocked, naming it not loaded, its rule line last" \
  "$(grep -c 'message hooks.stop-guard.landing-unstamped.block unavailable (render-message.js not loaded)' <<<"$R")|$(tail -n 1 <<<"$R")" \
  "1|rule — landing-unstamped"
mv "$RM_COPY/render-message.js.off" "$RM_COPY/render-message.js"

# ---- TOOL-dWellOiledMachine-28 AC4: the pack reaches the driver through `driver.sh` beside it, never an
# ---- `unattended.sh` of its own directory. A second copy holds a `driver.sh` whose `--dir` names another
# ---- directory, where a counting stub driver sits, and a decoy `unattended.sh` beside the hook that counts into
# ---- its own file. The stop blocks, the resolved stub counts one `--liveness`, the decoy none, and the abort
# ---- command names the resolved directory. Then the staging the arm is RED against: the driver beside the pack
# ---- and none at the resolved directory, so the stop reads no verdict and the decoy is still never run.
KIT4="$TMP/kit4"; DRV4="$TMP/drv4"; mkdir -p "$KIT4/hooks" "$DRV4"
cp "$HERE/stop-guard.js" "$HERE/run-lease.js" "$KIT/messages.json" "$KIT4/"; cp "$KIT/hooks/"* "$KIT4/hooks/"
build_driver_stub "$KIT4" "$DRV4"
cp "$KIT/unattended.sh" "$DRV4/unattended.sh"
printf '#!/usr/bin/env bash\nprintf x >> %q\nexit 0\n' "$TMP/decoy.count" > "$KIT4/unattended.sh"
rm -f "$TMP/decoy.count" "$TMP/drv4.count"
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
OUT=$(printf '%s' "$(build_payload "$F")" | STOP_GUARD_TEST_COUNT="$TMP/drv4.count" node "$KIT4/stop-guard.js" 2>"$TMP/err"); RC=$?
R=$(extract_reason "$OUT")
check_same "U28 AC4 the stop through the resolved driver exits 0" "$RC" "0"
check_hit  "$R" "block 1/6" "U28 AC4 the open run blocks"
_drv=""; [ ! -f "$TMP/drv4.count" ] || _drv=$(<"$TMP/drv4.count")
_dcy=""; [ ! -f "$TMP/decoy.count" ] || _dcy=$(<"$TMP/decoy.count")
check_same "U28 AC4 the resolved stub counts one --liveness and the decoy none" "$_drv|$_dcy" "x|"
check_hit  "$R" "drv4/unattended.sh --abort fxFix" "U28 AC4 the abort command names the resolved directory's driver"
rm -f "$DRV4/unattended.sh" "$TMP/decoy.count"
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
OUT=$(printf '%s' "$(build_payload "$F")" | node "$KIT4/stop-guard.js" 2>"$TMP/err"); RC=$?
derive_sidecar "$F" >/dev/null
_dcy=""; [ ! -f "$TMP/decoy.count" ] || _dcy=$(<"$TMP/decoy.count")
check_same "U28 AC4 with no driver at the resolved directory the stop reads no verdict, the decoy unrun" "$RC|$(read_field "$_sidecar" reason)|$_dcy" "0|liveness-unreadable|"

# ---- AC18: the two bounds side by side — the default under the harness cap, the cap pinned at 8.
check_same "AC18 BLOCKS_DEFAULT <= HARNESS_CONSECUTIVE_CAP" \
  "$(node -e 'const m=require(process.argv[1]);console.log(m.BLOCKS_DEFAULT<=m.HARNESS_CONSECUTIVE_CAP?"under":"over")' "$(resolve_native "$HOOK")")" "under"
check_same "AC18 HARNESS_CONSECUTIVE_CAP is 8" "$(node -e 'console.log(require(process.argv[1]).HARNESS_CONSECUTIVE_CAP)' "$(resolve_native "$HOOK")")" "8"
check_same "AC18 the suite is withheld by the descriptor" "$(grep -c 'stop-guard.test.sh' "$HERE/kit.toml")" "1"

# ---- AC19: an unwritable sidecar ALLOWS — a bound the hook cannot derive is one it cannot
# ---- enforce; and a hung liveness is bounded, not waited on.
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
printf 'a file where the directory goes\n' > "$F/.git/unattended"
run_hook "$(build_payload "$F")"
check_same "AC19 unwritable rc" "$RC" "0"
check_same "AC19 unwritable stdout empty" "$OUT" ""
check_hit "$ERR" "sidecar-unwritable" "AC19 unwritable says so on stderr"
check_same "AC19 unwritable wrote nothing" "$(cat "$F/.git/unattended")" "a file where the directory goes"
F=$(build_fixture BUILDING "$SID"); set_liveness BUILDING LIVE
T0=$(read_now_ms)
# THE SLEEP IS LONG AND THE WINDOW WIDE ON PURPOSE: the property is that the 500 ms bound fires
# INSTEAD of the probe's sleep completing, and a 2 s window against a 3 s sleep made that a
# wall-clock coin toss: it read 2560 ms under the eight-wide pool and the row went red for load.
STOP_GUARD_TEST_LIVENESS_SLEEP=30 STOP_GUARD_LIVENESS_BOUND_MS=500 run_hook "$(build_payload "$F")"
T1=$(read_now_ms)
check_same "AC19 hung liveness rc" "$RC" "0"
check_same "AC19 hung liveness stdout empty" "$OUT" ""
derive_sidecar "$F" >/dev/null; check_same "AC19 hung liveness line reason" "$(read_field "$_sidecar" reason)" "liveness-unreadable"
[ $((T1 - T0)) -lt 10000 ] && print_ok "AC19 the bound fired well inside the 30 s sleep it bounded ($((T1 - T0)) ms)" || print_bad "AC19 the bound did not fire: $((T1 - T0)) ms"

# ---- TOOL-aLightenedLoop-5: THE LIVENESS CACHE. Each arm runs on a `git init` fixture, whose real
# ---- git dir lets `show-ref` answer, with the stub counting its own spawns into STOP_GUARD_TEST_COUNT:
# ---- a stop served from `liveness.fxFix.json` leaves the counter where it was. The stub fixtures above
# ---- carry a `.git` holding only HEAD, so the key is null there and every arm above runs uncached; the
# ---- one repository among them, TOOL-aProppedDoor-8's, prints a LIVE with no clock lines, never stored.
COUNT="$TMP/count"; export STOP_GUARD_TEST_COUNT="$COUNT"
# build_gitfixture -> build_fixture's tree at BUILDING bound to $SID, made a repository with one
# commit on main; the spawn counter is emptied.
build_gitfixture() {
  local F; F=$(build_fixture BUILDING "$SID"); rm -rf "$F/.git"
  run_fxgit init -q -b main; run_fxgit add -A; run_fxgit commit -q -m seed
  : > "$COUNT"; printf '%s' "$F"
}
read_count() { wc -c < "$COUNT" | tr -d ' '; }
# set_live_clock <last-move> <stale-bound> — the stub prints LIVE with the two clock lines.
set_live_clock() { printf 'phase: BUILDING\nstate: live\nsession: %s\nverdict: LIVE\nlast-move: %s\nstale-bound: %s\n' "$SID" "$1" "$2" > "$STOP_GUARD_TEST_LIVENESS"; }
CACHE_REL=.git/unattended/liveness.fxFix.json
BG='{"background_tasks":[{"id":"t1"}]}'

# ---- L5-AC3: two stops, nothing moved between them — one spawn, the same stdout and sidecar line,
# ---- and the cache file. RED when checkSession calls runLiveness directly: the counter reads 2.
F=$(build_gitfixture); set_live_clock 0 3600
run_hook "$(build_payload "$F" "$BG")"; OUT1=$OUT
run_hook "$(build_payload "$F" "$BG")"
check_same "L5-AC3 two unchanged stops spawn the driver once" "$(read_count)" "1"
check_same "L5-AC3 the two stdouts are identical" "$OUT" "$OUT1"
derive_sidecar "$F" >/dev/null; check_same "L5-AC3 the two sidecar lines match but for utc" "$("$TESTPY" -c 'import json,sys
ls=[json.loads(l) for l in open(sys.argv[1],encoding="utf-8").read().splitlines() if l.strip()]
[l.pop("utc") for l in ls]
print("same" if len(ls)==2 and ls[0]==ls[1] and ls[1]["verdict"]=="LIVE" else "differs")' "$_sidecar")" "same"
[ -f "$F/$CACHE_REL" ] && print_ok "L5-AC3 liveness.fxFix.json exists" || print_bad "L5-AC3 no $F/$CACHE_REL"

# ---- L5-AC4: one input moved between two stops — each move costs one spawn. RED when
# ---- deriveLivenessKey drops the part that move reaches.
F=$(build_gitfixture); set_live_clock 0 3600
P=$(build_payload "$F" "$BG")
run_hook "$P"; run_hook "$P"
check_same "L5-AC4 the baseline second stop is served from cache" "$(read_count)" "1"
for MOVE in record commit checkout remote-ref landed conf config driver session; do
  N=$(read_count)
  case $MOVE in
    record)     printf '\n' >> "$F/memory/builds/fxFix/RUN.md" ;;
    # the commit move also makes `other` at the new sha, so the checkout move rewrites
    # <gitDir>/HEAD alone: `show-ref --head` prints the same lines before and after it
    commit)     run_fxgit commit -q --allow-empty -m move; run_fxgit branch other ;;
    checkout)   run_fxgit checkout -q other ;;
    remote-ref) run_fxgit update-ref refs/remotes/origin/main HEAD ;;
    landed)     mkdir -p "$F/.git/unattended"; printf 'landed\n' >> "$F/.git/unattended/landed.fxFix.log" ;;
    conf)       printf '# moved\n' >> "$F/.unattended.conf" ;;
    config)     run_fxgit config branch.fxFix.remote origin ;;
    driver)     printf '# moved\n' >> "$KIT/unattended.sh" ;;
  esac
  if [ "$MOVE" = session ]; then
    # a second session bound by the same RUN.md: one record names one session, so the read is
    # called directly with the other id against the same lease
    node -e 'const m=require(process.argv[1]);m.readLiveness(process.argv[2],{root:process.argv[3],gitDir:process.argv[3]+"/.git"},{slug:"fxFix",record:"memory/builds/fxFix/RUN.md"},"other-session")' \
      "$(resolve_native "$HOOK")" "$(resolve_native "$KIT")" "$(resolve_native "$F")"
  else
    run_hook "$P"
  fi
  check_same "L5-AC4 a moved $MOVE spawns the driver again" "$(read_count)" "$((N + 1))"
done

# ---- L5-AC5: the clock — a LIVE entry whose deadline is past the 1 s bound plus one second is
# ---- served; one that a fresh read could already call STALE is not. RED when the deadline is ignored.
F=$(build_gitfixture); set_live_clock 0 3600
STOP_GUARD_LIVENESS_BOUND_MS=1000 run_hook "$(build_payload "$F" "$BG")"
STOP_GUARD_LIVENESS_BOUND_MS=1000 run_hook "$(build_payload "$F" "$BG")"
check_same "L5-AC5 a far deadline is served from cache" "$(read_count)" "1"
# ---- TOOL-aLightenedLoop-6: the margin's boundary, with Date.now pinned to one second T and a 3 s
# ---- bound (wait 3), so the hit test `T + 3 + 1 <= deadline` is exact. Stale-bound 3 stores
# ---- deadline T + 3, a miss; stale-bound 4 stores T + 4, a hit. RED when the `+ 1` is dropped
# ---- (the inside arm counts 1) or the margin widens (the on-margin arm counts 2).
# run_pinned_read <T> — one readLiveness call through the export with Date.now pinned to T seconds.
run_pinned_read() {
  STOP_GUARD_LIVENESS_BOUND_MS=3000 node -e 'const m=require(process.argv[1]);const t=Number(process.argv[4]);Date.now=()=>t*1000;m.readLiveness(process.argv[2],{root:process.argv[3],gitDir:process.argv[3]+"/.git"},{slug:"fxFix",record:"memory/builds/fxFix/RUN.md"},"pinned-session")' \
    "$(resolve_native "$HOOK")" "$(resolve_native "$KIT")" "$(resolve_native "$F")" "$1"
}
T=$(date +%s)
F=$(build_gitfixture); set_live_clock 0 3
run_pinned_read "$T"
[ -f "$F/$CACHE_REL" ] && print_ok "L5-AC5 the inside-margin LIVE was stored" || print_bad "L5-AC5 the inside-margin LIVE was not stored"
run_pinned_read "$T"
check_same "L5-AC5 a deadline inside the wait+1 margin spawns the driver again" "$(read_count)" "2"
F=$(build_gitfixture); set_live_clock 0 4
run_pinned_read "$T"; run_pinned_read "$T"
check_same "L5-AC5 a deadline on the wait+1 margin is served from cache" "$(read_count)" "1"

# ---- L5-AC6: what is never stored — STALE, a non-zero exit, no verdict line, a LIVE without digit
# ---- clock lines. RED when the store admits STALE.
# test_nostore <label> [rc] — two stops on a fresh fixture over the stub's current output.
test_nostore() {
  F=$(build_gitfixture)
  STOP_GUARD_TEST_LIVENESS_RC=${2:-0} run_hook "$(build_payload "$F" "$BG")"
  [ ! -e "$F/$CACHE_REL" ] && print_ok "L5-AC6 $1 writes no liveness.fxFix.json" || print_bad "L5-AC6 $1 wrote $F/$CACHE_REL"
  STOP_GUARD_TEST_LIVENESS_RC=${2:-0} run_hook "$(build_payload "$F" "$BG")"
  check_same "L5-AC6 $1 spawns the driver on the second stop" "$(read_count)" "2"
}
printf 'phase: BUILDING\nstate: live\nverdict: STALE\nlast-move: 0\nstale-bound: 3600\n' > "$STOP_GUARD_TEST_LIVENESS"; test_nostore STALE
set_live_clock 0 3600; test_nostore "a non-zero exit" 1
printf 'phase: BUILDING\nstate: live\n' > "$STOP_GUARD_TEST_LIVENESS"; test_nostore "no verdict line"
set_live_clock unknown 3600; test_nostore "LIVE without a digit last-move"
set_live_clock 0 unknown; test_nostore "LIVE without a digit stale-bound"

# ---- L5-AC7: a torn cache file, and a cache path that cannot hold the file, each stop exactly as a
# ---- run with no cache: stdout, exit code, stderr and the sidecar line but its utc and head, by cmp. RED when
# ---- a parse error escapes readLiveness, so main's fail-open catch exits with no sidecar line.
# write_capture <prefix> — the last run_hook's four outputs, as files cmp can compare.
write_capture() {
  printf '%s' "$OUT" > "$1.out"; printf '%s' "$RC" > "$1.rc"; printf '%s' "$ERR" > "$1.err"
  derive_sidecar "$F" >/dev/null
  "$TESTPY" -c 'import json,sys
ls=[json.loads(l) for l in open(sys.argv[1],encoding="utf-8").read().splitlines() if l.strip()]
[(l.pop("utc"), l.pop("head")) for l in ls]  # each capture has a fixture, and so a commit, of its own
print(json.dumps(ls))' "$_sidecar" > "$1.line" 2>&1
}
set_live_clock 0 3600
F=$(build_gitfixture); STOP_GUARD_LIVENESS_CACHE=off run_hook "$(build_payload "$F")"; write_capture "$TMP/nocache"
F=$(build_gitfixture); mkdir -p "$F/.git/unattended"; printf '{"key":' > "$F/$CACHE_REL"
run_hook "$(build_payload "$F")"; write_capture "$TMP/torn"
F=$(build_gitfixture); mkdir -p "$F/$CACHE_REL"
run_hook "$(build_payload "$F")"; write_capture "$TMP/unholdable"
for K in out rc err line; do
  cmp -s "$TMP/torn.$K" "$TMP/nocache.$K" && print_ok "L5-AC7 a torn cache file: the $K equals a run with no cache" || print_bad "L5-AC7 a torn cache file: the $K differs"
  cmp -s "$TMP/unholdable.$K" "$TMP/nocache.$K" && print_ok "L5-AC7 an unholdable cache path: the $K equals a run with no cache" || print_bad "L5-AC7 an unholdable cache path: the $K differs"
done
check_hit "$(<"$TMP/nocache.line")" '"reason": "run-open"' "L5-AC7 the no-cache capture holds its sidecar line"

# ---- L5-AC8: the stub fixture, whose `.git` holds only HEAD, nested inside a repository: the key is
# ---- null and nothing is stored. RED when show-ref runs without --git-dir and resolves the outer repo.
O="$TMP/outer"; mkdir -p "$O"; F="$O"; run_fxgit init -q; run_fxgit commit -q --allow-empty -m outer
F=$(build_fixture BUILDING "$SID"); mv "$F" "$O/"; F="$O/${F##*/}"; set_live_clock 0 3600
check_same "L5-AC8 deriveLivenessKey is null on a HEAD-only .git" "$(cd "$F" && node -e 'const m=require(process.argv[1]);const r=process.argv[2];console.log(String(m.deriveLivenessKey({root:r,gitDir:r+"/.git"},process.argv[3],"memory/builds/fxFix/RUN.md","fxFix","s")))' \
  "$(resolve_native "$HOOK")" "$(resolve_native "$F")" "$(resolve_native "$KIT")")" "null"
run_hook "$(build_payload "$F" "$BG")"
[ ! -e "$F/$CACHE_REL" ] && print_ok "L5-AC8 no liveness.fxFix.json under a HEAD-only .git" || print_bad "L5-AC8 wrote $F/$CACHE_REL"

# ---- L5-AC11: STOP_GUARD_LIVENESS_CACHE=off is today's spawn on every stop: no file is written, and
# ---- an existing valid one is neither served nor touched. RED when readLiveness ignores the switch.
F=$(build_gitfixture); set_live_clock 0 3600
STOP_GUARD_LIVENESS_CACHE=off run_hook "$(build_payload "$F" "$BG")"
STOP_GUARD_LIVENESS_CACHE=off run_hook "$(build_payload "$F" "$BG")"
check_same "L5-AC11 two stops with the switch off spawn twice" "$(read_count)" "2"
[ ! -e "$F/$CACHE_REL" ] && print_ok "L5-AC11 the switch off writes no liveness.fxFix.json" || print_bad "L5-AC11 the switch off wrote $F/$CACHE_REL"
run_hook "$(build_payload "$F" "$BG")"
cp "$F/$CACHE_REL" "$TMP/cache.before" 2>/dev/null
STOP_GUARD_LIVENESS_CACHE=off run_hook "$(build_payload "$F" "$BG")"
check_same "L5-AC11 a valid entry is not served with the switch off" "$(read_count)" "4"
cmp -s "$F/$CACHE_REL" "$TMP/cache.before" && print_ok "L5-AC11 the switch off leaves the entry's bytes unchanged" || print_bad "L5-AC11 the entry moved or is absent"
unset STOP_GUARD_TEST_COUNT

# ---- AC11: ONE arm against the REAL driver, on a `git init` fixture seeded by the adopter suite's
# ---- own seed() — extracted as one function, never the suite — which commits once so HEAD is
# ---- born and the driver's clock probe is live. The line's verdict is whatever the copied driver's
# ---- own --liveness prints, read by the arm, never a literal.
TR_T=${KIT_REL%/*}; [ "$TR_T" = "$KIT_REL" ] && TR_T=""; [ -z "$TR_T" ] || TR_T="$TR_T/"
eval "$(sed -n '/^seed() {/,/^}/p' "$DRV_HERE/adopt-unattended.test.sh")"
# The seed copies the driver kit from its own HERE into its own KIT_REL, so it runs with both pointed at the driver
# kit; this kit's hook, its module and the real `driver.sh` then go to this kit's path, where the real
# `driver.sh` finds the seeded driver by its probe beside its parent (TOOL-dWellOiledMachine-28 S3).
FR="$TMP/real"; FR_DRV="${TR_T}${DRV_HERE##*/}"
HERE="$DRV_HERE" KIT_REL="$FR_DRV" seed "$FR" >/dev/null 2>&1
mkdir -p "$FR/$KIT_REL" && cp "$HERE/stop-guard.js" "$HERE/run-lease.js" "$HERE/driver.sh" "$FR/$KIT_REL/"
# TOOL-dWellOiledMachine-966: the block renders from the kit's messages.json through the hooks kit's
# render-message.js, which the seed copies neither of; both go where run-lease.js's resolveKitDir probes.
[ -d "$FR/$KIT_REL" ] && cp "$HERE/messages.json" "$FR/$KIT_REL/" && mkdir -p "$FR/$RM_KIT_DIR" && cp "${HERE%/"$KIT_REL"}/$RM_KIT_DIR/render-message.js" "$FR/$RM_KIT_DIR/"
mkdir -p "$FR/memory/builds/fxFix"
printf '# fxFix\n\n## Run facts\nwitness: abc\nphase: BUILDING\nbranch-ref: refs/heads/main\nsession: %s\npid: absent\n\n## Parked\n' "$SID" > "$FR/memory/builds/fxFix/RUN.md"
if [ -f "$FR/$KIT_REL/stop-guard.js" ] && [ -f "$FR/$FR_DRV/unattended.sh" ]; then
  REAL_VERDICT=$( cd "$FR" && bash "$FR_DRV/unattended.sh" --liveness fxFix 2>/dev/null | sed -n 's/^verdict: //p' )
  [ -n "$REAL_VERDICT" ] && print_ok "AC11 the real driver printed a verdict ($REAL_VERDICT)" || print_bad "AC11 the real driver printed no verdict line"
  OUT=$(printf '%s' "$(build_payload "$FR")" | node "$FR/$KIT_REL/stop-guard.js" 2>"$TMP/err"); RC=$?
  check_same "AC11 real-driver rc" "$RC" "0"
  check_hit "$(extract_reason "$OUT")" "block 1/6" "AC11 the real driver's open run blocks"
  derive_sidecar "$FR" >/dev/null; check_same "AC11 line verdict is the driver's own" "$(read_field "$_sidecar" verdict)" "$REAL_VERDICT"
  derive_sidecar "$FR" >/dev/null; check_same "AC11 line phase" "$(read_field "$_sidecar" phase)" "BUILDING"
  # ---- TOOL-dDerivedDocket-61 AC10: an OBSERVED in-place landing, read from a LINKED worktree other
  # ---- than the one that landed it, is TERMINAL to the real driver and its stop is allowed
  # ---- `terminal`; without the line in the COMMON dir's landed log the same stop is not. The line is
  # ---- planted where the in-place `--landed` in another worktree writes it; the driver suite grades
  # ---- that write. A per-worktree log would read nothing here, because W2's git dir is its own.
  sed -i 's/^phase: .*/phase: LANDING/' "$FR/memory/builds/fxFix/RUN.md"
  ( cd "$FR" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git commit -q -m close ) >/dev/null 2>&1
  FRC=$(git -C "$FR" rev-parse HEAD); FW2="$TMP/real-w2"
  git -C "$FR" worktree add -q --detach "$FW2" "$FRC" >/dev/null 2>&1
  FCD=$(cd "$FR" && cd "$(git rev-parse --git-common-dir)" && pwd); mkdir -p "$FCD/unattended"
  printf '2026-09-27T00:00:00Z landed %s on refs/heads/main at %s\n' "$FRC" "$FRC" > "$FCD/unattended/landed.fxFix.log"
  FW2S="$(cd "$FW2" && cd "$(git rev-parse --git-dir)" && pwd)/unattended/stop.fxFix.log"
  check_same "U61 the real driver reads the observed landing TERMINAL from W2" \
    "$( cd "$FW2" && bash "$FR/$FR_DRV/unattended.sh" --liveness fxFix 2>/dev/null | sed -n 's/^verdict: //p' )" "TERMINAL"
  OUT=$(printf '%s' "$(build_payload "$FW2")" | node "$FR/$KIT_REL/stop-guard.js" 2>"$TMP/err"); RC=$?
  check_same "U61 the observed landing's stop exits 0" "$RC" "0"
  check_same "U61 ...is allowed" "$OUT" ""
  check_same "U61 ...with reason terminal" "$(read_field "$FW2S" reason)" "terminal"
  rm -f "$FCD/unattended/landed.fxFix.log"
  printf '%s' "$(build_payload "$FW2")" | node "$FR/$KIT_REL/stop-guard.js" >/dev/null 2>&1
  check_miss "$(read_field "$FW2S" reason)" "terminal" "U61 with no line in the landed log the same stop is not terminal"
  git -C "$FR" worktree remove --force "$FW2" >/dev/null 2>&1
else
  print_bad "AC11 the seed did not place the hook and the driver under $FR/$KIT_REL"
fi

# ---- the payload-builder liveness guard, its own failing case: run_hook() refuses an empty payload,
# ---- observed once by handing it one. THE STAGED REFUSAL IS CAPTURED, NEVER PRINTED: its line has
# ---- the `FAIL ` shape by design, and `run-selftests.sh` reads every `^FAIL` line on stdout as a
# ---- failed arm whatever the exit, so printed it read as a real failure under `--attribute`
# ---- (INHERITED on both sides at dDerivedDocket's VERIFYING) and rode the pooled baseline as
# ---- `1 FAIL` on a green run. Graded on the counter AND the captured line, so a guard that counts
# ---- without saying why, or says so without counting, still reds here.
before=$fail; run_hook "" > "$TMP/guard.out"; staged=$((fail - before)); fail=$before
if [ "$staged" = 1 ] && grep -qxF 'FAIL the payload builder produced nothing' "$TMP/guard.out"; then
  print_ok "run_hook refuses an empty payload"
else
  print_bad "run_hook accepted an empty payload (counted $staged, said [$(cat "$TMP/guard.out")])"
fi

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. Derived from
# the thirteen arm blocks each run ALONE from the sourced prologue on node a, 2026-09-20 (the pass
# that wrote this file may not run the suite): 5 14 5 5 9 7 10 6 9 3 3 8 5 plus the run_hook
# guard's one, 90 executed, pinned at ~10% headroom. The main loop's first green at VERIFYING confirms the
# executed count against this floor. Lower it in a reviewed diff or not at all.
# RAISED 80 -> 104 by TOOL-aWokenSentinel-8: the `landing-unstamped` block run ALONE from the sourced
# prologue on node a, 2026-09-20, executed 24 (13 5 3 3), green against the tip and 10 RED against
# the hook at its base 6bb7ac75, where the stop was allowed with `finished-unstamped`.
# RAISED 104 -> 116 by TOOL-dDerivedDocket-61: the HELD arm's 7 assertions beside AC3 and the
# observed-landing arm's 5 inside the real-driver block, COUNTED off their own `check_*` lines, every
# one unconditional within its block; the pass that wrote them ran no suite, and each was observed
# by hand over a replica of this prologue.
# RAISED 116 -> 121 by TOOL-dDerivedDocket-62: the ELSEWHERE arm's 5 assertions beside the HELD arm,
# COUNTED off its own `check_*` lines, every one unconditional; the pass that wrote it ran no suite,
# and it was run alone over a replica of this prologue against the hook and a copy without the row.
# RAISED 121 -> 163 by TOOL-aLightenedLoop-5: the liveness cache's 42 assertions (4 10 3 10 9 2 4),
# COUNTED off their own `check_*` and `print_*` lines, every one unconditional; the pass that wrote
# them ran no suite, and the main loop observes the count at the close.
# RAISED 163 -> 164 by TOOL-aLightenedLoop-6: the near-expiry arm's 2 assertions replaced by the
# margin's two arms, 3 (2 1), COUNTED off their own lines; the main loop observes it at the close.
# RAISED 164 -> 169 by TOOL-dWellOiledMachine-28: the AC4 arm's 5 assertions, COUNTED off its own `check_*` lines
# (DERIVED), every one unconditional. The pass that wrote them ran no suite; the main loop's first reading re-derives it.
# RAISED 169 -> 178 by TOOL-aProppedDoor-8: the between-two-commits arm's 9 assertions (6 1 2), COUNTED off its own
# `check_*` lines (DERIVED), every one unconditional. The pass that wrote them ran no suite; the main loop observes it.
FLOOR_ASSERTIONS=178
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
# THE TRAILER IS UNCONDITIONAL. `run-selftests.sh --pooled` reads a completed run by its trailer
# (SWEEP_TRAILER_RX); a red-but-complete run that prints only a green-gated `PASS (` is UNTRAILED
# there, writes no calibrate reading, and refuses every later pooled run (aBatchedArm closing D4,
# applied at the merge that brought this suite in).
echo "  ($n assertions executed)"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
