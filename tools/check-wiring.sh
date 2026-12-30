#!/usr/bin/env bash
# check-wiring.sh — detect coding-governance tools installed-but-unwired in THIS repo, and
# (with --fix/--session) wire the zero-risk ones. Spec: memory/builds/aWireWarden/.
#
#   check-wiring.sh            # --check (default): report; exit 1 if any installed tool is unwired
#   check-wiring.sh --fix      # wire the safe cases (core.hooksPath when unset; core.sshCommand when
#                              # no scope sets it; a hook this checkout tracks 100644 staged 100755,
#                              # blob unchanged, for the operator to commit); exit reflects remainder
#   check-wiring.sh --session  # like --fix but ALWAYS exit 0 and stages no hook mode — the SessionStart hook mode
#   check-wiring.sh --resolve-fragment <f.fragment.json>   # print the fragment's hook path with
#                              # {kit}/{here} expanded — the value the arms below decide on, twinned
#                              # on settings-merge.py so the hook-destinations gate can assert parity.
#                              # A target's `adopter-owned` copy is NOT twinned: settings-merge.py is
#                              # its one reader, and this script calls it (`--resolve-hook`)
#
# WHERE A KIT FILE IS: every arm asks the install receipt (`.governance/install.json`, written by
# govkit) FIRST, through `resolve_receipt_path`, and only then probes gov's own `<prefix>/<kit>/` layout. A
# tree with no receipt — gov's own — resolves exactly as the probes always did.
#
# SEVERITY IS A VOCABULARY, and only `UNWIRED` gates. `ok` / `skip` / `fixed` / `note` do not. `note`
# is for a condition that is TRUE and worth printing but is not dormant wiring — the eol arm, whose
# subject is a working copy while the committed bytes are already correct, and the ssh arm, whose
# subject is an operator's own core.sshCommand that carries no keepalive. Reusing
# `UNWIRED` there would make the one word that means "this gates" stop meaning it, and a consumer
# that treats a non-zero exit as a refusal — `.unattended.conf` declares this script as its
# `WIRING_CHECK` — cannot tell the two apart from the status alone.
#
# Wiring the git hooks opts into running this repo's committed hooks (a git trust boundary). Auto-fix
# sets core.hooksPath ONLY when unset and NEVER overwrites an already-set value (e.g. a deliberate
# out-of-tree copy per WIRE-INTO-PROJECT.md §5). Agent-cap wiring is never auto-applied — it would mean
# rewriting settings.json, the file the SessionStart hook lives in. Each auto-fix that sets a value
# appends one `hookspath-set`, `merge-driver-set`, `sshcommand-set` or `hookmode-set` line to the
# health log under the git common dir, which the orientation card counts; the format is the
# `health_log_sh` block's header below.
#
# The hook-mode arm grades the INDEX mode of every tracked file in the hooks directory whose name is
# a githooks(5) hook: 100644 there is UNWIRED in this checkout's own directory and a `note` in
# another checkout's; `--fix` stages 100755 (one health event per hook) and `--session` only
# reports. WHAT IT DOES NOT CHECK: the filesystem exec bit, a directory no checkout tracks (a skip),
# a symlinked hook, or a hook name git adds after the pinned list.
#
# The ssh arm sets core.sshCommand to push-main.sh's keepalive, derived from that file, only when no
# scope sets it and a remote pushes over ssh. It stands back, with a `note` and no write, when a
# non-empty GIT_SSH or GIT_SSH_VARIANT is exported or ssh.variant is set at any scope: those are the
# operator's choice of SSH program and its dialect, and core.sshCommand outranks GIT_SSH, so setting
# it would replace that program (TOOL-aLevelledCopy-7). WHAT IT DOES NOT CHECK: a GIT_SSH_COMMAND in
# someone's environment, which outranks core.sshCommand; a core.sshCommand already present beside a
# GIT_SSH, which the `ok` and `note` cases grade as they find it because the arm cannot tell who
# wrote it; HTTPS remotes, which hold no ssh socket; and whether the remote's own idle timeout is
# shorter than the silence the keepalive tolerates.
KIT_CHECK_WIRING_VERSION=1.48   # gov:kit check-wiring@1.48 — the deployer's read
set -u
# ---- S6: this file's own install prefix, DERIVED ------------------------------------------------
# TOOL-dRetiredFork-8. Six `tools/<kit>/` literals were spelled here, and `govkit apply` ships these
# bytes VERBATIM — so each one arrives unchanged in a target installed at another prefix and resolves
# to nothing there. That is the fork class this build exists to stop manufacturing. The walk is the
# unattended adopter's, copied rather than invented: a `.git` boundary walk from THIS file, because a
# junctioned worktree makes a `${DIR#$ROOT/}` strip a no-op and `git rev-parse --show-prefix` answers
# with a junction's TARGET.
_HERE="$(cd "$(dirname "$0")" && pwd)"
_KIT_ROOT=""; KIT_REL=""; _p="$_HERE"
while : ; do
  if [ -e "$_p/.git" ]; then _KIT_ROOT="$_p"; break; fi
  _parent="$(dirname "$_p")"
  [ "$_parent" = "$_p" ] && break
  KIT_REL="$(basename "$_p")${KIT_REL:+/$KIT_REL}"
  _p="$_parent"
done
# KIT_REL is this file's own directory relative to the repo root — `tools` here, whatever an adopter
# installs it under there. Empty is legal AND reachable: TOOL-cMendedVintage-3 moved the `.git` test
# ABOVE the append, so a ROOT install breaks on iteration one with no segment. It used to append
# first and test the PARENT, so `$_p` was never tested as the root: a root install walked PAST the
# repository to the filesystem root and handed every rung a prefix of directories ABOVE the tree —
# measured as `c/Temp/kw3/repo`, and the agent limit arm skipped `not adopted` over a hook that was
# there. OUTSIDE a repo the walk still ends at the filesystem root with that same path in KIT_REL;
# that is not fixed here because `--check` exits at `skip — not a git repo` before any rung reads it.
KIT_REL=${KIT_REL:-}

# ---- S1: the settings file is RESOLVED, never spelled --------------------------------------------
# gov hardcoded the settings path at ten sites. adopter ic's live settings file sits OUTSIDE the
# worktree on every one of its nodes BY DESIGN, so that spelling resolves to nothing there and every
# arm below passed BY FINDING NO FILE — the worktree false-green recorded at ARCH-dBriskLanyard-1 S10.
#
# THE INVERSION FROM THE ADOPTER'S VERSION IS THE UNIT. Theirs returns an empty string when nothing
# resolves; this one REFUSES. An empty string is precisely what let every downstream arm pass by
# absence, so a path that resolves to nothing must be a refusal and not a non-match — the rule
# TOOL-aBoundedCeiling-7 records for `.githooks/pre-push`.
#
# THE DECOY HAZARD, carried from the source that records it: a printed remedy can CREATE a settings
# file at the worktree root, and a naive walk-up then finds the DECOY first and reports ok forever
# over a machine-global hook nothing wired. Reproduced live at that adopter. So the walk stops at the
# repo root rather than continuing to the filesystem root, and the override is checked FIRST: a
# deliberate out-of-tree layout is declared, never discovered by walking past the boundary.
GOV_SETTINGS_JSON=${GOV_SETTINGS_JSON:-}
_SETTINGS_CACHE=""
# Reset at file scope like the cache above (TOOL-aBriskPreflight-12 S5): an inherited `_SJ_RC` would
# otherwise stand in for the settings read, and the arms would grade a view nobody built here.
_SJ_RC=""; _SJ_VIEW=""
settings_json() {
  [ -n "$_SETTINGS_CACHE" ] && { printf '%s\n' "$_SETTINGS_CACHE"; return 0; }
  local cand="" _pref="$ROOT/.claude/settings.json"
  if [ -n "$GOV_SETTINGS_JSON" ]; then
    # DECLARED wins, and a declared path that is not there is a refusal rather than a fallthrough:
    # silently ignoring it would resolve a DIFFERENT file than the operator named, and every arm
    # would then be confidently wrong about the wrong file.
    if [ ! -f "$GOV_SETTINGS_JSON" ]; then
      echo "check-wiring: REFUSED — GOV_SETTINGS_JSON names $GOV_SETTINGS_JSON, which is not a file." >&2
      return 2
    fi
    cand="$GOV_SETTINGS_JSON"
  else
    # The PREFERENCE RUNG, bound once above so this file spells the path exactly ONCE — which is
    # what AC5 greps for, because byte-identity cannot catch a caller left on the literal here.
    [ -f "$_pref" ] && cand="$_pref"
  fi
  if [ -z "$cand" ]; then
    echo "check-wiring: REFUSED — no settings file resolved. Looked for GOV_SETTINGS_JSON, then" >&2
    echo "  $_pref (the preference rung). A path that resolves to nothing is" >&2
    echo "  a REFUSAL, not a non-match: every wiring arm below would otherwise pass by finding" >&2
    echo "  no file, which is the worktree false-green this resolver exists to remove." >&2
    return 2
  fi
  _SETTINGS_CACHE="$cand"
  printf '%s\n' "$cand"
}
# Spelled here only (TOOL-dWellOiledMachine-993 S1): settings-merge.py's selftest lifts this function and holds
# it to its own resolve_pack_table, which writes the file this prints.
resolve_pack_table() { # the pack table: the target root's, whatever the settings path (TOOL-dWellOiledMachine-94 S17); left in `_pack_table` too
  _pack_table="$ROOT/.claude/hook-packs.json"; printf '%s\n' "$_pack_table"
}

# ---- S2: is the resolved file inside the repo? REPORT, never RED (ratified F1) --------------------
# A per-machine layout that keeps settings outside the worktree is deliberate at at least one
# adopter, so this reports. A project that wants it RED promotes it through TOOL-dRetiredFork-16's
# extension point rather than by changing this kit for everyone.
render_settings_path() { # the resolved path as a reader wants it: relative in-tree, absolute out
  local p=${_SETTINGS_CACHE:-}
  [ -n "$p" ] || p=$(settings_json 2>/dev/null) || { printf '%s\n' "(unresolved)"; return 0; }
  case "$p" in
    "$ROOT"/*) printf '%s\n' "${p#"$ROOT"/}" ;;
    *)         printf '%s\n' "$p" ;;
  esac
}

check_settings_scope() {
  local sj; sj=$1
  case "$sj" in
    "$ROOT"/*) echo "ok       settings  — resolved $sj (inside the repo root)" ;;
    *)          echo "note     settings  — resolved $sj, which is OUTSIDE the repo root $ROOT. That is a"
                echo "note     settings    legitimate per-machine layout and is reported, not failed. It is also the"
                echo "note     settings    shape in which a hardcoded path silently graded nothing." ;;
  esac
}


# ---- the fragment reader, ONE for every arm ------------------------------------------------------
# TOOL-dWellOiledMachine-10 S1: settings-merge.py's `load_fragment` is the one parser that grades a pack,
# and this reads its `--resolve-pack` view, one `key=value` per line, once per fragment per run; its four
# keys are kept per path, so the subshell `$(resolve_fragment_hook …)` answers from the arm's read. It
# was a bash regex over the file's lines, a second parser that admitted a fragment the merger refuses.
# A fragment the merger refuses, or a run with no merger or no python, yields four empties, which every
# arm reports as a fragment declaring nothing, naming that settings-merge.py refuses it too.
_FRAG_PATHS=(); _FRAG_MARKERS=(); _FRAG_MATCHERS=(); _FRAG_EVENTS=(); _FRAG_HOOKS=()
read_fragment_keys() { # fragment path -> FRAG_MARKER FRAG_MATCHER FRAG_EVENT FRAG_HOOK_PATH, the file read once per run
  local _i=0 _l _out=""
  while [ "$_i" -lt "${#_FRAG_PATHS[@]}" ]; do
    if [ "${_FRAG_PATHS[$_i]}" = "$1" ]; then
      FRAG_MARKER=${_FRAG_MARKERS[$_i]}; FRAG_MATCHER=${_FRAG_MATCHERS[$_i]}
      FRAG_EVENT=${_FRAG_EVENTS[$_i]};   FRAG_HOOK_PATH=${_FRAG_HOOKS[$_i]}
      return 0
    fi
    _i=$((_i+1))
  done
  FRAG_MARKER=""; FRAG_MATCHER=""; FRAG_EVENT=""; FRAG_HOOK_PATH=""
  [ -f "$1" ] || return 0
  [ -n "${PY_OK:-}" ] && [ -f "${SMERGE:-}" ] && _out=$("$PY" "$SMERGE" --resolve-pack "$1" 2>/dev/null)
  while IFS= read -r _l; do
    _l=${_l%$'\r'}
    case "$_l" in
      marker=*)    FRAG_MARKER=${_l#marker=} ;;
      matcher=*)   FRAG_MATCHER=${_l#matcher=} ;;
      event=*)     FRAG_EVENT=${_l#event=} ;;
      hook_path=*) FRAG_HOOK_PATH=${_l#hook_path=} ;;
    esac
  done <<< "$_out"
  _FRAG_PATHS[$_i]=$1; _FRAG_MARKERS[$_i]=$FRAG_MARKER; _FRAG_MATCHERS[$_i]=$FRAG_MATCHER
  _FRAG_EVENTS[$_i]=$FRAG_EVENT; _FRAG_HOOKS[$_i]=$FRAG_HOOK_PATH
}
# `{kit}` and `{here}` ARE EXPANDED HERE, at the one place the value is read. A fragment ships
# verbatim, so it names its kit symbolically rather than spelling a prefix that is only correct in
# gov; leaving a token unexpanded makes an arm test for a file literally called `{kit}/...` and
# report a missing hook that is present. TOOL-dRetiredFork-14.
# Both resolve against THE FRAGMENT WE FOUND, never against this script's own KIT_REL. Those differ
# whenever the checker is run against a tree other than its own -- which is exactly what its
# self-test does -- and gov's prefix applied to a foreign layout names a file nobody has. `{kit}` is
# two dirnames up (a fragment sits at <kit>/<dir>/x.fragment.json), empty for a kit installed at
# the repo root; `{here}` is the fragment's OWN directory, which is what a `kind = "flat"` kit needs
# because its engine ships to `{prefix}/` and `{kit}` would name the prefix's PARENT there.
# TOOL-aReplayedCard-2: this used to be two inline copies, one per arm, and a third reader in the
# hook-destinations gate; it is one function now, printable through `--resolve-fragment`, so that
# gate reads the value the arms decide on rather than deriving a fourth beside them.
resolve_fragment_hook() { # fragment path -> its hook_path, tokens expanded; rc 1 + a reason on stderr when it declares none
  local frag="$1" hp here kitpfx
  # ONE spelling, repo-relative, whichever way the caller spelled the root: git's (`C:/…`) or the
  # shell's own after the cd (`/c/…` under MSYS). Both readers must print the same bytes.
  case "$frag" in
    "${ROOT:-/nonexistent}"/*) frag=${frag#"$ROOT"/} ;;
    "$PWD"/*)                  frag=${frag#"$PWD"/} ;;
  esac
  [ -f "$frag" ] || { echo "check-wiring: $frag is not a file" >&2; return 1; }
  read_fragment_keys "$frag"; hp=$FRAG_HOOK_PATH
  [ -n "$hp" ] || { echo "check-wiring: $frag declares no hook_path" >&2; return 1; }
  here=$(dirname "$frag"); [ "$here" = . ] && here=""
  kitpfx=$(dirname "${here:-.}"); [ "$kitpfx" = . ] && kitpfx=""
  hp=$(printf '%s\n' "$hp" | sed -e "s|{kit}/|${kitpfx:+$kitpfx/}|g" -e "s|{here}/|${here:+$here/}|g")
  resolve_owned_hook "$hp"
}
# A HOOK THE TARGET KEEPS ELSEWHERE — TOOL-aRepatriatedFork-36. The fragment names gov's copy beside
# the kit; a target that runs its own copy at another path declares it `[[own]]`, and `adopt` records
# that as an `adopter-owned` receipt row carrying the SAME `source` as gov's engine row at the
# resolved path.
#
# ONE READER, AND IT IS NOT THIS FILE (the round-1 closing-diff fold). This used to be an awk parser
# beside settings-merge.py's `json.loads`, and the two split on every receipt that was not
# pretty-printed ASCII: a `\u` escape, a backslash, an embedded quote, compact JSON. The writer wired
# one path while this graded another, and the parity gate never saw it because gov keeps no receipt.
# So the question goes to settings-merge.py `--resolve-hook`, which also GRADES the owned path the
# way govkit grades an `[[own]]` path and refuses one it cannot trust; a refusal here is rc 1 with
# its reason on stderr, which the arms report as UNWIRED.
#
# THE PRE-FILTER IS EXACT, not a second reader: a JSON string can decode to `adopter-owned` only by
# spelling those letters or by carrying a `\u` escape, so a receipt holding neither has no owned row
# and needs no python. That keeps gov's own tree, and every adopter that owns no hook, as fast as it
# was on a host with no python at session start.
resolve_owned_hook() { # resolved hook path -> the adopter-owned path implementing its source, else itself
  if [ ! -f .governance/install.json ] || ! grep -q -e 'adopter-owned' -e '\\u' .governance/install.json; then
    printf '%s\n' "$1"; return 0
  fi
  if [ ! -f "$SMERGE" ]; then
    echo "check-wiring: the receipt may carry an adopter-owned row, and settings-merge.py, its one reader, is not installed at $SMERGE" >&2
    return 1
  fi
  local got why
  got=$("$PY" "$SMERGE" --resolve-hook "$1" 2>/dev/null) && { printf '%s\n' "$got"; return 0; }
  # Re-asked for the REASON only on the refusal path: stderr also carries import-time notes on a
  # clean run, so it cannot share the capture that yields the path.
  why=$("$PY" "$SMERGE" --resolve-hook "$1" 2>&1 >/dev/null | tail -1)
  echo "check-wiring: ${why:-settings-merge.py did not run under '$PY'} — the owned-hook join for $1 refused" >&2
  return 1
}

MODE=check; FRAG_ARG=""
case "${1:-}" in
  ""|--check) MODE=check ;;
  --fix)      MODE=fix ;;
  --session)  MODE=session ;;
  --resolve-fragment) MODE=resolve; FRAG_ARG=${2:-}
    [ -n "$FRAG_ARG" ] || { echo "usage: $(basename "$0") --resolve-fragment <fragment.json>" >&2; exit 2; } ;;
  *) echo "usage: $(basename "$0") [--check|--fix|--session|--resolve-fragment <fragment.json>]" >&2; exit 2 ;;
esac

# Not a git repo → nothing to wire; never an error (and never break session start).
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "skip     — not a git repo"; exit 0; }
cd "$ROOT" || { [ "$MODE" = session ] && exit 0; exit 0; }

DO_FIX=0; case "$MODE" in fix|session) DO_FIX=1 ;; esac
unwired=0

# Absolute path of an existing directory ("" if it does not resolve).
abspath() { ( cd "$1" 2>/dev/null && pwd ); }

# >>> health_log_sh — canonical copy: health-log.sh in gov's lib dir (byte-identical; gated)
# I3, THE HEALTH LOG (TOOL-aGraftedHelix-8), folded into the journal grammar (TOOL-dWellOiledMachine-34
# S8): `<git-common-dir>/runlog/health.log`, the journal's `health` producer, one LF-terminated UTF-8
# grammar-v1 line per automatic self-heal, TAB-separated: `v=1 t=<epoch> p=health ev=once
# class=<event> source=<source> <key> detail=<detail>`. Source and event are each `^[a-z][a-z0-9-]*$`;
# the key is `act=$GOV_ACT`, else `session=$CLAUDE_CODE_SESSION_ID`, else `session=none`; the detail's
# TAB, CR and LF are each folded to one space, it is cut to 240 characters, and a backslash in it or
# the key is doubled, the grammar's one escape a folded value can need. The appender makes `runlog/`
# (one level, never its parents), and at HEALTH_LOG_CAP_LINES lines it first keeps the newest half,
# through a temp file and a rename, then appends. `derive_health_log <common-dir>` prints the path and
# spawns nothing; `resolve_health_log <repo-dir>` asks git once and prints it, or fails printing
# nothing; `add_health_event <log> <source> <event> <detail>` is the only writer. A refused token, an
# empty path or a failed write prints ONE `health: NOTE -` line on stderr and returns 0: it never
# fails its caller. WHAT IT DOES NOT DO: serialize concurrent writers (a trim racing an append can
# lose that line; ponytail: one rename, a lock file if a lost line is ever observed); validate what a
# detail means; or tell a repository with no writer installed from one where nothing healed.
HEALTH_LOG_CAP_LINES=500
derive_health_log() { printf '%s/runlog/health.log\n' "$1"; }
resolve_health_log() {
  local _hl_c
  _hl_c=$(git -C "$1" rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || return 1
  _hl_c=${_hl_c%$'\r'}
  [ -n "$_hl_c" ] || return 1
  derive_health_log "$_hl_c"
}
add_health_event() {
  local _hl_log=${1:-} _hl_src=${2:-} _hl_ev=${3:-} _hl_d=${4:-} _hl_why="" _hl_n=0 _hl_t _hl_k _hl_u="" _hl_b='\'
  local _hl_a=abcdefghijklmnopqrstuvwxyz
  case "$_hl_src" in ''|[!$_hl_a]*|*[!$_hl_a'0123456789-']*) _hl_why="source '$_hl_src' is not a lowercase token" ;; esac
  case "$_hl_ev" in ''|[!$_hl_a]*|*[!$_hl_a'0123456789-']*) _hl_why="event '$_hl_ev' is not a lowercase token" ;; esac
  [ -n "$_hl_log" ] || _hl_why="no log path resolved"
  if [ -z "$_hl_why" ]; then
    _hl_d=${_hl_d//$'\t'/ }; _hl_d=${_hl_d//$'\r'/ }; _hl_d=${_hl_d//$'\n'/ }; _hl_d=${_hl_d:0:240}
    _hl_d=${_hl_d//"$_hl_b"/"$_hl_b$_hl_b"}
    if [ -n "${GOV_ACT:-}" ]; then _hl_k="act=$GOV_ACT"; else _hl_k="session=${CLAUDE_CODE_SESSION_ID:-none}"; fi
    _hl_k=${_hl_k//$'\t'/ }; _hl_k=${_hl_k//$'\r'/ }; _hl_k=${_hl_k//$'\n'/ }; _hl_k=${_hl_k//"$_hl_b"/"$_hl_b$_hl_b"}
    _hl_t=$(date -u +%s 2>/dev/null) || _hl_t=""
    case "$_hl_t" in ''|*[!0-9]*) _hl_why="date printed no epoch" ;; esac
    case "$_hl_log" in */*) [ -d "${_hl_log%/*}" ] || mkdir "${_hl_log%/*}" 2>/dev/null || : ;; esac
  fi
  if [ -z "$_hl_why" ] && [ -f "$_hl_log" ]; then
    _hl_n=$(wc -l < "$_hl_log" 2>/dev/null) || _hl_n=0
    _hl_n=${_hl_n//[!0-9]/}
    if [ "${_hl_n:-0}" -ge "$HEALTH_LOG_CAP_LINES" ]; then
      { _hl_u=$(mktemp -u "$_hl_log.XXXXXXXX") && tail -n $((HEALTH_LOG_CAP_LINES / 2)) "$_hl_log" > "$_hl_u" && mv -f "$_hl_u" "$_hl_log"; } 2>/dev/null \
        || { rm -f "$_hl_u" 2>/dev/null; _hl_why="the trim to the newest $((HEALTH_LOG_CAP_LINES / 2)) lines failed"; }
    fi
  fi
  if [ -z "$_hl_why" ]; then
    { printf 'v=1\tt=%s\tp=health\tev=once\tclass=%s\tsource=%s\t%s\tdetail=%s\n' "$_hl_t" "$_hl_ev" "$_hl_src" "$_hl_k" "$_hl_d" >> "$_hl_log"; } 2>/dev/null && return 0
    _hl_why="the append failed"
  fi
  printf 'health: NOTE - %s: %s; nothing written\n' "${_hl_log:-(no path)}" "$_hl_why" >&2
  return 0
}
# <<< health_log_sh

