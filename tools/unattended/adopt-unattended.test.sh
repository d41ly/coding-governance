#!/usr/bin/env bash
# End-to-end for adopt-unattended.sh — GATED ON EFFECTS, not on exit codes.
#
#   bash <prefix>/unattended/adopt-unattended.test.sh    # "PASS (…assertions)" + exit 0 = good
#
# WHY EFFECTS. The adopter WRITES. An exit-code test passes on a script that refused correctly and
# on one that wrote into the wrong tree and then exited 2 for an unrelated reason. The charter
# records why this matters here: a Tier-2 review found four of seven defects, including a blocker,
# in the one file no leg executed — the codebase-map adopter. So every arm below asserts what is on
# disk in BOTH trees afterwards, and the refusal arms assert that nothing was written at all.
#
# The junction arm is a LOUD SKIP when the host cannot create a link, never a silent pass: on a
# Windows node without the privilege, `ln -s` degrades to a copy and would score a refusal as
# success.
set -u
# THE FIXTURE'S KIT HOME, ONCE (TOOL-aGradedDoorway-2). Every arm below spells it through this
# variable rather than as a literal, because `seed()` INSTALLS the kit here and the arms RUN it
# here, and those two had been two independent spellings of one fact. An adopter at another
# prefix had to repath every site by hand, and a missed one is SILENT rather than red: `mutate`
# and `cp` no-op on a path that does not exist, so the arm asserts against a tree it never
# changed and passes. Measured three times -- ARCH-dReadoptedConvoy-6, ARCH-aThriftySentry-1 and
# ARCH-aBridledVintage-5 each cleared the same class by hand, and the last found NINE fresh sites
# arriving in one kit pull. The default keeps gov identical; an adopter sets it once.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "adopt-unattended.test: not inside a git repository"; exit 2; }
# ROOTPFX is a ROOT install's prefix, empty by definition: a fixture that models a root install,
# or a key relative to the tool root, is spelled through it rather than bare (TOOL-aRepatriatedFork-28 S2).
ROOTPFX=""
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
TESTPY=$(resolve_python) || { echo "adopt-unattended.test: no usable python"; exit 2; }
MT_KIT_DIR=$(resolve_kit_dir "$TESTPY" memory-tree gotchas.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
RUN_GATES_DIR=$(resolve_kit_dir "$TESTPY" run-gates run-gates.sh "$HERE") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"
# The runtime kit's dispatcher, which every entry settings-merge renders runs (TOOL-dWellOiledMachine-10 S3).
RUNTIME_DIR=$(resolve_kit_dir "$TESTPY" runtime dispatch.js "$HERE") || exit 2
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
st=0; n=0
hit()  { n=$((n+1)); grep -qF -- "$2" <<<"$1" || { echo "FAIL missing: $2"; st=1; }; }
same() { n=$((n+1)); [ "$2" = "$3" ] || { echo "FAIL $1: expected [$3], got [$2]"; st=1; }; }
absent() { n=$((n+1)); [ ! -e "$1" ] || { echo "FAIL $2: $1 exists and should not"; st=1; }; }
present() { n=$((n+1)); [ -e "$1" ] || { echo "FAIL $2: $1 is missing"; st=1; }; }

# THE TOOL ROOT the adopter derives from the kit home, computed the adopter's way so the checklist
# arms below spell no install prefix of their own.
TR_T=${KIT_REL%/*}; [ "$TR_T" = "$KIT_REL" ] && TR_T=""; [ -z "$TR_T" ] || TR_T="$TR_T/"

seed() { # dir  -> a git repo carrying the kit, a conf, and a TRACKED memory-tree checklist script
  mkdir -p "$1/$KIT_REL"
  ( cd "$1" && git init -q -b main . && git config user.email t@t.test && git config user.name t \
      && git config core.autocrlf false )
  # The Skill's bug-class checklist names the memory-tree kit's `gotchas.py`, and the adopter PROBES
  # the tracked tree for it and refuses when it finds none. Seeded NESTED, the default layout; the
  # flat, absent and override arms below each move it deliberately.
  # The memory-tree kit's name in THIS install. stall-recorder and stop-guard borrow this function
  # by eval and never run the prologue that sets MT_KIT, so under `set -u` the seed died silently.
  local _mt="${MT_KIT:-}"
  if [ -z "$_mt" ]; then
    _mt=$(resolve_kit_dir "$TESTPY" memory-tree gotchas.py "$HERE") || return 2
    _mt=${_mt##*/}
  fi
  mkdir -p "$1/${TR_T}${_mt}" && printf '# a stub checklist\n' > "$1/${TR_T}${_mt}/gotchas.py"
  ( cd "$1" && git add -- "${TR_T}${_mt}/gotchas.py" )
  # BOTH SIDES ADDED A FILE HERE: main the playbook template, this branch the kit library. A fixture
  # missing either materialises a kit that cannot run, so the union is the only correct resolution.
  # EVERY TEMPLATE THE KIT SHIPS, BY GLOB. This line named three and the adopter grew two more — the
  # verb carrier and the playbook fixture's template — so every adopt below stopped at the fixture
  # render and exited 1, and arm 1 and everything built on it was red at 24f8c712 in a suite no bar
  # runs. A hand list of what the adopter reads is the defect; the kit's own `*.template.md` set is
  # what it reads. Found by the unit that added the checklist arms, which could not observe its own
  # arms until this was fixed.
  cp "$HERE/adopt-unattended.sh" "$HERE/unattended.sh" "$HERE/lib-unattended.sh" \
     "$HERE/check-unattended.sh" "$HERE"/*.template.md "$1/$KIT_REL/"
  # EVERY FRAGMENT AND EVERY HOOK THE KIT SHIPS, BY GLOB (TOOL-aWokenSentinel-3). The adopter's
  # --check now loops over `*.fragment.json` in the kit dir and joins each to the hook it names, so
  # the seed carries both populations; this line used to read ONE fragment's marker out of `$HERE`
  # and never copy the file, which left arm 1's --check red at `gate-guard.fragment.json is missing
  # from the kit` on every run, in a suite no bar runs. The settings file gets one entry per
  # fragment under its own event and matcher — read from the fragment, never spelled — because the
  # adopter reads the marker out of the settings file; arm 1a moves it aside, misfiles it and reads
  # the refusal.
  cp "$HERE"/*.fragment.json "$HERE"/*.js "$1/$KIT_REL/"
  mkdir -p "$1/.claude"
  # One event key per fragment: the kit's fragments declare distinct events, and a second under
  # one event would need a group merge this seed does not do — the merger owns that.
  printf '{"hooks":{' > "$1/.claude/settings.json"
  _sep=""
  for _fr in "$HERE"/*.fragment.json; do
    _ev=$(sed -n 's/^[[:space:]]*"event":[[:space:]]*"\([^"]*\)".*/\1/p' "$_fr" | head -1)
    _ma=$(sed -n 's/^[[:space:]]*"matcher":[[:space:]]*"\([^"]*\)".*/\1/p' "$_fr" | head -1)
    _mk=$(sed -n 's/^[[:space:]]*"marker":[[:space:]]*"\([^"]*\)".*/\1/p' "$_fr" | head -1)
    printf '%s"%s":[{"matcher":"%s","hooks":[{"type":"command","command":"node \\"${CLAUDE_PROJECT_DIR}/%s/%s\\""}]}]' \
      "$_sep" "$_ev" "$_ma" "$KIT_REL" "$_mk" >> "$1/.claude/settings.json"
    _sep=","
  done
  printf '}}\n' >> "$1/.claude/settings.json"
  cat > "$1/.unattended.conf" <<'EOF'
MEMORY_ROOT=memory
LANDER="bash bin/land.sh"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
WIRING_CHECK="true"
KEEPALIVE_CREATE="TheCreateCall"
KEEPALIVE_DELETE="TheDeleteCall"
RESUME_SCHEDULE="on"
RESUME_SCHEDULE_CREATE="TheScheduleCreate"
RESUME_SCHEDULE_DELETE="TheScheduleDelete"
KEEPALIVE_INTERVAL="every 10 minutes"
CORE_FLOOR="6:6"
KICKOFF_ENGINE=""
KICKOFF_EXITS=""
PHASES_EXTRA=""
DOD_EXTRA=""
EOF
  # ONE COMMIT, SO HEAD IS BORN (TOOL-aWokenSentinel-14). Two later arms borrow this seed for a
  # fixture the driver's `--liveness` reads, and its clock block marks `git log -1 --format=%ct`
  # DEAD on the empty answer an unborn HEAD gives, so every borrowing arm was red for a reason it
  # could not name. Null global and system config, the kit's own seed idiom in
  # check-playbook.test.sh: a nested `git init` never reads the enclosing checkout's config, but it
  # DOES read the machine's, and `commit.gpgsign=true` there fails the commit outright — this repo's
  # `fixture-inherits-ambient-machine-state`. A failing commit is the seed's own loud refusal, never
  # a quiet subshell exit that leaves HEAD unborn: `borrowed-seed-inherits-its-head-state`.
  ( cd "$1" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git commit -q -m seed ) \
    || { echo "FAIL seed: the fixture commit did not land in $1"; exit 2; }
}

