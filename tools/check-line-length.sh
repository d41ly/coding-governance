#!/usr/bin/env bash
# check-line-length.sh — a declared maximum line length for agent-instruction prose.
#
#   bash <prefix>/check-line-length.sh                    # every declared subject
#   bash <prefix>/check-line-length.sh <file>             # one subject
#   LINE_MAX=200 bash <prefix>/check-line-length.sh <file>
#
# WHY. A rule that runs past a screen is a rule nobody re-reads and a diff nobody can review. The
# default is 450 characters, which is generous: it catches the paragraph-as-a-line class without
# forcing prose into a shape.
#
# RESOLUTION, in order: a positional $2, then the DECLARATION, then the environment, then the hard
# default. The declaration outranks the environment deliberately — a declared per-subject pin is
# policy, and an environment variable is a local override for a subject nobody declared. Without
# that ordering one exported variable silently lifts every declared subject at once. This is the
# same ordering `<prefix>/check-template-size.sh` records at length, and for the same reason.
#
# CHARACTERS, NOT BYTES. These files carry non-ASCII glyphs, so a byte count would grade a line with
# six em dashes as eighteen characters longer than it reads. Measured over this corpus the two differ
# by roughly one per cent, which is enough to move an offender count. `awk` in the C locale counts
# BYTES, so the measurement tool is chosen rather than assumed.
#
# WHAT IS EXEMPT, said here so a green run is not misread. A FENCED code block holds a command whose
# length its author does not choose, and wrapping one changes what it means. Markdown TABLES are NOT
# exempt: a table row is prose in a grid and can be split. Nothing protects a long line inside a
# fence, and if a definition list ever grows one this gate will not see it.
#
# THE FENCE PARSER IS THIS FILE'S SIXTH COPY IN THIS TREE, and that is deliberate rather than
# careless. The hygiene gate's is a private shell function nothing exports; that script already
# carries four more inline copies; and this gate sits outside the memory-tree kit, so sourcing it
# would be the cross-kit edge this repo forbids. The precedent that keeps such copies honest is one
# shared case table with agreement proven across implementations.
#
# NOT ADOPTED IS EXIT 0, and only when the declaration is ABSENT and no subject was named. This gate
# is opt-in — the declaration is deliberately withheld from the kit payload, because gov's rows name
# gov's paths and a row naming an absent path is a stale red — so an adopter installs it with no
# declaration at all, and an install-day exit 2 is the very failure that withholding was meant to
# prevent. It is the `<prefix>/lexicon/lexicon.py` posture and it is announced rather than silent. The
# vacuity it would otherwise open is closed elsewhere: gov's own declaration is a govkit `[[exempt]]`
# row, and selfcheck reds on an exemption whose path is gone, so deleting it here cannot go quiet.
# A declaration that EXISTS and selects nothing is still exit 2 — that is an authoring error, not an
# unadopted gate, and it is the anti-vacuity arm.
#
# THE SWITCH (TOOL-dGroundRules-9). An over-length line WARNS or REFUSES as the policy kit's
# `budgets.enforce` and `budgets.pinned` say for the cap `line-length`, a FAMILY: its values stay the
# rows above, and the policy reader is asked only the mode, ONCE, at the first breach. Under `warn` a
# breach prints a `BUDGET WARN` line and passes; under `refuse`, or with the cap pinned, it is check 3,
# naming the rule. With no policy kit beside this gate, or a reader that refuses, every breach refuses
# as it did before, and the gate says so once. Checks 1, 2, 4, 5 and 6 are correctness: never switched.
#
# Exit 0 = every subject within its limit, a warned breach, or not adopted · 1 = an offender or a stale row · 2 = could not run.
KIT_CHECK_LINE_LENGTH_VERSION=1.0   # gov:kit check-line-length@1.0 — the deployer's read
set -u
_self_dir=$(cd "$(dirname "$0")" 2>/dev/null && pwd) || _self_dir=""
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "check-line-length: not a git tree"; exit 2; }
cd "$ROOT" || exit 2