# First of the candidates that is a file ("" if none).
# STILL TWO RUNGS, and TOOL-dRetiredFork-8 measured why the obvious collapse is wrong. `KIT_REL` is
# derived from where THIS SCRIPT lives, not from the tree it grades, and those differ exactly when it
# matters: the self-test runs the real checker against root-install fixtures, and five recall arms
# plus the two-layout arm went RED the moment the bare rung was dropped. What the derivation buys is
# that the PREFIXED rung is no longer a literal `tools/` that ships verbatim and resolves to nothing
# at another prefix; the root-install rung stays, waived as it always was.
# The first candidate that is a file, printed and left in `_first_of`, cleared first, so a caller
# reads it without forking a subshell (TOOL-aSparedSpawn-8). `c` is LOCAL: run in a substitution
# the loop variable never reached the caller, and run in this shell it must not either.
first_of() { local c; _first_of=""; for c in "$@"; do [ -f "$c" ] && { _first_of=$c; echo "$c"; return; }; done; }

# THE RECEIPT RUNG, FIRST in every list that finds a kit file (TOOL-aRepatriatedFork-19 S1). Every
# probe above is a guess about gov's own `<prefix>/<kit>/` layout, and an adopter that homed a kit at
# `scripts/recall/` or put the merge driver flat under `scripts/` defeated all of them: the arm printed
# `skip … not adopted` over a kit that was installed and wired. `govkit` already recorded where each
# file landed, so the checker asks that record before guessing.
#
# The arguments are the Python `resolve_kit_dir`'s own pair, the kit's HOME and a file in it (a
# tool-root file passes an empty home), joined and matched as a whole-segment SUFFIX of the row's
# `source`: the whole source would spell gov's tool root, which ships verbatim and means nothing here,
# and the last two segments are the exact `<home>/<file>` half of that reader's join, which the
# self-test holds this one equal to. This reader joins that exact row only, while the Python reader
# also joins a `rendered` row, whose `source` is its template, on the home and the `path`'s file name
# (TOOL-dRenderedAnchor-1); no caller of this reader passes a rendered anchor, so it stays exact.
# ONE awk pass, no python: this runs as a SessionStart hook on a host that may have none. The writer
# is `json.dumps(indent=2)`, so a row is `{` alone on a line, its keys one per line, `}` alone; the
# pair is collected per object, so key order does not matter. A row whose path is absolute or climbs
# with `..` is skipped, as the Python reader skips one that escapes the tree. Absent receipt, or no
# row: prints nothing, and every rung after it resolves exactly as it did before this one existed.
resolve_receipt_path() { # <kit-home> <file> -> the repo-relative path the receipt row records ("" if none)
  [ -f .governance/install.json ] || return 0
  awk -v want="${1:+$1/}$2" '
    function val(l) { sub(/^[^:]*:[[:space:]]*"/, "", l); sub(/".*$/, "", l); return l }
    /^[[:space:]]*\{[[:space:]]*$/          { p = ""; s = ""; next }
    /^[[:space:]]*"path"[[:space:]]*:/      { p = val($0); next }
    /^[[:space:]]*"source"[[:space:]]*:/    { s = val($0); next }
    /^[[:space:]]*\}[[:space:]]*,?[[:space:]]*$/ {
      if (p != "" && (s == want || (length(s) > length(want) && substr(s, length(s) - length(want)) == "/" want)) \
          && p !~ /^\// && p !~ /^[A-Za-z]:/ && p !~ /(^|\/)\.\.(\/|$)/) { print p; exit }
      p = ""; s = ""
    }' .governance/install.json 2>/dev/null
}
# S2: the skip a receipt CONTRADICTS says so. A row naming a file that is not there is the receipt
# leg's red, not wiring's, so the arm still skips — but "not adopted" would be false, and it names
# the row and the missing path instead. Prints nothing when the receipt has no row or the file exists.
derive_receipt_miss() { # <kit-home> <file> -> a skip reason, or ""
  local p; p=$(resolve_receipt_path "$1" "$2")
  [ -n "$p" ] && [ ! -f "$p" ] && printf '%s' "the .governance/install.json row for ${1:+$1/}$2 names $p, which is absent (the receipt leg owns a missing installed file)"
}

# THE wired signal, for every arm: the hook's marker substring present in the RESOLVED settings file —
# INSIDE A GROUP WHOSE MATCHER IS THE ONE THE FRAGMENT DECLARES. settings-merge.py documents that
# same substring as the deployer's is-it-wired test (its module docstring), so the marker half is the
# one predicate stated once — not a second spelling of it. Reading it here also removes the
# "settings-merge.py absent, cannot verify" skip, which was a false all-clear in every adopter (the
# tool is copied in per WIRE §3c step 4 / §5, so an arm that REQUIRED it to answer reported
# `skip … exit 0` on the state the runbook calls the one bad state).
#
# THE MATCHER HALF IS NEW, AND IT IS THE WHOLE POINT. A file-wide grep for a hook's file name answers
# "is the hook mentioned"; the question is "does it fire on the events it must". A group still
# matching only `Workflow` — the state where a direct `Agent` spawn meets no rule at all — contains
# the string and reported `ok`, so the arm could not tell a correctly-widened wiring from a stale one
# and never could have. Same class as the merge arm's "declared vs wired" gap.
#
# Read WITHOUT a JSON parser on purpose: this runs as a SessionStart hook and must answer on a host
# with no python. Flattened, each `{"matcher": …}` group starts a chunk and its own hooks array ends
# at the first `]`, so the marker and the matcher that governs it are one contiguous span.
# EVERY matcher whose group carries the marker, one per line — not just the first. A settings.json
# may legitimately hold several groups, and `settings-merge.py` ADDS the widened group rather than
# migrating a stale one, so "the first group mentioning the hook" is the wrong question to ask.
matchers_of() { # marker [hook-basename] [event] -> the matcher of each group carrying BOTH (empty if absent); no argument: build the view only
  # THE VIEW IS BUILT ONCE PER SHELL (TOOL-aBriskPreflight-2 S2). It was an eight-process pipeline
  # over the whole settings file on every call. Its first two stages — the flatten and the event-key
  # split — run once, on the first call, and their output is kept with the resolver's status; every
  # call then applies the five later tests with builtins only. The parent makes one no-argument call
  # before any arm (S3), so every pipeline and substitution inherits the view. It is built HERE and
  # not in a loader beside it, because settings-merge.py's selftest lifts this function alone.
  # No mode writes the settings file, so a view built once describes the file every arm reads.
  if [ -z "${_SJ_RC:-}" ]; then
    local _sj _pt
    if _sj=$(settings_json 2>/dev/null); then
      # THE PACK TABLE IS PART OF THE VIEW (TOOL-dWellOiledMachine-10 S3): settings-merge renders each
      # fragment as a row of the table at the target root (`resolve_pack_table`, whatever settings file
      # resolved), behind one dispatcher entry per event, so a pack's marker, matcher and command live in
      # the table. A row opens with its `name`, dropped here so it reads as `{"matcher":…` exactly as a
      # settings group does.
      _pt=$(resolve_pack_table)
      _SJ_VIEW=$( { tr -d ' \t\r\n' < "$_sj"; [ ! -f "$_pt" ] || tr -d ' \t\r\n' < "$_pt"; } \
        | sed -e 's/{"name":"[^"]*",/{/g' -e 's/"\([A-Z][A-Za-z]*\)":\[/\n@\1@/g'); _SJ_RC=0
    else
      _SJ_VIEW=""; _SJ_RC=2
    fi
  fi
  # A REFUSAL PROPAGATES. The retired form tested the settings path with `|| return 0`, so a
  # missing file was indistinguishable from a present file with no matching group — which is the
  # whole defect. Returning 2 keeps them apart even though `wired` treats both as not-wired. It is
  # recorded once, in the view's status, and returned on every call without asking again.
  [ "$_SJ_RC" = 0 ] || return 2
  [ "$#" -gt 0 ] || return 0
  # THE THIRD KEY IS THE EVENT (TOOL-aRoutedQuill-5 S8). Without it every event's groups flatten into
  # one list, so the PreToolUse matcher wired under SubagentStart read as wired. Each event key — the
  # capitalised name heading an array — starts its own chunk, and only that event's chunk is kept.
  # Absent, every chunk carrying an `@` is read, exactly as before.
  # THE MARKER IS AN OPERAND, NEVER AN OPTION. The card markers are `--write` and `--replay`,
  # dash-leading by design, and the `grep -F "$1"` this replaced read one as an option until it took
  # `-e` (TOOL-aReplayedCard-2). Every test below is a QUOTED substring match, which is `grep -F`:
  # a glob character or a backslash in a marker or a filter matches as itself.
  # THE SECOND KEY, `$2`, is the hook's BASENAME, which the stripped view keeps intact: a bare-flag
  # marker (`--write`) alone took an adopter's own `--write-log` hook for the card writer, in this
  # reader and in the merger's (the aReplayedCard closing review, F5). Absent, it defaults to the
  # marker itself, so a one-key caller filters twice on one key and reads exactly as before.
  local _nl=$'\n' _m='{"matcher":' _rest="${_SJ_VIEW:-}" _c _p _v
  while [ -n "$_rest" ]; do
    _c=${_rest%%"$_nl"*}
    case "$_rest" in *"$_nl"*) _rest=${_rest#*"$_nl"} ;; *) _rest="" ;; esac
    case "$_c" in *"@${3:+$3@}"*) ;; *) continue ;; esac
    # Each piece runs from one `{"matcher":` to the next and is cut at its first `]`; the piece
    # before the first one can never open with it, so it never yields a matcher and is skipped.
    while :; do
      case "$_c" in *"$_m"*) ;; *) break ;; esac
      _c=${_c#*"$_m"}
      _p=$_m${_c%%"$_m"*}
      _p=${_p%%"]"*}
      case "$_p" in *"${1:-}"*) ;; *) continue ;; esac
      case "$_p" in *"${2:-${1:-}}"*) ;; *) continue ;; esac
      _v=${_p#"$_m"}
      case "$_v" in \"*\"*) _v=${_v#\"}; printf '%s\n' "${_v%%\"*}" ;; esac
    done
  done
}
# THE THIRD KEY IS THE HOOK'S RESOLVED PATH, as the command names it (the round-1 fold, I1). The
# basename could not tell two copies of one hook apart: with gov's copy landed beside the kit and
# settings.json still running an out-of-kit copy, the recall arm printed `ok` for the copy that runs
# nothing — and kept printing it after the running copy was deleted. The key is the path behind
# `${CLAUDE_PROJECT_DIR}/` up to the closing escaped quote, the one spelling settings-merge.py
# renders, so a path that is a suffix of another cannot match it. Absent, the marker alone joins.
wired() { # marker · the matcher the fragment declares · [the hook's resolved path] · [event]
  [ -n "$2" ] && matchers_of "$1" "${3:+{CLAUDE_PROJECT_DIR\}/$3\\\"}" "${4:-}" | grep -qxF "$2"
}

# THE LAUNCHER, resolved by RUNNING each candidate — the block below is the canonical resolver,
# inline because the shared copy ships to no adopter. It named a remedy string only, until the
# round-1 fold made settings-merge.py the one reader of an adopter-owned hook: `resolve_owned_hook`
# above RUNS it now, so a name that cannot execute refuses every owned hook, never a stale hint.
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
# read in Python and never parsed in bash. `resolve_kit_dir <python> <here> <home> <anchor> [<home>
# <anchor> …]` prints, one line per pair from ONE python start, the kit directory REPO-RELATIVE, or an
# empty line with the resolver's named refusal on stderr (TOOL-aBriskPreflight-2 S5: only the driver
# after the block moved, so this file's argument order is its own and not the other copies').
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
for home, anchor in zip(sys.argv[2::2], sys.argv[3::2]):
    try:
        d = resolve_kit_dir(home, anchor, sys.argv[1])
    except LookupError as e:
        print(e, file=sys.stderr)
        print()
        continue
    r = next((p for p in (d, *d.parents) if (p / ".git").exists()), d.anchor)
    print(d.relative_to(r).as_posix())' "${@:2}"
}
# THE PROBE RUNG, through the sibling-kit resolver (TOOL-aRepatriatedFork-46). It used to be a kit's
# name typed after this checker's own prefix, which is the class the carried-prefix ban counts. The
# resolver probes the same two places, `<this dir>/<home>` and one level up, after its own receipt
# read. It needs python, and this runs as a SessionStart hook on a host that may have none. With no
# launcher the SAME two places are probed in bash (closing review round 1 M6): costing the rung
# printed `not adopted` over a hook that was present, naming a place nothing had looked at. The awk
# receipt rung above it runs either way.
# THE LAUNCHER IS `PY_OK`, set once beside `PY` (TOOL-aBriskPreflight-2 S4): every call here used to
# RUN each candidate again and then start a second interpreter for the resolver. A pair
# `resolve_kit_files` answered is read back from its one start; a pair it does not list takes a start
# of its own, so a stale list costs a start and never a wrong answer.
# The answer is printed and also left in `_kit_file`, cleared first, the idiom `first_of` carries, so a
# caller running it with its output discarded in this shell reads it without a fork (TOOL-dFairHearing-50 S14).
resolve_kit_file() { # <kit-home> <file> -> <repo-relative kit dir>/<file>, or nothing
  local d i=0; _kit_file=""
  if [ -z "${PY_OK:-}" ]; then
    echo "note     resolver  — no usable python, so the probe rung beside this checker ran in bash for $1/$2" >&2
    for d in "${KIT_REL:+$KIT_REL/}$1" "$(dirname -- "${KIT_REL:-.}")/$1"; do
      d=${d#./}
      [ -f "$_KIT_ROOT/$d/$2" ] && { _kit_file=$d/$2; printf '%s\n' "$_kit_file"; return 0; }
    done
    return 0
  fi
  while [ "$i" -lt "${#_KF_KEYS[@]}" ]; do
    if [ "${_KF_KEYS[$i]}" = "$1 $2" ]; then
      [ -n "${_KF_DIRS[$i]}" ] && { _kit_file=${_KF_DIRS[$i]}/$2; printf '%s\n' "$_kit_file"; }
      return 0
    fi
    i=$((i+1))
  done
  d=$(resolve_kit_dir "$PY" "$_KIT_ROOT/$KIT_REL" "$1" "$2" 2>/dev/null) || return 0
  d=${d%$'\r'}
  [ -n "$d" ] && { _kit_file=$d/$2; printf '%s\n' "$_kit_file"; }
  return 0
}
# EVERY `<home> <file>` PAIR AN ARM PASSES `resolve_kit_file`, declared, one line: the self-test
# compares it with the literal pairs this file's call sites spell, so it cannot drift without a red.
KIT_FILE_PAIRS=(runtime witnesses.toml runtime baseline.settings.json runtime harness.py roles spawn-guard.fragment.json hooks scratch-guard.fragment.json workflows spec-audit-optin.fragment.json memory-recall recall-opened.fragment.json memory-tree merge-rows.py lib pyrun.sh memory-tree adopt-memory-tree.sh roles workflows.toml policy policy.py)
_KF_KEYS=(); _KF_DIRS=()
# ONE python start for every declared pair, run once after the print verb's exit. Its answers reach
# the arrays by parameter expansion, one line per pair: no loop fed by a substitution, and no IFS
# split, which would collapse a refused pair's empty line. `$(…)` drops trailing empty lines, so a
# pair past the last line is a refused one. A start that fails leaves the arrays empty, and every
# call then takes its own start, exactly as before this existed.
resolve_kit_files() {
  local out d i=0 nl=$'\n'
  [ -n "${PY_OK:-}" ] || return 0
  out=$(resolve_kit_dir "$PY" "$_KIT_ROOT/$KIT_REL" "${KIT_FILE_PAIRS[@]}" 2>/dev/null) || return 0
  while [ "$i" -lt "${#KIT_FILE_PAIRS[@]}" ]; do
    _KF_KEYS+=("${KIT_FILE_PAIRS[$i]} ${KIT_FILE_PAIRS[$((i+1))]}")
    # A Windows python ends each line CRLF, and `$(…)` drops only the LAST line's: the CR goes here.
    # Stripped in an assignment: inside a double-quoted `${…}` bash 5 leaves `$'\r'` unexpanded.
    d=${out%%"$nl"*}; d=${d%$'\r'}; _KF_DIRS+=("$d")
    case "$out" in *"$nl"*) out=${out#*"$nl"} ;; *) out="" ;; esac
    i=$((i+2))
  done
}
PY_OK=1; PY=$(resolve_python 2>/dev/null) || { PY_OK=""; PY=python3; }   # gov:literal-python — a NAME a remedy prints when no launcher runs; the owned-hook call then refuses by name

# The merger every remedy names, resolved ONCE across both install layouts. Four arms used to
# resolve it each; one spelling is one fewer carried literal per arm that names it.
# DERIVED, and NEVER EMPTY. This file sits directly under the tool root, so its own KIT_REL IS that
# root. The remedies below used to fall back to the merger under a literal `tools/` prefix, which names
# nothing at any install prefix but gov's own — an operator at `scripts/gov/` was handed a command
# that cannot start, and TOOL-cMendedVintage-3 made a root install REACH that line for the first
# time. With the fallback derived, every tail collapses to the bare variable and the literal is
# deleted rather than repathed, which is what removes the class instead of moving it.
# Resolved HERE, above the print verb, since the round-1 fold: `resolve_owned_hook` calls it.
SMERGE_DEFAULT="${KIT_REL:+$KIT_REL/}settings-merge.py"
first_of "$(resolve_receipt_path "" settings-merge.py)" "$SMERGE_DEFAULT" settings-merge.py >/dev/null; SMERGE=$_first_of; SMERGE=${SMERGE:-$SMERGE_DEFAULT}

# The print verb answers and leaves BEFORE the settings resolver and the arms run: it is a reader
# of one fragment, and its output is compared byte-for-byte against settings-merge.py's.
if [ "$MODE" = resolve ]; then
  resolve_fragment_hook "$FRAG_ARG"; exit $?
fi
resolve_kit_files

# TOOL-aWeldedTribunal-7 — WHICH HOOK WILL ACTUALLY RUN. The shared `core.hooksPath` applies unless a worktree's config.worktree sets its own,
# and the value in effect decides which hook files run: an ABSOLUTE value runs the hooks of the
# checkout it names, the relative `.githooks` this script writes runs each worktree's own. Measured at
# `TOOL-dUnstalledConvoy-26`'s landing: the primary tree sat on adopter ic's recall contrib branch, so the
# push ran that branch's `pre-push` — no gate-env sourcing, no predicate 8, and the boundary's own
# coverage check simply absent. Nothing wrong shipped, because a separate full bar had verified the
# pushed tree; the BOUNDARY was not the one that shipped.
#
# WHAT THIS DOES NOT CHECK, stated because a structural check reads as a semantic one to everybody
# who did not write it: it reports a divergence, it does not PREVENT one, and a push made after the
# report still runs the other checkout's hook. Closing that needs a refusal inside the hook itself,
# which is a separate decision about what the push boundary REFUSES.
#
# IT IS A `note`, NOT AN `UNWIRED`, and that is the load-bearing half. `unwired` is exactly what
# this script's final line turns into its exit code, and `.unattended.conf` makes `--check` an unattended
# run's precondition — so an UNWIRED line here would refuse every unattended run whenever a sibling
# checkout moved to a branch that touched `.githooks/`. A primary tree parked on a feature branch is
# a NORMAL state of this layout, and a gate that reds on a structural condition is a gate that gets
# bypassed. The severity carries the whole fork resolution.
#
# WRITTEN OVER A LIST, so a third hook is one row rather than a third copy of the comparison.
GOV_WIRING_HOOKS="commit-msg pre-commit pre-push pre-rebase prepare-commit-msg"
check_hook_blobs() { # $1 = resolved hooks dir, $2 = the configured value as written
  local dir="$1" shown="$2" hook resolved tracked otherbranch
  local -a hookpaths=()
  for hook in $GOV_WIRING_HOOKS; do hookpaths+=(".githooks/$hook"); done
  for hook in $GOV_WIRING_HOOKS; do
    # A hook this tree does not TRACK is a SKIP, never a comparison and never a finding. Check H's
    # entry guard is tracked `.githooks/pre-commit` alone, so an adopter that owns its own pre-commit
    # and ships no pre-push must not acquire a permanent report it has no action to clear.
    if ! check_listed ".githooks/$hook"; then
      echo "skip     hooks     — .githooks/$hook is not tracked here, so there is nothing to compare"
      continue
    fi
    # `ls-tree`, not `rev-parse HEAD:<path>`: a POSIX-emulation shell on Windows can mangle the
    # `<rev>:.dotpath` spelling and report ABSENT for a file that is present. ONE `ls-tree` over
    # every hook, at the first tracked one (TOOL-dQuietDisk-26 S5): it prints a line per hook HEAD
    # holds and none for the rest, so each hook reads its own line.
    if [ -z "$_LT_READ" ]; then _LT=$(git ls-tree HEAD -- "${hookpaths[@]}" 2>/dev/null); _LT_READ=1; fi
    tracked=$(printf '%s\n' "$_LT" | P=".githooks/$hook" awk -F'\t' '$2 == ENVIRON["P"] { split($1, f, " "); print f[3] }')
    resolved=$([ -f "$dir/$hook" ] && git hash-object "$dir/$hook" 2>/dev/null)
    # LIVENESS: an unreadable side is never printed as `ok`. "Could not compare" and "compared and
    # agreed" are different facts, and only one of them is evidence.
    if [ -z "$tracked" ] || [ -z "$resolved" ]; then
      echo "note     hooks     — $hook: UNKNOWN, could not read both sides (tracked='${tracked:-?}' resolved='${resolved:-?}')"
      continue
    fi
    [ "$tracked" = "$resolved" ] && continue
    if [ -n "${_CW_TRUSTED:-}" ] && [ "$dir" = "$_CW_TRUSTED" ]; then
      echo "note     hooks     — $hook DIFFERS from this branch's: the trusted copy of the default branch's runs ($resolved), this tree tracks $tracked"
      continue
    fi
    otherbranch=$(git -C "$(dirname "$dir")" rev-parse --abbrev-ref HEAD 2>/dev/null || true)
    echo "note     hooks     — $hook DIVERGES: the hook that will run is $resolved from $shown"
    echo "note     hooks       (checkout on '${otherbranch:-unknown}'), this tree tracks $tracked."
    echo "note     hooks       the core.hooksPath value in effect names another checkout, which supplies the hook."
  done
}

# --- the hooks' INDEX mode (TOOL-aLevelledCopy-3) ------------------------------------------------
# A hook tracked 100644 is checked out non-executable on every POSIX clone, and git there skips it
# with no more than a hint: the branch guard, the commit-msg check and the pre-push bar all dormant.
# A Windows node runs it anyway, which is how gov shipped its own four hooks 100644 unnoticed.
#
# THE INDEX IS GRADED, never the filesystem bit: `[ -x ]` is true for every file on Windows and on
# WSL's `/mnt/c`, so it cannot red on the host that hid the defect. The index of the checkout that
# SUPPLIES the directory is read, by the same own-versus-another rule as `check_hook_blobs`: another
# checkout's 100644 is a `note`, because gov's linked worktrees name the primary's directory by
# absolute path and an UNWIRED there would refuse every unattended run until the primary moves.
#
# The repair is `--fix` only (F1: a SessionStart hook stages nothing) and uses `--cacheinfo` with the
# oid the index already holds, because `--chmod=+x` re-hashes the working file and would stage an
# unstaged edit along with the mode (F3, measured).
#
# WHAT THIS DOES NOT CHECK: a hook directory no checkout tracks (announced as a skip); a hook git
# adds after githooks(5) as pinned below (PINNED, so it is not graded until the list grows); a
# symlinked hook (mode 120000); and whether the hook's interpreter exists on the POSIX host.
GIT_HOOK_NAMES="applypatch-msg pre-applypatch post-applypatch pre-commit pre-merge-commit
prepare-commit-msg commit-msg post-commit pre-rebase post-checkout post-merge pre-push pre-receive
update proc-receive post-receive post-update reference-transaction push-to-checkout pre-auto-gc
post-rewrite sendemail-validate fsmonitor-watchman p4-changelist p4-prepare-changelist
p4-post-changelist p4-pre-submit post-index-change"
check_hook_modes() { # $1 = resolved hooks dir, $2 = the configured value as written
  local dir="$1" shown="$2" rp top pfx ls mode oid stage rel path got n=0 bad=0
  local names=" ${GIT_HOOK_NAMES//$'\n'/ } "
  rp=$(unset GIT_DIR GIT_WORK_TREE; git -C "$dir" rev-parse --show-toplevel --show-prefix 2>/dev/null) || rp=""
  top=${rp%%$'\n'*}; pfx=""; case "$rp" in *$'\n'*) pfx=${rp#*$'\n'} ;; esac
  top=${top%$'\r'}; pfx=${pfx%$'\r'}
  if [ -z "$top" ]; then
    echo "skip     hooks     — $shown is tracked by no checkout; its modes are the filesystem's and are not graded"
    return
  fi
  # Paths print relative to $dir, so a nested file carries a `/` and is not a hook git would run.
  # THIS checkout's directory reads the run's one listing, its lines under the directory's prefix
  # cut to that prefix as `git -C` prints them (TOOL-dQuietDisk-26 S4); another checkout, or a
  # GIT_DIR or GIT_WORK_TREE that `-C` would honour, makes the call.
  if [ "$top" -ef "$ROOT" ] && [ -z "${GIT_DIR+x}" ] && [ -z "${GIT_WORK_TREE+x}" ] && [ "$_LS_OK" = 1 ]; then
    ls=$(printf '%s\n' "$_LS" | P="$pfx" awk -F'\t' '$0 != "" && (ENVIRON["P"] == "" || index($2, ENVIRON["P"]) == 1) { print $1 "\t" substr($2, length(ENVIRON["P"]) + 1) }')
  elif ! ls=$(git -C "$dir" ls-files -s 2>/dev/null); then
    echo "note     hooks     — hook modes in $shown: UNKNOWN, git ls-files failed in $top"
    return
  fi
  while read -r mode oid stage rel; do
    [ "$stage" = 0 ] || continue
    case "$rel" in */*|'') continue ;; esac
    case "$names" in *" $rel "*) ;; *) continue ;; esac
    [ "$mode" = 120000 ] && continue
    n=$((n+1))
    [ "$mode" = 100644 ] || continue
    bad=$((bad+1)); path="$pfx$rel"
    if ! [ "$top" -ef "$ROOT" ]; then
      echo "note     hooks     — $rel is tracked 100644 in $top, which supplies $shown; that checkout owns the fix"
      continue
    fi
    if [ "$MODE" = fix ]; then
      git update-index --cacheinfo "100755,$oid,$path" 2>/dev/null && chmod +x "$path" 2>/dev/null
      got=$(git ls-files -s -- "$path" 2>/dev/null | awk '{print $1}')
      if [ "$got" = 100755 ]; then
        echo "FIXED    hooks     — $path staged 100755 (blob unchanged); commit it"
        CW_HEALTH_LOG=${CW_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
        add_health_event "$CW_HEALTH_LOG" check-wiring hookmode-set "$path 100644 -> 100755 · mode $MODE"
        continue
      fi
      echo "UNWIRED  hooks     — $path is tracked 100644 and the repair read back '${got:-nothing}'. Fix by hand: git update-index --cacheinfo 100755,$oid,$path"
    else
      echo "UNWIRED  hooks     — $path is tracked 100644; git on a POSIX node will not run it. Fix: bash ${KIT_REL:+$KIT_REL/}$(basename "$0") --fix, then commit the mode change"
    fi
    unwired=$((unwired+1))
  done <<EOF
$ls
EOF
  # LIVENESS: a population of none is a skip, never `ok` over nothing.
  if [ "$n" = 0 ]; then
    echo "skip     hooks     — $top tracks no hook-named file directly in $shown, so no mode was graded"
  elif [ "$bad" = 0 ]; then
    echo "ok       hooks     — every tracked hook in $shown is executable"
  fi
}

# --- Check H: git hooks (core.hooksPath) ---------------------------------------------------------
# THE TRUSTED COPY (TOOL-dWellOiledMachine-10 S13). The hooks that run are copied from the DEFAULT
# branch's tree into `<git-common-dir>/gov/hooks/`, and core.hooksPath names that copy, so a branch's own
# `.githooks/` never runs: a branch could otherwise weaken the very hooks that grade it. `--fix` and
# `--session` refresh the copy from the default branch on every run and move a core.hooksPath that is
# unset or resolves into a checkout; one naming a deliberate directory outside every checkout is
# reported and never overwritten, as before. `--check` reds a value that resolves into a checkout.
# WHAT THIS DOES NOT CHECK: whether the default branch's hooks are themselves sound, and a hook a
# process runs with `--no-verify` or a `-c core.hooksPath=` of its own.
resolve_trusted_hooks() { # -> the trusted copy's directory, <git-common-dir>/gov/hooks, absolute
  local c
  c=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || return 1
  [ -n "$c" ] || return 1
  printf '%s/gov/hooks\n' "${c%$'\r'}"
}
# The remote ladder (TOOL-aNamedLanding-1), carried inline: this checker ships alone.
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
resolve_default_ref() { # -> the default branch's ref the copy is taken from; rc 1 + a reason on stdout
  local remotes n remote="${GOV_REMOTE:-}" branch="${GOV_DEFAULT_BRANCH:-}"
  remotes=$(git remote 2>/dev/null) || remotes=""
  n=$(grep -c . <<<"$remotes" || true)
  [ -n "$remote" ] || [ "$n" != 1 ] || remote=$remotes
  if [ -z "$remote" ] && [ "$n" -gt 1 ]; then
    echo "this clone has $n remotes and GOV_REMOTE names none of them"; return 1
  fi
  # The branch is the ladder's, for the remote chosen here (TOOL-aNamedLanding-1). A name `git remote` does not
  # list is not handed over: the ladder would refuse it, where this function goes on to a local branch.
  if [ -n "$remote" ] && [ -z "$branch" ] && grep -qxF -- "$remote" <<<"$remotes"; then
    GOV_REMOTE=$remote resolve_remote_sh || { printf '%s\n' "$RR_WHY"; return 1; }
    branch=$RR_OBSERVED
  fi
  branch=${branch:-main}
  if [ -n "$remote" ] && git rev-parse -q --verify "refs/remotes/$remote/$branch^{commit}" >/dev/null 2>&1; then
    printf '%s\n' "refs/remotes/$remote/$branch"; return 0
  fi
  if git rev-parse -q --verify "refs/heads/$branch^{commit}" >/dev/null 2>&1; then
    printf '%s\n' "refs/heads/$branch"; return 0
  fi
  echo "no default branch resolves (${remote:+$remote/}$branch); set GOV_DEFAULT_BRANCH"; return 1
}
write_trusted_hooks() { # $1 = the trusted directory -> every hook tracked under .githooks/ at the default ref; rc 1 + a reason
  local ref mode type oid path tmp files=()
  ref=$(resolve_default_ref) || { printf '%s\n' "$ref"; return 1; }
  mkdir -p "$1" 2>/dev/null && tmp=$(mktemp -d "$1.XXXXXX" 2>/dev/null) || { echo "cannot create $1"; return 1; }
  # `ls-tree` and `cat-file` by blob id, never `<rev>:.dotpath`, which a POSIX-emulation shell can mangle.
  while read -r mode type oid path; do
    [ "$type" = blob ] || continue
    path=${path#.githooks/}
    git cat-file blob "$oid" > "$tmp/$path" 2>/dev/null && chmod +x "$tmp/$path" 2>/dev/null ||
      { rm -rf "$tmp"; echo "cannot write $1/$path"; return 1; }
    files+=("$tmp/$path")
  done < <(git ls-tree "$ref" -- .githooks/ 2>/dev/null)
  [ "${#files[@]}" -gt 0 ] || { rm -rf "$tmp"; echo "$ref tracks no file under .githooks/"; return 1; }
  mv -f "${files[@]}" "$1/" 2>/dev/null || { rm -rf "$tmp"; echo "cannot move the new hooks into $1"; return 1; }
  rm -rf "$tmp"
  printf '%s\n' "$ref"
}
check_into_checkout() { # $1 = a directory -> the work tree it sits inside (outside any .git), rc 1 when none
  # git's own answer, so any checkout counts, this clone's worktrees or another clone's, and a path spelled
  # two ways (an MSYS /tmp and its drive form) reads the same: inside a .git directory there is no top.
  local t
  t=$(unset GIT_DIR GIT_WORK_TREE; git -C "$1" rev-parse --show-toplevel 2>/dev/null) || return 1
  t=${t%$'\r'}
  [ -n "$t" ] || return 1
  printf '%s\n' "$t"
}
write_worktree_hooks_path() { # $1 = the trusted directory -> rc 0 + the old value: this linked worktree's config.worktree core.hooksPath moved to it; rc 1 + why not; rc 2 + the failed write
  # TOOL-dWellOiledMachine-69 S1, S2. Only this worktree's own scope, never the shared key and never the copy.
  local on wt wtdir
  on=$(git config --bool extensions.worktreeConfig 2>/dev/null) || on=""
  [ "${on%$'\r'}" = true ] || { echo "extensions.worktreeConfig is not true, so the shared value applies here"; return 1; }
  wt=$(git config --worktree --get core.hooksPath 2>/dev/null) || wt=""
  wt=${wt%$'\r'}
  [ -n "$wt" ] || { echo "this worktree's config.worktree sets no core.hooksPath"; return 1; }
  wtdir=$(abspath "$wt")
  { [ -n "$wtdir" ] && check_into_checkout "$wtdir" >/dev/null; } \
    || { echo "this worktree's config.worktree core.hooksPath '$wt' is not inside a checkout, so it is kept"; return 1; }
  [ -f "$1/pre-commit" ] || { echo "no trusted copy yet at $1; run --fix in the primary tree first"; return 1; }
  git config --worktree core.hooksPath "$1" 2>/dev/null || { echo "git config --worktree core.hooksPath '$1'"; return 2; }
  printf '%s\n' "$wt"
}
check_hooks() {
  if ! { [ -f .githooks/pre-commit ] && check_listed .githooks/pre-commit; }; then
    echo "skip     hooks     — no tracked .githooks/pre-commit"
    return
  fi
  local cur curdir trusted tdir into ref
  trusted=$(resolve_trusted_hooks) || trusted=""
  cur=$(git config core.hooksPath 2>/dev/null || true)
  curdir=""; [ -z "$cur" ] || curdir=$(abspath "$cur")
  into=""; [ -z "$curdir" ] || into=$(check_into_checkout "$curdir") || into=""
  # ONLY THE PRIMARY TREE WRITES THE COPY AND THE SHARED KEY (S13, §4 Rollout), so a linked worktree, its git
  # dir not the common dir, moves neither. But where extensions.worktreeConfig is true a linked worktree's own
  # config.worktree value overrides the shared key, so a linked worktree whose config.worktree names a checkout
  # moves that one value to the copy, once the primary tree has written it (TOOL-dWellOiledMachine-69 S1, S2).
  local gdir cdir why
  gdir=$(git rev-parse --path-format=absolute --git-dir 2>/dev/null) || gdir=""
  cdir=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || cdir=""
  if [ "$DO_FIX" = 1 ] && [ -n "$trusted" ] && [ "${gdir%$'\r'}" != "${cdir%$'\r'}" ]; then
    why=$(write_worktree_hooks_path "$trusted")
    case $? in
      0) echo "FIXED    hooks     — core.hooksPath (config.worktree) -> $trusted (was '$why')"
         CW_HEALTH_LOG=${CW_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
         add_health_event "$CW_HEALTH_LOG" check-wiring hookspath-set "core.hooksPath (config.worktree) -> $trusted · mode $MODE"
         # Re-read the effective value, so the line below grades what git will run.
         cur=$(git config core.hooksPath 2>/dev/null || true)
         curdir=""; [ -z "$cur" ] || curdir=$(abspath "$cur")
         into=""; [ -z "$curdir" ] || into=$(check_into_checkout "$curdir") || into="" ;;
      2) echo "UNWIRED  hooks     — could not set core.hooksPath (config.worktree). Fix: $why"
         unwired=$((unwired+1))
         return ;;
      *) echo "note     hooks     — a linked worktree: the trusted copy and core.hooksPath are written only in the primary tree, so neither moved here, and its config.worktree value did not: $why" ;;
    esac
  elif [ "$DO_FIX" = 1 ] && [ -n "$trusted" ]; then
    # THE REFRESH, every run, so the copy follows the default branch as it moves.
    if ref=$(write_trusted_hooks "$trusted"); then
      tdir=$(abspath "$trusted")
      if [ -z "$cur" ] || [ -n "$into" ]; then
        if git config core.hooksPath "$trusted"; then
          echo "FIXED    hooks     — core.hooksPath -> $trusted, the hooks of $ref${cur:+ (was '$cur', inside the checkout $into)}"
          CW_HEALTH_LOG=${CW_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
          add_health_event "$CW_HEALTH_LOG" check-wiring hookspath-set "core.hooksPath -> $trusted · mode $MODE"
          cur=$trusted; curdir=$tdir; into=""
        else
          echo "UNWIRED  hooks     — could not set core.hooksPath (local). Fix: git config core.hooksPath '$trusted'"
          unwired=$((unwired+1))
          return
        fi
      fi
    else
      echo "note     hooks     — the trusted copy was NOT refreshed: $ref"
    fi
  fi
  tdir=""; [ -z "$trusted" ] || tdir=$(abspath "$trusted")
  if [ -z "$cur" ]; then
    echo "UNWIRED  hooks     — core.hooksPath unset; .githooks gates (incl. branch guard) dormant. Fix: bash ${KIT_REL:+$KIT_REL/}${0##*[/\\]} --fix, which copies the default branch's hooks to ${trusted:-<git-common-dir>/gov/hooks}"
    unwired=$((unwired+1))
    check_hook_modes "$ROOT/.githooks" .githooks
    return
  fi
  if [ -n "$tdir" ] && [ "$curdir" = "$tdir" ] && [ -f "$curdir/pre-commit" ]; then
    echo "ok       hooks     — core.hooksPath -> $cur, the trusted copy of the default branch's hooks"
    _CW_TRUSTED=$curdir check_hook_blobs "$curdir" "$cur"
    check_hook_modes "$ROOT/.githooks" .githooks
    return
  fi
  if [ -n "$into" ]; then
    echo "UNWIRED  hooks     — core.hooksPath='$cur' resolves into the checkout $into, so a branch's own hooks run. Fix: bash ${KIT_REL:+$KIT_REL/}${0##*[/\\]} --fix, which copies the default branch's hooks to ${trusted:-<git-common-dir>/gov/hooks} and points core.hooksPath there"
    unwired=$((unwired+1))
    return
  fi
  if [ -n "$curdir" ] && [ -f "$curdir/pre-commit" ]; then
    echo "ok       hooks     — core.hooksPath -> $cur, a directory outside every checkout"
    check_hook_blobs "$curdir" "$cur"
    check_hook_modes "$curdir" "$cur"
  else
    echo "UNWIRED  hooks     — core.hooksPath='$cur' resolves to no pre-commit; NOT overwriting (deliberate?). Fix: bash ${KIT_REL:+$KIT_REL/}${0##*[/\\]} --fix with core.hooksPath unset"
    unwired=$((unwired+1))
  fi
}

# --- Check K: the packs behind the dispatcher (TOOL-dWellOiledMachine-10 S4, S5, S9, S10) ----------------
# The owner-pack table both ways. Red: a settings hook entry that is neither a dispatcher entry nor
# declared by a `[[foreign-hook]]` row (read through `settings-merge.py --resolve-foreign`), deny by
# default; a row naming no wired entry; a row on PermissionRequest; a dispatcher entry for an event with
# no pack in the table, PermissionRequest excepted, since its decision is the dispatcher's own (S8); a
# table row whose fragment is not installed; an allow rule on a gated tool in tracked settings, a second
# PermissionRequest hook, or a gated tool with no PermissionRequest dispatcher entry (S9); an event that
# cannot fail closed with no `witnesses.toml` row, and a pack on one whose witness names a record no row
# declares (S10). It prints its population, and zero packs is `unarmed`, never `ok`. Each line names the
# policy in force: an entry with no `onFailure` fails open (S5). A refusing row's declared refusal rules
# and the rule lines its script's directory spells, both ways, with their own population, zero refusing
# packs `unarmed` (TOOL-dWellOiledMachine-31 S4).
# WHAT THIS DOES NOT CHECK: user, plugin or frontmatter settings (TOOL-dWellOiledMachine-37's), whether a
# pack's verdict is right, and whether `onFailure` takes effect on the running binary.
check_packs() {
  local sj table wit base frags out rc foreign
  if ! settings_json >/dev/null 2>&1; then
    echo "skip     packs     — no settings file resolved, so no pack can be graded"
    return
  fi
  sj=$_SETTINGS_CACHE; resolve_pack_table >/dev/null; table=$_pack_table
  if [ ! -f "$table" ] && ! grep -q 'runtime/dispatch\.js' "$sj" 2>/dev/null; then
    echo "skip     packs     — no pack table at the target root's ${table#"$ROOT"/} and no dispatcher entry in $(render_settings_path): nothing is wired as a pack here"
    return
  fi
  if [ -z "${PY_OK:-}" ] || [ ! -f "$SMERGE" ]; then
    echo "UNWIRED  packs     — no python or no settings-merge.py, so the pack table was NOT graded; this is not an all-clear"
    unwired=$((unwired+1))
    return
  fi
  if ! foreign=$("$PY" "$SMERGE" --resolve-foreign 2>&1); then
    echo "UNWIRED  packs     — ${foreign##*settings-merge: }"
    unwired=$((unwired+1))
    return
  fi
  resolve_kit_file runtime witnesses.toml >/dev/null; wit=$_kit_file
  resolve_kit_file runtime baseline.settings.json >/dev/null; base=$_kit_file
  # TOOL-dWellOiledMachine-79 S3: the session arm reads whether the running binary honours `onFailure`, the
  # claude-code table's `on-failure` row for its version; `no` or `unmeasured` says so on the hook-failure line.
  local onf=""
  if [ "$MODE" = session ]; then
    resolve_kit_file runtime harness.py >/dev/null
    if [ -n "$_kit_file" ]; then
      local ver=""
      command -v claude >/dev/null 2>&1 && command -v timeout >/dev/null 2>&1 &&
        ver=$(timeout 10 claude --version 2>/dev/null | grep -oE '[0-9]+(\.[0-9]+)+' | head -n 1)
      # TOOL-dWellOiledMachine-90 S25: the one verb, `harness.py capability`, its first ` · ` field; exit 1 is `no`.
      local cap=""
      cap="$("$PY" "$_kit_file" capability claude-code on-failure ${ver:+--version "$ver"} 2>/dev/null)" || cap=no
      cap="${cap%$'\r'}"
      onf="${cap%% · *} ${ver:-unknown}"
    fi
  fi
  # Installed is present in the tree, tracked or not, ignored files excepted: a copy-install lands its
  # fragments before the adopter commits them.
  frags=$(git ls-files -co --exclude-standard -- '*.fragment.json' 2>/dev/null)
  out=$("$PY" - "$sj" "$table" "$foreign" "${wit:-}" "${base:-}" "$frags" "$onf" <<'PYEOF'
import json, os, re, sys, tomllib
sj, table_p, foreign_txt, wit_p, base_p, frag_txt, onf = sys.argv[1:8]
CANNOT = ("SessionStart", "SubagentStart", "SubagentStop", "Stop", "StopFailure", "PreCompact", "PostCompact",
          "SessionEnd", "pre-commit", "commit-msg", "pre-push")
SCRIPT = re.compile(r"\$\{CLAUDE_PROJECT_DIR\}/([^\"'\s]+)")
reds = []
def load(p, what):
    try:
        with open(p, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        reds.append(f"{p} ({what}) is unreadable: {e}")
        return {}
settings = load(sj, "settings")
events = (load(table_p, "pack table") if os.path.exists(table_p) else {}).get("events") or {}
foreign = [ln.split(" ", 2) for ln in foreign_txt.splitlines() if ln.strip()]
fkeys = {(r[0], r[1]) for r in foreign}
wired, disp, perm, n_open = set(), set(), 0, 0
hooks = settings.get("hooks") if isinstance(settings.get("hooks"), dict) else {}
for ev, groups in hooks.items():
    for g in groups if isinstance(groups, list) else []:
        for h in (g.get("hooks") if isinstance(g, dict) else None) or []:
            cmd = str(h.get("command", "")) if isinstance(h, dict) else ""
            perm += ev == "PermissionRequest"
            if '/dispatch.js"' in cmd:
                disp.add(ev)
                n_open += h.get("onFailure") != "block"
                continue
            found = SCRIPT.findall(cmd)
            key = (ev, found[0] if len(found) == 1 else cmd)
            wired.add(key)
            if key not in fkeys:
                reds.append(f"{key[0]} {key[1]} is a hook entry in {sj} that is neither a dispatcher entry nor "
                            f"declared by a [[foreign-hook]] row of .governance/deploy.toml; declare it there, or wire it as a pack")
for r in foreign:
    if r[0] == "PermissionRequest":
        reds.append(f"[[foreign-hook]] {r[0]} {r[1]} sits on PermissionRequest, a second allow path beside the dispatcher's")
    elif (r[0], r[1]) not in wired:
        reds.append(f"[[foreign-hook]] {r[0]} {r[1]} ({r[2] if len(r) > 2 else '?'}) names no wired entry; remove the row or wire its hook")
for ev in sorted(disp):
    if ev != "PermissionRequest" and not events.get(ev):
        reds.append(f"the {ev} dispatcher entry in {sj} has no pack in {table_p}")
installed = set()
for f in frag_txt.splitlines():
    try:
        with open(f, encoding="utf-8") as fh:
            installed.add(json.load(fh).get("name"))
    except (OSError, ValueError, AttributeError):
        pass
for ev, rows in events.items():
    for r in rows if isinstance(rows, list) else []:
        if isinstance(r, dict) and r.get("name") not in installed:
            reds.append(f"the {ev} pack {r.get('name')} in {table_p} names no installed fragment")
gated = []
if base_p and os.path.exists(base_p):
    gated = ((load(base_p, "permission baseline").get("permissions") or {}).get("ask")) or []
for rule in ((settings.get("permissions") or {}).get("allow") or []):
    if str(rule).split("(", 1)[0] in gated:
        reds.append(f"{sj} permissions.allow holds {rule}, an allow rule on a gated tool; the PermissionRequest decision is its only allow path")
if perm > 1:
    reds.append(f"{sj} carries {perm} PermissionRequest hooks; the dispatcher's is the only allow path")
if gated and "PermissionRequest" not in disp:
    reds.append(f"{base_p} gates {', '.join(gated)}, and {sj} carries no PermissionRequest dispatcher entry")
notes = []
if wit_p and os.path.exists(wit_p):
    try:
        with open(wit_p, "rb") as fh:
            wrows = [r for r in tomllib.load(fh).get("witness") or [] if isinstance(r, dict)]
    except (OSError, tomllib.TOMLDecodeError) as e:
        wrows = []
        reds.append(f"{wit_p} is unreadable: {e}")
    wev, wrec = {r.get("event") for r in wrows}, {r.get("record") for r in wrows}
    reds += [f"{wit_p} has no [[witness]] row for {e}, an event that cannot fail closed" for e in CANNOT if e not in wev]
    for ev, rows in events.items():
        for r in rows if ev in CANNOT and isinstance(rows, list) else []:
            w = r.get("witness") if isinstance(r, dict) else None
            if isinstance(w, dict) and w.get("record") not in wrec:
                reds.append(f"the {ev} pack {r.get('name')} names the witness record {w.get('record')}, which no row of {wit_p} declares")
    notes += [f"witness {r.get('event')} — {r.get('record')} · read by {r.get('reader')}"
              + (f" · armed-by {r['armed-by']}" if r.get("armed-by") else "") for r in wrows]
else:
    notes.append("witness — no witnesses.toml in the runtime kit here, so no witness row was graded")
# TOOL-dWellOiledMachine-31 S4: the refusal rules both ways, per directory of a refusing row's script. The
# sources are the tracked files directly in that directory, *.test.* excluded (§8 F3); a rule line is a
# "rule — <rule>" string literal, the rule followed by an escaped newline or a closing quote, so prose that
# merely says "a rule — the ..." is no line. WHAT THIS DOES NOT CHECK: which file or site spells a rule,
# whether a remedy is one its actor can perform, or, in a source that composes its rule line (COMPOSED below):
# - an undeclared rule: a composing source that holds one is not seen;
# - what a quoted string is for: in a composing source, one that merely equals a declared rule's name counts as
#   its spelling. act-binding.js also returns ["shape"], so the loss of its shape deny would not be seen.
RULE_LIT = re.compile(r"rule \u2014 ([a-z][a-z0-9-]*)(?=\\n|[\"'\x60])")
# TOOL-dWellOiledMachine-21 S8: a refusal rendered from a message table spells its rule as the third segment
# of the quoted key opening a renderRefusal( or render_refusal( call, `hooks.<pack>.<rule>`, any `.<site>`
# after it ignored. A renderMessage( call ends in no rule line, so it spells none.
REFUSAL_CALL = re.compile(r"\b(?:renderRefusal|render_refusal)\(\s*[\"'\x60]hooks\.[a-z0-9][a-z0-9-]*\.([a-z][a-z0-9-]*)(?:\.[a-z0-9-]+)*[\"'\x60]")
# TOOL-aSkippedRung-2: a source composes its rule line where the rule joins it at run time: "rule — " then a
# closing quote and a plus sign, a %s, or a { or ${ placeholder. There a declared rule is spelled where the source
# holds it whole between two equal quotes, and only if the command of a pack declaring that rule names the source
# as a whole path segment or word: act-binding.js by its script, inflight.py as the argument of pyrun.sh. A sibling
# no such command names spells nothing by a quoted name: breaker.py quotes "breaker-open", act_binding.py every
# act-binding rule, and neither is the source that refuses.
COMPOSED = re.compile(r"rule \u2014 (?:[\"'\x60]\s*\+|%s|\$?\{)")
declared, rule_n, refusing = {}, 0, 0
for ev, rows in events.items():
    for r in rows if isinstance(rows, list) else []:
        if not isinstance(r, dict) or r.get("class") != "refuse":
            continue
        refusing += 1
        found = SCRIPT.findall(str(r.get("command", "")))
        rules = [d.get("rule") for d in r.get("refusal") or [] if isinstance(d, dict)]
        if not found or not rules:
            reds.append(f"the {ev} pack {r.get('name')} refuses and " + ("names no script" if not found else "declares no refusal rule"))
            continue
        rule_n += len(rules)
        words = set(re.findall(r"[^/\\\s\"']+", str(r["command"])))
        declared.setdefault(os.path.dirname(found[0]), []).extend((r.get("name"), x, words) for x in rules)
if declared:
    import subprocess
    ls = subprocess.run(["git", "ls-files", "-z", "--", *declared], capture_output=True, text=True, encoding="utf-8")
    spelled = {}
    for f in ls.stdout.split("\0") if ls.returncode == 0 else []:
        if f and os.path.dirname(f) in declared and ".test." not in os.path.basename(f):
            try:
                with open(f, encoding="utf-8", errors="replace") as fh:
                    src = fh.read()
                    held = [x for _p, x, words in declared[os.path.dirname(f)] if os.path.basename(f) in words and any(f"{q}{x}{q}" in src for q in "\"'\x60")] if COMPOSED.search(src) else []
                    for x in RULE_LIT.findall(src) + REFUSAL_CALL.findall(src) + held:
                        spelled.setdefault((os.path.dirname(f), x), f)
            except OSError:
                pass
    for d, pairs in declared.items():
        names = {x for _p, x, _w in pairs}
        reds += [f"the pack {p} declares refusal rule {x}, which no source in {d} spells as a rule line" for p, x, _w in pairs if (d, x) not in spelled]
        reds += [f"{f} spells refusal rule {x}, which no refusing pack whose script sits in {d} ({', '.join(sorted({p for p, _x, _w in pairs}))}) declares"
                 for (sd, x), f in sorted(spelled.items()) if sd == d and x not in names]
refusal_pop = f"{rule_n} refusal rule(s) over {refusing} refusing pack(s)"
for m in reds:
    print("UNWIRED  packs     — " + m)
n = sum(len(v) for v in events.values() if isinstance(v, list))
pop = f"{n} pack(s) over {len(events)} event(s) · {len(foreign)} foreign entr(ies) declared"
if n == 0:
    print(f"UNWIRED  packs     — unarmed · {pop}: a pack population of zero is never green")
elif not reds:
    print(f"ok       packs     — {pop}")
else:
    print(f"note     packs     — {pop}")
if n and not refusing:
    print(f"UNWIRED  packs     — unarmed · {refusal_pop}: a refusal population of zero is never green")
elif n:
    print(f"{'ok      ' if not reds else 'note    '} packs     — {refusal_pop}")
onf_value, _sp, onf_ver = onf.partition(" ")
if disp and not n_open and onf_value in ("no", "unmeasured"):
    print(f"note     packs     — hook-failure — closed · onFailure ignored by {onf_ver}")
elif disp:
    print(f"note     packs     — hook-failure — open · {n_open} entr(ies) fail open" if n_open
          else f"ok       packs     — hook-failure — closed · {len(disp)} entr(ies) fail closed")
for m in notes:
    print("note     packs     — " + m)
PYEOF
)
  rc=$?
  printf '%s\n' "$out"
  if [ "$rc" != 0 ]; then
    echo "UNWIRED  packs     — the pack grade exited $rc, so this is not an all-clear"
    unwired=$((unwired+1))
  fi
  unwired=$((unwired + $(grep -c '^UNWIRED' <<<"$out" || true)))
}

# DEPL-dShippedRelease-24 S7: the core guards in this machine's managed settings, which `settings-merge.py
# --check-guards` alone reads and grades: nothing under `install.guards = "project"`, and under `managed` one line
# per guard, whose `UNWIRED` ones count here. What that verb says beside its lines, a read it could not make among
# it, is a `note`. An install with no policy kit has no such key to set, so nothing is asked of it.
check_guards() {
  local out rc line n=0
  [ -n "${PY_OK:-}" ] && [ -f "$SMERGE" ] || return 0   # the `packs` arm says what is missing
  resolve_kit_file policy policy.py >/dev/null
  [ -n "$_kit_file" ] || return 0
  if ! grep -q -e '--check-guards' "$SMERGE"; then
    echo "note     guards    — $SMERGE is older than its --check-guards verb, so install.guards was not read"
    return
  fi
  # By a file and not by a here-string: a loop fed by a substitution waits for the last holder of its pipe, and the
  # exit has to be read after it. With no file nothing ran, and the exit given then says so.
  out=$(mktemp) && { "$PY" "$SMERGE" --check-guards >"$out" 2>&1; rc=$?; } || rc=2
  while IFS= read -r line || [ -n "$line" ]; do
    line=${line%$'\r'}
    case $line in
      "ok   "*|"note  "*) printf '%s\n' "$line" ;;
      "UNWIRED  "*)       printf '%s\n' "$line"; n=$((n+1)) ;;
      "settings-merge: "*) printf 'note     guards    — %s\n' "${line#settings-merge: }" ;;
    esac
  done <"${out:-/dev/null}"; rm -f "$out"
  unwired=$((unwired+n))
  # Exit 1 is the verb's answer beside an UNWIRED line. With none it is a crash, which python exits 1 on as well.
  if [ "$rc" -gt 1 ] || { [ "$rc" = 1 ] && [ "$n" = 0 ]; }; then
    echo "UNWIRED  guards    — settings-merge.py --check-guards exited $rc, so the managed guards were NOT graded"
    unwired=$((unwired+1))
  fi
}

# S2 runs ONCE, before any arm, so the resolved path and its scope are on the record BEFORE any
# verdict that depends on them. A scope arm nobody calls is the same silent nothing this unit
# removes one level down.
#
# IT DOES NOT EXIT. The refusal belongs to the arms that NEED the file, not to the run: a repo with
# no settings file is a legal state — a fresh clone before anything is wired — and refusing there
# says nothing about the hooks, skills and eol wiring the run was asked to grade. Measured: an eager
# exit killed 45 of 76 self-test arms, not one of which was about settings. What the refusal buys is
# that no arm can read "no file" as "nothing to check": `matchers_of` propagates it, `wired` is then
# false, and each settings arm reports UNWIRED with the reason instead of passing by absence.
# ASKED IN THIS SHELL, not in a substitution (TOOL-aBriskPreflight-2 S3), so `_SETTINGS_CACHE`
# survives it; the no-argument `matchers_of` below then builds the settings view here, once, and every
# arm's pipeline and substitution inherits both.
_sj_err=$(mktemp)
if settings_json >/dev/null 2>"$_sj_err"; then
  check_settings_scope "$_SETTINGS_CACHE"
else
  # THE RESOLVER'S OWN WORDS, not a generic substitute. "You named a path that is not there"
  # and "there is no settings file anywhere" are different operator problems with different
  # fixes, and discarding stderr here made them the same sentence.
  sed 's/^/note     settings  /' "$_sj_err"
  echo "note     settings  — every settings-dependent arm below reports UNWIRED rather than"
  echo "note     settings    passing by absence."
fi
rm -f "$_sj_err"
matchers_of || :

# --- the tracked tree, read ONCE per invocation (TOOL-dQuietDisk-26) --------------------------------
# Every arm below asked git its own question: fourteen `ls-files`, four `ls-tree` and three
# `check-attr` per `--check` on gov's tree. The index is listed once here, its attributes read once,
# and the hooks' HEAD entries once at the first tracked hook, in this shell like `matchers_of` above,
# so every arm's substitution inherits them. Nothing persists past the run, and no arm writes a path
# into the index or `.gitattributes`: `--fix`'s one index write changes a hook's MODE, and its
# read-back stays a live call. Reset here, so a value inherited from the environment never stands in
# for a read this run did not make.
#
# A QUOTED LINE MAKES THE LISTING UNUSABLE. `ls-files` C-quotes a path with unusual bytes, while a
# per-site pathspec matches the raw name, so a string test over the quoted line would answer
# differently. Rather than unquote in bash, every site then makes its own call, as before.
# PIPES, NEVER HERE-STRINGS: bash writes a large here-string to a temp file, measured, and the
# listing is megabytes on a real tree, so each read below feeds `printf '%s\n'` into a pipe.
# UNSET FIRST, then set: an assignment keeps an inherited export, and a listing exported into every
# child's environment overflows a Windows environment block, so no child git starts (measured).
unset _LS _LS_NAMES _LS_OK _LS_ATTRS _LS_ATTRS_OK _LT _LT_READ
_LS=""; _LS_NAMES=""; _LS_OK=""; _LS_ATTRS=""; _LS_ATTRS_OK=""; _LT=""; _LT_READ=""
read_tree_listing() { # -> _LS, the index as `ls-files -s` prints it; _LS_NAMES, its paths framed by newlines
  local nl=$'\n' names
  _LS=$(git ls-files -s 2>/dev/null) || return 0
  names=$(printf '%s\n' "$_LS" | cut -f2-)
  case "$nl$names" in *"$nl\""*) return 0 ;; esac
  _LS_NAMES="$nl${names:+$names$nl}"
  _LS_OK=1
}
read_listed_attrs() { # -> _LS_ATTRS, the `eol` and `merge` lines of every listed path, in listing order
  [ "$_LS_OK" = 1 ] || return 0
  if [ "$_LS_NAMES" = $'\n' ]; then _LS_ATTRS_OK=1; return 0; fi
  _LS_ATTRS=$(printf '%s' "${_LS_NAMES#?}" | git check-attr --stdin eol merge 2>/dev/null) && _LS_ATTRS_OK=1
}
read_listed_attr() { # $1 = eol or merge -> that attribute's `check-attr` line for every tracked path
  if [ "$_LS_OK" = 1 ] && [ "$_LS_ATTRS_OK" = 1 ]; then
    # An attribute value holds no whitespace, so an `eol` line never matches the `merge` filter.
    # Its stderr is discarded as the call's was, since a reader may close the pipe at its first match.
    [ -z "$_LS_ATTRS" ] || printf '%s\n' "$_LS_ATTRS" 2>/dev/null | grep -E ": $1: [^ ]*\$" 2>/dev/null
    return 0
  fi
  git ls-files 2>/dev/null | git check-attr --stdin "$1" 2>/dev/null
}
check_listed() { # $1 = a path, $2 = `exact` -> 0 when it is tracked, by git's rule for a literal pathspec
  # Plain: an entry equal to the path or under `<path>/`, and only under it when the path ends in `/`.
  # `exact`: an entry equal to the path. Quoting makes every byte of the path literal, and the
  # match is case-sensitive, as pathspec matching is under core.ignorecase too (probed).
  local p="$1" nl=$'\n' out
  if [ "$_LS_OK" = 1 ]; then
    case "$_LS_NAMES" in *"$nl$p$nl"*) return 0 ;; esac
    [ "${2:-}" != exact ] || return 1
    case "$p" in
      */) case "$_LS_NAMES" in *"$nl$p"*) return 0 ;; esac ;;
      *)  case "$_LS_NAMES" in *"$nl$p/"*) return 0 ;; esac ;;
    esac
    return 1
  fi
  # The listing is unusable: the site's own call. Every line it prints matches the pathspec, so
  # plain is "printed any", and `exact` is "printed the path itself".
  out=$(git --literal-pathspecs ls-files -- "$p" 2>/dev/null) || return 1
  [ -n "$out" ] || return 1
  if [ "${2:-}" = exact ]; then
    case "$nl$out$nl" in *"$nl$p$nl"*) return 0 ;; esac
    return 1
  fi
}
read_tree_listing
read_listed_attrs

