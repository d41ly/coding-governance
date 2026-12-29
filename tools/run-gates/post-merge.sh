#!/usr/bin/env bash
# post-merge.sh — the full bar on a LANDED sha, and its verdict published as a remote ref
# (TOOL-aFrugalTurnstile-6, design D7).
#
#   bash <this kit>/post-merge.sh <sha> [--remote <name>] [--owner <python> <tether.py>]
#   bash <this kit>/post-merge.sh --publish <sha> [--remote <name>] [--verdict GREEN|RED [--run-id <id>] [--source <s>]]
#
# Exit 0 is a green whose publication completed, 1 is a red or any verdict whose publication failed,
# and 2 is a refusal before any bar ran, or a bar whose scratch worktree's HEAD moved under it.
#
# WHAT IT DOES. It makes a detached scratch worktree of <sha> at `<common-dir>/gate-pm.<pid>`, runs
# the bar that <sha> declares (`GOV_GATE_CMD` in `.githooks/gate-env.sh` as committed there, else
# the `GATE_CMD` `.unattended.conf` declares there when it is not this kit's runner, else this kit's
# runner: the pre-push hook's default, TOOL-cFencedWalk-2) with `GATE_FULL=1` through this kit's own
# `run-gates.sh --hold`, so it queues on the host turnstile like any bar, and publishes: a RED pushes `<sha>:refs/gov/bar-red` when that ref
# is absent or an ancestor of <sha>; a GREEN deletes the ref when it names <sha> or an ancestor of it.
# Every push is leased on the sha it observed, so a ref that moved in between is a lost race, never
# an overwrite. It keeps the last verdict in `<common-dir>/gate-post-merge` and copies the bar's run
# record to `<common-dir>/gate-run/<run id>/` before the worktree goes. The verdict per tree is the
# runner's own record, `<common-dir>/gate-verdict/<tree hash>`, which the bar's runner writes from the
# scratch worktree into the one common dir (TOOL-dWitnessedBar-4 S4); this script writes none.
#
# THE VERDICT PER SHA (DEPL-dShippedRelease-13 S1). `gate-post-merge` holds one verdict and a later landing
# replaces it, so every exit that has resolved <sha> also writes the record `render_core_verdict` renders, to the
# file `<common-dir>/gate-post-merge.d/<sha>` and then to `refs/gov/core-verdict/<sha>` on the remote, one more
# commit on that ref per write. Its `verdict` and its `published` are two facts and two keys: a RED whose
# publication failed reads as both. The record door scans the ref write and judges no writer of it, so the text is
# a claim, as a landing record is. A refusal met before the bar's declaration is read, and a tree with no memory-tree
# kit to wire the door from, leave the file alone, and one line says so.
#
# `--publish` runs that publication and that write with no bar (S2): the verdict from `--verdict`, else from the
# file, and with neither it refuses. It is what a second try of a failed publication calls, and a verdict read from
# a remote backend, so `refs/gov/bar-red` has one publisher. Its refusals write no record: they judged nothing, and
# would replace the verdict they were asked to publish. Nor does it touch `gate-post-merge`.
#
# `--owner` names a python and the process-monitor kit's tether.py, both files, as the lander resolved
# them: with it this script registers itself as a DETACHED owner, so its bar outlives the session that
# landed and is ended if this shell dies first (TOOL-aTetheredBrood-5 S4). An argument and not a
# variable, since the scrub below exists so that the environment chooses no program. Without it, as by
# hand or under remote CI, nothing is registered.
#
# WHAT THIS DOES NOT CHECK: it grades the tree at `<sha>` alone, never the push that landed it; it
# trusts this clone's remote-tracking ref for "landed"; it applies three keys of the gate-env file
# and no other assignment in it, and `GATE_CMD` alone of `.unattended.conf`; it retries no publication; and two runs racing on the ref are serialised by
# the lease, never ordered by when their shas landed, so a red that finishes after a descendant's
# green is still published and binds until the next green that descends from it.
set -u

# ---- the scrub (spec §4 "The scrub"), before any git call reads the environment -------------------
# `GIT_DIR` and its family first: under a hook they point git at the caller's repository. The bar's
# interpreter and its command come from the tree at <sha>, never from here; the arm seams and the
# reuse mode would let the caller choose a verdict; an inherited holder nonce would skip the queue.
# `GATE_REUSE_LINEAGE` is a reuse mode too, and the one this bar's `GATE_FULL` would switch on
# (TOOL-aSparedSpawn-33 S7). `GATE_SELFTESTS` and `GATE_TURNSTILE_DIR` stay honoured: the first is the
# owner's switch, the second moves the queue and never a verdict. Every knob the pre-push hook scrubs or
# clears for a bar is here too (TOOL-dWitnessedBar-60 S2): an inherited `GATE_SELECTION` would hold legs
# in a bar this records as green, and an inherited `GATE_BASE_FROM` would skip a scoped bar's verdict.
PM_SCRUB="GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
  GIT_COMMON_DIR GIT_NAMESPACE GIT_PREFIX GOV_GATE_CMD GOV_GATE_CMD_TEST GOV_PYTHON GATE_LEGS GATE_REUSE
  GATE_REUSE_LINEAGE GATE_BASE GATE_DOCS_BASE GATE_PUSH_BASE GATE_ATTRIBUTE GATE_SPAWN_CMD GATE_SPAWN_FLOOR
  GATE_VERDICT_FAULT GATE_RUN_ID GATE_TURNSTILE_HOLDER GATE_BASE_FROM GATE_SELECTION GATE_REGEN_CHECK
  GATE_REUSE_PUSH GATE_REUSE_DIGEST_ENV GATE_REUSE_SAMPLE GATE_REUSE_DAY"
PM_DROPPED=""
for _k in $PM_SCRUB $(compgen -e); do
  case "$_k" in
    *_PY|GATE_INHERITED_RED_MAX_AGE|GATE_VERDICT_BLOCKS) ;;
    *) case " ${PM_SCRUB//$'\n'/ } " in *" $_k "*) ;; *) continue ;; esac ;;
  esac
  if [ -n "${!_k+x}" ]; then
    case " $PM_DROPPED " in *" $_k "*) ;; *) PM_DROPPED="$PM_DROPPED $_k" ;; esac
  fi
  unset "$_k"
done
[ -z "$PM_DROPPED" ] || echo "post-merge: not honoured from the environment:$PM_DROPPED"

PM_USAGE="post-merge: usage: post-merge.sh <sha> [--remote <name>] [--owner <python> <tether.py>], or --publish <sha> [--remote <name>] [--verdict GREEN|RED [--run-id <id>] [--source post-merge|remote-ci]]"
CDIR=""; SHA=""; RUN_ID=""; REMOTE=""; WT=""; PM_PUBLISH=""; PM_SOURCE=post-merge

write_post_merge_record() { # verdict · published · why -> <common-dir>/gate-post-merge, tmp then rename
  [ -n "$CDIR" ] || return 0
  local why=${3//[$'\t\n\r']/ } t
  # The temp's name is unknown until the write creates it (TOOL-dRedressedBar-24): `mktemp -u` names
  # it and creates nothing, so the `>` below is the open that makes it. One fork, once per bar.
  t=$(mktemp -u "$CDIR/gate-post-merge.XXXXXXXX" 2>/dev/null)
  { printf 'sha\t%s\nverdict\t%s\nrun_id\t%s\npublished\t%s\nwhy\t%s\nremote\t%s\nstamped\t%s\n' \
      "$SHA" "$1" "$RUN_ID" "$2" "$why" "$REMOTE" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
      > "$t" && mv -f "$t" "$CDIR/gate-post-merge"; } 2>/dev/null \
    || { [ -z "$t" ] || rm -f "$t" 2>/dev/null; echo "post-merge: $CDIR/gate-post-merge could not be written"; }
}

# One text for the file and the ref, so one reader parses both. An empty value reads `-`; a control character in
# one becomes a space, so no value writes a second line. The node is `GOV_NODE`, never the machine's name.
render_core_verdict() { # verdict · published · why -> the record's text
  local why=${3//[[:cntrl:]]/ }
  printf 'gov-core-verdict %s\n\nsha: %s\nverdict: %s\npublished: %s\nwhy: %s\nrun_id: %s\nsource: %s\nnode: %s\nstamped: %s\n' \
    "$SHA" "$SHA" "$1" "$2" "${why:--}" "${RUN_ID:--}" "$PM_SOURCE" "${GOV_NODE:--}" "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
# The record written to both places. The file goes first, so a ref write that fails leaves it.
write_core_verdict() { # verdict · published · why -> 0 always: the file, then the ref; one line for each not written
  [ -n "$CDIR" ] && [ -n "$SHA" ] || return 0
  local d="$CDIR/gate-post-merge.d" text t=""
  text=$(render_core_verdict "$@")
  { mkdir -p "$d" && t=$(mktemp -u "$d/$SHA.XXXXXXXX") && printf '%s\n' "$text" >"$t" && mv -f "$t" "$d/$SHA"; } 2>/dev/null \
    || { [ -z "$t" ] || rm -f "$t" 2>/dev/null; echo "post-merge: $d/$SHA could not be written"; }
  # A refusal above the ref's writer, further down, finds no writer to call.
  PM_CORE_WHY="refused before the ref could be written"
  if [ -z "$REMOTE" ] || ! declare -F write_core_ref >/dev/null || ! write_core_ref "$text"; then
    echo "post-merge: core verdict of ${SHA:0:8} is in this clone alone — $PM_CORE_WHY"
  fi
  return 0
}

write_refusal() { # why · [usage] -> the REFUSING line, the REFUSED records but under --publish, exit 2
  echo "post-merge: REFUSING — $1"
  [ -z "${2:-}" ] || echo "$PM_USAGE"
  [ -z "$PM_PUBLISH" ] || exit 2
  write_post_merge_record REFUSED none "$1"
  write_core_verdict REFUSED none "$1"
  exit 2
}

# ---- 1. the arguments, the work tree, the common dir and this kit's own directory -----------------
PM_ARG=""; PM_REMOTE_SET=""; PM_OWNER_PY=""; PM_OWNER_KIT=""; PM_VERDICT=""; PM_PUB_FLAGS=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --remote)
      [ "$#" -ge 2 ] && [ -n "$2" ] || { PM_BAD="--remote needs a name"; break; }
      GOV_REMOTE=$2; PM_REMOTE_SET=1; shift 2 ;;
    --owner)
      [ "$#" -ge 3 ] || { PM_BAD="--owner needs a python and a tether.py"; break; }
      PM_OWNER_PY=$2; PM_OWNER_KIT=$3; shift 3 ;;
    --publish) PM_PUBLISH=1; shift ;;
    --verdict)
      case "${2:-}" in GREEN|RED) ;; *) PM_BAD="--verdict is GREEN or RED"; break ;; esac
      PM_VERDICT=$2; PM_PUB_FLAGS=1; shift 2 ;;
    --run-id)
      case "${2:-}" in ''|*[!A-Za-z0-9._:-]*) PM_BAD="--run-id is one token of letters, digits and ._:-"; break ;; esac
      RUN_ID=$2; PM_PUB_FLAGS=1; shift 2 ;;
    --source)
      case "${2:-}" in post-merge|remote-ci) ;; *) PM_BAD="--source is post-merge or remote-ci"; break ;; esac
      PM_SOURCE=$2; PM_PUB_FLAGS=1; shift 2 ;;
    -*) PM_BAD="unknown option $1"; break ;;
    *) if [ -n "$PM_ARG" ]; then PM_BAD="one <sha> only, and $1 is a second"; break; fi
       PM_ARG=$1; shift ;;
  esac
