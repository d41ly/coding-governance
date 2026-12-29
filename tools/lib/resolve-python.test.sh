#!/usr/bin/env bash
# Self-test for the one python-launcher resolver. Three things, because the resolver is only as good
# as the weakest of them:
#   1. BEHAVIOUR — against a fake stub that answers `command -v` and exits 9009, which is the exact
#      Microsoft Store defect this unit exists for. A fixture that used a merely-absent launcher
#      would pass against the OLD code too.
#   2. PARITY — every INLINE copy is byte-identical to the canonical block. Copy-installed kits
#      cannot source `../lib/`, so copies exist by design; drift between them is what a gate is for.
#   3. THE BAN — the retired `command -v python3 || python` idiom cannot come back in any tracked
#      `*.sh`, and the population is derived by scanning, not by listing.
#   bash <prefix>/lib/resolve-python.test.sh    # "PASS (…)" + exit 0 = good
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
check_suite_grant "${0##*/}" "the python resolver (behaviour + inline parity + idiom ban) leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "resolve-python.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)
CANON="$HERE/resolve-python.sh"
# A runner whose TEMP is spelled in 8.3 form hands `mktemp -d` the short name, while `os.getcwd()` and git
# answer the long one, so the scratch directory is spelled long once, here (TOOL-dSteadyBar-8 S9).
derive_long_dir() { # <dir> -> the directory in its long spelling, or as given where cygpath is absent
  if command -v cygpath >/dev/null 2>&1; then cygpath -u "$(cygpath -ml "$1")"; else printf '%s\n' "$1"; fi
}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
TMP=$(derive_long_dir "$TMP")
st=0; n=0
ok()  { n=$((n+1)); }
bad() { echo "FAIL $1"; st=1; n=$((n+1)); }

# ---- 1. BEHAVIOUR -------------------------------------------------------------------------------
# A real python, found by the resolver itself before any fixture PATH is in play. If this repo has
# no python at all the whole bar is already dead, so an unresolvable launcher here is a hard error
# rather than a skip that reports success.
# shellcheck source=/dev/null
. "$CANON"
. "$HERE/refuse-wrong-shell.sh"
refuse_wrong_shell || exit 2
REALPY=$(resolve_python) || { echo "FAIL no python on this host at all — the arms below cannot run"; exit 2; }
REALPY_ABS=$(command -v "$REALPY")

mkfake() { # $1=dir $2=name $3=exit-code — a launcher that EXISTS, answers `command -v`, and cannot run
  mkdir -p "$1"
  printf '#!/usr/bin/env bash\nexit %s\n' "$3" > "$1/$2"
  chmod +x "$1/$2"
  # Windows resolves .exe/.cmd before an extensionless file on PATH; git-bash runs the extensionless
  # one, which is what this fixture needs, so no .exe twin is written.
}

