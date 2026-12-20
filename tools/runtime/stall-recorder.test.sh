#!/usr/bin/env bash
# Runnable check for stall-recorder.js — the `StopFailure` hook that writes one `class=stall` journal
# line per API-error stall of a bound session through the runtime kit's `journal.py write`
# (TOOL-dWellOiledMachine-34 S7), and cannot block. Every line is read back through `journal.py read`.
# Run: bash <prefix>/runtime/stall-recorder.test.sh   (exit 0 = all pass)
#
# WITHHELD FROM THE BAR AND FROM ADOPTERS, like every suite in this kit (kit.toml `project-owned`):
# its subject is the hook's key and its line shape, which move only when this file's siblings move.
# `run-unattended-gates.sh` enumerates it through its budget row; the main loop runs it at
# VERIFYING. A build pass never runs it — the pass observes each arm by feeding the copied hook
# the arm's payload directly instead (spec TOOL-aWokenSentinel-4 §6).
#
# WHAT THIS FILE DOES NOT CHECK, stated up front because a structural check reads as a semantic
# one to everybody who did not write it: it does not prove the hook is WIRED (the adopter's
# --check arm and check-hook-destinations.sh own that), it does not prove the harness hands the
# hook an `error` field — that field is UNVERIFIED on this fleet (spec §3), and every arm here
# FEEDS the payload it asserts on — and it does not prove `--liveness` is right beyond the one
# `last-stall:` line the real-driver arm reads back.
#
# EVERY ARM DRIVES ITS OWN TREE. The hook keys on a `.git`, a conf and a run-state record, so every
# fixture is a scratch `git init` tree carrying exactly those and never the real tree: an arm that
# inherited the real repository would bind or not depending on which session ran it. The hook is
# COPIED to a scratch kit dir beside its module, with the runtime kit's `journal.py` copied to the
# sibling dir the hook looks in; no driver stub, because this hook never spawns one.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "stall-recorder.test: not inside a git repository"; exit 2; }
# STALL_RECORDER_TEST_TMP is the pass's seam: a unit pass runs one arm at a time from a sourced
# copy of this prologue and must put its scratch under the session scratchpad, not /tmp.
# STALL_RECORDER_TEST_GITTMP is the real-driver arm's: its `git init` fixture wants a SHORT path on
# Windows, where the scratchpad's is long enough to break git.
TMP="${STALL_RECORDER_TEST_TMP:-$(mktemp -d)}"; trap 'rm -rf "$TMP"' EXIT
GITTMP="${STALL_RECORDER_TEST_GITTMP:-$TMP}"; mkdir -p "$GITTMP"
pass=0; fail=0
print_ok()   { echo "ok   $1"; pass=$((pass+1)); }
print_bad()  { echo "FAIL $1"; fail=$((fail+1)); }
check_same() { if [ "$2" = "$3" ]; then print_ok "$1"; else print_bad "$1: expected [$3], got [$2]"; fi; }
check_hit()  { if grep -qF -- "$2" <<<"$1"; then print_ok "$3"; else print_bad "$3: missing [$2]"; fi; }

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
TESTPY=$(resolve_python) || { echo "stall-recorder.test: no usable python"; exit 2; }
# The payload's `cwd` must be a path node resolves on this host: MSYS spells a scratch dir /tmp/x
# where node wants C:/..., and a cwd node cannot walk keys nothing, which passes every silent arm
# for the wrong reason.
resolve_native() { cygpath -m "$1" 2>/dev/null || printf '%s' "$1"; }

