#!/usr/bin/env bash
# adopt-roles.sh — install the role catalogue's project-facing surface: the `/build` Skill, one
# agent type per agent role under `.claude/agents/`, and the role index `.claude/roles.json`.
#
#   <prefix>/roles/adopt-roles.sh --scaffold   # render all three, print each written path and the restart notice,
#                                              # then seed the work-order legacy home once, absent-only
#   <prefix>/roles/adopt-roles.sh --check      # render in memory and byte-compare all three with the files on disk
#
# Exit 0 = rendered / in sync · 1 = stale, absent, a surviving token, a stage disagreement or a
# refused agent render, each named · 2 = usage, a failed derivation, an absent conf or a dead
# catalogue probe · 3 = no governing doc at `CHARTER`: the Skill alone rendered or compared, and one
# line names the doc and the key.
#
# NO GOVERNING DOC IS A DECLARED OUTCOME, NOT A REFUSAL (TOOL-aOrientedCast-8 section 8 F3). A default
# install lands the playbook wherever its answers put it while the memory-tree seed writes
# `CHARTER="AGENTS.md"`, so a fresh adopter often has no file there. Every agent type appends the
# charter's cited rule lines and carried sections, so none can be rendered; the Skill needs no
# charter, so it still is, and the descriptor's
# `no-governing-doc` outcome accepts exit 3, so the apply succeeds and check-wiring names the doc.
#
# THE AGENT RENDER is `render_agents.py --write` or `--check` beside this file, run through the
# resolved python; its lines pass through, and under `--check` its own `--write` remedy line is
# replaced by this script's `--scaffold`, so one leg and one remedy grade all three artifacts
# (TOOL-aOrientedCast-8 S4).
#
# The shape is the unattended kit's adopter (KICK-aOrientedCast-2): the same `.git` walk derives the
# kit's repo-relative path and the tool root, every `{{TOKEN}}` is substituted literally, and both
# sides of the compare are CR-normalised. NO `fail()` HELPER, for that adopter's reason: check-arms
# grades a script defining one as a gate, and an adopter is not a gate.
#
# THE HARNESS CITATIONS (TOOL-dRenderedAnchor-2, TOOL-dRenderedAnchor-3). Before the plain
# `{{TOOL_ROOT}}` substitution, every `{{TOOL_ROOT}}<home>/<file>` citation of the template that
# `roles_lib.resolve_cited_paths` holds is replaced by the path it resolves, one whole citation at a
# time, so a held citation never rewrites a longer one it prefixes. Only
# a `workflow`-driver harness of the workflow table resolves through the role index's call, with the
# tool root as `here`, so `/build` names each harness where the role index lists it, a kit landed
# under its id behind a `rendered` receipt row included. Every other citation resolves from the kit
# directory, the call `derive_kit_paths` makes, so its probes stop at `<tool root>/<home>/`, and at a
# prefixed install an adopter's file at the repository root is never named. A citation neither call
# holds falls through to the plain substitution. In gov every citation is held at
# `<tool root>/<home>/`, so the render is unchanged.
# The answer reads the disk at render time: an `apply` that runs this before the harnesses are
# rendered writes the plain path, and `--check` then reads the Skill out of sync until `--scaffold`.
#
# THE STAGE BINDING. Each `## Stage <n> — <workflow>` heading of the template must name a workflow
# the loop definition places at order <n>, the headings run in strictly ascending order, and every
# workflow of order 1 or more is named by exactly one heading. The orders are the loop definition's
# (TOOL-dDeclaredLoop-1), read through `roles_lib.read_workflow_order`, the library's one reader of
# them, as one `name<TAB>order` line per workflow; no awk parses TOML. It runs inside `render_skill`,
# so `--check` grades exactly what `--scaffold` would write.
#
# WHAT THIS DOES NOT CHECK: what a stage's body says, whether the commands it names exist, or any
# fact about a workflow but its name and its order. A loop definition that does not read, or no loop
# kit, is a failed derivation, exit 2, and one that places zero workflows refuses as a dead probe
# rather than passing.
set -u
MODE="${1-}"
case "$MODE" in
  --scaffold|--check) ;;
  *) echo "usage: $0 --scaffold | --check"; exit 2 ;;
esac