# The adopter's --check honours GOV_SETTINGS_JSON (aDeferredBar closing review F5), so every --check
# below reads the FIXTURE's settings file only because the variable is clear here: the node F5
# exists for exports a real one, and arm 1's --check as much as arm 1a's would then grade the
# ambient path — a non-file REFUSES it and an unwired out-of-tree file reads UNWIRED, both rc=1
# where arm 1 asserts 0, observed on an arm-1-shaped fixture with the variable set (closing round
# 3, T9: round 2's R15 placed this line at the top of arm 1a, one arm short). The one arm that wants
# the variable sets it inline.
unset GOV_SETTINGS_JSON

# ---- ARM 1: the ordinary adopt. Asserted on the CONTENT of what was written, because "a file
# ---- appeared" is satisfied by a render that interpolated nothing.
A="$TMP/host"; seed "$A"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 )
present "$A/.claude/skills/unattended/SKILL.md" "arm 1 rendered the Skill"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
# check 10 of the gate compares the SHIPPED protocol against the installed copy and fails hard
# when either half is missing, so before this the kit shipped a gate no adopter could satisfy.
present "$A/memory/guides/UNATTENDED-PROTOCOL.md" "arm 1 installed the protocol's live half"
hit "$(cat "$A/memory/guides/UNATTENDED-PROTOCOL.md")" "The run is authorized by the **build folder itself**"
# the THIRD artifact. Asserted on CONTENT for the reason arm 1 states
# about the other two: a file appearing is satisfied by a copy that carried nothing.
present "$A/memory/guides/PLAYBOOK-TEMPLATE.md" "arm 1 installed the playbook template"
hit "$(cat "$A/memory/guides/PLAYBOOK-TEMPLATE.md")" "PROHIBITED OUTPUT unless it is a tracked"
hit "$(cat "$A/.claude/skills/unattended/SKILL.md")" "TheCreateCall"
hit "$(cat "$A/.claude/skills/unattended/SKILL.md")" "bash bin/land.sh"
hit "$(cat "$A/.claude/skills/unattended/SKILL.md")" "bash "$KIT_REL"/unattended.sh --preflight"
hit "$(cat "$A/.claude/skills/unattended/SKILL.md")" "python ${TR_T}${MT_KIT}/gotchas.py --for-diff HEAD~1..HEAD"
same "arm 1 left no placeholder" \
  "$(grep -cE '\{\{[A-Z_]+\}\}' "$A/.claude/skills/unattended/SKILL.md" || true)" "0"
( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 1 --check agrees with what --render just wrote" "$?" "0"

# ---- ARM 1a: THE UNWIRED REFUSAL and the group it must sit in (aDeferredBar closing review F6, F5,
# ---- F11). The seed comment above promised an UNWIRED arm that did not exist: both --check arms ran
# ---- on wired trees, so a regressed marker read would have reported `in sync` over a hook that never
# ---- fires. Each break below was observed against the adopter at 8b5b3f0c first: the moved-aside
# ---- file refused there too, but a marker parked under PostToolUse or under matcher `Bash` alone
# ---- passed, an out-of-tree settings file declared through GOV_SETTINGS_JSON was reported UNWIRED,
# ---- and a deleted fragment fell through to `in sync`.
# GOV_SETTINGS_JSON is cleared in the prologue above, before arm 1's --check (round 2 R15 put the
# `unset` here; round 3 T9 moved it up one arm). The one arm below that wants it sets it inline.
mv "$A/.claude/settings.json" "$A/.claude/settings.json.aside"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a --check refuses with the settings file gone" "$rc" "1"
hit "$out" "gate-guard hook is UNWIRED —"
mv "$A/.claude/settings.json.aside" "$A/.claude/settings.json"
# The marker under the WRONG EVENT, then under the wrong MATCHER: present in the file, never fired.
sed 's/PreToolUse/PostToolUse/' "$A/.claude/settings.json" > "$A/.claude/s.tmp" && mv "$A/.claude/s.tmp" "$A/.claude/settings.json"
( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 1a a marker under PostToolUse is UNWIRED" "$?" "1"
sed 's/PostToolUse/PreToolUse/; s/Bash|PowerShell|AskUserQuestion/Bash/' "$A/.claude/settings.json" > "$A/.claude/s.tmp" && mv "$A/.claude/s.tmp" "$A/.claude/settings.json"
( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 1a a marker under another matcher is UNWIRED" "$?" "1"
sed 's/"Bash"/"Bash|PowerShell|AskUserQuestion"/' "$A/.claude/settings.json" > "$A/.claude/s.tmp" && mv "$A/.claude/s.tmp" "$A/.claude/settings.json"
# The marker under SessionStart BEHIND A MATCHERLESS GROUP — the repo's own settings shape (closing
# round 2, R9). The resolver kept only the last key of the previous flattened line and left the
# event alone when that key was `hooks`, so the group after a matcherless one inherited PreToolUse
# and the adopter at 4d177329 printed `in sync` over it.
cp "$A/.claude/settings.json" "$TMP/settings.wired.json"
GG_HOOK=$(sed -n 's/.*"hooks":\[\({[^]]*}\)\].*/\1/p' "$TMP/settings.wired.json" | head -1)
printf '{"hooks":{"PreToolUse":[{"matcher":"Bash|PowerShell","hooks":[{"type":"command","command":"node x/other.js"}]}],"SessionStart":[{"hooks":[{"type":"command","command":"bash x/session.sh"}]},{"matcher":"Bash|PowerShell","hooks":[%s]}]}}\n' "$GG_HOOK" > "$A/.claude/settings.json"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a a marker under SessionStart behind a matcherless group is UNWIRED" "$rc" "1"
hit "$out" "gate-guard hook is UNWIRED"
cp "$TMP/settings.wired.json" "$A/.claude/settings.json"
# An OUT-OF-TREE settings file, declared the way check-wiring.sh resolves it, is wired.
mv "$A/.claude/settings.json" "$TMP/settings.out-of-tree.json"
( cd "$A" && GOV_SETTINGS_JSON="$TMP/settings.out-of-tree.json" bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 1a an out-of-tree settings file declared via GOV_SETTINGS_JSON is wired" "$?" "0"
# ...and an UNWIRED out-of-tree file gets a remedy naming THAT file (closing round 2, R10): the
# bare remedy writes the in-tree decoy while --check keeps reading the declared path.
sed 's/PreToolUse/PostToolUse/' "$TMP/settings.out-of-tree.json" > "$TMP/settings.oot-unwired.json"
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/settings.oot-unwired.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a an unwired out-of-tree settings file is UNWIRED" "$rc" "1"
hit "$out" "--fragment $KIT_REL/gate-guard.fragment.json $TMP/settings.oot-unwired.json"
# ...and a DECLARED path that is not a file is REFUSED in check-wiring's words, never UNWIRED (R10).
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/no-such-settings.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a a declared GOV_SETTINGS_JSON that is not a file is REFUSED" "$rc" "1"
hit "$out" "REFUSED — GOV_SETTINGS_JSON names $TMP/no-such-settings.json, which is not a file"
mv "$TMP/settings.out-of-tree.json" "$A/.claude/settings.json"
# The fragments are shipped surface: EVERY fragment gone is a refusal naming the kit dir, never a
# loop over nothing that prints `in sync` (TOOL-aWokenSentinel-3, spec §8 F5: one fragment gone
# from a copy that still holds another is NOT detected per file, and the arm says so rather than
# pretending; the population floor is the zero guard, the fragment-to-hook join below is the
# other half, and the printed count is what a reader compares).
mkdir -p "$TMP/fragments.aside"; mv "$A/$KIT_REL"/*.fragment.json "$TMP/fragments.aside/"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a --check refuses with every fragment gone" "$rc" "1"
hit "$out" "no *.fragment.json in $KIT_REL"
mv "$TMP/fragments.aside"/*.fragment.json "$A/$KIT_REL/"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a the restored tree is in sync again" "$rc" "0"
# the count is DERIVED by the loop and equals the kit's own fragment population
hit "$out" "hooks: $(ls "$HERE"/*.fragment.json | grep -c '') fragment(s) wired"
# A FIXTURE FRAGMENT naming a fixture hook: UNWIRED by name, wired by the merger, then refused when
# its hook is deleted — the fragment-to-hook join, observed on a fragment the kit does not ship.
# one key per line, the shape every shipped fragment has and the only one the adopter's sed reads
printf '{\n  "name": "fx",\n  "event": "PreToolUse",\n  "matcher": "Read",\n  "marker": "fx.js",\n  "hook_path": "{kit}/unattended/fx.js",\n  "owner": "fixture",\n  "class": "refuse",\n  "failure": "closed",\n  "budget-ms": 30000,\n  "key": "none",\n  "refusal": [{"rule": "fixture-rule", "remedy": "fix the fixture", "actor": "self"}]\n}\n' > "$A/$KIT_REL/fx.fragment.json"
printf 'process.exit(0)\n' > "$A/$KIT_REL/fx.js"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a a fixture fragment is UNWIRED" "$rc" "1"
hit "$out" "the fx hook is UNWIRED"
hit "$out" "--fragment $KIT_REL/fx.fragment.json"
# The merger is the kit's SIBLING in the gov tree, run with cwd at the fixture root, which its own
# docstring fixes as the target: `{kit}` resolves against the fragment's location, not the cwd. Every
# entry it renders runs the runtime kit's dispatcher and it refuses with none in the target
# (TOOL-dWellOiledMachine-10 S3), so a copy of it runs from the fixture's tool root, the dispatcher
# beside it, and the fragment lands as a row of the pack table beside the settings file (§8 F10).
mkdir -p "$A/${TR_T}${RUNTIME_DIR##*/}"
cp "$HERE/../settings-merge.py" "$A/${TR_T}settings-merge.py"
cp "${HERE%/"$KIT_REL"}/$RUNTIME_DIR/dispatch.js" "$A/${TR_T}${RUNTIME_DIR##*/}/dispatch.js"
( cd "$A" && "$TESTPY" "${TR_T}settings-merge.py" --fragment "$KIT_REL/fx.fragment.json" >/dev/null 2>&1 )
same "arm 1a the merger accepted the fixture fragment" "$?" "0"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a the merger wires the fixture fragment" "$rc" "0"
hit "$out" "hooks: $(( $(ls "$HERE"/*.fragment.json | grep -c '') + 1 )) fragment(s) wired"
rm "$A/$KIT_REL/fx.js"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a a fragment naming a hook the kit does not carry is refused" "$rc" "1"
hit "$out" "names the hook fx.js, which is not a file in $KIT_REL"
rm "$A/$KIT_REL/fx.fragment.json" "$A/.claude/hook-packs.json"
"$TESTPY" -c 'import json,sys
p=sys.argv[1]; d=json.load(open(p))
for ev in list(d["hooks"]):
    d["hooks"][ev]=[g for g in d["hooks"][ev] if not any("fx.js" in h.get("command","") for h in g.get("hooks",[]))]
    if not d["hooks"][ev]: del d["hooks"][ev]
json.dump(d,open(p,"w"),indent=2)' "$A/.claude/settings.json"
( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 1a the tree without the fixture fragment is in sync again" "$?" "0"
# THE STALL-RECORDER'S GROUP (TOOL-aWokenSentinel-4): the seed wires every fragment the kit ships, so
# the `StopFailure` group is in the fixture by glob; with THAT group deleted from a copy declared
# through GOV_SETTINGS_JSON the loop names the hook by its fragment's name, and with the fixture's
# own file back the count line reads the population again. Observed on a fragment the kit ships,
# where the fixture-fragment arm above observes it on one it does not.
"$TESTPY" -c 'import json,sys
d=json.load(open(sys.argv[1])); del d["hooks"]["StopFailure"]; json.dump(d,open(sys.argv[2],"w"),indent=2)'   "$A/.claude/settings.json" "$TMP/settings.nostall.json"
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/settings.nostall.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a the StopFailure group removed is UNWIRED" "$rc" "1"
hit "$out" "the stall-recorder hook is UNWIRED"
hit "$out" "no StopFailure entry under matcher * naming stall-recorder.js"
out=$( cd "$A" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1a the fixture's own settings file is wired again" "$rc" "0"
hit "$out" "hooks: $(ls "$HERE"/*.fragment.json | grep -c '') fragment(s) wired"

# ---- ARM 1c: THE PACK TABLE (TOOL-dWellOiledMachine-10 AC18, §8 F10). The merger renders every kit
# ---- fragment into a settings file holding only dispatcher entries, each fragment a row of the
# ---- `hook-packs.json` beside it. RED against the adopter that read the settings file alone, which
# ---- reported a fragment wired only through the table UNWIRED.
mkdir -p "$TMP/packs"
_pk_args=(); for _fr in "$A/$KIT_REL"/*.fragment.json; do _pk_args+=(--fragment "$KIT_REL/${_fr##*/}"); done
( cd "$A" && "$TESTPY" "${TR_T}settings-merge.py" "$TMP/packs/settings.json" "${_pk_args[@]}" >/dev/null 2>&1 )
same "arm 1c the merger rendered every kit fragment as a pack" "$?" "0"
same "arm 1c the settings file holds no marker, only dispatcher entries" \
  "$(grep -c 'gate-guard\.js' "$TMP/packs/settings.json" || true)" "0"
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/packs/settings.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1c every fragment wired only through the pack table is wired" "$rc" "0"
hit "$out" "hooks: $(ls "$HERE"/*.fragment.json | grep -c '') fragment(s) wired"
cp "$TMP/packs/hook-packs.json" "$TMP/packs.json.full"
"$TESTPY" -c 'import json,sys
p=sys.argv[1]; d=json.load(open(p,encoding="utf-8"))
d["events"]={e:[r for r in rows if r["name"]!="gate-guard"] for e,rows in d["events"].items()}
json.dump(d,open(p,"w",encoding="utf-8"),indent=2)' "$TMP/packs/hook-packs.json"
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/packs/settings.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1c the gate-guard row removed from the table is UNWIRED" "$rc" "1"
hit "$out" "the gate-guard hook is UNWIRED"
rm "$TMP/packs/hook-packs.json"
out=$( cd "$A" && GOV_SETTINGS_JSON="$TMP/packs/settings.json" bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 1c with no table the settings file alone is read, and a dispatcher entry wires no fragment" "$rc" "1"
hit "$out" "the gate-guard hook is UNWIRED"

# ---- ARM 1b: HOSTILE CONF VALUES, round-tripped.
# ---- Conf values are free prose. The previous `sed` render interpolated them unescaped into
# ---- `s|…|…|`, where a `|` closed the delimiter — sed exited 1, the trailing `tr` exited 0, so a
# ---- ZERO-BYTE Skill was written and `--check` then diffed it clean against an equally empty
# ---- render. An `&` re-inserted the whole match instead. This arm is a ROUND TRIP, not a
# ---- non-empty check: the values must come back byte-for-byte, which is the only assertion that
# ---- distinguishes a correct render from a plausible one.
H="$TMP/hostile"; seed "$H"
# Written with a QUOTED HEREDOC, never `sed`: these values carry `|`, which is the delimiter every
# `s|…|…|` in this kit used, so editing them in with sed reproduces the very defect the fixture
# exists to catch. It did, on the first attempt at writing this arm.
grep -v -e '^LANDER=' -e '^KEEPALIVE_INTERVAL=' "$H/.unattended.conf" > "$H/.conf.tmp"
cat >> "$H/.conf.tmp" <<'HOSTILEEOF'
LANDER="bash bin/land.sh | tee log & echo done \\ok"
KEEPALIVE_INTERVAL="every 10 min | offset 3 & then \\wait"
HOSTILEEOF
mv "$H/.conf.tmp" "$H/.unattended.conf"
out=$(cd "$H" && bash "$KIT_REL"/adopt-unattended.sh 2>&1); rc=$?
same "a hostile conf still adopts" "$rc" "0"
SK="$H/.claude/skills/unattended/SKILL.md"
present "$SK" "the Skill is written for a hostile conf"
hit "$(cat "$SK")" 'bash bin/land.sh | tee log & echo done \ok'
hit "$(cat "$SK")" 'every 10 min | offset 3 & then \wait'
# NEGATIVE control: a render that silently drops a substitution leaves the token standing, and would
# otherwise satisfy every assertion above by writing nothing useful.
# The SHAPE, not a list. Two named arms follow and both stay — each records a specific break — but a
# list cannot notice a placeholder nobody added it to, and the render is exactly where an unfilled
# one survives as literal prose and passes every other check in the kit.
n=$((n+1)); left=$(grep -oE '[{][{][A-Za-z_]+[}][}]' "$SK" | sort -u | tr '\n' ' ')
[ -z "$left" ] || { echo "FAIL the render carries a surviving placeholder: $left"; st=1; }
# ...and the UPPERCASE ANGLE-BRACKET shape, which the renderer does not substitute at all and which
# a template author reaching for a placeholder writes by accident. The Skill's real argument holes
# are lowercase (`<slug>`, `<id>`, `<piece>`), so this shape is unused and its presence is a bug.
# Placeholder completeness and template parity are two different questions; this repo has a recorded
# failure conflating them, which is why this is its own arm and not part of the byte-compare.
n=$((n+1)); ang=$(grep -oE '<[A-Z][A-Z_]{2,}>' "$SK" | sort -u | tr '\n' ' ')
[ -z "$ang" ] || { echo "FAIL the render carries an unsubstituted angle-bracket placeholder: $ang"; st=1; }
n=$((n+1)); grep -qF '{{LANDER}}' "$SK" && { echo "FAIL a dropped substitution left {{LANDER}} standing"; st=1; }
n=$((n+1)); grep -qF '{{KEEPALIVE_INTERVAL}}' "$SK" && { echo "FAIL a dropped substitution left {{KEEPALIVE_INTERVAL}} standing"; st=1; }
# And the gate agrees, rather than comparing one empty file to another.
out=$(cd "$H" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1); rc=$?
same "--check agrees on a hostile conf" "$rc" "0"

# ---- ARM 1c: AUTH_PARAM — the conf channel, and the four refusals.
# ---- TOOL-aNamedGesture-1. The FIRST of these arms is the one that matters and the one this suite
# ---- did not have: every other assertion in this file is satisfied by an adopter that hardcodes the
# ---- default and never reads the conf, because the seed conf declares no AUTH_PARAM at all. The
# ---- non-default arm is the only thing here that can fail against that implementation, and being
# ---- able to set the token from the conf is the whole of what this key was asked for.
authconf() { # dir · value  -> reseed with AUTH_PARAM set to exactly <value>
  grep -v '^AUTH_PARAM=' "$1/.unattended.conf" > "$1/.conf.tmp"
  printf 'AUTH_PARAM=%s\n' "$2" >> "$1/.conf.tmp"
  mv "$1/.conf.tmp" "$1/.unattended.conf"
}

# BLANK derives the kit default. Delete the derivation in adopt-unattended.sh and this arm fails
# while every placeholder arm above still passes — an empty substitution leaves no token behind.
AB="$TMP/authblank"; seed "$AB"; authconf "$AB" '""'
( cd "$AB" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
same "a blank AUTH_PARAM adopts" "$?" "0"
hit "$(cat "$AB/.claude/skills/unattended/SKILL.md")" 'Only when the invocation carries `--prompt`'

# A NON-DEFAULT value reaches the render, and the default does not survive anywhere in it.
AV="$TMP/authvalue"; seed "$AV"; authconf "$AV" '"--build"'
( cd "$AV" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
same "a non-default AUTH_PARAM adopts" "$?" "0"
hit "$(cat "$AV/.claude/skills/unattended/SKILL.md")" 'Only when the invocation carries `--build`'
same "a non-default AUTH_PARAM leaves no trace of the kit default" \
  "$(grep -c -- '--prompt' "$AV/.claude/skills/unattended/SKILL.md" || true)" "0"

# ---- TOOL-aHomedAnchor-5: THE THIRD ANCHOR RENDERS. `local` reaches the Skill as itself, and a value
# ---- outside the closed set renders the strict anchor, the driver's own fallback. Delete the
# ---- adopter's `local)` case arm and the first hit fails while every arm above still passes.
AL="$TMP/anchorlocal"; seed "$AL"; printf 'ANCHOR_SCOPE="local"
' >> "$AL/.unattended.conf"
( cd "$AL" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
same "a local ANCHOR_SCOPE adopts" "$?" "0"
hit "$(cat "$AL/.claude/skills/unattended/SKILL.md")" "authorizes at this project's anchor, \`local\`"
AX="$TMP/anchoroutside"; seed "$AX"; printf 'ANCHOR_SCOPE="nearby"
' >> "$AX/.unattended.conf"
( cd "$AX" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
same "an ANCHOR_SCOPE outside the set adopts" "$?" "0"
hit "$(cat "$AX/.claude/skills/unattended/SKILL.md")" "authorizes at this project's anchor, \`default-branch\`"

# THE FOUR REFUSALS, each observed non-zero with nothing written. They are separately reachable: a
# bare word trips the flag-shape arm, and the other three all begin with a hyphen and reach the
# character arm. A guard arm that has only ever passed is an assertion about nothing.
# SINGLE-QUOTED into the conf, and that is not cosmetic. A backtick inside a DOUBLE-quoted conf value
# is command substitution the moment the adopter sources the file, so AUTH_PARAM="--pro`mpt"
# arrives at the guard as --pro and adopts cleanly - measured, this arm failed exactly that way before
# the quoting was fixed. Single quotes are the only declaration form that can carry a literal backtick
# to the guard, so they are the only form that can exercise it.
authrefuse() { # label · value
  local d="$TMP/authbad$n"; seed "$d"; authconf "$d" "'$2'"
  ( cd "$d" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
  local rc=$?
  n=$((n+1)); [ "$rc" != 0 ] || { echo "FAIL $1: a malformed AUTH_PARAM adopted at exit 0"; st=1; }
  absent "$d/.claude/skills/unattended/SKILL.md" "$1 wrote no Skill"
}
authrefuse "a bare word is refused"   'prompt'
authrefuse "whitespace is refused"    '--prompt me'
authrefuse "a pipe is refused"        '--pro|mpt'
authrefuse "a backtick is refused"    '--pro`mpt'

# A HOLED RENDER, refused on the WRITE path. TOOL-aNamedGesture-1 round 1, L1. This value passes the
# character guard - it is hyphen-led and carries no whitespace, pipe or backtick - so it reaches
# render(), where the LAST-substitution order deliberately lets it survive as a brace shape. Before
# the fold that shape was only ever looked for under --check, so the adopter INSTALLED it at exit 0.
AH="$TMP/authholed"; seed "$AH"; authconf "$AH" "'--{{LANDER}}'"
( cd "$AH" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
# rc CAPTURED FIRST: `$?` read after the counter increment is the ASSIGNMENT's status, always 0.
ahrc=$?
n=$((n+1)); [ "$ahrc" != 0 ] || { echo "FAIL a holed render adopted at exit 0"; st=1; }
absent "$AH/.claude/skills/unattended/SKILL.md" "a holed render wrote no Skill"

# ---- ARM 2: a FOREIGN repo. The kit lives in host A; the caller runs it from host B. Nothing may be
# ---- written into EITHER tree — not the caller's, and not the kit owner's.
B="$TMP/other"; mkdir -p "$B"
( cd "$B" && git init -q -b main . && git config user.email t@t.test && git config user.name t )
rm -rf "$A/.claude"
out=$( cd "$B" && bash "$A/$KIT_REL/adopt-unattended.sh" 2>&1 ); rc=$?
# RE-KEYED. This asserted "is not inside", which was the PATH-STRIP refusal — and that refusal fired
# for every repo, including legitimate ones, whenever the adopter was invoked by absolute path. So
# this arm was green for the wrong reason and could not tell a foreign repo from any repo at all.
# The predicate is now repository IDENTITY, and this is its first real exercise.
hit "$out" "belongs to another repository"
same "arm 2 refuses" "$rc" "2"
absent "$B/.claude/skills/unattended/SKILL.md" "arm 2 wrote into the CALLING repo"
absent "$A/.claude/skills/unattended/SKILL.md" "arm 2 wrote into the KIT OWNER's repo"

# ---- ARM 3: an UNSUPPORTED PREFIX — whitespace in the kit path. The path is interpolated into shell
# ---- commands in the rendered Skill, so this is not cosmetic: the render would emit a command that
# ---- word-splits. Refusing beats emitting a Skill that misfires at the first verb.
C="$TMP/spaced"; seed "$C"
mkdir -p "$C/my kits" && cp -r "$C/$KIT_REL" "$C/my kits/${KIT_REL##*/}"
out=$( cd "$C" && bash "$C/my kits/${KIT_REL##*/}/adopt-unattended.sh" 2>&1 ); rc=$?
hit "$out" "the kit path contains whitespace and is interpolated into shell commands"
same "arm 3 refuses" "$rc" "2"
absent "$C/.claude/skills/unattended/SKILL.md" "arm 3 wrote despite refusing"

# ---- ARM 3b: TWO SPELLINGS of one directory, invoked by ABSOLUTE path. This is the arm that would
# ---- have caught the path-strip defect, and it did not exist. The adopter used to derive KIT_REL by
# ---- stripping $ROOT off $KIT_DIR; both are the same directory but git and the caller can spell it
# ---- differently, so the strip no-opped and the not-inside guard fired for a kit that WAS inside.
# ----
# ---- IT CONSTRUCTS THE SECOND SPELLING ON PURPOSE and asserts the two really differ BEFORE asserting
# ---- the adoption. Relying on the harness's own mktemp landing under a mount point is not a
# ---- construction: on a host where /tmp is an ordinary directory the spellings agree, the arm would
# ---- pass with the fix reverted, and that is the fixture-passes-by-finding-nothing class.
# ---- ABSOLUTE invocation is load-bearing: with a relative $0 the old code re-anchored the cwd and
# ---- the strip succeeded, which is why the defect was invisible to the documented usage.
F="$TMP/spell"; seed "$F"
# The two spellings usually already EXIST and need no link: under MSYS `pwd` reports the caller's
# mount-point flavor (/tmp/...) while git reports the Windows one (C:/Users/.../Temp/...), for one
# directory. Prefer that; fall back to a symlink; skip loudly if neither yields a divergence.
F_ALT=""
if [ "$(cd "$F" && pwd)" != "$(unset GIT_DIR GIT_WORK_TREE; cd "$F" && git rev-parse --show-toplevel)" ]; then
  F_ALT="$F"
elif ln -s "$F" "$TMP/spell-alt" 2>/dev/null && [ -L "$TMP/spell-alt" ]      && [ "$(cd "$TMP/spell-alt" && pwd)" != "$(unset GIT_DIR GIT_WORK_TREE; cd "$TMP/spell-alt" && git rev-parse --show-toplevel)" ]; then
  F_ALT="$TMP/spell-alt"
fi
if [ -n "$F_ALT" ]; then
  # LIVENESS, asserted rather than assumed: the arm is only meaningful while the two spellings differ.
  n=$((n+1))
  [ "$(cd "$F_ALT" && pwd)" != "$(unset GIT_DIR GIT_WORK_TREE; cd "$F_ALT" && git rev-parse --show-toplevel)" ]     || { echo "FAIL arm 3b fixture is inert: the two spellings agree, so it would pass with the fix reverted"; st=1; }
  out=$( cd "$F_ALT" && bash "$F_ALT/$KIT_REL/adopt-unattended.sh" 2>&1 ); rc=$?
  same "arm 3b adopts despite two spellings" "$rc" "0"
  present "$F/.claude/skills/unattended/SKILL.md" "arm 3b wrote into the adopting repo"
  hit "$(cat "$F/.claude/skills/unattended/SKILL.md")" "bash "$KIT_REL"/unattended.sh --preflight"
else
  echo "SKIP arm 3b (two spellings): this host spells one directory one way, so the arm would pass"
  echo "     with the fix reverted and proves nothing. Needs a node where pwd and git disagree."
fi

# ---- ARM 4: through a JUNCTION inside the adopting repo. This is the install shape this fleet uses,
# ---- and the codebase-map adopter's e2e scores a REFUSAL of it as a failure — so the assertion is
# ---- that it ADOPTS, anchored on the adopting repo, and writes nothing into the link target.
# ---- The walk must stay LOGICAL: resolving the link physically would adopt the target's tree.
D="$TMP/linkhost"; seed "$D"
E="$TMP/linktarget"; mkdir -p "$E"
cp -r "$D/$KIT_REL" "$E/unattended"
rm -rf "$D/$KIT_REL"
# ---- THE DISCRIMINATOR IS `[ -L ]` AFTER CREATION, NEVER `ln -s`'s EXIT CODE. Measured on this
# ---- fleet: `ln -s` exits 0 here and produces a real directory COPY (`-L` false, `-d` true, entries
# ---- duplicated). So an `if ln -s …; then` structure always takes the first branch and a junction
# ---- fallback behind it would be unreachable — and the copy left behind also makes the junction
# ---- creation fail, because the path is no longer empty. Hence: try, test, clean up, try the other.
link_ok=0
if ln -s "$E/unattended" "$D/$KIT_REL" 2>/dev/null && [ -L "$D/$KIT_REL" ]; then
  link_ok=1
else
  rm -rf "$D/$KIT_REL"                       # the ln -s copy, if that is what we got
  if command -v powershell >/dev/null 2>&1 && \
     powershell -NoProfile -Command "New-Item -ItemType Junction -Path '$(cygpath -w "$D/$KIT_REL" 2>/dev/null || echo "$D/$KIT_REL")' -Target '$(cygpath -w "$E/unattended" 2>/dev/null || echo "$E/unattended")' -ErrorAction Stop" >/dev/null 2>&1 \
     && [ -L "$D/$KIT_REL" ]; then
    link_ok=1
  fi
fi
if [ "$link_ok" = 1 ]; then
  out=$( cd "$D" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
  same "arm 4 adopts through a junction" "$rc" "0"
  present "$D/.claude/skills/unattended/SKILL.md" "arm 4 wrote into the ADOPTING repo"
  absent "$E/.claude" "arm 4 wrote into the LINK TARGET"
  hit "$(cat "$D/.claude/skills/unattended/SKILL.md")" "bash "$KIT_REL"/unattended.sh --preflight"
else
  echo "SKIP arm 4 (junction): neither a symlink nor a junction on this host yields -L true, and a"
  echo "     directory COPY would score a refusal as success. Run this suite on a node that can link."
fi

# ---- ARM 5: a half-adoption is not an adoption. With the conf absent the adopter refuses BEFORE it
# ---- writes, so an operator never gets a Skill rendered against declarations that do not exist.
F="$TMP/noconf"; seed "$F"; rm -f "$F/.unattended.conf"
out=$( cd "$F" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
hit "$out" "unattended: no .unattended.conf at the repo root — render it after adopting the project layer"
same "arm 5 refuses" "$rc" "1"
absent "$F/.claude/skills/unattended/SKILL.md" "arm 5 left a half-stamped adoption"

# ---- ARM 6: the kit's own template missing. Same shape from the other side, and it is the arm that
# ---- keeps a broken INSTALL from reading as a repo problem.
G="$TMP/notemplate"; seed "$G"; rm -f "$G/$KIT_REL/SKILL.template.md"
out=$( cd "$G" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
hit "$out" "unattended: SKILL.template.md is missing from the kit at"
same "arm 6 refuses" "$rc" "1"
absent "$G/.claude/skills/unattended/SKILL.md" "arm 6 wrote despite a missing template"

# ---- ARM 7: the memory-tree kit installed FLAT, which is how both adopters measured when this arm
# ---- was written install it. The Skill's checklist line used to spell the nested path as a literal,
# ---- so every flat adopter received a command naming a file their tree does not have, and the
# ---- nested seed above passed by coincidence because it IS this repo's layout.
H7="$TMP/flatmt"; seed "$H7"
( cd "$H7" && git rm -q --cached -- "${TR_T}${MT_KIT}/gotchas.py" ) && rm -rf "$H7/${TR_T}memory-tree"
printf '# a stub checklist\n' > "$H7/${TR_T}gotchas.py" && ( cd "$H7" && git add -- "${TR_T}gotchas.py" )
out=$( cd "$H7" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 7 a flat memory-tree adopts" "$rc" "0"
# At a root install the flat checklist's directory is `.`, which the adopter renders as `./`
# (VERIFYING repair: an empty head left nothing to tell the flat render from a bare word).
hit "$(cat "$H7/.claude/skills/unattended/SKILL.md")" "python ${TR_T:-./}gotchas.py --for-diff HEAD~1..HEAD"
same "arm 7 the flat Skill names no nested checklist path" \
  "$(grep -c "${ROOTPFX}${MT_KIT}/gotchas.py" "$H7/.claude/skills/unattended/SKILL.md" || true)" "0"   # the nested spelling the flat render must NOT contain
( cd "$H7" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 7 --check agrees with the flat render" "$?" "0"

# ---- ARM 8: NO checklist script anywhere the probe looks. A REFUSAL naming the override, and no
# ---- Skill: a guessed path renders a command that runs nothing and reads as a clean checklist.
H8="$TMP/nomt"; seed "$H8"
( cd "$H8" && git rm -q --cached -- "${TR_T}${MT_KIT}/gotchas.py" ) && rm -rf "$H8/${TR_T}memory-tree"
out=$( cd "$H8" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 8 no gotchas.py refuses at exit 2" "$rc" "2"
hit "$out" "set MEMORY_TREE_DIR="
absent "$H8/.claude/skills/unattended/SKILL.md" "arm 8 wrote a Skill despite refusing"

# ---- ARM 9: the OVERRIDE, both directions. Honoured when it names a TRACKED script, in both modes,
# ---- because the gate leg re-derives on every run; refused when it names nothing git tracks.
H9="$TMP/overridemt"; seed "$H9"
( cd "$H9" && git rm -q --cached -- "${TR_T}${MT_KIT}/gotchas.py" ) && rm -rf "$H9/${TR_T}memory-tree"
mkdir -p "$H9/vendor/mt" && printf '# a stub checklist\n' > "$H9/vendor/mt/gotchas.py" && ( cd "$H9" && git add -- vendor/mt/gotchas.py )
out=$( cd "$H9" && MEMORY_TREE_DIR=vendor/mt bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 9 the override adopts" "$rc" "0"
hit "$(cat "$H9/.claude/skills/unattended/SKILL.md")" "python vendor/mt/gotchas.py --for-diff HEAD~1..HEAD"
( cd "$H9" && MEMORY_TREE_DIR=vendor/mt bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 9 --check agrees under the same override" "$?" "0"
H9b="$TMP/overridebad"; seed "$H9b"
out=$( cd "$H9b" && MEMORY_TREE_DIR=vendor/nowhere bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 9 an override naming an untracked script refuses at exit 2" "$rc" "2"
absent "$H9b/.claude/skills/unattended/SKILL.md" "arm 9 wrote a Skill for an untracked override"
# A TRACKED override holding a space still refuses: the value lands in a shell command in the Skill,
# where the space splits it. The tracked test would pass, so only the charset arm can stop it.
H9c="$TMP/overridespace"; seed "$H9c"
mkdir -p "$H9c/vendor/m t" && printf '# a stub checklist\n' > "$H9c/vendor/m t/gotchas.py" && ( cd "$H9c" && git add -A )
out=$( cd "$H9c" && MEMORY_TREE_DIR='vendor/m t' bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 9 a tracked override holding a space refuses at exit 2" "$rc" "2"
hit "$out" "holds a character outside"
absent "$H9c/.claude/skills/unattended/SKILL.md" "arm 9 wrote a Skill for an override holding a space"

# ---- ARM 10 (TOOL-aRepatriatedFork-24 AC4): the shipped example, copied as its header says, is
# ---- STAMPED with this install's own paths. It spelled the authoring repo's, which resolved to nothing
# ---- at any other prefix. `--check` first, because it must refuse the unstamped conf and write nothing.
S10="$TMP/stamp"; seed "$S10"; cp "$HERE/.unattended.conf.example" "$S10/.unattended.conf"
out=$( cd "$S10" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 10 --check refuses a conf still carrying a path token" "$rc" "1"
hit "$out" "unattended: .unattended.conf still carries a path token this adopter stamps — run"
hit "$(grep -c '{{TOOL_ROOT}}' "$S10/.unattended.conf")" "3"
( cd "$S10" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
same "arm 10 LANDER is stamped at this tool root" "$(grep '^LANDER=' "$S10/.unattended.conf")" "LANDER=\"bash ${TR_T}push-main.sh\""
same "arm 10 GATE_CMD is stamped at this tool root" "$(grep '^GATE_CMD=' "$S10/.unattended.conf")" "GATE_CMD=\"bash ${TR_T}${RUN_GATES}/run-gates.sh\""
same "arm 10 WIRING_CHECK is stamped at this tool root" "$(grep '^WIRING_CHECK=' "$S10/.unattended.conf")" "WIRING_CHECK=\"bash ${TR_T}check-wiring.sh --check\""
# The example no longer carries generator pairs to stamp: the kits DECLARE their generated outputs in
# `[[generated]]` rows, and the conf key only adds to them (TOOL-aWindowedPass-4 S4), so it ships blank.
same "arm 10 GENERATED_INDEXES ships blank, the kits declaring the generated outputs" \
  "$(grep '^GENERATED_INDEXES=' "$S10/.unattended.conf")" "GENERATED_INDEXES=\"\""
same "arm 10 no path token survives the stamp" "$(grep -cE '[{][{](TOOL_ROOT|MEMORY_TREE_DIR)[}][}]' "$S10/.unattended.conf")" "0"

# ---- arm 11 (TOOL-dDerivedDocket-5): the DURABLE restart carrier, on with no carrier declared, and
# ---- off. The on-with-no-carrier case is the whole rollout: an adopter upgrading with an existing
# ---- conf takes the kit default `on`, declares nothing, and has to meet a RED here rather than
# ---- learn at its first hold that nothing will restart it.
H10="$TMP/resume-on-nocarrier"; seed "$H10"
sed -i '/^RESUME_SCHEDULE_CREATE=/d; /^RESUME_SCHEDULE_DELETE=/d' "$H10/.unattended.conf"
out=$( cd "$H10" && bash "$KIT_REL"/adopt-unattended.sh 2>&1 ); rc=$?
same "arm 11 an on conf with no carrier refuses to install a placeholder-carrying Skill" "$rc" "1"
hit "$out" "{{RESUME_SCHEDULE_CREATE}}"
absent "$H10/.claude/skills/unattended/SKILL.md" "arm 11 installed a Skill naming an unfilled carrier"
# ...and the SAME conf under an already-installed Skill - the upgrade shape - reds under --check on
# the render it just made, rather than on the absence of a file.
mkdir -p "$H10/.claude/skills/unattended"
sed -e 's/{{RESUME_SCHEDULE_CREATE}}/PreUpgradeCreate/g' -e 's/{{RESUME_SCHEDULE_DELETE}}/PreUpgradeDelete/g' \
    "$H10/$KIT_REL/SKILL.template.md" > "$H10/.claude/skills/unattended/SKILL.md"
out=$( cd "$H10" && bash "$KIT_REL"/adopt-unattended.sh --check 2>&1 ); rc=$?
same "arm 11 --check refuses on the placeholder in the render it just made" "$rc" "1"
hit "$out" "unattended: the render this check just made carries an unfilled placeholder — .unattended.conf declares no value for it, so re-rendering would refuse and the installed Skill cannot be brought into sync"
hit "$out" "{{RESUME_SCHEDULE_CREATE}}"
# ---- ...and OFF renders one FIXED literal in place of both tool names, so a project that opted out
# ---- says so in the sentence where a tool name would stand rather than carrying a placeholder,
# ---- which is the one outcome an opt-out must not produce.
H10b="$TMP/resume-off"; seed "$H10b"
sed -i '/^RESUME_SCHEDULE_CREATE=/d; /^RESUME_SCHEDULE_DELETE=/d; s/^RESUME_SCHEDULE=.*/RESUME_SCHEDULE="off"/' \
    "$H10b/.unattended.conf"
( cd "$H10b" && bash "$KIT_REL"/adopt-unattended.sh >/dev/null 2>&1 )
present "$H10b/.claude/skills/unattended/SKILL.md" "arm 11 the off render was not installed"
( cd "$H10b" && bash "$KIT_REL"/adopt-unattended.sh --check >/dev/null 2>&1 )
same "arm 11 --check agrees with the off render" "$?" "0"
n=$((n+1)); grep -qF 'not scheduled: RESUME_SCHEDULE is off' "$H10b/.claude/skills/unattended/SKILL.md" \
  || { echo "FAIL arm 11 the off render carries no not-scheduled literal"; st=1; }
n=$((n+1)); grep -qF 'RESUME_SCHEDULE_CREATE' "$H10b/.claude/skills/unattended/SKILL.md" \
  && { echo "FAIL arm 11 the off render still names the carrier key"; st=1; }

# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. Authored from a
# static count of the assertion sites in this file — `grep -cE '^\s*(same|hit|miss|absent|present) '`
# over it, 87 at 4255e292 (TOOL-aWokenSentinel-19) — at ~10 % headroom, rounded down, because the
# pass that wrote this line may not run the suite; the close's first green under
# run-unattended-gates.sh is what confirms it held — that runner surfaces no count, only the
# `unattended adopter e2e` row. The inline `n=$((n+1))` sites are not in the static count, so it is a
# LOWER bound on what a green run executes. Lower it in a reviewed diff or not at all.
FLOOR_ASSERTIONS=78
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; st=1; }
# NOTHING EXECUTABLE MAY FOLLOW THE TERMINAL EXIT (TOOL-dUnstalledConvoy-19): an arm appended after it
# is dead while every static signal says it is fine, and a numeric floor with headroom hides exactly
# that many. One grep, and it cannot go slack. The range starts at the exit line itself, so a suite
# with nothing after it reads exactly 1; a comment or a blank line after it is not counted.
[ "$(sed -n '/^exit "\$st"$/,$p' "$0" | grep -cvE '^\s*(#|$)')" = 1 ] || { echo "FAIL a line follows the terminal exit and can never run"; st=1; }
# THE TRAILER IS UNCONDITIONAL. `run-selftests.sh --pooled` reads a completed run by its trailer
# (SWEEP_TRAILER_RX); a red-but-complete run that prints only a green-gated `PASS (` is UNTRAILED
# there, writes no calibrate reading, and refuses every later pooled run (aBatchedArm closing D4).
echo "  ($n assertions executed)"
[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