# The declaration defaults to the sidecar BESIDE this gate, derived (TOOL-aRepatriatedFork-2 S7).
_self_pre=$(unset GIT_DIR GIT_WORK_TREE; git -C "$_self_dir" rev-parse --show-prefix 2>/dev/null) || _self_pre=""
DECL=${DECL:-${_self_pre}line-length-limits.txt}
HARD_DEFAULT=450
status=0
fail() { printf 'LINE-LENGTH check %s FAILED — %s\n' "$1" "$2"; status=1; }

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
PY_BIN=$(resolve_python "${LINELEN_PY:-}") || exit 2

# The sibling-kit resolver (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test's parity
# table. `resolve_kit_dir <python> <home> <anchor> <here>` prints the kit directory ABSOLUTE, or the
# resolver's named refusal on stderr and exits 1.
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
print(d.as_posix())' "$2" "$3" "$4"
}

# The switch for `line-length`, read ONCE and only at the first breach: the mode and the rule that set
# it, from `budgets.py resolve --explain`. Unanswered, by an absent kit or a refusal, it is `refuse`,
# as before this unit, and the reason prints once.
LL_MODE="" LL_RULE=""
read_line_mode() {
  [ -n "$LL_MODE" ] && return 0
  local _pk="" _out=""
  if _pk=$(resolve_kit_dir "$PY_BIN" policy budgets.py "$_self_dir" 2>&1) \
      && _out=$("$PY_BIN" "$_pk/budgets.py" resolve --explain line-length 2>&1); then
    LL_MODE=$(printf '%s\n' "$_out" | awk -F'\t' '$1 == "line-length" { print $3 }')
    LL_RULE=$(printf '%s\n' "$_out" | awk -F' · ' '$1 == "budgets: line-length" { print $2 }')
  fi
  if [ -z "$LL_MODE" ]; then
    LL_MODE=refuse
    LL_RULE="no policy kit answered, so a breach refuses as before"
    _out=${_out:-$_pk}
    printf 'check-line-length: %s — %s\n' "$LL_RULE" "${_out%%$'\n'*}"
  fi
}

# The offender scanner. One python invocation, because the fence machine has to be a real parser and
# `awk` in the C locale counts BYTES rather than characters.
SCAN=$(mktemp); trap 'rm -f "$SCAN"' EXIT
#
# IT EXITS 3 WHEN IT GRADED NOTHING. An empty result is two different answers — "no line is over the
# limit" and "no line was looked at" — and the shell can only tell them apart if the scanner says so.
# A subject that is empty, or that is one long fenced block, measures zero lines and the gate used to
# print `line-length OK` over it. That is the certify-without-measuring class, so a zero-line
# population is a DEAD PROBE and says so.
cat > "$SCAN" <<'PYSCAN'
import sys
path, limit = sys.argv[1], int(sys.argv[2])
fence = None
graded = 0
for n, raw in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
    line = raw.rstrip()
    stripped = line.lstrip()
    if fence is None:
        if stripped.startswith('```') or stripped.startswith('~~~'):
            fence = stripped[:3]
            continue
    else:
        if stripped.startswith(fence):
            fence = None
        continue
    graded += 1
    if len(line) > limit:
        print(f'{n}:{len(line)}')
sys.exit(3 if graded == 0 else 0)
PYSCAN

count_over() { "$PY_BIN" "$SCAN" "$1" "$2"; }

subjects=""
if [ "$#" -gt 0 ]; then
  subjects=$1
  POSITIONAL_LIMIT=${2:-}
else
  if [ ! -f "$DECL" ]; then
    echo "check-line-length: NOT ADOPTED — no declaration at $DECL and no subject given, so this"
    echo "check-line-length: tree has named nothing to grade. Write one TAB-separated <path> <chars>"
    echo "check-line-length: row in that file to adopt the gate, and this leg starts measuring."
    echo "check-line-length: A subject with no row of its own is graded at the $HARD_DEFAULT default."
    exit 0
  fi
  subjects=$(grep -vE '^[[:space:]]*(#|$)' "$DECL" | awk -F'\t' '{print $1}')
  POSITIONAL_LIMIT=