KIT_DIR=.; [[ $0 == */* ]] && KIT_DIR=${0%/*}; KIT_DIR="$(cd "$KIT_DIR" && pwd)"
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "roles: not a git repo"; exit 2; }

# A LOGICAL upward walk from the kit dir to the first `.git` (a file in a linked worktree, hence -e),
# building the kit's repo-relative path from basenames. adopt-unattended.sh says why no path string is
# compared and why the walk is not physical.
KIT_REL=""; _p="$KIT_DIR"
while : ; do
  _parent=${_p%/*}; _parent=${_parent:-/}
  [ "$_parent" = "$_p" ] && { KIT_REL=""; break; }
  KIT_REL="${_p##*/}${KIT_REL:+/$KIT_REL}"
  [ -e "$_parent/.git" ] && break
  _p="$_parent"
done
[ -n "$KIT_REL" ] || { echo "roles: KIT_DIR derived empty — no .git above the kit at $KIT_DIR"; exit 2; }
TOOL_ROOT=${KIT_REL%/*}; [ "$TOOL_ROOT" = "$KIT_REL" ] && TOOL_ROOT=""
[ -z "$TOOL_ROOT" ] || TOOL_ROOT="$TOOL_ROOT/"

cd "$ROOT" || exit 2
CONF=".memory-tree.conf"
[ -f "$CONF" ] || { echo "roles: no $CONF at the repo root, so MEMORY_ROOT cannot be read"; exit 2; }

# The resolver, INLINE: this kit is copy-installed as a standalone directory, so the shared lib does
# not exist in an adopting repo. Byte-identical to the canonical copy its marker line names.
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
PY=$(resolve_python) || exit 2

# MEMORY_ROOT and CHARTER are read with the library's ONE conf grammar — `export`, quotes and a
# trailing `# comment` included — never a second parser here (TOOL-aOrientedCast-15 S6: a bare `sed`
# exited 2 on the `export` form and rendered a trailing comment into the Skill).
MEMORY_ROOT=$("$PY" -B -c 'import pathlib, sys
sys.path.insert(0, sys.argv[1])
import roles_lib
print(roles_lib.read_conf_key(pathlib.Path(sys.argv[2]), "MEMORY_ROOT") or "")' "$KIT_DIR" "$CONF") \
  || { echo "roles: MEMORY_ROOT could not be read from $CONF"; exit 2; }
MEMORY_ROOT=${MEMORY_ROOT%$'\r'}
[ -n "$MEMORY_ROOT" ] || { echo "roles: MEMORY_ROOT is blank or absent in $CONF"; exit 2; }

TEMPLATE="$KIT_DIR/SKILL.template.md"
CATALOGUE="$KIT_DIR/workflows.toml"
# The Skill home is govkit's `{skill_home}`, exported into this spawn; run by hand, Claude Code's.
OUT="${GOV_SKILL_HOME:-.claude/skills}/build/SKILL.md"

render_skill() { # -> the render on stdout; 1 a stage disagreement or a surviving token, 2 a dead probe
  [ -f "$TEMPLATE" ] && [ -f "$CATALOGUE" ] || { echo "roles: $KIT_REL lacks SKILL.template.md or workflows.toml" >&2; return 2; }
  local bind rc out left orders
  # THE ORDERS (TOOL-dDeclaredLoop-1): one `name<TAB>order` line per workflow the loop definition
  # places, through the library's one reader of it. A refused read prints its own line and is exit 2.
  orders=$("$PY" -B -c 'import sys
sys.path.insert(0, sys.argv[1])
import roles_lib
try:
    placed = roles_lib.read_workflow_order(sys.argv[1])
except roles_lib.RolesError as e:
    sys.exit("roles: %s" % e)
sys.stdout.buffer.write("".join("%s\t%d\n" % kv for kv in placed.items()).encode("utf-8"))' "$KIT_DIR") || return 2
  bind=$(WORKFLOW_ORDERS="$orders" awk -v tpl="$KIT_REL/SKILL.template.md" '
    BEGIN {
      k = split(ENVIRON["WORKFLOW_ORDERS"], row, "\n")
      for (i = 1; i <= k; i++) { sub(/\r$/, "", row[i]); if (split(row[i], f, "\t") == 2) { n++; st[f[1]] = f[2] + 0 } }
      if (n == 0) { print "roles: dead probe — the loop definition placed zero workflows"; dead = 1; exit 2 }
    }
    { sub(/\r$/, "") }
    /^## Stage / {
      h = "heading \"" $0 "\" at " tpl ":" FNR
      if (NF != 5 || $4 != "—" || $3 !~ /^[0-9]+$/) { print "roles: " h " is not of the form ## Stage <n> — <workflow>"; bad = 1; next }
      num = $3 + 0; wf = $5
      if (!(wf in st)) { print "roles: " h " names no [[workflow]] row of the loop definition"; bad = 1; next }
      if (st[wf] != num) { print "roles: " h " says stage " num " but the order of the entry " wf " is " st[wf] " in the loop definition"; bad = 1 }
      if (seen[wf]++) { print "roles: " h " names the entry " wf " a second time"; bad = 1 }
      if (num <= last) { print "roles: " h " does not ascend past stage " last; bad = 1 }
      last = num
    }
    END {
      if (dead) exit 2
      for (w in st) if (st[w] >= 1 && !(w in seen)) { print "roles: the entry " w " (order " st[w] ") of the loop definition is named by no ## Stage heading"; bad = 1 }
      exit bad
    }' "$TEMPLATE"); rc=$?
  [ "$rc" -eq 0 ] || { printf '%s\n' "$bind" >&2; return "$rc"; }
  # The `X` sentinel keeps trailing newlines `$( )` would strip. The replacements are QUOTED, because
  # bash 5.1+ reads an unquoted `&` in one as the matched text.
  # THE CITATION PASS (TOOL-dRenderedAnchor-2, TOOL-dRenderedAnchor-3): the template's text, with each
  # `{{TOOL_ROOT}}` citation `resolve_cited_paths` holds replaced through `TOOL_ROOT_CITE_RE.sub`, one
  # whole match at a time: the pattern's `[\w.-]+` is greedy, so a longer citation is its own match and
  # never takes a shorter one's path. The path is relative to the first directory above the kit
  # holding `.git`, the walk that derived TOOL_ROOT. The bytes go out through `sys.stdout.buffer`, so
  # a Windows python writes no CRLF. The plain substitution then answers every citation not held.
  out=$("$PY" -B -c 'import pathlib, sys
sys.path.insert(0, sys.argv[1])
import roles_lib
kit = pathlib.Path(sys.argv[1]).absolute()
root = next((d for d in (kit, *kit.parents) if (d / ".git").exists()), kit)
text = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
held = dict(roles_lib.resolve_cited_paths(text, kit, root, roles_lib.load_workflows(kit)))
sys.stdout.buffer.write(roles_lib.TOOL_ROOT_CITE_RE.sub(
    lambda m: held.get(m.group(0), m.group(0)), text).encode("utf-8"))' "$KIT_DIR" "$TEMPLATE" && printf X) \
    || { echo "roles: the citation pass over $KIT_REL/SKILL.template.md failed" >&2; return 2; }
  out=${out%X}
  out=${out//$'\r'/}
  out=${out//\{\{KIT_DIR\}\}/"$KIT_REL"}
  out=${out//\{\{TOOL_ROOT\}\}/"$TOOL_ROOT"}
  out=${out//\{\{MEMORY_ROOT\}\}/"$MEMORY_ROOT"}
  if left=$(printf '%s' "$out" | grep -nF '{{'); then
    echo "roles: a token survived the render of $KIT_REL/SKILL.template.md:" >&2
    printf '    line %s\n' "${left//$'\n'/$'\n'    line }" >&2
    return 1
  fi
  printf '%s' "$out"
}

body=$(render_skill && printf X) || exit $?
body=${body%X}

AGENTS="$KIT_DIR/render_agents.py"
[ -f "$AGENTS" ] || { echo "roles: $KIT_REL lacks render_agents.py, so no agent type can be rendered"; exit 2; }

# THE GOVERNING DOC, read with the library's own conf grammar so this decides exactly where the agent
# render would refuse with R0. A python that cannot read it is exit 2, never a silent "no doc".
CHARTER=$("$PY" -B -c 'import pathlib, sys
sys.path.insert(0, sys.argv[1])
import roles_lib
print(roles_lib.read_conf_key(pathlib.Path(sys.argv[2]), "CHARTER") or "")' "$KIT_DIR" "$CONF") \
  || { echo "roles: CHARTER could not be read from $CONF"; exit 2; }
CHARTER=${CHARTER%$'\r'}
nodoc=""
if [ -z "$CHARTER" ]; then
  nodoc="roles: no governing doc — CHARTER in $CONF is blank or absent, so the agent types and the role index are not rendered. Fix: write the doc, point CHARTER at it, then run bash $KIT_REL/adopt-roles.sh --scaffold"
elif [ ! -f "$CHARTER" ]; then
  nodoc="roles: no governing doc — CHARTER in $CONF names $CHARTER, which is not a file, so the agent types and the role index are not rendered. Fix: write that doc or point CHARTER at it, then run bash $KIT_REL/adopt-roles.sh --scaffold"
fi

if [ "$MODE" = "--check" ]; then
  stale=0
  if [ ! -f "$OUT" ]; then
    echo "roles: $OUT is not rendered"; stale=1
  else
    disk=$(tr -d '\r' < "$OUT" && printf X); disk=${disk%X}
    [ "$disk" = "$body" ] || { echo "roles: $OUT is out of sync with $KIT_REL/SKILL.template.md"; stale=1; }
  fi
  if [ -n "$nodoc" ]; then
    echo "$nodoc"
  else
    # The renderer's own remedy names `--write`, which renders the agent types alone; this script's
    # `--scaffold` is the one remedy for all three artifacts, so that line is replaced below.
    agents_out=$("$PY" -B "$AGENTS" --check 2>&1); arc=$?
    printf '%s\n' "$agents_out" | grep -v '^render_agents: remedy — '
    [ "$arc" -eq 0 ] || stale=1
  fi
  [ "$stale" -eq 0 ] || { echo "roles: remedy — bash $KIT_REL/adopt-roles.sh --scaffold"; exit 1; }
  [ -z "$nodoc" ] || exit 3
  exit 0
fi

# The agent render FIRST: it renders everything in memory before it writes, so a refusal writes
# nothing, and the Skill is then not written beside an unrendered catalogue either.
if [ -z "$nodoc" ]; then
  "$PY" -B "$AGENTS" --write || { echo "roles: the agent render refused, so nothing more was written — fix what it named and re-run $0 --scaffold"; exit 1; }
fi

new=""; [ -f "$OUT" ] || new=1
mkdir -p "${OUT%/*}" || exit 2
printf '%s' "$body" > "$OUT" || exit 2
echo "$OUT"
# Whether a running session lists a Skill written after it started is UNVERIFIED on this CLI; the
# line states the conservative rule.
[ -z "$new" ] || echo "roles: a session started before this write may not list /build until it restarts"
# THE WORK-ORDER LEGACY SEED (TOOL-dBoundRoles-17 S6): the work orders and returns the catalogue
# checker's R16 would refuse today, seeded ONCE into <MEMORY_ROOT>/project/work-order-legacy.txt by the
# memory-tree kit's unregistered seed form, its copy found by the library's `resolve_kit_dir`, running
# `check_roles.py --legacy-rows`. Absent-only: an armed home prints `present` and is never re-seeded
# over, so every `--scaffold` an update re-runs leaves it as it is. It needs no governing doc. No
# memory-tree kit, or a failed seed, is one line and no refusal: R16 then prints itself unarmed,
# naming the seed command, and never reads green.
if LL_DIR=$("$PY" -B -c 'import sys
sys.path.insert(0, sys.argv[1])
import roles_lib
try:
    print(roles_lib.resolve_kit_dir("memory-tree", "legacy_ledger.py", sys.argv[1]).as_posix())
except LookupError as e:
    sys.exit(str(e))' "$KIT_DIR" 2>&1); then
  mkdir -p "$MEMORY_ROOT/project" || exit 2
  LL_OUT=$("$PY" -B "${LL_DIR%$'\r'}/legacy_ledger.py" seed --home "$MEMORY_ROOT/project/work-order-legacy.txt" \
    -- python "$KIT_REL/check_roles.py" --legacy-rows --out '{out}' 2>&1)
  printf '%s\n' "$LL_OUT" | sed 's/^/roles: work-order legacy seed — /'
else
  echo "roles: the work-order legacy population is not seeded, so R16 stays unarmed: ${LL_DIR%$'\r'}"
fi
[ -z "$nodoc" ] || { echo "$nodoc"; exit 3; }
exit 0