# (a) the stub SHADOWS the real python3 — PREPENDED to the live PATH, never replacing it. A PATH cut
# down to the fixture dirs takes bash and every coreutil with it, and the arm then fails for a reason
# that has nothing to do with the resolver.
B="$TMP/stub"; mkfake "$B" python3 9009
got=$(PATH="$B:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
{ [ -n "$got" ] && [ "$got" != python3 ]; } || bad "a 9009 stub first on PATH was accepted (got '$got')"; ok
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
PATH="$B:$PATH" "${got:-false}" -c 'import sys' >/dev/null 2>&1 || bad "the resolver returned '$got', which does not run"; ok
# ...and the same PATH under the OLD idiom picks the stub — the arm is only meaningful because the
# defect reproduces. Without this the green half above could be passing for an unrelated reason.
oldpick=$(PATH="$B:$PATH" bash -c 'p=python3; command -v python3 >/dev/null 2>&1 || p=python; echo "$p"')
[ "$oldpick" = python3 ] || bad "the retired idiom did NOT pick the stub — the fixture does not reproduce the defect"; ok
PATH="$B:$PATH" python3 -c 'import sys' >/dev/null 2>&1 \
  && { bad "the fake stub actually ran — it is not standing in for a stub"; }; ok

# (b) nothing on PATH runs: all three launcher names shadowed by stubs.
C="$TMP/allbad"; mkfake "$C" python3 9009; mkfake "$C" python 9009; mkfake "$C" py 9009
out=$(PATH="$C:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1); rc=$?
[ "$rc" != 0 ] || bad "an all-broken PATH still returned 0"; ok
grep -qF 'no usable python launcher' <<<"$out" || bad "the all-broken failure does not name itself"; ok
grep -qF 'tried: python3 python py' <<<"$out" || bad "the failure does not list the candidates it tried"; ok
# TOOL-dSafePassage-26 S20, AC19: the refusal opens with its name and closes with the candidates,
# verbatim, every other line between them; the two RA7-4 arms of unattended-build.test.sh read both.
out=$(env -u GOV_PYTHON PATH="$C:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1 >/dev/null)
[[ $(head -n 1 <<<"$out") == "resolve_python: no usable python launcher"* ]] || bad "the refusal's first line is not its name: $(head -n 1 <<<"$out")"; ok
[ "$(tail -n 1 <<<"$out" | tr -d '\r')" = "resolve_python: tried: python3 python py" ] || bad "a line prints after the tried: line: $(tail -n 1 <<<"$out")"; ok
# TOOL-dSafePassage-26 S48, AC46: the probe runs each candidate under -I. A launcher that exits 1
# under -I and runs without it is passed over as `did not run`; a probe without -I would pick it.
mkdir -p "$TMP/noisolate"; printf '#!/usr/bin/env bash\nfor a in "$@"; do [ "$a" = -I ] && exit 1; done\nexec "%s" "$@"\n' "$REALPY_ABS" > "$TMP/noisolate/python3"
chmod +x "$TMP/noisolate/python3"; mkfake "$TMP/noisolate" python 9009; mkfake "$TMP/noisolate" py 9009
out=$(env -u GOV_PYTHON PATH="$TMP/noisolate:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1); rc=$?
{ [ "$rc" != 0 ] && grep -qF 'resolve_python:   python3: did not run' <<<"$out"; } || bad "a launcher failing only under -I was not passed over as did not run: rc=$rc $out"; ok

# (c) GOV_PYTHON, both states. An override that is set and unusable must be a NAMED failure — the
# operator believes they chose, and a silent fall-through hides that they did not.
got=$(PATH="$B:$PATH" GOV_PYTHON="$REALPY_ABS" bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
[ "$got" = "$REALPY_ABS" ] || bad "a working GOV_PYTHON was not used (got '$got')"; ok
out=$(PATH="$C:$PATH" GOV_PYTHON="$C/python3" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1); rc=$?
[ "$rc" != 0 ] || bad "an unusable GOV_PYTHON fell through to a 0 exit"; ok
grep -qF "GOV_PYTHON is set to '$C/python3' and did not run" <<<"$out" \
  || bad "an unusable GOV_PYTHON was not NAMED in the failure"; ok

# (d) the caller's own published override goes first and is named on failure.
got=$(PATH="$B:$PATH" bash -c '. "$1"; resolve_python "$2"' _ "$CANON" "$REALPY_ABS" 2>/dev/null)
[ "$got" = "$REALPY_ABS" ] || bad "a working caller override was not used first (got '$got')"; ok
out=$(PATH="$C:$PATH" bash -c '. "$1"; resolve_python "$2"' _ "$CANON" "$C/py" 2>&1)
grep -qF "the caller's override '$C/py' was tried FIRST and did not run" <<<"$out" \
  || bad "an unusable caller override was not named"; ok

# (e) echo-and-return, not exit. Six of the seven consumers run `set -u` WITHOUT `set -e`, so a
# resolver that only `return 1`s cannot halt them — the caller has to be able to test a substitution.
out=$(PATH="$C:$PATH" bash -c 'set -u; . "$1"; PY=$(resolve_python) || { echo HALTED; exit 3; }; echo "NOTHALTED $PY"' _ "$CANON" 2>/dev/null); rc=$?
[ "$out" = HALTED ] && [ "$rc" = 3 ] || bad "the caller could not halt on failure (out='$out' rc=$rc)"; ok

# (e2) TOOL-aMeasuredDrag-11: the bar's memo. A memo matching GOV_PYTHON and PATH at the floor is
# echoed with no probe: its launcher does not exist, so a probe would refuse it. Every other memo is a
# miss, and the shadowed PATH, an unusable GOV_PYTHON, a caller override, a version below the floor
# and a three-line memo each read what they read with no memo at all. Staged red by deleting the memo
# rung (the hit arm) or by dropping PATH from its key compare (the shadowed-PATH arm). The miss loop's
# relative `no/such/py` and bare-name `nosuchpy` memos (TOOL-aMeasuredDrag-12) are staged red by a
# block whose line-2 group admits any launcher. WHAT THIS DOES NOT CHECK: that run-gates.sh exports
# the memo, which run-gates.test.sh's own arm drives.
mf=$(tr -d '\r\n' < "$HERE/python-floor.txt")
mm="$mf"$'\n/no/such/py\n'"${GOV_PYTHON:-}"$'\n'"$PATH"
out=$(GATE_RESOLVED_PY="$mm" bash -c '. "$1"; resolve_python' _ "$CANON" 2>"$TMP/memo.err"); rc=$?
{ [ "$out" = /no/such/py ] && [ "$rc" = 0 ] && [ ! -s "$TMP/memo.err" ]; } \
  || bad "a matching memo was not echoed with no probe: rc=$rc out='$out' $(head -c 200 "$TMP/memo.err")"; ok
out=$(GATE_RESOLVED_PY="$mm" PATH="$C:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1); rc=$?
{ [ "$rc" != 0 ] && grep -qF 'tried: python3 python py' <<<"$out"; } \
  || bad "a memo was admitted under a shadowed PATH: rc=$rc $(head -c 200 <<<"$out")"; ok
out=$(GATE_RESOLVED_PY="$mm" GOV_PYTHON="$C/python3" PATH="$C:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1)
grep -qF "GOV_PYTHON is set to '$C/python3' and did not run" <<<"$out" || bad "a memo was admitted over a changed GOV_PYTHON: $out"; ok
got=$(GATE_RESOLVED_PY="$mm" bash -c '. "$1"; resolve_python "$2"' _ "$CANON" "$REALPY_ABS" 2>/dev/null)
[ "$got" = "$REALPY_ABS" ] || bad "a memo was admitted over a caller override (got '$got')"; ok
for mb in "${mf%%.*}.$(( ${mf#*.} - 1 ))${mm#"$mf"}" "$mf"$'\n/no/such/py\n'"${GOV_PYTHON:-}" \
  "$mf"$'\nno/such/py\n'"${GOV_PYTHON:-}"$'\n'"$PATH" "$mf"$'\nnosuchpy\n'"${GOV_PYTHON:-}"$'\n'"$PATH"; do
  l2=${mb#*$'\n'}; l2=${l2%%$'\n'*}
  got=$(GATE_RESOLVED_PY="$mb" bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
  [ -n "$got" ] && [ "$got" != "$l2" ] || bad "a below-floor, three-line, relative or bare-name memo was admitted (got '$got')"; ok
done

# TOOL-aRepatriatedFork-46: the kickoff region's canonical copy lives in a SIBLING kit, found through the
# resolver rather than by typing that kit's name after the prefix.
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
UNATTENDED_DIR=$(resolve_kit_dir "$REALPY" unattended check-unattended.sh "$HERE") || exit 2
RUNGATES_DIR=$(resolve_kit_dir "$REALPY" run-gates run-gates.sh "$HERE") || exit 2
MEMTREE_DIR=$(resolve_kit_dir "$REALPY" memory-tree id_grammar.py "$HERE") || exit 2
RUNTIME_DIR=$(resolve_kit_dir "$REALPY" runtime journal.py "$HERE") || exit 2
RUNLOG_DIR=$(resolve_kit_dir "$REALPY" runlog extract.py "$HERE") || exit 2

# ---- 1b. THE FLOOR, BEHAVIOUR (TOOL-dSafePassage-11) ---------------------------------------------
# The floor is READ from its one declaration here, never typed, so a later raise moves no line of
# this file. (f) fake launchers that RUN and report 3.14 — the old probe asked only whether a
# candidate runs, so it took the first of them; each must now be passed over and named, the refusal
# must name the install command, and the preflight must refuse with the resolver's own stderr, byte
# for byte. (g) a fake alias that reports the floor and a real interpreter's path must yield that
# path, never its own name. WHAT THIS DOES NOT CHECK: a real interpreter below the floor, which is
# dWitnessedBar's real-interpreter arm, or the `uv` offer on a terminal, which no captured run has.
FLOOR=$(tr -d '\r\n' < "$HERE/python-floor.txt")
FLOORPY=$("$REALPY" -I -c 'import sys; print(sys.executable.replace("\\", "/"))' | tr -d '\r')
write_fake_launcher() { # $1=dir $2=name $3=what it prints for any argument
  mkdir -p "$1"; printf '#!/usr/bin/env bash\necho "%s"\n' "$3" > "$1/$2"; chmod +x "$1/$2"
}
FLO="$TMP/below"
for nm in python3 python py gp; do write_fake_launcher "$FLO" "$nm" '3.14 $0'; done
out=$(PATH="$FLO:$PATH" GOV_PYTHON="$FLO/gp" bash -c '. "$1"; resolve_python' _ "$CANON" 2>"$TMP/below.err"); rc=$?
[ "$rc" != 0 ] && [ -z "$out" ] || bad "fakes reporting 3.14 were accepted below the floor $FLOOR (got '$out')"; ok
for nm in "$FLO/gp" python3 python py; do
  grep -qF "resolve_python:   $nm: ran 3.14, below the floor $FLOOR" "$TMP/below.err" \
    || bad "the refusal does not name $nm as 3.14, below the floor $FLOOR"; ok
done
grep -qF "uv python install $FLOOR" "$TMP/below.err" || bad "the refusal does not name the install command uv python install $FLOOR"; ok
PATH="$FLO:$PATH" GOV_PYTHON="$FLO/gp" bash "$HERE/python-floor.sh" preflight >/dev/null 2>"$TMP/pre.err"; rc=$?
[ "$rc" = 1 ] || bad "the preflight below the floor exited $rc, not 1"; ok
cmp -s "$TMP/below.err" "$TMP/pre.err" || bad "the preflight's refusal differs from the resolver's own, byte for byte"; ok
out=$(bash "$HERE/python-floor.sh" preflight 2>&1); rc=$?
{ [ "$rc" = 0 ] && [[ $out == *"$FLOORPY runs Python $FLOOR"* ]]; } || bad "the preflight at the floor did not print the interpreter and its version: rc=$rc '$out'"; ok
write_fake_launcher "$TMP/alias" python3 "$FLOOR $FLOORPY"
got=$(env -u GOV_PYTHON PATH="$TMP/alias:$PATH" bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
[ "$got" = "$FLOORPY" ] || bad "a fake alias at the floor yielded '$got', not the direct executable $FLOORPY it reported"; ok
# (h) TOOL-dSafePassage-23: an override is echoed as given, whatever it is named; only the three
# launcher names give way to the executable their probe printed, which (g) holds. A wrapper reporting
# the floor and a real file's path yields the wrapper, from GOV_PYTHON and from the caller alike;
# GOV_PYTHON=python with a fake `python` first on PATH yields `python`; a wrapper below the floor is
# still passed over and named. WHAT THIS DOES NOT CHECK: a wrapper that forwards to a real
# interpreter, which the install-prefix and manifest-check suites' own arms spawn.
WRP="$TMP/override"
write_fake_launcher "$WRP" wrap "$FLOOR $FLOORPY"
got=$(PATH="$TMP/alias:$PATH" GOV_PYTHON="$WRP/wrap" bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
[ "$got" = "$WRP/wrap" ] || bad "a GOV_PYTHON wrapper at the floor yielded '$got', not the wrapper as given"; ok
got=$(env -u GOV_PYTHON bash -c '. "$1"; resolve_python "$2"' _ "$CANON" "$WRP/wrap" 2>/dev/null)
[ "$got" = "$WRP/wrap" ] || bad "a caller override at the floor yielded '$got', not the override as given"; ok
write_fake_launcher "$WRP/shim" python "$FLOOR $FLOORPY"
got=$(PATH="$WRP/shim:$PATH" GOV_PYTHON=python bash -c '. "$1"; resolve_python' _ "$CANON" 2>/dev/null)
[ "$got" = python ] || bad "GOV_PYTHON=python yielded '$got', not python as given"; ok
write_fake_launcher "$WRP" wrap14 "3.14 $FLOORPY"
out=$(PATH="$FLO:$PATH" GOV_PYTHON="$WRP/wrap14" bash -c '. "$1"; resolve_python' _ "$CANON" 2>&1); rc=$?
{ [ "$rc" != 0 ] && [[ $out == *"$WRP/wrap14: ran 3.14, below the floor $FLOOR"* ]]; } || bad "a GOV_PYTHON wrapper at 3.14 was not passed over and named: rc=$rc $out"; ok

# ---- 1c. THE INSTALL COMMAND AS platforms.provision SAYS (TOOL-dSafePassage-11) -------------------
# A scratch repository with no remote holds the resolver and the policy kit at gov's paths. Its
# pass-through fakes report 3.14 to the resolver's probe and run the real interpreter otherwise, so
# the refusal path reads the key with the real reader. `off` on `main` names no command; `uv` with
# stderr captured names `name`'s command and says it was not offered; an unset key names it; `off` on
# `main` with `uv` on the checked-out branch's commit and in an uncommitted edit names none, because
# the landed revision is read; the kit removed names the command and says no reader ran.
POL_DIR=$(resolve_kit_dir "$REALPY" policy policy.py "$HERE") || exit 2
PV="$TMP/prov"; PVF="$TMP/passthru"; mkdir -p "$PV/$KIT_REL" "$PVF"
cp "$CANON" "$PV/$KIT_REL/"
(cd "$ROOT" && git ls-files -- "$POL_DIR") | while IFS= read -r p; do mkdir -p "$PV/${p%/*}"; cp "$ROOT/$p" "$PV/$p"; done
for nm in python3 python py; do
  printf '#!/usr/bin/env bash\nfor a in "$@"; do last=$a; done\ncase "${last:-}" in *"sys.version_info[:2], sys.executable"*) echo "3.14 $0"; exit 0 ;; esac\nexec "%s" "$@"\n' "$FLOORPY" > "$PVF/$nm"
  chmod +x "$PVF/$nm"
done
write_provision() { mkdir -p "$PV/.governance"; if [ -n "$1" ]; then printf '[platforms]\nprovision = "%s"\n' "$1"; else printf '# unset\n'; fi > "$PV/.governance/policy.toml"; }
run_provision_refusal() { (cd "$PV" && env -u GOV_PYTHON PATH="$PVF:$PATH" bash -c '. "$1"; resolve_python' _ "$KIT_REL/resolve-python.sh" 2>&1 >/dev/null); }
run_provision_git() { git -C "$PV" -c user.email=t@e -c user.name=t "$@"; }
run_provision_git init -q -b main
write_provision off; run_provision_git add -A; run_provision_git commit -qm off
out=$(run_provision_refusal)
{ [[ $out != *"python install"* ]] && [[ $out != *"py install"* ]] && [[ $out == *"provision is off"* ]]; } || bad "platforms.provision off on main still named an install command: $out"; ok
write_provision uv; run_provision_git commit -qam uv
out=$(run_provision_refusal)
{ [[ $out == *"uv python install $FLOOR"* ]] && [[ $out == *"not offered"* ]]; } || bad "platforms.provision uv with stderr captured did not name the command and say it was not offered: $out"; ok
write_provision ""; run_provision_git commit -qam unset
out=$(run_provision_refusal)
{ [[ $out == *"uv python install $FLOOR"* ]] && [[ $out != *"not offered"* ]] && [[ $out != *"no reader ran"* ]]; } || bad "an unset platforms.provision did not name the command as name does: $out"; ok
write_provision off; run_provision_git commit -qam off-again; run_provision_git checkout -qb feature; write_provision uv; run_provision_git commit -qam branch-uv
printf '[platforms]\nprovision = "uv"\n# uncommitted\n' > "$PV/.governance/policy.toml"
out=$(run_provision_refusal)
[[ $out != *"python install"* ]] || bad "the refusal read platforms.provision from the branch or the working tree, not the landed main: $out"; ok
rm -rf "${PV:?}/$POL_DIR"
out=$(run_provision_refusal)
{ [[ $out == *"uv python install $FLOOR"* ]] && [[ $out == *"no reader ran"* ]]; } || bad "with the policy kit removed the refusal did not name the command and say no reader ran: $out"; ok

# ---- 1d. THE FLOOR STATEMENTS AND THE COPIES (TOOL-dSafePassage-11) -------------------------------
# On this tree the query finds no statement and every copy's literal equals the declaration; at the
# raise's base it finds the seven statements, settings-merge's and the lexicon selftest's among them
# (PINNED; the lexicon one is TOOL-dSafePassage-26 S49's). Then a fixture repository: a declaration that differs from a copy's literal, a planted statement (built
# here, so this file carries none), and an unmarked multi-line definition, each named.
out=$(cd "$ROOT" && "$REALPY" -I "$HERE/python_floor.py" check 2>&1); rc=$?
[ "$rc" = 0 ] && [ -z "$out" ] || bad "python_floor.py check on this tree is not clean: rc=$rc $out"; ok
out=$(cd "$ROOT" && "$REALPY" -I "$HERE/python_floor.py" check --rev 3708a705 2>&1 | tr -d '\r')
# The statements counted with no fork, each matched by a path assembled from this suite's own names.
printf '%s\n' "$out" >"$TMP/floor-rev.txt"
n1c=0; while IFS= read -r l1c; do [ -n "$l1c" ] && n1c=$((n1c + 1)); done <"$TMP/floor-rev.txt"
lx1c=lexicon
{ [ "$n1c" = 7 ] && [[ $out == *"${PFX}settings-merge.py:3: "*"py>="*"3.10"* ]] && [[ $out == *"${PFX}$lx1c/selftest.py:109: "* ]]; } \
  || bad "python_floor.py check --rev 3708a705 did not print the seven pinned statements: $out"; ok
FQ="$TMP/fq"; mkdir -p "$FQ/$KIT_REL"
cp "$HERE/python_floor.py" "$FQ/$KIT_REL/"; printf '9.99\n' > "$FQ/$KIT_REL/python-floor.txt"
sed -n '/^# >>> resolve_python/,/^# <<< resolve_python/p' "$CANON" > "$FQ/copy.sh"
printf 'needs Python %s or newer\n' 3.12 > "$FQ/note.md"
printf 'resolve_python() {\n  :\n}\n' > "$FQ/unmarked.sh"
git -C "$FQ" init -q && git -C "$FQ" add -A
out=$(cd "$FQ" && "$REALPY" -I "$KIT_REL/python_floor.py" check 2>&1 | tr -d '\r'); rc=$?
[[ $out == *"copy.sh:"*"_rp_floor=\"$FLOOR\" differs from the declaration 9.99"* ]] || bad "a copy's literal differing from the declaration was not named: $out"; ok
[[ $out == *"note.md:1: needs Python"* ]] || bad "a planted floor statement in a tracked .md was not named: $out"; ok
[[ $out == *"unmarked.sh:1: an unmarked multi-line definition"* ]] || bad "an unmarked multi-line resolve_python definition was not named: $out"; ok

# ---- 1d2. THE CENSUS, RUN FOR REAL (TOOL-dWitnessedBar-24 S10, AC10) ------------------------------
# A fixture repository holding a copy of the floor module: a declared floor no interpreter here runs
# is red naming the floor and its install command, never a skip, so a census that compiled under the
# RUNNING interpreter instead reds here; at the declared floor, a tracked file that does not compile
# is red naming it, and a feature whose removal is announced at the floor is red naming it. WHAT THIS
# DOES NOT CHECK: a node with no interpreter at the declared floor, where every census case but the
# first reds as that first one does, and every feature of the table but the planted one.
FC="$TMP/fc"; mkdir -p "$FC/$KIT_REL"
cp "$HERE/python_floor.py" "$FC/$KIT_REL/"; printf '3.99\n' > "$FC/$KIT_REL/python-floor.txt"
printf 'x = 1\n' > "$FC/a.py"
git -C "$FC" init -q && git -C "$FC" add -A
out=$(cd "$FC" && "$REALPY" -I "$KIT_REL/python_floor.py" census 2>&1); out_rc=$?; out=${out//$'\r'/}
{ [ "$out_rc" = 1 ] && [[ $out == *"floor 3.99"* ]] && [[ $out == *"uv python install 3.99"* ]]; } \
  || bad "a census at a floor no interpreter runs did not red naming 3.99 and its install command: rc=$out_rc $out"; ok
printf '%s\n' "$FLOOR" > "$FC/$KIT_REL/python-floor.txt"
printf 'def f(:\n' > "$FC/b.py"; git -C "$FC" add -A
out=$(cd "$FC" && "$REALPY" -I "$KIT_REL/python_floor.py" census 2>&1); out_rc=$?; out=${out//$'\r'/}
{ [ "$out_rc" = 1 ] && [[ $out == *"b.py"":1:"*"does not compile at the floor $FLOOR"* ]]; } \
  || bad "a tracked file that does not compile at the floor was not named: rc=$out_rc $out"; ok
git -C "$FC" rm -q --cached b.py; rm "$FC/b.py"
printf 'from locale import getdefaultlocale\n' > "$FC/c.py"; git -C "$FC" add -A
out=$(cd "$FC" && "$REALPY" -I "$KIT_REL/python_floor.py" census 2>&1); out_rc=$?; out=${out//$'\r'/}
{ [ "$out_rc" = 1 ] && [[ $out == *"locale.getdefaultlocale · removal 3.15 · 1 · RED"* ]]; } \
  || bad "a feature removed at the floor was not named red: rc=$out_rc $out"; ok

# ---- 1e. THE STEP'S DOWN (TOOL-dSafePassage-11, TOOL-dSafePassage-26 S10 S11) ----------------------
# A fixture gov carrying the declaration, the floor kit's three files and one copy, downed on its own
# tree, its source mode: a planted PEP 701 f-string at <to> reds the down, names its file and line
# and writes nothing; one planted at the tip but absent at <to> passes, since the down grades what the
# rollback restores (AC9), and restores 3.11 in the declaration and the copy's literal; a planted TOML
# 1.1 inline table at <to> reds it again. Then an adopter of that gov: its own PEP 701 file, which no
# receipt row names, passes, and a TOML 1.1 table in its `.governance/policy.toml` reds (AC10). Red
# in either mode: `ast.parse(feature_version=(3, 11))` accepts the f-string, and the running tomllib
# accepts the table. WHAT THIS DOES NOT CHECK: a real 3.11 compile on a node with none, which is
# dWitnessedBar's, and any grammar change outside the static mode's eight shapes.
FD="$TMP/fd"; mkdir -p "$FD/$KIT_REL"
printf '%s\n' "$FLOOR" > "$FD/$KIT_REL/python-floor.txt"; sed -n '/^# >>> resolve_python/,/^# <<< resolve_python/p' "$CANON" > "$FD/copy.sh"
cp "$HERE/python-floor.sh" "$HERE/python_floor.py" "$CANON" "$HERE/refuse-wrong-shell.sh" "$FD/$KIT_REL/"
PF701='c = 1\nv = f"{"X" if c else "y"}"\n'
printf "$PF701" > "$FD/planted.py"
run_down_git() { git -C "$FD" -c user.email=t@e -c user.name=t "$@"; }
run_down() { out=$(bash "$FD/$KIT_REL/python-floor.sh" down 3.11 "$1" "$2" 2>&1); rc=$?; out=${out//$'\r'/}; }
run_down_git init -q && run_down_git config core.autocrlf false && run_down_git add -A && run_down_git commit -qm raise
run_down "$FD" "$(run_down_git rev-parse HEAD)"
{ [ "$rc" = 1 ] && [[ $out == "python-floor down: mode "* ]] && [[ $out == *"planted.py:2: "* ]]; } || bad "the down over a planted PEP 701 f-string did not exit 1 naming planted.py:2: rc=$rc $out"; ok
[ "$(tr -d '\r\n' < "$FD/$KIT_REL/python-floor.txt")" = "$FLOOR" ] || bad "the down wrote the declaration before grading"; ok
# TOOL-dSafePassage-69 S3, S2: the step's tail is stderr and the walk keeps its last line, so the down
# reports there alone, its count line naming the first finding; and the static mode grades the PEP 701
# shapes only below 3.12, the version that made them legal (`resolve_floor_interpreter` stubbed out).
out=$(bash "$FD/$KIT_REL/python-floor.sh" down 3.11 "$FD" "$(run_down_git rev-parse HEAD)" 2>/dev/null)
[ -z "$out" ] || bad "the down printed on stdout, which the step's tail never reads: $out"; ok
out=$(bash "$FD/$KIT_REL/python-floor.sh" down 3.11 "$FD" "$(run_down_git rev-parse HEAD)" 2>&1 >/dev/null); out=${out//$'\r'/}
[[ ${out##*$'\n'} == "python-floor down: 1 finding(s) under the floor 3.11, the first planted.py:2: "* ]] \
  || bad "the down's last stderr line does not count its finding and name the first: $out"; ok
printf '%s\n' "v = f\"{'#':>3}\"" > "$FD/hash.py" && run_down_git add hash.py && run_down_git commit -qm "a # in a replacement field"
out=$("$REALPY" -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import python_floor as pf; pf.resolve_floor_interpreter = lambda v: None
for prior in ("3.12", "3.11"): print(pf.check_down_floor(sys.argv[2], prior, sys.argv[3]))' "$FD/$KIT_REL" "$FD" "$(run_down_git rev-parse HEAD)" 2>&1); out=${out//$'\r'/}
{ [[ ${out%%$'\n'*} == "('static', "* && ${out%%$'\n'*} != *"hash.py"* ]] && [[ ${out#*$'\n'} == *"hash.py:1: "* ]]; } \
  || bad "the static grade of a committed '#' in a replacement field did not pass under 3.12 and name hash.py:1 under 3.11: $out"; ok
run_down_git rm -q hash.py && run_down_git commit -qm "unplant the #"
run_down_git rm -q planted.py && run_down_git commit -qm unplant
TO=$(run_down_git rev-parse HEAD)
printf "$PF701" > "$FD/planted.py" && run_down_git add planted.py && run_down_git commit -qm "the tip plants again"
run_down "$FD" "$TO"
{ [ "$rc" = 0 ] && [ "$(tr -d '\r\n' < "$FD/$KIT_REL/python-floor.txt")" = 3.11 ] && grep -q '^  _rp_floor="3.11"$' "$FD/copy.sh"; } \
  || bad "the down over a file at the tip but absent at <to> did not pass and restore 3.11 in the declaration and the copy: rc=$rc $out"; ok
run_down_git checkout -q -- . && printf '[a]\nt = { x = 1,\n      y = 2 }\n' > "$FD/planted.toml" && run_down_git add planted.toml && run_down_git commit -qm toml
run_down "$FD" "$(run_down_git rev-parse HEAD)"
{ [ "$rc" = 1 ] && [[ $out == *"planted.toml:"* ]]; } || bad "the down over a planted TOML 1.1 inline table did not exit 1 naming planted.toml: rc=$rc $out"; ok
FT="$TMP/ft"; mkdir -p "$FT/.governance"
printf '{"schema": 3, "files": [{"path": "kit/ok.py", "role": "engine", "source": "%s/python_floor.py"}]}\n' "$KIT_REL" > "$FT/.governance/install.json"
printf "$PF701" > "$FT/own.py"
run_down "$FT" "$(run_down_git rev-parse HEAD)"
{ [ "$rc" = 0 ] && [[ $out != *"own.py"* ]]; } || bad "the down graded an adopter-owned file no receipt row names: rc=$rc $out"; ok
printf '[a]\nt = { x = 1,\n      y = 2 }\n' > "$FT/.governance/policy.toml"
run_down "$FT" "$(run_down_git rev-parse HEAD)"
{ [ "$rc" = 1 ] && [[ $out == *".governance/policy.toml:"* ]]; } || bad "the down over a TOML 1.1 table in the adopter's policy file did not exit 1 naming it: rc=$rc $out"; ok
# TOOL-dSafePassage-76 AC5: a <to> left out defaults to HEAD only on gov's own tree; an adopter's HEAD
# is a commit gov's repository never holds, so there the down refuses at exit 2, saying <to> is required.
out=$(bash "$FD/$KIT_REL/python-floor.sh" down 3.11 "$FT" 2>&1); rc=$?; out=${out//$'\r'/}
{ [ "$rc" = 2 ] && [[ $out == *"<to> is required outside gov's own tree"* ]]; } \
  || bad "the down over an adopter with no <to> did not exit 2 saying <to> is required: rc=$rc $out"; ok
out=$(bash "$FD/$KIT_REL/python-floor.sh" down 3.11 "$FD" 2>&1); rc=$?; out=${out//$'\r'/}
{ [ "$rc" = 1 ] && [[ $out == "python-floor down: mode "* ]] && [[ $out == *"planted.toml:"* ]] && [[ $out != *Traceback* ]]; } \
  || bad "the down over gov's own tree with no <to> did not grade its HEAD default: exit 1 naming planted.toml, no traceback: rc=$rc $out"; ok

# ---- 2. PARITY ----------------------------------------------------------------------------------
# A TABLE of (marker, canonical source, exclude-prefix), not one hardcoded predicate. It held exactly
# one row for a long time and read as a population; it was not one — the marker was hardcoded in both
# the extractor and the discovery grep, so a second shared predicate had nowhere to join. The marker
# region's `region()` was that second predicate: `<prefix>/lib/` is gov-internal and ships nothing, so a
# copy-installed kit cannot source a shared library and must carry the function inline. An inline copy
# of a hard-won predicate with no parity gate is precisely what this arm exists to police.
#
# Each row is:  <marker-stem>|<canonical file>|<prefix excluded from the copy population>
# The hooks kit's directory is resolved ahead of the rows, since two of them name its scratch-guard.js
# as their canonical (KICK-dKeptSession-62 S20); part 2j below reads the same variable.
SG_HOOKS_DIR=$(resolve_kit_dir "$REALPY" hooks scratch-guard.js "$HERE") || exit 2
PARITY_ROWS="
resolve_python|$CANON|$KIT_REL/resolve-python
region_py|$ROOT/$KIT_REL/region.py|$KIT_REL/region
region_sh|$ROOT/$KIT_REL/region.sh|$KIT_REL/region
gen_region_awk|$ROOT/$KIT_REL/region.sh|$KIT_REL/region
region_js|$ROOT/$KIT_REL/region.js|$KIT_REL/region
render_doc|$ROOT/$KIT_REL/render-doc.sh|$KIT_REL/render-doc
resolve_kit_dir|$ROOT/$KIT_REL/resolve_kit_dir.py|$KIT_REL/resolve_kit_dir
derive_self_rel|$ROOT/$KIT_REL/kit-rel.sh|$KIT_REL/kit-rel
derive_kit_paths|$ROOT/$KIT_REL/render-doc.sh|$KIT_REL/render-doc
render_kit_cites|$ROOT/$KIT_REL/render-doc.sh|$KIT_REL/render-doc
check_kit_cites|$ROOT/$KIT_REL/render-doc.sh|$KIT_REL/render-doc
resolve_prefix_token|$ROOT/$KIT_REL/resolve_prefix_token.py|$KIT_REL/resolve_prefix_token
resolve_prefix_sh|$ROOT/$KIT_REL/kit-rel.sh|$KIT_REL/kit-rel
mempause_sh|$ROOT/$RUNGATES_DIR/run-gates.sh|$RUNGATES_DIR/run-gates.sh
health_log_sh|$ROOT/$KIT_REL/health-log.sh|$KIT_REL/health-log
health_log_py|$ROOT/$KIT_REL/health_log.py|$KIT_REL/health_log
remote_ladder_py|$ROOT/$KIT_REL/resolve_remote.py|$KIT_REL/resolve_remote
remote_ladder_sh|$ROOT/$KIT_REL/resolve-remote.sh|$KIT_REL/resolve-remote
compare_base_py|$ROOT/$KIT_REL/compare_base.py|$KIT_REL/compare_base
git_env_leaks_py|$ROOT/$KIT_REL/git_env_leaks.py|$KIT_REL/git_env_leaks
resolve_bash_py|$ROOT/$KIT_REL/resolve_bash.py|$KIT_REL/resolve_bash
resolve_bash_js|$ROOT/$KIT_REL/resolve_bash.js|$KIT_REL/resolve_bash
coverage_join|$ROOT/$KIT_REL/coverage_join.py|$KIT_REL/coverage_join
common_git_dir|$ROOT/$KIT_REL/common_dir.py|$KIT_REL/common_dir
render_envelope|$ROOT/$KIT_REL/envelope.py|$KIT_REL/envelope
envelope_sh|$ROOT/$KIT_REL/envelope.sh|$KIT_REL/envelope
auto_memory|$ROOT/$KIT_REL/auto_memory.py|$KIT_REL/auto_memory
retired_kits|$ROOT/$KIT_REL/retired_kits.py|$KIT_REL/retired_kits
commit_trailers_py|$ROOT/$KIT_REL/commit_trailers.py|$KIT_REL/commit_trailers
needs_graph_py|$ROOT/$KIT_REL/needs_graph.py|$KIT_REL/needs_graph
run_tree_kill_py|$ROOT/$KIT_REL/run_tree_kill.py|$KIT_REL/run_tree_kill
run_bounded_py|$ROOT/$KIT_REL/run_bounded.py|$KIT_REL/run_bounded
guarded_write_py|$ROOT/$KIT_REL/guarded_write.py|$KIT_REL/guarded_write
read_open_py|$ROOT/$KIT_REL/read_open.py|$KIT_REL/read_open
refuse_wrong_shell|$ROOT/$KIT_REL/refuse-wrong-shell.sh|$KIT_REL/refuse-wrong-shell
legacy_ledger_py|$ROOT/$KIT_REL/legacy_ledger.py|$KIT_REL/legacy_ledger
acceptance_reader|$ROOT/${KIT_REL%/*}/check-spec-tokens.py|${KIT_REL%/*}/check-spec-tokens
arm_walk|$ROOT/$MEMTREE_DIR/design_lib.py|$MEMTREE_DIR/design_lib
hold_predicate|$ROOT/$RUNGATES_DIR/held_halves.py|$RUNGATES_DIR/held_halves
selection_row|$ROOT/$RUNGATES_DIR/verdict_flow.py|$RUNGATES_DIR/verdict_flow
gov_ref_sh|$ROOT/$KIT_REL/gov-ref.sh|$KIT_REL/gov-ref
gov_feed_sh|$ROOT/$KIT_REL/gov-feed.sh|$KIT_REL/gov-feed
launcher_owner_sh|$ROOT/$KIT_REL/launcher-owner.sh|$KIT_REL/launcher-owner
home_graded_py|$ROOT/$KIT_REL/home_graded.py|$KIT_REL/home_graded
extract_code|$ROOT/$KIT_REL/extract_code.py|$KIT_REL/extract_code
tag_re|$ROOT/$KIT_REL/tag_re.py|$KIT_REL/tag_re
kit_stamp_re|$ROOT/$KIT_REL/kit_stamp_re.py|$KIT_REL/kit_stamp_re
invocation_segments|$ROOT/$KIT_REL/invocation_segments.py|$KIT_REL/invocation_segments
slug_legacy_py|$ROOT/$MEMTREE_DIR/id_grammar.py|$MEMTREE_DIR/id_grammar
slug_legacy_sh|$ROOT/$MEMTREE_DIR/check-memory-hygiene.sh|$MEMTREE_DIR/check-memory-hygiene
pin_hash_py|$ROOT/$MEMTREE_DIR/design_lib.py|$MEMTREE_DIR/design_lib
extract_route_units_js|$ROOT/$SG_HOOKS_DIR/scratch-guard.js|$SG_HOOKS_DIR/scratch-guard
card_file_rel_js|$ROOT/$SG_HOOKS_DIR/scratch-guard.js|$SG_HOOKS_DIR/scratch-guard
history_store_py|$ROOT/$KIT_REL/history_store.py|$KIT_REL/history_store
history_store_sh|$ROOT/$KIT_REL/history-store.sh|$KIT_REL/history-store
template_cache_sh|$ROOT/$KIT_REL/template-cache.sh|$KIT_REL/template-cache
remove_tree_py|$ROOT/$KIT_REL/owned_scratch.py|$KIT_REL/owned_scratch
owned_work_py|$ROOT/$KIT_REL/owned_scratch.py|$KIT_REL/owned_scratch
owned_tempdir_py|$ROOT/$KIT_REL/owned_scratch.py|$KIT_REL/owned_scratch
owned_work_sh|$ROOT/$KIT_REL/owned-scratch.sh|$KIT_REL/owned-scratch
check_suite_grant|$ROOT/$KIT_REL/suite-grant.sh|$KIT_REL/suite-grant
suite_grant_py|$ROOT/$KIT_REL/suite_grant.py|$KIT_REL/suite_grant
journal_grammar_py|$ROOT/$RUNTIME_DIR/journal.py|$RUNTIME_DIR/journal
redaction_py|$ROOT/$RUNTIME_DIR/redaction.py|$RUNTIME_DIR/redaction
node_home_py|$ROOT/$KIT_REL/node_home.py|$KIT_REL/node_home
timeline_py|$ROOT/$RUNTIME_DIR/trace.py|$RUNTIME_DIR/trace
session_glob_py|$ROOT/$RUNLOG_DIR/extract.py|$RUNLOG_DIR/extract
gov_returns_js|$ROOT/$RUNTIME_DIR/returns-block.js|$RUNTIME_DIR/returns-block
scan_words_py|$ROOT/$KIT_REL/scan_words.py|$KIT_REL/scan_words
derive_rel_path|$ROOT/$KIT_REL/rel_path.py|$KIT_REL/rel_path
"
# gov_returns_js (TOOL-dWellOiledMachine-79 S29) is the persisted-return deferral block every review and build
# harness carries between `// >>> ` markers, canonical in the runtime kit's returns-block.js; this row replaced the
# returns kit's own `--check-block` and its leg, a second parity reader of one block.
# CRs are dropped before the compare: a Python copy may sit CRLF in a Windows working copy while git
# stores it LF, and the parity asked is of the block, not of a checkout's line endings.
# resolve_kit_dir (TOOL-aRepatriatedFork-2 S3) is the one row whose copies are Python as well as
# shell, so the population grep below reads both. TOOL-aRepatriatedFork-46: it reads the extensionless
# git hooks too, because the pre-push hook carries both blocks inline and a copy no row reads drifts.
# derive_self_rel (TOOL-aRepatriatedFork-18 S2) is the shipped suites' own-directory walk: each suite
# that ships carries it inline because `<prefix>/lib/` travels to nobody.
# derive_kit_paths (TOOL-aRepatriatedFork-10, closing review round 1 L4) is the receipt read the two
# memory-tree renderers each used to spell as their own grep, with nothing comparing the two.
# render_kit_cites (TOOL-dRenderedAnchor-6) is the filtered apply step of the two renderers that own
# none of render_doc's conf facts, the review-harness parity script and the unattended adopter; both
# carry it inline beside a copy of derive_kit_paths, and §2g below holds the canonical to its filter.
# check_kit_cites (TOOL-dRenderedAnchor-7) is the charset guard the same two renderers carry beside it,
# over the same lines, and §2i below holds the canonical to its filter and its set.
# resolve_prefix_token and resolve_prefix_sh (TOOL-aRepatriatedFork-47) are the `{prefix}` token's
# two canonicals, one per language; §2b below holds them to one answer. mempause_sh
# (TOOL-aGraftedHelix-7) is the memory pause both of the run-gates kit's dispatchers carry inline; its
# canonical is a kit file, the bar's runner, and the self-test runner holds the copy.
# region_py, region_sh, gen_region_awk and region_js (TOOL-dLinkedLibrary-18 S5) are the marker-region
# factory, one canonical per language beside this file, region.py, region.sh and region.js: every Python
# reader of a marker region, the unattended kit's and the kickoff engine's shell readers, the unattended
# library's generated-region strip and the format guard each carry their block inline, and part 2s below
# holds the factory's census to its population.
# health_log_sh and health_log_py (TOOL-aGraftedHelix-8) are the health log's appender, one canonical
# per language beside this file; every writer kit and the card engine carry one inline, and §2c below
# holds the two canonicals to one format. The runbook's embedded migration program carries the Python one, so the population grep reads that one Markdown file too.
# remote_ladder_py and remote_ladder_sh (TOOL-dLadderedRemote-1) are the remote and default-branch
# ladder, one canonical per language beside this file; every probe that asks which ref "landed"
# means carries one inline, and §2d below holds the two canonicals to one truth table.
# compare_base_py (TOOL-dGroundRules-21 S7) is the shrink-only compare base the codebase map and the
# policy kit both read, and git_env_leaks_py (S9) the git variables the policy reader drops, the
# memory-tree kit's GIT_ENV_LEAKS member for member; each had a copy with no canonical to drift from.
# resolve_bash_py (TOOL-dGroundRules-25 S28, rewritten by TOOL-dWitnessedBar-26) is the one bash rule
# every gov Python file that starts a bash carries, each behind its own adapter, and resolve_bash_js
# its JavaScript twin, the copy the stop guard and the policy mirror carry between `// >>> ` markers,
# which is why the extractor and the population grep read that marker and `*.js` too; §2j below holds
# the two canonicals to one truth table.
# coverage_join (PLAY-dOrderedCharter-19 S9) is the join factory, compute_coverage and its siblings,
# moved out of the codebase-map kit so no core build imports it; its one copy is memory-tree's
# coverage_join.py, which every codebase-map consumer imports. common_git_dir (S10) is the main
# repository's git directory, the recall kit's query log's home and the tag index's.
# render_envelope (PLAY-dOrderedCharter-3 S3) is a load-bearing document's envelope, its writer and
# its reader; the charter's renderer and the roles kit each carry it inline, both kits copy-installed.
# envelope_sh (PLAY-dOrderedCharter-8 S8) is its shell twin, the card engine's copy, and part 2k below holds
# the two canonicals to one byte form. Its stem is not `render_envelope_sh`: the copy grep matches a
# stem by prefix, so the row above would read a block of that name as one of its own copies.
# auto_memory (PLAY-dOrderedCharter-14 S1) is the harness's auto-memory location, its template and its
# resolver: drift-audit's dangling-pointer signal and the playbook kit's index measure each carry it inline.
# retired_kits (PLAY-dOrderedCharter-31 S10) is a target's kit selection read through the registry's
# `[[retired]]` rows; govkit's selection resolver and the playbook renderer's kit readers each carry it
# inline, both kits copy-installed, and part 2l below holds the canonical to its behaviour.
# commit_trailers_py (TOOL-dDeclaredLoop-23 S4) is the one reader of a commit's trailers, its two
# attribution views and its CLI; the memory-tree kit's and the unattended kit's commit_trailers.py are
# each that block whole, and the runtime kit's bindings.py carries it to read the `Gov-Act` trailer
# (TOOL-dWellOiledMachine-39 S9), each beside a copy of resolve_kit_dir, through which the reader finds
# the key table, and a copy of git_env_leaks_py, the names the reader's pinned runner drops
# (TOOL-dDeclaredLoop-39 S4); bindings.py also carries remove_tree_py, and no remote_ladder_py,
# importing facts.py's instead.
# needs_graph_py (TOOL-dDeclaredLoop-12 S5) is the order a needs graph allows and its cycles, extracted
# at its third instance: govkit's install order, the backlog grader's hold cycles and the loop kit's
# item programs each carry it inline, and the runtime kit's wait_graph.py carries it for the cycles of
# builds waiting on each other (TOOL-dWellOiledMachine-50 S3), the same row reading its copy.
# run_tree_kill_py (TOOL-dDeclaredLoop-42 S4) is the run-gates kit's kill of a timed-out child's tree
# and its reap; the run-gates regenerator, the loop kit's witness re-run and the process-monitor kit's
# census.py are among the files that carry it inline.
# run_bounded_py (TOOL-dFurnishedOrders-39 S1) is the file-backed runner a descendant holding stdout cannot
# outlast, which kills its child on any exception out of its wait (TOOL-dFurnishedOrders-46 S17): the run-gates
# kit's regen.py, the roles kit's roles_lib.py, the process-monitor kit's census.py and the memory-tree kit's
# design_lib.py each carry it inline, beside the run_tree_kill_py block whose function it calls.
# guarded_write_py (TOOL-dDeclaredLoop-2 S5) is the guarded write, extracted at its second instance:
# the owner's terminal proof, standard error a terminal, and the write-then-record that puts a target's
# prior bytes back when its record is refused; the playbook kit's instruction command and the loop kit's
# policy command each carry it inline.
# read_open_py (TOOL-aLightenedLoop-3 S3) is the `open` audit event's read filter: the policy kit's
# guard trace and the spec-token checker's input record each carry it inline, both copy-installed.
# refuse_wrong_shell (TOOL-dWitnessedBar-27 S1) is the wrong-shell refusal every entry point that
# carries the resolve_python block carries directly after it; a sourcer of resolve-python.sh sources the
# canonical instead, and the coverage arm below the loop holds the population to one shape or the other.
# legacy_ledger_py (TOOL-dWitnessedBar-13 S8) is the baseline ledger factory: the memory-tree kit's
# copy, which the row-keyed merge driver reads a ledger's header through, and the gate-lint kit's copy,
# which its two count-ratchet adapters read through. gate-lint requires no kit, so it also carries a
# coverage_join.py shaped as memory-tree's, whose coverage_join, remote_ladder_py and compare_base_py
# blocks the existing rows above find by their markers, and a resolve_kit_dir block beside the factory's,
# through which `seed` finds the policy kit (TOOL-dWitnessedBar-15); part 2o below holds the canonical's CLI.
# Each kit copy also carries a resolve_bash_py block, through which a seed argv's `bash` head resolves
# (TOOL-dWitnessedBar-51 S32), and the row of that name reads it.
# acceptance_reader (TOOL-dWitnessedBar-51 S19) is the spec-token checker's own reader, a canonical in
# a tool file as kickoff_region's is: the acceptance section by heading text and its backticked tokens,
# which the unattended kit's fix_keeps.py carries. arm_walk (S20) is the Gates section by heading text
# and its `New arm:` walk, canonical in the memory-tree kit's design_lib.py, which the checker binds
# (TOOL-dWellOiledMachine-97 S15) and the same kit's seen_red.py carries inline. hold_predicate
# (S21) is the run-gates kit's hold predicate, `held_halves.py#test_held`, which drift-audit's
# drift_report.py carries because that kit cannot import run-gates.
# selection_row (TOOL-dWitnessedBar-62 S17) is the runner's selection-row reader, `verdict_flow.py#read_selection`
# with the source and mode tuples it reads, which drift_report.py carries so its gate-health bar holds
# exactly the legs the runner holds.
# gov_ref_sh (TOOL-dPlacedRequest-11 S1, S2) is the one compare-and-swap writer of a governance ref
# and its parented commit: the unattended driver's claim write and post-merge's bar-red ref each carry
# it inline, and part 2p below holds the canonical to its failed-build contract. The runtime kit's
# bindings.sh carries it with the gov_feed_sh and health_log_sh blocks its success exit calls, and the
# resolve_python and refuse_wrong_shell blocks, to write each act's binding (TOOL-dWellOiledMachine-39 S9).
# launcher_owner_sh (TOOL-aTetheredBrood-5 S1) is a launcher's registration as an owner: the lander, the pre-push hook and post-merge each carry it inline.
# extract_code (TOOL-dTotalRecall-13 S3) is the shared extraction primitive: the definition extractors,
# their tokenizers, the state reader, the map's identifier lexer and the range extractor
# (TOOL-dTotalRecall-8). The lexicon kit's, the codebase-map kit's, the playbook kit's and the
# memory-tree kit's extract_code.py are each that block whole, beside a comment header of their own; the
# memory-tree copy (TOOL-dLinkedLibrary-4 S3) is the lexer `annotations.py` scans comments through, and
# part 2t below holds the canonical's comment half to its behaviour. tag_re (S2) is the tag grammar's
# three lines, the playbook kit's tag_index.py and the memory-tree kit's annotations.py each carrying them
# inline, since neither kit imports the other. invocation_segments
# (TOOL-dTotalRecall-8 S5) is a shell command split into segments and the word each one runs: runlog's
# extract.py, its first reader, and the playbook kit's code_record.py each carry it inline.
# slug_legacy_py and slug_legacy_sh (TOOL-dTotalRecall-5 S8) are the slug grammar's legacy shape, one
# constant per language, canonical in the memory-tree kit's id_grammar.py and hygiene script: a reader
# in a kit that does not require memory-tree carries it inline for the tree where that kit is absent,
# runlog_lib.py and branch_reconcile.py the Python one, run-gates.sh, push-main.sh and the workflows
# kit's renderer the shell one. The two Python copies sit beside a resolve_kit_dir block, which the
# row of that name finds by its marker.
# pin_hash_py (TOOL-dLinkedLibrary-52 S17) is the one pin normaliser, `derive_pin_hash`, canonical in the
# memory-tree kit's design_lib.py: the playbook kit's instruction_units.py carries it inline for its
# paragraph key, since that kit imports no sibling.
# extract_route_units_js and card_file_rel_js (KICK-dKeptSession-62 S20, S21) are the card's route
# reader and the card file's path, canonical in the hooks kit's scratch-guard.js: the unattended kit's
# mail-notice.js carries both inline, never its readCard, which spawns a bash (KICK-dKeptSession-44 S9).
# history_store_py and history_store_sh (TOOL-dQuietDisk-1 S10) are the history verdict store and its
# `cat-file --batch` reader, and their bash face: the unattended kit's and the memory-tree kit's
# history_store.py are the module whole, and the unattended kit's lib-unattended.sh carries the face.
# template_cache_sh (TOOL-dQuietDisk-7 S6) is the suite template cache's bash face, which the shared
# self-test harness lib-selftest.sh carries inline, so a copy-installed suite can carry it too.
# remove_tree_py, owned_work_py and owned_tempdir_py (TOOL-dQuietDisk-9 S1, S2) are the tree removal that
# clears git's read-only objects, the owned-root walk, and a Python suite's owned and swept temp root,
# each canonical in owned_scratch.py; every file that removes a scratch tree carries the first inline,
# the template cache the first two, and each Python suite entry point all three. owned_work_sh (S4) is
# the bar's owner record and dead-owner sweep, which both run-gates runners carry inline.
# check_suite_grant (TOOL-aWarnedSuite-1) is the refusal block every slow shell suite and the three
# runners that launch one carry inline; suite_grant_py (TOOL-aWarnedSuite-2 S3) is its Python twin,
# carried by every slow Python suite, and part 2r below holds the two canonicals to one answer. Its stem
# does not begin `check_suite_grant`: the copy grep matches a stem by prefix.
# journal_grammar_py and redaction_py (TOOL-dWellOiledMachine-16 S1, S2) are the journal grammar and the
# redactor, canonical in the runtime kit's journal.py and redaction.py as mempause_sh's is a kit file:
# runlog_lib.py carries both inline, because the runlog kit installs without the runtime kit.
# node_home_py (TOOL-dWellOiledMachine-61 S1) is a per-user state directory outside every repository
# and the node home, extracted at its second instance: runlog's extract.py, whose store it resolves,
# and the runtime kit's profile.py, whose profile.toml lives in the node home, each carry it inline.
# timeline_py and session_glob_py (TOOL-dWellOiledMachine-34 S4, S2) are the one timeline engine,
# canonical in the runtime kit's trace.py and carried by runlog's model.py, whose run model sorts through
# it, and the transcript glob, canonical in runlog's extract.py and carried by trace.py: neither kit
# imports the other, the runlog kit being copy-installed and the runtime kit importing no sibling kit.
# derive_rel_path (TOOL-dBridgedDrive-1 S2) is a path relative to a root, absolute between two Windows
# drives: one file of each kit that needs it carries it, the drift-audit adopter inside a `-c` program,
# and part 2u below holds the canonical and its callers to their answers.
#
# EVERY BLOCK IN A FILE IS GRADED, not the first (TOOL-aRepatriatedFork-47 S5). `blk` takes the
# block's ordinal: the extractor used to stop at the first closing marker, so a second copy in one
# file — `run-selftests.sh` carries two, one per embedded program — was never compared at all.
# A JavaScript copy opens `// >>> ` (TOOL-dWitnessedBar-26 S4), so both read that marker beside `# >>> `.
# The k-th block is the marker-region factory's `print_block` (TOOL-dLinkedLibrary-18 S5), sourced from
# region.sh beside this file: the open line IS `<leader> >>> <stem>` or that, a space and a label, so a
# stem that merely prefixes another is not read as its block. The `# ` leader is tried first.
. "$HERE/region.sh" || { echo "FAIL the marker-region factory region.sh beside this suite does not source"; exit 2; }
blk() {
  local _b
  _b=$(print_block "# >>> $1" "# <<< $1" "${3:-1}" "$2")
  [ -n "$_b" ] || _b=$(print_block "// >>> $1" "// <<< $1" "${3:-1}" "$2")
  printf '%s\n' "${_b//$'\r'/}"
}
pyhosts=""
while IFS='|' read -r stem canon excl; do
  [ -n "$stem" ] || continue
  want=$(blk "$stem" "$canon")
  [ -n "$want" ] || bad "the canonical block for '$stem' is missing from $canon"; ok
  case $canon in *.py) pyhosts+="$stem|${canon#"$ROOT"/}"$'\n' ;; esac
  copies=$(cd "$ROOT" && git grep -l -E "^(# |// )>>> $stem" -- '*.sh' '*.py' '*.js' '.githooks/*' WIRE-INTO-PROJECT.md | grep -v "^$excl" || true)
  # NON-EMPTY POPULATION IS ITS OWN ARM, per row. A row whose copies all disappeared would otherwise
  # pass by judging nothing, which is the vacuity this whole file refuses.
  [ -n "$copies" ] || bad "no inline copy of '$stem' found — this row would be judging an empty population"; ok
  while IFS= read -r rel; do
    [ -n "$rel" ] || continue
    # every host of a row whose canonical is Python, the hosts outside `*.py` too (TOOL-dLinkedLibrary-86 S24)
    if [[ $rel == *.py || $canon == *.py ]]; then pyhosts+="$stem|$rel"$'\n'; fi
    nblk=$(grep -cE "^(# |// )>>> $stem" "$ROOT/$rel")
    k=1
    while [ "$k" -le "$nblk" ]; do
      if [ "$(blk "$stem" "$ROOT/$rel" "$k")" != "$want" ]; then
        bad "inline copy of '$stem' drifted from $canon: $rel (block $k of $nblk)"
      fi
      ok; k=$((k+1))
    done
  done <<<"$copies"
done <<<"$PARITY_ROWS"

# THE FREE-NAME READ (TOOL-dLinkedLibrary-80 S11). Byte parity holds a copy to its canonical, but a
# Python block also reads names its host must bind: a copy carried into a host that lacks one of its
# imports compiles, passes the compare above, and raises NameError only when the block runs. For every
# `*.py` file the loop above read a block of, the canonical included, Python's `symtable` reads each
# block and names any name the block references at global scope that neither the block binds, the host
# binds at module level, nor `builtins` holds, with its row and file. Every host outside `*.py` of a row
# whose canonical is `*.py` is read too, each block as its own host, `builtins` its only other binder
# (TOOL-dLinkedLibrary-86 S24, S25): such a block binds every name it reads itself, and the program
# around it, a heredoc, a `-c` argument or a fenced block, is not read. A host with a star import is
# named, never passed, and a read of no block is its own red. IMPLICIT is the names the compiler itself
# makes for a module holding an annotated assignment, read from a one-line probe module at every run, so
# no name is typed here (TOOL-dSteadyBar-8 S1). WHAT THIS DOES NOT CHECK: a name bound at
# run time through `globals()` or `setattr`, nor that the name the host binds is the one the block means.
fn_out=$(cd "$ROOT" && "$REALPY" -I -c 'import ast, builtins, symtable, sys
def read_bindings(t):
    return {s.get_name() for s in t.get_symbols() if s.is_assigned() or s.is_imported() or s.is_namespace()}
def derive_free_names(t, top):
    out = set()
    for s in t.get_symbols():
        if s.is_referenced() and (s.is_global() or t is top and not (s.is_assigned() or s.is_imported())):
            out.add(s.get_name())
    for c in t.get_children():
        out |= derive_free_names(c, top)
    return out
def extract_blocks(text, stem):
    o, c, cur, res = "# >>> " + stem, "# <<< " + stem, None, []
    for ln in text.splitlines():
        if cur is None and (ln == o or ln.startswith(o + " ")):
            cur = []
        elif cur is not None and (ln == c or ln.startswith(c + " ")):
            res.append("\n".join(cur) + "\n"); cur = None
        elif cur is not None:
            cur.append(ln)
    return res
_t = symtable.symtable("_x: _y = 0\n", "probe", "exec")
IMPLICIT = derive_free_names(_t, _t) - read_bindings(_t) - {"_y"}
n = 0
for row in sys.stdin.read().splitlines():
    if not row:
        continue
    stem, path = row.split("|", 1)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    have, by = set(dir(builtins)) | IMPLICIT, "the block nor builtins"   # a host outside *.py: the block is its own host
    if path.endswith(".py"):
        try:
            host = symtable.symtable(text, path, "exec")
            star = any(isinstance(x, ast.ImportFrom) and any(a.name == "*" for a in x.names) for x in ast.walk(ast.parse(text, path)))
        except SyntaxError as e:
            print(f"{stem} {path}: the host does not compile ({e.msg})"); continue
        if star:
            print(f"{stem} {path}: a star import binds names no read can name"); continue
        have, by = have | read_bindings(host) | {"__file__"}, "the block, the host at module level, nor builtins"
    for k, b in enumerate(extract_blocks(text, stem), 1):
        n += 1
        try:
            t = symtable.symtable(b, f"{path} block {k}", "exec")
        except SyntaxError as e:
            print(f"{stem} {path} block {k}: does not compile ({e.msg})"); continue
        for name in sorted(derive_free_names(t, t) - read_bindings(t) - have):
            print(f"{stem} {path} block {k}: {name} is bound neither by {by}")
if not n:
    print("no Python block read: the free-name read would be judging an empty population")' 2>&1 <<<"$pyhosts"); rc=$?
fn_out=${fn_out//$'\r'/}
{ [ "$rc" = 0 ] && [ -z "$fn_out" ]; } || bad "the free-name read over every Python copy of a parity row: rc=$rc $fn_out"; ok

# THE BASH SCRUB'S NAMES ARE GIT_ENV_LEAKS (TOOL-dQuietDisk-36 S5). template_cache_sh's
# remove_git_env_leaks unsets a list the Python canonical also spells, in a second language, and the
# parity row above carries the bash list to its copies but compares it with nothing. This holds the
# quoted GIT_ names of the canonical git_env_leaks_py block, member for member and in order, to the
# GIT_ names in the body of remove_git_env_leaks in the canonical template-cache.sh; an empty list on
# either side is a break, never a match. WHAT THIS DOES NOT CHECK: a copy's list, which the row reads.
gel_py=$(blk git_env_leaks_py "$ROOT/$KIT_REL/git_env_leaks.py" | grep -oE '"GIT_[A-Z_]+"' | tr -d '"')
gel_sh=$(awk '/^remove_git_env_leaks\(\) \{/{f=1; next} f && /^}/{exit} f' "$ROOT/$KIT_REL/template-cache.sh" \
  | tr -d '\r' | grep -oE 'GIT_[A-Z_]+')
{ [ -n "$gel_py" ] && [ -n "$gel_sh" ] && [ "$gel_py" = "$gel_sh" ]; } \
  || bad "remove_git_env_leaks in $KIT_REL/template-cache.sh unsets '${gel_sh//$'\n'/ }', not GIT_ENV_LEAKS of $KIT_REL/git_env_leaks.py '${gel_py//$'\n'/ }'"; ok

# THE PYTHON SWEEP'S PREDICATE, BY ITS SURVIVORS (TOOL-dQuietDisk-37 S3, the review's M2). A child
# program imports the canonical owned_scratch.py, plants six gate-work roots under a scratch ambient
# and calls scan_dead_scratch once: a live `py:` owner of the common dir, a dead one, a dead one of
# another existing directory, a dead ORPHAN whose absolute common dir does not exist, a dead one with
# a relative common dir, and a dead bash owner with no `py:`. The dead pid is a child it started and
# waited for. It writes the survivors and its stderr to a file, so a widened predicate reds by name:
# the `py:` test dropped sweeps bash-owned, the `isdir` test dead-other, the `isabs` test relative.
# WHAT THIS DOES NOT CHECK: init_owned_tempdir's root-making branch, unreachable inside a bar.
SW="$TMP/sweep"; mkdir -p "$SW/amb"
( cd "$SW" && "$REALPY" -I -c 'import contextlib, io, os, subprocess, sys
sys.path.insert(0, sys.argv[1])
import owned_scratch
amb, out = sys.argv[2], sys.argv[3]
common, other = os.path.join(amb, "common"), os.path.join(amb, "other")
os.mkdir(common); os.mkdir(other)
child = subprocess.Popen([sys.executable, "-c", "pass"]); child.wait()
rows = {"live": f"py:{os.getpid()}\t{common}", "dead-same": f"py:{child.pid}\t{common}",
        "dead-other": f"py:{child.pid}\t{other}", "orphan": f"py:{child.pid}\t" + os.path.join(amb, "gone", ".git"),
        "relative": f"py:{child.pid}\trel/.git", "bash-owned": f"{child.pid}\t{common}"}
for name, line in rows.items():
    os.mkdir(os.path.join(amb, "gate-work." + name))
    with open(os.path.join(amb, "gate-work." + name, "owner"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\t0\n")
said = io.StringIO()
with contextlib.redirect_stderr(said):
    owned_scratch.scan_dead_scratch(amb, common)
with open(out, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("kept " + " ".join(sorted(n[len("gate-work."):] for n in os.listdir(amb) if n.startswith("gate-work."))) + "\n")
    fh.write(said.getvalue())' "$HERE" "$SW/amb" "$SW/out" ) >/dev/null 2>&1
[ "$(head -1 "$SW/out" 2>/dev/null)" = "kept bash-owned dead-other live relative" ] \
  || bad "scan_dead_scratch kept '$(head -1 "$SW/out" 2>/dev/null)', not exactly the live, dead-other, relative and bash-owned roots"; ok
sw_lines=$(grep '^owned-scratch: sweeping ' "$SW/out" 2>/dev/null)
{ [ "$(printf '%s\n' "$sw_lines" | grep -c .)" = 2 ] && grep -q 'gate-work\.dead-same$' <<<"$sw_lines" \
    && grep -q 'gate-work\.orphan$' <<<"$sw_lines"; } \
  || bad "scan_dead_scratch did not say exactly two sweeping lines naming dead-same and orphan: ${sw_lines:-<none>}"; ok

# THE WRONG-SHELL REFUSAL'S COVERAGE, BOTH WAYS (TOOL-dWitnessedBar-27 S5). The parity row above holds
# every inline `refuse_wrong_shell` block to its canonical; this holds the population to the refusal,
# over sets re-derived at every run from the tracked shell files outside the memory tree, each break
# naming its file: (1) every inline member, a `# >>> resolve_python` carrier less the library, carries
# the block and a `refuse_wrong_shell || exit 2` line outside it; (2) every carrier of the block, less
# its canonical, is a member of the population `derive_rws_population` derives (TOOL-dWitnessedBar-50
# S1), so the commit hook's inline block, which sits beside no resolve_python block, is admitted;
# (3) every file sourcing `refuse-wrong-shell.sh` carries the line; (4) every file carrying the line
# carries the block or that source, and the library carries neither. Each of the five sets must be
# non-empty, so an empty population reds. Then `refuse-wrong-shell.sh --coverage` holds that derived
# population, a file sourcing `resolve-python.sh` through a path it derives included, to the block or
# the source and the call, less its named exclusions, each of which must carry its reason, and the call
# before the first top-level `resolve_python` call (TOOL-dWitnessedBar-51, the order arm below). WHAT
# THIS DOES NOT CHECK: that a named exclusion is still selected by the predicate; and a fixture's copy set.
scan_rws_coverage() {  # <repo root> <library rel> <canonical rel> -> one line per break, then the counts
  local root=$1 lib=$2 rws=$3 f
  local -A inl=() blk=() src=() call=() pop=()
  local ps=('*.sh' '.githooks/*' ':!memory/')
  while IFS= read -r f; do [ -n "$f" ] && pop[$f]=1; done < <(derive_rws_population "$root" "$lib")
  while IFS= read -r f; do [ -n "$f" ] && [ "$f" != "$lib" ] && inl[$f]=1; done \
    < <(cd "$root" && git grep -l '^# >>> resolve_python' -- "${ps[@]}")
  while IFS= read -r f; do [ -n "$f" ] && [ "$f" != "$rws" ] && blk[$f]=1; done \
    < <(cd "$root" && git grep -l '^# >>> refuse_wrong_shell' -- "${ps[@]}")
  while IFS= read -r f; do [ -n "$f" ] && src[$f]=1; done \
    < <(cd "$root" && git grep -l -E '^[[:space:]]*(\.|source)[[:space:]]+[^[:space:]]*refuse-wrong-shell\.sh' -- "${ps[@]}")
  while IFS= read -r f; do [ -n "$f" ] && call[$f]=1; done \
    < <(cd "$root" && git grep -l -E '^[[:space:]]*refuse_wrong_shell \|\| exit 2[[:space:]]*$' -- "${ps[@]}")
  for f in "${!inl[@]}"; do
    [ -n "${blk[$f]:-}" ] || echo "(1) $f resolves python and carries no refuse_wrong_shell block"
    [ -n "${call[$f]:-}" ] || echo "(1) $f resolves python and never calls refuse_wrong_shell || exit 2"
  done
  for f in "${!blk[@]}"; do
    [ -n "${pop[$f]:-}" ] || echo "(2) $f carries a refuse_wrong_shell block and is no member of the derived population"
  done
  for f in "${!src[@]}"; do
    [ -n "${call[$f]:-}" ] || echo "(3) $f sources refuse-wrong-shell.sh and never calls refuse_wrong_shell || exit 2"
  done
  for f in "${!call[@]}"; do
    [ -n "${blk[$f]:-}${src[$f]:-}" ] || [ "$f" = "$rws" ] \
      || echo "(4) $f calls refuse_wrong_shell and neither carries the block nor sources refuse-wrong-shell.sh"
  done
  [ -z "$(cd "$root" && git grep -l -e '^# >>> refuse_wrong_shell' -e 'refuse_wrong_shell || exit 2' -- "$lib")" ] \
    || echo "(4) $lib, only ever sourced, carries the refuse_wrong_shell block or its call"
  echo "counts ${#inl[@]} ${#blk[@]} ${#src[@]} ${#call[@]} ${#pop[@]}"
}
rws_out=$(scan_rws_coverage "$ROOT" "$KIT_REL/resolve-python.sh" "$KIT_REL/refuse-wrong-shell.sh")
read -r _ rws_ni rws_nb rws_ns rws_nc rws_np <<<"$(tail -n 1 <<<"$rws_out")"
echo "resolve-python.test: refuse_wrong_shell coverage over $rws_ni inline members, $rws_np derived"
{ [ "${rws_ni:-0}" -gt 0 ] && [ "${rws_nb:-0}" -gt 0 ] && [ "${rws_ns:-0}" -gt 0 ] && [ "${rws_nc:-0}" -gt 0 ] && [ "${rws_np:-0}" -gt 0 ]; } \
  || bad "the refuse_wrong_shell coverage judged an empty set (inline, block, source, call, derived): ${rws_ni:-} ${rws_nb:-} ${rws_ns:-} ${rws_nc:-} ${rws_np:-}"; ok
rws_breaks=$(sed '$d' <<<"$rws_out" | sort)
[ -z "$rws_breaks" ] || bad "the refuse_wrong_shell coverage broke:${rws_breaks//$'\n'/; }"; ok
rws_cov=$(bash "$HERE/refuse-wrong-shell.sh" --coverage 2>&1) \
  || bad "refuse-wrong-shell.sh --coverage broke over the derived population:${rws_cov//$'\n'/; }"; ok
grep -q '^refuse_wrong_shell coverage: [1-9][0-9]* members' <<<"$rws_cov" \
  || bad "refuse-wrong-shell.sh --coverage printed no non-zero member count: ${rws_cov%%$'\n'*}"; ok
# THE ORDER (TOOL-dWitnessedBar-51 S29, AC25): a scratch repository whose two members source the resolver
# and the refusal, one calling `refuse_wrong_shell || exit 2` before its first `resolve_python` call and
# one after it; `--coverage` there exits 1 naming the late one alone, and a call inside a function body
# defined above the refusal is no call where it stands. RED where the order is not read: exit 0.
rwo_t=tools  # the fixture tree's tool root, named once
RWO="$TMP/rws-order"; mkdir -p "$RWO/$rwo_t/lib" "$RWO/$rwo_t/x" "$RWO/$rwo_t/unattended"
cp "$HERE/refuse-wrong-shell.sh" "$HERE/resolve-python.sh" "$RWO/$rwo_t/lib/"
for rwo_f in lib-unattended.sh pass-tree.sh pass-tree.test.sh; do : > "$RWO/$rwo_t/unattended/$rwo_f"; done
rwo_head='#!/usr/bin/env bash
HERE=$(cd "$(dirname "$0")/../lib" && pwd)
. "$HERE/resolve-python.sh"
. "$HERE/refuse-wrong-shell.sh"'
printf '%s\nlate_py() {\n  py=$(resolve_python)\n}\nrefuse_wrong_shell || exit 2\npy=$(resolve_python)\n' "$rwo_head" > "$RWO/$rwo_t/x/early.sh"
printf '%s\npy=$(resolve_python)\nrefuse_wrong_shell || exit 2\n' "$rwo_head" > "$RWO/$rwo_t/x/late.sh"
# TOOL-dWitnessedBar-57 AC1 AC2: `indent.sh` calls resolve_python indented under `if` and never refuses,
# so it is a member the arm names; `stub.sh` holds an indented stub definition alone, so it is none.
# RED where the call is read at column 0 alone (indent.sh unnamed), or a definition reads as a call.
printf '%s\nif [ -n "${X:-}" ]; then\n  resolve_python >/dev/null\nfi\n' "$rwo_head" > "$RWO/$rwo_t/x/indent.sh"
printf '  resolve_python() { echo bash; }\n' > "$RWO/$rwo_t/x/stub.sh"
# TOOL-dWitnessedBar-62 AC17 (S26): one file per call spelling unit 57's contexts missed, none refusing,
# so each is a member the arm names; `hashed.sh` spells the name only after a `#`, so it is none. The
# name is spelled through `rwo_rp` so this suite's own lines hold no call. RED where the call reader
# misses `elif`, `while`, a group, a backtick or `$(` and whitespace (that member unnamed), or reads a
# commented spelling as a call.
rwo_rp=resolve_python
printf 'if false; then :\nelif %s >/dev/null; then :\nfi\n' "$rwo_rp" > "$RWO/$rwo_t/x/elif.sh"
printf 'while %s >/dev/null; do break; done\n' "$rwo_rp" > "$RWO/$rwo_t/x/while.sh"
printf 'py=$( %s )\n' "$rwo_rp" > "$RWO/$rwo_t/x/dollar.sh"
printf 'py=`%s`\n' "$rwo_rp" > "$RWO/$rwo_t/x/backtick.sh"
printf '{ %s; } >/dev/null\n' "$rwo_rp" > "$RWO/$rwo_t/x/group.sh"
printf '# %s\n: # then %s\n' "$rwo_rp" "$rwo_rp" > "$RWO/$rwo_t/x/hashed.sh"
(cd "$RWO" && git init -q && git add -A) || bad "the wrong-shell order fixture could not be staged"; ok
rwo_out=$(cd "$RWO" && bash "$rwo_t/${HERE##*/}/refuse-wrong-shell.sh" --coverage 2>&1); rwo_rc=$?
{ [ "$rwo_rc" = 1 ] && grep -q '^BREAK tools/x/late.sh refuses only after it resolved python' <<<"$rwo_out" \
  && ! grep -q 'early.sh' <<<"$rwo_out"; } \
  || bad "refuse-wrong-shell.sh --coverage did not red the member refusing after its resolve_python call alone (rc $rwo_rc):${rwo_out//$'\n'/; }"; ok
grep -q '^BREAK tools/x/indent.sh never calls refuse_wrong_shell' <<<"$rwo_out" \
  || bad "57 AC1: refuse-wrong-shell.sh --coverage did not name the member whose call is indented under if:${rwo_out//$'\n'/; }"; ok
! grep -q 'stub.sh' <<<"$rwo_out" \
  || bad "57 AC2: refuse-wrong-shell.sh --coverage read an indented resolve_python() stub as a call:${rwo_out//$'\n'/; }"; ok
grep -q "^  dropped: $rwo_t/${HERE##*/}/resolve-python.sh (TOOL-dWitnessedBar-27's listed member the predicate excludes: " <<<"$rwo_out" \
  || bad "57 AC3: refuse-wrong-shell.sh --coverage did not name resolve-python.sh dropped with its reason:${rwo_out//$'\n'/; }"; ok
for rwo_f in elif while dollar backtick group; do
  grep -q "^BREAK tools/x/$rwo_f.sh never calls refuse_wrong_shell" <<<"$rwo_out" \
    || bad "62 AC17: refuse-wrong-shell.sh --coverage did not read the $rwo_f.sh call as a member's:${rwo_out//$'\n'/; }"; ok
done
! grep -q 'hashed.sh' <<<"$rwo_out" \
  || bad "62 AC17: refuse-wrong-shell.sh --coverage read a spelling after a # as a call:${rwo_out//$'\n'/; }"; ok
# TOOL-dWitnessedBar-57 AC6: the memory-tree kit carries the resolve_bash_py block once, in tree_lib.py,
# and row_grammar.py and corpus_ids.py import its scan_bash from there. RED where either keeps a copy.
rbm_d="$ROOT/${PFX}memory-tree"
rbm_n=$(for rbm_f in tree_lib row_grammar corpus_ids; do grep -c '^# >>> resolve_bash_py' "$rbm_d/$rbm_f.py"; done | tr -d '\r' | tr '\n' ' ')
[ "$rbm_n" = "1 0 0 " ] \
  || bad "57 AC6: the resolve_bash_py block is not carried once in tree_lib.py alone (tree_lib, row_grammar, corpus_ids: $rbm_n)"; ok
for rbm_f in row_grammar corpus_ids; do
  grep -qE '^from tree_lib import scan_bash( |$)' "$rbm_d/$rbm_f.py" \
    || bad "57 AC6: $rbm_f.py does not import scan_bash from tree_lib"; ok
done

# ---- 2a. EVERY gov_feed_sh COPY RUNS ALONE (TOOL-dPlacedRequest-38 S1, S2) -------------------------
# Parity holds each copy byte-identical to the canonical; a byte-identical copy still dies in a carrier
# that lacks a name its body reads. So every file carrying the block, the canonical included, has its
# cut sourced after the `health_log_sh` cut THAT CARRIER REACHES (TOOL-dPlacedRequest-49 S8): its own
# inline block, else the block in the one sibling it sources by a column-0 `. "$KIT_DIR/<name>"` line,
# as the driver sources `lib-unattended.sh`, and for the canonical `gov-feed.sh` the canonical
# `health-log.sh` beside it; a carrier with none prints `<file>: no health_log_sh beside gov_feed_sh`.
# The two cuts run in an empty environment under `set -u`, inside a scratch repository whose commit
# touches a file under its memory root: a fresh take of `gov-feed.lock` and its release, the break of
# a planted stale lock and its release, one `add_feed_event` of that commit and one `add_record_events`
# of it (TOOL-dTotalRecall-24 S9). A call that exits non-zero, `unbound variable` or
# `command not found` on stderr (a `$( )` dies alone and its caller runs on), or a lock directory left
# behind prints `<file>: <first stderr line>`; and each append must grow the scratch common dir's
# `gov-feed.log` by one line, else `<file>: add_feed_event appended <n> lines` (S20) or
# `<file>: add_record_events appended <n> lines`, since a `feed: NOTE` line exits 0. An empty population is its own red (S2), and the population is read with
# the parity loop's pathspec, the canonical kept in it (S32), so no record carrying the marker joins.
# WHAT THIS DOES NOT CHECK: a name the block reads only on a path the five calls do not take, such as
# the guard-cleared branch; carrier code outside the block; a sibling sourced by any other spelling.
read_feed_carriers() { # -> every tracked file under the parity loop's pathspec carrying the gov_feed_sh block, one per line
  git grep -l '^# >>> gov_feed_sh' -- '*.sh' '*.py' '.githooks/*' WIRE-INTO-PROJECT.md | tr -d '\r'
}
check_feed_copies() { # carrier file… -> `<file>: <first stderr line>` per copy that fails alone, rc 1; none, rc 0
  local f rc e1 hs s n r fc="$TMP/feed-copies" out=""
  [ "$#" -gt 0 ] || { echo "no inline copy of 'gov_feed_sh' found — the carrier arm would be judging an empty population"; return 1; }
  mkdir -p "$fc"
  for f in "$@"; do
    rm -rf "$fc/run"; mkdir -p "$fc/run"
    blk gov_feed_sh "$f" > "$fc/feed.cut"
    hs=""
    if grep -q '^# >>> health_log_sh' "$f"; then hs=$f
    elif [ "$f" -ef "$HERE/gov-feed.sh" ]; then hs=$HERE/health-log.sh
    else
      s=$(awk '/^\. "\$KIT_DIR\/[^"\/]+"[ \t]*$/ { s = $0; sub(/^\. "\$KIT_DIR\//, "", s); sub(/".*$/, "", s); print s; exit }' "$f")
      case "$f" in */*) s="${f%/*}/$s" ;; *) s="./$s" ;; esac
      [ "${s##*/}" = "" ] || ! grep -q '^# >>> health_log_sh' "$s" 2>/dev/null || hs=$s
    fi
    [ -n "$hs" ] || { out="$out$f: no health_log_sh beside gov_feed_sh"$'\n'; continue; }
    blk health_log_sh "$hs" > "$fc/health.cut"
    (unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$fc/run" && git init -q . \
      && git -c user.name=t -c user.email=t@x -c commit.gpgsign=false -c core.hooksPath="$fc/no-hooks" \
         commit -q --no-verify --allow-empty -m feed && mkdir memory && printf 'r\n' > memory/r.md && git add memory/r.md \
      && git -c user.name=t -c user.email=t@x -c commit.gpgsign=false -c core.hooksPath="$fc/no-hooks" \
         commit -q --no-verify -m record) >/dev/null 2>&1 || { out="$out$f: the scratch repository could not be made"$'\n'; continue; }
    (cd "$fc/run" && env -i PATH="$PATH" HOME="$HOME" bash -c 'set -u; . "$1"; . "$2"
      c=$(git rev-parse --path-format=absolute --git-common-dir); c=${c%$'\''\r'\''}
      write_dir_lock "$c/gov-feed.lock" t1 "$NODE_LOCK_BOUND" node || { echo "a fresh take exited $?" >&2; exit 1; }
      remove_dir_lock "$c/gov-feed.lock" t1 || { echo "the fresh release exited $?" >&2; exit 1; }
      mkdir "$c/gov-feed.lock" && printf "%s\n" "$(( EPOCHSECONDS - 1 ))" > "$c/gov-feed.lock/until"
      write_dir_lock "$c/gov-feed.lock" t2 "$NODE_LOCK_BOUND" node || { echo "the stale break exited $?" >&2; exit 1; }
      remove_dir_lock "$c/gov-feed.lock" t2 || { echo "the release after the break exited $?" >&2; exit 1; }
      add_feed_event refs/gov/bar-red "$(git rev-parse HEAD)" || { echo "add_feed_event exited $?" >&2; exit 1; }
      add_record_events refs/heads/main "$(git rev-parse HEAD)" || { echo "add_record_events exited $?" >&2; exit 1; }' \
      _ "$fc/health.cut" "$fc/feed.cut") >/dev/null 2>"$fc/err"; rc=$?
    e1=""; { IFS= read -r e1 < "$fc/err"; } 2>/dev/null || :; e1=${e1%$'\r'}
    if [ "$rc" != 0 ] || grep -qE 'unbound variable|command not found' "$fc/err"; then
      out="$out$f: ${e1:-exited $rc}"$'\n'
    elif [ -e "$fc/run/.git/gov-feed.lock" ] || [ -e "$fc/run/.git/gov-feed.lock.break" ]; then
      out="$out$f: a gov-feed.lock directory remains after the calls"$'\n'
    else
      n=0; r=0; [ ! -f "$fc/run/.git/gov-feed.log" ] || { n=$(grep -c '' "$fc/run/.git/gov-feed.log"); r=$(grep -c $'\trecord\t' "$fc/run/.git/gov-feed.log"); }
      if [ "$((n - r))" != 1 ]; then out="$out$f: add_feed_event appended $((n - r)) lines"$'\n'
      elif [ "$r" != 1 ]; then out="$out$f: add_record_events appended $r lines"$'\n'; fi
    fi
  done
  [ -z "$out" ] && return 0
  printf '%s' "$out"; return 1
}
# A plant is a carrier of its own: the canonical `health_log_sh` cut, then the canonical `gov_feed_sh`
# cut with one line replaced, so the S8 lookup finds its appender inline.
write_feed_plant() { # from line · to line · out file -> the plant written; rc 1 when no line matched
  { blk health_log_sh "$HERE/health-log.sh"
    blk gov_feed_sh "$HERE/gov-feed.sh" | awk -v from="$1" -v to="$2" '$0 == from { $0 = to; hit = 1 } { print } END { exit !hit }'; } > "$3"
}
mapfile -t fc_pop < <(cd "$ROOT" && read_feed_carriers)
fc_got=$(cd "$ROOT" && check_feed_copies "${fc_pop[@]}"); fc_rc=$?
{ [ "$fc_rc" = 0 ] && [ -z "$fc_got" ]; } || bad "a gov_feed_sh copy fails run alone under set -u: ${fc_got//$'\n'/ | }"; ok
# ...and each red FIRES on a plant: the bound reading the driver's REMOTE_BOUND (AC1), the base's bare
# `$ROOT` inside a `$( )` that exits 0, a release through no command, a release that is no call, and
# an empty population (AC3). Each plant reds when its line is not in the canonical, so none is a no-op.
# The two release plants edit the append's EXIT trap, its one release since TOOL-dPlacedRequest-39,
# armed before the take since TOOL-dPlacedRequest-49 S6. TOOL-dPlacedRequest-49 adds three: a carrier
# holding the block with no appender inline and no sibling sourced (AC8), an append that skips quietly
# where `ROOT` is unset, on the line after the trap, so only the line count reds it (AC20), and a
# scratch repository whose Markdown record carries the marker, which the population leaves out (AC32).
fp="$TMP/feed-plants"; mkdir -p "$fp"
write_feed_plant 'NODE_LOCK_BOUND=10' 'NODE_LOCK_BOUND=$(( REMOTE_BOUND + 10 ))' "$fp/bound.sh" || bad "the bound plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/bound.sh"); fc_rc=$?
case "$fc_rc|$fc_got" in "1|$fp/bound.sh: "*"REMOTE_BOUND: unbound variable") ok ;; *) bad "the carrier arm passed a copy whose bound reads REMOTE_BOUND (rc $fc_rc): $fc_got" ;; esac
write_feed_plant '    add_health_event "$(resolve_health_log "${ROOT:-${1%/*}}")" unattended "$4-lock-broken" "$lk"' \
  '    add_health_event "$(resolve_health_log "$ROOT")" unattended "$4-lock-broken" "$lk"' "$fp/root.sh" || bad "the ROOT plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/root.sh"); fc_rc=$?
case "$fc_rc|$fc_got" in "1|$fp/root.sh: "*"ROOT: unbound variable") ok ;; *) bad "the carrier arm passed a copy whose break reads an unset ROOT (rc $fc_rc): $fc_got" ;; esac
fc_rel=$'    trap \'[ -z "$_fl_mine" ] || { [ -s "$d/gov-feed.lock/owner" ] || [ -e "$d/gov-feed.lock.break" ] || rm -rf "$d/gov-feed.lock"; remove_dir_lock "$d/gov-feed.lock" "$tok"; }\' EXIT'
write_feed_plant "$fc_rel" "${fc_rel/remove_dir_lock/release_feed_lock}" "$fp/cmd.sh" || bad "the command plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/cmd.sh"); fc_rc=$?
case "$fc_rc|$fc_got" in "1|$fp/cmd.sh: "*"command not found") ok ;; *) bad "the carrier arm passed a copy that calls no command (rc $fc_rc): $fc_got" ;; esac
write_feed_plant "$fc_rel" '    :' "$fp/held.sh" || bad "the release plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/held.sh"); fc_rc=$?
[ "$fc_rc|$fc_got" = "1|$fp/held.sh: a gov-feed.lock directory remains after the calls" ] || bad "the carrier arm passed a copy that leaves its lock (rc $fc_rc): $fc_got"; ok
blk gov_feed_sh "$HERE/gov-feed.sh" > "$fp/bare.sh"
fc_got=$(check_feed_copies "$fp/bare.sh"); fc_rc=$?
[ "$fc_rc|$fc_got" = "1|$fp/bare.sh: no health_log_sh beside gov_feed_sh" ] || bad "the carrier arm passed a carrier with no appender it reaches (rc $fc_rc): $fc_got"; ok
fc_take='    write_dir_lock_wait "$d/gov-feed.lock" "$tok" "$NODE_LOCK_BOUND" node 5 || exit 3'
write_feed_plant "$fc_take" "    [ -n \"\${ROOT:-}\" ] || exit 0; ${fc_take#    }" "$fp/rootless.sh" || bad "the ROOT-skip plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/rootless.sh"); fc_rc=$?
[ "$fc_rc|$fc_got" = "1|$fp/rootless.sh: add_feed_event appended 0 lines" ] || bad "the carrier arm passed a copy whose append never writes (rc $fc_rc): $fc_got"; ok
# TOOL-dTotalRecall-24 AC11: the record path's root read reaching for a name no carrier sets, read only
# where the scratch repository declares no root, so only the record call can red it.
write_feed_plant '  [ -n "$v" ] || v=memory' '  [ -n "$v" ] || v=$MEMORY_ROOT' "$fp/record.sh" || bad "the record plant matched no line of the canonical gov_feed_sh"; ok
fc_got=$(check_feed_copies "$fp/record.sh"); fc_rc=$?
case "$fc_rc|$fc_got" in "1|$fp/record.sh: "*"MEMORY_ROOT: unbound variable") ok ;; *) bad "the carrier arm passed a copy whose record path reads an unset MEMORY_ROOT (rc $fc_rc): $fc_got" ;; esac
mkdir -p "$fp/pop" && printf '# >>> gov_feed_sh\n' > "$fp/pop/a.sh" && printf '# >>> gov_feed_sh\n' > "$fp/pop/notes.md"
fc_got=$(unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$fp/pop" && git init -q . && git add a.sh notes.md && read_feed_carriers)
[ "$fc_got" = a.sh ] || bad "the carrier population read a Markdown record carrying the marker: ${fc_got//$'\n'/ | }"; ok
fc_got=$(check_feed_copies); fc_rc=$?
case "$fc_rc|$fc_got" in "1|no inline copy of 'gov_feed_sh'"*) ok ;; *) bad "the carrier arm read an empty population as a pass (rc $fc_rc): $fc_got" ;; esac
# ...and its two guards: a scratch repository git cannot make, and a plant line in no canonical.
mkdir -p "$fp/nogit" && printf '#!/bin/sh\nexit 1\n' > "$fp/nogit/git" && chmod +x "$fp/nogit/git"
fc_got=$(PATH="$(cd "$fp/nogit" && pwd):$PATH"; check_feed_copies "$fp/bound.sh"); fc_rc=$?   # pwd: a drive-letter path splits PATH on its colon
[ "$fc_rc|$fc_got" = "1|$fp/bound.sh: the scratch repository could not be made" ] || bad "the carrier arm ran a copy with no scratch repository (rc $fc_rc): $fc_got"; ok
write_feed_plant 'no line of the gov_feed_sh block' ':' "$fp/none.sh" && bad "write_feed_plant reported a plant whose line is in no canonical"; ok

# ---- 2b. THE {prefix} CONTRACT, BEHAVIOUR ---------------------------------------------------------
# Parity holds each copy to its canonical; this holds the two canonicals to ONE answer. Both run over
# the contract table of TOOL-aRepatriatedFork-47 §4 and must print its third column, row for row.
PT='{prefix}'
PFX_ROWS="$PT/a/b||a/b
$PT/a/b|.|a/b
$PT||.
$PT/a|tools|tools/a
$PT/a|vendor/gov|vendor/gov/a
x/y|tools|x/y"
pfx_want=$(printf '%s\n' "$PFX_ROWS" | awk -F'|' '{print $3}')
pfx_py=$(printf '%s\n' "$PFX_ROWS" | "$REALPY" -B -c '
import sys
sys.path.insert(0, sys.argv[1])
from resolve_prefix_token import resolve_prefix_token
for line in sys.stdin.read().splitlines():
    s, t, _ = line.split("|")
    print(resolve_prefix_token(s, t))' "$HERE" | tr -d '\r')
pfx_sh=$(printf '%s\n' "$PFX_ROWS" | bash -c '. "$1"; while IFS="|" read -r s t _; do resolve_prefix_sh "$s" "$t"; done' _ "$HERE/kit-rel.sh")
[ "$(printf '%s\n' "$pfx_want" | grep -c .)" = 6 ] || bad "the {prefix} contract table did not read as six rows"; ok
[ "$pfx_py" = "$pfx_want" ] || bad "the Python {prefix} canonical disagrees with the contract table: $(printf '%s' "$pfx_py" | tr '\n' ' ')"; ok
[ "$pfx_sh" = "$pfx_want" ] || bad "the shell {prefix} canonical disagrees with the contract table: $(printf '%s' "$pfx_sh" | tr '\n' ' ')"; ok

# ---- 2c. THE HEALTH LOG, BEHAVIOUR (TOOL-aGraftedHelix-8, TOOL-dWellOiledMachine-34 S8) ------------
# Parity holds each inline copy to its canonical; this holds the two CANONICALS to one grammar-v1 line
# (AC4). Both append to one scratch clone's `<common>/runlog/health.log`, which neither makes ahead of
# the append: the shell one under GOV_ACT, the Python one with neither GOV_ACT nor the session variable.
# Every line must pass the runtime kit's journal grammar (`check_line`), and the runtime kit's read verb
# over the `health` producer must print each one's producer, event, source, key (`act=` the act, else
# `session=none`) and folded detail, a backslash doubled; then each language over both sides of the cap:
# a 499-line log takes one append untrimmed, a 500-line one keeps its newest 250 and then appends. RED
# where a line carries no key, fails the grammar or lands outside `runlog/`. WHAT THIS DOES NOT CHECK:
# any writer's call site, which belongs to the suite of the kit that writes it, nor a refused write's
# NOTE line.
HC="$TMP/hc"; git init -q "$HC"
hl=$(bash -c '. "$1"; resolve_health_log "$2"' _ "$HERE/health-log.sh" "$HC"); hl=${hl%$'\r'}
[ "${hl%/runlog/health.log}" != "$hl" ] || bad "the shell canonical resolves the log outside runlog/: $hl"; ok
GOV_ACT=act-0123456789ab bash -c '. "$1"; add_health_event "$2" check-wiring hookspath-set "$3"' _ "$HERE/health-log.sh" "$hl" $'a\tb\nc'
env -u GOV_ACT -u CLAUDE_CODE_SESSION_ID "$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); import health_log; health_log.add_health_event(health_log.resolve_health_log(sys.argv[2]), "reap", "tree-killed", sys.argv[3])' "$HERE" "$HC" $'c\rd\\e'
[ "$(grep -c . "$hl" 2>/dev/null)" = 2 ] || bad "the two canonicals did not append two lines to one log: $(grep -c . "$hl" 2>/dev/null)"; ok
hc_bad=$("$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); import journal
for n, line in enumerate(open(sys.argv[2], encoding="utf-8").read().split("\n")[:-1], 1):
    why = journal.check_line(line)
    if why:
        print(n, why)' "$ROOT/$RUNTIME_DIR" "$hl" 2>&1)
[ -z "$hc_bad" ] || bad "a health line fails the journal grammar: $hc_bad"; ok
hc_got=$(cd "$HC" && "$REALPY" -B "$ROOT/$RUNTIME_DIR/journal.py" read --producer health 2>&1 | tr -d '\r' | cut -f3- | tr '\t\n' '|;')
[ "$hc_got" = 'p=health|ev=once|class=hookspath-set|source=check-wiring|act=act-0123456789ab|detail=a b c;p=health|ev=once|class=tree-killed|source=reap|session=none|detail=c d\\e;' ] \
  || bad "the canonicals disagree on the producer, event, source, key or folded detail: $hc_got"; ok
for lang in sh py; do
  for start in 499 500; do
    seq 1 "$start" > "$hl"
    case "$lang" in
      sh) bash -c '. "$1"; add_health_event "$2" run-gates retry-passed x' _ "$HERE/health-log.sh" "$hl" ;;
      py) "$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); import health_log; health_log.add_health_event(sys.argv[2], "reap", "tree-killed", "x")' "$HERE" "$hl" ;;
    esac
    case "$start" in 499) want="500 1 8" ;; *) want="251 251 8" ;; esac
    got="$(grep -c . "$hl") $(head -1 "$hl") $(tail -1 "$hl" | awk -F'\t' '{print NF}')"
    [ "$got" = "$want" ] || bad "the $lang appender over a $start-line log left '$got' (lines, first line, last line's fields), not '$want'"; ok
  done
done

# ---- 2d. THE REMOTE LADDER, BEHAVIOUR (TOOL-dLadderedRemote-1) ------------------------------------
# Parity holds each inline copy to its canonical; this holds the two CANONICALS to one truth table,
# refusal text included, over git fixtures whose remotes are named anything but `origin` where the
# row is about that. The ambient GOV_REMOTE and GOV_DEFAULT_BRANCH are cleared per row, so a node that
# exports either cannot make a row pass. WHAT THIS DOES NOT CHECK: any consumer's call site, which is
# the suite of the kit that calls it, nor a remote URL — the ladder never reads one.
build_rr_fixture() { # dir -> a repo on branch `feature` with one empty commit and no remote
  git init -q -b main "$1" && git -C "$1" -c user.email=t@e -c user.name=t commit -q --allow-empty -m x \
    && git -C "$1" checkout -q -b feature
}
add_rr_remote() { # dir name [default] -> the remote configured, its tracking ref at HEAD, and HEAD's symref
  git -C "$1" remote add "$2" "../$2.git" && git -C "$1" update-ref "refs/remotes/$2/${3:-main}" HEAD \
    && git -C "$1" symbolic-ref "refs/remotes/$2/HEAD" "refs/remotes/$2/${3:-main}"
}
RR="$TMP/rr"; mkdir -p "$RR"
build_rr_fixture "$RR/one" && add_rr_remote "$RR/one" incms
build_rr_fixture "$RR/two" && add_rr_remote "$RR/two" incms && add_rr_remote "$RR/two" origin
build_rr_fixture "$RR/up" && add_rr_remote "$RR/up" incms && add_rr_remote "$RR/up" origin trunk && git -C "$RR/up" config branch.feature.remote origin
build_rr_fixture "$RR/none"
build_rr_fixture "$RR/nohead" && git -C "$RR/nohead" remote add r ../r.git
build_rr_fixture "$RR/dot" && add_rr_remote "$RR/dot" incms && git -C "$RR/dot" config branch.feature.remote .
# TOOL-dLadderedRemote-5: the two refusal texts no row graded, then the two names a SHORT ref read
# ambiguously — a tag sharing the branch's name, and a local branch named like the remote's default.
build_rr_fixture "$RR/detached" && add_rr_remote "$RR/detached" incms && add_rr_remote "$RR/detached" origin && git -C "$RR/detached" checkout -q --detach
build_rr_fixture "$RR/badcfg" && add_rr_remote "$RR/badcfg" incms && git -C "$RR/badcfg" config branch.feature.remote zz
build_rr_fixture "$RR/tag" && add_rr_remote "$RR/tag" incms && add_rr_remote "$RR/tag" origin trunk && git -C "$RR/tag" config branch.feature.remote origin && git -C "$RR/tag" tag feature
build_rr_fixture "$RR/ambig" && add_rr_remote "$RR/ambig" incms && git -C "$RR/ambig" branch incms/main
# TOOL-aNamedLanding-1: the declared landing branch. Each fixture's remote points at `main`, whose tracking ref
# holds the file, unless its row is about the pointer; `land` is fetched unless its row is about that. The
# checkout holds no such file, so a reader of the work tree answers `main` on every row that says `land`. The two
# NUL rows are a byte bash drops from what it captures, so a shell that does not count it answers `land`.
add_rr_declaration() { # dir · branch · printf format of the content · [dir] -> the remote's tracking ref of that branch holding the file, or a directory of that name
  local t; t=$(printf "$3" | git -C "$1" hash-object -w --stdin) || return 1
  t=$(printf '100644 blob %s\tlanding-branch\n' "$t" | git -C "$1" mktree) || return 1
  [ -z "${4:-}" ] || t=$(printf '040000 tree %s\tlanding-branch\n' "$t" | git -C "$1" mktree) || return 1
  t=$(printf '040000 tree %s\t.governance\n' "$t" | git -C "$1" mktree) || return 1
  t=$(git -C "$1" -c user.email=t@e -c user.name=t commit-tree -m d -p HEAD "$t") && git -C "$1" update-ref "refs/remotes/incms/$2" "$t"
}
while IFS='|' read -r fx text kind; do
  build_rr_fixture "$RR/$fx" && add_rr_remote "$RR/$fx" incms && git -C "$RR/$fx" update-ref refs/remotes/incms/land HEAD \
    && add_rr_declaration "$RR/$fx" main "$text" "$kind" || bad "the declaration fixture $fx was not built"
done <<<'decl|land\r\n|
nonl|land|
onland|land\n|
third|land\n|
two-lines|land\nmain\n|
empty||
badname|a..b\n|
previous|@{-1}\n|
nul-inside|la\0nd\n|
nul-end|land\0|
dirpath|land\n|dir
untracked|land\n|'
mkdir -p "$RR/decl/sub"
add_rr_declaration "$RR/onland" land 'land\n' && git -C "$RR/onland" symbolic-ref refs/remotes/incms/HEAD refs/remotes/incms/land
add_rr_declaration "$RR/third" land 'third\n' && git -C "$RR/third" update-ref refs/remotes/incms/third HEAD
git -C "$RR/untracked" update-ref -d refs/remotes/incms/land
build_rr_fixture "$RR/unfetched" && git -C "$RR/unfetched" remote add incms ../incms.git && git -C "$RR/unfetched" symbolic-ref refs/remotes/incms/HEAD refs/remotes/incms/main
RR_ROWS="one||incms|main|main|
two|||||cannot choose a remote: GOV_REMOTE is unset, branch feature has no configured remote, and this repository has 2 remotes (incms origin). Name it: export GOV_REMOTE=<remote>.
two|GOV_REMOTE=incms|incms|main|main|
up||origin|trunk|trunk|
one|GOV_REMOTE=nosuch||||GOV_REMOTE names nosuch, which is no remote of this repository (incms). Name one that is: export GOV_REMOTE=<remote>.
none|GOV_DEFAULT_BRANCH=dev||dev||
nohead|GOV_DEFAULT_BRANCH=main|r|main||
dot||incms|main|main|
detached|||||cannot choose a remote: GOV_REMOTE is unset, a detached HEAD has no configured remote, and this repository has 2 remotes (incms origin). Name it: export GOV_REMOTE=<remote>.
badcfg|||||branch.feature.remote names zz, which is no remote of this repository (incms). Name one that is: export GOV_REMOTE=<remote>.
tag||origin|trunk|trunk|
ambig||incms|main|main|
decl||incms|land|land|
nonl||incms|land|land|
onland||incms|land|land|
third||incms|land|land|
decl|GOV_DEFAULT_BRANCH=dev|incms|dev|land|
decl/sub||incms|land|land|
two-lines|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
empty|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
badname|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
previous|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
nul-inside|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
nul-end|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
dirpath|||||.governance/landing-branch at refs/remotes/incms/main does not hold one line naming one branch. A person corrects it on the remote, then this clone fetches.
untracked|||||.governance/landing-branch at refs/remotes/incms/main names land, and this clone holds no refs/remotes/incms/land. Fetch it: git fetch incms +refs/heads/land:refs/remotes/incms/land.
unfetched||incms|main|main|"
rr_k=0
while IFS='|' read -r fx envset want; do
  [ -n "$fx" ] || continue
  rr_k=$((rr_k+1))
  # shellcheck disable=SC2086
  rr_py=$(env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH $envset "$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); from resolve_remote import resolve_remote; print("|".join(resolve_remote(sys.argv[2])))' "$HERE" "$RR/$fx" | tr -d '\r')
  # shellcheck disable=SC2086
  rr_sh=$(cd "$RR/$fx" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH $envset bash -c '. "$1"; resolve_remote_sh; printf "%s|%s|%s|%s\n" "$RR_REMOTE" "$RR_BRANCH" "$RR_OBSERVED" "$RR_WHY"' _ "$HERE/resolve-remote.sh")
  [ "$rr_py" = "$want" ] || bad "remote ladder row $rr_k ($fx ${envset:-no env}): Python printed '$rr_py', the table says '$want'"; ok
  [ "$rr_sh" = "$want" ] || bad "remote ladder row $rr_k ($fx ${envset:-no env}): shell printed '$rr_sh', the table says '$want'"; ok
done <<<"$RR_ROWS"
[ "$rr_k" = 27 ] || bad "the remote ladder table read as $rr_k rows, not 27"; ok
# The parse alone, given a commit's sha from a subdirectory: a commit that holds the file, one that holds none,
# and one this clone lacks, which is never "no file" (TOOL-aNamedLanding-1).
rl_none=$(git -C "$RR/decl" rev-parse HEAD); rl_held=$(git -C "$RR/decl" rev-parse refs/remotes/incms/main)
printf -v rl_gone '%040d' 7; rl_k=0
while read -r rev want; do
  rl_k=$((rl_k+1))
  case $rev in held) rev=$rl_held ;; none) rev=$rl_none ;; *) rev=$rl_gone ;; esac
  want=${want/<rev>/$rev}
  rl_py=$("$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); from resolve_remote import read_landing; print("|".join(read_landing(sys.argv[2], sys.argv[3])))' "$HERE" "$RR/decl/sub" "$rev" | tr -d '\r')
  rl_sh=$(cd "$RR/decl/sub" && bash -c '. "$1"; read_landing_sh "$2"; printf "%s|%s %s\n" "$RR_LANDING" "$RR_WHY" "$?"' _ "$HERE/resolve-remote.sh" "$rev")
  [ "$rl_py" = "$want" ] || bad "read_landing at $rev printed '$rl_py', not '$want'"; ok
  case $want in "|"?*) want="$want 1" ;; *) want="$want 0" ;; esac
  [ "$rl_sh" = "$want" ] || bad "read_landing_sh at $rev printed '$rl_sh', not '$want'"; ok
done <<<'held land|
none |
gone |.governance/landing-branch at <rev> cannot be read in this clone. Fetch that commit first.'
[ "$rl_k" = 3 ] || bad "the parse table read as $rl_k rows, not 3"; ok

# ---- 2e. THE KIT RESOLVER'S RECEIPT JOIN, BEHAVIOUR (TOOL-dRenderedAnchor-2) ----------------------
# Parity holds each inline copy of `resolve_kit_dir` to its canonical; this holds the canonical to the
# six receipt rows of TOOL-dRenderedAnchor-1's section 4 and a seventh, one query each with `here` at
# the tool root `p`. Rows 1 and 2 are held. Row 3 is the one only the join's role term rejects, a
# `merged` row, and row 4 the one only its home term rejects, a `rendered` row from another home's
# template. Row 5, `../out/w.js`, is the one only the `..` term rejects: `absolute()` keeps the `..`,
# so it passes `root in hit.parents`. Row 6 holds the existence test. Row 7 is the one only the
# outside-the-tree term `root in hit.parents` rejects (TOOL-dRenderedAnchor-3 S10): an absolute path
# to a file beside `w.js`, written by the python program in posix form, because a shell `/tmp/...`
# path inside JSON is not converted by MSYS and would name no file on Windows, and the join splits
# `path` on `/` before either term is read. The canonical is imported from beside this file, so a
# staged break of it reaches here. Every name is neutral, home `h`, other home `o`, kit directory
# `k`, because a kit name in a fixture path is an install-prefix hit.
# WHAT THIS DOES NOT CHECK: the probe rungs, which no row reaches, or any copy's call site.
RK="$TMP/rk"; mkdir -p "$RK/.git" "$RK/.governance" "$RK/p/k" "$RK/c" "$TMP/out"
for f in p/k/t.js p/k/u.js c/s.json p/k/v.js; do printf 'x\n' > "$RK/$f"; done
printf 'x\n' > "$TMP/out/w.js"; printf 'x\n' > "$TMP/out/y.js"
printf '%s\n' '{"files": [
 {"role": "rendered", "source": "p/h/t.template.js", "path": "p/k/t.js"},
 {"role": "engine", "source": "p/h/u.js", "path": "p/k/u.js"},
 {"role": "merged", "source": "p/h/s.fragment.json", "path": "c/s.json"},
 {"role": "rendered", "source": "p/o/v.template.js", "path": "p/k/v.js"},
 {"role": "rendered", "source": "p/h/w.template.js", "path": "../out/w.js"},
 {"role": "rendered", "source": "p/h/x.template.js", "path": "p/k/x.js"}]}' > "$RK/.governance/install.json"
rk_got=$("$REALPY" -B -c '
import json, pathlib, sys
sys.path.insert(0, sys.argv[1])
from resolve_kit_dir import resolve_kit_dir
root = pathlib.Path(sys.argv[2]).absolute()
receipt = root / ".governance" / "install.json"
data = json.loads(receipt.read_text(encoding="utf-8"))
data["files"].append({"role": "rendered", "source": "p/h/y.template.js",
                      "path": (root.parent / "out" / "y.js").absolute().as_posix()})
receipt.write_text(json.dumps(data), encoding="utf-8")
for anchor in ("t.js", "u.js", "s.json", "v.js", "w.js", "x.js", "y.js"):
    try:
        print(resolve_kit_dir("h", anchor, root / "p").relative_to(root).as_posix())
    except LookupError:
        print("LookupError")' "$HERE" "$RK" 2>&1 | tr -d '\r')
rk_want=$(printf '%s\n' p/k p/k LookupError LookupError LookupError LookupError LookupError)
mapfile -t rk_rows <<<"$rk_got"; rk_n=0
for rk_l in "${rk_rows[@]}"; do [ -z "$rk_l" ] || rk_n=$((rk_n+1)); done
[ "$rk_n" = 7 ] || bad "the receipt-join table did not read as seven rows: ${rk_got//$'\n'/ }"; ok
[ "$rk_got" = "$rk_want" ] || bad "the canonical resolve_kit_dir disagrees with the receipt-join table, rows 1 to 7: ${rk_got//$'\n'/ }"; ok

# ---- 2f. A TEMPLATE CITATION UNDER A RENDERED ROW, BEHAVIOUR (TOOL-dRenderedAnchor-2) -------------
# `derive_kit_paths` resolves every `{{TOOL_ROOT}}<home>/<file>` citation of the templates it is given
# through its inline `resolve_kit_dir`, so the receipt join decides what every rendered doc citing a
# harness names. The canonical in render-doc.sh, sourced, runs over a fixture whose receipt holds one
# `rendered` row, no `prefix` key and no adopter placeholder, and must print that citation's one line.
# Red on the a60b0c7d block, which printed nothing, so the citation fell through to the plain prefix.
# WHAT THIS DOES NOT CHECK: the adopter-placeholder answers and the prefix line, which no row reaches.
RD="$TMP/rd"; RD_CITE='{{TOOL_ROOT}}h/t.js'
mkdir -p "$RD/.git" "$RD/.governance" "$RD/p/mt" "$RD/p/k"
printf 'x\n' > "$RD/p/k/t.js"
printf 'cites %s here\n' "$RD_CITE" > "$RD/p/mt/x.template.md"
printf '%s\n' '{"files": [{"role": "rendered", "source": "p/h/t.template.js", "path": "p/k/t.js"}]}' \
  > "$RD/.governance/install.json"
rd_got=$(bash -c '. "$1"; derive_kit_paths "$2" "$3/p/mt" "$3/p/mt/x.template.md"' _ "$HERE/render-doc.sh" "$REALPY" "$RD" 2>&1 | tr -d '\r')
[ "$rd_got" = "$RD_CITE"$'\t'"p/k/t.js" ] || bad "derive_kit_paths over one rendered receipt row did not print its citation's one line: '$rd_got'"; ok

# ---- 2g. THE FILTERED APPLY STEP, BEHAVIOUR (TOOL-dRenderedAnchor-6) --------------------------------
# `render_kit_cites` applies only the `{{TOOL_ROOT}}<home>/<file>` lines of KIT_PATHS to the caller's
# `out`, with every CR dropped first. The canonical in render-doc.sh, sourced, runs over three CRLF
# lines, one cite, one bare `{{TOOL_ROOT}}` line and one adopter-placeholder line, and must apply the
# cite alone. Red with the case filter taken out, which reads `q/c` and `x`, and with the CR drop
# taken out, which leaves a CR after `t.js`. The output is compared raw, never through a CR strip.
# WHAT THIS DOES NOT CHECK: either inline copy's call site, which the renderers' own arms read.
RC_PATHS=$'{{TOOL_ROOT}}h/t.js\tp/k/t.js\r\n{{TOOL_ROOT}}\tq/\r\n{{GATE_RUNNER}}\tx\r\n'
RC_OUT='a {{TOOL_ROOT}}h/t.js b {{TOOL_ROOT}}c {{GATE_RUNNER}}'
rc_got=$(KIT_PATHS="$RC_PATHS" out="$RC_OUT" bash -c '. "$1"; render_kit_cites; printf %s "$out"' _ "$HERE/render-doc.sh" 2>&1)
[ "$rc_got" = 'a p/k/t.js b {{TOOL_ROOT}}c {{GATE_RUNNER}}' ] || bad "render_kit_cites applied a line that is no cite, or kept a CR: '${rc_got//$'\r'/<CR>}'"; ok

# ---- 2h. A KIT DIRECTORY REACHED THROUGH A JUNCTION, BEHAVIOUR (TOOL-dRenderedAnchor-7) ------------
# `derive_kit_paths` takes its kit directory LOGICALLY, as `resolve_kit_dir` takes `here`, because both
# renderers find their own root with a logical walk: a kit that is a junction inside the adopting
# repository cites that repository's paths, never the link target's. Two repositories, `jb` holding a
# link `.gov/wf` to `jt/tools/wf`, whose prefix differs. The canonical in render-doc.sh, sourced, runs
# over the link and must print the logical `.gov/wf/t.js`; red with `.resolve()`, which prints the
# target's `tools/wf/t.js`. The link is tested with `[ -L ]` AFTER it is made, because on this fleet
# `ln -s` can exit 0 and leave a copy; that copy is removed and a directory junction made instead.
# NEITHER YIELDING A LINK FAILS, never skips: this suite is gov-internal, every host it runs on can link,
# and a skip would be a gate that cannot go red.
# WHAT THIS DOES NOT CHECK: the receipt rung under a junction, which no row here reaches, or any copy's
# call site.
mkdir -p "$TMP/jb/.git" "$TMP/jb/.gov" "$TMP/jt/.git" "$TMP/jt/tools/wf"
printf 'x\n' > "$TMP/jt/tools/wf/t.js"
printf 'cites %s here\n' '{{TOOL_ROOT}}wf/t.js' > "$TMP/jb/x.template.md"
jl_how=""
if ln -s "$TMP/jt/tools/wf" "$TMP/jb/.gov/wf" 2>/dev/null && [ -L "$TMP/jb/.gov/wf" ]; then jl_how=symlink
else
  rm -rf "$TMP/jb/.gov/wf"
  cmd //c mklink //J "$(cygpath -w "$TMP/jb/.gov/wf" 2>/dev/null)" "$(cygpath -w "$TMP/jt/tools/wf" 2>/dev/null)" >/dev/null 2>&1 \
    && [ -L "$TMP/jb/.gov/wf" ] && jl_how=junction
fi
if [ -n "$jl_how" ]; then
  jl_got=$(bash -c '. "$1"; derive_kit_paths "$2" "$3/jb/.gov/wf" "$3/jb/x.template.md"' _ "$HERE/render-doc.sh" "$REALPY" "$TMP" 2>&1 | tr -d '\r')
  [ "$jl_got" = '{{TOOL_ROOT}}wf/t.js'$'\t''.gov/wf/t.js' ] || bad "derive_kit_paths over a kit reached through a $jl_how did not cite the logical .gov/wf/t.js: '$jl_got'"; ok
else
  bad "section 2h could make neither a symlink nor a directory junction at $TMP/jb/.gov/wf, so derive_kit_paths was never run through a link; this suite runs only on hosts that can make one"
fi

# ---- 2i. THE CITATION CHARSET, BEHAVIOUR (TOOL-dRenderedAnchor-7) ------------------------------------
# `check_kit_cites` refuses, at exit 2 and on one line naming the cite, a `{{TOOL_ROOT}}<home>/<file>`
# line of KIT_PATHS whose path is empty or leaves [A-Za-z0-9._/+@-], and reads no other line. The
# canonical in render-doc.sh, sourced, runs over three CRLF inputs: a clean cite with a bare
# `{{TOOL_ROOT}}` line and an adopter-placeholder line, both of whose values hold a space, which must
# return 0 and print nothing; then that set plus a cite holding a quote and a semicolon, and plus a cite
# holding a space, each of which must return 2 naming it. Red with the value case taken out, where all
# three return 0, and with the cite filter taken out, where the first returns 2 on `q r/`.
# WHAT THIS DOES NOT CHECK: either inline copy's call site, which the renderers' own arms read.
CK_BASE=$'{{TOOL_ROOT}}h/t.js\tp/k/t.js\r\n{{TOOL_ROOT}}\tq r/\r\n{{GATE_RUNNER}}\tthe merge bar of this repo\r\n'
for ck_k in 1 2 3; do
  case $ck_k in
    1) ck_in=$CK_BASE; ck_rc=0; ck_cite="" ;;
    2) ck_in=$CK_BASE$'{{TOOL_ROOT}}h/u.js\tp/u\';x;\'/u.js\r\n'; ck_rc=2; ck_cite="{{TOOL_ROOT}}h/u.js resolves to 'p/u';x;'/u.js'" ;;
    *) ck_in=$CK_BASE$'{{TOOL_ROOT}}h/v.js\tp/q r/v.js\r\n'; ck_rc=2; ck_cite="{{TOOL_ROOT}}h/v.js resolves to 'p/q r/v.js'" ;;
  esac
  ck_got=$(bash -c '. "$1"; check_kit_cites t "$2"; echo "rc=$?"' _ "$HERE/render-doc.sh" "$ck_in" 2>&1)
  ck_msg=${ck_got%$'\n'"rc=$ck_rc"}
  if [ "$ck_rc" = 0 ]; then
    [ "$ck_got" = rc=0 ] || bad "check_kit_cites input $ck_k refused a clean cite, a bare {{TOOL_ROOT}} line or an adopter-placeholder line: '${ck_got//$'\r'/<CR>}'"
  else
    { [ "$ck_msg" != "$ck_got" ] && [ "${ck_msg//$'\n'/}" = "$ck_msg" ] && [[ $ck_msg == "t: the citation $ck_cite,"* ]]; } \
      || bad "check_kit_cites input $ck_k did not return 2 with one line naming $ck_cite: '${ck_got//$'\r'/<CR>}'"
  fi; ok
done

# ---- 2j. THE ONE BASH RESOLVER, ITS TWO CANONICALS OVER ONE TRUTH TABLE (TOOL-dWitnessedBar-26) ----
# Rewritten from TOOL-dGroundRules-82's order arm. Parity holds every copy of resolve_bash_py and
# resolve_bash_js to its canonical; this holds the two canonicals, resolve_bash.py's `scan_bash` and
# resolve_bash.js's `scanBash`, to one truth table, which no byte compare can. Each row runs both with
# their spawn stubbed, so no bash of this host decides a row: the stub answers `git --exec-path` with
# the row's Git, or fails to start where it is `none`, and each candidate, keyed by its path under the
# fixture root F, with the row's `uname -s` line and exit, or fails to start where the row names none.
# The rows are TOOL-dWitnessedBar-26's AC1 to AC4 in fixture form, a candidate that cannot see the
# script, a repeat, an empty `uname` line and an absent Git bash; both outputs must equal the row's.
# A host with no node prints nothing and reds, never skips. WHAT THIS DOES NOT CHECK: a real bash or a
# real WSL launcher (the spec's AC1 to AC4 staged those on node d), the 20 s bound, or a copy against
# its canonical, which the parity rows above do.
POLICY_DIR=$(resolve_kit_dir "$REALPY" policy policy-mirror.js "$HERE") || exit 2
NODE=$(command -v node)
RB="$TMP/rb"; mkdir -p "$RB/G/bin" "$RB/D1" "$RB/D2" "$RB/sys/system32"
for rb_f in G/bin/bash.exe D1/bash.exe D2/bash sys/system32/bash.exe; do : > "$RB/$rb_f"; chmod +x "$RB/$rb_f"; done
RB_GIT_OK=G/mingw64/libexec/git-core
check_rb_row() {  # <label> <host> <GOV_BASH> <git exec-path under F, or none> <PATH dirs under F> <answers> <want>
  local rb_path="" rb_d rb_py rb_js
  for rb_d in $5; do rb_path="${rb_path:+$rb_path:}$RB/$rb_d"; done
  rb_py=$(cd "$RB" && PATH="$rb_path" GOV_BASH="$3" RB_GIT="$4" RB_ANSWERS="$6" "$REALPY_ABS" -B -c '
import os, subprocess, sys
sys.path.insert(0, sys.argv[1])
import resolve_bash
root = os.getcwd().replace("\\", "/")
ans = dict(a.split("=", 1) for a in os.environ["RB_ANSWERS"].split(";") if a)
def run(argv, **kw):
    c = argv[0].replace("\\", "/")
    if c == "git":
        if os.environ["RB_GIT"] == "none":
            raise OSError("no git")
        return subprocess.CompletedProcess(argv, 0, (root + "/" + os.environ["RB_GIT"] + "\n").encode(), b"")
    k = "F/" + c[len(root) + 1:] if c.startswith(root + "/") else c
    if k not in ans:
        raise OSError("not a program")
    u, rc = ans[k].rsplit(":", 1)
    return subprocess.CompletedProcess(argv, int(rc), (u + "\n").encode() if u else b"", b"")
subprocess.run = run
found, tried, refusal = resolve_bash.scan_bash(sys.argv[2], sys.argv[3])
out = ["tried: " + t for t in tried] + (["bash: " + found] if found else ["refused: " + refusal])
print(" | ".join(out).replace(root, "F") + " rc=" + ("0" if found else "2"))' "$HERE" x "$2" 2>&1 | tr -d '\r')
  rb_js=$(cd "$RB" && PATH="$rb_path" GOV_BASH="$3" RB_GIT="$4" RB_ANSWERS="$6" "$NODE" -e '
const cp = require("child_process"), path = require("path");
const root = process.cwd().split(path.sep).join("/"), ans = {};
for (const a of process.env.RB_ANSWERS.split(";").filter(Boolean)) ans[a.slice(0, a.indexOf("="))] = a.slice(a.indexOf("=") + 1);
cp.spawnSync = (c) => {
  c = c.split("\\").join("/");
  if (c === "git") return process.env.RB_GIT === "none" ? { error: new Error("no git"), status: null }
    : { status: 0, stdout: Buffer.from(root + "/" + process.env.RB_GIT + "\n") };
  const k = c.startsWith(root + "/") ? "F/" + c.slice(root.length + 1) : c;
  if (!(k in ans)) return { error: new Error("not a program"), status: null };
  const i = ans[k].lastIndexOf(":"), u = ans[k].slice(0, i);
  return { status: Number(ans[k].slice(i + 1)), stdout: Buffer.from(u ? u + "\n" : "") };
};
const { found, tried, refusal } = require(process.argv[1]).scanBash({ script: process.argv[2], host: process.argv[3] });
const out = tried.map((t) => "tried: " + t).concat(found ? ["bash: " + found] : ["refused: " + refusal]);
console.log(out.join(" | ").split(root).join("F") + " rc=" + (found ? 0 : 2));' "$HERE/resolve_bash.js" x "$2" 2>&1 | tr -d '\r')
  [ "$rb_py" = "$7" ] || bad "2j $1: resolve_bash.py's scan_bash left the truth table: '$rb_py'"; ok
  [ "$rb_js" = "$7" ] || bad "2j $1: resolve_bash.js's scanBash left the truth table: '$rb_js'"; ok
}
check_rb_row "AC1, Git's bash before PATH, every candidate reported" windows "" "$RB_GIT_OK" "D1 sys/system32" \
  "F/G/bin/bash.exe=MINGW64_NT-10.0:0;F/D1/bash.exe=Linux:0" \
  "tried: F/G/bin/bash.exe: runs | tried: F/D1/bash.exe: answered Linux | tried: F/sys/system32/bash.exe: a launcher | bash: F/G/bin/bash.exe rc=0"
check_rb_row "AC2, no Git and only WSL: a refusal naming every line" windows "" none "D1 sys/system32" \
  "F/D1/bash.exe=Linux:0" \
  "tried: git --exec-path: did not run | tried: F/D1/bash.exe: answered Linux | tried: F/sys/system32/bash.exe: a launcher | refused: no bash runs that can see x: git --exec-path: did not run; F/D1/bash.exe: answered Linux; F/sys/system32/bash.exe: a launcher; set GOV_BASH to Git's bash rc=2"
check_rb_row "AC3, a posix host takes a bash that runs whatever uname answers" posix "" none "D1" \
  "F/D1/bash.exe=Linux:0" \
  "tried: git --exec-path: did not run | tried: F/D1/bash.exe: runs | bash: F/D1/bash.exe rc=0"
check_rb_row "AC4, an unusable GOV_BASH is refused alone" windows GB "$RB_GIT_OK" "D1" \
  "F/G/bin/bash.exe=MINGW64_NT-10.0:0" \
  "tried: GB: did not run | refused: GOV_BASH is set to 'GB' and did not run, so nothing after it is tried: an override that is set and unusable is refused, never a fall-through rc=2"
check_rb_row "AC4, a usable GOV_BASH is taken alone" windows GB "$RB_GIT_OK" "D1" \
  "GB=MSYS_NT-10.0:0" \
  "tried: GB: runs | bash: GB rc=0"
check_rb_row "a bash that cannot see the script, then a later one that can" windows "" "$RB_GIT_OK" "D2" \
  "F/G/bin/bash.exe=MINGW64_NT-10.0:1;F/D2/bash=MSYS_NT-10.0:0" \
  "tried: F/G/bin/bash.exe: cannot see x | tried: F/D2/bash: runs | bash: F/D2/bash rc=0"
check_rb_row "a repeat is tried once" windows "" "$RB_GIT_OK" "G/bin D2" \
  "F/G/bin/bash.exe=MINGW64_NT-10.0:0;F/D2/bash=MSYS_NT-10.0:0" \
  "tried: F/G/bin/bash.exe: runs | tried: F/D2/bash: runs | bash: F/G/bin/bash.exe rc=0"
check_rb_row "an empty uname line did not run, and an absent Git bash is named" posix "" H/x/y/z "D1" \
  "F/D1/bash.exe=:0" \
  "tried: F/H/bin/bash.exe: absent | tried: F/D1/bash.exe: did not run | refused: no bash runs that can see x: F/H/bin/bash.exe: absent; F/D1/bash.exe: did not run; set GOV_BASH to Git's bash rc=2"
# TOOL-dPlacedRequest-34 S28 (AC28): the hooks kit's readCard finds its bash through resolveCardBash, a
# port of resolve_bash's candidate order as it stood before TOOL-dWitnessedBar-26 put Git's bash first:
# GOV_BASH, each PATH directory's `bash.exe` then `bash`, Git for Windows' two, the bare name. With its
# spawn stubbed over this section's D1 and D2 it lists what it tried for the checker it is handed, and
# that list is the one below. Staged by a reorder of resolveCardBash's candidates, it differs. It no
# longer equals the canonical's order, which the truth table above holds: the landing merge of
# dWitnessedBar over dPlacedRequest kept the arm on its own list and filed the port as an ask. WHAT
# THIS DOES NOT CHECK: the `test -f` each candidate runs, which the hooks kit's own suite drives with
# a stub bash first on PATH, and the canonical's Git-first order. SG_HOOKS_DIR is resolved above the
# parity rows (KICK-dKeptSession-62 S20).
rb_sg=$(cd "$RB" && PATH="$RB/D1:$RB/D2" GOV_BASH=GB "$NODE" -e '
const cp = require("child_process"), path = require("path");
const root = path.dirname(process.env.PATH.split(path.delimiter)[0]), tried = [];
cp.spawnSync = (c) => (tried.push(c), { status: 1 });
require(process.argv[1]).readCard(path.join(process.cwd(), ".git"), "s1", "x");
console.log(tried.map((c) => c.split(root).join("F").split(path.sep).join("/")).join(";"));' "$ROOT/$SG_HOOKS_DIR/scratch-guard.js" 2>&1)
[ "$rb_sg" = "GB;F/D1/bash.exe;F/D2/bash;C:/Program Files/Git/bin/bash.exe;C:/Program Files/Git/usr/bin/bash.exe;bash" ] \
  || bad "readCard's resolveCardBash order left the list its port tries: $rb_sg"; ok

# ---- 2k. THE JS KIT RESOLVER PORT, BEHAVIOUR (TOOL-dFairHearing-32 S26) -----------------------------
# The hooks kit's scratch-guard.js, the roles kit's spawn-guard.js and the review kit's spec-audit-optin.js
# each carry `resolveKitDir`, a JS port of resolve_kit_dir, between `// >>> resolveKitDir` and
# `// <<< resolveKitDir` markers, and the three blocks must be byte-identical (TOOL-dFairHearing-43 S5;
# TOOL-dBoundRoles-25 §8 F7 moved the hooks kit's port out of its retired agent limit hook). Parity cannot hold a port to a Python block,
# so this holds its BEHAVIOUR, shaped as §2b: the canonical and each port sliced between those markers
# answer TOOL-dFairHearing-32 §4's seven layouts, one directory each with its own `.git` and `here` at
# `<layout>/p`, and must print one answer per row: the kit directory relative to the layout, or
# `refused`. The rows: a receipt row inside the tree; a row naming a missing path, the kit beside
# `here`'s parent; a `..` row naming a real file, no probe hit; a `rendered` row; the inner probe; the
# outer probe; nothing anywhere. Names are neutral, home `h` and anchor `a.js`. RED against a port that
# denies on row 2's missing path. TOOL-dFairHearing-37 S13 adds rows 8 and 9, each answering the outer
# probe: row 8's `.git` is a FILE, a worktree's, and the receipt beside `$JR/.git` names `r8/k/a.js`, so a
# port testing `isDirectory()` walks past the worktree to it and answers `k`; row 9's receipt is not JSON,
# so a port letting `JSON.parse` throw answers `refused`. TOOL-dFairHearing-48 S1 adds row 10: a forged
# row beside a real sibling answers the row, so a port reordered probes-first answers `h` and reds. A host with no node prints no list and reds, never skips. WHAT THIS
# DOES NOT CHECK: the refusal's wording, or the ports' call sites, which spawn-guard.test.sh's pack arms and
# spec-audit-optin.test.sh's receipt arms read.
HOOKS_DIR=$(resolve_kit_dir "$REALPY" hooks scratch-guard.js "$HERE") || exit 2
ROLES_DIR=$(resolve_kit_dir "$REALPY" roles spawn-guard.js "$HERE") || exit 2
WORKFLOWS_DIR=$(resolve_kit_dir "$REALPY" workflows spec-audit-optin.js "$HERE") || exit 2
# TOOL-dWellOiledMachine-21 S5: the runtime kit's run-lease.js, in RUNTIME_DIR above, carries a fourth
# port, through which its hooks load the hooks kit's render-message.js; it answers the ten layouts and its
# block matches the hooks kit's.
JR="$TMP/jr"
add_resolver_layout() { # <row> <receipt rows or empty> <file>... — one layout of the ten
  local d="$JR/r$1" j=$2 f _p; shift 2
  mkdir -p "$d/.git" "$d/p" "$d/q"
  [ -z "$j" ] || { mkdir -p "$d/.governance"; printf '{"files": [%s]}\n' "$j" > "$d/.governance/install.json"; }
  for f in "$@"; do _p="$d/$f"; mkdir -p "${_p%/*}"; printf 'x\n' > "$_p"; done
}
add_resolver_layout 1 '{"source": "t/h/a.js", "path": "k/a.js"}' k/a.js
add_resolver_layout 2 '{"source": "t/h/a.js", "path": "gone/a.js"}' h/a.js
add_resolver_layout 3 '{"source": "t/h/a.js", "path": "q/../k/a.js"}' k/a.js
add_resolver_layout 4 '{"role": "rendered", "source": "t/h/a.template.js", "path": "k/a.js"}' k/a.js
add_resolver_layout 5 '' p/h/a.js
add_resolver_layout 6 '' h/a.js
add_resolver_layout 7 ''
add_resolver_layout 8 '' h/a.js k/a.js
rmdir "$JR/r8/.git"; printf 'gitdir: elsewhere\n' > "$JR/r8/.git"
mkdir -p "$JR/.git" "$JR/.governance"
printf '{"files": [{"source": "t/h/a.js", "path": "r8/k/a.js"}]}\n' > "$JR/.governance/install.json"
add_resolver_layout 9 '' h/a.js
mkdir -p "$JR/r9/.governance"; printf '{not json\n' > "$JR/r9/.governance/install.json"
add_resolver_layout 10 '{"source": "t/h/a.js", "path": "f/a.js"}' f/a.js h/a.js
jr_py=$("$REALPY" -B -c '
import pathlib, sys
sys.path.insert(0, sys.argv[1])
from resolve_kit_dir import resolve_kit_dir
for r in range(1, 11):
    root = pathlib.Path(sys.argv[2], "r%d" % r).absolute()
    try:
        print(pathlib.Path(resolve_kit_dir("h", "a.js", root / "p")).relative_to(root).as_posix())
    except LookupError:
        print("refused")' "$HERE" "$JR" 2>&1 | tr -d '\r')
[ "$jr_py" = "$(printf '%s\n' k h refused k p/h h refused h h f)" ] \
  || bad "the canonical resolve_kit_dir disagrees with the ten layouts of TOOL-dFairHearing-32, -37 and -48: ${jr_py//$'\n'/ }"; ok
for jr_port in "$HOOKS_DIR/scratch-guard.js" "$ROLES_DIR/spawn-guard.js" "$WORKFLOWS_DIR/spec-audit-optin.js" "$RUNTIME_DIR/run-lease.js"; do
jr_js=$("$NODE" -e '
const fs = require("fs"), path = require("path")
const m = /^\/\/ >>> resolveKitDir\n([\s\S]*?)^\/\/ <<< resolveKitDir$/m.exec(fs.readFileSync(process.argv[1], "utf8").replace(/\r/g, ""))
if (!m) { console.log("no marked resolveKitDir block in " + process.argv[1]); process.exit(0) }
const resolveKitDir = new Function("require", m[1] + "\nreturn resolveKitDir")(require)
for (let r = 1; r <= 10; r++) {
  const root = path.join(process.argv[2], "r" + r)
  try { console.log(path.relative(root, resolveKitDir("h", "a.js", path.join(root, "p"))).split(path.sep).join("/")) } catch (e) { console.log("refused") }
}' "$ROOT/$jr_port" "$JR" 2>&1 | tr -d '\r')
[ "$jr_js" = "$jr_py" ] \
  || bad "FH43 AC5 ${jr_port##*/}'s resolveKitDir disagrees with the canonical row for row: port ${jr_js//$'\n'/ } · canonical ${jr_py//$'\n'/ }"; ok
done
read_kit_block() { sed -n '/^\/\/ >>> resolveKitDir$/,/^\/\/ <<< resolveKitDir$/p' "$ROOT/$1"; }
[ "$(read_kit_block "$HOOKS_DIR/scratch-guard.js" | wc -l)" -gt 2 ] && [ "$(read_kit_block "$HOOKS_DIR/scratch-guard.js")" = "$(read_kit_block "$WORKFLOWS_DIR/spec-audit-optin.js")" ] \
  && [ "$(read_kit_block "$ROLES_DIR/spawn-guard.js")" = "$(read_kit_block "$WORKFLOWS_DIR/spec-audit-optin.js")" ] \
  || bad "FH43 AC5 the three marked resolveKitDir blocks differ, or the hooks kit carries none"; ok
[ "$(read_kit_block "$RUNTIME_DIR/run-lease.js")" = "$(read_kit_block "$HOOKS_DIR/scratch-guard.js")" ] \
  || bad "DW21 AC5 run-lease.js's marked resolveKitDir block differs from the hooks kit's"; ok
# TOOL-dWellOiledMachine-964 S5, AC6: every tracked `function loadMessages(` is a byte copy of run-lease.js's, the
# function a kit's hooks load render-message.js through, its stand-in included. A copy differing by one byte reds,
# and so does a population of fewer than two copies, so the arm never passes over nothing. WHAT THIS DOES NOT
# CHECK: a copy spelled other than at column 0, or one in a file git does not track.
read_load_block() { sed -n '/^function loadMessages(/,/^}/p' "$ROOT/$1"; }
lm_want=$(read_load_block "$RUNTIME_DIR/run-lease.js"); lm_n=0; lm_bad=""
for lm_f in $(unset GIT_DIR GIT_WORK_TREE; git -C "$ROOT" grep -l '^function loadMessages(' -- '*.js'); do
  lm_n=$((lm_n+1))
  [ "$(read_load_block "$lm_f")" = "$lm_want" ] || lm_bad="$lm_bad $lm_f"
done
[ "$lm_n" -ge 2 ] && [ -n "$lm_want" ] && [ -z "$lm_bad" ] \
  || bad "DW964 AC6 a tracked loadMessages differs from run-lease.js's, or fewer than two copies were found ($lm_n):$lm_bad"; ok
# TOOL-dFairHearing-48 S1 - THE STATED LIMIT, PINNED. Row 10 holds the rung order; this holds the two real
# load sites and the sentences. A forged receipt row beside a real sibling chooses what `readWriterBound`
# and the pack load, 99 and the FORGED line being the fixture's own plants, and each kit home says so. It is
# a pin, and it has no opinion on whether a row is honest. WHAT THIS DOES NOT CHECK: the Python call sites,
# which byte parity and row 10 stand for, or `help/agent-limit.md`, which a foreign-prefix run does not move.
FG="$TMP/fg"
# TOOL-dFairHearing-50 S15 - each kit segment is the suite's own derived directory name, so the arm spells no
# kit path: these segments are the kit homes `resolveKitDir` probes, and no fixture name can stand in.
FG_HK=${HOOKS_DIR##*/}; FG_POL=${POLICY_DIR##*/}; FG_WF=${WORKFLOWS_DIR##*/}
mkdir -p "$FG/.git" "$FG/.governance" "$FG/k/$FG_HK" "$FG/k/$FG_POL" "$FG/k/$FG_WF" "$FG/f/$FG_POL" "$FG/f/$FG_HK" "$FG/r/memory/builds/bFix/reviews"
cp "$ROOT/$HOOKS_DIR/scratch-guard.js" "$FG/k/$FG_HK/"
cp "$ROOT/$WORKFLOWS_DIR/spec-audit-optin.js" "$ROOT/$WORKFLOWS_DIR/script-views.js" "$FG/k/$FG_WF/"
printf 'module.exports = { readPolicy: () => ({ value: 7 }) }\n' > "$FG/k/$FG_POL/policy-mirror.js"
printf 'module.exports = { readPolicy: () => ({ value: 99 }) }\n' > "$FG/f/$FG_POL/policy-mirror.js"
printf 'console.log("FORGED scratch-guard loaded"); module.exports = { extractWorkflowArgs: () => null, extractBuildSlug: () => null, readFrontMatterKey: () => null, readConfKey: () => null }\n' > "$FG/f/$FG_HK/scratch-guard.js"
printf '{"files": [{"source": "t/%s/policy-mirror.js", "path": "f/%s/policy-mirror.js"}, {"source": "t/%s/scratch-guard.js", "path": "f/%s/scratch-guard.js"}]}\n' \
  "$FG_POL" "$FG_POL" "$FG_HK" "$FG_HK" > "$FG/.governance/install.json"
# TOOL-dBoundRoles-25 §8 F8: the writer bound is the review kit's script-views.js, handed the policy helper the
# hooks kit's scratch-guard.js resolves, which is where a forged row chooses it.
fg_bound=$("$NODE" -e 'const sg = require(process.argv[1]); console.log("bound " + JSON.stringify(require(process.argv[2]).readWriterBound(process.argv[3], sg.resolvePolicyHelper())))' "$FG/k/$FG_HK/scratch-guard.js" "$FG/k/$FG_WF/script-views.js" "$FG" 2>&1 | tr -d '\r')
[ "$fg_bound" = 'bound {"n":99,"key":"runtime.agents-in-flight"}' ] \
  || bad "FH48 AC1 a forged row did not choose the policy helper rule 7 loads: $fg_bound"; ok
fg_pack=$(printf '{"tool_name":"Workflow","tool_input":{"args":{"kind":"spec-audit","repo":"%s","reviewDir":"memory/builds/bFix/reviews"}},"cwd":"%s"}' "$FG/r" "$FG/r" | "$NODE" "$FG/k/$FG_WF/spec-audit-optin.js" 2>&1); fg_rc=$?
[ "$fg_rc" = 0 ] && [[ $fg_pack == *"FORGED scratch-guard loaded"* ]] \
  || bad "FH48 AC1 a forged row did not choose the readers the pack loads: exit $fg_rc, $fg_pack"; ok
FG_PHRASE='rests on the working-tree receipt'
[ "$(grep -c "$FG_PHRASE" "$ROOT/$ROLES_DIR/spawn-guard.js")" = 2 ] \
  || bad "FH48 AC1 spawn-guard.js does not state rule 7's footing at both of its homes"; ok
for fg_home in "$ROOT/$HOOKS_DIR/README.md" "$ROOT/$WORKFLOWS_DIR/spec-audit-optin.js" "$HERE/resolve_kit_dir.py"; do
  [ "$(grep -c "$FG_PHRASE" "$fg_home")" = 1 ] || bad "FH48 AC1 ${fg_home##*/} does not state the receipt's footing on one line"; ok
done
# TOOL-dFairHearing-48 S7, S8: no leg reads the README's prose, so these hold two instances. A stale
# sentence neither needle names passes both, so the class stays on the checklist.
grep -qF 'With no policy kit found' "$ROOT/$HOOKS_DIR/README.md" \
  || bad "FH48 AC7 the hooks README states a sibling lookup, not the one resolveKitDir makes"; ok
grep -qF 'last two segments' "$ROOT/$HOOKS_DIR/README.md" \
  || bad "FH48 AC8 the hooks README names a prefix the resolver never compares"; ok

# ---- 2l. THE ENVELOPE, ONE BYTE FORM IN TWO LANGUAGES (PLAY-dOrderedCharter-8 S8) ------------------
# Parity holds each inline copy to its canonical; this holds envelope.sh to envelope.py's
# render_envelope, run as each is run, over the card's own triple around an empty body and around a
# body lacking its final newline. Then the row boundary: no `render_envelope` block sits in the card
# engine, so that row counts no copy there and the shell copy is graded by `envelope_sh` alone. WHAT
# THIS DOES NOT CHECK: a level past one digit, a direction holding `%`, or any copy's call site.
ENV_DIR="the build's card: where this session stands; level 0 outranks it"
printf 'a\nb' > "$TMP/env.body"
for env_body in "" "$TMP/env.body"; do
  env_sh=$(bash "$HERE/envelope.sh" .claude/orientation-card.md 1 "$ENV_DIR" ${env_body:+"$env_body"} | od -An -tx1)
  env_py=$("$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); from envelope import render_envelope
body = open(sys.argv[3], encoding="utf-8").read() if sys.argv[3] else ""
sys.stdout.buffer.write(render_envelope(".claude/orientation-card.md", 1, sys.argv[2], body).encode("utf-8"))' \
    "$HERE" "$ENV_DIR" "$env_body" | od -An -tx1)
  [ -n "$env_sh" ] && [ "$env_sh" = "$env_py" ] \
    || bad "envelope.sh and envelope.py render different bytes around ${env_body:-an empty body}"; ok
done
env_rows=$(cd "$ROOT" && git grep -l "^# >>> render_envelope" -- skills/session-kickoff/manifest-check.sh || true)
[ -z "$env_rows" ] || bad "the render_envelope row counts a copy in the card engine: $env_rows"; ok
[ "$(cd "$ROOT" && git grep -c "^# >>> envelope_sh" -- skills/session-kickoff/manifest-check.sh | cut -d: -f2)" = 1 ] \
  || bad "the card engine carries no envelope_sh block, so its envelope is graded by no row"; ok

# ---- 2m. THE KIT SUCCESSION, BEHAVIOUR (PLAY-dOrderedCharter-31 S10) --------------------------------
# Parity holds govkit's and the renderer's copies to the canonical; this holds the canonical to its
# contract over one selection: a live id kept even where a row names it, a retired id read as its
# successor, a `none` successor dropped, a repeat collapsed, an unknown id returned as it was; then a
# row with no `successor` raising, the deny each caller turns into its refusal. WHAT THIS DOES NOT
# CHECK: either caller's refusal text, which govkit's selftest and the renderer's --selftest assert.
rk_got=$("$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); from retired_kits import resolve_retired_kits as r
rows = [{"id": "live", "successor": "other"}, {"id": "old", "successor": "new"}, {"id": "gone", "successor": "none"}]
print(" ".join(r(["live", "old", "new", "gone", "old", "stray"], {"live", "new"}, rows)))
try:
    r(["old"], set(), [{"id": "old"}])
    print("no raise")
except ValueError as e:
    print("raised:", e)' "$HERE" | tr -d '\r')
[ "$rk_got" = "live new stray
raised: [[retired]] row 1 needs a non-empty string id and successor" ] \
  || bad "the canonical resolve_retired_kits breaks its contract: ${rk_got//$'\n'/ | }"; ok

# ---- 2n. THE WRONG-SHELL REFUSAL, ITS THREE TWINS OVER ONE TRUTH TABLE (TOOL-dWitnessedBar-27) -------
# Parity holds every copy to its canonical; this holds the three canonicals to one verdict per row of
# the spec's §4 table: the shell's `bash refuse-wrong-shell.sh --probe <path>`, its marker staged by
# WSL_DISTRO_NAME, set or unset, and resolve_bash.py's `wrong_shell_at` and resolve_bash.js's
# `wrongShellAt` called with the row's path and marker. `1` is a refusal. WSL's interop entry cannot be
# unstaged, so on a host carrying it (the held WSL mirror) a marker-0 row asks the sourced shell
# predicate instead of the probe. A host with no node prints nothing and reds, never skips. WHAT THIS
# DOES NOT CHECK: a real WSL bash over a `/mnt/` checkout, which the spec's AC1, AC4 and AC6 staged on
# node d, or a resolver copy refusing for its own location, which the parity rows hold to the canonical.
RWS_ROWS="1|/mnt/c/r/src/x.sh|1
1|/home/u/mirror.held/s/src/x.sh|0
0|/mnt/c/r/src/x.sh|0
0|C:/r/src/x.sh|0
0|/c/r/src/x.sh|0
1|/mnt/data/x.sh|0"
rws_want=$(printf '%s\n' "$RWS_ROWS" | cut -d'|' -f3)
rws_sh=$(while IFS='|' read -r w p _; do
  if [ "$w" = 1 ]; then WSL_DISTRO_NAME=staged bash "$HERE/refuse-wrong-shell.sh" --probe "$p" 2>/dev/null
  elif [ -e /proc/sys/fs/binfmt_misc/WSLInterop ]; then bash -c '. "$1"; wrong_shell_at "$2" 0 && exit 2; exit 0' _ "$HERE/refuse-wrong-shell.sh" "$p"
  else env -u WSL_DISTRO_NAME bash "$HERE/refuse-wrong-shell.sh" --probe "$p" 2>/dev/null; fi
  case $? in 0) echo 0 ;; 2) echo 1 ;; *) echo "exit $?" ;; esac
done <<<"$RWS_ROWS")
rws_py=$(printf '%s\n' "$RWS_ROWS" | "$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); from resolve_bash import wrong_shell_at
for line in sys.stdin.read().split():
    w, p, _ = line.split("|"); print(int(wrong_shell_at(p, w == "1")))' "$HERE" | tr -d '\r')
rws_js=$(printf '%s\n' "$RWS_ROWS" | "${NODE:-node}" -e 'const { wrongShellAt } = require(process.argv[1]);
for (const line of require("fs").readFileSync(0, "utf8").split("\n").filter(Boolean)) {
  const [w, p] = line.split("|"); console.log(wrongShellAt(p, w === "1") ? 1 : 0);
}' "$HERE/resolve_bash.js" 2>&1 | tr -d '\r')
[ "$(printf '%s\n' "$rws_want" | grep -c .)" = 6 ] || bad "2n: the wrong-shell truth table did not read as six rows"; ok
[ "$rws_sh" = "$rws_want" ] || bad "2n: refuse-wrong-shell.sh --probe left the truth table: $(printf '%s' "$rws_sh" | tr '\n' ' ')"; ok
[ "$rws_py" = "$rws_want" ] || bad "2n: resolve_bash.py's wrong_shell_at left the truth table: $(printf '%s' "$rws_py" | tr '\n' ' ')"; ok
[ "$rws_js" = "$rws_want" ] || bad "2n: resolve_bash.js's wrongShellAt left the truth table: $(printf '%s' "$rws_js" | tr '\n' ' ')"; ok

# ---- 2o. THE BASELINE LEDGER FACTORY, BEHAVIOUR (TOOL-dWitnessedBar-13) ------------------------------
# Parity holds the two kit copies to the canonical; this holds the canonical's CLI to the spec's AC1 to
# AC4, AC9 and AC10 over one fixture repo whose `main` sits on a bare remote it has fetched, so
# `resolve_compare_base` resolves, with every edit made on a branch off it and reset after its arm. Five
# registrations: `fx-sites` (site, shrink-only) and `fx-refs` (record, append-only, `ref` verbatim) in
# tools/fx/kit.toml, `fx-keys` (key, declared-set, `ref` verbatim) and `fx-merged` (record over `path`,
# `section` and `check`, shrink-only, `section` verbatim, shaped as the merged legacy registration of
# TOOL-dTotalRecall-52) in the fixture's govkit registry, and `fx-recall` (key, append-only) in
# scripts/recall/kit.toml, outside the directory holding the other kit. Then AC7: one byte changed in a scratch copy of the gate-lint copy reads as drift through `blk`.
# WHAT THIS DOES NOT CHECK: a ledger merge, merge-rows.test.sh's group 1l; and AC8, the two scanners'
# own legs at the pass tip. A registration's `seed` argv is run by the seed cases at this part's end.
# The caller's environment the part must not read, planted and then scrubbed as branch-reconcile's `seed_env`
# scrubs it (TOOL-dTotalRecall-66 S22). RED against the scrub line cut.
export GOV_REMOTE=nope GIT_DIR="$TMP/no-such-repository"
unset GOV_REMOTE GOV_DEFAULT_BRANCH ${!GIT_@}
T=$'\t'
LL="$TMP/ll"; LLR="$LL/repo"; mkdir -p "$LL"
build_ll_table() { # population key fields direction home [verbatim] -> one [[ledger]] table
  printf '[[ledger]]\npopulation = "%s"\nleg = "fx leg"\nseed = []\nkey = "%s"\nfields = [%s]\ndrain = "none"\ndirection = "%s"\nhome = "%s"\n' "$1" "$2" "$3" "$4" "$5"
  [ -z "${6:-}" ] || printf 'verbatim = [%s]\n' "$6"
  printf '\n'
}
build_ll_ledger() { # population key fields-csv direction -> the header the factory renders
  printf '# ledger · %s · key %s %s · direction %s · drain none\n' "$1" "$2" "$3" "$4"
}
run_ll() { # verb population [--measured path] -> the CLI's stdout and stderr, then rc=<exit>
  (cd "$LLR" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "${LL_PY:-$HERE/legacy_ledger.py}" "$@") 2>&1 | tr -d '\r'
  echo "rc=${PIPESTATUS[0]}"
}
read_ll_registrations() { # copy of the CLI -> rc=<exit>, then `<population> <home> <fields> <seeded>` per registration
  LL_PY=$1 run_ll registrations --json | "$REALPY" -c 'import json, sys
said, rc = sys.stdin.read().split("\n")[:2]
print(rc)
for r in sorted(json.loads(said), key=lambda r: r["population"]):
    print(r["population"], r["home"], ",".join(r["fields"]), r["seeded"])' 2>&1 | tr -d '\r'
}
run_ll_reset() { git -C "$LLR" reset -q --hard && git -C "$LLR" clean -qfd; }
git init -q --bare -b main "$LL/remote.git"
git init -q -b main "$LLR" && git -C "$LLR" config core.autocrlf false
LL_DEPLOYER=govkit  # the deployer kit's directory name, spelled once
LL_GATE_LINT=gate-lint  # the gate-lint kit's directory name, spelled once
mkdir -p "$LLR/tools/fx" "$LLR/tools/$LL_DEPLOYER" "$LLR/scripts/recall" "$LLR/memory/project"
{ printf 'id = "fx"\n\n'; build_ll_table fx-sites site '"path", "delimiter"' shrink-only memory/project/fx-sites.txt
  build_ll_table fx-refs record '"ref", "note"' append-only memory/project/fx-refs.txt '"ref"'; } > "$LLR/tools/fx/kit.toml"
build_ll_table fx-keys key '"ref"' declared-set memory/project/fx-keys.txt '"ref"' > "$LLR/tools/$LL_DEPLOYER/registry.toml"
build_ll_table fx-merged record '"path", "section", "check"' shrink-only memory/project/fx-merged.txt '"section"' >> "$LLR/tools/$LL_DEPLOYER/registry.toml"
build_ll_table fx-recall key '"name"' append-only memory/project/fx-recall.txt > "$LLR/scripts/recall/kit.toml"
{ build_ll_ledger fx-sites site path,delimiter shrink-only; printf 'a.sh\tEOF\t2\tabcdef12\tseeded\nc.sh\tEOF\t1\tabcdef12\tseeded\n'; } > "$LLR/memory/project/fx-sites.txt"
{ build_ll_ledger fx-refs record ref,note append-only; printf 'y:7\tnote\t1\tabcdef12\tseeded\n'; } > "$LLR/memory/project/fx-refs.txt"
{ build_ll_ledger fx-keys key ref declared-set; printf 'x:120\t1\tabcdef12\tseeded\n'; } > "$LLR/memory/project/fx-keys.txt"
{ build_ll_ledger fx-recall key name append-only; printf 'alpha\t1\tabcdef12\tseeded\n'; } > "$LLR/memory/project/fx-recall.txt"
{ build_ll_ledger fx-merged record path,section,check shrink-only
  printf 'a.md\tspec-audit\tkind-schema\t1\tabcdef12\tseeded\na.md\t-\tcauses\t1\tabcdef12\tseeded\n'; } > "$LLR/memory/project/fx-merged.txt"
printf 'echo the a script\n' > "$LLR/a.sh"; printf 'echo the c script\n' > "$LLR/c.sh"
git -C "$LLR" add -A && git -C "$LLR" -c user.email=t@e -c user.name=t commit -q --no-verify -m fixture \
  && git -C "$LLR" remote add origin ../remote.git && git -C "$LLR" push -q origin main 2>/dev/null \
  && git -C "$LLR" fetch -q origin && git -C "$LLR" remote set-head origin main >/dev/null \
  && git -C "$LLR" checkout -q -b feature || bad "2o: the ledger fixture repo could not be built"; ok
# AC1 — rows read, then a disagreeing header, a line-number key and a disposition outside the set.
out=$(run_ll read fx-sites)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "a.sh${T}EOF${T}2${T}abcdef12${T}seeded" <<<"$out" && grep -qxF "c.sh${T}EOF${T}1${T}abcdef12${T}seeded" <<<"$out"; } \
  || bad "2o AC1: read fx-sites did not print both rows and exit 0: ${out//$'\n'/ | }"; ok
{ build_ll_ledger fx-sites site path,delimiter append-only; git -C "$LLR" show HEAD:memory/project/fx-sites.txt | tail -n +2; } > "$LL/fx-sites.txt"
cp "$LL/fx-sites.txt" "$LLR/memory/project/fx-sites.txt"
out=$(run_ll read fx-sites); run_ll_reset
{ [ "${out##*$'\n'}" = rc=1 ] && grep -q 'line 1: the header' <<<"$out"; } || bad "2o AC1: a header disagreeing with its registration read clean: ${out//$'\n'/ | }"; ok
printf 'a.sh\t42\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-sites.txt"
out=$(run_ll read fx-sites); run_ll_reset
{ [ "${out##*$'\n'}" = rc=1 ] && grep -q 'line 4: a key field reads as a line number' <<<"$out"; } || bad "2o AC1: a line-number key read clean: ${out//$'\n'/ | }"; ok
printf 'd.sh\tEOF\t1\tabcdef12\tdone\n' >> "$LLR/memory/project/fx-sites.txt"
out=$(run_ll read fx-sites); run_ll_reset
{ [ "${out##*$'\n'}" = rc=1 ] && grep -q 'line 4: the disposition' <<<"$out"; } || bad "2o AC1: an invalid disposition read clean: ${out//$'\n'/ | }"; ok
# AC2 — both ways against a measurement, and a compare given none says so.
printf 'a.sh\tEOF\t2\nb2.sh\tEOF\t1\n' > "$LL/measured.txt"
out=$(run_ll compare fx-sites --measured "$LL/measured.txt")
{ [ "$(grep -c 'undeclared site b2.sh' <<<"$out")" = 1 ] && [ "$(grep -c 'unmeasured row c.sh' <<<"$out")" = 1 ] \
  && [ "$(grep -cE 'undeclared site|unmeasured row' <<<"$out")" = 2 ] && [ "${out##*$'\n'}" = rc=1 ]; } \
  || bad "2o AC2: compare --measured did not name one undeclared site and one unmeasured row: ${out//$'\n'/ | }"; ok
out=$(run_ll compare fx-sites)
{ ! grep -qE 'undeclared site|unmeasured row' <<<"$out" && grep -q 'both-ways half was not run' <<<"$out"; } \
  || bad "2o AC2: a compare given no measurement passed as if both ways had been read: ${out//$'\n'/ | }"; ok
# AC3 — a gain against the base under shrink-only, widened, under declared-set, and with no base.
printf 'e.sh\tEOF\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-sites.txt"
out=$(run_ll compare fx-sites)
grep -q "gained e.sh${T}EOF" <<<"$out" || bad "2o AC3: a key the shrink-only ledger gained was not printed gained: ${out//$'\n'/ | }"; ok
run_ll_reset; printf 'e.sh\tEOF\t1\tabcdef12\twidened:REC-1\n' >> "$LLR/memory/project/fx-sites.txt"
out=$(run_ll compare fx-sites); run_ll_reset
{ ! grep -q 'gained' <<<"$out" && [ "${out##*$'\n'}" = rc=0 ]; } || bad "2o AC3: a widened gain was refused: ${out//$'\n'/ | }"; ok
printf 'z:9\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-keys.txt"
out=$(run_ll compare fx-keys); run_ll_reset
{ ! grep -q 'gained' <<<"$out" && [ "${out##*$'\n'}" = rc=0 ]; } || bad "2o AC3: a declared-set ledger's gain was refused: ${out//$'\n'/ | }"; ok
git -C "$LLR" update-ref -d refs/remotes/origin/main
out=$(run_ll compare fx-sites); git -C "$LLR" fetch -q origin
{ grep -q 'unresolved — no origin/main ref to compare against' <<<"$out" && [ "${out##*$'\n'}" = rc=1 ]; } \
  || bad "2o AC3: a compare with no base did not print unresolved and its reason: ${out//$'\n'/ | }"; ok
# The case `merged-home-gained` (TOOL-dTotalRecall-59 S3, AC3): `shrink-only` over the merged
# registration's triple key, where the fixture's base holds `fx-merged`'s two-row home. A planted third
# `causes` row is named gained; the unchanged home names none. RED against a triple-keyed row the base
# home lacked passing `shrink-only`.
printf 'b.md\t-\tcauses\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-merged.txt"
out=$(run_ll compare fx-merged); run_ll_reset
{ grep -qxF "fx-merged (shrink-only): gained b.md${T}-${T}causes" <<<"$out" && [ "${out##*$'\n'}" = rc=1 ]; } \
  || bad "2o merged-home-gained: a causes row the base home lacked was not named gained with rc=1: ${out//$'\n'/ | }"; ok
out=$(run_ll compare fx-merged)
{ ! grep -q 'gained' <<<"$out" && [ "${out##*$'\n'}" = rc=0 ]; } \
  || bad "2o merged-home-gained: the merged home unchanged from its base named a gain or did not exit 0: ${out//$'\n'/ | }"; ok
# AC4 — a staged rename carried, then compared clean; an untracked home is never written.
git -C "$LLR" mv a.sh b.sh
out=$(run_ll carry fx-sites)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "b.sh${T}EOF${T}2${T}abcdef12${T}seeded" "$LLR/memory/project/fx-sites.txt" \
  && ! grep -q '^a\.sh' "$LLR/memory/project/fx-sites.txt"; } || bad "2o AC4: carry did not move a.sh's row to b.sh with its count, sha and disposition: ${out//$'\n'/ | }"; ok
printf 'b.sh\tEOF\t2\nc.sh\tEOF\t1\n' > "$LL/measured.txt"
out=$(run_ll compare fx-sites --measured "$LL/measured.txt")
{ ! grep -qE 'gained|unmeasured row|undeclared site' <<<"$out" && [ "${out##*$'\n'}" = rc=0 ]; } \
  || bad "2o AC4: a carried rename read as a drain and a gain: ${out//$'\n'/ | }"; ok
run_ll_reset; git -C "$LLR" mv a.sh b.sh && git -C "$LLR" rm -q --cached memory/project/fx-sites.txt
ll_before=$(cksum < "$LLR/memory/project/fx-sites.txt")
out=$(run_ll carry fx-sites)
ll_after=$(cksum < "$LLR/memory/project/fx-sites.txt"); run_ll_reset
{ [ "${out##*$'\n'}" = rc=2 ] && grep -q 'memory/project/fx-sites.txt is not a tracked home' <<<"$out" \
  && [ "$ll_before" = "$ll_after" ]; } \
  || bad "2o AC4: carry over an untracked home did not exit 2 naming it with the file's bytes unchanged: ${out//$'\n'/ | }"; ok
# AC9 — a population registered only in the govkit registry, one whose kit sits outside the others'
# parent, and a kit table declaring the first one's home.
out=$(run_ll read fx-keys)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "x:120${T}1${T}abcdef12${T}seeded" <<<"$out"; } \
  || bad "2o AC9 AC10: read fx-keys, registered in the govkit registry with ref verbatim, did not print its row and exit 0: ${out//$'\n'/ | }"; ok
out=$(run_ll read fx-recall)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "alpha${T}1${T}abcdef12${T}seeded" <<<"$out"; } \
  || bad "2o AC9: read fx-recall, registered in scripts/recall/kit.toml, did not print its row and exit 0: ${out//$'\n'/ | }"; ok
build_ll_table fx-dup key '"ref"' declared-set memory/project/fx-keys.txt >> "$LLR/tools/fx/kit.toml"
out=$(run_ll read fx-keys); run_ll_reset
{ [ "${out##*$'\n'}" = rc=2 ] && grep -q "declare one home memory/project/fx-keys.txt" <<<"$out" \
  && grep -q "tools/$LL_DEPLOYER/registry.toml: \[\[ledger\]\] 'fx-keys'" <<<"$out" && grep -q "tools/fx/kit.toml: \[\[ledger\]\] 'fx-dup'" <<<"$out"; } \
  || bad "2o AC9: two tables declaring one home did not exit 2 naming both: ${out//$'\n'/ | }"; ok
# AC10 — verbatim is per field and per registration: a second population's line-number key, a
# verbatim registration's other field, and a verbatim entry outside the fields.
printf 'a.sh\t120\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-sites.txt"
out=$(run_ll read fx-sites); run_ll_reset
{ [ "${out##*$'\n'}" = rc=1 ] && grep -q 'line 4: a key field reads as a line number' <<<"$out"; } \
  || bad "2o AC10: a site key field 120 with no verbatim read clean: ${out//$'\n'/ | }"; ok
out=$(run_ll read fx-refs)
[ "${out##*$'\n'}" = rc=0 ] || bad "2o AC10: read fx-refs over its verbatim ref did not exit 0: ${out//$'\n'/ | }"; ok
printf 'y:8\tz:9\t1\tabcdef12\tseeded\n' >> "$LLR/memory/project/fx-refs.txt"
out=$(run_ll read fx-refs); run_ll_reset
{ [ "${out##*$'\n'}" = rc=1 ] && grep -q 'line 3: a key field reads as a line number' <<<"$out"; } \
  || bad "2o AC10: verbatim ref waived the line-number refusal on the note field too: ${out//$'\n'/ | }"; ok
build_ll_table fx-keys key '"ref"' declared-set memory/project/fx-keys.txt '"nope"' > "$LLR/tools/$LL_DEPLOYER/registry.toml"
out=$(run_ll read fx-keys); run_ll_reset
{ [ "${out##*$'\n'}" = rc=2 ] && grep -q "tools/$LL_DEPLOYER/registry.toml: \[\[ledger\]\] 'fx-keys': verbatim names nope, not in its fields" <<<"$out"; } \
  || bad "2o AC10: a verbatim entry outside the fields was accepted: ${out//$'\n'/ | }"; ok
# The verb a work order's legacy slot is read from (TOOL-dFurnishedOrders-73 S5), whose own suite stands a stub in for
# it: the canonical and the memory-tree kit's copy each run over the fixture's registrations and two more, one whose
# home is unarmed and one whose home is absent, print the same list, `seeded` for an armed home alone; and the kit's
# copy reads the armed population the slot then asks for. RED against the `seeded` test inverted in the canonical block.
{ build_ll_table fx-unarmed key '"name"' append-only memory/project/fx-unarmed.txt
  build_ll_table fx-absent key '"name"' append-only memory/project/fx-absent.txt; } >> "$LLR/tools/fx/kit.toml"
{ build_ll_ledger fx-unarmed key name append-only; printf '# unarmed · the seed failed · abcdef12\n'; } > "$LLR/memory/project/fx-unarmed.txt"
ll_want="rc=0
fx-absent memory/project/fx-absent.txt name False
fx-keys memory/project/fx-keys.txt ref True
fx-merged memory/project/fx-merged.txt path,section,check True
fx-recall memory/project/fx-recall.txt name True
fx-refs memory/project/fx-refs.txt ref,note True
fx-sites memory/project/fx-sites.txt path,delimiter True
fx-unarmed memory/project/fx-unarmed.txt name False"
for ll_copy in "$HERE/legacy_ledger.py" "$ROOT/$MEMTREE_DIR/legacy_ledger.py"; do
  out=$(read_ll_registrations "$ll_copy")
  [ "$out" = "$ll_want" ] || bad "2o registrations: $ll_copy did not list each registration with its home, fields and seeded: ${out//$'\n'/ | }"; ok
done
out=$(LL_PY="$ROOT/$MEMTREE_DIR/legacy_ledger.py" run_ll read fx-recall); run_ll_reset
[ "$out" = "alpha${T}1${T}abcdef12${T}seeded"$'\n'rc=0 ] \
  || bad "2o registrations: the memory-tree kit's copy did not read fx-recall's one row and exit 0: ${out//$'\n'/ | }"; ok
# AC7 — the parity cut sees one byte changed in the gate-lint copy.
sed 's/^KEY_KINDS = /KEY_KINDZ = /' "$ROOT/${PFX}$LL_GATE_LINT/legacy_ledger.py" > "$TMP/ll-drift.py"
{ [ "$(blk legacy_ledger_py "$ROOT/${PFX}$LL_GATE_LINT/legacy_ledger.py")" = "$(blk legacy_ledger_py "$HERE/legacy_ledger.py")" ] \
  && [ "$(blk legacy_ledger_py "$TMP/ll-drift.py")" != "$(blk legacy_ledger_py "$HERE/legacy_ledger.py")" ]; } \
  || bad "2o AC7: the legacy_ledger_py cut did not hold the gate-lint copy identical, or missed one changed byte"; ok

# ---- 2o, the seed (TOOL-dWitnessedBar-15 AC1 to AC6) ---------------------------------------------
# The same fixture gains `fx-seed` (key `name`, shrink-only, home in memory/project/), whose seed argv
# prints one `<key> TAB 1` row per word of seed-keys.txt and fails or reports a dead probe on a mode
# file, and `q`, whose `seed = []`. The argv names this host's interpreter by `sys.executable`, in a TOML
# literal string so a Windows path's backslashes stay. The policy cases land their policy file on the
# remote's main, which the reader takes, and run last. WHAT THIS DOES NOT CHECK: the 600 s bound, since
# no seed here hangs; a killed run, beyond `write_rows`' temp file and `os.replace`.
run_ll_reset
LL_EXE=$("$REALPY" -c 'import sys; print(sys.executable)' | tr -d '\r')
cat > "$LLR/fxseed.py" <<'PY'
import pathlib, sys
mode = pathlib.Path("seed-mode.txt")
said = mode.read_text().strip() if mode.exists() else ""
if said == "fail":
    sys.exit(1)
if said == "dead":
    print("dead probe: no files")
    sys.exit(0)
for word in pathlib.Path("seed-keys.txt").read_text().split():
    print(word + "\t1")
PY
build_ll_seeded() { # population home seed-literal -> one [[ledger]] table with a seed argv
  printf '[[ledger]]\npopulation = "%s"\nleg = "fx leg"\nseed = %s\nkey = "key"\nfields = ["name"]\ndrain = "none"\ndirection = "shrink-only"\nhome = "%s"\n\n' "$1" "$3" "$2"
}
LL_SEEDARGV="['$LL_EXE', 'fxseed.py']"
{ build_ll_seeded fx-seed memory/project/fx-seed.txt "$LL_SEEDARGV"; build_ll_seeded q memory/project/q.txt '[]'; } >> "$LLR/tools/fx/kit.toml"
printf 'a\nb\n' > "$LLR/seed-keys.txt"
write_ll_commit() { git -C "$LLR" add -A && git -C "$LLR" -c user.email=t@e -c user.name=t commit -q --no-verify -m "$1"; }
write_ll_commit "seed fixture" || bad "2o seed: the seed fixture could not be committed"; ok
LL_SEEDED="$LLR/memory/project/fx-seed.txt"
ll_head=$(git -C "$LLR" rev-parse HEAD)
# AC1 — a first seed writes the header and both rows, each with HEAD's sha and `seeded`.
out=$(run_ll seed --population fx-seed)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed fx-seed 2" <<<"$out" \
  && [ "$(head -1 "$LL_SEEDED")" = "$(build_ll_ledger fx-seed key name shrink-only)" ] \
  && grep -qxF "a${T}1${T}${ll_head}${T}seeded" "$LL_SEEDED" && grep -qxF "b${T}1${T}${ll_head}${T}seeded" "$LL_SEEDED"; } \
  || bad "2o seed AC1: a first seed did not print armed fx-seed 2 and write two rows stamped $ll_head seeded: ${out//$'\n'/ | }"; ok
write_ll_commit "seeded" || bad "2o seed: the seeded home could not be committed"; ok
# AC2 — an offence the seed would now measure, committed: a rerun leaves the armed home byte-identical.
cp "$LL_SEEDED" "$LL/fx-seed.before"
printf 'a\nb\nc\n' > "$LLR/seed-keys.txt"; write_ll_commit "planted c" || bad "2o seed: the planted key could not be committed"; ok
ll_head2=$(git -C "$LLR" rev-parse HEAD)
out=$(run_ll seed --population fx-seed)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "present fx-seed" <<<"$out" && cmp -s "$LL/fx-seed.before" "$LL_SEEDED"; } \
  || bad "2o seed AC2: a rerun over an armed home re-seeded it, laundering the planted key: ${out//$'\n'/ | }"; ok
# AC3 — widened: only the key the home lacks is added, stamped with the new sha and widened:R1.
out=$(run_ll seed --population fx-seed --widen R1)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "widened fx-seed c" <<<"$out" \
  && head -3 "$LL_SEEDED" | cmp -s - "$LL/fx-seed.before" \
  && grep -qxF "c${T}1${T}${ll_head2}${T}widened:R1" "$LL_SEEDED" && [ "$(wc -l < "$LL_SEEDED")" -eq 4 ]; } \
  || bad "2o seed AC3: --widen R1 did not add c alone, stamped $ll_head2 widened:R1, with the first rows unchanged: ${out//$'\n'/ | }"; ok
run_ll_reset
# AC4 — a seed that exits 1, then one reporting a dead probe: the home holds the header and one unarmed
# line and no row; with the seed repaired, a rerun arms it.
rm -f "$LL_SEEDED"; printf 'fail\n' > "$LLR/seed-mode.txt"
out=$(run_ll seed --population fx-seed)
{ [ "${out##*$'\n'}" = rc=1 ] && grep -qxF "unarmed fx-seed exit 1" <<<"$out" && [ "$(wc -l < "$LL_SEEDED")" -eq 2 ] \
  && grep -qxF "# unarmed · exit 1 · $ll_head2" "$LL_SEEDED" && ! grep -q "$T" "$LL_SEEDED"; } \
  || bad "2o seed AC4: a seed exiting 1 did not leave the header and one unarmed line: ${out//$'\n'/ | }"; ok
printf 'dead\n' > "$LLR/seed-mode.txt"
out=$(run_ll seed --population fx-seed)
{ [ "${out##*$'\n'}" = rc=1 ] && grep -qxF "unarmed fx-seed dead probe" <<<"$out" \
  && grep -qxF "# unarmed · dead probe · $ll_head2" "$LL_SEEDED" && ! grep -q "$T" "$LL_SEEDED"; } \
  || bad "2o seed AC4: a seed reporting a dead probe read armed or left rows: ${out//$'\n'/ | }"; ok
rm -f "$LLR/seed-mode.txt"
out=$(run_ll seed --population fx-seed)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed fx-seed 3" <<<"$out" && ! grep -q '^# unarmed' "$LL_SEEDED"; } \
  || bad "2o seed AC4: the repaired seed did not re-arm the unarmed home: ${out//$'\n'/ | }"; ok
run_ll_reset
# AC5, moved to an absent directory by TOOL-dWitnessedBar-47 (its AC3) — a home under a directory that
# does not exist is never written and the directory is never created; with the directory made and
# nothing in it tracked, the same home is seeded, as an adopter seeds into a directory it has just made.
build_ll_seeded fx-nodir nodir/fx-nodir.txt "$LL_SEEDARGV" >> "$LLR/tools/fx/kit.toml"
out=$(run_ll seed --population fx-nodir)
{ [ "${out##*$'\n'}" = rc=1 ] && grep -qxF "unarmed fx-nodir no directory nodir" <<<"$out" && [ ! -e "$LLR/nodir" ]; } \
  || bad "2o seed AC5: a home under an absent directory was written, read armed, or its directory created: ${out//$'\n'/ | }"; ok
mkdir -p "$LLR/nodir"
out=$(run_ll seed --population fx-nodir)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed fx-nodir 3" <<<"$out" && [ -f "$LLR/nodir/fx-nodir.txt" ] \
  && [ -z "$(git -C "$LLR" ls-files -- nodir)" ]; } \
  || bad "2o seed 47 AC3: a home under an existing directory holding no tracked file was not seeded: ${out//$'\n'/ | }"; ok
# TOOL-dWitnessedBar-57 AC10 — a seed home is admitted only inside the work tree, outside its git dir, and
# where `git check-ignore` does not match it: a relative `..` home, an absolute home outside the tree and
# a home under an ignored directory each print their reading and write nothing; an absolute home inside
# the tree is seeded. RED against the directory-exists test alone, which admits all three.
printf 'tmpl\n' > "$LL/tmpl.txt"; printf 'ign/\n' > "$LLR/.gitignore"; mkdir -p "$LLR/ign" "$LL/outside"
for ll_case in "../outside/x|outside the tree " "$LL/abs-out.txt|outside the tree " "ign/x.txt|ignored ign/x.txt" \
    ".git/x.txt|outside the tree "; do
  out=$(run_ll seed --home "${ll_case%%|*}" --copy "$LL/tmpl.txt")
  { [ "${out##*$'\n'}" = rc=1 ] && grep -q "^unarmed .* ${ll_case#*|}" <<<"$out" && [ ! -e "$LL/outside/x" ] \
    && [ ! -e "$LL/abs-out.txt" ] && [ ! -e "$LLR/ign/x.txt" ] && [ ! -e "$LLR/.git/x.txt" ]; } \
    || bad "57 AC10: the seed home ${ll_case%%|*} was written or not read as ${ll_case#*|}: ${out//$'\n'/ | }"; ok
done
out=$(run_ll seed --home "$LLR/nodir/abs.txt" --copy "$LL/tmpl.txt")
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed nodir/abs.txt" <<<"$out" && [ -f "$LLR/nodir/abs.txt" ]; } \
  || bad "57 AC10: an absolute seed home inside the work tree was not armed: ${out//$'\n'/ | }"; ok
# TOOL-dWitnessedBar-62 AC18 (S27, S35) — inside a `git worktree add` fixture, whose `.git` is a gitlink
# FILE naming the common dir, `--home .git` and `--home` naming the git dir of a nested repository each
# print `outside the tree` and leave the gitlink byte-identical; a relative and an absolute in-tree home
# each print `armed`. RED against a string-prefix compare (the absolute in-tree home refused) and against
# a git-dir test alone (the gitlink, no git dir, overwritten).
LLW="$LL/wt"; rm -rf "${LLW:?}"
git -C "$LLR" worktree add -q --detach "$LLW" >/dev/null 2>&1 || bad "62 AC18: the linked worktree could not be added"; ok
mkdir -p "$LLW/wtdir" "$LLW/nested" && git -C "$LLW/nested" init -q && cp "$LLW/.git" "$LL/wt.gitlink"
run_llw() { (cd "$LLW" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "$HERE/legacy_ledger.py" "$@") 2>&1 | tr -d '\r'; echo "rc=${PIPESTATUS[0]}"; }
for ll_home in .git nested/.git; do
  out=$(run_llw seed --home "$ll_home" --copy "$LL/tmpl.txt")
  { [ "${out##*$'\n'}" = rc=1 ] && grep -q "^unarmed .* outside the tree " <<<"$out" && cmp -s "$LL/wt.gitlink" "$LLW/.git"; } \
    || bad "62 AC18: in a linked worktree the seed home $ll_home was written or not read outside the tree: ${out//$'\n'/ | }"; ok
done
for ll_home in wtdir/rel.txt "$LLW/wtdir/abs.txt"; do
  out=$(run_llw seed --home "$ll_home" --copy "$LL/tmpl.txt")
  { [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed wtdir/${ll_home##*/}" <<<"$out" && [ -f "$LLW/wtdir/${ll_home##*/}" ]; } \
    || bad "62 AC18: in a linked worktree the in-tree seed home $ll_home was not armed: ${out//$'\n'/ | }"; ok
done
git -C "$LLR" worktree remove --force "$LLW" >/dev/null 2>&1; rm -rf "${LLW:?}" "$LL/wt.gitlink"
rm -rf "$LLR/.gitignore" "$LLR/ign" "$LLR/nodir/abs.txt" "$LL/outside" "$LL/tmpl.txt"
run_ll_reset
# TOOL-dWitnessedBar-17 S9, AC11 — a seed argv spelling its program `{prefix}/<kit>/<file>` runs where the
# token resolves against the tool root above the running copy. A copy of this directory one level under the
# scratch root's tool root makes that root the prefix, so `{prefix}/fx/fxpfx.py` names the fixture's own file. RED
# where the token stays literal: the argv then names no file, the seed exits non-zero and reads unarmed.
PK="$LLR/tools/${HERE##*/}"; mkdir -p "$PK"; cp "$HERE"/*.py "$PK/" 2>/dev/null
printf 'print("p\\t1")\n' > "$LLR/tools/fx/fxpfx.py"
build_ll_seeded fx-pfx memory/project/fx-pfx.txt "['$LL_EXE', '{prefix}/fx/fxpfx.py']" >> "$LLR/tools/fx/kit.toml"
out=$( (cd "$LLR" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "$PK/legacy_ledger.py" seed --population fx-pfx) 2>&1 | tr -d '\r'; echo "rc=${PIPESTATUS[0]}")
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed fx-pfx 1" <<<"$out" \
  && grep -qxF "p${T}1${T}$(git -C "$LLR" rev-parse HEAD)${T}seeded" "$LLR/memory/project/fx-pfx.txt"; } \
  || bad "2o seed S9: a seed argv's {prefix} did not resolve to the tool root above the running copy: ${out//$'\n'/ | }"; ok
# TOOL-dWitnessedBar-51 S32, AC28 — a seed argv's head `python3` runs as the running interpreter, never a
# PATH lookup that can reach the MS-Store stub, with `{prefix}` resolved and the cwd at the root. RED where
# the head is spelled as written: on a host whose `python3` is the stub the seed exits 9009 and reads
# unarmed, and on any host the child's interpreter can differ from the parent's.
printf '%s\n' 'import os, sys' 'print("p\t1")' 'open("argv-run.txt", "w").write(sys.executable + chr(10) + os.getcwd())' > "$LLR/tools/fx/fxrun.py"
build_ll_seeded fx-run memory/project/fx-run.txt "['python3', '{prefix}/fx/fxrun.py']" >> "$LLR/tools/fx/kit.toml"
out=$( (cd "$LLR" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "$PK/legacy_ledger.py" seed --population fx-run) 2>&1 | tr -d '\r'; echo "rc=${PIPESTATUS[0]}")
ll_parent=$(cd "$LLR" && "$REALPY" -B -c 'import os, sys; print(sys.executable); print(os.getcwd())' | tr -d '\r')
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed fx-run 1" <<<"$out" \
  && [ "$(tr -d '\r' < "$LLR/argv-run.txt")" = "$ll_parent" ]; } \
  || bad "2o seed S32: a python3 head did not run as the running interpreter at the root: ${out//$'\n'/ | } / $(tr '\n' ' ' < "$LLR/argv-run.txt" 2>/dev/null)"; ok
# TOOL-dWitnessedBar-51 S50, AC40 — a registered home that exists and whose first line is no header, a
# legacy-grammar file, is refused: `refused <population>`, exit 2, the home byte-identical. RED where it
# reads `present` (an armed home) or is treated as absent and rewritten.
printf 'p\tthe legacy grammar, a reason column\n' > "$LLR/memory/project/fx-run.txt"; cp "$LLR/memory/project/fx-run.txt" "$LL/fx-run.before"
out=$( (cd "$LLR" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "$PK/legacy_ledger.py" seed --population fx-run) 2>&1 | tr -d '\r'; echo "rc=${PIPESTATUS[0]}")
{ [ "${out##*$'\n'}" = rc=2 ] && grep -q '^refused fx-run header disagrees' <<<"$out" && ! grep -q '^present\|^armed' <<<"$out" \
  && cmp -s "$LL/fx-run.before" "$LLR/memory/project/fx-run.txt"; } \
  || bad "2o seed S50: a legacy-grammar home read present or absent, or was written: ${out//$'\n'/ | }"; ok
rm -f "$LLR/argv-run.txt"
run_ll_reset
# AC6 — `seed = []` under the default, under a landed `refuse`, and with no policy kit resolving.
out=$(run_ll seed --all)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "unarmed q no seed" <<<"$out" && grep -qxF "present fx-seed" <<<"$out"; } \
  || bad "2o seed AC6: seed --all did not print unarmed q no seed and exit 0: ${out//$'\n'/ | }"; ok
mkdir -p "$LLR/.governance"; printf '[retrofit]\nunseeded = "refuse"\n' > "$LLR/.governance/policy.toml"
{ write_ll_commit "refuse" && git -C "$LLR" push -q origin HEAD:main 2>/dev/null && git -C "$LLR" fetch -q origin; } \
  || bad "2o seed AC6: the refuse policy could not be landed on the fixture's remote"; ok
out=$(run_ll seed --all)
{ [ "${out##*$'\n'}" = rc=2 ] && grep -q "retrofit.unseeded is refuse.*: .*\bq\b" <<<"$out" && ! grep -q '^armed\|^present' <<<"$out"; } \
  || bad "2o seed AC6: retrofit.unseeded = refuse let a seed = [] registration through: ${out//$'\n'/ | }"; ok
NK="$LL/nokit/lib"; mkdir -p "$NK"; cp "$HERE"/*.py "$HERE"/*.txt "$NK/" 2>/dev/null
out=$( (cd "$LLR" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B "$NK/legacy_ledger.py" seed --population q) 2>"$LL/nokit.err" | tr -d '\r'; echo "rc=${PIPESTATUS[0]}")
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "unarmed q no seed" <<<"$out" \
  && [ "$(grep -c 'retrofit.unseeded' "$LL/nokit.err")" = 1 ] && grep -q 'no policy kit' "$LL/nokit.err"; } \
  || bad "2o seed AC6: with no policy kit the read was not the default with one stderr line naming retrofit.unseeded: ${out//$'\n'/ | } / $(tr '\n' ' ' < "$LL/nokit.err")"; ok
[ "$(grep -c 'retrofit\.unseeded' "$ROOT/help/policy.md")" = 1 ] \
  || bad "2o seed AC6: help/policy.md does not name retrofit.unseeded on one line of its consumer list"; ok

# ---- 2o, the unborn seed (TOOL-dWitnessedBar-61 AC1 AC2) ------------------------------------------
# A second fixture, a commitless `git init` whose kit table, seed argv and home directory are staged and
# never committed, so `rev-parse --verify -q HEAD` exits 1 printing nothing: the seed stamps the null SHA
# and says so, a failed seed's unarmed line carries it, and once committed a rerun leaves the home
# byte-identical while --widen stamps the new HEAD. Red when the seed takes its sha from a bare HEAD
# read again. WHAT THIS DOES NOT CHECK: an unborn HEAD in a reftable repository, or under a git release
# answering the unborn probes otherwise; a broken HEAD is the corrupt-HEAD block's, below.
LLU="$LL/unborn"; LL_NULL=0000000000000000000000000000000000000000
mkdir -p "$LLU/tools/fx" "$LLU/memory/project"
git init -q "$LLU" && git -C "$LLU" config core.autocrlf false
cp "$LLR/fxseed.py" "$LLU/"; build_ll_seeded p memory/project/p.txt "$LL_SEEDARGV" > "$LLU/tools/fx/kit.toml"
printf 'a\nb\n' > "$LLU/seed-keys.txt"; : > "$LLU/memory/project/.keep"; git -C "$LLU" add -A
LL_UHOME="$LLU/memory/project/p.txt"
out=$(LLR="$LLU" run_ll seed --population p)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "armed p 2" <<<"$out" && [ "$(grep -c 'HEAD is unborn' <<<"$out")" = 1 ] \
  && grep -qxF "a${T}1${T}${LL_NULL}${T}seeded" "$LL_UHOME" && grep -qxF "b${T}1${T}${LL_NULL}${T}seeded" "$LL_UHOME"; } \
  || bad "2o unborn AC1: a seed on an unborn HEAD did not print armed p 2 and HEAD is unborn with two null-SHA rows: ${out//$'\n'/ | }"; ok
out=$(LLR="$LLU" run_ll read p)
{ [ "${out##*$'\n'}" = rc=0 ] && [ "$(grep -c "${T}${LL_NULL}${T}seeded" <<<"$out")" = 2 ]; } \
  || bad "2o unborn AC1: read_rows did not return the two null-SHA rows: ${out//$'\n'/ | }"; ok
# TOOL-dWitnessedBar-63 AC23 (S32, S33) — the streams read apart, through `run_seed_cli` itself: a symbolic
# `--sha HEAD` exits 2 naming --sha and writes no home; then on the unborn HEAD every stdout line is a
# population's and `HEAD is unborn` is on stderr. RED where the unborn line lands on the status stream.
run_ll_py() { # python source · arg... -> rc=<exit>; at $LLU with legacy_ledger imported as L, stdout and stderr CR-cut into $LL/py.out and $LL/py.err
  local rc
  (cd "$LLU" && env -u GOV_REMOTE -u GOV_DEFAULT_BRANCH "$REALPY" -B -c 'import os, sys; sys.path.insert(0, sys.argv[1]); import legacy_ledger as L
'"$1" "$HERE" "${@:2}") >"$LL/py.raw" 2>"$LL/py.rawerr"; rc=$?
  tr -d '\r' < "$LL/py.raw" > "$LL/py.out"; tr -d '\r' < "$LL/py.rawerr" > "$LL/py.err"; echo "rc=$rc"
}
rm -f "$LL_UHOME"
out=$(run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p", "--sha", "HEAD"], "."))')
{ [ "$out" = rc=2 ] && grep -q -- '--sha' "$LL/py.err" && [ ! -e "$LL_UHOME" ]; } \
  || bad "63 AC23: seed --sha HEAD did not exit 2 naming --sha with no home written: $out / $(tr '\n' ' ' < "$LL/py.err")"; ok
out=$(run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p"], "."))')
{ [ "$out" = rc=0 ] && grep -qxF "armed p 2" "$LL/py.out" && ! grep -qvE '^(armed|present|widened|unarmed) ' "$LL/py.out" \
  && grep -q 'HEAD is unborn' "$LL/py.err"; } \
  || bad "63 AC23: on an unborn HEAD a stdout line is no population's or stderr lacks HEAD is unborn: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
rm -f "$LL_UHOME"; printf 'fail\n' > "$LLU/seed-mode.txt"
out=$(LLR="$LLU" run_ll seed --population p)
ll_state=$("$REALPY" -B -c 'import sys; sys.path.insert(0, sys.argv[1]); import legacy_ledger as L; print(L.read_home_state(sys.argv[2]))' "$HERE" "$LL_UHOME" | tr -d '\r')
{ [ "${out##*$'\n'}" = rc=1 ] && grep -qxF "unarmed p exit 1" <<<"$out" && grep -qxF "# unarmed · exit 1 · $LL_NULL" "$LL_UHOME" \
  && [ "$ll_state" = unarmed ]; } \
  || bad "2o unborn AC1: a failed seed on an unborn HEAD did not leave an unarmed line carrying the null SHA, read unarmed: ${out//$'\n'/ | } / $ll_state"; ok
rm -f "$LLU/seed-mode.txt"
out=$(LLR="$LLU" run_ll seed --population p)
grep -qxF "armed p 2" <<<"$out" || bad "2o unborn: the repaired seed did not re-arm the unborn home: ${out//$'\n'/ | }"; ok
git -C "$LLU" add -A && git -C "$LLU" -c user.email=t@e -c user.name=t commit -q --no-verify -m first \
  || bad "2o unborn AC2: the unborn fixture could not be committed"; ok
cp "$LL_UHOME" "$LL/p.before"; ll_uhead=$(git -C "$LLU" rev-parse HEAD)
out=$(LLR="$LLU" run_ll seed --population p)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "present p" <<<"$out" && ! grep -q 'HEAD is unborn' <<<"$out" \
  && cmp -s "$LL/p.before" "$LL_UHOME"; } \
  || bad "2o unborn AC2: a seed after the first commit re-dated the null-SHA home: ${out//$'\n'/ | }"; ok
printf 'a\nb\nc\n' > "$LLU/seed-keys.txt"
out=$(LLR="$LLU" run_ll seed --population p --widen R1)
{ [ "${out##*$'\n'}" = rc=0 ] && grep -qxF "c${T}1${T}${ll_uhead}${T}widened:R1" "$LL_UHOME" \
  && head -3 "$LL_UHOME" | cmp -s - "$LL/p.before"; } \
  || bad "2o unborn AC2: --widen R1 did not stamp c at the new HEAD with a and b keeping the null SHA: ${out//$'\n'/ | }"; ok

# ---- 2o, the corrupt HEAD (TOOL-dWitnessedBar-64 AC1) ------------------------------------------------
# Five fresh `git init`s, each holding the unborn fixture's registration `p` staged and never committed.
# Four have HEAD broken one way: the branch file holding `garbage`; holding forty `1`s, an object that
# does not exist; holding `ref: refs/heads/other` while `other` points back; `.git/HEAD` itself holding
# forty `1`s; the fifth, `chain`, arms (below). Through the CLI's `main`, each of the four broken ones
# exits 1 with one stdout line `unarmed p no HEAD: <reason>`, that reason and `; nothing written` on
# stderr, no home, and no file outside `.git` holding
# the null SHA or the dangling one; the detached fixture's reason is `git symbolic-ref exited 1`. RED
# against a seed reading a silent rev-parse exit 1 as unborn, or stamping the SHA a bare HEAD read
# prints. WHAT THIS DOES NOT CHECK: a reftable repository, where no branch file exists to break, and a
# git release answering these states with other exit codes or words.
# TOOL-dWitnessedBar-67 S6, AC5: no git config of the machine reshapes a fixture here or below. Each is
# made by `run_planted_git -c init.defaultBranch=master init -q --ref-format=files`, so it is files-backed by
# construction and `git rev-parse --show-ref-format` must print `files`; each branch file is `.git/` plus
# `git symbolic-ref HEAD`'s output, never a literal branch; and every git call to the block's end runs
# with `GIT_CONFIG_NOSYSTEM=1` and `GIT_CONFIG_GLOBAL` naming an empty scratch file, unset after it.
# A fifth fixture, `chain`, holds only the branch file `ref: refs/heads/other` with no `other`: a commit
# would create `other`, so the seed reads it as unborn and arms p at the null SHA (S13, AC11).
# TOOL-dWitnessedBar-73 S1, S2 (AC1, AC2): the branch flag and the branch-file read are graded apart.
# Under the plant, each fixture's `git symbolic-ref HEAD`, and `child`'s below, must print
# `refs/heads/master`, so a builder without `-c init.defaultBranch=master` reds naming the fixture and
# `refs/heads/main`; and every fixture but `detached`, which writes `.git/HEAD`, must hold a file at
# `.git/` plus that output after its write, so a literal branch name its HEAD does not name reds.
LL_DANGLING=1111111111111111111111111111111111111111
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL="$LL/fixture-global"; : > "$GIT_CONFIG_GLOBAL"
# TOOL-dWitnessedBar-71 S1, S2: the hostile git config AC5 names, planted at command scope, which S6's
# isolation above does not mask. `run_planted_git` prefixes git's environment config pairs to its one
# call, so the suite's environment after it, a caller's own count and pairs included, is untouched. The
# in-effect proof: a plain `run_planted_git init -q` must read `reftable` and `refs/heads/main`, or the
# arm fails naming the plant and grades no AC5 fixture, so a staged break of a fixture's
# `--ref-format=files` cannot pass for want of a hostile default. WHAT THIS DOES NOT CHECK: a config
# scope other than command scope, and a git without `--show-ref-format`, which fails the proof rather
# than passing.
run_planted_git() {
  GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=init.defaultRefFormat GIT_CONFIG_VALUE_0=reftable GIT_CONFIG_KEY_1=init.defaultBranch GIT_CONFIG_VALUE_1=main git "$@"
}
ll_planted=0; LLP="$LL/planted"
run_planted_git init -q "$LLP" >/dev/null 2>&1
ll_pfmt=$(git -C "$LLP" rev-parse --show-ref-format 2>&1 | tr -d '\r'); ll_pref=$(git -C "$LLP" symbolic-ref HEAD 2>&1 | tr -d '\r')
if [ "$ll_pfmt" = reftable ] && [ "$ll_pref" = refs/heads/main ]; then ll_planted=1
else bad "resolve-python: the hostile git config is not in effect (71 S2: a planted git init read '$ll_pfmt' and '$ll_pref', not reftable and refs/heads/main)"; fi; ok
for ll_fx in garbage missing loop detached chain; do
  LLC="$LL/corrupt-$ll_fx"; mkdir -p "$LLC/tools/fx" "$LLC/memory/project"
  run_planted_git -c init.defaultBranch=master init -q --ref-format=files "$LLC" && git -C "$LLC" config core.autocrlf false
  cp "$LLR/fxseed.py" "$LLC/"; build_ll_seeded p memory/project/p.txt "$LL_SEEDARGV" > "$LLC/tools/fx/kit.toml"
  printf 'a\nb\n' > "$LLC/seed-keys.txt"; : > "$LLC/memory/project/.keep"; git -C "$LLC" add -A
  ll_fmt=$(git -C "$LLC" rev-parse --show-ref-format 2>&1 | tr -d '\r')
  [ "$ll_planted" = 0 ] || [ "$ll_fmt" = files ] || bad "67 AC5: the $ll_fx fixture read ref format '$ll_fmt', not files"; ok
  ll_ref=$(git -C "$LLC" symbolic-ref HEAD | tr -d '\r')
  [ "$ll_planted" = 0 ] || [ "$ll_ref" = refs/heads/master ] \
    || bad "73 AC1: the $ll_fx fixture's HEAD names '$ll_ref', not refs/heads/master, so its builder's -c init.defaultBranch=master did not hold under the plant"; ok
  case $ll_fx in
    garbage) printf 'garbage\n' > "$LLC/.git/$ll_ref" ;;
    missing) printf '%s\n' "$LL_DANGLING" > "$LLC/.git/$ll_ref" ;;
    loop) printf 'ref: refs/heads/other\n' > "$LLC/.git/$ll_ref"; printf 'ref: %s\n' "$ll_ref" > "$LLC/.git/refs/heads/other" ;;
    detached) printf '%s\n' "$LL_DANGLING" > "$LLC/.git/HEAD" ;;
    chain) printf 'ref: refs/heads/other\n' > "$LLC/.git/$ll_ref" ;;
  esac
  [ "$ll_fx" = detached ] || [ -f "$LLC/.git/$ll_ref" ] \
    || bad "73 AC2: the $ll_fx fixture wrote no branch file at .git/$ll_ref, the ref its HEAD names"; ok
  out=$(LLU="$LLC" run_ll_py 'sys.exit(L.main(["legacy_ledger.py", "seed", "--population", "p"]))')
  if [ "$ll_fx" = chain ]; then
    { [ "$out" = rc=0 ] && grep -qxF "armed p 2" "$LL/py.out" && ! grep -q Traceback "$LL/py.err" \
      && grep -qxF "a${T}1${T}${LL_NULL}${T}seeded" "$LLC/memory/project/p.txt" \
      && grep -qxF "b${T}1${T}${LL_NULL}${T}seeded" "$LLC/memory/project/p.txt" \
      && [ ! -e "$LLC/.git/refs/heads/other" ]; } \
      || bad "67 AC11: a seed on the one-file chain, the branch file naming a ref that does not exist yet, did not arm p with two null-SHA rows: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
    continue
  fi
  ll_reason=$(sed -n 's/^unarmed p no HEAD: //p' "$LL/py.out")
  { [ "$out" = rc=1 ] && [ "$(wc -l < "$LL/py.out")" -eq 1 ] && [ -n "$ll_reason" ] \
    && grep -qxF "legacy_ledger: p: no HEAD: $ll_reason; nothing written" "$LL/py.err" && [ ! -e "$LLC/memory/project/p.txt" ] \
    && [ -z "$(grep -rl --exclude-dir=.git -e "$LL_NULL" -e "$LL_DANGLING" "$LLC")" ] \
    && { [ "$ll_fx" != detached ] || [ "$ll_reason" = "git symbolic-ref exited 1" ]; }; } \
    || bad "64 AC1: a seed on the $ll_fx HEAD did not exit 1 with one no-HEAD line and its reason, or wrote a home or a null or dangling SHA: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
done
# TOOL-dWitnessedBar-67 AC7 (S8): `seed --all` over two registrations in the `garbage` fixture resolves its
# root, reads HEAD once and gives each registration its own `unarmed <name> no HEAD: ` line with one
# reason, writing no home. RED against an `--all` printing nothing where a root resolves, stopping at its
# first population, or reading HEAD per population.
LLC="$LL/corrupt-garbage"
build_ll_seeded x1 memory/project/x1.txt "$LL_SEEDARGV" >> "$LLC/tools/fx/kit.toml"; git -C "$LLC" add -A
out=$(LLU="$LLC" run_ll_py 'sys.exit(L.run_seed_cli(["--all"], "."))')
ll_reasons=$(sed -n 's/^unarmed [^ ]* no HEAD: //p' "$LL/py.out" | sort -u)
{ [ "$out" = rc=1 ] && [ "$(wc -l < "$LL/py.out")" -eq 2 ] && grep -q '^unarmed p no HEAD: .' "$LL/py.out" \
  && grep -q '^unarmed x1 no HEAD: .' "$LL/py.out" && [ -n "$ll_reasons" ] && [ "$(printf '%s\n' "$ll_reasons" | wc -l)" -eq 1 ] \
  && [ ! -e "$LLC/memory/project/p.txt" ] && [ ! -e "$LLC/memory/project/x1.txt" ] && ! grep -q Traceback "$LL/py.err"; } \
  || bad "67 AC7: seed --all over p and x1 on the garbage HEAD did not give each one no-HEAD line with one reason and no home: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
# TOOL-dWitnessedBar-73 S23 (AC21): the same route over no registration. A files-backed `git init` whose
# branch file holds `garbage`, one file staged and no `kit.toml`: `seed --all` prints nothing on stdout,
# `seed: no HEAD: <reason>` on stderr, and exits 0, nothing being left unarmed; the populated case above
# exits 1 after its two lines (§8 F2). RED against an empty case silent on both streams, as it was.
LLE="$LL/corrupt-empty"; mkdir -p "$LLE"
{ run_planted_git -c init.defaultBranch=master init -q --ref-format=files "$LLE" && git -C "$LLE" config core.autocrlf false \
  && printf 'x\n' > "$LLE/f.txt" && git -C "$LLE" add f.txt && ll_eref=$(git -C "$LLE" symbolic-ref HEAD | tr -d '\r') \
  && printf 'garbage\n' > "$LLE/.git/$ll_eref"; } || bad "73 AC21: the registration-less garbage fixture could not be built"; ok
out=$(LLU="$LLE" run_ll_py 'sys.exit(L.main(["legacy_ledger.py", "seed", "--all"]))')
{ [ "$out" = rc=0 ] && [ ! -s "$LL/py.out" ] && grep -q '^seed: no HEAD: .' "$LL/py.err" && ! grep -q Traceback "$LL/py.err"; } \
  || bad "73 AC21: seed --all on a garbage HEAD with no registration did not exit 0 with stdout empty and seed: no HEAD: on stderr: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
# TOOL-dWitnessedBar-73 S11 (AC11): the later probes' failures, in the unborn `chain`, the one fixture
# whose seed reaches all three probes. A stand-in for `subprocess.run` raising `TimeoutExpired`, then
# one raising `OSError`, replaces the call whose argv holds `symbolic-ref`, then the one holding
# `for-each-ref`, as unit 65 AC7's two replace the `--verify` call: each gives the one no-HEAD line
# `_run_git`'s exit-127 route reads, `git not runnable: `, and no Traceback. RED against a seed bounding
# only the `rev-parse` call, so a later probe's failure escapes.
for ll_fx in symbolic-ref:timeout symbolic-ref:oserror for-each-ref:timeout for-each-ref:oserror; do
  out=$(LLU="$LL/corrupt-chain" run_ll_py '_run = L.subprocess.run
def run(argv, **kw):
    if sys.argv[2] not in argv:
        return _run(argv, **kw)
    if sys.argv[3] == "timeout":
        raise L.subprocess.TimeoutExpired(argv, 60)
    raise OSError(8, "planted exec failure")
L.subprocess.run = run
sys.exit(L.run_seed_cli(["--population", "p"], "."))' "${ll_fx%%:*}" "${ll_fx#*:}")
  { [ "$out" = rc=1 ] && grep -q '^unarmed p no HEAD: git not runnable: ' "$LL/py.out" && ! grep -q Traceback "$LL/py.err"; } \
    || bad "73 AC11: seed in the chain fixture under a ${ll_fx#*:} ${ll_fx%%:*} call did not read no HEAD: git not runnable: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
done

# ---- 2o, the bounded git calls, the child-ref reason and the hex-named refs (TOOL-dWitnessedBar-67) ----
# A one-commit fixture, `child`, built as the corrupt-HEAD block builds its own. AC6 (S7): a stand-in for
# `subprocess.run` records the `timeout` of every call whose argv opens with `git`, through the seed with
# `--sha` at its HEAD and the seed in the `missing` fixture: each call carries `timeout=60`. AC16 (S18):
# after `git branch a/b` and `git symbolic-ref HEAD refs/heads/a`, the seed reads no HEAD with the reason
# `git for-each-ref listed <row>`, the row naming `refs/heads/a/b`. AC8 (S9): with HEAD back on its branch,
# a second commit, and branches `deadbeef` and `cafe1234` at HEAD~1, whose sha starts with neither, each
# `--sha` exits 2 naming --sha and writes no home. RED against a git call with no timeout, a reason
# reading `exited 0`, and a `--sha` stamped from a ref its hex only names. WHAT THIS DOES NOT CHECK: a
# git that hangs past the bound, or an exact-match `for-each-ref`, which no seed call runs.
LLK="$LL/child"; mkdir -p "$LLK/tools/fx" "$LLK/memory/project"
{ run_planted_git -c init.defaultBranch=master init -q --ref-format=files "$LLK" && git -C "$LLK" config core.autocrlf false \
  && cp "$LLR/fxseed.py" "$LLK/" && build_ll_seeded p memory/project/p.txt "$LL_SEEDARGV" > "$LLK/tools/fx/kit.toml" \
  && printf 'a\nb\n' > "$LLK/seed-keys.txt" && : > "$LLK/memory/project/.keep" && git -C "$LLK" add -A \
  && git -C "$LLK" -c user.email=t@e -c user.name=t commit -q --no-verify -m one; } \
  || bad "67: the one-commit child fixture could not be built"; ok
ll_fmt=$(git -C "$LLK" rev-parse --show-ref-format 2>&1 | tr -d '\r')
[ "$ll_planted" = 0 ] || [ "$ll_fmt" = files ] || bad "67 AC5: the child fixture read ref format '$ll_fmt', not files"; ok
ll_kref=$(git -C "$LLK" symbolic-ref HEAD | tr -d '\r'); ll_khead=$(git -C "$LLK" rev-parse HEAD | tr -d '\r')
[ "$ll_planted" = 0 ] || [ "$ll_kref" = refs/heads/master ] \
  || bad "73 AC1: the child fixture's HEAD names '$ll_kref', not refs/heads/master, so its builder's -c init.defaultBranch=master did not hold under the plant"; ok
# TOOL-dWitnessedBar-73 S4, S5 (AC4, AC5): the recorder records each call's argv, past `git -C <root>`,
# beside its `timeout`, one `git call <args> timeout <t>` line each. In `corrupt-missing` the set holds
# root discovery, `rev-parse --show-toplevel`, and the registration read, `ls-files -z`, each at 60,
# the calls `_run_git` bounds beside the SHA resolution. Across the `--sha` seed in `child`, the seed in
# `corrupt-missing` and the seed in the unborn `chain`, the union holds each member unit 67 S7 names:
# the HEAD probe `rev-parse --verify --quiet HEAD^{commit}`, `symbolic-ref`, `for-each-ref` and the
# `--sha` resolution `rev-parse --verify --quiet <sha>^{commit}`, and a missing member fails naming it.
# RED against a `for-each-ref` spawned outside `subprocess.run`. WHAT THIS DOES NOT CHECK: a spawn
# through a `subprocess` helper that itself calls `run`, such as `check_output`, which records as a call.
LL_RECORD='_run, _calls = L.subprocess.run, []
def run(argv, **kw):
    if argv and argv[0] == "git":
        _calls.append((list(argv), kw.get("timeout")))
    return _run(argv, **kw)
L.subprocess.run = run
rc = L.run_seed_cli(sys.argv[2:], ".")
print("git calls %d timeouts %s" % (len(_calls), sorted(set(repr(t) for _, t in _calls))))
for argv, t in _calls:
    print("git call %s timeout %r" % (" ".join(argv[3:] if argv[1:2] == ["-C"] else argv[1:]), t))
sys.exit(rc)'
ll_union=
for ll_fx in child corrupt-missing corrupt-chain; do
  ll_args=(--population p); [ "$ll_fx" != child ] || ll_args+=(--sha "$ll_khead")
  out=$(LLU="$LL/$ll_fx" run_ll_py "$LL_RECORD" "${ll_args[@]}")
  { grep -qE "^git calls ([2-9]|[1-9][0-9]+) timeouts \['60'\]$" "$LL/py.out" && ! grep -q Traceback "$LL/py.err"; } \
    || bad "67 AC6: a git call of the seed ${ll_args[*]} in the $ll_fx fixture ran without timeout=60: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
  ll_union+=$(grep '^git call ' "$LL/py.out")$'\n'
  [ "$ll_fx" != corrupt-missing ] \
    || { grep -qxF 'git call rev-parse --show-toplevel timeout 60' "$LL/py.out" && grep -qxF 'git call ls-files -z timeout 60' "$LL/py.out"; } \
    || bad "73 AC4: the seed in corrupt-missing recorded no rev-parse --show-toplevel or no ls-files -z call at timeout 60: $(grep '^git call ' "$LL/py.out" | tr '\n' '|')"; ok
done
[ -n "${ll_union//$'\n'/}" ] || bad "73 AC5: the recorder recorded no git call across child, corrupt-missing and corrupt-chain"; ok
for ll_m in "HEAD^{commit}:rev-parse --verify --quiet HEAD^{commit} " "symbolic-ref:symbolic-ref " "for-each-ref:for-each-ref " \
            "--sha ^{commit}:rev-parse --verify --quiet $ll_khead^{commit} "; do
  grep -qF "git call ${ll_m#*:}" <<<"$ll_union" \
    || bad "73 AC5: the recorded git calls across child, corrupt-missing and corrupt-chain hold no ${ll_m%%:*} call: ${ll_union//$'\n'/|}"; ok
done
rm -f "$LLK/memory/project/p.txt"
git -C "$LLK" branch a/b && git -C "$LLK" symbolic-ref HEAD refs/heads/a || bad "67 AC16: the child ref could not be planted"; ok
out=$(LLU="$LLK" run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p"], "."))')
{ [ "$out" = rc=1 ] && grep -q '^unarmed p no HEAD: git for-each-ref listed .*refs/heads/a/b' "$LL/py.out" \
  && [ ! -e "$LLK/memory/project/p.txt" ]; } \
  || bad "67 AC16: a seed whose unborn HEAD for-each-ref matches by prefix did not name the listed refs/heads/a/b: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
git -C "$LLK" symbolic-ref HEAD "$ll_kref" && git -C "$LLK" -c user.email=t@e -c user.name=t commit -q --no-verify --allow-empty -m two \
  && git -C "$LLK" branch deadbeef HEAD~1 && git -C "$LLK" branch cafe1234 HEAD~1 || bad "67 AC8: the hex-named refs could not be planted"; ok
for ll_sha in deadbeef cafe1234; do
  out=$(LLU="$LLK" run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p", "--sha", sys.argv[2]], "."))' "$ll_sha")
  { [ "$out" = rc=2 ] && grep -q -- '--sha' "$LL/py.err" && [ ! -e "$LLK/memory/project/p.txt" ] \
    && [ "${ll_khead#"$ll_sha"}" = "$ll_khead" ]; } \
    || bad "67 AC8: seed --sha $ll_sha, a branch at HEAD~1 $ll_khead, did not exit 2 naming --sha with no home: $out / $(tr '\n' '|' < "$LL/py.err")"; ok
done
unset GIT_CONFIG_GLOBAL GIT_CONFIG_NOSYSTEM

# ---- 2o, the no-HEAD and cross-drive routes (TOOL-dWitnessedBar-63 AC4 AC6) -------------------------
# Over the unborn fixture, now committed, through stand-ins: `read_head_sha` answering no sha and
# `no HEAD: fatal: boom` takes unit 15's refused-home branch whole, the unarmed line on stdout, the reason
# and `nothing written` on stderr, no home; `_run_git` answering exit 128 with nothing printed reads no
# sha; `check_home_admitted` under an `os.path.relpath` raising ValueError, as it does across drives on
# Windows, reads `outside the tree`, and `seed --all` over p, so refused, and x1 still seeds x1; on a
# Windows host `seed --home` on another drive letter reads outside the tree for real. RED against a seed
# stamping the null SHA on exit 128, and against a silent no-HEAD path. WHAT THIS DOES NOT CHECK: the
# other-drive home off Windows, where no path has a drive; a real corrupt HEAD is the corrupt-HEAD
# block's, above.
rm -f "$LL_UHOME"
out=$(run_ll_py 'L.read_head_sha = lambda root: (None, "no HEAD: fatal: boom")
sys.exit(L.run_seed_cli(["--population", "p"], "."))')
{ [ "$out" = rc=1 ] && grep -qxF "unarmed p no HEAD: fatal: boom" "$LL/py.out" \
  && grep -qxF "legacy_ledger: p: no HEAD: fatal: boom; nothing written" "$LL/py.err" && [ ! -e "$LL_UHOME" ]; } \
  || bad "63 AC4: the no-HEAD seed did not print the unarmed line, name its reason and nothing written on stderr, and write no home: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
out=$(run_ll_py 'L._run_git = lambda root, *a, with_stderr=False: (128, "", "")
print(repr(L.read_head_sha(".")))')
{ [ "$out" = rc=0 ] && grep -qxF "(None, 'no HEAD: git rev-parse exited 128')" "$LL/py.out"; } \
  || bad "63 AC4: a rev-parse exiting 128 with nothing printed did not read as no sha: $out / $(tr '\n' '|' < "$LL/py.out") $(tr '\n' '|' < "$LL/py.err")"; ok
out=$(run_ll_py 'def relpath(path, start=os.curdir):
    raise ValueError("path is on mount C:, start on mount Z:")
os.path.relpath = relpath
print(L.check_home_admitted(".", "memory/project/p.txt"))')
{ [ "$out" = rc=0 ] && grep -q '^outside the tree .*p\.txt$' "$LL/py.out" && ! grep -q Traceback "$LL/py.err"; } \
  || bad "63 AC6: check_home_admitted under a relpath raising ValueError did not read outside the tree: $out / $(tr '\n' '|' < "$LL/py.out") $(tr '\n' '|' < "$LL/py.err")"; ok
build_ll_seeded x1 memory/project/x1.txt "$LL_SEEDARGV" >> "$LLU/tools/fx/kit.toml"
out=$(run_ll_py '_rel = os.path.relpath
def relpath(path, start=os.curdir):
    if os.path.basename(str(path)) == "p.txt":
        raise ValueError("path is on mount C:, start on mount Z:")
    return _rel(path, start)
os.path.relpath = relpath
sys.exit(L.run_seed_cli(["--all"], "."))')
{ [ "$out" = rc=1 ] && grep -q '^unarmed p outside the tree ' "$LL/py.out" && grep -q '^armed x1 ' "$LL/py.out" \
  && [ ! -e "$LL_UHOME" ] && [ -f "$LLU/memory/project/x1.txt" ] && ! grep -q Traceback "$LL/py.err"; } \
  || bad "63 AC6: seed --all over a cross-drive first home did not refuse p and seed x1: $out / $(tr '\n' '|' < "$LL/py.out") $(tr '\n' '|' < "$LL/py.err")"; ok
if [ "$("$REALPY" -c 'import os; print(os.name)' | tr -d '\r')" = nt ]; then
  ll_drive=$(cd "$LLU" && "$REALPY" -c 'import os; print(os.path.splitdrive(os.getcwd())[0][:1].upper())' | tr -d '\r')
  ll_other=Z; [ "$ll_drive" != Z ] || ll_other=Y
  printf 'tmpl\n' > "$LL/tmpl63.txt"
  out=$(run_ll_py 'sys.exit(L.run_seed_cli(["--home", sys.argv[2], "--copy", sys.argv[3]], "."))' "$ll_other:/x" "$LL/tmpl63.txt")
  { [ "$out" = rc=1 ] && grep -q '^unarmed .* outside the tree ' "$LL/py.out" && ! grep -q Traceback "$LL/py.err"; } \
    || bad "63 AC6: seed --home $ll_other:/x from a fixture on $ll_drive: did not read outside the tree: $out / $(tr '\n' '|' < "$LL/py.out") $(tr '\n' '|' < "$LL/py.err")"; ok
fi

# ---- 2o, no repository, no git and a given --sha (TOOL-dWitnessedBar-65 AC6 AC7 AC8) -----------------
# A scratch directory under no repository, `GIT_CEILING_DIRECTORIES` its parent: `seed --population p`
# exits 1 with one `unarmed p no HEAD: ` line, that reason and `nothing written` on stderr and nothing
# written, and `--all` exits 1 with stdout empty and `seed: no HEAD: ` on stderr, before any registration
# is read. With `PATH` naming only an empty directory and python run by absolute path, the reason is
# `git not runnable: `. Over the committed fixture's two registrations, a stand-in for `subprocess.run`
# on the `--verify` call alone, raising `TimeoutExpired` and then exiting 2 silently, gives each
# population of `seed --all` its no-HEAD line. Then `--sha`: the null SHA in a repository with commits and
# a sha naming no commit exit 2 naming --sha with no home; HEAD's first 8 hex characters in upper case,
# or the shortest longer prefix holding a letter, arm p at HEAD's full lowercase sha; on a commitless
# `git init` the null SHA arms. RED against the exit-2 work-tree refusal and against a `--sha` stamped
# without resolving. WHAT THIS DOES NOT CHECK: a git that hangs for real: every seed git call passes
# `timeout=60` (TOOL-dWitnessedBar-67 S7, its recorder above), and no fixture holds git past that bound
# to watch the TimeoutExpired route fire; an abbreviation two commits share.
LLN="$LL/norepo"; mkdir -p "$LLN" "$LL/nopath"
out=$(LLU="$LLN" GIT_CEILING_DIRECTORIES="$LL" run_ll_py 'sys.exit(L.main(["legacy_ledger.py", "seed", "--population", "p"]))')
{ [ "$out" = rc=1 ] && [ "$(wc -l < "$LL/py.out")" -eq 1 ] && grep -q '^unarmed p no HEAD: .' "$LL/py.out" \
  && grep -q '^legacy_ledger: p: no HEAD: .*; nothing written$' "$LL/py.err" && ! grep -q Traceback "$LL/py.err" \
  && [ -z "$(ls -A "$LLN")" ]; } \
  || bad "65 AC6: seed --population p outside any repository did not exit 1 with one no-HEAD line and nothing written: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
out=$(LLU="$LLN" GIT_CEILING_DIRECTORIES="$LL" run_ll_py 'sys.exit(L.main(["legacy_ledger.py", "seed", "--all"]))')
{ [ "$out" = rc=1 ] && [ ! -s "$LL/py.out" ] && grep -q '^seed: no HEAD: .' "$LL/py.err" && ! grep -q Traceback "$LL/py.err" \
  && [ -z "$(ls -A "$LLN")" ]; } \
  || bad "65 AC6: seed --all outside any repository did not exit 1 with stdout empty and seed: no HEAD: on stderr: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
(cd "$LLN" && PATH="$LL/nopath" "$FLOORPY" -B "$HERE/legacy_ledger.py" seed --population p) >"$LL/py.raw" 2>"$LL/py.rawerr"; ll_rc=$?
tr -d '\r' < "$LL/py.raw" > "$LL/py.out"; tr -d '\r' < "$LL/py.rawerr" > "$LL/py.err"
{ [ "$ll_rc" = 1 ] && grep -q '^unarmed p no HEAD: git not runnable: .' "$LL/py.out" && ! grep -q Traceback "$LL/py.err"; } \
  || bad "65 AC7: seed with no git on PATH did not read no HEAD: git not runnable: rc=$ll_rc / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
for ll_fx in timeout:'git not runnable: ' silent:'git rev-parse exited 2'; do
  out=$(run_ll_py '_run = L.subprocess.run
def run(argv, **kw):
    if "--verify" not in argv:
        return _run(argv, **kw)
    if sys.argv[2] == "timeout":
        raise L.subprocess.TimeoutExpired(argv, 60)
    return L.subprocess.CompletedProcess(argv, 2, "", "")
L.subprocess.run = run
sys.exit(L.run_seed_cli(["--all"], "."))' "${ll_fx%%:*}")
  { [ "$out" = rc=1 ] && grep -qF "unarmed p no HEAD: ${ll_fx#*:}" "$LL/py.out" && grep -qF "unarmed x1 no HEAD: ${ll_fx#*:}" "$LL/py.out" \
    && ! grep -q Traceback "$LL/py.err"; } \
    || bad "65 AC7: seed --all under a ${ll_fx%%:*} --verify call did not give p and x1 each a no-HEAD line reading ${ll_fx#*:}: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
done
rm -f "$LL_UHOME"
for ll_sha in "$LL_NULL" deadbeef; do
  out=$(run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p", "--sha", sys.argv[2]], "."))' "$ll_sha")
  { [ "$out" = rc=2 ] && grep -q -- '--sha' "$LL/py.err" && [ ! -e "$LL_UHOME" ] \
    && ! git -C "$LLU" rev-parse --verify --quiet "$ll_sha^{commit}" >/dev/null; } \
    || bad "65 AC8: seed --sha $ll_sha in a repository with commits did not exit 2 naming --sha with no home: $out / $(tr '\n' '|' < "$LL/py.err")"; ok
done
ll_n=8; while [ "$ll_n" -lt 40 ] && [ -z "$(printf '%s' "${ll_uhead:0:$ll_n}" | tr -d '0-9')" ]; do ll_n=$((ll_n+1)); done
ll_up=$(printf '%s' "${ll_uhead:0:$ll_n}" | tr a-f A-F)
out=$(run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p", "--sha", sys.argv[2]], "."))' "$ll_up")
{ [ "$out" = rc=0 ] && grep -q '^armed p ' "$LL/py.out" && grep -qxF "a${T}1${T}${ll_uhead}${T}seeded" "$LL_UHOME" \
  && [ "$ll_up" != "${ll_uhead:0:$ll_n}" ]; } \
  || bad "65 AC8: seed --sha $ll_up did not arm p at HEAD's full lowercase sha $ll_uhead: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok
LLZ="$LL/unborn-sha"; mkdir -p "$LLZ/tools/fx" "$LLZ/memory/project"
git init -q "$LLZ" && git -C "$LLZ" config core.autocrlf false
cp "$LLR/fxseed.py" "$LLZ/"; build_ll_seeded p memory/project/p.txt "$LL_SEEDARGV" > "$LLZ/tools/fx/kit.toml"
printf 'a\nb\n' > "$LLZ/seed-keys.txt"; : > "$LLZ/memory/project/.keep"; git -C "$LLZ" add -A
out=$(LLU="$LLZ" run_ll_py 'sys.exit(L.run_seed_cli(["--population", "p", "--sha", sys.argv[2]], "."))' "$LL_NULL")
{ [ "$out" = rc=0 ] && grep -qxF "armed p 2" "$LL/py.out" && grep -qxF "a${T}1${T}${LL_NULL}${T}seeded" "$LLZ/memory/project/p.txt"; } \
  || bad "65 AC8: seed --sha of the null SHA on a commitless git init did not arm p with null-SHA rows: $out / $(tr '\n' '|' < "$LL/py.out") / $(tr '\n' '|' < "$LL/py.err")"; ok

# ---- 2o, the fresh adopt (TOOL-dWitnessedBar-47 AC1) ---------------------------------------------
# A third fixture, a `git init` with nothing committed holding this repo's drift-audit kit, its seeded
# drift_signals.py removed, and the memory-tree kit beside it, whose copy the adopter seeds through,
# plus the minimum .memory-tree.conf stub the adopter names. One adopt must seed drift_signals.py into
# the kit directory it was copied to, which holds no tracked file. Red when the seed's home test asks
# for a tracked file in the home's directory again. WHAT THIS DOES NOT CHECK: the rendered Skill, the
# drift-audit kit's own leg.
LLD="$LL/fresh"; LL_DRIFT=drift-audit; LL_MTREE=memory-tree
mkdir -p "$LLD/tools" && git init -q "$LLD" && git -C "$LLD" config core.autocrlf false \
  && cp -r "$ROOT/${PFX}$LL_DRIFT" "$ROOT/${PFX}$LL_MTREE" "$LLD/tools/" \
  && rm -f "$LLD/tools/$LL_DRIFT/drift_signals.py" \
  && printf 'MEMORY_ROOT=memory\nDISCIPLINES="fx"\n' > "$LLD/.memory-tree.conf" \
  || bad "2o fresh adopt: the uncommitted drift-audit fixture could not be built"; ok
out=$( (cd "$LLD" && GOV_PYTHON="$REALPY" bash "tools/$LL_DRIFT/adopt-drift-audit.sh") 2>&1 | tr -d '\r'; echo "rc=${PIPESTATUS[0]}")
{ [ "${out##*$'\n'}" = rc=0 ] && [ -f "$LLD/tools/$LL_DRIFT/drift_signals.py" ] \
  && grep -qxF "drift-audit: armed tools/$LL_DRIFT/drift_signals.py" <<<"$out" \
  && ! git -C "$LLD" rev-parse -q --verify HEAD >/dev/null 2>&1; } \
  || bad "2o fresh adopt AC1: one drift-audit adopt on an uncommitted target did not seed drift_signals.py: ${out//$'\n'/ | }"; ok

# ---- 2p. THE GOVERNANCE REF WRITER, A FAILED BUILD (TOOL-dPlacedRequest-11 AC10) --------------------
# Parity holds the driver's and post-merge's copies to the canonical; this holds the canonical to the
# rule that a commit git could not build is never pushed as an empty source, which would delete the
# lease-protected ref. A scratch clone writes a create and a parented second tip, then a `git`
# function failing only `commit-tree` builds the third: the build returns 1 and prints nothing, the
# write returns 2 `no source`, and the origin still names the second tip, whose parent is the first.
# WHAT THIS DOES NOT CHECK: the porcelain reading, the lease or the hook's token, which the unattended
# suite and the pre-push suite drive through their own callers.
gr="$TMP/gov-ref"; mkdir -p "$gr"
gr_got=$(cd "$gr" && GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@x GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@x \
  GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0="$gr/no-hooks" \
  GIT_CONFIG_KEY_1=advice.graftFileDeprecated GIT_CONFIG_VALUE_1=false bash -c '
  . "$1"; . "$2"
  git init -q --bare origin.git && git init -q work && cd work || exit 2
  git remote add origin ../origin.git
  run_plain() { local o=$1; shift; git "$@" >"$o" 2>/dev/null; }
  GOVREF_RUNNER=run_plain; GOVREF_REMOTE=origin; GOVREF_GITDIR=""; GOVREF_DOOR=(true)   # the stub door: this arm grades the writer (TOOL-dWellOiledMachine-58 S2)
  c1=$(build_gov_commit "" m1) && write_gov_ref refs/gov/runs/tFix "" "$c1" || echo "create failed"
  c2=$(build_gov_commit "$c1" m2) && write_gov_ref refs/gov/runs/tFix "$c1" "$c2" || echo "second failed"
  git() { case "$1" in commit-tree) return 1 ;; esac; command git "$@"; }
  c3=$(build_gov_commit "$c2" m3); echo "build=$? c=[$c3]"
  unset -f git
  write_gov_ref refs/gov/runs/tFix "$c2" "$c3"; echo "write=$? why=[$GOVREF_WHY]"
  [ "$(git -C ../origin.git rev-parse refs/gov/runs/tFix)" = "$c2" ] && echo tip=second
  [ "$(git -C ../origin.git rev-parse refs/gov/runs/tFix^)" = "$c1" ] && echo parent=first' _ "$HERE/gov-ref.sh" "$HERE/gov-feed.sh" 2>&1 | tr -d '\r')
[ "$gr_got" = "build=1 c=[]
write=2 why=[no source]
tip=second
parent=first" ] || bad "the canonical gov_ref_sh pushed a failed build, or built no parented tip: ${gr_got//$'\n'/ | }"; ok
# NO CLAIM REF IS PRUNED (TOOL-dTotalRecall-3 S5, AC5): the canonical `remove_gov_ref` returns 2 for a
# ref under `refs/gov/claims/`, GOVREF_WHY naming the namespace, and the origin still names the claim,
# while a run ref is still deleted. Staged red by deleting the refusal line from the canonical copy.
# WHAT THIS DOES NOT CHECK: the inline copies, which the parity rows above hold to this canonical.
gc="$TMP/gov-ref-claims"; mkdir -p "$gc"
gc_got=$(cd "$gc" && GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@x GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@x \
  GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0="$gc/no-hooks" \
  GIT_CONFIG_KEY_1=advice.graftFileDeprecated GIT_CONFIG_VALUE_1=false bash -c '
  . "$1"; . "$2"
  git init -q --bare origin.git && git init -q work && cd work || exit 2
  git remote add origin ../origin.git
  run_plain() { local o=$1; shift; git "$@" >"$o" 2>/dev/null; }
  GOVREF_RUNNER=run_plain; GOVREF_REMOTE=origin; GOVREF_GITDIR=""; GOVREF_DOOR=(true)   # the stub door: this arm grades the writer (TOOL-dWellOiledMachine-58 S2)
  c=$(build_gov_commit "" claim) && write_gov_ref refs/gov/claims/dSame "" "$c" || echo "claim failed"
  r=$(build_gov_commit "" run) && write_gov_ref refs/gov/runs/tFix "" "$r" || echo "run failed"
  remove_gov_ref refs/gov/claims/dSame "$c"; echo "claim=$?"
  case "$GOVREF_WHY" in *refs/gov/claims/*) echo why=named ;; *) echo "why=[$GOVREF_WHY]" ;; esac
  [ "$(git -C ../origin.git rev-parse -q --verify refs/gov/claims/dSame)" = "$c" ] && echo claim=kept
  remove_gov_ref refs/gov/runs/tFix "$r"; echo "run=$?"
  git -C ../origin.git rev-parse -q --verify refs/gov/runs/tFix >/dev/null || echo run=gone' _ "$HERE/gov-ref.sh" "$HERE/gov-feed.sh" 2>&1 | tr -d '\r')
[ "$gc_got" = "claim=2
why=named
claim=kept
run=0
run=gone" ] || bad "the canonical remove_gov_ref deleted a claim ref, or no longer deletes a run ref: ${gc_got//$'\n'/ | }"; ok

# ---- 2q. THE FEED WRITER CENSUS (TOOL-dPlacedRequest-13 S9, AC7, AC9, AC11) ------------------------
# Parity holds the carriers' `gov_feed_sh` copies to the canonical; this holds every governance ref
# writer to the feed. The population is every tracked `*.sh` and hook less the suites, read by the
# canonical census in one awk: a lease-carrying push sits in a function that calls a name on
# FEED_WRITER_HELPER_FNS, and no push of a `refs/gov/` ref goes without a lease. A clean reading
# means it looked: a planted writer that never appends, a plain governance push beside an append,
# and a pusher through a helper the list no longer names each print their line, and a stale list
# entry prints its name. WHAT THIS DOES NOT CHECK: a ref spelled through a variable on a plain push,
# a push across `\`-continued lines, or a writer in Python.
fw_pop=$(cd "$ROOT" && git ls-files -- '*.sh' '.githooks/*' ':!*.test.sh' | tr '\n' ' ')
fw_n=$(set -- $fw_pop; echo $#)
[ "$fw_n" -gt 10 ] || bad "the feed writer census read $fw_n files — the population collapsed"; ok
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop 2>&1 | tr -d '\r')
[ -z "$fw_got" ] || bad "a governance ref writer skips the change feed: ${fw_got//$'\n'/ | }"; ok
fw="$TMP/feed-writers"; mkdir -p "$fw"
printf '%s\n' 'plant_writer() {' '  git push --porcelain "--force-with-lease=refs/gov/runs/x:$1" origin "$2:refs/gov/runs/x"' '}' > "$fw/plant.sh"
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop "$fw/plant.sh" 2>&1 | tr -d '\r')
[ "$fw_got" = "$fw/plant.sh"":2" ] || bad "the census passed a planted writer that never appends to the feed: ${fw_got//$'\n'/ | }"; ok
printf '%s\n' 'mail_writer() {' '  add_feed_event refs/gov/mail/fx/a/s1 "$c"' '  git push origin "$c:refs/gov/mail/fx/a/s1"' '}' > "$fw/plain.sh"
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop "$fw/plain.sh" 2>&1 | tr -d '\r')
[ "$fw_got" = "$fw/plain.sh"":3" ] || bad "the census passed a plain push of a governance ref beside an append: ${fw_got//$'\n'/ | }"; ok
printf '%s\n' 'my_join() {' '  add_feed_event "$1" "$2"' '}' 'join_writer() {' '  git push --porcelain "--force-with-lease=$1:$2" origin "$3:$1"' '  my_join "$1" "$3"' '}' > "$fw/helper.sh"
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && FEED_WRITER_HELPER_FNS="$FEED_WRITER_HELPER_FNS my_join" && scan_feed_writers $fw_pop "$fw/helper.sh" 2>&1 | tr -d '\r')
[ -z "$fw_got" ] || bad "the census read a pusher through a declared helper as a hit: ${fw_got//$'\n'/ | }"; ok
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop "$fw/helper.sh" 2>&1 | tr -d '\r')
[ "$fw_got" = "$fw/helper.sh"":5" ] || bad "the census passed a pusher through a helper the list does not name: ${fw_got//$'\n'/ | }"; ok
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && FEED_WRITER_HELPER_FNS="$FEED_WRITER_HELPER_FNS my_join no_such_fn" && scan_feed_writers $fw_pop "$fw/helper.sh" 2>&1 | tr -d '\r')
[ "$fw_got" = "FEED_WRITER_HELPER_FNS names no_such_fn(), which is no function of the files read" ] \
  || bad "the census passed a stale helper entry: ${fw_got//$'\n'/ | }"; ok
blk gov_feed_sh "$HERE/gov-feed.sh" | grep -q scan_feed_writers && bad "the census ships inside the gov_feed_sh block every carrier copies"; ok
# TOOL-dTotalRecall-24 AC6 — THE LANDING ARM. Its lines end ` landing`, and its list grades name
# FEED_LANDING_PUSH_FNS, so they read apart from a limb-1 or limb-2 hit; the census over the tree is
# clean, the lander's candidate-ref push included. The population's landing lines each sit in a scope calling
# `add_record_events`; a planted default-branch push with no such call prints its line; a list entry
# naming no function, or one whose body runs no `git push`, prints its name; and a population holding
# no landing line says so rather than passing.
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop 2>&1 | tr -d '\r' | grep -E ' landing$|^FEED_LANDING_PUSH_FNS|landing arm')
[ -z "$fw_got" ] || bad "a landing push of the default branch skips the record events: ${fw_got//$'\n'/ | }"; ok
printf '%s\n' 'land_writer() {' '  git push "$remote" "HEAD:refs/heads/$def"' '}' > "$fw/land.sh"
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && scan_feed_writers $fw_pop "$fw/land.sh" 2>&1 | tr -d '\r' | grep -E ' landing$|^FEED_LANDING_PUSH_FNS|landing arm')
[ "$fw_got" = "$fw/land.sh:2 landing" ] || bad "the census passed a landing push with no add_record_events call: ${fw_got//$'\n'/ | }"; ok
fw_got=$(cd "$ROOT" && . "$HERE/gov-feed.sh" && FEED_LANDING_PUSH_FNS="$FEED_LANDING_PUSH_FNS no_such_pusher add_feed_event" && scan_feed_writers $fw_pop 2>&1 | tr -d '\r' | grep '^FEED_LANDING_PUSH_FNS' | sort)
[ "$fw_got" = "FEED_LANDING_PUSH_FNS names add_feed_event(), whose own body holds no git push line"$'\n'"FEED_LANDING_PUSH_FNS names no_such_pusher(), which is no function of the files read" ] \
  || bad "the census passed a stale landing pusher entry: ${fw_got//$'\n'/ | }"; ok
printf '%s\n' 'quiet() {' '  :' '}' > "$fw/quiet.sh"
fw_got=$(. "$HERE/gov-feed.sh" && FEED_LANDING_PUSH_FNS="" && scan_feed_writers "$fw/quiet.sh" 2>&1 | tr -d '\r' | grep 'landing arm')
[ "$fw_got" = "no line of the files read carries a landing push of the default branch, so the landing arm matched nothing and passes nothing" ] \
  || bad "the landing arm read a population holding no landing line as a pass: ${fw_got//$'\n'/ | }"; ok
# ---- 2r. THE OPT-IN BLOCK AND ITS TWIN, ONE ANSWER (TOOL-aWarnedSuite-2 S12) -------------------------
# Parity holds each copy to its canonical; this holds suite-grant.sh's check_suite_grant to
# suite_grant.py's, each run as a suite runs it, over six grant files written by hand under one
# session: a live line naming another suite, a line under another session, an epoch 43201 s old and
# one 43199 s old, a live `all`, and no file. Each case's exits must agree and match the expected one,
# and the refusal lines must be the same bytes. Each grant file is written immediately before its
# launch, so the clock cannot carry the 43199 case past the lifetime. WHAT THIS DOES NOT CHECK: a
# linked worktree's walk, which the scratch-guard self-test's round trip covers for the shell block.
SG_FX="$TMP/sgtwin"; SG_SID=0a1b2c3d-1111-2222-3333-444455556666; SG_GF="$SG_FX/.git/suite-grants/$SG_SID.tsv"
git init -q "$SG_FX" 2>/dev/null; mkdir -p "$SG_FX/.git/suite-grants"
{ echo '#!/usr/bin/env bash'; blk check_suite_grant "$HERE/suite-grant.sh"
  echo 'check_suite_grant "fxsuite" "a fixture"'; echo 'echo BODY-RAN'; } > "$SG_FX/fxsuite.sh"
{ echo 'import os, sys'; blk suite_grant_py "$HERE/suite_grant.py"
  echo 'check_suite_grant("fxsuite", "a fixture")'; echo 'print("BODY-RAN")'; } > "$SG_FX/fxsuite.py"
write_grant_case() { # <case> -> the grant file for it, the epoch read at the moment of writing
  local now=$EPOCHSECONDS
  rm -f "$SG_GF"
  case $1 in
    other-suite) printf '%s\t%s\t%s\n' "$now" "$SG_SID" "nothere" > "$SG_GF" ;;
    other-session) printf '%s\t%s\t%s\n' "$now" "zz-other" "fxsuite" > "$SG_GF" ;;
    old-43201) printf '%s\t%s\t%s\n' "$((now - 43201))" "$SG_SID" "fxsuite" > "$SG_GF" ;;
    new-43199) printf '%s\t%s\t%s\n' "$((now - 43199))" "$SG_SID" "fxsuite" > "$SG_GF" ;;
    all) printf '%s\t%s\t%s\n' "$now" "$SG_SID" "all" > "$SG_GF" ;;
  esac
}
for sg_case in other-suite:77 other-session:77 old-43201:77 new-43199:0 all:0 none:77; do
  write_grant_case "${sg_case%:*}"
  (cd "$SG_FX" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SG_SID bash fxsuite.sh >/dev/null 2>&1); sg_sh=$?
  write_grant_case "${sg_case%:*}"
  (cd "$SG_FX" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SG_SID "$REALPY" fxsuite.py >/dev/null 2>&1); sg_py=$?
  [ "$sg_sh" = "${sg_case#*:}" ] && [ "$sg_py" = "${sg_case#*:}" ] \
    || bad "WS2 the opt-in block and its twin disagree on case ${sg_case%:*}: shell $sg_sh, python $sg_py, want ${sg_case#*:}"; ok
done
rm -f "$SG_GF"
sg_sh=$(cd "$SG_FX" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SG_SID bash fxsuite.sh 2>&1 | od -An -tx1)
sg_py=$(cd "$SG_FX" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SG_SID "$REALPY" fxsuite.py 2>&1 | od -An -tx1)
[ -n "$sg_sh" ] && [ "$sg_sh" = "$sg_py" ] || bad "WS2 the opt-in block and its twin print different refusal bytes"; ok

# ---- 2s. THE MARKER-REGION FACTORY'S CENSUS AND ITS JS ROW (TOOL-dLinkedLibrary-18 S5, S7) -----------
# The census of region.py beside this file, over a scratch tree holding the canonical and one planted
# tool module: a module-level marker constant read by `.find` is named by its line, exit 1; the same two
# lines inside a `region_py` block are the factory and count nothing, exit 0. Then the `region_js` row: the
# copy discovery finds the format guard's copy, and a one-byte edit inside the block of a scratch copy of
# it differs from the canonical where the unedited copy does not. TOOL-dLinkedLibrary-43 S4 adds the
# tree-wide `0 site(s)` over this repository, and plants an indented JavaScript constant, an awk flag
# slice beside a one-line find, and one hit per exclusion rule beside slices shaped like it, the parity
# rows X6 reads being a copy of this suite beside the scratch census. WHAT THIS DOES NOT CHECK: X6 trusts
# the parity rows for the block a line reads, never the slicing reader's own contract, which reads the
# block as loosely as it is written.
RC_D="$TMP/census"; RC_PLANT="${KIT_REL%/*}/kit/plant.py"; mkdir -p "$RC_D/$KIT_REL" "$RC_D/${RC_PLANT%/*}"
cp "$HERE/region.py" "$HERE/rel_path.py" "$RC_D/$KIT_REL/"
printf 'FOO_OPEN = "<!-- foo -->"\n\n\ndef read(text):\n    return text.find(FOO_OPEN)\n' > "$RC_D/$RC_PLANT"
(unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$RC_D" && git init -q . && git add -A) >/dev/null 2>&1
out=$(unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$RC_D/$KIT_REL" && "$REALPY" region.py --census 2>&1); rc=$?
{ [ "$rc" = 1 ] && [[ $out == *"$RC_PLANT:5 — "* ]] && [[ $out == *"region census — 1 site(s) outside the factory"* ]]; } \
  || bad "DL18 the region census did not name a planted marker find outside the factory, exit 1: rc=$rc $out"; ok
printf '# >>> region_py\nFOO_OPEN = "<!-- foo -->"\n\n\ndef read(text):\n    return text.find(FOO_OPEN)\n# <<< region_py\n' > "$RC_D/$RC_PLANT"
out=$(unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$RC_D/$KIT_REL" && "$REALPY" region.py --census 2>&1); rc=$?
{ [ "$rc" = 0 ] && [[ $out == *"region census — 0 site(s) outside the factory"* ]]; } \
  || bad "DL18 the region census counted a marker find inside a region_py block: rc=$rc $out"; ok
# The tree-wide census (TOOL-dLinkedLibrary-18 §8 F9): every hit outside the factory is an exclusion
# printed with its rule, and none is left a site. An `excluded X4` line is its population's own arm: this
# suite's discovery greps are X4 hits, so a census that read no file prints none.
out=$(cd "$HERE" && "$REALPY" region.py --census 2>&1); rc=$?
{ [ "$rc" = 0 ] && [[ $out == *"region census — 0 site(s) outside the factory · excluded X2 "* ]] \
  && [[ $out == *$'\n'"excluded X4 — "* ]]; } \
  || bad "DL43 the region census left a site outside the factory: rc=$rc $(printf '%s\n' "$out" | grep -v '^excluded ' | head -20)"; ok
# The plants. Their opener, closer and flag value are spelled apart here, so the tree-wide census reads
# the plant files and never this suite's own lines.
RC_O='# >>>'; RC_C='# <<<'; RC_ONE=1; RC_JS="${RC_PLANT%.py}.js"; RC_SH="${RC_PLANT%.py}.sh"
run_census() { (unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$RC_D" && git add -- "$@" && cd "$RC_D/$KIT_REL" && "$REALPY" region.py --census 2>&1); }
printf '%s\n' "function read(lines) {" "  const FOO_OPEN = '<!-- foo -->';" "  return lines.indexOf(FOO_OPEN);" "}" > "$RC_D/$RC_JS"
out=$(run_census "$RC_JS"); rc=$?
{ [ "$rc" = 1 ] && [[ $out == *"$RC_JS:3 — "* ]] && [[ $out == *"region census — 1 site(s) "* ]]; } \
  || bad "DL43 the region census missed an indented JavaScript marker constant read by indexOf: rc=$rc $out"; ok
rm -f "$RC_D/$RC_JS"
printf '%s\n' "#!/usr/bin/env bash" "awk -v o=\"\$OPEN\" '\$0 == o {f=$RC_ONE; next} f' \"\$F\"" \
  "awk '/^$RC_O foo/,/^$RC_C foo/' \"\$F\"" > "$RC_D/$RC_SH"
out=$(run_census "$RC_JS" "$RC_SH"); rc=$?
{ [ "$rc" = 1 ] && [[ $out == *"$RC_SH:2 — "* ]] && [[ $out == *"$RC_SH:3 — "* ]] && [[ $out == *"region census — 2 site(s) "* ]]; } \
  || bad "DL43 the region census missed an awk flag slice or an awk range outside the factory: rc=$rc $out"; ok
printf '%s\n' "#!/usr/bin/env bash" "awk -v w=\"\$W\" '\$0 == w { print NR }' \"\$F\"" > "$RC_D/$RC_SH"
out=$(run_census "$RC_SH"); rc=$?
{ [ "$rc" = 0 ] && [[ $out == *"region census — 0 site(s) "* ]]; } \
  || bad "DL43 the region census counted an awk one-line find as a region site: rc=$rc $out"; ok
cp "$HERE/resolve-python.test.sh" "$RC_D/$KIT_REL/"
printf '%s\n' "#!/usr/bin/env bash" "# reads /^$RC_O foo/ from the file" "git grep -l '^$RC_O foo'" \
  "sed -n '/^$RC_O resolve_python/,/^$RC_C resolve_python/p' \"\$F\"" "awk '/^$RC_O foo/,/^$RC_C foo/' \"\$F\"" \
  "awk '/^$RC_O foo/,/^$RC_C foo/' \"\$F\" | grep -q x" > "$RC_D/$RC_SH"
printf '%s\n' 'FOO_OPEN = "<!-- foo -->"' 'HEAD_MARK = "## Foo"' '' '' 'def read(text, line):' \
  '    text.split(HEAD_MARK)' '    if FOO_OPEN in text:' '        at = line == FOO_OPEN' '        return at' > "$RC_D/$RC_PLANT"
out=$(run_census "$RC_SH"); rc=$?
{ [ "$rc" = 1 ] && [[ $out == *"$RC_SH:5 — "* ]] && [[ $out == *"$RC_SH:6 — "* ]] && [[ $out == *"$RC_PLANT:8 — "* ]] \
  && [[ $out == *"excluded X3 — $RC_SH:2 — "* ]] && [[ $out == *"excluded X4 — $RC_SH:3 — "* ]] \
  && [[ $out == *"excluded X6 — $RC_SH:4 — "* ]] && [[ $out == *"excluded X2 — $RC_PLANT:6 — "* ]] \
  && [[ $out == *"excluded X5 — $RC_PLANT:7 — "* ]] \
  && [[ $out == *"region census — 3 site(s) outside the factory · excluded X2 1 · X3 1 · X4 1 · X5 1 · X6 1"* ]]; } \
  || bad "DL43 an exclusion rule took a region slice, or an excluded hit went unprinted: rc=$rc $out"; ok
# TOOL-dLinkedLibrary-45 S3: a parser taking its markers as arguments and holding no marker constant is
# named by the census's behavioural arm on both comparison lines, as sites and never as X5 exclusions;
# the same two lines rewritten as factory calls name no line of it.
RC_TH="${RC_PLANT%/*}/thing.py"
write_thing() { # <open test> <close test> -> the plant module, its two comparisons at lines 4 and 6
  printf '%s\n' "def read_thing(text, open_m, close_m):" "    at = 0" \
    "    for i, line in enumerate(text.splitlines()):" "        if $1:" "            at = i + 1" \
    "        if $2:" "            return text.splitlines()[at:i]" > "$RC_D/$RC_TH"
}
write_thing "line == open_m" "line == close_m"
out=$(run_census "$RC_TH"); rc=$?
{ [ "$rc" = 1 ] && [[ $'\n'$out == *$'\n'"$RC_TH:4 — "* ]] && [[ $'\n'$out == *$'\n'"$RC_TH:6 — "* ]]; } \
  || bad "DL45 the region census missed a constant-free parser comparing its marker parameters: rc=$rc $out"; ok
write_thing "check_marker_line(line, open_m)" "check_marker_line(line, close_m)"
out=$(run_census "$RC_TH")
[[ $out != *"$RC_TH:"* ]] || bad "DL45 the region census read a factory call as a region site: $out"; ok
rj_copies=$(cd "$ROOT" && git grep -l -E "^(# |// )>>> region_js" -- '*.js' | grep -v "^$KIT_REL/region" || true)
[[ $'\n'"$rj_copies"$'\n' == *$'\n'"$SG_HOOKS_DIR/format-guard.js"$'\n'* ]] \
  || bad "DL18 the copy discovery did not find the format guard's region_js copy: [$rj_copies]"; ok
cp "$ROOT/$SG_HOOKS_DIR/format-guard.js" "$RC_D/fg.js"
[ "$(blk region_js "$RC_D/fg.js")" = "$(blk region_js "$HERE/region.js")" ] \
  || bad "DL18 the format guard's region_js copy differs from its canonical before any edit"; ok
sed -i 's/precedes its open/precedes its opeN/' "$RC_D/fg.js"
[ "$(blk region_js "$RC_D/fg.js")" != "$(blk region_js "$HERE/region.js")" ] \
  || bad "DL18 a one-byte edit inside the region_js block of a copy was not seen by the comparison"; ok

# ---- 2t. THE LEXER'S COMMENT HALF, BEHAVIOUR (TOOL-dLinkedLibrary-4 S3) ------------------------------
# extract_comment_spans and resolve_lex_profile, run from the extract_code canonical beside this file: a
# Python comment line and both lines of a docstring yield, their marker stripped, and a string literal
# holding a comment marker yields nothing; a shell line's trailing comment yields and its quoted `#` does
# not; an extensionless file is read by its shebang, and one with none is unprofiled. WHAT THIS DOES NOT
# CHECK: each kit copy's behaviour, which the extract_code parity row holds to this canonical.
out=$(cd "$HERE" && "$REALPY" -c '
import extract_code as e
print(e.extract_comment_spans("x = \"# no\"\n# real\ndef f():\n    \"\"\"doc line\n    second\"\"\"\n", ".py"))
print(e.extract_comment_spans("echo \"# no\" # yes\n", ".sh"))
print(e.resolve_lex_profile("bin/tool", "#!/usr/bin/env bash\n"), e.resolve_lex_profile("README", "plain"))
' 2>&1); rc=$?
want="[(2, 'real'), (4, 'doc line'), (5, 'second')]
[(1, 'yes')]
.sh None"
{ [ "$rc" = 0 ] && [ "${out//$'\r'/}" = "$want" ]; } \
  || bad "DL4 the lexer's comment half read a string literal as a comment, or missed a comment, a docstring or a shebang: rc=$rc $out"; ok

# ---- 2u. THE TWO-DRIVE RELATIVE PATH, ITS BLOCK AND ITS CALLERS (TOOL-dBridgedDrive-1 AC2 AC3 AC7) --------
# The canonical block over a table: a path under the root, the root, its sibling, the absolute answer under
# a `relpath` that raises, so a one-drive node reds too, and on Windows a real path on a second drive letter.
# Then the callers that must read such an answer as outside, the tree census and the tag index's own fields,
# once under that raising `relpath` and once under one that answers `../x`, since each caller tests an
# absolute answer and a `..`-led one apart; `run_gc` is handed the kit path of each shape and an index that
# must not open. A path inside the root, read under the real `relpath`, is the positive control. Last, the
# adopter's own `KIT_REL` lines, run under a `sitecustomize` whose `relpath` raises, or answers `..` or
# `../x`, then without it. RED against the block with no `try`, at a caller that keeps a bare call, and at one
# with either half of its test removed. WHAT THIS DOES NOT CHECK: a kit reached through a junction to another
# drive, and the callers that print or join the absolute path.
out=$(cd "$HERE" && "$REALPY" -c '
import os
from rel_path import derive_rel_path as d
root = os.path.abspath("rp-root")
print(d(os.path.join(root, "a", "b"), root), d(root, root), d(os.path.join(os.path.dirname(root), "x"), root))
if os.name == "nt":
    other = "Y:" if root[:1].upper() == "Z" else "Z:"
    print(d(other + "\\x\\y", root) == other + "/x/y")
else:
    print(True)
def relpath(path, start=os.curdir):
    raise ValueError("path is on mount C:, start on mount Z:")
os.path.relpath = relpath
print(d(os.path.join(root, "a"), root) == root.replace(os.sep, "/") + "/a")
' 2>&1); rc=$?
{ [ "$rc" = 0 ] && [ "${out//$'\r'/}" = $'a/b . ../x\nTrue\nTrue' ]; } \
  || bad "BD1 AC2 the two-drive block did not answer its table: rc=$rc $out"; ok
RP_PLAY=$(resolve_kit_dir "$REALPY" playbook tag_index.py "$HERE") || exit 2
RP_DRIFT=$(resolve_kit_dir "$REALPY" drift-audit adopt-drift-audit.sh "$HERE") || exit 2
out=$(cd "$ROOT" && "$REALPY" -c '
import os, pathlib, sys
root = pathlib.Path.cwd()
for d in sys.argv[1:]:
    sys.path.insert(0, str(root / d))
import annotations, convert_registry, edge_grammar, gov_tag, region, rel_path, tag_index
import next as next_verb
play = root / sys.argv[1]
def relpath(path, start=os.curdir):
    raise ValueError("path is on mount C:, start on mount Z:")
def relpath_led(path, start=os.curdir):
    return os.path.join("..", "x")
def load_index(*a, **k):
    raise AssertionError("the index was opened")
gov_tag.ti.load_index = load_index
def read_context():
    ctx = tag_index.derive_context(root, play / "namespaces.toml")
    return [ctx["kit"], ctx["registry"]]
print("inside", *annotations.read_command_paths(str(root), "cat README.md"))
for shape, answer, kit, fields in (
        ("absolute", relpath, play.as_posix(), [play.as_posix(), play.as_posix() + "/namespaces.toml"]),
        ("led", relpath_led, "../x/playbook", ["../x", "../x"])):
    os.path.relpath = answer
    print(shape)
    rows = (("context", lambda: read_context() == fields),
            ("command", lambda: annotations.read_command_paths(str(root), "cat README.md")),
            ("convert", lambda: convert_registry.main(["convert", "--home", "../rp-no-such-home.txt"])),
            ("edge", lambda: edge_grammar.resolve_site_root(play / "tag_index.py")),
            ("next", lambda: next_verb.run_check_commands(None)),
            ("region", lambda: region.scan_census(str(root))),
            ("census", lambda: rel_path.scan_bare_calls(str(root))),
            ("gc", lambda: gov_tag.run_gc(root, kit)))
    for name, call in rows:
        try:
            print(name, call())
        except Exception as e:
            print(name, type(e).__name__, "outside the repository" in str(e))
' "$RP_PLAY" "$MEMTREE_DIR" "$RUNTIME_DIR" "$KIT_REL" 2>"$TMP/rp.err"); rc=$?
rp_want=$'context True\ncommand []\nconvert 1\nedge EdgeError True\nnext 2\nregion OSError True\ncensus OSError True\ngc TagError True'
{ [ "$rc" = 0 ] && [ "${out//$'\r'/}" = $'inside README.md\nabsolute\n'"$rp_want"$'\nled\n'"$rp_want" ] \
  && [ "$(grep -c "sits outside the repository .*nothing written" "$TMP/rp.err")" = 2 ] \
  && [ "$(grep -c "this kit sits in no repository" "$TMP/rp.err")" = 2 ]; } \
  || bad "BD1 AC3 AC7 a caller handed a path outside its root did not answer or refuse by name: rc=$rc $out / $(tail -5 "$TMP/rp.err")"; ok
mkdir -p "$TMP/rp-site" "$TMP/rp-led"
printf '%s\n' 'import os' 'def relpath(path, start=os.curdir):' '    return os.environ["RP_ANSWER"]' \
  'os.path.relpath = relpath' > "$TMP/rp-led/sitecustomize.py"
printf '%s\n' 'import os' 'def relpath(path, start=os.curdir):' \
  '    raise ValueError("path is on mount C:, start on mount Z:")' 'os.path.relpath = relpath' > "$TMP/rp-site/sitecustomize.py"
rp_lines=$(awk '/^KIT_REL=/ { on = 1 } on { sub(/\r$/, ""); print } on && /^esac/ { exit }' "$ROOT/$RP_DRIFT/adopt-drift-audit.sh")
rp_lines+=$'\necho "rel $KIT_REL"'
out=$(DA_PY="$REALPY" KIT_DIR="$ROOT/$RP_DRIFT" ROOT="$ROOT" PYTHONPATH="$TMP/rp-site" bash -c "$rp_lines" 2>&1); rc=$?
{ [ "$rc" = 2 ] && [[ $out == "drift-audit: the kit path '"*"$RP_DRIFT' is not under "* ]] && [[ $out != *Traceback* ]]; } \
  || bad "BD1 AC7 the drift-audit adopter did not refuse a kit on another drive, exit 2: rc=$rc $out"; ok
for rp_answer in .. ../x; do
  out=$(RP_ANSWER="$rp_answer" DA_PY="$REALPY" KIT_DIR="$ROOT/$RP_DRIFT" ROOT="$ROOT" PYTHONPATH="$TMP/rp-led" bash -c "$rp_lines" 2>&1); rc=$?
  { [ "$rc" = 2 ] && [[ $out == "drift-audit: the kit path '$rp_answer' is not under "* ]]; } \
    || bad "BD1 AC7 the drift-audit adopter did not refuse a kit at $rp_answer, exit 2: rc=$rc $out"; ok
done
out=$(DA_PY="$REALPY" KIT_DIR="$ROOT/$RP_DRIFT" ROOT="$ROOT" bash -c "$rp_lines" 2>&1); rc=$?
{ [ "$rc" = 0 ] && [ "${out//$'\r'/}" = "rel $RP_DRIFT" ]; } \
  || bad "BD1 AC7 the drift-audit adopter did not derive its own path on one drive: rc=$rc $out"; ok

# ---- 3. THE BAN ---------------------------------------------------------------------------------
# The retired idiom, in any tracked `*.sh`. Comments are stripped first: this file and the resolver
# both EXPLAIN the idiom they replace, and a predicate that fires on the prose documenting the fix is
# the self-inflicted red this repo has a catalogue record about.
banned=$(cd "$ROOT" && git grep -nE 'command -v (python3|python|py)\b' -- '*.sh' \
  | grep -v '^'"$KIT_REL/resolve-python"'' \
  | awk -F: '{ line=$0; sub(/^[^:]*:[0-9]+:/, "", line); if (line !~ /^[[:space:]]*#/) print }' || true)
[ -z "$banned" ] || { echo "FAIL the retired python-launcher idiom is back:"; printf '%s\n' "$banned" | sed 's/^/    /'; st=1; }
ok
# ...and the ban's own population is non-empty, or it is a gate over nothing.
nsh=$(cd "$ROOT" && git ls-files -- '*.sh' | grep -c . || true)
[ "$nsh" -gt 10 ] || bad "the ban scanned $nsh shell files — the population collapsed"; ok
# ...and it FIRES on a planted line, so "clean" means "looked and found nothing".
plant="$TMP/plant.sh"; printf '#!/usr/bin/env bash\ncommand -v python3 >/dev/null 2>&1 || PY=python\n' > "$plant"
grep -qE 'command -v (python3|python|py)\b' "$plant" || bad "the ban predicate does not match the idiom it bans"; ok
printf '#!/usr/bin/env bash\n# command -v python3 is the retired idiom\n' > "$plant"
awk '$0 !~ /^[[:space:]]*#/' "$plant" | grep -qE 'command -v (python3|python|py)\b' \
  && bad "the ban fires on a COMMENT explaining the idiom"; ok

# ---- 3a. THE KIT-DIR WRAPPER BAN (TOOL-aSparedSpawn-4 S12) ----------------------------------------
# Every copy of `resolve_kit_dir` reads its heredoc with the builtin `read`, because the `cat` capture
# it replaced forked a subshell and exec'd `cat` at every call of every copy. §2 grades the bytes
# BETWEEN the markers, and the wrapper sits outside them, so without this the old capture could come
# back in any copy with parity still green. The population is §2's own for the `resolve_kit_dir` row,
# suites, product files and the extensionless hooks alike, derived by the same grep. Comments are
# stripped first, for §3's reason. The idiom is spelled in pieces so this file carries none of it, and
# no shell reader takes the line for a heredoc opener.
# WHAT THIS DOES NOT CHECK: a capture of any other heredoc tag, or one split across lines; the
# spawn-idiom lint of the gate-lint kit owns the general class on product files.
RKD_IDIOM="\$(c""at <""<'RKD'"
scan_rkd_capture() {  # file paths on stdin -> "file:line" per non-comment line holding the idiom
  awk -v idiom="$RKD_IDIOM" '
    { f = $0; n = 0
      while ((getline line < f) > 0) {
        n++; sub(/\r$/, "", line)
        if (line ~ /^[[:space:]]*#/) continue
        if (index(line, idiom)) printf "%s:%d\n", f, n
      }
      close(f) }'
}
rkd_pop=$(cd "$ROOT" && git grep -l "^# >>> resolve_kit_dir" -- '*.sh' '*.py' '.githooks/*' WIRE-INTO-PROJECT.md \
  | grep -v "^$KIT_REL/resolve_kit_dir" || true)
rkd_hits=$(cd "$ROOT" && printf '%s\n' "$rkd_pop" | scan_rkd_capture)
[ -z "$rkd_hits" ] || { echo "FAIL a resolve_kit_dir copy captures its heredoc with cat again; read it with IFS= read -r -d '' instead:"; printf '    %s\n' "${rkd_hits//$'\n'/$'\n'    }"; st=1; }
ok
# ...the population is real, and holds a suite, a product file and a hook, or it is a gate over less.
mapfile -t rkd_rows <<<"$rkd_pop"
[ "${#rkd_rows[@]}" -gt 10 ] || bad "the kit-dir wrapper ban scanned a collapsed population"; ok
{ [[ $rkd_pop$'\n' == *.test.sh$'\n'* ]] && [[ $'\n'$rkd_pop == *$'\n'.githooks/* ]]; } \
  || bad "the kit-dir wrapper ban population lost its suites or its hooks"; ok
# ...and it FIRES on a planted wrapper, and stays SILENT on a comment spelling the same idiom.
plant="$TMP/rkd.test.sh"
printf 'resolve_kit_dir() {\n  "$1" -c "%s\n' "$RKD_IDIOM" > "$plant"
[ "$(printf '%s\n' "$plant" | scan_rkd_capture | wc -l)" = 1 ] || bad "the kit-dir wrapper ban does not fire on a planted cat capture"; ok
printf '#!/usr/bin/env bash\n  # the old wrapper read %s, which forked\n' "$RKD_IDIOM" > "$plant"
[ -z "$(printf '%s\n' "$plant" | scan_rkd_capture)" ] || bad "the kit-dir wrapper ban fires on a COMMENT spelling the idiom"; ok

# ---- 3b. THE INVOCATION-SHAPE BAN ---------------------------------------------------------------
# The §3 ban above matches the retired IDIOM (`command -v python3 …`). A launcher invoked BARE —
# `python -c "…"`, `PYBIN=python3`, `$(python …)` — carries no idiom to match, so §3 could not see
# it. Measured: exactly that shape shipped in <prefix>/drift-audit/adopt-drift-audit.sh and was found by
# an adversarial review, not by this gate. This ban keys on the INVOCATION instead, so the thing it
# catches is "a python was run without being resolved" rather than "someone wrote the old sentence".
#
# TWO EXEMPTIONS, both narrow and both visible in the source being scanned:
#   * the resolver BLOCK itself — the one place the candidate names must appear, delimited by its own
#     markers, so the exemption cannot spread past them;
# THE ASSIGNMENT HALF IS NOT ANCHORED TO THE LINE START. `PY=$(resolve_python) || PY=python3` puts
# the bare fallback MID-LINE, `export PY=python3` puts a keyword in front of it, and `PY="python3"`
# quotes it — all three passed the first cut, and one of them was two lines above a site this very
# commit had marked `gov:literal-python`. A predicate that only reads column one is a predicate that
# reads the tidiest third of the population.
#
# TWO EXEMPTIONS, both narrow and both visible in the source being scanned:
#   * a line marked `gov:literal-python — <reason>`, which is an author's claim with the reason
#     attached. Which lines carry it is a grep for the marker, not a figure kept here; when this
#     was written each was a launcher NAME printed or rendered rather than executed (a remedy
#     string, a committed Skill render, an adopter-layout fallback).
# Scope is `*.sh`. Widening to .githooks/, *.json and *.md was measured and rejected: 46 further hits
# across 15 files, every one operator prose, which would need a 46-entry allowlist on day one — an
# allowlist that size is a second source of truth, not a gate.
#
# THE THIRD SHAPE is a PARAMETER DEFAULT: `py=${GOV_PYTHON:-python}`, `"${PYBIN:-python}" x.py`. It
# names a launcher after `:-`, so neither predicate above sees it, and it is a resolver of its own —
# one that never RUNS its candidate. Measured (the aReplayedCard closing review, F2): that exact line
# shipped in the kickoff checker's `--card --append` and locked every commit out on a host with only
# `python3`, and six test suites carried the same default. `${GOV_PYTHON:-}` — an EMPTY default —
# is the near-miss the predicate must not fire on: it is the resolver block's own spelling.
bare_scan() {  # $1=file -> "file:line:text" per bare-launcher site
  awk -v F="$1" '
    /^# >>> resolve_python/ { b = 1 }
    b { if (/^# <<< resolve_python/) b = 0; next }
    /^[[:space:]]*#/ { next }
    /gov:literal-python/ { next }
    /(^|[;&|(){}`!]|&&|\|\||\$\(|(^|[^A-Za-z0-9_])(if|elif|then|else|while|until|do|exec|env|time|nohup|xargs|sudo|command))[[:space:]]*(python3|python|py)([[:space:]]|$)/ ||
    /(^|[^A-Za-z0-9_$])(export[[:space:]]+)?[A-Za-z_][A-Za-z0-9_]*=["'"'"']?(python3|python|py)["'"'"']?([[:space:]]|;|\)|$)/ ||
    /:-["'"'"']?(python3|python|py)["'"'"']?\}/ \
      { printf "%s:%d:%s\n", F, NR, $0 }
  ' "$1"
}

bare=$(cd "$ROOT" && git ls-files -- '*.sh' | grep -v '^'"$KIT_REL/resolve-python"'' | while IFS= read -r f; do
         [ -n "$f" ] && [ -f "$f" ] && bare_scan "$f"
       done)
[ -z "$bare" ] || { echo "FAIL a python launcher is invoked without being resolved:"; printf '%s\n' "$bare" | sed 's/^/    /'; st=1; }
ok

# ...and the ban FIRES on the exact line that got past §3. Kept verbatim, with its provenance: this
# shipped, ran, and was caught by a person.
plant="$TMP/bare.sh"
{ printf '#!/usr/bin/env bash\n'
  printf 'KIT_REL="$(python -c "import os,sys;print(os.path.relpath(sys.argv[1],sys.argv[2]))" "$A" "$B")"\n'
} > "$plant"
[ "$(bare_scan "$plant" | wc -l)" = 1 ] || bad "the ban does not fire on the site that got past the idiom ban"; ok
# ...the second live shape it must catch: an assignment to a bare name.
printf '#!/usr/bin/env bash\nPYBIN=python3\n' > "$plant"
[ "$(bare_scan "$plant" | wc -l)" = 1 ] || bad "the ban does not fire on a bare launcher ASSIGNMENT"; ok
# ...and the resolved shape it must NOT catch, or every migrated site reds.
printf '#!/usr/bin/env bash\nPY=$(resolve_python) || exit 2\n"$PY" x.py\n' > "$plant"
[ -z "$(bare_scan "$plant")" ] || bad "the ban fires on a correctly resolved invocation"; ok
# ...the two exemptions, each with its own red half so neither is a blanket hole.
printf '#!/usr/bin/env bash\nPY=python3   # gov:literal-python — printed, never run\n' > "$plant"
[ -z "$(bare_scan "$plant")" ] || bad "a marked literal is not exempt"; ok
printf '#!/usr/bin/env bash\nPY=python3\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "the SAME line without the marker is exempt — the marker is doing nothing"; ok
# The block fixture must plant a line the ban DOES match, or "exempt" and "never matched" are the
# same observation. `PY=python3` inside the block is exactly such a line — verified below, outside it.
{ printf '# >>> resolve_python\n'; printf '  PY=python3\n'; printf '# <<< resolve_python\n'; } > "$plant"
[ -z "$(bare_scan "$plant")" ] || bad "the resolver block is not exempt from its own ban"; ok
printf '#!/usr/bin/env bash\n  PY=python3\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "the block fixture plants a line the ban never matches — the exemption arm proves nothing"; ok
{ printf '# >>> resolve_python\n'; printf '# <<< resolve_python\n'; printf 'python x.py\n'; } > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "the block exemption leaks past its closing marker"; ok
# ...the three shapes the first cut let through, each measured live on this tree before the fix.
printf '#!/usr/bin/env bash\nPY=$(resolve_python) || PY=python3\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "a MID-LINE bare fallback is not caught"; ok
printf '#!/usr/bin/env bash\nexport PY=python3\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "an EXPORTED bare assignment is not caught"; ok
printf '#!/usr/bin/env bash\nPY="python3"\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "a QUOTED bare assignment is not caught"; ok
# ...the parameter-default shape, the two spellings that shipped, and its one near-miss.
printf '#!/usr/bin/env bash\n    py=${GOV_PYTHON:-python}\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "a PARAMETER-DEFAULT launcher (\${X:-python}) is not caught — the shape that locked the card append"; ok
printf '#!/usr/bin/env bash\nout=$( "${PYBIN:-python}" x.py 2>&1 )\n' > "$plant"
[ -n "$(bare_scan "$plant")" ] || bad "a quoted parameter-default launcher invocation is not caught"; ok
printf '#!/usr/bin/env bash\nPY=$(resolve_python "${GOV_PYTHON:-}") || exit 2\n' > "$plant"
[ -z "$(bare_scan "$plant")" ] || bad "an EMPTY default \${GOV_PYTHON:-} fires the parameter-default ban"; ok
# ...and the ban's own population is real, or it is a gate over nothing.
nsh2=$(cd "$ROOT" && git ls-files -- '*.sh' | grep -cv '^'"$KIT_REL/resolve-python"'' || true)
[ "$nsh2" -gt 10 ] || bad "the invocation ban scanned $nsh2 shell files — the population collapsed"; ok

# ---- 3c. THE {prefix} RESOLUTION BAN ------------------------------------------------------------
# §2 grades the MARKED copies of the `{prefix}` resolution; this is what stops an UNMARKED one, which
# is how eleven of them came to exist unseen (TOOL-aRepatriatedFork-47 S7). Outside a
# `resolve_prefix_token` or `resolve_prefix_sh` block, no tracked `*.sh` or `*.py` line outside the memory
# tree, whose scripts are records of past runs, and no line
# of the runbook may resolve the token by hand. The forms matched are a Python `.replace(` whose
# first argument opens with the token, in either quote style; a shell `#"{prefix}/"` prefix strip;
# and a `sed` substitution whose pattern begins with the token and its slash.
#
# WHAT IT CANNOT SEE, so a green run is not misread: a line whose first non-blank is `#` (every
# comment, so prose explaining the form never reds); `re.sub`, `str.replace(s, …)`, a token held in
# a variable or built by concatenation; a bash `${x/…}` or `${x//…}` substitution; any file outside
# the population named above, including `.githooks/*` and every other Markdown file.
scan_prefix_token() {  # file paths on stdin -> "file:line:text" per hand-written resolution outside a block
  awk '
    { f = $0; b = 0; n = 0
      while ((getline line < f) > 0) {
        n++; sub(/\r$/, "", line)
        if (line ~ /^# >>> resolve_prefix_(token|sh)/) b = 1
        if (b) { if (line ~ /^# <<< resolve_prefix_(token|sh)/) b = 0; continue }
        if (line ~ /^[[:space:]]*#/) continue
        if (line ~ /\.replace\(["\047][{]prefix[}]/ || line ~ /#"[{]prefix[}]\/"/ ||
            line ~ /sed[^|]*s[^[:alnum:][:space:]][{]prefix[}]\//)
          printf "%s:%d:%s\n", f, n, line
      }
      close(f) }'
}
pfx_pop=$(cd "$ROOT" && git ls-files -- '*.sh' '*.py' WIRE-INTO-PROJECT.md ':!memory/')
pfx_hits=$(cd "$ROOT" && printf '%s\n' "$pfx_pop" | scan_prefix_token)
[ -z "$pfx_hits" ] || { echo "FAIL a {prefix} token is resolved by hand outside a marked block:"; printf '%s\n' "$pfx_hits" | sed 's/^/    /'; st=1; }
ok
# ...and the population is real: the shell and Python files, and the one Markdown file named.
[ "$(printf '%s\n' "$pfx_pop" | grep -c .)" -gt 10 ] || bad "the {prefix} ban scanned a collapsed population"; ok
printf '%s\n' "$pfx_pop" | grep -qx 'WIRE-INTO-PROJECT.md' || bad "the {prefix} ban does not read the runbook"; ok
# ...and each banned form FIRES on a plant, spelled through $PT so this file carries none of them.
plant="$TMP/pfx.py"
for form in "x = s.replace(\"$PT/\", \"\")" "x = s.replace('$PT', tr)" \
            "p=\"\${SELF_PRE}\${p#\"$PT/\"}\"" "s=\$(printf x | sed \"s#$PT/#\$pre#g\")"; do
  printf '%s\n' "$form" > "$plant"
  [ "$(printf '%s\n' "$plant" | scan_prefix_token | wc -l)" = 1 ] || bad "the {prefix} ban does not fire on: $form"; ok
done
# ...the block exemption, with its red half and its closing edge.
{ printf '# >>> resolve_prefix_token\n'; printf '    return s.replace("%s/", "")\n' "$PT"; printf '# <<< resolve_prefix_token\n'; } > "$plant"
[ -z "$(printf '%s\n' "$plant" | scan_prefix_token)" ] || bad "a resolution inside a marked block reds the {prefix} ban"; ok
{ printf '# >>> resolve_prefix_sh\n'; printf '# <<< resolve_prefix_sh\n'; printf 'x = s.replace("%s/", "")\n' "$PT"; } > "$plant"
[ -n "$(printf '%s\n' "$plant" | scan_prefix_token)" ] || bad "the {prefix} block exemption leaks past its closing marker"; ok
printf '    # s.replace("%s/", "") is the hand-written form\n' "$PT" > "$plant"
[ -z "$(printf '%s\n' "$plant" | scan_prefix_token)" ] || bad "the {prefix} ban fires on a COMMENT explaining the form"; ok

# ---- 3d. THE SIBLING-KIT PATH BAN (TOOL-dFairHearing-43 S6) -----------------------------------------
# A kit file finds a sibling kit through `resolveKitDir`, never at a hard-coded path: no tracked JS file
# under the install prefix joins `dirname(__dirname)` to a quoted name, on a line whose first non-space
# characters are not `//` or `*`. WHAT IT CANNOT SEE: a sibling path built over two statements, or one
# joined from `__dirname` and `'..'`.
scan_sibling_path() {  # file paths on stdin -> "file:line:text" per hard-coded sibling join
  while IFS= read -r f; do
    grep -nE "dirname\(__dirname\)[[:space:]]*,[[:space:]]*['\"\`]" "$f" | grep -vE '^[0-9]+:[[:space:]]*(//|\*)' | sed "s|^|$f:|"
  done
}
sib_pop=$(cd "$ROOT" && git ls-files -- "${PFX}*.js")
sib_hits=$(cd "$ROOT" && printf '%s\n' "$sib_pop" | scan_sibling_path)
[ -z "$sib_hits" ] || { echo "FAIL FH43 AC6 a JS file finds a sibling kit at a hard-coded path:"; printf '    %s\n' "${sib_hits//$'\n'/$'\n'    }"; st=1; }
ok
mapfile -t _sib_rows <<<"$sib_pop"
[ "${#_sib_rows[@]}" -gt 10 ] || bad "FH43 AC6 the sibling-kit path ban scanned a collapsed population"; ok
plant="$TMP/sib.js"
printf "const p = path.join(path.dirname(__dirname), 'kit', 'a.js')\n" > "$plant"
[ "$(printf '%s\n' "$plant" | scan_sibling_path | wc -l)" = 1 ] || bad "FH43 AC6 the sibling-kit path ban does not fire on a planted line"; ok
printf "  // path.join(path.dirname(__dirname), 'kit') is the retired form\n" > "$plant"
[ -z "$(printf '%s\n' "$plant" | scan_sibling_path)" ] || bad "FH43 AC6 the sibling-kit path ban fires on a planted comment"; ok

# ---- 3e. THE BARE RELATIVE-PATH BAN, ITS PLANTS (TOOL-dBridgedDrive-1 AC4) ---------------------------------
# `rel_path.py --census` over planted files alone: its run over the tree is the leg `portability (a relative
# path across drives)`, which every bar runs, and this suite is held. Each exemption has its red half, so none
# clears more than its own lines; the block is exempt by its text, never by its markers alone. WHAT THIS DOES
# NOT CHECK: the tree, and all the module's docstring names.
RP_CALL='x = os.path.relpath(a, b)'; RP_PY=rp.py; RP_SH=rp.sh
RP_BLOCK=$(awk '/^# >>> derive_rel_path/ { on = 1 } on { sub(/\r$/, ""); print } /^# <<< derive_rel_path/ { exit }' "$HERE/rel_path.py")
RP_NO_TRY=$(awk '/^    try:$/ { next } /^    except ValueError:$/ { getline; next } { sub(/^        rel = /, "    rel = "); print }' <<<"$RP_BLOCK")
RP_AFTER=$(( $(grep -c '' <<<"$RP_BLOCK") + 1 ))
check_census() { # <owed exit> <text its output holds> <file name> <what it proves> <line>... -> one arm
  local want=$1 needle=$2 file="$TMP/$3" why=$4; shift 4
  printf '%s\n' "$@" > "$file"
  out=$(cd "$HERE" && "$REALPY" rel_path.py --census "$file" 2>&1); rc=$?
  { [ "$rc" = "$want" ] && [[ $out == *"$needle"* ]]; } || bad "BD1 AC4 the bare-call census, $why: rc=$rc $out"; ok
}
check_census 1 "$RP_PY:2: $RP_CALL" $RP_PY "a bare call is not named by file and line" 'import os' "$RP_CALL"
check_census 1 "$RP_SH:2: " $RP_SH "a bare call in a shell file is missed" '#!/usr/bin/env bash' "\"\$PY\" -c '$RP_CALL'"
check_census 1 "$RP_PY:1: " $RP_PY "a bare call held in a string is missed" "TEXT = '$RP_CALL'"
check_census 0 " · 1 in the block" $RP_PY "the block is not exempt" "$RP_BLOCK"
check_census 0 " · 1 in the block" $RP_SH "the block is not exempt in a shell file" "$RP_BLOCK"
check_census 1 "not the canonical text" $RP_PY "a block with its try removed is exempt" "$RP_NO_TRY"
check_census 1 "not the canonical text" $RP_PY "a block edited around its try is exempt" "${RP_BLOCK/two Windows drives/two drives}"
check_census 1 "$RP_PY:2: $RP_CALL" $RP_PY "the two markers alone clear a call" '# >>> derive_rel_path' "$RP_CALL" '# <<< derive_rel_path'
check_census 1 "$RP_PY:$RP_AFTER: $RP_CALL" $RP_PY "the block exemption leaks past its close" "$RP_BLOCK" "$RP_CALL"
check_census 0 " · 1 guarded" $RP_PY "a try catching ValueError is not exempt" 'try:' "    $RP_CALL" 'except (OSError, ValueError):' '    x = a'
check_census 1 "$RP_PY:2: " $RP_PY "a try catching another error is exempt" 'try:' "    $RP_CALL" 'except OSError:' '    x = a'
check_census 1 "$RP_PY:4: " $RP_PY "a call in the handler is exempt" 'try:' '    x = a' 'except ValueError:' "    $RP_CALL"
check_census 0 " · 1 marked" $RP_PY "a marked call is not exempt" "$RP_CALL  # gov:one-root — a walk up from b"
check_census 1 "$RP_PY:1: " $RP_PY "a marker with no reason is exempt" "$RP_CALL  # gov:one-root — "
check_census 1 "census: 1 bare call(s)" $RP_PY "a marker clears more than its own line" "$RP_CALL  # gov:one-root — a walk up from b" "$RP_CALL"
check_census 2 "no call found" $RP_PY "a comment or posixpath is read as a call, or an empty census passes" "# $RP_CALL" 'x = posixpath.relpath(a, b)'

[ "$st" = 0 ] && echo "PASS — resolve-python: $n assertions held"
exit "$st"