fi

[ -n "$subjects" ] || { echo "check-line-length: the declaration selects no subject, so this gate would grade nothing"; exit 2; }

for f in $subjects; do
  declared=""
  if [ -f "$DECL" ]; then
    declared=$(awk -F'\t' -v k="$f" '$1 == k { print $2 }' "$DECL" | tr -d '[:space:]')
  fi
  if [ -n "$declared" ] && ! printf '%s' "$declared" | grep -qE '^[0-9]+$'; then
    fail 1 "the declared line limit for this subject is not a number, so the comparison below would be against text: '$declared' for $f in $DECL"
    continue
  fi
  if [ ! -f "$f" ]; then
    # A row naming an absent path is STALE, and a stale row silently narrows the population it was
    # written to cover — the same class as a waiver whose subject is gone.
    fail 2 "the declaration names a subject that does not exist, so its row excuses nothing and is stale: $f in $DECL"
    continue
  fi
  limit=${POSITIONAL_LIMIT:-${declared:-${LINE_MAX:-$HARD_DEFAULT}}}
  src="the declaration"
  [ -n "$POSITIONAL_LIMIT" ] && src="a positional"
  if [ -z "$POSITIONAL_LIMIT" ] && [ -z "$declared" ]; then
    src="the environment"; [ -z "${LINE_MAX:-}" ] && src="the default"
  fi
  # THE RESOLVED limit is validated, not just the declared one. Check 1 above covers `$declared`
  # alone, and the other two documented invocations — the positional $2 and LINE_MAX — reached the
  # scanner unchecked: `bash <prefix>/check-line-length.sh AGENTS.md abc` printed a ValueError traceback
  # and then `line-length OK — AGENTS.md: 0 over 0 characters`, rc=0.
  if ! printf '%s' "$limit" | grep -qE '^[0-9]+$'; then
    fail 4 "the line limit is not a number, so nothing could be compared against it: '$limit' for $f, resolved from $src"
    continue
  fi
  # THE SCANNER'S STATUS IS THE MEASUREMENT'S PROVENANCE, and it used to be discarded. `over` is
  # empty on a crash exactly as it is on a clean subject — bad limit, unreadable file, interpreter
  # death, a deleted temp scan — so every one of those printed OK. Two branches, because "it did not
  # run" and "it ran and saw no gradeable line" are two different things a reader must not confuse.
  over=$(count_over "$f" "$limit"); scan_rc=$?
  if [ "$scan_rc" -eq 3 ]; then
    fail 5 "the scanner reached no gradeable line in this subject, so a clean verdict would certify a measurement that never happened: $f"
    continue
  elif [ "$scan_rc" -ne 0 ]; then
    fail 6 "the offender scan did not run for this subject, so no line was measured and OK would be a lie: $f (scanner exit $scan_rc)"
    continue
  fi
  n=$(printf '%s\n' "$over" | grep -c . || true)
  if [ "$n" -gt 0 ]; then
    read_line_mode
    if [ "$LL_MODE" = warn ]; then
      longest=$(printf '%s\n' "$over" | awk -F: '$2 + 0 > m { m = $2 + 0 } END { print m + 0 }')
      printf 'BUDGET WARN — line-length · %s · %s chars over %s · %s line(s) · %s\n' "$f" "$longest" "$limit" "$n" "$LL_RULE"
      # The runner's marker on the next line (TOOL-dWitnessedBar-29 S2), so a passing bar shows it.
      printf 'gate-warn\tsize\t%s\tline-length · %s chars over %s\n' "${f//[$'\t\r\n']/ }" "$longest" "$limit"
    else
      fail 3 "a subject carries line(s) over its limit of $limit characters, resolved from $src: $f ($LL_RULE)"
    fi
    printf '%s\n' "$over" | while IFS=: read -r ln len; do
      [ -n "$ln" ] && printf '  %s:%s is %s characters\n' "$f" "$ln" "$len"
    done
  else
    printf 'line-length OK — %s: 0 over %d characters (limit from %s)\n' "$f" "$limit" "$src"
  fi
done

exit "$status"