# THE KIT COPY: the hook and its module, and the runtime kit's journal writer in the sibling dir the
# hook resolves through stall-recorder.js's JOURNAL. The runtime kit is found
# through the resolver, never spelled; the copy's dir name is the one the hook joins.
RT_SRC=$(resolve_kit_dir "$TESTPY" runtime journal.py "$HERE") || { echo "stall-recorder.test: no runtime kit beside this one"; exit 2; }
RT_SRC="$(unset GIT_DIR GIT_WORK_TREE; cd "$HERE" && git rev-parse --show-toplevel)/$RT_SRC/journal.py"
KIT="$TMP/kit/${HERE##*/}"; mkdir -p "$KIT" "$TMP/kit/runtime"
cp "$HERE/stall-recorder.js" "$HERE/run-lease.js" "$KIT/" 2>/dev/null
RT_COPY="$TMP/kit/runtime"
# TOOL-dWellOiledMachine-90 S40: the journal is written through `bash pyrun.sh journal.py`, the bash resolved by
# `dispatch.js`, both of the hook's runtime dir, so both join the copy or no stall line is ever written.
cp "$RT_SRC" "${RT_SRC%/*}/dispatch.js" "${RT_SRC%/*}/pyrun.sh" "$RT_COPY/" 2>/dev/null
HOOK="$KIT/stall-recorder.js"
SID="11111111-2222-3333-4444-555555555555"

# build_fixture <phase> <session-fact> -> a scratch `git init` tree: a conf, one record whose
# `## Run facts` region carries the phase and the session fact.
build_fixture() {
  local d; d=$(mktemp -d "$GITTMP/fxFix.XXXXXX")
  git init -q "$d" || { print_bad "git init failed under $d"; return 1; }
  mkdir -p "$d/memory/builds/fxFix"
  printf 'MEMORY_ROOT=memory\n' > "$d/.unattended.conf"
  printf '# fxFix\n\n## Run facts\nwitness: abc\nphase: %s\nsession: %s\n\n## Parked\n' "$1" "$2" > "$d/memory/builds/fxFix/RUN.md"
  printf '%s' "$d"
}
# build_payload <fixture> [extra-json-object] — BUILT by python, never hand-spliced; the extra
# object is merged over the base so an arm adds `error` in whatever shape it wants, or none.
build_payload() {
  "$TESTPY" -c 'import json,sys
p={"session_id":sys.argv[2],"hook_event_name":"StopFailure","cwd":sys.argv[1]}
p.update(json.loads(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3] else {})
print(json.dumps(p))' "$(resolve_native "$1")" "$SID" "${2:-}"
}
# run_hook <payload> — runs the copied hook; OUT, ERR and RC are what it did. THE LIVENESS GUARD:
# the hook exits 0 silently on unparseable stdin by design, so a builder that produced nothing
# makes every silent arm pass for the wrong reason; an empty payload is a failed assertion.
run_hook() {
  case "$1" in *'"session_id"'*) ;; *) print_bad "the payload builder produced nothing"; OUT=""; ERR=""; RC=99; return;; esac
  OUT=$(printf '%s' "$1" | node "$HOOK" 2>"$TMP/err"); RC=$?; ERR=$(cat "$TMP/err")
}
derive_sidecar() { printf '%s/.git/unattended/stall.fxFix.log' "$1"; }   # the retired home, never written
# read_stall_lines <tree> — the tree's `class=stall` journal lines, through the copied `journal.py read`.
read_stall_lines() { (cd "$1" && "$TESTPY" "$TMP/kit/runtime/${RT_SRC##*/}" read --producer runtime --class stall 2>/dev/null) | tr -d '\r'; }
measure_lines() { read_stall_lines "$1" | grep -c ''; }
# read_field <tree> <key> — that key's value on the tree's LAST stall line.
read_field() { read_stall_lines "$1" | tail -n 1 | awk -F'\t' -v k="$2=" '{ for (i = 1; i <= NF; i++) if (index($i, k) == 1) print substr($i, length(k) + 1) }'; }
# ---- arms ----------------------------------------------------------------------------------------

# ---- AC1: an unbound session — no record names it — exits 0 silently and writes nothing. The
# ---- record is at BUILDING with `session: absent`, the literal that must never bind.
F=$(build_fixture BUILDING absent)
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
check_same "AC1 unbound rc" "$RC" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
check_same "AC1 unbound stdout empty" "$OUT" ""
check_same "AC1 unbound writes no stall line" "$(measure_lines "$F")" "0"
run_hook "$(build_payload "$F" '{"session_id":"absent","error":"rate_limit"}')"
check_same "AC1 the literal absent never binds" "$OUT" ""
check_same "AC1 the literal absent writes no stall line" "$(measure_lines "$F")" "0"