# --- Check A: the roles kit's spawn guard, a PreToolUse hook on Workflow and Agent calls ------------
# TOOL-dBoundRoles-25 S6: the hooks kit's agent limit hook retired, and every rule it ran moved into the
# roles kit's `spawn-guard.js`, which ships wired through its fragment beside it. Graded by the one
# per-fragment function the scratch and spec-audit arms call (TOOL-dFairHearing-16 S6), so this arm
# asserts nothing the shipped fragment does not declare: its marker, its `Workflow|Agent` matcher and
# its hook path. A present-but-unwired pack is a real UNWIRED naming it, as for scratch-guard, since a
# guard that is silent when unwired looks identical to a guard that is passing; no fragment found is the
# roles kit not adopted here.
check_spawn_guard() {
  local first
  first_of "$(resolve_receipt_path roles spawn-guard.fragment.json)" "$(resolve_kit_file roles spawn-guard.fragment.json)" >/dev/null; first=$_first_of
  if [ -z "$first" ]; then
    local miss; miss=$(derive_receipt_miss roles spawn-guard.fragment.json)
    echo "skip     spawn     — ${miss:-roles kit does not ship spawn-guard.fragment.json here (no install-receipt row, and none at ${KIT_REL:+$KIT_REL/}roles/)}"
    return
  fi
  # TOOL-dTieredTribunal-14 S7, carried with the rules: a WIRED command may never carry --only, which the
  # pack refuses on every call, so a wired flag blocks every Workflow and Agent call. Read by line, which
  # no quoting defeats, since matchers_of() discards the command text.
  settings_json >/dev/null; resolve_pack_table >/dev/null
  if cat "$_SETTINGS_CACHE" "$_pack_table" 2>/dev/null | grep 'spawn-guard\.js' | grep -q -- '--only'; then
    echo "UNWIRED  spawn     — the wired command carries --only, which the spawn guard refuses on every call, so every Workflow and Agent call is blocked. Remove the flag from $(render_settings_path)."
    unwired=$((unwired+1))
    return
  fi
  check_fragments "spawn    " "$first" spawn-guard.fragment.json
}