done
[ -n "$PM_REMOTE_SET" ] && export GOV_REMOTE
if [ -z "${PM_BAD:-}" ] && [ -n "$PM_PUB_FLAGS" ]; then
  [ -n "$PM_PUBLISH" ] || PM_BAD="--verdict, --run-id and --source are --publish's"
  [ -n "$PM_VERDICT" ] || PM_BAD="--run-id and --source go with --verdict"
fi
TOP=$(git rev-parse --show-toplevel 2>/dev/null) || TOP=""
[ -n "$TOP" ] && CDIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || CDIR=""
[ -z "${PM_BAD:-}" ] || write_refusal "$PM_BAD" usage
[ -n "$PM_ARG" ] || write_refusal "no <sha> was named" usage
[ -n "$TOP" ] || write_refusal "not inside a git work tree"
[ -n "$CDIR" ] || write_refusal "the git common dir of $TOP does not resolve"
cd "$TOP" || write_refusal "cannot enter $TOP"
SHA=$(git rev-parse -q --verify "$PM_ARG^{commit}" 2>/dev/null) || SHA=""
[ -n "$SHA" ] || write_refusal "$PM_ARG names no commit in this repository" usage
KITDIR=$(cd "$(dirname "$0")" 2>/dev/null && pwd) || KITDIR=""
[ -n "$KITDIR" ] && [ -f "$KITDIR/run-gates.sh" ] || write_refusal "this kit's runner is not beside $0"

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
KIT_REL=$(derive_self_rel "$KITDIR") || write_refusal "$KITDIR is not inside a git repository"

# ---- 2. the remote, by the lander's ladder, and "landed" ------------------------------------------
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
resolve_remote_sh || write_refusal "$RR_WHY"
[ -n "$RR_REMOTE" ] || write_refusal "this repository has no remote, so nothing names where a verdict is published"
REMOTE=$RR_REMOTE
[ -n "$RR_BRANCH" ] || write_refusal "$REMOTE names no default branch here; fix once: git remote set-head $REMOTE -a"
PM_LANDED="refs/remotes/$REMOTE/$RR_BRANCH"
git rev-parse -q --verify "$PM_LANDED^{commit}" >/dev/null 2>&1 \
  || write_refusal "$PM_LANDED does not resolve in this clone; fetch $REMOTE first"
# THE SAFETY HALF (S1): a green on an unlanded sha descending from a red would clear the red before
# the fix reached the default branch.
git merge-base --is-ancestor "$SHA" "$PM_LANDED" 2>/dev/null \
  || write_refusal "${SHA:0:8} is not on $REMOTE/$RR_BRANCH as this clone last fetched it, so it has not landed"

# ---- 3. the bar, read at <sha> and never sourced ---------------------------------------------------
# >>> read_declared_gate_cmd -- canonical copy: .githooks/pre-push; the run-gates kit's post-merge.sh carries it byte-identical (gated)
# read_declared_gate_cmd <conf text> — the GATE_CMD a `.unattended.conf` declares, PARSED and never
# sourced (TOOL-cFencedWalk-7). Sets DG_CMD to the last `GATE_CMD=` value, empty when none is
# declared, and returns 0; or sets DG_WHY naming the line and returns 1. The unattended driver SOURCES
# this file, so a conf is admitted only where the two must agree (TOOL-cFencedWalk-10): every line that
# is neither blank nor a comment is ONE column-0 assignment of a value sourcing reads literally, which is
# a double-quoted string with no `$`, backtick, backslash or `"` inside, a single-quoted string, or one
# unquoted word, then at most a comment. Whatever key a line sets, any other line refuses: an `if`, a
# heredoc, a continuation or an `eval` can move GATE_CMD with no line this reader could tell it by.
read_declared_gate_cmd() {
  local line v re='^([A-Za-z_][A-Za-z0-9_]*)=("[^"$`\\]*"|'"'[^']*'"'|[A-Za-z0-9_./:,@%+=-]*)([[:space:]]+#.*|[[:space:]]*)$'
  DG_CMD=""; DG_WHY=""
  while IFS= read -r line || [ -n "$line" ]; do
    line=${line%$'\r'}
    [[ "$line" =~ ^[[:space:]]*(#|$) ]] && continue
    if ! [[ "$line" =~ $re ]]; then
      DG_WHY="a line of .unattended.conf is in a shape this reader does not apply: $line"; return 1
    fi
    [ "${BASH_REMATCH[1]}" = GATE_CMD ] || continue
    v=${BASH_REMATCH[2]}
    case "$v" in \"*|\'*) v=${v:1:${#v}-2} ;; esac
    DG_CMD=$v
  done <<< "$1"
  return 0
}
# <<< read_declared_gate_cmd
# read_policy_key is the hook's, byte for byte: the hook ships verbatim and sources no kit.
read_policy_key() { # file text · key -> the LAST `<key>=` line's value, cleaned; nothing when none assigns it
  local line v="" hit=""
  while IFS= read -r line || [ -n "$line" ]; do
    line=${line%$'\r'}
    case "$line" in "$2="*) v=${line#"$2="}; hit=1 ;; esac
  done <<< "$1"
  [ -n "$hit" ] || return 0
  v=${v%%[[:space:]]#*}
  while [ "${v% }" != "$v" ] || [ "${v%$'\t'}" != "$v" ]; do v=${v%?}; done
  while [ "${v# }" != "$v" ]; do v=${v# }; done
  case "$v" in
    \"*\") v=${v#\"}; v=${v%\"} ;;
    \'*\') v=${v#\'}; v=${v%\'} ;;
  esac
  printf '%s' "$v"
}

check_bar_value() { # bar command · sha -> rc 0, or rc 1 with PM_WHY; the executing word is the hook's: word 1, or word 2 after bash or sh
  local -a w=()
  local prog
  PM_WHY=""
  read -ra w <<<"$1"
  prog=${w[0]-}
  case "$prog" in
    bash|sh)
      prog=${w[1]-}
      case "$prog" in -*|'') PM_WHY="the declared bar '$1' puts ${prog:-nothing} where its script must be"; return 1 ;; esac ;;
  esac
  if [ "$(git cat-file -t "$2:$prog" 2>/dev/null)" != blob ]; then
    PM_WHY="the declared bar '$1' executes $prog, which is not a path tracked at ${2:0:8}"; return 1
  fi
  return 0
}

# `--publish` runs no bar, so a declaration it cannot apply stops no publication.
if [ -z "$PM_PUBLISH" ]; then
  # The blob goes to a FILE and the shape loop reads the file: a loop fed by a command substitution can
  # block forever under MSYS (the shell-hygiene leg's class).
  PM_ENV_FILE=$(mktemp) || write_refusal "cannot create a scratch file for the gate-env read"
  git show "$SHA:.githooks/gate-env.sh" >"$PM_ENV_FILE" 2>/dev/null || : >"$PM_ENV_FILE"
  PM_ENV=$(<"$PM_ENV_FILE")
  # A line naming the key in any other shape is one the hook would SOURCE and this reader would miss.
  while IFS= read -r _l || [ -n "$_l" ]; do
    _l=${_l%$'\r'}
    case "$_l" in ''|'#'*|GOV_GATE_CMD=*) continue ;; esac
    [[ "$_l" =~ ^[[:space:]]*# ]] && continue
    if [[ "$_l" =~ (^|[^A-Za-z0-9_])GOV_GATE_CMD([^A-Za-z0-9_]|$) ]]; then
      rm -f "$PM_ENV_FILE"
      write_refusal "a line of .githooks/gate-env.sh at ${SHA:0:8} names GOV_GATE_CMD in a shape this reader does not apply: $_l"
    fi
  done <"$PM_ENV_FILE"
  rm -f "$PM_ENV_FILE"
  PM_DEFAULT_BAR="bash ${KIT_REL:+$KIT_REL/}run-gates.sh"
  BAR=$(read_policy_key "$PM_ENV" GOV_GATE_CMD)
  # THE DECLARED GATE_CMD IS THE DEFAULT, as at the pre-push hook (TOOL-cFencedWalk-2), read by the
  # hook's own parser, carried above byte-identical (TOOL-cFencedWalk-7): one reader, so the two cannot
  # choose different bars, and a shape it does not apply is a refusal on both sides.
  if [ -z "$BAR" ]; then
    read_declared_gate_cmd "$(git show "$SHA:.unattended.conf" 2>/dev/null)" || write_refusal "$DG_WHY (at ${SHA:0:8})"
    _v=$DG_CMD
    if [ -n "$_v" ] && [ "$_v" != "$PM_DEFAULT_BAR" ]; then
      BAR=$_v
      echo "post-merge: bar — no GOV_GATE_CMD at ${SHA:0:8}, so the bar is the GATE_CMD .unattended.conf declares there: '$BAR'"
    fi
  fi
  if [ -n "$BAR" ]; then
    check_bar_value "$BAR" "$SHA" || write_refusal "$PM_WHY"
  else
    BAR=$PM_DEFAULT_BAR
    git cat-file -e "$SHA:${KIT_REL:+$KIT_REL/}run-gates.sh" 2>/dev/null \
      || write_refusal "no bar is declared and the runner ${KIT_REL:+$KIT_REL/}run-gates.sh is absent at ${SHA:0:8}"
  fi
  case "$BAR" in *$'\t'*|*$'\n'*) write_refusal "the bar's command holds a tab or a newline" ;; esac
  _v=$(read_policy_key "$PM_ENV" GOV_PYTHON); [ -z "$_v" ] || export GOV_PYTHON="$_v"
  _v=$(read_policy_key "$PM_ENV" GATE_SELFTESTS); [ -z "$_v" ] || export GATE_SELFTESTS="$_v"
fi

# >>> launcher_owner_sh — canonical copy: launcher-owner.sh in gov's lib dir (byte-identical; gated)
# A LAUNCHER DECLARES ITSELF AN OWNER (TOOL-aTetheredBrood-5 S1): `write_launcher_owner` calls the
# process-monitor kit's `tether.py register`, which appends `<kind>:<pid>:<start>` to the inherited chain
# and prints it whole, and exports the answer as PROCMON_OWNERS, which every child inherits. The pid is
# the Windows one on Git Bash. It FAILS OPEN: a refusal, an answer of another shape or a hang leaves the
# environment as it was, prints one line and returns 0. It reads that one line of the answer, no more.
# WHAT IT DOES NOT CHECK: that the start it was told is this process's, or that a watcher was started.
write_launcher_owner() { # kind, python, tether.py, [--detached] -> 0 always; PROCMON_OWNERS exported when registered
  local out pid=$$ w="" el="[a-z][a-z-]*:[0-9]+:[0-9]+"
  local -a b=()
  { read -r w </proc/$$/winpid; } 2>/dev/null && [ -n "$w" ] && pid=$w
  type -P timeout >/dev/null && b=(timeout 30)
  out=$(${b[@]+"${b[@]}"} "$2" "$3" register --root "$PWD" --launcher "$1" --pid "$pid" "${@:4}" </dev/null 2>/dev/null) || out=""
  out=${out%$'\r'}
  if [[ $out =~ ^$el(\;$el)*$ && $out == *"$1:$pid:"* ]]; then export PROCMON_OWNERS=$out
  else echo "process-monitor: this $1 is not registered as an owner, so what it leaves behind is not cleaned up for it" >&2
  fi
  return 0
}
# <<< launcher_owner_sh
if [ -f "$PM_OWNER_PY" ] && [ -f "$PM_OWNER_KIT" ]; then
  write_launcher_owner post-merge "$PM_OWNER_PY" "$PM_OWNER_KIT" --detached
fi

# ---- the bounded network call (observe_remote's shape and constants, from the unattended driver) --
PM_BOUND=60; PM_CONNECT_BOUND=20; PM_LOWSPEED_BYTES=1000
PM_BOUND_LIVE=1
timeout -k 1s 10 true >/dev/null 2>&1 || {
  PM_BOUND_LIVE=0
  echo "post-merge: NOTE — no working \`timeout -k\` on this host, so the ${PM_BOUND}s wall clock on each network call is inert"
}
run_remote() { # <outfile> · <git args…> -> rc (124 = the wall fired); output to a FILE, never a pipe
  local out=$1; shift
  local -a pre=()
  [ "$PM_BOUND_LIVE" = 1 ] && pre=(timeout -k 5s "$PM_BOUND")
  "${pre[@]}" env GIT_TERMINAL_PROMPT=0 \
      "GIT_SSH_COMMAND=ssh -o ConnectTimeout=$PM_CONNECT_BOUND -o BatchMode=yes" \
    git -c credential.interactive=never \
        -c "http.lowSpeedLimit=$PM_LOWSPEED_BYTES" -c "http.lowSpeedTime=$PM_BOUND" \
        "$@" >"$out" 2>/dev/null
}

PM_RED_REF=refs/gov/bar-red
read_remote_red() { # -> rc 0 with PM_RED_STATE present|absent and PM_RED_SHA; rc 1 with PM_WHY
  local f rc
  PM_RED_STATE=""; PM_RED_SHA=""; PM_WHY=""
  f=$(mktemp) || { PM_WHY="cannot create a scratch file to bound the read"; return 1; }
  run_remote "$f" ls-remote --exit-code "$REMOTE" "$PM_RED_REF"; rc=$?
  case "$rc" in
    0) PM_RED_STATE=present; read -r PM_RED_SHA _ <"$f" ;;
    2) PM_RED_STATE=absent ;;
    124) PM_WHY="the read of $PM_RED_REF was killed by this script's own ${PM_BOUND}s bound" ;;
    *) PM_WHY="git ls-remote $REMOTE $PM_RED_REF exited $rc" ;;
  esac
  rm -f "$f"
  [ "$PM_RED_STATE" = absent ] && return 0
  [ "$PM_RED_STATE" = present ] && [ -n "$PM_RED_SHA" ] && return 0
  [ -n "$PM_WHY" ] || PM_WHY="git ls-remote printed no sha for $PM_RED_REF"
  PM_RED_STATE=""
  return 1
}