# ---- AC2: a bound session with `error` rate_limit — rc 0, empty stdout, ONE `class=stall` journal
# ---- line keyed by the session, the slug and the class (TOOL-dWellOiledMachine-34 AC3), and no
# ---- sidecar. RED against the sidecar writer: no journal line, and the sidecar written.
F=$(build_fixture BUILDING "$SID")
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
check_same "AC2 bound rc" "$RC" "0"
check_same "AC2 bound stdout empty" "$OUT" ""
check_same "AC2 one stall line" "$(measure_lines "$F")" "1"
check_same "AC2 the line is the runtime producer's" "$(read_field "$F" p)" "runtime"
check_same "AC2 keyed by the session" "$(read_field "$F" session)" "$SID"
check_same "AC2 keyed by the slug" "$(read_field "$F" slug)" "fxFix"
check_same "AC2 the class is the error" "$(read_field "$F" error)" "rate_limit"
[ ! -e "$(derive_sidecar "$F")" ] && print_ok "AC2 no stall.<slug>.log is written" || print_bad "AC2 the retired sidecar was written"

# ---- AC3: no `error` key, `error` as an object, `error` as an empty string — `unknown` each time.
F=$(build_fixture BUILDING "$SID")
run_hook "$(build_payload "$F")"
check_same "AC3 no error key rc" "$RC" "0"
check_same "AC3 no error key reads unknown" "$(read_field "$F" error)" "unknown"
run_hook "$(build_payload "$F" '{"error":{"type":"rate_limit","retry":3}}')"
check_same "AC3 an object reads unknown" "$(read_field "$F" error)" "unknown"
run_hook "$(build_payload "$F" '{"error":""}')"
check_same "AC3 an empty string reads unknown" "$(read_field "$F" error)" "unknown"
check_same "AC3 three lines" "$(measure_lines "$F")" "3"

# ---- AC4: whitespace in the class is folded to `-`, so the value stays one token.
F=$(build_fixture BUILDING "$SID")
run_hook "$(build_payload "$F" '{"error":"server error 500"}')"
check_same "AC4 whitespace folded" "$(read_field "$F" error)" "server-error-500"

# ---- AC5: stdin that is not JSON — rc 0, empty stdout, nothing written; and no session_id.
F=$(build_fixture BUILDING "$SID")
OUT=$(printf 'not json' | node "$HOOK" 2>/dev/null); RC=$?
check_same "AC5 unparseable stdin rc" "$RC" "0"
check_same "AC5 unparseable stdin stdout empty" "$OUT" ""
check_same "AC5 unparseable stdin writes nothing" "$(measure_lines "$F")" "0"
OUT=$(printf '{"hook_event_name":"StopFailure","error":"rate_limit","cwd":"%s"}' "$(resolve_native "$F")" | node "$HOOK" 2>/dev/null); RC=$?
check_same "AC5 no session_id rc" "$RC" "0"
check_same "AC5 no session_id writes nothing" "$(measure_lines "$F")" "0"

# ---- AC6: two payloads append in order with the first unchanged; a linked worktree's stall lands in
# ---- the journal under the COMMON dir, the runlog's one home, read the same from either checkout.
F=$(build_fixture BUILDING "$SID")
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
FIRST=$(read_stall_lines "$F" | head -n 1)
run_hook "$(build_payload "$F" '{"error":"overloaded"}')"
check_same "AC6 two lines" "$(measure_lines "$F")" "2"
check_same "AC6 the first line is unchanged" "$(read_stall_lines "$F" | head -n 1)" "$FIRST"
check_same "AC6 the second line is the second class" "$(read_field "$F" error)" "overloaded"
F=$(build_fixture BUILDING "$SID"); W="$F-wt"
( cd "$F" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -c user.name=t -c user.email=t@t.test -c commit.gpgsign=false commit -q -m fx \
    && git worktree add -q -b wt "$W" ) >/dev/null 2>&1 || print_bad "AC6 no linked worktree could be added under $F"