# --- Check S: scratch-guard PreToolUse hook -------------------------------------------------------
# Reads marker, matcher and hook path from the SHIPPED fragment, the way the recall and spawn arms do.
# That is deliberate: this arm should assert nothing the kit does not
# itself declare, so widening the matcher is a one-line fragment edit rather than a two-file edit
# with a drift window between them.
#
# Unlike recall, this hook is NOT an opt-in — it ships wired with the hooks kit — so an absent hook
# file means "kit not adopted here" and a present-but-unwired one is a real UNWIRED, exactly as for
# the spawn guard. A guard that is silent when unwired looks identical to a guard that is passing.
# Advisory like every other arm: no mode rewrites settings.json.
check_scratch_guard() {
  local first
  # TWO RUNGS, the receipt and this checker's own prefix. A third, bare root spelling used to follow
  # them, a guess at a layout the derivation had already missed. A miss is now the skip below, which
  # names both rungs (TOOL-aRepatriatedFork-24 S8), and the same holds for the recall and merge arms.
  first_of "$(resolve_receipt_path hooks scratch-guard.fragment.json)" "$(resolve_kit_file hooks scratch-guard.fragment.json)" >/dev/null; first=$_first_of
  if [ -z "$first" ]; then
    local miss; miss=$(derive_receipt_miss hooks scratch-guard.fragment.json)
    echo "skip     scratch   — ${miss:-hooks kit does not ship scratch-guard.fragment.json here (no install-receipt row, and none at ${KIT_REL:+$KIT_REL/}hooks/)}"
    return
  fi
  check_fragments "scratch  " "$first"
}