# >>> gov_ref_sh — canonical copy: gov-ref.sh in gov's lib dir (byte-identical; gated)
# I1 AND I2, ONE WRITER FOR EVERY GOVERNANCE REF (TOOL-dPlacedRequest-11): a run claim, the bar-red
# ref and every later register, request and card ref are written here, never by a hand copy.
# `build_gov_commit` builds the commit over the empty tree under the fixed `gov-claim` identity,
# parented on the tip its caller read, so `git log <ref>` on the remote lists every write in order; a
# create, whose tip read is empty, is the one parentless commit. It prints nothing and returns 1 when
# git cannot build it. `write_gov_ref` pushes `--porcelain --force-with-lease=<ref>:<expected>`, the
# expected sha EMPTY for a create, and the porcelain line whose second field ends in `:<ref>` decides,
# never the exit alone: `!` with a lost wording is 1, LOST; any other `!`, no status line, or the bound
# firing (124) is 2, NOT COMPLETED; any other flag is 0. The cause is in GOVREF_WHY. THE LOST WORDINGS are
# this git's own `(stale info)` and `(fetch first)`, and a remote's whose ref moved between its check and
# its write: `(incorrect old value provided)`, `is at <sha> but expected <sha>` and, for a ref deleted there,
# `(reference does not exist)` or `reference is missing but expected <sha>`. `(reference already exists)`
# STAYS 2, although a create can lose so: git 2.54 also gives a lock file another process holds those
# words, on an update as on a create, so only a caller's second read of the ref tells the two apart.
# An EMPTY source returns 2 `no source` and pushes nothing, so a failed build captured as
# `c=$(build_gov_commit …)` is never a deletion; `remove_gov_ref` is the one deletion form, its
# expected sha non-empty, and it reaches the same push and porcelain read through `write_gov_ref`,
# which admits an empty source only when `remove_gov_ref` is its caller. NO CLAIM REF IS PRUNED
# (TOOL-dTotalRecall-3 S5): `remove_gov_ref` returns 2 for any ref under `refs/gov/claims/`, a slug's
# claim and an ask family's counter, naming the rule in GOVREF_WHY, before it reaches the push.
# THE CALLER SETS THREE NAMES: GOVREF_RUNNER, a function taking `<outfile> <git args…>` that runs git
# bounded and writes its stdout to the file; GOVREF_REMOTE, the remote NAME the push names, so the
# pre-push hook observes `<name>/HEAD`; GOVREF_GITDIR, the git dir whose `pre-push-refusal` a hook
# writes, empty to read no token.
# NO REFUSAL TOKEN IS THIS PUSH'S CAUSE. The refusal file is one per git dir and nothing here removes
# it, so another push from the same git dir can write it while this call runs: a token newer than the
# stamp this call created just before its push is appended on rc 2 as an ADVISORY only. The
# `default-branch` hint comes from this call's own read: rc 2 and no `refs/remotes/<name>/HEAD`.
# The stamp is a scratch file of its own, never the push's output file, which git writes after the
# hook ran and so would read every token as stale.
# THE ONE SUCCESS EXIT JOINS THE FEED (TOOL-dPlacedRequest-13 S3): it calls `write_feed_success` from
# the `gov_feed_sh` block every carrier of this one carries beside it (TOOL-dPlacedRequest-34 S5), which
# sets this node's cache ref `refs/gov/remote/<tail>` to what it wrote, or clears it on a deletion, and
# appends the event. A lost or uncompleted write appends nothing. A CHAIN'S LOWER COMMITS
# (KICK-dKeptSession-63 S16): a caller that built several commits and lands them in this one write
# names those below the source as trailing arguments, oldest first, and on rc 0 each is appended with
# `add_feed_event` in the order given before the source's own event, so this node's feed holds a first
# sighting of every commit the write landed. Nothing is walked: a caller naming none appends the one
# event, whatever history lies under its source.
# THE DOOR (TOOL-dWellOiledMachine-58 S2, -992 S3): before the push of EVERY ref under `refs/gov/` but
# one, `"${GOVREF_DOOR[@]}" <ref> <expected> <src>` runs, the caller's array naming the record door,
# which judges the writer where its namespace has a writer rule and scans every payload; its exit 1 or 2
# returns 2 with GOVREF_WHY its last stdout line, pushing nothing, and an empty array refuses `door — not
# wired`. Its stderr is the caller's, so the owner's terminal reaches it. THE ONE EXEMPT ROW is
# `refs/gov/bar-red`: the post-merge hook writes it from no session, and its payload is the bar's own
# verdict fields.
# WHAT THIS DOES NOT CHECK: a token written in the stamp's own filesystem tick reads as stale and is
# omitted; a token another push wrote during this call reads as fresh and is printed beside this
# push's own cause, never as it.
build_gov_commit() { # tip read or empty · message -> prints the commit; rc 1 when git cannot build it
  local t c
  local -a p=()
  [ -z "$1" ] || p=(-p "$1")
  t=$(git mktree </dev/null 2>/dev/null) && [ -n "$t" ] || return 1
  c=$(GIT_AUTHOR_NAME=gov-claim GIT_AUTHOR_EMAIL=gov-claim@invalid GIT_COMMITTER_NAME=gov-claim GIT_COMMITTER_EMAIL=gov-claim@invalid \
    git commit-tree "$t" "${p[@]}" -m "$2" 2>/dev/null) && [ -n "$c" ] || return 1
  printf '%s\n' "$c"
}
write_gov_ref() {    # ref · expected sha or empty · src · [lower commit ...] -> 0 written, 1 lost, 2 not completed; GOVREF_WHY
  local ref="$1" exp="$2" src="$3" s f rc l line rf="" tok="" hd="" lc
  GOVREF_WHY=""
  if [ -z "$src" ] && [ "${FUNCNAME[1]:-}" != remove_gov_ref ]; then GOVREF_WHY="no source"; return 2; fi
  case "$ref" in
    refs/gov/bar-red) ;;
    refs/gov/*)
      [ -n "${GOVREF_DOOR[0]:-}" ] || { GOVREF_WHY="door — not wired"; return 2; }
      if ! l=$("${GOVREF_DOOR[@]}" "$ref" "$exp" "$src"); then
        l=${l//$'\r'/}; GOVREF_WHY=${l##*$'\n'}; [ -n "$GOVREF_WHY" ] || GOVREF_WHY="door — refused · $ref · the door printed nothing"
        return 2
      fi ;;
  esac
  s=$(mktemp) || { GOVREF_WHY="cannot create a scratch file to bound the push"; return 2; }
  f=$(mktemp) || { rm -f "$s"; GOVREF_WHY="cannot create a scratch file to bound the push"; return 2; }
  "$GOVREF_RUNNER" "$f" push --porcelain "--force-with-lease=$ref:$exp" "$GOVREF_REMOTE" "$src:$ref" && rc=0 || rc=$?
  line=""
  while IFS= read -r l; do
    case "$l" in ?$'\t'*":$ref"$'\t'*) line=${l%$'\r'} ;; esac
  done <"$f"
  if [ "$rc" = 124 ]; then GOVREF_WHY="the push was killed by this kit's own bound"; rc=2
  elif [ -z "$line" ]; then GOVREF_WHY="git push exited $rc and printed no status line for $ref"; rc=2
  elif [ "${line:0:1}" != '!' ]; then rc=0
  else
    case "$line" in
      *"(stale info)"*|*"(fetch first)"*|*"(incorrect old value provided)"*|*": is at "*" but expected "*|\
      *"(reference does not exist)"*|*": reference is missing but expected "*)
        GOVREF_WHY="lost the race on the lease: ${line##*$'\t'}"; rc=1 ;;
      *) GOVREF_WHY="the push was refused: ${line##*$'\t'}"; rc=2 ;;
    esac
  fi
  if [ "$rc" = 2 ]; then
    [ -z "${GOVREF_GITDIR:-}" ] || rf="$GOVREF_GITDIR/pre-push-refusal"
    if [ -n "$rf" ] && [ "$rf" -nt "$s" ]; then
      { IFS= read -r tok <"$rf"; } 2>/dev/null || :; tok=${tok%%$'\t'*}
      GOVREF_WHY="$GOVREF_WHY · a pre-push refusal was recorded during this push: ${tok:-an empty refusal file}"
    fi
    hd=$(git symbolic-ref -q "refs/remotes/$GOVREF_REMOTE/HEAD" 2>/dev/null) || hd=""
    [ -n "$hd" ] || GOVREF_WHY="$GOVREF_WHY · default-branch · fix once: git remote set-head $GOVREF_REMOTE -a"
  fi
  rm -f "$s" "$f"
  [ "$rc" = 0 ] || return "$rc"
  for lc in "${@:4}"; do add_feed_event "$ref" "$lc"; done
  write_feed_success "$ref" "$src"
  return 0
}
remove_gov_ref() {   # ref · expected sha -> as write_gov_ref, pushing the ref's deletion
  GOVREF_WHY=""
  case "$1" in refs/gov/claims/*) GOVREF_WHY="a ref under refs/gov/claims/ is never deleted: a claim and a counter are append-only"; return 2 ;; esac
  [ -n "$2" ] || { GOVREF_WHY="no expected sha"; return 2; }
  write_gov_ref "$1" "$2" ""
}
# <<< gov_ref_sh
# >>> gov_feed_sh — canonical copy: gov-feed.sh in gov's lib dir (byte-identical; gated)
# THE NODE LOCKS (TOOL-dPlacedRequest-24): a node-local file two sessions of this node write, the
# feed's log and the offline queue's, is read and written only under a lock directory beside it in
# the common dir, taken through `write_dir_lock_wait` with the stem `node`, so a stale break appends
# `node-lock-broken` or `node-guard-cleared`. NODE_LOCK_BOUND is the seconds a node lock may hold,
# a pinned literal over every section it covers (TOOL-dPlacedRequest-49 S33): the feed append,
# `write_feed_lines`, for `add_feed_event` and for `add_record_events`, whose walk runs under the lock
# (TOOL-dTotalRecall-24); the queue's append, `add_gov_queue`, and its flush's two file passes,
# `write_gov_queue`, which pushes with no lock held; the offline write's hold through
# `write_gov_queue_hold`, from its read of the queue through its append, which builds the commit but
# never pushes; and `write_request_record`'s compare, copy and `.typed` append. The offline write's
# hold, measured once on node d on 2026-11-20 over the lease fixture: 1.412 s, PINNED. The longest is
# a node's first record walk, over gov's whole history to 55f322f29 (69,097 events), measured once on
# 2026-11-23 by TOOL-dTotalRecall-24's pass: 4.01 s, PINNED, under this bound.
NODE_LOCK_BOUND=10
# THE DIRECTORY LOCK (TOOL-aGraftedHelix-37), a factory (TOOL-aPiecewiseGrade-6), moved into this
# block (TOOL-dPlacedRequest-24) so every carrier holds the one definition. `write_dir_lock` takes the
# lock with `mkdir`, sets `_fl_mine=1` in the caller's shell, then writes the caller's token into
# `owner` and only then its deadline into `until` (TOOL-dPlacedRequest-49 S5), so a taken lock always
# carries the token `remove_dir_lock` matches, even where an abort stops the take. A lock it cannot
# make is broken only when `check_dir_lock_stale` reads it stale - a deadline already passed,
# or none and a directory older than two minutes - or the stale test a caller names in an optional
# fifth argument does, at both reads (TOOL-dWellOiledMachine-83), and only by the writer that takes the guard
# `<lock>.break` with `mkdir`. Holding the guard it re-reads the rule, breaks a lock still stale,
# makes it again and writes both files before it releases the guard; a re-read finding the lock live,
# or a re-make losing to a plain `mkdir`, releases the guard and reports busy. So no breaker removes
# a lock another breaker made. A guard older than one minute was left by a crash: the writer finding
# it removes it and reports busy, never taking it in the same call, and the next call breaks the
# lock. Each self-heal appends a health event, named from the caller's stem, once the guard is
# released. `write_dir_lock_wait` is the one retrying take: it calls `write_dir_lock` every 50 ms
# until it takes or its ceiling in seconds passes, read on the whole-second clock. `remove_dir_lock`
# clears the lock only while its `owner` reads the caller's token, the turnstile's nonce pattern, so
# a release never removes the fresh lock of a writer that broke it. `until` stays a bare epoch.
# WHAT THIS DOES NOT CHECK: removing an abandoned guard is itself unguarded, so two writers removing
# one at once while a third takes a fresh guard between them can admit two breakers; that needs a
# writer to die or stall for a minute inside the break, then four writers in one git dir in one
# window. An owner that outlives its recorded deadline (no runnable `timeout -k`) is breakable while
# it pushes, and its own release can land between a breaker's re-read and its removal. Both the
# deadline and the age are wall-clock reads, so a clock stepped forward breaks a live lock.
# A writer in another git dir takes another lock. Each event goes through the `health_log_sh` block
# every carrier holds beside this one (TOOL-dPlacedRequest-36), to `resolve_health_log` of `ROOT`
# where the driver sets it, so its spec-tokens lock in the sidecar dir logs to the repository's log,
# else of the lock's parent, which for a node lock is the common dir: no unset name under `set -u`.
# THE OWNER'S PROCESSES, read as data in the lock (TOOL-aPiecewiseGrade-6 S9). A holder may write one
# `pid.<role>` file per process with `write_dir_lock_pid`: the pid, its procfs start token or `-`, the
# writer's runtime as `$HOSTNAME:$OSTYPE`, and an optional end file, last because a path may carry a
# space. `check_dir_lock_stale` also reads a lock stale when it holds at least one such file and every
# one names a process gone: a digit pid, this runtime, `check_proc_gone` answering gone, and an end
# file that exists or whose directory is gone, or none recorded. An empty file, the pending `-`, a
# foreign runtime or a missing stamp reads live. A lock with no pid file keeps the deadline and age
# rule alone. The procfs read is `${PROCFS_ROOT:-/proc}`: the driver sets PROCFS_ROOT from its fixture
# seam, and a carrier with no driver reads `/proc`.
# WHAT THIS DOES NOT CHECK: two process tables printing one `$HOSTNAME:$OSTYPE`, such as two MSYS
# installs on one host, read each other's pids gone and can break a live lock; and a reused pid with
# no token reads live, so its lock waits for the deadline.
PT_TOKEN=""
read_proc_token() { # pid -> sets PT_TOKEN to its procfs start token, or `-` when procfs cannot say
  local _l="" _r
  local -a _f
  PT_TOKEN=-
  case "${1:-}" in ""|*[!0-9]*) return 0 ;; esac
  { IFS= read -r _l < "${PROCFS_ROOT:-/proc}/$1/stat" || [ -n "$_l" ]; } 2>/dev/null || return 0
  # EVERY FIELD AFTER THE LAST `)` IS NUMERIC OR ONE LETTER. The command name inside the parentheses
  # may carry spaces and parentheses of its own, so the split starts after it: field 3 is `_f[0]`.
  _r=${_l##*) }
  read -r -a _f <<<"$_r"
  [ "${#_f[@]}" -ge 20 ] || return 0
  case "${_f[19]}" in ""|*[!0-9]*) return 0 ;; esac
  PT_TOKEN=${_f[19]}
  return 0
}
# Is the RECORDED process still there? Dead, or its pid now carrying another start token, is gone.
check_proc_gone() { # pid · recorded token -> 0 when that process no longer exists
  kill -0 "$1" 2>/dev/null || return 0
  [ "${2:--}" != - ] || return 1
  read_proc_token "$1"
  [ "$PT_TOKEN" != - ] && [ "$PT_TOKEN" != "$2" ] && return 0
  return 1
}
check_dir_lock_stale() { # lock dir -> 0 when its deadline passed, or it has none and is older than two minutes, or every process it records is gone
  local lu="" f p t w e n=0; { read -r lu <"$1/until"; } 2>/dev/null || :
  case "$lu" in *[!0-9]*) lu="" ;; esac
  for f in "$1"/pid.*; do
    [ -f "$f" ] || continue
    p=""; t=""; w=""; e=""; { read -r p t w e <"$f"; } 2>/dev/null || :
    case "$p" in ""|*[!0-9]*) n=-1; break ;; esac
    [ "$w" = "${HOSTNAME:-}:${OSTYPE:-}" ] && check_proc_gone "$p" "$t" \
      && { [ -z "$e" ] || [ -e "$e" ] || [ ! -d "${e%/*}" ]; } || { n=-1; break; }
    n=$((n + 1))
  done
  [ "$n" -le 0 ] || return 0
  if [ -n "$lu" ]; then [ "$lu" -lt "$EPOCHSECONDS" ]; return; fi
  [ -n "$(find "$1" -maxdepth 0 -mmin +2 2>/dev/null)" ]
}
write_dir_lock_pid() { # lock dir · role · pid, or - for pending · end file, optional -> <lock>/pid.<role> written; always 0
  read_proc_token "$3"
  printf '%s %s %s %s\n' "$3" "$PT_TOKEN" "${HOSTNAME:-}:${OSTYPE:-}" "${4:-}" >"$1/pid.$2" 2>/dev/null || :
  return 0
}
write_dir_lock() { # lock dir · owner token · seconds it may hold · health-event stem · stale test, optional, else check_dir_lock_stale -> 0 taken, 1 busy
  local lk="$1" g="$1.break" broke="" st="${5:-check_dir_lock_stale}"
  if ! mkdir "$lk" 2>/dev/null; then
    "$st" "$lk" || return 1
    if ! mkdir "$g" 2>/dev/null; then
      if [ -n "$(find "$g" -maxdepth 0 -mmin +1 2>/dev/null)" ]; then
        rm -rf "$g"
        add_health_event "$(resolve_health_log "${ROOT:-${1%/*}}")" unattended "$4-guard-cleared" "$g"
      fi
      return 1
    fi
    if ! "$st" "$lk"; then rmdir "$g" 2>/dev/null; return 1; fi
    rm -rf "$lk"
    mkdir "$lk" 2>/dev/null || { rmdir "$g" 2>/dev/null; return 1; }
    broke=1
  fi
  _fl_mine=1
  printf '%s\n' "$2" >"$lk/owner" 2>/dev/null || :
  printf '%s\n' "$(( $EPOCHSECONDS + $3 ))" >"$lk/until" 2>/dev/null || :
  if [ -n "$broke" ]; then
    rmdir "$g" 2>/dev/null
    add_health_event "$(resolve_health_log "${ROOT:-${1%/*}}")" unattended "$4-lock-broken" "$lk"
  fi
  return 0
}
write_dir_lock_wait() { # lock dir · owner token · seconds it may hold · health-event stem · seconds to wait -> 0 taken, 1 busy
  local end=$(( EPOCHSECONDS + ${5:-0} ))
  until write_dir_lock "$1" "$2" "$3" "$4"; do
    [ "$EPOCHSECONDS" -lt "$end" ] || return 1
    sleep 0.05
  done
  return 0
}
remove_dir_lock() { # lock dir · owner token -> removes it only while its owner file reads that token
  local o=""; { read -r o <"$1/owner"; } 2>/dev/null || :
  [ -n "$2" ] && [ "$o" = "$2" ] && rm -rf "$1"
  return 0
}
# I4, THE CHANGE FEED (TOOL-dPlacedRequest-13): `<git-common-dir>/gov-feed.log`, node-local and never
# pushed, one LF-terminated line per governance ref write this node made or saw, six TAB fields:
# seq (a positive integer rising across refs), ref (the remote ref name), kind (the segment after
# `refs/gov/`), blob (the commit's tree, `-` on a deletion), commit (40 hex, 40 zeros on a deletion)
# and seen-utc (`2026-10-25T14:03:07Z`, this node's clock at the append). The key is ref, blob and
# commit. `write_gov_ref`'s success exit calls `write_feed_success`, which calls `add_feed_event`, so every
# writer joins by construction.
# APPENDING ONCE: under the feed's node lock (above, a 5 s wait) an event whose blob and commit
# equal the newest line of its ref appends nothing (TOOL-dPlacedRequest-27), so a retry appends nothing and a repeat with another
# event of the ref between, a second clear of `bar-red` say, appends again; `seq` is one more
# than the larger of the counter `gov-feed.seq` and the last all-digit first field of the log, so a
# lagging counter never repeats a `seq`; a last byte that is not LF is closed with one first, so a
# torn line stays for `check_feed` to name. A failure prints ONE `feed: NOTE -` line on stderr and
# returns 0, as the health log's appender does: the governance write already landed.
# THE CONTAINED APPEND (TOOL-dPlacedRequest-39): the clock test, the common dir and the git reads run
# in the caller's shell; the lock, the key check, the counter and the append run in a subshell, which
# `write_feed_lines` holds for both appenders since TOOL-dTotalRecall-24, whose
# `EXIT` trap is armed BEFORE the take (TOOL-dPlacedRequest-49 S6) and acts only once `write_dir_lock`
# has set `_fl_mine`, which the subshell empties first: it then releases the lock directory where its
# `owner` reads this call's token, and clears one with no `owner` only while no `gov-feed.lock.break`
# guard exists (TOOL-dPlacedRequest-52 S20); every other lock it leaves. A breaker in `write_dir_lock`
# holds that guard from before its `rm -rf` until after it writes `owner`, so a breaker's window is
# never cleared. So an abort anywhere after the `mkdir`, an unbound
# name under a carrier's `set -u`, a function no carrier defines or a failed write, ends the subshell
# alone: the append prints `feed: NOTE - <ref>: the append exited <rc>` and returns 0, and no lock is
# left for the next writer to wait out; a busy take, exit 3, finds the flag empty and leaves the
# holder's lock. The subshell sets no global a caller reads. WHAT THIS DOES NOT CHECK: the one window
# left is a third writer's own `mkdir`-to-`owner` window, after a peer broke this writer's lock and
# released it, which a holder that outlives NODE_LOCK_BOUND and a full peer cycle can find at its exit
# and clear; an abort after the line is written reads as a NOTE all the same.
# THE BASH FLOOR (TOOL-dPlacedRequest-37): a node lock's deadline reads `EPOCHSECONDS`, bash 5's,
# and this is the one take a carrier with no driver reaches, so where it is unset the append prints
# one `feed: NOTE -` line naming it and returns 0, before it touches the lock, the log or git.
# THE CACHE `refs/gov/remote/<tail>` mirrors `refs/gov/<tail>` on the remote: what this node fetched
# and, through `write_gov_ref`, what it wrote. `add_feed_sightings` appends, oldest first, the unseen
# first-parent chain of every cached ref whose tip is not the commit of the feed's newest line for
# that ref, stopping at that commit or at the first commit not authored `gov-claim`, appended as a
# lone event, so a ref another node set back to a commit an older line holds is sighted again.
# `derive_feed_events` is the same walk with no feed to stop at; `check_feed` holds a feed to it per
# ref git still holds (`missing`, `duplicate` for two consecutive events of one ref with one blob and
# commit, `extra` on a ref whose tip is a `gov-claim` commit, `order`, `torn`), and `write_feed`
# writes it as a fresh feed where none is present.
# GOVFEED_DIR names the common dir; unset, the first call resolves it once for the process.
# WHAT THIS DOES NOT CHECK: two breakers the guard's own blind spots (above) admit can both append, which
# gives two events one `seq` and loses none; `seq` and `seen-utc` are node-local and never compared; a
# ref's events from before a deletion of it are outside every chain git holds and are not compared;
# a retry made after another event of its ref landed appends again, an event that did happen.
# RECORD EVENTS, I17 (TOOL-dTotalRecall-24): every landed commit that touches a record joins the feed
# as one line per distinct key: `ref` the landed branch's remote name, `refs/heads/<default>`, `kind`
# `record`, `blob` the record file's blob at that commit (`-` where the file is absent after it) and
# `commit` the commit, so two files of one commit sharing a blob give one event. A record is any
# tracked path under MEMORY_ROOT, read by `read_record_root` from the top level's `.memory-tree.conf`,
# sourced in a subshell with MEMORY_ROOT unset first; none declared reads `memory`, and a value that is
# no plain relative path (a byte outside `A-Za-z0-9_./-`, a leading `/`, a `..` segment) is refused:
# the appender prints one `feed: NOTE -` line, the check `unread <ref> MEMORY_ROOT <value>`.
# `derive_record_events` is ONE `git log --reverse --topo-order --no-merges --raw --no-abbrev` over
# `<from>..<tip>`, a parent's events before its child's. `add_record_events`, which the lander calls
# on each landing's success, walks from the feed's newest `record` commit of the ref, read under the
# lock, so a landing another node made and this one only fetched joins too. THE SHARED CORE,
# `write_feed_lines`, is the one append path: under the node lock it runs the caller's row builder
# against the log, numbers its rows from one more than the larger of the counter and the log's last
# `seq`, closes a torn last byte, appends every row in one write and writes the counter once.
# `add_feed_event`'s builder is its append-once read, `derive_feed_row`; a record range's is
# `derive_record_rows`, which leaves out every row whose ref, blob and commit a `record` line already
# holds, so a merge landing, whose walk re-lists commits the start does not dominate, appends each key
# once (TOOL-dTotalRecall-115). `check_feed`'s record arm walks from every `record` commit of the ref
# any branch or remote-tracking branch reaches, and compares the keys that walk derives with the feed's
# keys as SETS, `missing` and `extra`, and prints `duplicate` for a key a second line holds.
# WHAT THIS DOES NOT CHECK: records outside MEMORY_ROOT; a landing pushed past the lander until a
# later landing's walk appends it; a planted line naming a side branch's commit, which makes that
# branch's record commits read `missing`.
# A staging name beside <dest> that nobody can know before it is written: <dest>.<SRANDOM twice>.tmp, or
# mktemp -u's where bash has no SRANDOM; 1 when neither names one. The run-gates runner carries the same line.
derive_temp_path() { if [ -n "${SRANDOM:-}" ]; then printf -v "$1" '%s.%s%s.tmp' "$2" "$SRANDOM" "$SRANDOM"; else printf -v "$1" '%s' "$(mktemp -u "$2.XXXXXXXX" 2>/dev/null)"; [ -n "${!1}" ]; fi; }
write_feed_lines() { # common dir · what the rows are, for a NOTE · row builder… -> the contained append's exit: 0, 3 the lock busy, 4 the builder refused, else aborted
  local d="$1" what="$2" tok rows text s=0 l n m now rc=0
  shift 2
  tok="$BASHPID.$RANDOM"
  ( _fl_mine=
    trap '[ -z "$_fl_mine" ] || { [ -s "$d/gov-feed.lock/owner" ] || [ -e "$d/gov-feed.lock.break" ] || rm -rf "$d/gov-feed.lock"; remove_dir_lock "$d/gov-feed.lock" "$tok"; }' EXIT
    write_dir_lock_wait "$d/gov-feed.lock" "$tok" "$NODE_LOCK_BOUND" node 5 || exit 3
    rows=$("$@" "$d/gov-feed.log") || exit 4
    [ -n "$rows" ] || exit 0
    if [ -f "$d/gov-feed.seq" ]; then { read -r s <"$d/gov-feed.seq"; } 2>/dev/null || :; fi
    s=${s%$'\r'}
    case "$s" in ""|*[!0-9]*) s=0 ;; esac
    l=0
    if [ -s "$d/gov-feed.log" ]; then
      l=$(awk -F'\t' '$1 ~ /^[0-9]+$/ { s = $1 } END { print s + 0 }' "$d/gov-feed.log" 2>/dev/null) || l=0
      case "$l" in ""|*[!0-9]*) l=0 ;; esac
      [ -z "$(tail -c1 "$d/gov-feed.log" 2>/dev/null)" ] || printf '\n' >>"$d/gov-feed.log"
    fi
    n=$(( (10#$s > 10#$l ? 10#$s : 10#$l) + 1 ))
    TZ=UTC printf -v now '%(%Y-%m-%dT%H:%M:%SZ)T' -1
    text=$(printf '%s\n' "$rows" | awk -v n="$n" -v now="$now" '{ sub(/\r$/, "") } NF { print n++ "\t" $0 "\t" now }') || exit 5
    m=${text##*$'\n'}; m=${m%%$'\t'*}
    if ! printf '%s\n' "$text" >>"$d/gov-feed.log" 2>/dev/null; then
      printf 'feed: NOTE - %s/gov-feed.log could not be written, so %s is not in the feed\n' "$d" "$what" >&2
    elif st=""; ! { derive_temp_path st "$d/gov-feed.seq" && printf '%s\n' "$m" >"$st" && mv -f "$st" "$d/gov-feed.seq"; } 2>/dev/null; then
      [ -z "$st" ] || rm -f "$st" 2>/dev/null
      printf 'feed: NOTE - %s/gov-feed.seq could not be written; the next append reads the log past it\n' "$d" >&2
    fi
    exit 0 ) || rc=$?
  return "$rc"
}
# The append-once read (TOOL-dPlacedRequest-27): nothing where the ref's newest line holds this key.
derive_feed_row() {  # ref · kind · blob · commit · feed log -> `ref TAB kind TAB blob TAB commit`, or nothing
  if [ -f "$5" ] && FEED_EV="$1"$'\t'"$3"$'\t'"$4" awk -F'\t' '
      BEGIN { split(ENVIRON["FEED_EV"], ev, "\t") }
      $2 == ev[1] { p = $4 "\t" $5 }
      END { exit !(p == ev[2] "\t" ev[3]) }' "$5" 2>/dev/null; then
    return 0
  fi
  printf '%s\t%s\t%s\t%s\n' "$1" "$2" "$3" "$4"
}
add_feed_event() {   # ref · commit, or empty for a deletion -> 0 always, the event appended once
  local ref="$1" c="${2:-}" d k t=- r rc=0
  [ -n "${EPOCHSECONDS:-}" ] || { printf 'feed: NOTE - no EPOCHSECONDS, bash 5 or later is required\n' >&2; return 0; }
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  d=${GOVFEED_DIR%$'\r'}
  [ -n "$d" ] || { printf 'feed: NOTE - no git common dir resolves here, so this write of %s is not in the feed\n' "$ref" >&2; return 0; }
  k=${ref#refs/gov/}; k=${k%%/*}
  if [ -z "$c" ]; then
    c=0000000000000000000000000000000000000000
  else
    r=$(git -c core.useReplaceRefs=false rev-parse "$c^{commit}" "$c^{tree}" 2>/dev/null) || r=""
    r=${r//$'\r'/}; c=${r%%$'\n'*}; t=${r#*$'\n'}
    [ "${#c}:${#t}" = 40:40 ] || c=""
    case "$c$t" in *[!0-9a-f]*|"") printf 'feed: NOTE - %s names no commit this clone holds, so the write is not in the feed\n' "$ref" >&2; return 0 ;; esac
  fi
  write_feed_lines "$d" "this write of $ref at $c" derive_feed_row "$ref" "$k" "$t" "$c" || rc=$?
  case "$rc" in
    0) [ ! -f "$d/gov/mirror.relay" ] || { mapfile -t r <"$d/gov/mirror.relay"; [ "${#r[@]}" = 0 ] || ("${r[@]}" </dev/null >/dev/null 2>&1 &); } ;;  # the memory mirror's relay, started detached where one is recorded (TOOL-dWellOiledMachine-44 S5)
    3) printf 'feed: NOTE - the feed lock in %s was held for 5s, so this write of %s at %s is not in the feed\n' "$d" "$ref" "$c" >&2 ;;
    *) printf 'feed: NOTE - %s: the append exited %s\n' "$ref" "$rc" >&2 ;;
  esac
  return 0
}
# THE ONE SUCCESS EXIT (TOOL-dPlacedRequest-34 S5): a governance write that landed sets this node's cache
# ref `refs/gov/remote/<tail>` to the commit it wrote, or clears it on a deletion, then appends the event,
# so the cache always names what this node last wrote or fetched. `write_gov_ref` calls it, and so does a
# carrier whose push is no `write_gov_ref` call, the lander's fenced beat (S6). A cache ref git cannot
# move prints ONE `feed: NOTE -` line and the event is appended all the same: the write already landed.
write_feed_success() { # ref · commit, or empty for a deletion -> 0 always; the cache ref set or cleared, the event appended
  if [ -n "${2:-}" ]; then git update-ref "refs/gov/remote/${1#refs/gov/}" "$2" 2>/dev/null
  else git update-ref -d "refs/gov/remote/${1#refs/gov/}" 2>/dev/null; fi \
    || printf 'feed: NOTE - the cache ref refs/gov/remote/%s was not set to this write\n' "${1#refs/gov/}" >&2
  add_feed_event "$1" "${2:-}"
  return 0
}
read_record_root() { # -> the memory root, `memory` where no conf declares one; rc 1 printing the value when it is no plain relative path
  local top v=""
  top=$(git rev-parse --show-toplevel 2>/dev/null) || top=""
  top=${top%$'\r'}
  if [ -n "$top" ] && [ -f "$top/.memory-tree.conf" ]; then
    v=$( set +u; unset MEMORY_ROOT; . "$top/.memory-tree.conf" >/dev/null 2>&1; printf '%s' "${MEMORY_ROOT-}" )
  fi
  v=${v%$'\r'}
  [ -n "$v" ] || v=memory
  case "/$v/" in *[!A-Za-z0-9_./-]*|//*|*/../*) printf '%s' "$v"; return 1 ;; esac
  while [ "${v%/}" != "$v" ]; do v=${v%/}; done
  printf '%s' "$v"
}
derive_record_events() { # ref · tip · [from] -> `ref TAB record TAB blob TAB commit` per distinct key, parents first; rc 1 git refused the walk, 2 MEMORY_ROOT refused
  local root top out
  root=$(read_record_root) || return 2
  top=$(git rev-parse --show-toplevel 2>/dev/null) || return 1
  top=${top%$'\r'}
  out=$(git -c core.useReplaceRefs=false -C "$top" -c core.quotePath=false log --reverse --topo-order --no-merges --no-renames --raw --no-abbrev \
    --root --no-color --format=%H "${3:+$3..}$2" -- "$root/" 2>/dev/null) || return 1
  [ -n "$out" ] || return 0
  printf '%s\n' "$out" | awk -v ref="$1" '
    { sub(/\r$/, "") }
    length($0) == 40 && $0 !~ /[^0-9a-f]/ { c = $0; next }
    substr($0, 1, 1) == ":" && c != "" {
      split($0, t, "\t"); split(t[1], m, " "); b = m[4]
      if (b !~ /[^0]/) b = "-"
      if ((c SUBSEP b) in seen) next
      seen[c, b] = 1; printf "%s\trecord\t%s\t%s\n", ref, b, c }'
}
# The record range's builder: the walk from the newest `record` line of <ref>, in file order, less every key the log holds.
derive_record_rows() { # ref · tip · feed log -> derive_record_events' rows the log does not hold, walked from that line's commit, the whole history where none
  local from="" rows
  if [ -f "$3" ]; then
    from=$(awk -F'\t' -v ref="$1" '{ sub(/\r$/, "") } NF == 6 && $2 == ref && $3 == "record" { c = $5 } END { print c }' "$3" 2>/dev/null) || return 1
  fi
  rows=$(derive_record_events "$1" "$2" ${from:+"$from"}) || return 1
  [ -n "$rows" ] || return 0
  FEED_FILE="$3" awk -F'\t' '
    BEGIN { f = ENVIRON["FEED_FILE"]; while ((getline ln < f) > 0) { sub(/\r$/, "", ln)
              if (split(ln, x, "\t") == 6 && x[3] == "record") k[x[2] SUBSEP x[4] SUBSEP x[5]] = 1 } }
    !(($1 SUBSEP $3 SUBSEP $4) in k)' <<<"$rows"
}
add_record_events() { # ref · tip -> 0 always; the record events of every commit after the feed's newest one of <ref> to <tip> appended once
  local ref="$1" c d r rc=0
  [ -n "${EPOCHSECONDS:-}" ] || { printf 'feed: NOTE - no EPOCHSECONDS, bash 5 or later is required\n' >&2; return 0; }
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  d=${GOVFEED_DIR%$'\r'}
  [ -n "$d" ] || { printf 'feed: NOTE - no git common dir resolves here, so the record events of %s are not in the feed\n' "$ref" >&2; return 0; }
  r=$(read_record_root) || { printf 'feed: NOTE - MEMORY_ROOT %s is no plain relative path, so no record event of %s was appended\n' "$r" "$ref" >&2; return 0; }
  c=$(git -c core.useReplaceRefs=false rev-parse --verify -q "${2:-}^{commit}" 2>/dev/null) || c=""
  c=${c%$'\r'}
  case "$c" in *[!0-9a-f]*) c="" ;; esac
  [ "${#c}" = 40 ] || { printf 'feed: NOTE - %s names no commit this clone holds, so no record event of %s was appended\n' "${2:-}" "$ref" >&2; return 0; }
  write_feed_lines "$d" "the record events of $ref to $c" derive_record_rows "$ref" "$c" || rc=$?
  case "$rc" in
    0) [ ! -f "$d/gov/mirror.relay" ] || { mapfile -t r <"$d/gov/mirror.relay"; [ "${#r[@]}" = 0 ] || ("${r[@]}" </dev/null >/dev/null 2>&1 &); } ;;  # the memory mirror's relay, started detached where one is recorded (TOOL-dWellOiledMachine-44 S5)
    3) printf 'feed: NOTE - the feed lock in %s was held for 5s, so the record events of %s to %s are not in the feed\n' "$d" "$ref" "$c" >&2 ;;
    4) printf 'feed: NOTE - git could not walk the records of %s to %s, so no record event was appended\n' "$ref" "$c" >&2 ;;
    *) printf 'feed: NOTE - %s: the record append exited %s\n' "$ref" "$rc" >&2 ;;
  esac
  return 0
}
derive_feed_events() { # cache prefix · [feed file] -> `ref TAB kind TAB blob TAB commit` per event, per ref oldest first
  local pre="${1%/}/" feed="${2:-}" rows r t g s
  rows=$(git for-each-ref --format='%(refname) %(objectname)' "$pre" 2>/dev/null | FEED_FILE="$feed" FEED_PRE="$pre" awk '
    BEGIN { f = ENVIRON["FEED_FILE"]
            if (f != "") while ((getline ln < f) > 0) {
              sub(/\r$/, "", ln)
              if (split(ln, x, "\t") < 5) continue
              newest[x[2]] = x[5] } }
    { sub(/\r$/, ""); g = "refs/gov/" substr($1, length(ENVIRON["FEED_PRE"]) + 1)
      if ((g in newest) && newest[g] == $2) next
      print $2, g, (g in newest ? newest[g] : "-") }')
  [ -n "$rows" ] || return 0
  printf '%s\n' "$rows" | while read -r t g s; do
    git -c core.useReplaceRefs=false log --first-parent --format='%H %T %an' "$t" 2>/dev/null | awk -v ref="$g" -v stop="$s" '
      { sub(/\r$/, "") }
      $1 == stop { exit }
      { a = $0; sub(/^[^ ]+ [^ ]+ /, "", a); n++; h[n] = $1; tr[n] = $2; if (a != "gov-claim") exit }
      END { k = ref; sub(/^refs\/gov\//, "", k); sub(/\/.*$/, "", k)
            for (i = n; i >= 1; i--) printf "%s\t%s\t%s\t%s\n", ref, k, tr[i], h[i] }'
  done
  return 0
}
add_feed_sightings() { # cache prefix -> 0 always; every unseen commit of a cached ref appended oldest first
  local pre="${1:-refs/gov/remote/}" l
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  [ -n "${GOVFEED_DIR%$'\r'}" ] || return 0
  while IFS= read -r l; do
    [ -z "${l##*$'\t'}" ] || add_feed_event "${l%%$'\t'*}" "${l##*$'\t'}"
  done < <(derive_feed_events "$pre" "${GOVFEED_DIR%$'\r'}/gov-feed.log")
  return 0
}
check_feed() {       # cache prefix · [feed file, the node's by default] -> one line per finding and rc 1, or rc 0
  local pre="${1%/}/" f="${2:-}" dv au rc=0 rf root rr g tips dr
  if [ -z "$f" ]; then
    [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
    f="${GOVFEED_DIR%$'\r'}/gov-feed.log"
  fi
  dv=$(derive_feed_events "$pre")
  au=$(git for-each-ref --format='%(refname) %(authorname)' "$pre" 2>/dev/null)
  FEED_FILE="$f" FEED_PRE="$pre" FEED_DV="$dv" FEED_AU="$au" awk '
    BEGIN {
      np = length(ENVIRON["FEED_PRE"])
      m = split(ENVIRON["FEED_AU"], a, "\n")
      for (i = 1; i <= m; i++) { ln = a[i]; sub(/\r$/, "", ln); if (ln == "") continue
        r = ln; sub(/ .*$/, "", r); au = ln; sub(/^[^ ]* /, "", au)
        g = "refs/gov/" substr(r, np + 1); held[g] = 1; if (au == "gov-claim") chain[g] = 1 }
      m = split(ENVIRON["FEED_DV"], a, "\n")
      for (i = 1; i <= m; i++) { if (split(a[i], x, "\t") != 4) continue
        dn[x[1]]++; ds[x[1], dn[x[1]]] = x[4]; inch[x[1] SUBSEP x[4]] = 1 }
      f = ENVIRON["FEED_FILE"]; bad = 0
      while ((getline ln < f) > 0) {
        sub(/\r$/, "", ln)
        if (split(ln, x, "\t") != 6) { print "torn " ln; bad = 1; continue }
        if (x[3] == "record") continue
        k = x[4] SUBSEP x[5]
        if ((x[2] in last) && last[x[2]] == k) { print "duplicate " x[2] " " x[5]; bad = 1; continue }
        last[x[2]] = k
        if (!(x[2] in held)) continue
        if ((x[2] SUBSEP x[5]) in inch) { fn[x[2]]++; fs[x[2], fn[x[2]]] = x[5]; got[x[2] SUBSEP x[5]] = 1 }
        else if (x[2] in chain) { print "extra " x[2] " " x[5]; bad = 1 }
      }
      for (g in dn) {
        j = 0; off = ""
        for (i = 1; i <= dn[g]; i++) {
          c = ds[g, i]
          if (!((g SUBSEP c) in got)) { print "missing " g " " c; bad = 1; continue }
          j++; if (off == "" && fs[g, j] != c) off = fs[g, j]
        }
        if (off != "") { print "order " g " " off; bad = 1 }
      }
      exit bad }' || rc=1
  # THE RECORD ARM (TOOL-dTotalRecall-24 S6): per ref carrying `record` lines, the walk from
  # every such line's commit a branch or remote-tracking branch reaches, compared as sets.
  [ -f "$f" ] || return "$rc"
  rf=$(awk -F'\t' '{ sub(/\r$/, "") } NF == 6 && $3 == "record" && !($2 in s) { s[$2] = 1; print $2 }' "$f" 2>/dev/null)
  [ -n "$rf" ] || return "$rc"
  if ! root=$(read_record_root); then
    for g in $rf; do printf 'unread %s MEMORY_ROOT %s\n' "$g" "$root"; done
    return 1
  fi
  rr=$(git rev-list --branches --remotes 2>/dev/null)
  for g in $rf; do
    tips=$(FEED_FILE="$f" awk -F'\t' -v ref="$g" '
      { sub(/\r$/, ""); r[$0] = 1 }
      END { f = ENVIRON["FEED_FILE"]
            while ((getline ln < f) > 0) { sub(/\r$/, "", ln)
              if (split(ln, x, "\t") == 6 && x[2] == ref && x[3] == "record" && (x[5] in r) && !(x[5] in t)) {
                t[x[5]] = 1; print x[5] } } }' <<<"$rr")
    dr=""
    if [ -n "$tips" ] && ! dr=$(derive_record_events "$g" --stdin <<<"$tips"); then
      printf 'unread %s walk\n' "$g"; rc=1; continue
    fi
    printf '%s\n' "$dr" | FEED_FILE="$f" awk -F'\t' -v ref="$g" '
      { sub(/\r$/, "") } NF == 4 { d[$3 SUBSEP $4] = 1; dc[$3 SUBSEP $4] = $4; o[++n] = $3 SUBSEP $4 }
      END { f = ENVIRON["FEED_FILE"]; bad = 0
            while ((getline ln < f) > 0) { sub(/\r$/, "", ln)
              if (split(ln, x, "\t") != 6 || x[2] != ref || x[3] != "record") continue
              k = x[4] SUBSEP x[5]
              if (k in got) { print "duplicate " ref " " x[5]; bad = 1; continue }
              got[k] = 1
              if (!(k in d) && !(("extra " x[5]) in said)) { said["extra " x[5]] = 1; print "extra " ref " " x[5]; bad = 1 } }
            for (i = 1; i <= n; i++) if (!(o[i] in got) && !(("missing " dc[o[i]]) in said)) {
              said["missing " dc[o[i]]] = 1; print "missing " ref " " dc[o[i]]; bad = 1 }
            exit bad }' || rc=1
  done
  return "$rc"
}
write_feed() {       # cache prefix -> rc 0 the derived feed written, rc 2 naming a feed already present
  local pre="${1%/}/" d now n=0 l lt="" st=""
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  d=${GOVFEED_DIR%$'\r'}
  [ -n "$d" ] || { printf 'feed: no git common dir resolves here, so no feed was rebuilt\n'; return 2; }
  if [ -e "$d/gov-feed.log" ]; then printf 'feed: a feed is present, so nothing was rebuilt over it: %s\n' "$d/gov-feed.log"; return 2; fi
  TZ=UTC printf -v now '%(%Y-%m-%dT%H:%M:%SZ)T' -1
  derive_temp_path lt "$d/gov-feed.log" && derive_temp_path st "$d/gov-feed.seq" \
    || { printf 'feed: no staging name resolves beside %s, so no feed was rebuilt\n' "$d/gov-feed.log"; return 2; }
  { while IFS= read -r l; do n=$((n + 1)); printf '%s\t%s\t%s\n' "$n" "$l" "$now"; done < <(derive_feed_events "$pre"); } >"$lt" \
    && printf '%s\n' "$n" >"$st" && mv -f "$st" "$d/gov-feed.seq" && mv -f "$lt" "$d/gov-feed.log" \
    || { rm -f "$lt" "$st"; printf 'feed: %s could not be written, so no feed was rebuilt\n' "$d/gov-feed.log"; return 2; }
  printf 'feed: rebuilt %s event(s) from %s into %s\n' "$n" "$pre" "$d/gov-feed.log"
  return 0
}
print_feed() {       # [seq] -> every event whose seq is at or after it, in file order
  local from="${1:-0}" d
  case "$from" in ""|*[!0-9]*) printf 'feed: a replay starts at a sequence number, not %s\n' "$from"; return 2 ;; esac
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  d=${GOVFEED_DIR%$'\r'}
  [ -f "$d/gov-feed.log" ] || return 0
  awk -F'\t' -v from="$from" 'NF == 6 && $1 ~ /^[0-9]+$/ && $1 + 0 >= from + 0' "$d/gov-feed.log"
}
# THE OBSERVER CLOCK, I8 (TOOL-dPlacedRequest-17): the one reader of a first sighting. Per
# `ref TAB commit` pair on stdin, in order, the `seen-utc` of the oldest feed line of that ref and
# commit, or `-` where the feed holds none, has none of that shape, or cannot be read. Every lease
# deadline is now minus that stamp, both read on this node's clock, never the holder's `beat-utc`.
read_first_seen() {  # `ref TAB commit` pairs on stdin -> one `seen-utc` or `-` per pair
  local f=""
  [ -n "${GOVFEED_DIR:-}" ] || GOVFEED_DIR=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || GOVFEED_DIR=""
  [ -z "${GOVFEED_DIR%$'\r'}" ] || f="${GOVFEED_DIR%$'\r'}/gov-feed.log"
  FEED_FILE="$f" awk -F'\t' '
    BEGIN { f = ENVIRON["FEED_FILE"]
            if (f != "") while ((getline ln < f) > 0) {
              sub(/\r$/, "", ln)
              if (split(ln, x, "\t") != 6 || x[6] !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]T[0-9][0-9]:[0-9][0-9]:[0-9][0-9]Z$/) continue
              if (!((x[2] SUBSEP x[5]) in seen)) seen[x[2], x[5]] = x[6] } }
    { sub(/\r$/, ""); print (($1 SUBSEP $2) in seen ? seen[$1, $2] : "-") }'
}
# <<< gov_feed_sh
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
# The python and the sibling-kit resolvers, for the record door alone.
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

# THE CORE VERDICT'S REF (DEPL-dShippedRelease-13 S1): the tip is fetched into this clone's cache and the commit
# parented on it, so the ref's history is every verdict given of <sha>; a write lost to another node's is read and
# tried once more. The door is the memory-tree kit's `gov_record.py door`, which `write_gov_ref` runs before a
# write under `refs/gov/`; `refs/gov/bar-red` alone needs none.
set_core_door() { # -> 0 with GOVREF_DOOR set; 1 with PM_CORE_WHY
  local py d
  py=$(resolve_python 2>/dev/null) || { PM_CORE_WHY="no python resolves to run the record door"; return 1; }
  d=$(resolve_kit_dir "$py" memory-tree gov_record.py "$KITDIR" 2>/dev/null) \
    || { PM_CORE_WHY="no memory-tree kit resolves to wire the record door from"; return 1; }
  GOVREF_DOOR=("$py" "${KITDIR%"${KIT_REL:+/$KIT_REL}"}/${d%$'\r'}/gov_record.py" door)
}
# One write of the ref on the tip it was read at, and a second where another node's write moved that tip.
write_core_ref() { # the record's text -> 0 the remote holds it; 1 with PM_CORE_WHY
  local ref="refs/gov/core-verdict/$SHA" cache="refs/gov/remote/core-verdict/$SHA" f tip c rc _try
  set_core_door || return 1
  f=$(mktemp) || { PM_CORE_WHY="cannot create a scratch file to bound the read"; return 1; }
  for _try in 1 2; do
    run_remote "$f" fetch --no-tags --no-write-fetch-head --no-auto-maintenance --prune "$REMOTE" "+$ref*:$cache*"; rc=$?
    [ "$rc" = 0 ] || { PM_CORE_WHY="git fetch $REMOTE $ref exited $rc"; break; }
    add_feed_sightings refs/gov/remote/
    tip=$(git rev-parse -q --verify "$cache^{commit}" 2>/dev/null) || tip=""
    c=$(build_gov_commit "$tip" "$1") || { rc=2; PM_CORE_WHY="the commit could not be built in this clone"; break; }
    write_gov_ref "$ref" "$tip" "$c" && rc=0 || rc=$?
    PM_CORE_WHY=$GOVREF_WHY
    [ "$rc" = 1 ] || break
  done
  rm -f "$f"
  [ "$rc" = 0 ]
}
# Where every governance push here runs until a scratch worktree exists: this work tree and its git dir.
GOVREF_RUNNER=run_remote; GOVREF_REMOTE=$REMOTE; GOVREF_GITDIR=$(git rev-parse --absolute-git-dir 2>/dev/null) || GOVREF_GITDIR=""

run_worktree_remote() { # <outfile> · <git args…> -> as run_remote, from the scratch worktree
  local out=$1; shift
  run_remote "$out" -C "$WT" "$@"
}

# The leased push, from the scratch worktree where a bar made one, by remote NAME, through the one writer above
# (TOOL-dPlacedRequest-11). <src> is a sha to create or advance the ref; `remove_red_ref` deletes it.
# GOVREF_RUNNER and GOVREF_GITDIR move to the scratch worktree once it exists.
PM_PUSH_SRC=""
write_red_ref() { # lease (observed sha, empty when absent) -> rc 0, or rc 1 with PM_WHY
  PM_WHY=""
  write_gov_ref "$PM_RED_REF" "$1" "$PM_PUSH_SRC" && return 0
  PM_WHY=$GOVREF_WHY; return 1
}
remove_red_ref() { # lease (the observed sha) -> as write_red_ref, deleting the ref
  PM_WHY=""
  remove_gov_ref "$PM_RED_REF" "$1" && return 0
  PM_WHY=$GOVREF_WHY; return 1
}

run_bar() { # -> PM_VERDICT GREEN|RED|REFUSED, with PM_WHY on REFUSED
  local -a words=()
  local rc v head
  PM_VERDICT=""; PM_WHY=""
  read -ra words <<<"$BAR"
  # The bar's cause is the landed sha it grades (TOOL-dWitnessedBar-25 S2), in the runner's verdict.
  ( cd "$WT" && GATE_FULL=1 GATE_RUN_ID="$RUN_ID" GATE_CAUSE="post-merge:$SHA" bash "$KITDIR/run-gates.sh" --hold -- "${words[@]}" </dev/null ); rc=$?
  head=$(git -C "$WT" rev-parse -q --verify HEAD 2>/dev/null) || head=""
  if [ "$head" != "$SHA" ]; then
    PM_VERDICT=REFUSED; PM_WHY="the scratch worktree's HEAD reads ${head:-nothing} after the bar, not ${SHA:0:8}, so no verdict describes the sha"; return 0
  fi
  if [ "$rc" != 0 ]; then PM_VERDICT=RED; return 0; fi
  PM_VERDICT=GREEN
  if [ "$BAR" = "$PM_DEFAULT_BAR" ]; then
    v=$(awk -F'\t' '$1=="verdict"{print $2; exit}' "$PM_WT_GD/gate-run/$RUN_ID/verdict" 2>/dev/null)
    if [ "$v" != GREEN ]; then
      echo "post-merge: the runner exited 0 and its run record does not read verdict GREEN — treating it as RED"
      PM_VERDICT=RED
    fi
  fi
}

write_run_record() { # -> PM_RUN_COPY, the copy of the bar's run record under the common dir, or empty
  PM_RUN_COPY=""
  [ -d "$PM_WT_GD/gate-run/$RUN_ID" ] || return 0
  mkdir -p "$CDIR/gate-run" 2>/dev/null && rm -rf "$CDIR/gate-run/$RUN_ID" 2>/dev/null
  if cp -R "$PM_WT_GD/gate-run/$RUN_ID" "$CDIR/gate-run/$RUN_ID" 2>/dev/null; then
    PM_RUN_COPY="$CDIR/gate-run/$RUN_ID"
  else
    echo "post-merge: the run record at $PM_WT_GD/gate-run/$RUN_ID could not be copied to $CDIR/gate-run/"
  fi
}

# ---- 4. the scratch worktree, and its cleanup ------------------------------------------------------
if [ -z "$PM_PUBLISH" ]; then
  if [ -n "${EPOCHREALTIME:-}" ]; then RUN_ID="post-merge-${EPOCHREALTIME//[!0-9]/}${RANDOM}-$$"
  else printf -v RUN_ID 'post-merge-%(%s)T%s-%s' -1 "$RANDOM" "$$"; fi
  . "$KITDIR/lib-attribute.sh" 2>/dev/null && declare -F add_scratch_worktree >/dev/null \
    || write_refusal "lib-attribute.sh beside this script did not load"
  WT="$CDIR/gate-pm.$$"
  add_scratch_worktree "$WT" "$SHA" || write_refusal "a detached worktree of ${SHA:0:8} could not be made at $WT"
  trap 'remove_scratch_worktree "$WT" || echo "post-merge: the scratch worktree at $WT could not be removed — remove it by hand"' EXIT
  PM_WT_GD=$(git -C "$WT" rev-parse --path-format=absolute --git-dir 2>/dev/null) || PM_WT_GD=""
  [ -n "$PM_WT_GD" ] || write_refusal "the git dir of the scratch worktree at $WT does not resolve"
  GOVREF_RUNNER=run_worktree_remote; GOVREF_REMOTE=$REMOTE; GOVREF_GITDIR=$PM_WT_GD

  # ---- 5. the bar ------------------------------------------------------------------------------------
  echo "post-merge: ${SHA:0:8} on $REMOTE/$RR_BRANCH — bar: $BAR — through the host turnstile, GATE_FULL=1"
  run_bar
  [ "$PM_VERDICT" != REFUSED ] || write_refusal "$PM_WHY"
  write_run_record
else
  PM_FILE="$CDIR/gate-post-merge.d/$SHA"
  if [ -z "$PM_VERDICT" ] && [ -f "$PM_FILE" ]; then
    while IFS= read -r _l; do
      _l=${_l%$'\r'}
      case "$_l" in
        "verdict: GREEN"|"verdict: RED") PM_VERDICT=${_l#*: } ;;
        "run_id: "*) RUN_ID=${_l#*: } ;;
        "source: "*) PM_SOURCE=${_l#*: } ;;
      esac
    done <"$PM_FILE"
  fi
  [ -n "$PM_VERDICT" ] || write_refusal "no verdict of ${SHA:0:8} to publish: name one with --verdict, or run its bar" usage
fi

# ---- 6. the publication ----------------------------------------------------------------------------
PM_PUB=""; PM_PUB_WHY=""; PM_SAY=""
if ! read_remote_red; then
  PM_PUB=failed; PM_PUB_WHY=$PM_WHY
else
  PM_ANC=""
  # A ref object missing locally is not an ancestor, so it is kept: the safe direction.
  [ "$PM_RED_STATE" = present ] && git merge-base --is-ancestor "$PM_RED_SHA" "$SHA" 2>/dev/null && PM_ANC=1
  if [ "$PM_VERDICT" = RED ]; then
    if [ "$PM_RED_STATE" = absent ]; then
      PM_PUSH_SRC=$SHA; if write_red_ref ""; then PM_PUB=pushed; PM_SAY=pushed; fi
    elif [ "$PM_RED_SHA" = "$SHA" ]; then PM_PUB=none; PM_SAY="already names it"
    elif [ -n "$PM_ANC" ]; then
      PM_PUSH_SRC=$SHA; if write_red_ref "$PM_RED_SHA"; then PM_PUB=pushed; PM_SAY="advanced from ${PM_RED_SHA:0:8}"; fi
    else PM_PUB=kept; PM_SAY="kept at ${PM_RED_SHA:0:8}, which is not an ancestor"
    fi
  else
    if [ "$PM_RED_STATE" = absent ]; then PM_PUB=none; PM_SAY="absent, nothing to do"
    elif [ "$PM_RED_SHA" = "$SHA" ] || [ -n "$PM_ANC" ]; then
      if remove_red_ref "$PM_RED_SHA"; then PM_PUB=cleared; PM_SAY=cleared; fi
    else PM_PUB=kept; PM_SAY="kept at ${PM_RED_SHA:0:8}, which is not an ancestor"
    fi
  fi
  [ -n "$PM_PUB" ] || { PM_PUB=failed; PM_PUB_WHY=$PM_WHY; }
fi

# ---- 7. the records, and the exit ------------------------------------------------------------------
if [ "$PM_PUB" = failed ]; then
  echo "post-merge: publish FAILED — $PM_PUB_WHY"
elif [ "$PM_VERDICT" = GREEN ]; then
  echo "post-merge: GREEN at ${SHA:0:8} — $PM_RED_REF $PM_SAY"
else
  echo "post-merge: RED at ${SHA:0:8} — $PM_RED_REF $PM_SAY — run record ${PM_RUN_COPY:-none}"
fi
[ -n "$PM_PUBLISH" ] || write_post_merge_record "$PM_VERDICT" "$PM_PUB" "$PM_PUB_WHY"
write_core_verdict "$PM_VERDICT" "$PM_PUB" "$PM_PUB_WHY"
[ "$PM_VERDICT" = GREEN ] && [ "$PM_PUB" != failed ] && exit 0
exit 1