run_hook "$(build_payload "$W" '{"error":"rate_limit"}')"
check_same "AC6 worktree rc" "$RC" "0"
check_same "AC6 the worktree's line is read from the main checkout" "$(measure_lines "$F")" "1"
check_same "AC6 ...and from the worktree, one journal" "$(measure_lines "$W")" "1"
check_same "AC6 no stall.fxFix.log anywhere under either checkout" "$(find "$F" "$W" -name 'stall.fxFix.log' | grep -c '')" "0"

# ---- §5: an UNWRITABLE journal — a file where `runlog/` goes. One stderr sentence, rc 0, nothing on
# ---- stdout, and the file untouched.
F=$(build_fixture BUILDING "$SID")
printf 'a file where the directory goes\n' > "$F/.git/runlog"
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
check_same "unwritable rc" "$RC" "0"
check_same "unwritable stdout empty" "$OUT" ""
check_hit "$ERR" "journal-unwritten" "unwritable says so on stderr"
check_same "unwritable wrote nothing" "$(cat "$F/.git/runlog")" "a file where the directory goes"

# ---- TOOL-dWellOiledMachine-90 S40 (AC9): the hook's lazy sibling `dispatch.js`, required inside writeStallLine,
# ---- moved aside in the scratch copy: rc 0, the stall unrecorded, and the hook says so on stderr. RED against a
# ---- copy that never held `dispatch.js`: its control, the same payload with the file in place, writes no line.
F=$(build_fixture BUILDING "$SID")
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
check_same "DW90 AC9 with dispatch.js in place the stall is written" "$(measure_lines "$F")|$ERR" "1|"
F=$(build_fixture BUILDING "$SID")
mv "$RT_COPY/dispatch.js" "$RT_COPY/dispatch.js.off"
run_hook "$(build_payload "$F" '{"error":"rate_limit"}')"
mv "$RT_COPY/dispatch.js.off" "$RT_COPY/dispatch.js"
check_same "DW90 AC9 with dispatch.js moved aside rc" "$RC" "0"
check_hit "$ERR" "stall-recorder: journal-unwritten" "DW90 AC9 with dispatch.js moved aside the hook says journal-unwritten"
check_same "DW90 AC9 ...and writes no stall line" "$(measure_lines "$F")" "0"