# THE PER-FRAGMENT GRADING, ONE FUNCTION both fragment arms call (TOOL-dFairHearing-16 S6, its F6): the
# scratch arm's loop, lifted whole, so the review kit's spec-audit opt-in pack is graded exactly as the
# hooks kit's fragments are, never by a copy that grades one fragment two ways. <label> heads each line.
# A third argument names the one fragment of that directory to grade (TOOL-dBoundRoles-25): the roles kit's
# directory holds the spawn guard's and the return check's, each graded under its own arm's label.
check_fragments() { # <label> <a fragment found> [<only this fragment's file name>]: every *.fragment.json in that fragment's directory
  local label=$1 first=$2 only=${3:-} frag smerge marker hookjs smatcher sevent found
  smerge=$SMERGE
  # EVERY FRAGMENT THE HOOKS KIT SHIPS, each against its OWN event (TOOL-aRoutedQuill-5 S8). The
  # kit ships the PreToolUse gate and its SubagentStart context as two fragments, and grading the
  # first alone read an install with the second unwired as `ok`. The population is the directory the
  # gate's fragment was found in, so a fragment added there later is graded without an edit here.
  for frag in "${first%/*}"/*.fragment.json; do
    [ -f "$frag" ] || continue
    [ -z "$only" ] || [ "${frag##*/}" = "$only" ] || continue
    # ONE read of the fragment, all four keys, before the first test; the subshell below answers from it.
    read_fragment_keys "$frag"; marker=$FRAG_MARKER; sevent=$FRAG_EVENT; smatcher=$FRAG_MATCHER
    # THE FOUR KEYS ARE TESTED BEFORE THE JOIN (TOOL-dMendedShelf-3). The keys come from the merger's
    # --resolve-pack, which refuses a fragment missing any one of them and so yields all four blank:
    # asked first, the join below named a matcher-less fragment as one that "declares no hook_path".
    # With no merger to ask, or no python to run it, nothing was read, and the remedy names the merger
    # at THIS install's prefix (TOOL-cMendedVintage-4).
    if [ -z "$marker" ] || [ -z "$FRAG_HOOK_PATH" ] || [ -z "$smatcher" ] || [ -z "$sevent" ]; then
      if [ -z "${PY_OK:-}" ] || [ ! -f "$smerge" ]; then
        echo "UNWIRED  $label — $frag was not read: its keys come from $smerge --resolve-pack, and no python runs it or it is not installed. Fix: install settings-merge.py at $smerge, then run it with --fragment $frag"
      else
        echo "UNWIRED  $label — $frag declares no marker/matcher/event/hook_path; settings-merge.py refuses it too. Fix: restore the shipped fragment"
      fi
      unwired=$((unwired+1))
      continue
    fi
    # A REFUSED owned-hook join is UNWIRED naming its reason, never a blank path read as a bad fragment.
    if ! hookjs=$(resolve_fragment_hook "$frag" 2>&1); then
      echo "UNWIRED  $label — ${hookjs##*check-wiring: }"
      unwired=$((unwired+1))
      continue
    fi
    if [ ! -f "$hookjs" ]; then
      if wired "$marker" "$smatcher" "" "$sevent"; then
        echo "UNWIRED  $label — settings.json dispatches the $sevent entry but $hookjs is missing; every matching call runs node against nothing. Fix: cp ${frag%/*}/$(basename "$hookjs") $hookjs"
        unwired=$((unwired+1))
      else
        echo "skip     $label — not adopted ($hookjs absent)"
      fi
      continue
    fi
    if wired "$marker" "$smatcher" "$hookjs" "$sevent"; then
      echo "ok       $label — $sevent entry wired in $(render_settings_path) (matcher '$smatcher')"
      continue
    fi
    if wired "$marker" "$smatcher" "" "$sevent"; then
      echo "UNWIRED  $label — settings.json dispatches a $sevent entry under '$smatcher', but not the resolved copy $hookjs. Fix: $PY $smerge --fragment $frag"
      unwired=$((unwired+1))
      continue
    fi
    # Name the value FOUND rather than reporting a generic miss: an operator told "unwired" about a
    # hook plainly present in the file concludes the checker is broken.
    found=$(matchers_of "$marker" "" "$sevent" | paste -sd, - 2>/dev/null || matchers_of "$marker" "" "$sevent" | tr '\n' ',')
    if [ -n "$found" ]; then
      echo "UNWIRED  $label — the $sevent entry is wired under matcher '$found', not '$smatcher'; it never fires for the calls the fragment declares. Fix: $PY $smerge --fragment $frag"
    else
      echo "UNWIRED  $label — $hookjs present but the $sevent entry ($frag) is not in settings.json. Fix: $PY $smerge --fragment $frag"
    fi
    unwired=$((unwired+1))
  done
}

# --- Check P: the review kit's spec-audit opt-in pack, a PreToolUse hook on Workflow calls -------------
# TOOL-dFairHearing-16. Rule 0 of the agent limit hook left it for the review kit's spec-audit-optin.js, which
# ships wired with that kit through its fragment, so a present-but-unwired pack is a real UNWIRED, as
# for scratch-guard, and graded by the same function. No fragment found is the kit not adopted here.
# TOOL-dFairHearing-50 S14 - no fork with no receipt: each receipt call answers empty without one, so it
# is skipped, and the lookup's answer is read from `_kit_file` in this shell.
check_spec_audit_optin() {
  local first rp="" miss=""
  [ -f .governance/install.json ] && rp=$(resolve_receipt_path workflows spec-audit-optin.fragment.json)
  resolve_kit_file workflows spec-audit-optin.fragment.json >/dev/null
  first_of "$rp" "$_kit_file" >/dev/null; first=$_first_of
  if [ -z "$first" ]; then
    [ -f .governance/install.json ] && miss=$(derive_receipt_miss workflows spec-audit-optin.fragment.json)
    echo "skip     spec-audit — ${miss:-review kit does not ship spec-audit-optin.fragment.json here (no install-receipt row, and none at ${KIT_REL:+$KIT_REL/}workflows/)}"
    return
  fi
  check_fragments "spec-audit" "$first"
}

# --- Check R: recall-opened PostToolUse hook (memory-recall kit — an OPT-IN) ----------------------
# FIVE states, not two. `adopt-memory-recall.sh` copies the hook only under `--with-hook`, so an
# absent hook file with nothing in settings.json is a TRUE signal ("opt-in not taken"), never
# UNWIRED. Mirroring the spawn arm literally would print a permanent false alarm in the repo
# that runs THIS script as its own SessionStart hook, which is the fastest way to train every node
# to ignore the wiring verifier. Both halves — the marker and the script path — are read from the
# fragment, so this arm asserts nothing the shipped kit does not itself declare.
# Advisory like every other arm: no mode rewrites settings.json.
check_recall_opened() {
  local frag smerge marker hookjs rmatcher
  # Resolved by path because the kit is COPIED: <root>/memory-recall/ in an adopter,
  # <root>/$KIT_REL/memory-recall/ in this repo.
  first_of "$(resolve_receipt_path memory-recall recall-opened.fragment.json)" "$(resolve_kit_file memory-recall recall-opened.fragment.json)" >/dev/null; frag=$_first_of
  if [ -z "$frag" ]; then
    local miss; miss=$(derive_receipt_miss memory-recall recall-opened.fragment.json)
    echo "skip     recall    — ${miss:-memory-recall kit not adopted (no recall-opened.fragment.json: no install-receipt row, and none at ${KIT_REL:+$KIT_REL/}memory-recall/)}"
    return
  fi
  smerge=$SMERGE
  # The MATCHER comes from the fragment too, so this arm still asserts nothing the shipped kit does
  # not itself declare — the same rule the marker already followed, applied to the half that decides
  # whether the hook fires at all. ONE read, before the first test.
  read_fragment_keys "$frag"; marker=$FRAG_MARKER; rmatcher=$FRAG_MATCHER
  # A REFUSED owned-hook join is UNWIRED naming its reason, never a blank path read as a bad fragment.
  if ! hookjs=$(resolve_fragment_hook "$frag" 2>&1); then
    echo "UNWIRED  recall    — ${hookjs##*check-wiring: }"
    unwired=$((unwired+1))
    return
  fi
  if [ -z "$marker" ] || [ -z "$hookjs" ] || [ -z "$rmatcher" ]; then
    echo "UNWIRED  recall    — $frag declares no marker/matcher/hook_path; settings-merge.py refuses it too. Fix: restore the shipped fragment"
    unwired=$((unwired+1))
    return
  fi
  if [ ! -f "$hookjs" ]; then
    if wired "$marker" "$rmatcher"; then
      echo "UNWIRED  recall    — settings.json dispatches the hook but $hookjs is missing; every Read runs node against nothing. Fix: bash $(dirname "$frag")/adopt-memory-recall.sh --scaffold --with-hook"
      unwired=$((unwired+1))
    else
      echo "skip     recall    — recall-opened hook opt-in not taken (adopt-memory-recall.sh --with-hook)"
    fi
    return
  fi
  # THE PATH IS GRADED, not the marker alone (the round-1 fold, I1): gov's copy beside the kit and a
  # target's own copy elsewhere share the marker AND the basename, so only the path in the command
  # says which one runs. An entry running another copy is named, with both ways to reconcile it.
  if wired "$marker" "$rmatcher" "$hookjs"; then
    echo "ok       recall    — recall-opened PostToolUse hook wired in $(render_settings_path) at $hookjs"
  elif wired "$marker" "$rmatcher"; then
    echo "UNWIRED  recall    — settings.json runs a recall-opened hook, but not the resolved copy $hookjs; the copy it runs is graded by nothing. Fix: declare that copy [[own]] in .governance/deploy.toml and run govkit adopt --re-adopt --write, or rewire with $PY $smerge --fragment $frag"
    unwired=$((unwired+1))
  else
    echo "UNWIRED  recall    — $hookjs present but hook not in settings.json. Fix: $PY $smerge --fragment $frag"
    unwired=$((unwired+1))
  fi
}

# --- Check C: the orientation card's two SessionStart entries (kickoff-manifest kit) --------------
# TOOL-aReplayedCard-2. Two fragments beside the kickoff engine, each one verb of `manifest-check.sh
# --card`: the WRITER at `startup|clear`, the REPLAY at `resume|compact|fork`. Their matchers are the
# whole point — a SessionStart entry with no matcher runs on every compaction, and a matcher that
# is misspelled or narrowed never fires at all while looking exactly like one that is wired. So
# this arm asserts the LITERAL matcher each fragment declares, the way the scratch arm does, and
# names the value it found instead. Both fragments must be present, and both wired, for `ok`: a
# writer with no replay is a card every compaction drops, and a replay with no writer replays a
# card nothing wrote.
#
# The fragments sit at the kit's HOME in this repo and at `{prefix}/` in an adopter — the kit is
# `kind = "flat"`, so the engine and its two fragments ship side by side — and their `{here}` token
# resolves to whichever of those the fragment was found at. Advisory like every other arm.
#
# WHAT THIS DOES NOT CHECK: any other SessionStart entry. The `check-wiring.sh --session` entry and
# the process-monitor session entry ship fragments too, and NO arm here reads their matchers — the
# merger re-matches them on apply, and a hand edit or a later narrowing to `startup` passes green
# (the aReplayedCard closing review, F12). The two card fragments are graded; the count is two.
check_card() {
  local name frag marker hooksh cmatcher found miss nfound=0 nok=0 line=""
  for name in orientation-card orientation-replay; do
    first_of "$(resolve_receipt_path session-kickoff "$name.fragment.json")" "skills/session-kickoff/$name.fragment.json" "${KIT_REL:+$KIT_REL/}$name.fragment.json" "$name.fragment.json" >/dev/null; frag=$_first_of
    if [ -z "$frag" ]; then
      miss=$(derive_receipt_miss session-kickoff "$name.fragment.json")
      echo "skip     card      — ${miss:-kickoff-manifest kit does not ship $name.fragment.json here}"
      return
    fi
    nfound=$((nfound+1))
    read_fragment_keys "$frag"; marker=$FRAG_MARKER; cmatcher=$FRAG_MATCHER
    if ! hooksh=$(resolve_fragment_hook "$frag" 2>&1); then
      echo "UNWIRED  card      — ${hooksh##*check-wiring: }"
      unwired=$((unwired+1))
      return
    fi
    if [ -z "$marker" ] || [ -z "$hooksh" ] || [ -z "$cmatcher" ]; then
      echo "UNWIRED  card      — $frag declares no marker/matcher/hook_path; settings-merge.py refuses it too. Fix: restore the shipped fragment"
      unwired=$((unwired+1))
      return
    fi
    if [ ! -f "$hooksh" ]; then
      if matchers_of "$marker" "$(basename "$hooksh")" | grep -qxF "$cmatcher"; then
        echo "UNWIRED  card      — settings.json dispatches $marker but $hooksh is missing; every session start runs bash against nothing. Fix: re-copy the kickoff-manifest kit beside $frag"
        unwired=$((unwired+1))
      else
        echo "skip     card      — not adopted ($hooksh absent)"
      fi
      return
    fi
    if wired "$marker" "$cmatcher" "$hooksh"; then
      nok=$((nok+1)); line="$line${line:+, }$marker at '$cmatcher'"
      continue
    fi
    if matchers_of "$marker" "$(basename "$hooksh")" | grep -qxF "$cmatcher"; then
      echo "UNWIRED  card      — the $name entry ($marker) is wired under '$cmatcher', but not at the resolved $hooksh. Fix: $PY $SMERGE --fragment $frag"
      unwired=$((unwired+1))
      continue
    fi
    # Name the value FOUND rather than a generic miss, and the matcher EXPECTED beside it: the
    # replay wired under `resume` alone is the exact state this arm exists to catch — it looks
    # wired, and the card is gone after the first compaction.
    found=$(matchers_of "$marker" "$(basename "$hooksh")" | paste -sd, - 2>/dev/null || matchers_of "$marker" "$(basename "$hooksh")" | tr '\n' ',')
    if [ -n "$found" ]; then
      echo "UNWIRED  card      — the $name entry ($marker) is wired under matcher '$found', not '$cmatcher'; it never fires for the events the fragment declares. Fix: $PY $SMERGE --fragment $frag"
    else
      echo "UNWIRED  card      — $hooksh present but the $name entry ($marker) is not in settings.json. Fix: $PY $SMERGE --fragment $frag"
    fi
    unwired=$((unwired+1))
  done
  [ "$nok" = "$nfound" ] && [ "$nfound" = 2 ] \
    && echo "ok       card      — SessionStart card entries wired in $(render_settings_path) ($line)"
}