# ---- TOOL-dWellOiledMachine-81 AC1-AC3: the reset is read from the transcript `transcript_path` names,
# ---- the runtime kit's measured limit fixture (its reset is epoch 1789000000, 2026-09-10T00:26:40Z, its
# ---- record dated 100 seconds before), and never from a payload field; the line names the payload's
# ---- top-level keys inside the key grammar. RED against a recorder taking the reset from the payload's
# ---- `quotaLimits`: the fixture reads `none` and the planted field an instant. The planted field is the
# ---- fixture record's own `quotaLimits`, copied, never spelled here. 81 AC1 and AC2 call the kit copy's
# ---- reader through `require` under a clock 20 seconds after the record (TOOL-dWellOiledMachine-91 S4),
# ---- since on the real clock the fixture's reset is past and the recorder refuses it.
LIMIT_TX="$(resolve_native "${RT_SRC%/*}/fixtures/stall/limit-transcript.jsonl")"
LIMIT_SID=$("$TESTPY" -c 'import json,sys; print(json.loads(open(sys.argv[1],encoding="utf-8").read().splitlines()[-1])["sessionId"])' "$LIMIT_TX" | tr -d '\r')
AT_FRESH="2026-09-10T00:25:20Z"
# build_limit_payload <session> <transcript> -> the reader's payload, BUILT by python like build_payload's.
build_limit_payload() { "$TESTPY" -c 'import json,sys; print(json.dumps({"session_id":sys.argv[1],"transcript_path":sys.argv[2]}))' "$1" "$2"; }
# read_limit_record <payload> <clock> [function] — the kit copy's `readLimitRecord` (or the function named) through
# `require`, under the clock passed and never the host's: its object as JSON, or a string as printed.
read_limit_record() {
  node -e 'const [, mod, p, at, fn] = process.argv; const r = require(mod)[fn || "readLimitRecord"](JSON.parse(p), Date.parse(at)); console.log(typeof r === "string" ? r : JSON.stringify(r))' \
    "$(resolve_native "$HOOK")" "$1" "$2" "${3:-}" 2>&1 | tr -d '\r'
}
P_FIX=$(build_limit_payload "$LIMIT_SID" "$LIMIT_TX")
check_same "81 AC1 the fixture transcript's reset" "$(read_limit_record "$P_FIX" "$AT_FRESH" extractResetUtc)" "2026-09-10T00:26:40Z"
Q81=$("$TESTPY" -c 'import json,sys; r=json.loads(open(sys.argv[1],encoding="utf-8").read().splitlines()[-1]); print(json.dumps({"session_id":r["sessionId"],"error":"rate_limit","quotaLimits":r["quotaLimits"]}))' "$LIMIT_TX")
check_same "81 AC2 a payload field with no transcript reads none" "$(read_limit_record "$Q81" "$AT_FRESH" extractResetUtc)" "none"
printf '{"type":"user","message":{"role":"user","content":"fixture"}}\n' > "$TMP/no-limit.jsonl"
check_same "81 AC2 a transcript with no API-error line reads none" \
  "$(read_limit_record "$(build_limit_payload "$LIMIT_SID" "$(resolve_native "$TMP/no-limit.jsonl")")" "$AT_FRESH" extractResetUtc)" "none"

# ---- TOOL-dWellOiledMachine-91 AC1-AC5: the record is taken only when it is this session's, its reset still
# ---- ahead and its timestamp within RESET_RECORD_MAX_AGE_SECONDS of the clock; `limitRecord` says where it sat
# ---- or that it was refused. RED against 81 S1's reader, which takes the last rejected record with no session,
# ---- age or reset test and returns no object.
check_same "91 AC1 a fresh record of this session" "$(read_limit_record "$P_FIX" "$AT_FRESH")" '{"reset":"2026-09-10T00:26:40Z","limitRecord":"last"}'
check_same "91 AC2 a reset already past is refused" "$(read_limit_record "$P_FIX" "2026-09-10T00:26:41Z")" '{"reset":"none","limitRecord":"stale"}'
sed 's/1789000000/1789003600/' "$LIMIT_TX" > "$TMP/limit-later-reset.jsonl"
check_same "91 AC3 a record 301 seconds old is refused, its reset ahead" \
  "$(read_limit_record "$(build_limit_payload "$LIMIT_SID" "$(resolve_native "$TMP/limit-later-reset.jsonl")")" "2026-09-10T00:30:01Z")" '{"reset":"none","limitRecord":"stale"}'
check_same "91 AC4 another session's record is refused" \
  "$(read_limit_record "$(build_limit_payload other-session "$LIMIT_TX")" "$AT_FRESH")" '{"reset":"none","limitRecord":"stale"}'
{ cat "$LIMIT_TX"; printf '{"type":"user","sessionId":"%s","message":{"role":"user","content":"after"}}\n' "$LIMIT_SID"; } > "$TMP/limit-then-user.jsonl"
P_LATER=$(build_limit_payload "$LIMIT_SID" "$(resolve_native "$TMP/limit-then-user.jsonl")")
check_same "91 AC5 a record with a line after it is earlier" "$(read_limit_record "$P_LATER" "$AT_FRESH")" '{"reset":"2026-09-10T00:26:40Z","limitRecord":"earlier"}'
check_same "91 AC5 extractResetUtc agrees with readLimitRecord" "$(read_limit_record "$P_LATER" "$AT_FRESH" extractResetUtc)" "2026-09-10T00:26:40Z"

# ---- TOOL-dWellOiledMachine-91 AC6: the hook on the fixture, on the real clock, where its reset is past: the
# ---- line carries `reset=none` and `limit_record=stale`. RED against 81's recorder: a past reset, no key.
# ---- CLAUDE_PROJECT_DIR is emptied, which the hook reads as unset, so the payload's `cwd` keys the run.
F=$(build_fixture BUILDING "$SID")
CLAUDE_PROJECT_DIR= run_hook "$(build_payload "$F" "{\"error\":\"rate_limit\",\"transcript_path\":\"$LIMIT_TX\"}")"
check_same "91 AC6 the hook's line refuses a past reset" "$(read_field "$F" reset)" "none"
check_same "91 AC6 the hook's line says the record was stale" "$(read_field "$F" limit_record)" "stale"
# ---- TOOL-dWellOiledMachine-94 AC22: the payload carries `cwd` and `hook_event_name`, as the harness sends them, and
# ---- binds the run by its `cwd` whatever CLAUDE_PROJECT_DIR says: unset, then an unrelated directory.
P81=$(build_payload "$F" "{\"error\":\"rate_limit\",\"transcript_path\":\"$LIMIT_TX\",\"bad-key\":1}")
mkdir -p "$TMP/unrelated"
CLAUDE_PROJECT_DIR= run_hook "$P81"
check_same "81 AC3 payload_keys names the grammar's keys only, CLAUDE_PROJECT_DIR unset" "$(read_field "$F" payload_keys)" "cwd,error,hook_event_name,session_id,transcript_path"
CLAUDE_PROJECT_DIR="$(resolve_native "$TMP/unrelated")" run_hook "$P81"
check_same "81 AC3 payload_keys names the grammar's keys only, CLAUDE_PROJECT_DIR an unrelated directory" "$(read_field "$F" payload_keys)" "cwd,error,hook_event_name,session_id,transcript_path"
check_same "81 AC3 three lines" "$(measure_lines "$F")" "3"

# ---- S4 / AC13: the fragment registers StopFailure under `*`, and the suite is withheld.
check_same "S4 fragment event StopFailure" "$(grep -c '"event": "StopFailure"' "$HERE/stall-recorder.fragment.json")" "1"
check_same "S4 fragment matcher *" "$(grep -c '"matcher": "\*"' "$HERE/stall-recorder.fragment.json")" "1"
check_same "AC13 the suite is withheld by the descriptor" "$(grep -c 'stall-recorder.test.sh' "$HERE/kit.toml")" "1"

# ---- AC10: ONE arm against the REAL driver, on a `git init` fixture seeded by the adopter suite's
# ---- own seed() — extracted as one function, never the suite — which commits once so HEAD is
# ---- born and the driver's clock probe is live; the runtime kit's journal.py is copied to the sibling
# ---- dir both the hook and the driver resolve. Before the payload `last-stall: none`; after it, the
# ---- `last-stall:` line equals the journal's last stall line with its TABs as spaces, both read from
# ---- the fixture (TOOL-dWellOiledMachine-34 AC3). RED against a driver still reading the sidecar.
TR_T=${KIT_REL%/*}; [ "$TR_T" = "$KIT_REL" ] && TR_T=""; [ -z "$TR_T" ] || TR_T="$TR_T/"
# SINCE TOOL-dWellOiledMachine-28 S1 the hook is this kit's and the driver the unattended kit's, found through
# `driver.sh --dir` beside this file: the seed copies the driver kit from its own HERE into its own KIT_REL, so it
# runs with both pointed at the driver kit, and the hook and its module then go to this kit's path.
DRV_HERE=$(bash "$HERE/driver.sh" --dir </dev/null) && DRV_HERE=$(cd "$DRV_HERE" && pwd) || DRV_HERE="$HERE"
eval "$(sed -n '/^seed() {/,/^}/p' "$DRV_HERE/adopt-unattended.test.sh")"
FR="$GITTMP/real"; rm -rf "$FR"; mkdir -p "$GITTMP"; FR_DRV="${TR_T}${DRV_HERE##*/}"
HERE="$DRV_HERE" KIT_REL="$FR_DRV" seed "$FR" >/dev/null 2>&1
mkdir -p "$FR/$KIT_REL" && cp "$HERE/stall-recorder.js" "$HERE/run-lease.js" "$FR/$KIT_REL/"
mkdir -p "$FR/${TR_T}runtime" && cp "$RT_SRC" "${RT_SRC%/*}/dispatch.js" "${RT_SRC%/*}/pyrun.sh" "$FR/${TR_T}runtime/"
# The driver's `--liveness` checks the slug against the memory-tree kit's slug grammar, which the seed's
# stub checklist dir does not carry, so the kit is copied over it whole, found through the resolver.
MT_SRC=$(resolve_kit_dir "$TESTPY" memory-tree id_grammar.py "$HERE") \
  && cp -r "$(unset GIT_DIR GIT_WORK_TREE; cd "$HERE" && git rev-parse --show-toplevel)/$MT_SRC/." "$FR/${TR_T}${MT_SRC##*/}/"