# --- Check E: line endings on the RENDERED wiring files -------------------------------------------
# A `git worktree` checkout can land CRLF on a path .gitattributes pins `eol=lf`, and `git status`
# stays CLEAN because the index normalises on commit. The symptom is a gate that diffs a rendered
# file against a fresh render and reports EVERY line as drift on a file the session never touched.
#
# THE BOUND IS DERIVED, and it is deliberately not "every eol=lf path": that attribute covers 46
# files here, which is far wider than anything this arm should rewrite. The population is the tracked
# files under .claude/ that carry the pin — check-wiring.sh's OWN domain, intersected with the pin,
# both read from the tree rather than listed here. Measured: exactly the two rendered Skills, which
# are also exactly the files an adopt script byte-compares.
#
# The repair REWRITES THE BYTES, because a `git checkout --` remedy is state-dependent and this is
# not. Measured: `git diff` reports NO content change on such a file (the clean filter normalises)
# while `git status --porcelain` DOES list it — the two disagree, so a checkout-based repair restores
# the file or silently no-ops depending on which one git consults. A previous build hit the no-op and
# needed `rm` first. Rewriting the bytes is correct in both states.
check_eol() {
  local pop f bad=""
  # THE POPULATION IS THE RENDERED SKILL MARKDOWN, not "every eol=lf path under .claude/". Measured
  # in a scratch repo with a `* text=auto eol=lf` .gitattributes — an ordinary thing to write — the
  # wider selector pulled in the settings file and a PNG, and `--fix` rewrote both: three CR
  # bytes stripped out of the middle of the image, md5 changed, reported as "fixed". A repair whose
  # bound depends on how an adopter spelled their attributes has no bound.
  #
  # NUL-byte guard as well, because a bound stated in a glob is still a claim: a binary that lands
  # under .claude/skills/ with a .md name is skipped rather than rewritten.
  # `--stdin`, not `xargs`: xargs word-splits on whitespace, so `.claude/skills/my skill/SKILL.md`
  # reached `git check-attr` as two nonexistent paths, the population came back empty, and the arm
  # printed a green `skip`. Reproduced — a folder name with a space is an ordinary thing to type.
  # `--stdin` reads ONE PATH PER LINE and never splits one, so the spaced path arrives whole, in one
  # git for the whole population where a per-path loop paid a git and a sed per file
  # (TOOL-aBriskPreflight-1). It also unquotes a C-quoted line, which never reaches it: `ls-files`
  # quotes a path with unusual bytes, and the `^\.claude/` anchor below rejects a line opening `"`.
  # A SECOND NAMED GLOB, not a wider one (TOOL-aRepatriatedFork-19 S3): tracked `.claude/workflows/*.js`
  # carrying the pin. The review-harness kit pins those scripts because CR bytes made a shipped
  # harness unlaunchable, and nothing on the wiring side looked at them. It is named beside the Skill
  # glob, so the "every eol=lf path under .claude/" selector the paragraph above forbids stays unwritten.
  # A THIRD NAMED GLOB (TOOL-aOrientedCast-8 S8): the roles kit's rendered agent types and its role
  # index, which that kit's own `--check` byte-compares, so a CRLF render is reported here and `--fix`
  # rewrites it as it does a rendered Skill. The run's one attribute read answers it
  # (TOOL-dQuietDisk-26 S3): every path's `eol` line, captured, then the globs. Each glob sits inside
  # one of the four directories the per-site `ls-files` named, so the population and its order hold.
  pop=$(read_listed_attr eol | sed -n 's/^\(.*\): eol: lf$/\1/p' \
        | grep -E '^\.claude/skills/.*\.md$|^\.claude/workflows/[^/]*\.js$|^\.claude/agents/[^/]*\.md$|^\.claude/roles\.json$')
  if [ -z "$pop" ]; then
    echo "skip     eol       — no tracked .claude/skills/**.md or .claude/workflows/*.js carries an eol=lf pin"
    return
  fi
  # `while read`, not `for f in $pop`: a Skill directory with a space in its name — ordinary on a
  # machine where someone typed the folder name — word-split into fragments that matched no file, and
  # the arm reported "ok" over a population of zero.
  while IFS= read -r f; do
    [ -n "$f" ] && [ -f "$f" ] || continue
    # NUL test WITHOUT a NUL in the pattern. Bash cannot hold a NUL byte in a string, so `$'\000'`
    # is the EMPTY string and `grep -q ''` matches EVERY file — the first cut skipped the whole
    # population and then reported "ok", a guard that could not fire protecting a check that could
    # not fire. Compare byte counts instead.
    if [ "$(LC_ALL=C tr -d '\000' < "$f" | wc -c)" != "$(wc -c < "$f")" ]; then
      echo "skip     eol       — $f holds NUL bytes; not text, not repaired"
      continue
    fi
    if LC_ALL=C grep -qU $'\r' "$f" 2>/dev/null; then bad="$bad
$f"; fi
  done <<EOF
$pop
EOF
  bad=$(printf '%s\n' "$bad" | grep . || true)
  if [ -z "$bad" ]; then
    echo "ok       eol       — every eol=lf-pinned .claude/ file is LF in the worktree"
    return
  fi
  # `--session` REPORTS; only `--fix` rewrites. The unit's own ratified fork said exactly this and the
  # first cut implemented DO_FIX=1 for both — so a SessionStart hook rewrote file bytes unattended,
  # which is a far bigger act than setting an unset git config, the only thing --session was ever
  # allowed to do.
  if [ "$DO_FIX" = 1 ] && [ "$MODE" != session ]; then
    while IFS= read -r f; do
      [ -n "$f" ] || continue
      # Rewrite in place, then verify: a repair that reports success without checking is the class of
      # bug this whole arm exists to catch one level up.
      _eol_t=$(mktemp -u "$f.XXXXXXXX") && LC_ALL=C tr -d '\r' < "$f" > "$_eol_t" && mv -f "$_eol_t" "$f"
      if LC_ALL=C grep -qU $'\r' "$f" 2>/dev/null; then
        echo "UNWIRED  eol       — $f still holds CRLF after the repair. Fix by hand: tr -d '\\r'"
        unwired=$((unwired+1))
      else
        echo "fixed    eol       — $f rewritten to LF (the index already normalised, so git status was clean)"
      fi
    done <<EOF
$bad
EOF
    return
  fi
  # `note`, and NO `unwired++`. This arm's subject is a WORKING COPY: the committed bytes are LF on
  # every node, so nothing in the repository is wrong and nothing is dormant. It gated once because
  # the harm was real — one adopter byte-compared without normalising, and reported every line of an
  # untouched file as drift. That adopter now normalises, so the exit status funded nothing while a
  # consumer that reads it as a refusal (`WIRING_CHECK` in .unattended.conf) refused every run in a
  # worktree carrying the artifact. The REPORT is what has value here; the status was the accident.
  # If a renderer is ever found emitting CRLF into a committed file, this is the line to reopen.
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    echo "note     eol       — $f holds CRLF despite its eol=lf pin; the committed bytes are LF, so this is a working-copy artifact and does not gate. Fix: bash ${KIT_REL:+$KIT_REL/}$(basename "$0") --fix"
  done <<EOF
$bad
EOF
}