mkdir -p "$FR/memory/builds/fxFix"
printf '# fxFix\n\n## Run facts\nwitness: abc\nphase: BUILDING\nbranch-ref: refs/heads/main\nsession: %s\npid: absent\n\n## Parked\n' "$SID" > "$FR/memory/builds/fxFix/RUN.md"
if [ -f "$FR/$KIT_REL/stall-recorder.js" ] && [ -f "$FR/$FR_DRV/unattended.sh" ]; then
  BEFORE=$( cd "$FR" && bash "$FR_DRV/unattended.sh" --liveness fxFix 2>/dev/null | sed -n 's/^last-stall: //p' )
  check_same "AC10 before the payload last-stall is none" "$BEFORE" "none"
  OUT=$(printf '%s' "$(build_payload "$FR" '{"error":"rate_limit"}')" | node "$FR/$KIT_REL/stall-recorder.js" 2>"$TMP/err"); RC=$?
  check_same "AC10 real-driver rc" "$RC" "0"
  check_same "AC10 real-driver stdout empty" "$OUT" ""
  LAST=$(read_stall_lines "$FR" | tail -n 1 | tr '\t' ' ')
  AFTER=$( cd "$FR" && bash "$FR_DRV/unattended.sh" --liveness fxFix 2>/dev/null | sed -n 's/^last-stall: //p' | tr -d '\r' )
  [ -n "$LAST" ] && print_ok "AC10 the journal holds a stall line" || print_bad "AC10 the journal holds no stall line"
  check_same "AC10 last-stall equals the journal's last stall line" "$AFTER" "$LAST"
  check_same "AC10 the line is keyed by the slug and carries the class" "$(printf '%s' "$AFTER" | grep -c ' slug=fxFix error=rate_limit')" "1"
  [ ! -e "$(derive_sidecar "$FR")" ] && print_ok "AC10 no sidecar was written" || print_bad "AC10 the retired sidecar was written"
else
  print_bad "AC10 the seed did not place the hook and the driver under $FR/$KIT_REL"
fi
[ "$GITTMP" = "$TMP" ] || rm -rf "$FR"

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
# the nine arm blocks each run ALONE from the sourced prologue on node a, 2026-09-20 (the pass that
# wrote this file may not run the suite): 5 7 6 2 5 6 4 3 6 plus the run_hook guard's one, 45
# executed, pinned at ~10% headroom. The main loop's first green at VERIFYING confirms the executed
# count against this floor. Lower it in a reviewed diff or not at all.
FLOOR_ASSERTIONS=40
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
# THE TRAILER IS UNCONDITIONAL. `run-selftests.sh --pooled` reads a completed run by its trailer
# (SWEEP_TRAILER_RX); a red-but-complete run that prints only a green-gated `PASS (` is UNTRAILED
# there, writes no calibrate reading, and refuses every later pooled run (aBatchedArm closing D4,
# applied at the merge that brought this suite in).
echo "  ($n assertions executed)"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