# --- Check M: the row-keyed merge driver (memory-tree kit) ----------------------------------------
# `.gitattributes` declares `merge=rows` on the authored indexes, but a merge DRIVER is per-node
# config: git falls back to its built-in three-way text merge, with a warning, on any node that never
# ran this. That fallback is the pre-change behaviour, so the attribute and the config can land in one
# commit — and this arm is what turns "declared" into "wired" on each node.
#
# Setting it under `--session` as well as `--fix` mirrors check_hooks, which already sets a git config
# in both. The eol arm's session exemption is deliberately NOT copied: that arm rewrites file BYTES,
# and this one sets a repo-local config, which is the class of act `--session` exists for.
#
# The arm RUNS the command it is about to bless — see the smoke block below. It runs the command this
# script BUILDS, never the arbitrary string a node may have put in `merge.rows.driver`: a foreign
# value is reported and refused a few lines further down without being executed, so the only command
# that ever reaches a subprocess here is the one shipped in this repo. Whenever the arm can print
# `ok`, the built command and the configured one are the same string, which is the case that had to
# be covered. (aMendedLedger U5)
check_merge_rows() {
  local drv launcher want cur declared
  # Resolved by path because the kit is COPIED: <root>/memory-tree/ in an adopter,
  # <root>/$KIT_REL/memory-tree/ here. The remedy string is BUILT from the two resolved paths rather
  # than hand-kept, so it cannot drift from the layout it is describing.
  first_of "$(resolve_receipt_path memory-tree merge-rows.py)" "$(resolve_kit_file memory-tree merge-rows.py)" >/dev/null; drv=$_first_of
  if [ -z "$drv" ]; then
    local miss; miss=$(derive_receipt_miss memory-tree merge-rows.py)
    echo "skip     merge     — ${miss:-memory-tree merge driver not adopted (no merge-rows.py: no install-receipt row, and none at ${KIT_REL:+$KIT_REL/}memory-tree/)}"
    return
  fi
  # The KIT-INTERNAL launcher first. It travels with the kit, so it is the only one an adopter is
  # guaranteed to have; gov's lib-dir `pyrun.sh` is gov-internal and ships nothing, and a wiring that
  # names it in an adopting repo execs a command that cannot start. A driver that never starts never
  # writes %A, so git reports CONFLICT and leaves the path holding OURS-ONLY content with no markers.
  first_of "$(dirname "$drv")/merge-rows.sh" "$(resolve_kit_file lib pyrun.sh)" >/dev/null; launcher=$_first_of
  if [ -z "$launcher" ]; then
    echo "UNWIRED  merge     — $drv is present but no launcher is: expected $(dirname "$drv")/merge-rows.sh beside it. git would exec a command that cannot start, and a driver that never starts leaves OURS-only content with no conflict markers. Fix: re-copy the memory-tree kit"
    unwired=$((unwired+1))
    return
  fi
  # pyrun.sh takes the driver as an argument; the kit launcher already knows its own sibling.
  case "$launcher" in
    */merge-rows.sh) want="bash $launcher %O %A %B %P" ;;
    *)               want="bash $launcher $drv %O %A %B %P" ;;
  esac
  # ONE call over every tracked path, and it reads what GIT judges rather than grepping
  # `.gitattributes` — attributes come from several files, the same rule check_eol follows. Looping
  # per file would be ~500 process spawns inside a SessionStart hook; `--stdin` is one process
  # regardless of tree size, and since TOOL-dQuietDisk-26 that one is the run's, shared by every arm.
  declared=$(read_listed_attr merge | sed -n 's/: merge: rows$//p')
  if [ -z "$declared" ]; then
    echo "skip     merge     — no tracked path declares merge=rows"
    return
  fi
  # RUN THE COMMAND, do not pattern-match its parts. "Wired" is "the command git will exec actually
  # merges", and the three tests above — driver exists, launcher exists, config string matches — are all
  # path-and-string. They cannot see the two runtime dependencies the driver reaches for at merge
  # time: the resolve-python helper, which `pyrun.sh` sources, and the memory-tree kit's id_grammar.py,
  # which owns the anchor grammar. Both were MEASURED printing `ok  merge  — merge.rows.driver wired`
  # here while the very next merge left `memory/DECISIONS.md` holding OURS-only content with zero
  # conflict markers and status `UU` — the silent take-ours the driver's own fail-closed wrapper
  # exists to prevent, arriving one level up where that wrapper never gets to run.
  #
  # A no-op THREE-WAY rather than the cheaper usage/arity call. `merge-rows.py` defers its grammar
  # import into `merge()`, so an argument-less invocation exits 2 with its usage text even when the
  # memory-recall kit is missing outright — it would prove the interpreter starts and nothing else.
  # Three scratch inputs that merge CLEANLY exercise the whole chain in one python start: launcher
  # resolution, the driver's own syntax, the `.memory-tree.conf` walk-up, the deferred grammar
  # import, the KEYED path, and the `%A` write. That is one process per session-start, which is what
  # a verifier that verifies costs.
  #
  # AND THE FIXTURE CARRIES ANCHORED ROWS, one APPEND COLLISION PER DECLARED FAMILY. The first cut
  # used three unkeyable lines (`x` / `a\nx` / `x\nb`): `split_regions` found no anchor, so the whole
  # file was preamble and the run was a plain `git merge-file` — `rows()`, `merge()`, `lead()`, the
  # splice and both postconditions were never entered. MEASURED: one token of drift in
  # `.memory-tree.conf` FAMILIES (`tooling:TOOL` -> `tooling:TOOLS`) makes the driver key ZERO rows,
  # every governed-index append-collision then conflicts forever, the driver is completely inert —
  # and the arm still printed `ok  merge  — merge.rows.driver wired`.
  #
  # An append collision is the ONE shape that discriminates: git's built-in three-way CONFLICTS on it
  # (both sides add a different line after the same predecessor), so a clean rc 0 is only reachable
  # through the keyed path. Per family, because a fixture built on one family goes green on drift in
  # any other. The ids use the FLAT era (`\d{3}`), which is in the grammar's `ERAS` unconditionally
  # and needs no node tag; the `- <id> | <text>` form is the shipped dash-anchor shape in ASCII.
  local smoke rc_smoke=0 fams f miss=""
  # Sourced in a SUBSHELL so a project conf cannot redefine this script's own variables. Absent conf
  # -> a placeholder family: the driver then cannot resolve a grammar either, raises, and this arm
  # reports UNWIRED with a real reason rather than being special-cased into silence here.
  fams=$( . ./.memory-tree.conf >/dev/null 2>&1; for f in ${FAMILIES:-}; do printf '%s ' "${f##*:}"; done )
  [ -n "$fams" ] || fams="ROWS"
  smoke=$(mktemp -d 2>/dev/null) || smoke=""
  # "Could not verify" is NOT a clean bill, and this file already made that call once: the recall arm
  # above deleted its `settings-merge.py absent, cannot verify` skip precisely because it reported
  # exit 0 on the one state the runbook calls bad. Same rule here — an unrunnable check reports
  # UNWIRED, never `ok`.
  if [ -z "$smoke" ]; then
    echo "UNWIRED  merge     — cannot verify the driver: 'mktemp -d' failed, so the no-op three-way never ran and this arm has nothing to report. Fix: make a temp dir writable (TMPDIR), then re-run"
    unwired=$((unwired+1))
    return
  fi
  : > "$smoke/o"; : > "$smoke/a"; : > "$smoke/b"
  for f in $fams; do
    printf -- '- %s-001 | base\n'                     "$f"      >> "$smoke/o"
    printf -- '- %s-001 | base\n- %s-002 | ours\n'    "$f" "$f" >> "$smoke/a"
    printf -- '- %s-001 | base\n- %s-003 | theirs\n'  "$f" "$f" >> "$smoke/b"
  done
  # Run the SAME argv the wiring declares, minus git's placeholders, so the smoke proves the
  # CONFIGURED command starts rather than a second spelling of it that might start when it does
  # not. The two launcher shapes take different argv, so rebuilding the command here by hand was
  # a standing way for the probe to disagree with the thing it blesses.
  # shellcheck disable=SC2086
  set -- ${want%% %O %A %B %P}
  "$@" "$smoke/o" "$smoke/a" "$smoke/b" merge-rows-smoke \
    >/dev/null 2>"$smoke/err" || rc_smoke=$?
  # rc alone is not enough: assert every row of all three inputs is in %A exactly once. A driver that
  # exits 0 without touching %A is the same silent take-ours by another route, and one that keys only
  # SOME families resolves the rest by line merge — which is the state this arm exists to name.
  # ONE awk for every family and id, where a `grep -c` per family per id paid a process each
  # (TOOL-aBriskPreflight-1). A LITERAL prefix compare, which is what "exactly once" means here; the
  # BRE it replaced agreed for every family token the harvest below admits. %A is read by `getline`
  # in BEGIN, so a driver that deleted it reads as zero rows — every id missing — never an awk fatal.
  miss=$(awk 'BEGIN {
      while ((getline l < ARGV[1]) > 0) row[++nr] = l
      nf = split(ARGV[2], fam, " "); split("001 002 003", id, " ")
      for (i = 1; i <= nf; i++) for (j = 1; j <= 3; j++) {
        k = "- " fam[i] "-" id[j] " |"; c = 0
        for (r = 1; r <= nr; r++) if (substr(row[r], 1, length(k)) == k) c++
        if (c != 1) printf " %s-%s", fam[i], id[j]
      }
    }' "$smoke/a" "$fams" 2>/dev/null)
  if [ "$rc_smoke" != 0 ] || [ -n "$miss" ]; then
    echo "UNWIRED  merge     — the configured driver cannot merge: '$launcher' exited $rc_smoke on a per-family append collision, missing or duplicated:${miss:- none} ($(head -1 "$smoke/err" 2>/dev/null | tr -d '\r')). git prints CONFLICT and leaves the path holding OURS-only content with NO markers. Fix: restore the launcher and id_grammar.py beside $drv, check .memory-tree.conf FAMILIES, then re-run"
    unwired=$((unwired+1))
    rm -rf "$smoke"
    return
  fi
  # ...AND THE SMOKE'S OWN ROWS ACTUALLY KEYED, which is a NEW obligation and not a tidy-up. Under
  # the retired driver a dead anchor grammar made the append collision conflict, so the arm above
  # caught it: inert was LOUD. Under the two-plane driver a row the grammar cannot key is still a
  # ROW — it falls to a hashed token, reconciliation rule 3 resolves the collision anyway, and all
  # three ids land exactly once. MEASURED with `anchor_at` stubbed to return None on this same
  # 4-family / 12-row fixture: rc 0, 12 of 12 present, and `git merge-file` on the identical three
  # blobs returns rc 1. So the driver is BETTER than git while being completely inert on the ids it
  # exists to key, and every check above is green over it. The audit line's keyed/hashed split is
  # the only surviving signal, and this is where it is read.
  # ONE sed carrying both expressions, where two `sed | tail -1` paid four processes
  # (TOOL-aBriskPreflight-1): `h` holds the line, `g` hands the second expression the original, and
  # each value is TAGGED so the loop keeps the last of each, as `tail -1` did. Capital tags, so
  # neither reads as sed's own `h` command. The tag carries no space and the value is digits or
  # empty, so each printed line is ONE word and a bare tag is an empty value, as `tail -1` of an
  # empty line was. `for` over the words, not `while read` over a captured variable: the
  # shell-hygiene leg follows that variable back to its substitution and refuses the loop.
  local kd="" hs="" _w
  for _w in $(sed -n 'h; s/.*written (\([0-9]*\) keyed.*/K\1/p; g; s/.*keyed, \([0-9]*\) hashed.*/H\1/p' "$smoke/err"); do
    case $_w in K*) kd=${_w#K} ;; H*) hs=${_w#H} ;; esac
  done
  if [ -z "$hs" ]; then
    echo "UNWIRED  merge     — the driver merged the smoke but printed no keyed/hashed audit line, so there is no way to tell whether it KEYED the rows or merely copied them; a driver whose anchor grammar is dead resolves this fixture too. Fix: the installed $drv predates the audit line — re-copy the kit, then re-run"
    unwired=$((unwired+1))
    rm -rf "$smoke"
    return
  fi
  if [ "$hs" != 0 ]; then
    echo "UNWIRED  merge     — the driver runs and resolves, but it keyed only $kd of the smoke's $((kd + hs)) rows and HASHED $hs of them: the anchor grammar it imports does not recognise ids it declares (families:${fams:+ }${fams% }). Rows that only hash still merge, so nothing fails loudly, but the id-level no-duplicate guarantee is off on the files this driver is wired to. Fix: check .memory-tree.conf FAMILIES against the ids the indexes use and that the memory-recall kit beside $drv ships the grammar, then re-run"
    unwired=$((unwired+1))
    rm -rf "$smoke"
    return
  fi
  rm -rf "$smoke"
  # ...AND THE DECLARED FAMILIES ARE THE ONES THE INDEXES ACTUALLY USE. The fixture above is built
  # FROM the conf, so it stays self-consistent under a family RENAME: one token of drift
  # (`tooling:TOOL` -> `tooling:TOOLS`) leaves the smoke green while every real `- TOOL-…` row stops
  # keying, every governed append-collision conflicts forever, and the driver is inert on the only
  # files it is wired to. MEASURED: the arm printed `ok  merge  — merge.rows.driver wired`. So the
  # declared indexes are asked directly — harvest the family prefix each ROW LEADS with, and require
  # every harvested prefix to be declared. A prefix nothing declares is drift by definition; the
  # reverse (a declared family with no rows yet) is the ordinary empty-section state and is not.
  #
  # ONE sed per CHUNK of indexes, where a sed per index paid a process each (TOOL-aBriskPreflight-1).
  # A chunk closes before a path would carry it past 8000 characters: a native sed.exe is started
  # through CreateProcess, whose command line caps at 32767, and a character is at most 4 UTF-8
  # bytes. Not `xargs`, whose limit subtracts the environment: past ~30 KB of it, xargs refuses
  # before running anything, the harvest reads nothing, and the arm prints `ok`. The expression has
  # no address and no hold space, so the chunks' output concatenated is the per-file output. `-e`
  # before it, so a sed that stops at the first operand (BSD) still reads `--` as the end of options.
  # Fed by a PIPE into one brace group, so the positional list outlives the loop for the remainder
  # call. Not a here-document of `$declared`: it is assigned from a substitution above, and the
  # shell-hygiene leg follows the expansion back one assignment and refuses that loop.
  local seen undeclared=""
  seen=$(printf '%s\n' "$declared" | {
      expr='s/^[[:space:]]*[-*][[:space:]]\{1,\}[`*]*\([A-Z][A-Z0-9]\{1,\}\)-[A-Za-z0-9].*/\1/p'
      set --; len=0
      while IFS= read -r p; do
        [ -f "$p" ] || continue
        if [ "$#" -gt 0 ] && [ $((len + ${#p} + 1)) -gt 8000 ]; then
          sed -n -e "$expr" -- "$@"; set --; len=0
        fi
        set -- "$@" "$p"; len=$((len + ${#p} + 1))
      done
      [ "$#" = 0 ] || sed -n -e "$expr" -- "$@"
    } | LC_ALL=C sort -u)
  for f in $seen; do
    case " $fams " in *" $f "*) ;; *) undeclared="$undeclared $f" ;; esac
  done
  if [ -n "$undeclared" ]; then
    echo "UNWIRED  merge     — the driver runs, but .memory-tree.conf FAMILIES does not declare$undeclared, which rows in the merge=rows indexes LEAD with; those rows key as unstructured content, so every append-collision on them conflicts forever and the driver is inert on the files it is wired to. Fix: add the family to FAMILIES in .memory-tree.conf (declared:${fams:+ }${fams% })"
    unwired=$((unwired+1))
    return
  fi
  cur=$(git config merge.rows.driver 2>/dev/null || true)
  if [ -z "$cur" ]; then
    if [ "$DO_FIX" = 1 ]; then
      if git config merge.rows.driver "$want"; then
        echo "FIXED    merge     — set merge.rows.driver"
        CW_HEALTH_LOG=${CW_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
        add_health_event "$CW_HEALTH_LOG" check-wiring merge-driver-set "merge.rows.driver · mode $MODE"
      else
        echo "UNWIRED  merge     — could not set merge.rows.driver (local). Fix: git config merge.rows.driver '$want'"
        unwired=$((unwired+1))
      fi
    else
      echo "UNWIRED  merge     — paths declare merge=rows but merge.rows.driver is unset; git falls back to a line merge that can duplicate a row. Fix: git config merge.rows.driver '$want'"
      unwired=$((unwired+1))
    fi
    return
  fi
  if [ "$cur" = "$want" ]; then
    echo "ok       merge     — merge.rows.driver wired"
  else
    echo "UNWIRED  merge     — merge.rows.driver='$cur', not '$want'; NOT overwriting (deliberate?)"
    unwired=$((unwired+1))
  fi
}

# --- the merge=ours arm: generated views take one side ---------------------------------------------
# `.gitattributes` routes the wholly generated views through `merge=ours`, so a merge keeps this side
# and the freshness checks red the stale render. But git ships `ours` as a merge STRATEGY, not a
# DRIVER: with `merge.ours.driver` unset the attribute falls back to the text merge and conflicts,
# printing no warning (probed, git 2.54). The driver is the shell's `true`, which leaves %A — this
# side — as written. The config tail is check_merge_rows' own: set when unset under --fix/--session,
# a foreign value reported and never overwritten. (aMendedFleet unit 22)
check_merge_ours() {
  local cur
  # The run's one `check-attr --stdin` over the tracked paths, the read check_merge_rows makes.
  if ! read_listed_attr merge | grep -q ': merge: ours$'; then
    echo "skip     merge     — merge=ours is declared on no tracked path"
    return
  fi
  cur=$(git config merge.ours.driver 2>/dev/null || true)
  if [ -z "$cur" ]; then
    if [ "$DO_FIX" = 1 ]; then
      if git config merge.ours.driver true; then
        echo "FIXED    merge     — set merge.ours.driver"
      else
        echo "UNWIRED  merge     — could not set merge.ours.driver (local). Fix: git config merge.ours.driver 'true'"
        unwired=$((unwired+1))
      fi
    else
      echo "UNWIRED  merge     — paths declare merge=ours but merge.ours.driver is unset; git has no built-in ours driver, so it falls back to a text merge that conflicts on a generated view. Fix: git config merge.ours.driver true"
      unwired=$((unwired+1))
    fi
    return
  fi
  if [ "$cur" = true ]; then
    echo "ok       merge     — merge.ours.driver wired"
  else
    echo "UNWIRED  merge     — merge.ours.driver='$cur', not 'true'; NOT overwriting (deliberate?)"
    unwired=$((unwired+1))
  fi
}

# --- the ssh arm: a push outlasts its own pre-push bar ----------------------------------------------
# The pre-push gate runs inside `git push` AFTER git opened the SSH connection, so the socket idles
# for the whole bar and the remote drops it. push-main.sh defends its own pushes with a keepalive in
# GIT_SSH_COMMAND; this gives every other push from the tree the same one through a repo-local
# core.sshCommand. The value is DERIVED from push-main.sh's one `GOV_SSH_KEEPALIVE='...'` line, read
# with sed and never sourced, so the option string is spelled once and nothing in that file runs
# here. The option this arm treats as "a keepalive" is the first `-o` key of that value, derived too.
# An operator value at ANY scope is never overwritten; a repo-local one would shadow a global
# identity. (TOOL-aLevelledCopy-2)
check_ssh_keepalive() {
  local pm n want ka r url pre host hit="" rc scope cur why vrc
  first_of "$(resolve_receipt_path "" push-main.sh)" "${KIT_REL:+$KIT_REL/}push-main.sh" >/dev/null; pm=$_first_of
  if [ -z "$pm" ]; then
    echo "skip     ssh       — push-main is not adopted here, so no pre-push bar holds a push open"
    return
  fi
  n=$(grep -c '^GOV_SSH_KEEPALIVE=' "$pm" 2>/dev/null); n=${n:-0}
  want=""
  [ "$n" = 1 ] && want=$(sed -n "s/^GOV_SSH_KEEPALIVE='\([^']*\)'[[:space:]]*\$/\1/p" "$pm")
  if [ "$n" = 0 ]; then
    # Kit skew: the checker is newer than the lander beside it. Still UNWIRED — a line lost in gov must red.
    echo "UNWIRED  ssh       — cannot derive the keepalive from $pm: it holds no GOV_SSH_KEEPALIVE= line, so this push-main.sh predates the definition line or has lost it. Fix: update the push-main kit"
    unwired=$((unwired+1))
    return
  fi
  if [ -z "$want" ]; then
    echo "UNWIRED  ssh       — cannot derive the keepalive from $pm: $n line(s) open GOV_SSH_KEEPALIVE=, and the contract is exactly one single-quoted line"
    unwired=$((unwired+1))
    return
  fi
  ka=${want#* -o }; ka=${ka%%=*}
  # SSH-shaped: an ssh:// family URL, or scp form `[user@]host:path` with no `/` before the colon
  # and a host longer than one character, so a drive path like `C:/x` reads as a path.
  # `for` over the words, not `while read` fed by `<<< "$(...)"`: a here-string holding a command
  # substitution is the loop shape the shell-hygiene leg refuses, and neither a remote name nor a URL
  # carries whitespace git would accept.
  for r in $(git remote 2>/dev/null); do
    for url in $(git remote get-url --push --all "$r" 2>/dev/null); do
      url=${url%$'\r'}
      case "$url" in
        ssh://*|git+ssh://*|ssh+git://*) hit=$url ;;
        *://*) ;;
        *:*) pre=${url%%:*}; host=${pre#*@}
             case "$pre" in */*) ;; *) [ "${#host}" -gt 1 ] && hit=$url ;; esac ;;
      esac
      [ -n "$hit" ] && break
    done
    [ -n "$hit" ] && break
  done
  if [ -z "$hit" ]; then
    echo "skip     ssh       — no remote pushes over ssh"
    return
  fi
  # Set or unset is the read's EXIT STATUS, never its output: 1 is unset at every scope, and any other
  # failure is a key nobody can read, which must not be taken for an absence and overwritten.
  cur=$(git config --get core.sshCommand 2>/dev/null); rc=$?
  case $rc in
    0|1) ;;
    *) echo "note     ssh       — cannot read core.sshCommand (git config exited $rc); NOT setting it"
       return ;;
  esac
  if [ "$rc" = 1 ]; then
    # The operator chose the SSH program: git runs GIT_SSH when no core.sshCommand exists, and
    # GIT_SSH_VARIANT / ssh.variant name its dialect. Asked BEFORE the set/UNWIRED split, so neither
    # --fix nor --check overrides or advises against that choice. A failed read is not an absence.
    why=""
    if [ -n "${GIT_SSH:-}" ]; then why=GIT_SSH
    elif [ -n "${GIT_SSH_VARIANT:-}" ]; then why=GIT_SSH_VARIANT
    else
      git config --get ssh.variant >/dev/null 2>&1; vrc=$?
      case $vrc in
        0) why=ssh.variant ;;
        1) ;;
        *) echo "note     ssh       — cannot read ssh.variant (git config exit $vrc); NOT setting core.sshCommand"
           return ;;
      esac
    fi
    if [ -n "$why" ]; then
      echo "note     ssh       — $why is the operator's choice of SSH program; NOT setting core.sshCommand, which would override it"
      return
    fi
    if [ "$DO_FIX" = 1 ]; then
      if git config core.sshCommand "$want"; then
        echo "FIXED    ssh       — set core.sshCommand (local) -> push-main's keepalive"
        CW_HEALTH_LOG=${CW_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
        add_health_event "$CW_HEALTH_LOG" check-wiring sshcommand-set "core.sshCommand -> push-main keepalive · mode $MODE"
      else
        echo "UNWIRED  ssh       — could not set core.sshCommand (local). Fix: git config core.sshCommand '$want'"
        unwired=$((unwired+1))
      fi
    else
      echo "UNWIRED  ssh       — core.sshCommand is unset at every scope and remote '$r' pushes over ssh, so a long pre-push bar can lose the socket. Fix: git config core.sshCommand '$want'"
      unwired=$((unwired+1))
    fi
    return
  fi
  # Set: the scope only labels the line, so a failed scope read changes the label, never the branch.
  cur=${cur%$'\r'}
  scope=$(git config --show-scope --get core.sshCommand 2>/dev/null) && scope=${scope%%$'\t'*} || scope="scope unread"
  if [ "$cur" = "$want" ]; then
    echo "ok       ssh       — core.sshCommand carries the keepalive ($scope)"
  elif [ -n "$ka" ] && [ "${cur#*"$ka"}" != "$cur" ]; then
    echo "ok       ssh       — core.sshCommand is the operator's ($scope) and carries its own keepalive"
  else
    echo "note     ssh       — core.sshCommand is the operator's ($scope); NOT overwriting; it carries no keepalive, so a long pre-push bar can lose the socket"
  fi
}

# --- Check P: the write gate is ARMED — ROUTED_PATHS and ROUTED_COMMIT_CUTOFF (TOOL-aRoutedQuill-5 S7)
# A wired gate reads its product paths from `.memory-tree.conf`, and an UNARMED conf refuses every
# write: a gate that refuses everything looks, from the settings file, exactly like one that works.
# THE GATE HALF IS THE GATE'S OWN VERDICT (TOOL-aRoutedQuill-11). One `node` call requires the
# scratch-guard.js the settings dispatch, reads every key through its `readConfKey` and asks its
# `checkUnarmed`, so this arm and the gate cannot give two answers about MEMORY_ROOT, a blank
# ROUTED_PATHS, or an absolute, `..`-climbing or MEMORY_ROOT-covering entry. Its reason prints
# verbatim. Only on an ARMED verdict does the arm go on to the ownership leg's two extra rules: the
# cutoff an ISO date, and every entry naming something tracked. That leg reads MEMORY_ROOT with a
# default of `memory` the gate does not apply; the gate is the stricter reader, so it speaks first.
# A verdict that cannot be read — no node, no gate file, a gate copy exporting no checkUnarmed —
# is a skip naming its cause, never a shell re-reading of the keys (spec F1). Nothing here sources
# the conf. With no conf and no wired gate there is nothing to arm, and it skips.
# WHAT IT DOES NOT CHECK: that the entries are the RIGHT product paths — a candidate the adopter
# confirmed is a decision, not a fact this arm can measure — or that the leg is wired at all.
check_routed() {
  local gated="" conf out rp cut e c why="" arm frag hookjs reason
  # GATED means a PreToolUse scratch-guard group fires on a WRITE tool (TOOL-aRoutedQuill-12 S3): the
  # Bash-only command guard and the SubagentStart context carry the same marker and gate no write.
  matchers_of scratch-guard.js '' PreToolUse 2>/dev/null | grep -qwE 'Edit|Write|MultiEdit|NotebookEdit' && gated=yes
  first_of "$(resolve_receipt_path memory-tree adopt-memory-tree.sh)" "$(resolve_kit_file memory-tree adopt-memory-tree.sh)" >/dev/null; arm=$_first_of
  arm="bash ${arm:-<memory-tree kit>/adopt-memory-tree.sh} --arm-routing"
  first_of .memory-tree.conf >/dev/null; conf=$_first_of
  if [ -z "$conf" ]; then
    if [ -n "$gated" ]; then
      echo "UNWIRED  routed    — the write gate is wired here and there is no .memory-tree.conf, so no conf arms it and the write gate admits every write here. Fix: $arm"
      unwired=$((unwired+1))
    else
      echo "skip     routed    — no .memory-tree.conf and no wired write gate here, so there is nothing to arm"
    fi
    return
  fi
  # The gate file the settings dispatch, resolved as the scratch arm resolves it.
  first_of "$(resolve_receipt_path hooks scratch-guard.fragment.json)" "$(resolve_kit_file hooks scratch-guard.fragment.json)" >/dev/null; frag=$_first_of
  if ! command -v node >/dev/null 2>&1; then
    reason="no node on PATH"
  elif [ -z "$frag" ]; then
    reason="no scratch-guard.fragment.json resolves here"
  elif ! hookjs=$(resolve_fragment_hook "$frag" 2>&1); then
    reason=${hookjs##*check-wiring: }
  elif [ ! -f "$hookjs" ]; then
    reason="the gate file $hookjs is absent"
  else
    # A fixed literal; both inputs ride argv, never interpolated. Any failure prints `ERR <first line>`.
    out=$(node -e '
try {
  const g = require(require("path").resolve(process.argv[1]))
  if (typeof g.checkUnarmed !== "function" || typeof g.readConfKey !== "function") throw new Error(process.argv[1] + " exports no checkUnarmed or readConfKey")
  const b = require("fs").readFileSync(process.argv[2], "utf8")
  const k = (n) => g.readConfKey(b, n) || ""
  process.stdout.write([g.checkUnarmed(g.readConfKey(b, "MEMORY_ROOT"), g.readConfKey(b, "ROUTED_PATHS")), k("ROUTED_PATHS"), k("ROUTED_COMMIT_CUTOFF")].join("\x1f"))
} catch (e) { process.stdout.write("ERR " + String(e && e.message || e).split("\n")[0]); process.exit(3) }
' "$hookjs" "$conf" 2>/dev/null)
    if [ "${out#*$'\037'}" = "$out" ]; then
      reason=${out#ERR }; reason=${reason:-node exited with no output}
    else
      reason=""
    fi
  fi
  if [ -n "$reason" ]; then
    echo "skip     routed    — $reason, so the gate's own armed verdict cannot be read here"
    return
  fi
  IFS=$'\037' read -r why rp cut <<< "$out"
  if [ -n "$why" ]; then
    echo "UNWIRED  routed    — $why in $conf, so the write gate is UNARMED and refuses every Edit, Write, MultiEdit or NotebookEdit here except to that file. Fix: edit the key there, or delete both keys and run $arm for a derived candidate"
    unwired=$((unwired+1))
    return
  fi
  # Armed by the gate: the ownership leg's own two rules, over the values readConfKey returned.
  if [ -z "$cut" ]; then
    why="ROUTED_COMMIT_CUTOFF is blank or absent"
  elif ! printf '%s' "$cut" | grep -qxE '[0-9]{4}-[0-9]{2}-[0-9]{2}'; then
    why="ROUTED_COMMIT_CUTOFF '$cut' is not an ISO date (YYYY-MM-DD)"
  else
    # `read -a`, never an unquoted `for e in $rp`: an entry holding a glob character would expand
    # against this checkout's files and grade names nobody wrote.
    local -a ents; read -r -a ents <<< "$rp"
    for e in "${ents[@]}"; do
      c=${e//\\//}
      while [ "${c#./}" != "$c" ]; do c=${c#./}; done
      if [ "${c%/}" != "$c" ]; then
        check_listed "$c" && continue
      else
        check_listed "$c" exact && continue
      fi
      why="ROUTED_PATHS entry $e names nothing tracked (a directory entry ends in /)"; break
    done
  fi
  if [ -n "$why" ]; then
    echo "UNWIRED  routed    — $why in $conf, so the ownership leg refuses. Fix: edit the key there, or delete both keys and run $arm for a derived candidate"
    unwired=$((unwired+1))
    return
  fi
  echo "ok       routed    — ROUTED_PATHS ($rp) and ROUTED_COMMIT_CUTOFF ($cut) are armed in $conf"
}

# --- Check R: the roles kit's render is present (TOOL-aOrientedCast-8 S8) --------------------------
# The role catalogue binds only where it is RENDERED: the role-aware write gate and spawn guard arm on
# `.claude/roles.json`, a role agent is spawnable only from `.claude/agents/<name>.md`, and `/build`
# is the rendered Skill. An install whose adopter never ran leaves all three absent and nothing else
# says so, so this arm reports it as `UNWIRED`, with the adopter's `--scaffold` as the remedy.
#
# The kit resolves by its `workflows.toml`, receipt first and then the probe, as every arm here does.
# The harness half reads the role index with the resolved python and prints one `note` per harness
# it lists that this tree does not hold: `/build` drives those through the review harness, which is
# not a default kit, so its absence is a fact to print and never a gate (the spec's section 8 F1).
# Whether the kit holds such a harness elsewhere, the `misplaced` verdict, is `render_agents.py`'s
# alone, which `adopt-roles.sh --check` prints, so the note names that command: a shell twin of its
# marker test here would derive one decision twice, where python may be absent (TOOL-dRenderedAnchor-2).
#
# WHAT THIS DOES NOT CHECK: whether a rendered file is FRESH, which is the roles kit's own
# `--check`, a byte compare; and whether a house overlay is sensible, which is `roles catalogue`'s. Presence
# is cheap and this runs at SessionStart on hosts that may have no python; freshness is not.
check_roles() {
  local wf kit f name n=0 miss="" py harn h c
  wf=$(first_of "$(resolve_receipt_path roles workflows.toml)" "$(resolve_kit_file roles workflows.toml)")
  if [ -z "$wf" ]; then
    echo "skip     roles     — the roles kit is not installed here"
    return
  fi
  kit=${wf%/*}
  # THE GOVERNING DOC FIRST (section 8 F3): with none at `CHARTER` the adopter renders the Skill alone
  # and exits 3, so the cause is named here rather than the artifacts it left unrendered. The conf is
  # read in shell, since this runs where python may be absent: the last `CHARTER=` line, an optional
  # `export`, quotes and a trailing ` # comment` stripped.
  c=$(sed -n 's/^[[:space:]]*\(export[[:space:]]\{1,\}\)\{0,1\}CHARTER=//p' .memory-tree.conf 2>/dev/null | tail -1 \
      | tr -d '\r' | sed 's/[[:space:]]\{1,\}#.*$//; s/[[:space:]]*$//')
  c=${c#\"}; c=${c%\"}; c=${c#\'}; c=${c%\'}
  if [ -z "$c" ] || [ ! -f "$c" ]; then
    [ -n "$c" ] && c="names $c, which is not a file" || c="is blank or absent"
    echo "UNWIRED  roles     — the roles kit is installed and CHARTER in .memory-tree.conf $c, so no agent type is rendered. Fix: write that doc or point CHARTER at it, run bash $kit/adopt-roles.sh --scaffold, then start a new session"
    unwired=$((unwired+1))
    return
  fi
  [ -f .claude/roles.json ] || miss="$miss .claude/roles.json,"
  for f in "$kit"/agents/*.agent.md; do
    [ -f "$f" ] || continue
    # `agent: false` in the front matter, the block between the first two `---` lines, renders no type.
    tr -d '\r' < "$f" | sed -n '2,/^---$/p' | grep -qE '^agent:[[:space:]]*false[[:space:]]*$' && continue
    name=${f##*/}; name=${name%.agent.md}; n=$((n+1))
    [ -f ".claude/agents/$name.md" ] || miss="$miss .claude/agents/$name.md,"
  done
  [ -f .claude/skills/build/SKILL.md ] || miss="$miss .claude/skills/build/SKILL.md,"
  if [ -n "$miss" ]; then
    miss=${miss%,}
    case "$miss" in *,*) miss="$miss are" ;; *) miss="$miss is" ;; esac
    echo "UNWIRED  roles     — the roles kit is installed and${miss} not rendered, so no role agent can be spawned and the role-aware gates are unarmed. Fix: bash $kit/adopt-roles.sh --scaffold, then start a new session"
    unwired=$((unwired+1))
    return
  fi
  if ! py=$(resolve_python 2>/dev/null); then
    echo "note     roles     — no usable python, so the harnesses the role index names were not read"
  elif ! harn=$("$py" -c 'import json, sys
for h in json.load(open(sys.argv[1], encoding="utf-8")).get("harnesses") or []:
    print(h)' .claude/roles.json 2>/dev/null); then
    # UNWIRED, not a note (TOOL-aOrientedCast-15 S7): every hook refuses an index it cannot parse, so
    # an ok over it would be a wiring verdict that nothing downstream agrees with.
    echo "UNWIRED  roles     — .claude/roles.json does not parse as the role index; re-render it with bash $kit/adopt-roles.sh --scaffold"
    unwired=$((unwired+1))
    return
  else
    while IFS= read -r h; do
      h=${h%$'\r'}   # a Windows python writes CRLF to a pipe, and a CR kept here names no file
      [ -n "$h" ] && [ ! -f "$h" ] || continue
      echo "note     roles     — $h is named by the role index and absent here; /build cannot drive it; bash $kit/adopt-roles.sh --check says whether its kit holds it elsewhere"
    done <<EOF
$harn
EOF
  fi
  echo "ok       roles     — $n agent types, the role index and the /build Skill are rendered"
  # TOOL-dBoundRoles-5 S5 - the return check's SubagentStop fragment, graded by the one per-fragment
  # grader the scratch and spec-audit arms call; the spawn guard's fragment beside it is the spawn arm's
  # (TOOL-dBoundRoles-25). A kit that ships none, one older than the return check, adds no line. The answered-call
  # hook's fragment is graded by its own call, since each call grades the one fragment it names (TOOL-dFurnishedOrders-6).
  if [ -f "$kit/return-check.fragment.json" ]; then
    check_fragments "roles    " "$kit/return-check.fragment.json" return-check.fragment.json
  fi
  if [ -f "$kit/answered-calls.fragment.json" ]; then
    check_fragments "roles    " "$kit/answered-calls.fragment.json" answered-calls.fragment.json
  fi
}

# --- Check S: the machine-global /session-kickoff install matches the tracked engine ---------------
# CONTENT, not link-ness. The obvious check — is the install a junction or a symlink — cannot be
# written portably here: under MSYS an NTFS junction is not reported by `test -L`, it presents as an
# ordinary directory, so a link test calls every correctly-junctioned Windows node a copy. And
# link-ness is only a proxy: a junction pointing at a STALE second checkout passes a link test and
# fails the question this check exists to answer. Comparing bytes answers it directly.
#
# NOTHING here writes. The install lives outside every repository, and the deployer build's review
# record establishes that the deployer's own security rule forbids an out-of-tree write — so `--fix`
# prints the command and stops, and this arm never increments on the strength of being fixable.
# (That record is paraphrased rather than cited by id. A non-terminal spec id named from product
# source counts against the drift bar's shrink-only pin, and this file is inside that population —
# the same trap the kickoff manifest records having hit once already.)
check_skill_install() {
  local inst="${HOME}/.claude/skills/session-kickoff"
  local rel=skills/session-kickoff
  local fix f a b bad=""

  if [ ! -d "$inst" ]; then
    # TOOL-aRoutedQuill-5 S9. A GATED repository needs the skill: the write gate's refusal names
    # /session-kickoff as its remedy, so a gate wired on a machine without it refuses every product
    # write with a remedy nobody here can run. Everywhere else the absent install stays a skip.
    if matchers_of scratch-guard.js '' PreToolUse 2>/dev/null | grep -qwE 'Edit|Write|MultiEdit|NotebookEdit'; then
      echo "UNWIRED  skill     — the write gate is wired here and /session-kickoff is not installed on this machine, so the gate's refusal names a remedy nobody here can run. Fix: link the skill per WIRE-INTO-PROJECT.md §1"
      unwired=$((unwired+1))
      return
    fi
    echo "skip     skill     — /session-kickoff not installed on this machine (WIRE-INTO-PROJECT.md §1)"
    return
  fi
  # The repo under inspection is usually an ADOPTER, which has the machine-global install and no
  # tracked kit source — the skill is installed once per machine, never copied per project. Without
  # this state the check reports UNWIRED at every SessionStart, forever, in every adopting repo, with
  # a Fix line naming a command the operator has already run. `check_recall_opened`'s own comment
  # records where that road ends: a permanent false alarm trains every node to ignore the verifier.
  if ! check_listed "$rel/SKILL.md"; then
    echo "skip     skill     — the kickoff kit is not adopted in this repo; the install is machine-global"
    return
  fi

  # THE TARGET IS THE PRIMARY WORKTREE, NEVER `$ROOT`. `$ROOT` is the CURRENT worktree, and this arm
  # is content-keyed against the tracked engine — so it fires precisely on a branch that edits the
  # engine, which by this project's convention is a linked worktree under `.claude/worktrees/`. That
  # directory is disposable. An operator who followed a remedy naming it, landed the branch and ran
  # `git worktree remove` would have a dangling junction and NO `/session-kickoff` on the whole
  # machine — and this check returns early when the install directory is absent, so the verifier that
  # caused the breakage could not report it. `git worktree list` puts the main worktree first.
  local primary
  primary=$(git worktree list 2>/dev/null | head -1 | sed 's/[[:space:]].*//')
  [ -n "$primary" ] || primary="$ROOT"
  case "$(uname -s 2>/dev/null || echo unknown)" in
    MINGW*|MSYS*|CYGWIN*)
      # PowerShell wants backslashes throughout; the path arrives forward-slashed under MSYS, so the
      # whole target is converted rather than concatenated across two separator conventions.
      fix="New-Item -ItemType Junction -Path \"\$env:USERPROFILE\\.claude\\skills\\session-kickoff\" -Target \"$(printf '%s\n' "$primary/$rel" | tr '/' '\\')\"" ;;
    *)
      fix="ln -sfn $primary/$rel ~/.claude/skills/session-kickoff" ;;
  esac

  for f in SKILL.md MANIFEST-TEMPLATE.md manifest-check.sh; do
    if [ ! -f "$inst/$f" ]; then
      echo "UNWIRED  skill     — the installed engine is missing $f, so /session-kickoff is running an incomplete kit. Fix: $fix"
      unwired=$((unwired+1))
      return
    fi
    # BOTH halves. `skills/session-kickoff/SKILL.md` carries an eol=lf pin and this fleet runs
    # core.autocrlf=true, so a Windows checkout can hold CRLF on either side. Normalise both through
    # the same filter or the comparison reports every line as drift on a file nobody touched.
    a=$(LC_ALL=C tr -d '\r' < "$inst/$f" | cksum)
    b=$(LC_ALL=C tr -d '\r' < "$ROOT/$rel/$f" | cksum)
    [ "$a" = "$b" ] || bad="$bad $f"
  done

  # A LINKED WORKTREE WHOSE OWN BRANCH EDITS THE ENGINE IS NOT A WIRING FAULT. The install follows the
  # primary checkout, and the remedy above names that checkout, so when the install matches it byte
  # for byte the only difference is this branch's unlanded edit, which reaches the install when the
  # branch lands. Reporting it UNWIRED made `--check` fail in exactly that worktree, and the unattended
  # driver's preflight delegates to `--check`, so a build editing the engine could never re-preflight
  # (aGraftedHelix, 2026-10-05). The install drifting from the primary as well still reds below.
  # THE NOTE IS EARNED BY THE BRANCH'S OWN EDIT (TOOL-aGraftedHelix-36 S6). Under the shipped junction
  # install the install IS the primary checkout, so matching it proved nothing: a primary that lags
  # the branch's base matched too, and the note hid a stale engine. Every differing file must also
  # differ between HEAD and its merge base with the clone's one remote's HEAD; otherwise the primary
  # lags, or no tip resolves to tell, and the line is UNWIRED with a fast-forward of the primary as
  # its remedy. WHAT THIS DOES NOT CHECK: that the primary checkout is on the default branch; and an
  # engine edit left uncommitted in this worktree is not the branch's own, so it reads UNWIRED.
  if [ -n "$bad" ] && ! [ "$primary" -ef "$ROOT" ] && [ -d "$primary/$rel" ]; then
    local pbad="" r tip="" mb="" own="" why=""
    for f in SKILL.md MANIFEST-TEMPLATE.md manifest-check.sh; do
      a=$(LC_ALL=C tr -d '\r' < "$inst/$f" | cksum)
      b=$(LC_ALL=C tr -d '\r' < "$primary/$rel/$f" 2>/dev/null | cksum)
      [ "$a" = "$b" ] || pbad="$pbad $f"
    done
    if [ -z "$pbad" ]; then
      r=$(git remote 2>/dev/null); case "$r" in *$'\n'*) r="" ;; esac
      if [ -n "$r" ]; then   # the branch the ladder observes there, so a declared landing branch is followed
        if ! GOV_REMOTE=$r resolve_remote_sh; then why=$RR_WHY
        elif [ -n "$RR_OBSERVED" ]; then tip=$(git rev-parse -q --verify "refs/remotes/$r/$RR_OBSERVED" 2>/dev/null)
        fi
      fi
      [ -z "$tip" ] || mb=$(git merge-base HEAD "$tip" 2>/dev/null)
      [ -z "$mb" ] || own=1
      for f in $bad; do [ -n "$own" ] || break; git diff --quiet "$mb" HEAD -- "$rel/$f" && own=""; done
      if [ -n "$own" ]; then
        echo "note     skill     — this worktree's branch edits the engine in:${bad}; the install matches the primary checkout's, so the edit reaches it when the branch lands"
        return
      fi
      if [ -n "$mb" ]; then
        echo "UNWIRED  skill     — the installed engine differs from tracked in:${bad}; the install matches the primary checkout, which lags this branch's base. Fix: git -C $primary pull --ff-only"
      elif [ -n "$why" ]; then
        echo "UNWIRED  skill     — the installed engine differs from tracked in:${bad}; the install matches the primary checkout, and $why Or: git -C $primary pull --ff-only"
      else
        echo "UNWIRED  skill     — the installed engine differs from tracked in:${bad}; the install matches the primary checkout, and no single remote's HEAD resolves to tell this branch's own edit from a primary that lags. Fix: git remote set-head <remote> -a, or git -C $primary pull --ff-only"
      fi
      unwired=$((unwired+1))
      return
    fi
  fi
  if [ -n "$bad" ]; then
    echo "UNWIRED  skill     — the installed engine differs from tracked in:${bad}; this session is running a different engine than this repo ships. Fix: $fix"
    unwired=$((unwired+1))
    return
  fi
  echo "ok       skill     — the installed /session-kickoff engine matches tracked"
}

# --- Check T: local branches that still owe a backlog relocation (TOOL-dDerivedDocket-13) ---------
# REPORT-ONLY, ALWAYS. `note`, never `UNWIRED`: `unwired` is what this script's last line turns into
# its exit code and `.unattended.conf` makes `--check` an unattended run's precondition, so redding
# here would refuse every run on this node for a branch somebody else owns. A straggler is a normal
# state of a transition, and a gate that reds on a normal state is a gate that gets bypassed.
#
# WHY EVERY SESSION TREE AND NOT THE PRIMARY ONE. The ref set is repository-wide, and this project's
# sessions routinely open in a linked worktree — a primary-tree-only step would reach almost none of
# them. The inventory is the relocation engine's `--stragglers --local`, which is its one narrowing
# walk over `refs/heads` and nothing else.
#
# `hooks own-tree` IS THE LOAD-BEARING HALF. A straggler checked out in a linked worktree whose
# effective `core.hooksPath` resolves INSIDE that worktree runs its own pre-flip hook files, so the
# commit, rebase and push refusals never fire there at all. This note, the drift signal and the
# merge bar's transition audit are the only layers that reach it, and a reader who does not know
# that will read the absence of a refusal as an absence of a problem.
#
# EVERY PATH IS DERIVED. This file ships verbatim, so the kit directory and the engine's basename
# are VALUES joined to `KIT_REL` at run time rather than a spelled path that resolves to nothing at
# another prefix.
#
# WHAT THIS DOES NOT CHECK: it does not decide whether a row change is accounted — it prints the
# engine's count and names the refs. It reads `refs/heads` only, so a straggler that exists on
# another node and not here is invisible to it; the drift-audit signal walks the remote-tracking
# refs for exactly that reason.
check_backlog_stragglers() {
  local conf mode kit eng path py out rc refs ref names="" wt wtabs hp eff mark
  first_of .memory-tree.conf >/dev/null; conf=$_first_of
  if [ -z "$conf" ]; then
    echo "skip     straggler — no .memory-tree.conf here, so this repo declares no backlog mode"
    return
  fi
  # READ IN THE FILE'S OWN LANGUAGE, as check M above reads FAMILIES: the conf is a shell file the
  # hygiene gate SOURCES, so a subshell source is the kit's reader and not a second one. The pipeline
  # this replaces kept `BACKLOG_MODE=builds   # note` as `builds   # note` and read
  # `export BACKLOG_MODE=builds` as nothing, and skipped a flipped tree as not flipped
  # (closing diff review round 1, F6). A trailing CR is dropped as the kit's python parser drops it;
  # the conf is pinned LF, so that only matters in a working copy that smudged it anyway.
  mode=$( . "./$conf" >/dev/null 2>&1; printf '%s' "${BACKLOG_MODE:-}" )
  mode=${mode%$'\r'}
  if [ "$mode" != builds ]; then
    echo "skip     straggler — BACKLOG_MODE is not 'builds' here, so no branch can be a straggler yet"
    return
  fi
  kit=memory-tree; eng=migrate_backlog.py
  # THE RECEIPT RUNG FIRST, as in every other arm that finds a kit file (TOOL-aRepatriatedFork-19):
  # the two probes after it are guesses about gov's layout, and an adopter that homed the kit where
  # neither spells it read `not installed` over an installed kit (merge-2 skeptic F4).
  first_of "$(resolve_receipt_path "$kit" "$eng")" "${KIT_REL:+$KIT_REL/}$kit/$eng" "$kit/$eng" >/dev/null; path=$_first_of
  if [ -z "$path" ]; then
    local miss; miss=$(derive_receipt_miss "$kit" "$eng")
    # The default reason sits in its own assignment: an apostrophe inside `${miss:-…}` within double
    # quotes opens a quote bash never closes.
    [ -n "$miss" ] || miss="the memory-tree kit's $eng is not installed here, so no inventory ran"
    echo "skip     straggler — $miss"
    return
  fi
  # The launcher resolved once at the top (`PY_OK`, TOOL-aBriskPreflight-2 S4), not RUN again here.
  if [ -z "${PY_OK:-}" ]; then
    echo "note     straggler — no usable python launcher resolved, so the straggler inventory did NOT run and this line is not an all-clear"
    return
  fi
  py=$PY
  # BOUNDED. The walk is one process per ref pair plus a delta per candidate, and this runs at
  # SessionStart: a repository with hundreds of refs must cost a bounded wait, not an unbounded one.
  # A bound that fires is announced, because a silent timeout is a clean-looking zero.
  if command -v timeout >/dev/null 2>&1; then
    out=$(timeout 60 "$py" "$path" --stragglers --local --tsv 2>/dev/null); rc=$?
  else
    out=$("$py" "$path" --stragglers --local --tsv 2>/dev/null); rc=$?
  fi
  if [ "$rc" != 0 ]; then
    echo "note     straggler — the straggler inventory exited $rc and reported nothing usable, so this line is not an all-clear"
    return
  fi
  refs=$(printf '%s\n' "$out" | awk -F'\t' '$1=="straggler"{print $2}')
  for ref in $refs; do
    mark=""
    wt=$(git worktree list --porcelain 2>/dev/null |
         awk -v want="$ref" '/^worktree /{p=substr($0,10)} /^branch /{if (substr($0,8)==want) print p}')
    if [ -n "$wt" ]; then
      wtabs=$(abspath "$wt")
      hp=$(git -C "$wt" config --get core.hooksPath 2>/dev/null || true)
      eff=""
      if [ -n "$hp" ]; then
        case "$hp" in
          /*|[A-Za-z]:[\\/]*) eff=$(abspath "$hp") ;;
          *)                  eff=$(abspath "$wt/$hp") ;;
        esac
      fi
      if [ -z "$eff" ] || [ -z "$wtabs" ]; then
        mark=" (hooks own-tree)"
      else
        case "$eff" in "$wtabs"|"$wtabs"/*) mark=" (hooks own-tree)" ;; esac
      fi
    fi
    names="$names $ref$mark ·"
  done
  if [ -n "$names" ]; then
    # THE MARK IS NOT IN THIS PROSE, deliberately. A sentence that always carries the marker's own
    # words makes any arm grepping for it pass over a run where nothing was marked — the same
    # could-not-fail shape the charter's [class] practice names, one level up from the code.
    echo "note     straggler —${names% ·} still edit the authored backlog shards and owe a relocation before they merge; a marked branch runs its own pre-flip hook files, so only this note, the drift signal and the merge bar reach it. Detail: $py $path --stragglers"
  else
    echo "ok       straggler — no local branch still owes a backlog relocation"
  fi
}

check_hooks
check_packs
check_spawn_guard
check_scratch_guard
check_spec_audit_optin
check_recall_opened
check_card
check_guards
check_routed
check_roles
check_merge_rows
check_merge_ours
check_ssh_keepalive
check_eol
check_skill_install
check_backlog_stragglers

[ "$MODE" = session ] && exit 0
[ "$unwired" = 0 ] && exit 0 || exit 1
