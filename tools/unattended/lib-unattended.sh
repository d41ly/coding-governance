# lib-unattended.sh — the predicates the driver and the gate leg must answer IDENTICALLY.
#
# SOURCED, never executed. It defines functions and nothing else: a file that did work on source
# would do it twice, once per caller, at whatever moment each happened to source it.
#
# WHY THIS FILE EXISTS. `unattended.sh` decides at declaration time whether two passes collide;
# `check-unattended.sh` decides after the fact whether a pass wrote what it declared. Both questions
# reduce to "has this pass committed yet", and both were written by hand, separately, in one sitting.
# The driver's copy carried a comment saying it read the question "the same way the leg reads it".
# It did not — it counted the run-state bookkeeping commit that carries a pass's own declaration, so
# every pass closed the instant it was declared and the disjointness proof found nobody to collide
# with. A closing review reproduced that with two controls: a pass whose ONLY commit was its own
# declaration read CLOSED to the driver and OPEN to the leg, and adding one product commit made both
# read closed. So the two spellings disagreed exactly on the case the disjointness proof depends on,
# and agreed everywhere else — which is why reading them side by side had not shown it.
# Pointer, not evidence: TOOL-dUnstalledConvoy-22.
#
# The lesson is not "be more careful". Two spellings of one rule is [[two-answers-to-one-question]],
# and the fix for it is one spelling, which is this file.
#
# WHAT IT HOLDS: `GIT` and its two pins; `resolve_sidecar_dir`, the one derivation of the sidecar
# root the driver and the resume tick both read; `read_bound_key`, the one reader of a bound conf
# key both of them call; `read_fork_cutoff`, the one TEXT read of the memory kit's FORK_ITEM_CUTOFF
# and FORK_RECORD_CUTOFF the driver and the pass-order leg share; `read_host_name`, `read_pid_image` and `check_pid_alive`, the one reading
# of "which node, which process" the lease writer and both pid probes share; `read_user_name`,
# `resolve_landing_tag` and `scan_landing_nodes`, the one reading of which node may land, the driver
# and the gate leg both ask; `parse_gate_profile` and
# `check_gate_wall`, the one reading of the gate runner's profile the driver and the leg both ask; the
# anchored id tests; path containment; the kit's own place in its repository, `derive_self_rel`, which
# the generated-output resolver and the commit-time remedy both read; "has this pass committed yet";
# and `read_advertised_head` with `read_history_range`, the one observation of the remote's tip and the
# one range rule the two history legs share; the remote ladder, and `read_declared_tip` over it, the one
# step by which every live read of the remote's HEAD follows a declared landing branch. The same rule
# admits the resume tick as a third sourcer,
# and the health log's appender, the `health_log_sh` block the driver and the tick both write through,
# with the `gov_feed_sh` block after it, whose directory lock the driver's locks and the tick's
# supervisor start claim both take (TOOL-dWellOiledMachine-83); and the adopter's `--check` as a fourth for `read_tick_registration`, the one probe of whether the
# resume tick is registered; and `check_honest_rotation` with its callees, the one reading of a
# rotation that the driver's pinned base and check 2's archive clause share.

# --------------------------------------------------------------------------------- git, once
# Replace refs and graft advice are both OFF: a leg that reads history must see the history that is
# there, and a repo-local replace ref would silently rewrite what every predicate below answers.
# NAMED, so `GIT` and the bounded remote observation cannot drift apart. The observation cannot call
# GIT - it wraps git in `timeout` and needs the pins as argv - so the two spelled the same two
# options independently until one of them was named. The pins live HERE rather than in either
# caller, because the driver and the gate leg both source this file and a pin in one of them is a
# pin the other does not have.
GIT_PIN_REPLACE=core.useReplaceRefs=false
GIT_PIN_GRAFTADV=advice.graftFileDeprecated=false
# NO MEMO LIVES HERE, and the attempt is recorded because it looked obviously right.
# TOOL-aQuenchedHarness-10 cached this wrapper on argv, having measured that 436 of the leg's
# 1008 git calls are byte-identical repeats. It bought almost nothing: about twenty call sites
# invoke `GIT` inside `$( )`, and whole functions — `pass_commit`, `next_anchor`,
# `baseline_units`, `pinned_units` — are themselves called through command substitution, so
# every cache entry they filled died with the subshell that filled it. `rev-parse HEAD` still
# cost 39 spawns with the cache active.
#
# It also RED-ED check 28, which is the better reason it is gone: that check reads this
# definition LINE and requires the replace-ref pin on it, so a wrapper whose body carries the
# pin while its signature does not is exactly the unpinned-wrapper shape it exists to catch.
# The lesson the measurement actually supports: fill tables ONCE in the main shell before the
# loops, which is what `is_published` now does, rather than caching a wrapper that is mostly
# called from subshells.
#
# `log.showSignature` IS PINNED OFF HERE (TOOL-aBusyIdler-4): set, it prints the signature text of a
# signed commit into the stdout this wrapper's callers parse, and a log fed that text on `--stdin` dies on
# it. No reader of this kit wants the text. It is spelled on this line and not named beside the two
# above, because the bounded remote observation reads no log and so has no use for it.
GIT() { git -c "$GIT_PIN_REPLACE" -c "$GIT_PIN_GRAFTADV" -c log.showSignature=false "$@"; }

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

# THE SIDECAR ROOT, derived ONCE, HERE and nowhere else: `<git-dir>/unattended`, the WORKTREE's git
# dir — where `gate-logs/` already lives — never the common dir, because a run lives in one
# worktree and one sidecar per worktree is the whole point. Every reader of a sidecar file (the
# stall log at `--liveness`, the stop log at `--landed`, the resume log in the tick) calls this
# rather than respelling it; the driver and the tick both source this file, so a second spelling in
# either would be two answers to one question, and the kit gate counts the literal on exactly one
# code line across the three. An empty answer is a DEAD PROBE for the caller, never a path composed
# from an empty root — the caller refuses, it does not default. Moved from the driver, where unit 2
# defined it, by TOOL-aWokenSentinel-20; the body is unit 2's, unchanged.
resolve_sidecar_dir() { # -> <git-dir>/unattended, or nothing when the git dir cannot be derived
  local g; g=$(GIT rev-parse --git-dir 2>/dev/null) || g=""
  [ -n "$g" ] || return 1
  printf '%s/unattended\n' "$g"
}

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

# THE MEMORY-TREE GENERATOR where THIS install put it, repo-relative, resolved with the caller's own
# inline `resolve_python`. Two texts name it — the repair pointer below and the driver's scaffold
# recipe — so it is derived once, here, and neither spells the sibling kit's home. -> the path, or
# status 1 with nothing printed, which each caller turns into its own named miss, never a guess.
resolve_index_generator() {
  local d="" py=""
  declare -F resolve_python >/dev/null && py=$(resolve_python 2>/dev/null) || py=""
  [ -n "$py" ] && d=$(resolve_kit_dir "$py" memory-tree gen_build_index.py "$(dirname -- "${BASH_SOURCE[0]}")" 2>/dev/null)
  case "$d" in
    '') return 1 ;;
    .) printf '%s\n' "gen_build_index.py" ;;
    *) printf '%s\n' "$d/gen_build_index.py" ;;
  esac
}

# THE POLICY KIT'S DIRECTORY where THIS install put it, a path the caller can open from its own directory, since
# `resolve_kit_dir` answers relative to the checkout this kit sits in (TOOL-dIndexedDesign-38 S12). -> the path, or
# status 1 with nothing printed, which each caller turns into its own named miss, never a guess.
resolve_policy_kit() {
  local d="" py="" here top
  declare -F resolve_python >/dev/null && py=$(resolve_python 2>/dev/null) || py=""
  case "${BASH_SOURCE[0]}" in */*) here=${BASH_SOURCE[0]%/*} ;; *) here=. ;; esac
  [ -n "$py" ] && d=$(resolve_kit_dir "$py" policy policy.py "$here" 2>/dev/null) && [ -n "$d" ] || return 1
  d=${d%$'\r'}
  if [ ! -f "$d/policy.py" ]; then
    top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$here" rev-parse --show-toplevel 2>/dev/null) && d=$top/$d
    [ -f "$d/policy.py" ] || return 1
  fi
  printf '%s\n' "$d"
}

# THE SLUG GRAMMAR (TOOL-dTotalRecall-5 S7). Every slug and id reader of this kit splices the memory-tree
# kit's slug class, which that kit's hygiene script prints as `--print-slug-re`, `^(<class>)$`: asked
# once per shell and kept, SLUG_RE_ERE for a slug reader and SLUG_CLASS for an id reader, which wraps it
# in a group of its own, and UNIT_ID_ERE the unit id they share. Called at the top of each reader, so a
# caller that loaded it first pays nothing in the subshells below it. This kit requires memory-tree, so
# a miss is a named refusal, status 2, never a guessed shape.
SLUG_CLASS="" SLUG_RE_ERE="" UNIT_ID_ERE=""
load_slug_class() {
  [ -n "$SLUG_CLASS" ] && return 0
  local py="" here d top re=""
  declare -F resolve_python >/dev/null && py=$(resolve_python 2>/dev/null) || py=""
  case "${BASH_SOURCE[0]}" in */*) here=${BASH_SOURCE[0]%/*} ;; *) here=. ;; esac
  # Anchored on the module, and asked of it: the hygiene script's `--print-slug-re` is an exec of this very
  # command, so its bytes are these, and its prologue's forks are not spent here (TOOL-dTotalRecall-5 AC5, -114 S19).
  if [ -n "$py" ] && d=$(resolve_kit_dir "$py" memory-tree id_grammar.py "$here" 2>/dev/null); then
    top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$here" rev-parse --show-toplevel 2>/dev/null) || top=$here
    re=$("$py" "$top/$d/id_grammar.py" --print slug-re "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" 2>/dev/null) || re=""
    re=${re%$'\r'}
  fi
  case "$re" in
    '^('*')$') ;;
    *) printf '%s\n' "lib-unattended: the memory-tree kit's slug grammar did not answer --print-slug-re, so no slug or id is read: ${re:-no answer}" >&2
       return 2 ;;
  esac
  SLUG_RE_ERE=$re; SLUG_CLASS=${re#'^('}; SLUG_CLASS=${SLUG_CLASS%')$'}
  UNIT_ID_ERE="[A-Z]+-($SLUG_CLASS)-[0-9]+"
  return 0
}

# A LEDGER'S RECORD KEYS AT A REVISION, read through the memory-tree kit's ledger factory, this kit's
# required sibling (TOOL-dWitnessedBar-16 S4): the waiver registries of the pass-order and brief-recorded
# legs are ledger populations, keyed by unit, and no leg here parses their grammar itself.
# `read_record_keys <rev> <repo-relative path>` prints each row's first key field, one per line; a row
# the factory refuses is named on stderr and never waives. An absent blob prints nothing, the empty set.
# -> 0, or 2 with a named refusal where no launcher or no factory resolves, since an empty answer would
# read as nothing waived.
read_record_keys() {
  local py="" here d top
  declare -F resolve_python >/dev/null && py=$(resolve_python 2>/dev/null) || py=""
  [ -n "$py" ] || { printf '%s\n' "lib-unattended: read_record_keys found no python launcher, so $2 was not read" >&2; return 2; }
  here=$(dirname -- "${BASH_SOURCE[0]}")
  d=$(resolve_kit_dir "$py" memory-tree legacy_ledger.py "$here") || { printf '%s\n' "lib-unattended: read_record_keys found no memory-tree ledger factory, so $2 was not read" >&2; return 2; }
  top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$here" rev-parse --show-toplevel 2>/dev/null) || top=$here
  GIT show "$1:$2" 2>/dev/null | "$py" -I -c '
import sys
sys.path.insert(0, sys.argv[1])
import legacy_ledger as LL
rows, bad = LL._parse_rows(sys.stdin.read().split("\n"), 1, ("sha", "disposition"), ())
for entry in bad:
    print("%s: %s" % (sys.argv[2], LL.render_malformed(entry)), file=sys.stderr)
for key in rows:
    print(key[0])' "$top/$d" "$2" | tr -d '\r'
  return "${PIPESTATUS[1]}"
}

# THIS NODE'S FLEET TAG (TOOL-dPlacedRequest-1 S11), asked of the playbook kit's one fleet reader
# through `render_playbook.py --fleet-tag`, found by the same `resolve_kit_dir` call as the generator
# above, so no second parser of `fleet.toml` exists. The user is USERNAME, else USER; the row is
# matched by the user alone, case-folded, never the host (TOOL-dPlacedRequest-34 S30), as every reader
# of the registry matches it; a GOV_NODE naming a tag of the registry names this node outright. -> the
# tag on stdout, or status 1 with the cause on stdout: no python, no playbook kit, no row naming this
# user, or a GOV_NODE the registry does not hold.
resolve_fleet_tag() {
  local d="" py="" u="${USERNAME:-${USER:-}}" out
  declare -F resolve_python >/dev/null && py=$(resolve_python 2>/dev/null) || py=""
  [ -n "$py" ] || { printf '%s\n' "no python resolves, so fleet.toml cannot be read"; return 1; }
  local here=${BASH_SOURCE[0]}; case $here in */*) here=${here%/*} ;; *) here=. ;; esac
  d=$(resolve_kit_dir "$py" playbook render_playbook.py "$here" 2>/dev/null) || d=""
  [ -n "$d" ] || { printf '%s\n' "no playbook kit resolves beside this one, so fleet.toml cannot be read"; return 1; }
  # repo-relative to the kit's own checkout, so a driver run over another tree reads it under that one
  [ -f "$d/render_playbook.py" ] || d="$(unset GIT_DIR GIT_WORK_TREE; git -C "$here" rev-parse --show-toplevel 2>/dev/null)/$d"
  out=$("$py" "$d/render_playbook.py" --fleet-tag --user "$u" --node "${GOV_NODE:-}" 2>&1) || { printf '%s\n' "${out##*REFUSED — }"; return 1; }
  out=${out%$'\r'}
  case "$out" in [a-z]) printf '%s\n' "$out" ;; *) printf '%s\n' "fleet.toml answered no tag for user ${u:-<none>}: $out"; return 1 ;; esac
}

# The REPAIR POINTER for a missing or stale units region (TOOL-aRepatriatedFork-2 S6): the
# generator's `--write` mode. Both the driver and the gate leg print it, so it is spelled once, here.
# -> the hint text; a miss says what was not found, never a guess.
derive_index_repair() {
  local g
  if g=$(resolve_index_generator); then
    printf '%s' "the --write mode of $g"
  else
    printf '%s' "the --write mode of the memory-tree kit's gen_build_index.py, which neither the receipt nor a probe beside this kit located"
  fi
}

# ------------------------------------------------------------------------------ bounds, once
# MOVED from the driver by TOOL-aWokenSentinel-5, body unchanged: the resume tick reads its knobs
# through this function, and the driver its bound keys, so it lives where both source it. THE
# CALLING-SHELL CONTRACT, on the function line and ASSERTED by its first line (TOOL-aWokenSentinel-18):
# `${!name}` reads the calling shell, and the NOTE interpolates `$CONF`, so a caller that named no
# conf would be handed a default announced with nowhere to change it — `Declare one in  to change
# it`, the empty path — or, under `set -u`, a shell error naming neither contract nor remedy. That
# is a refusal here, in the one function every caller shares, so the next script that sources this
# library from an unsourced shell refuses on its first run instead of taking the defaults silently.
# A BOUND KEY: DEFAULTED, VALIDATED, AND ANNOUNCED. TOOL-aBoundedCeiling-6, hoisted at its second
# instance by TOOL-aProbedUnit-3 — the charter's section 12 extracts the shared contract when the
# second caller arrives, and a later one is a call, never a third `case`.
#
# A conf that declares nothing still gets a bound, because the population that produced the observed
# 3h19m hang is exactly the one that never edits this key. What it does NOT get is silence: the line
# below says which number is in force and where it came from, so a defaulted pin is never invisible.
#
# A malformed value is a REFUSAL rather than a silent fallback. "0" would mean no bound at all to
# `timeout`, so accepting junk and coercing it would unbound the one project whose declaration was
# wrong -- the failure landing on whoever tried hardest to configure it.
#
# <UNIT> is an argument because a caller may count rounds rather than seconds, and a refusal that
# says `seconds` about a round count is a false sentence. No `fail` branch here: this runs before
# `fail()` exists and refuses with exit 2, the misconfiguration code, exactly as the block it replaces.
read_bound_key() { # NAME · DEFAULT · UNIT · NOTE — the caller sourced the conf into THIS shell and named it in CONF
  [ -n "${CONF:-}" ] && [ -f "$CONF" ] || {
    echo "unattended: REFUSING - read_bound_key was called with CONF unset or naming no file, so its NOTE could name nowhere to declare the key and a default would be taken from nowhere; set CONF to the sourced conf before the call" >&2
    RUNLOG_CLEAN=1; exit 2; }
  local _bk_name="$1" _bk_default="$2" _bk_unit="$3" _bk_note="$4" _bk_val
  _bk_val="${!_bk_name:-}"
  case "$_bk_val" in
    "") printf -v "$_bk_name" '%s' "$_bk_default"
        echo "unattended: NOTE - this project declares no $_bk_name, so $_bk_note. Declare one in $CONF to change it." >&2 ;;
    *[!0-9]*|0)
        echo "unattended: REFUSING - $_bk_name is declared as '$_bk_val', which is not a positive integer of $_bk_unit. A bound that cannot be parsed is a bound nobody set, and 0 means no bound at all." >&2
        RUNLOG_CLEAN=1; exit 2 ;;
  esac
}

# ------------------------------------------------------------ the fork-item cutoff, read as TEXT
# TOOL-dDerivedDocket-31 S5. `FORK_ITEM_CUTOFF` is declared ONCE, in the memory kit's conf, and two
# readers grade section 8 by it: the hygiene engine, which SOURCES that file, and `plan_state`, whose
# callers must not execute a second kit's conf (M3 veto 3). So this is a deliberate RE-PARSE, and the
# two-readers gotcha sanctions one only beside guards, which are NAMED here rather than claimed: the
# marker-contract harness compares this reader with a subshell `.` of the same fixture conf at TEST
# time, and a line this reader does not model REFUSES instead of resolving blank. Blank is the
# declared OFF state, so a spelling that fell through to blank would turn per-item grading off on the
# planning side alone while the hygiene side kept it on, and nothing would red.
#
# WHAT RESOLVES: a column-0 `FORK_ITEM_CUTOFF=` whose value is double-quoted, single-quoted or bare,
# followed by nothing but whitespace and a comment. The LAST such line wins, as sourcing does. WHAT
# REFUSES: any other non-comment line naming the key as a word — an `export` prefix, an indent, an
# assignment inside a conditional, a value followed by a command — and a resolved value that is
# neither blank nor a date. An absent file, or one that never names the key, resolves blank.
# It takes the conf PATH, so the memory kit's file name is spelled by each caller, not here.
# TOOL-dBoundRoles-11 S3 - THE KEY IS THE OPTIONAL SECOND ARGUMENT, FORK_ITEM_CUTOFF by default, so the
# fork RECORD's cutoff, FORK_RECORD_CUTOFF, is read by this same re-parse under the same guards and the
# same test-time comparison with sourcing, never by a second reader.
read_fork_cutoff() { # conf file · [key, FORK_ITEM_CUTOFF] -> the cutoff on stdout, blank when off; rc 2 with the reason on stdout
  [ -f "$1" ] || return 0
  awk -v sq="'" -v conf="$1" -v want="${2:-FORK_ITEM_CUTOFF}" '
    BEGIN { key = want; kl = length(key); val = ""; bad = 0; badtxt = "" }
    { line = $0 }
    line ~ /^[ \t]*#/ { next }
    substr(line, 1, kl + 1) == key "=" {
      v = substr(line, kl + 2); q = substr(v, 1, 1)
      if (q == "\"" || q == sq) {
        e = index(substr(v, 2), q)
        if (e == 0) { if (!bad) { bad = NR; badtxt = line }; next }
        got = substr(v, 2, e - 1); tail = substr(v, e + 2)
      } else {
        # A BARE value ends at the first blank or shell metacharacter; what follows is the tail.
        m = 0
        while (m < length(v)) { c = substr(v, m + 1, 1); if (c ~ /[ \t;&|<>()$`\\"]/ || c == sq) break; m++ }
        got = substr(v, 1, m); tail = substr(v, m + 1)
      }
      # Only blanks and a comment may follow, the comment opened by a blank: `x# y` is one word.
      if (tail !~ /^([ \t]+#.*)?[ \t]*$/) { if (!bad) { bad = NR; badtxt = line }; next }
      val = got; next
    }
    {
      # Any OTHER line naming the key as a word, its trailing comment set aside first.
      scan = line
      if (match(scan, /[ \t]#/)) scan = substr(scan, 1, RSTART)
      off = 0
      while ((p = index(substr(scan, off + 1), key)) > 0) {
        at = off + p
        pre = (at > 1) ? substr(scan, at - 1, 1) : ""
        post = substr(scan, at + kl, 1)
        if (pre !~ /[A-Za-z0-9_]/ && post !~ /[A-Za-z0-9_]/) { if (!bad) { bad = NR; badtxt = line }; break }
        off = at + kl - 1
      }
    }
    END {
      if (bad) {
        printf "%s names %s on line %d in a spelling this text reader does not resolve: %s -- resolving it blank would turn its fork grading OFF on the planning side while the hygiene engine, which sources the file, keeps its own value\n", conf, key, bad, badtxt
        exit 2
      }
      if (val != "" && val !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]$/) {
        printf "%s declares %s as %s, which is neither blank nor a zero-padded ISO date, so no spec filename date can be compared with it\n", conf, key, val
        exit 2
      }
      printf "%s", val
    }' "$1"
}

# ------------------------------------------------------------- a spec's consumes-from edges, as TEXT
# TOOL-dUnstuckLanding-18 S3. `build-complete`'s carry-forward term asks whether a CLOSED unit
# declares a `consumes-from` edge onto a unit that is not landing, and the edge grammar is the memory
# kit's (TEMPLATE-SPEC §3 `### Edges`), parsed there by the hygiene engine. This kit installs without
# that checker, so this is a deliberate RE-PARSE of the same lines, read as text the way
# `read_fork_cutoff` above reads that kit's conf: the bullet head `**consumes-from**` inside a
# `### Edges` block under the `## <n>. Non-goals` section, and its FIRST backticked token when that
# token is id-shaped. The `external` form names no unit and is skipped by construction, because it
# carries no backticked id in the payload slot.
#
# WHAT IT DOES NOT CHECK: that the id is a unit of the same build, or that the block is well-formed.
# Both are the hygiene engine's findings; a malformed block that engine reds reads here as fewer edges,
# which is the direction that blocks nothing — so the engine is the guard and this is the reader.
#
# `--scan <spec>...` (TOOL-dTrueNorth-20 S6) is the same walk over many specs in ONE awk, printing
# `<spec> TAB <id>` per edge and `<spec> TAB` (no id) per consumes-from line of an Edges block from
# which no id is read — a column-0 bullet headed `**consumes-from**` whose head is not followed by
# whitespace, or whose payload is neither a backticked id, `external` nor a `none` that no backtick
# follows in its bullet, its wrapped lines included — so
# `scan_consumes_cycles` below can refuse the shape this reader alone reads as fewer edges. The
# `external` form is well formed, names no unit, and prints nothing in either mode, and so is a payload
# of `none`, bare or backticked, the corpus form the hygiene engine's Edges arm admits
# (TOOL-dTrueNorth-26 S6, its deviation-26): read as unreadable, it refused every later `--dispatch`
# of a build whose CLOSED spec holds it, with a remedy that rewrites a frozen spec. A `none` is admitted
# only when no backtick follows it in its bullet, its wrapped lines included (TOOL-dTrueNorth-31 S1,
# its deviation-34, and TOOL-dTrueNorth-32 S4): a `none` whose prose holds a backticked token can name
# a sibling the dispatch would then never wait on, so it stays unreadable and `--dispatch` refuses it;
# `none until the reader lands`, which names no token, is admitted. A `none` bullet's verdict is HELD
# until the bullet ends, at a blank line, a column-0 line opening another bullet (`-` or `*`, then
# whitespace), a heading, a new file or the input's end, and each line before that end, indented or
# lazy, joins its text, so a backticked id wrapped onto a continuation line is read. Only a `none`
# payload is held, the one form admitted on what follows it; every other payload is read from its
# first line, as before, and one from which no id is read stays unreadable. A wrapped or indented
# line that only mentions the verb is prose, as the hygiene engine reads it, and is no edge.
read_consumes_from() { # spec file -> the unit ids its §3 Edges block consumes from, one per line
  local mode=ids
  if [ "${1:-}" = --scan ]; then mode=scan; shift; else [ -r "${1:-}" ] || return 0; fi
  [ "$#" -gt 0 ] || return 0
  load_slug_class || return 2
  awk -v mode="$mode" -v slug="$SLUG_CLASS" '
    # The held `none` bullet ends here: unreadable when a backtick follows the word anywhere in it.
    function print_held() {
      if (held && mode == "scan" && rest ~ /`/) printf "%s\t\n", heldfile
      held = 0
    }
    FNR == 1 { print_held(); in3 = 0; ined = 0; fence = "" }
    { sub(/\r$/, "") }
    /^[ \t]*(```|~~~)/ { mk = ($0 ~ /^[ \t]*```/) ? "```" : "~~~"; if (fence == "") fence = mk; else if (mk == fence) fence = "" }
    held {
      if ($0 ~ /^[ \t]*$/ || $0 ~ /^(-|\*)[ \t]/ || $0 ~ /^#+([ \t]|$)/) print_held()
      else { rest = rest " " $0; next }
    }
    # The section by its title at any ordinal, or by its tag and whole title (TOOL-dIndexedDesign-9 S5).
    /^## / && fence == "" { in3 = ($0 ~ /^## ([0-9]+[.] Non-goals|\[section[.]non-goals\] Non-goals \(OUT\)[ \t]*$)/); ined = 0; next }
    !in3 { next }
    /^### / { ined = ($0 ~ /^### Edges[ \t]*$/); next }
    !ined { next }
    /^(-|\*)[ \t]*\*\*consumes-from\*\*/ {
      id = ""
      if ($0 ~ /^(-|\*)[ \t]*\*\*consumes-from\*\*[ \t]/) {
        t = $0; sub(/^[^*]*\*\*[^*]*\*\*[ \t]*/, "", t)
        if (t ~ /^external([ \t]|$)/) next
        if (t ~ /^none([ \t]|$)/ || t ~ /^`none`([ \t]|$)/) {
          held = 1; heldfile = FILENAME; rest = t; sub(/^`?none`?/, "", rest); next
        }
        if (t ~ /^`/) {
          sub(/^`/, "", t); sub(/`.*$/, "", t)
          if (t ~ ("^[A-Z]+-(" slug ")-[0-9]+$")) id = t
        }
      }
      if (mode == "ids") { if (id != "") print id; next }
      printf "%s\t%s\n", FILENAME, id
    }
    END { print_held() }' "$@"
}

# ------------------------------------------------------- a cycle among a build's consumes-from edges
# TOOL-dTrueNorth-20 S6. `--dispatch` refuses a consumer while its producer is open, and an edge set
# that holds a CYCLE has no order that satisfies that refusal: every unit on it waits on another, so
# the run wedges at `--dispatch` with no named stop. And a malformed edge line reads as FEWER edges,
# which blocks nothing. So this walks every unit's edges at once and names both shapes.
#
# ARGUMENTS are `<unit> <spec>` pairs, the build's units in the caller's order. It prints one
# `unreadable TAB <spec>` line per spec holding a consumes-from line `read_consumes_from` reads no id
# from, then at most one `cycle TAB <a> -> <b> -> <a>` line, the FIRST cycle a depth-first walk in
# the given order meets, a self-edge being `<a> -> <a>`. An edge onto an id that is no unit given is
# not followed: an edge onto another build blocks nothing here. Nothing printed is a clean edge set.
# ONE `read_consumes_from --scan` and ONE awk, whatever the unit count.
scan_consumes_cycles() { # <unit> <spec> ... -> unreadable/cycle lines, nothing when clean
  local _sc_specs=() _sc_i
  [ "$#" -ge 2 ] || return 0
  for ((_sc_i = 2; _sc_i <= $#; _sc_i += 2)); do _sc_specs+=("${!_sc_i}"); done
  { printf 'U\t%s\t%s\n' "$@"; read_consumes_from --scan "${_sc_specs[@]}"; } | awk -F'\t' '
    function visit(u,    i, v, k, j, s) {
      color[u] = 1; stack[++sp] = u
      for (i = 1; i <= deg[u]; i++) {
        v = adj[u, i]
        if (color[v] == 1) {
          k = sp
          while (k > 1 && stack[k] != v) k--
          s = ""
          for (j = k; j <= sp; j++) s = s stack[j] " -> "
          cyc = s v
          return 1
        }
        if (color[v] == 0 && visit(v)) return 1
      }
      color[u] = 2; sp--
      return 0
    }
    $1 == "U" && NF == 3 { order[++n] = $2; unit_of[$3] = $2; isunit[$2] = 1; next }
    {
      if ($2 == "") { if (!(($1) in bad)) { bad[$1] = 1; print "unreadable\t" $1 }; next }
      u = unit_of[$1]
      if (u == "" || !($2 in isunit)) next
      if ((u, $2) in seen) next
      seen[u, $2] = 1; adj[u, ++deg[u]] = $2
    }
    END {
      for (i = 1; i <= n; i++) if (color[order[i]] == 0 && visit(order[i])) { print "cycle\t" cyc; exit }
    }'
}

# ------------------------------------------------------------------------ the gate profile, once
# TOOL-dDerivedDocket-27 S2, S3 and S6. The runner prints its resolved profile as TAB-separated
# key/value lines, and two readers need three of those keys: the driver bounds its bar by `wall`
# plus `queue`, and both the driver's `--preflight` and the gate leg compare the effective wall with
# `ceiling_max`. One parse and one comparison here, because a threshold spelled in both callers is
# two answers to one question. SHARING IT IS DELIBERATE, and it means the leg is NOT a second opinion
# on the driver's arithmetic: it grades the same declaration on the bar, before any run reaches it,
# and a defect in this predicate reads green in both. Its own arms, staged against it, are the check.
#
# THE KEYS ARE READ, NEVER GUESSED. A key the profile did not print, or printed as anything but a
# plain integer, is MISSING and named in GPF_MISSING, so a caller can say which one it lacked. A
# `wall` of 0 counts as missing too: the runner prints 0 for NO wall, and a bound derived from it
# would be the margin alone, which kills a healthy bar. A `queue` of 0 is a real value, a turnstile
# that never waits. `ceiling_max` may read `-`, the runner's word for a manifest declaring no
# ceiling, and that is an answer rather than a missing key.
#
# NORMALISED WITH `10#`, because a value that arrives as `08` is otherwise read as a broken octal
# literal by the first arithmetic that touches it.
#
# THE SUM HOLDS AT ANY SLOT COUNT (TOOL-aPairedSlots-6). A bar's elapsed time is its queue wait plus
# its own run. A waiter fails open at the runner's bounded wait, the `queue` key, however many holders
# the turnstile admits, and the wall is armed after the acquire at every width; so wall + queue +
# margin bounds a bar beside a second holder exactly as it bounds one alone, and a doc-only bar, which
# never waits, sits inside it with room to spare. The runner's `slots` key is therefore one this parse
# ignores, and an arm pins that it still pins the same backstop when the profile prints it.
GPF_WALL=""; GPF_QUEUE=""; GPF_CEILING_MAX=""; GPF_MISSING=""
parse_gate_profile() { # the profile command's stdout -> GPF_WALL, GPF_QUEUE, GPF_CEILING_MAX, GPF_MISSING; rc 1 when a key is missing
  local _gp_k _gp_v _gp_w="" _gp_q="" _gp_c=""
  GPF_WALL=""; GPF_QUEUE=""; GPF_CEILING_MAX=""; GPF_MISSING=""
  while IFS=$'\t' read -r _gp_k _gp_v || [ -n "$_gp_k" ]; do
    _gp_v=${_gp_v%$'\r'}
    case "$_gp_k" in
      wall) _gp_w=$_gp_v ;;
      queue) _gp_q=$_gp_v ;;
      ceiling_max) _gp_c=$_gp_v ;;
    esac
  done <<< "$1"
  case "$_gp_w" in ''|*[!0-9]*) GPF_MISSING="wall" ;; *) GPF_WALL=$((10#$_gp_w)); [ "$GPF_WALL" -gt 0 ] || { GPF_WALL=""; GPF_MISSING="wall"; } ;; esac
  case "$_gp_q" in ''|*[!0-9]*) GPF_MISSING="${GPF_MISSING:+$GPF_MISSING }queue" ;; *) GPF_QUEUE=$((10#$_gp_q)) ;; esac
  case "$_gp_c" in
    -) GPF_CEILING_MAX=- ;;
    ''|*[!0-9]*) GPF_MISSING="${GPF_MISSING:+$GPF_MISSING }ceiling_max" ;;
    *) GPF_CEILING_MAX=$((10#$_gp_c)) ;;
  esac
  [ -z "$GPF_MISSING" ]
}

# THE CONF CHECK, one predicate for both readers, called after `parse_gate_profile`. The EFFECTIVE
# wall is the declared GATE_WALL, else the profile's own `wall`, because a blank GATE_WALL leaves the
# runner's row in force. It may not sit below the largest leg ceiling the profile reports: a wall
# below it fires on a healthy bar that dispatches that leg. rc 0 when it clears, 1 when it is below,
# naming both numbers in GW_WHY, and 2 when there is nothing to compare, saying why. The caller
# decides what each means; the leg announces a 2 and never reds on one.
GW_EFFECTIVE=""; GW_WHY=""
check_gate_wall() { # the declared GATE_WALL, blank or a positive integer -> rc 0 clears · 1 below the ceiling · 2 cannot compare
  local _gw_w=$1 _gw_src="the declared GATE_WALL"
  GW_EFFECTIVE=""; GW_WHY=""
  if [ -z "$_gw_w" ]; then
    _gw_w=$GPF_WALL; _gw_src="the profile's own wall, GATE_WALL being blank"
    if [ -z "$_gw_w" ]; then
      GW_WHY="GATE_WALL is blank and the profile printed no usable wall, so there is no wall to compare with the largest leg ceiling"
      return 2
    fi
  fi
  GW_EFFECTIVE=$_gw_w
  if [ -z "$GPF_CEILING_MAX" ]; then
    GW_WHY="the profile printed no usable ceiling_max, so the ${_gw_w}s wall cannot be compared with the largest leg ceiling"
    return 2
  fi
  if [ "$GPF_CEILING_MAX" = - ]; then
    GW_WHY="the profile reports that no leg declares a ceiling, so the ${_gw_w}s wall has no ceiling to clear"
    return 2
  fi
  if [ "$_gw_w" -lt "$GPF_CEILING_MAX" ]; then
    GW_WHY="the effective wall, $_gw_src, is ${_gw_w}s, below the largest declared leg ceiling of ${GPF_CEILING_MAX}s"
    return 1
  fi
  GW_WHY="the effective wall, $_gw_src, is ${_gw_w}s and clears the largest declared leg ceiling of ${GPF_CEILING_MAX}s"
  return 0
}

# --------------------------------------------------------------------------- processes, once
# THE LEASE NAMES A PROCESS, NOT A NUMBER (TOOL-aWokenSentinel-5, folding the closing review's id 2).
# A pid alone proves that SOME process holds the number: a reboot mid-run — a recorded event on
# this fleet — recycles it to whatever the owner starts next, and a run branch checked out on a
# second node carries the first node's pid into the second's process table. So the lease records
# the node and the image beside the pid, and the aliveness probe matches all it was given — the
# image, and the lease's own UTC as a bound the holder's start time may not pass. Four functions,
# in the library because the driver WRITES the facts and the resume tick READS the launched pid
# back through the same probe; a spelling in each would be two answers to one question.

# THE NODE, one spelling: `COMPUTERNAME` where Windows sets it, `hostname` elsewhere, LOWERCASED
# because the two disagree on case for one machine (measured on node `a`, 2026-09-21: `COMPUTERNAME`
# upper, `hostname` lower). Empty when neither answers; the caller records `absent` for that.
read_host_name() { # -> the node's name, lowercased, or nothing
  local h="${COMPUTERNAME:-}"
  [ -n "$h" ] || h=$(hostname 2>/dev/null) || h=""
  [ -n "$h" ] || return 1
  printf '%s\n' "$h" | tr '[:upper:]' '[:lower:]'
}

# THE USER, in `read_host_name`'s shape (TOOL-dUnstuckLanding-20 S1): `USERNAME` where Windows sets
# it, else `id -un`, else `USER`, LOWERCASED, because a landing pair compares the machine and the user
# together and the two sources disagree on case for one account. Empty when none answers.
read_user_name() { # -> the user's name, lowercased, or nothing
  local u="${USERNAME:-}"
  [ -n "$u" ] || u=$(id -un 2>/dev/null) || u=""
  [ -n "$u" ] || u="${USER:-}"
  [ -n "$u" ] || return 1
  printf '%s\n' "$u" | tr '[:upper:]' '[:lower:]'
}

# THE LANDING-NODE GRAMMAR, ONE SPELLING (TOOL-dUnstuckLanding-20 S2). `LANDING_NODES` is a list of
# `<tag>=<machine>/<user>` pairs, the tag one lowercase letter and neither half empty or carrying a
# `/`. The driver resolves the node holding a run through the first function and the gate leg grades
# the declaration through the second, so the two readers cannot disagree about which token is a pair.
# Every field compares LOWERCASED, for `read_host_name`'s reason. A node is a machine AND a user,
# never a path: the charter's node registry forbids a path, because roots can be identical.
#
# `%20` SPELLS A SPACE (closing review round 1, L2). The value is word-split, so `a=desk/john smith`
# was two tokens, and a Windows account named `john smith` could never be declared. The pair is decoded
# before it is compared. `scan_landing_nodes` compares the RAW tokens: a token can hold no literal
# space, so two raw spellings decode alike exactly when they are equal, and its duplicate test stays
# exact without decoding into the space its own seen-list splits on.
resolve_landing_tag() { # nodes · machine · user -> the one matching pair's tag; 1 on none, an empty input, or two tags
  local - nodes m u tok tag mu hit="" esc='%20'
  set -f
  nodes=$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')
  m=$(printf '%s' "$2" | tr '[:upper:]' '[:lower:]'); u=$(printf '%s' "$3" | tr '[:upper:]' '[:lower:]')
  [ -n "$m" ] && [ -n "$u" ] || return 1
  for tok in $nodes; do
    case "$tok" in [a-z]=?*/?*) ;; *) continue ;; esac
    tag=${tok%%=*}; mu=${tok#*=}
    case "$mu" in */*/*) continue ;; esac
    mu=${mu//"$esc"/ }
    [ "$mu" = "$m/$u" ] || continue
    if [ -n "$hit" ] && [ "$hit" != "$tag" ]; then return 1; fi
    hit=$tag
  done
  [ -n "$hit" ] || return 1
  printf '%s\n' "$hit"
}
scan_landing_nodes() { # nodes -> each malformed token, then each tag or machine/user declared twice; nothing when well-formed or blank
  # A malformed token whose tag is still readable claims that tag, so `d=compeeto d=m/u` names `d` as
  # declared twice as well as `d=compeeto` as malformed: either fix leaves one pair per tag.
  local - tok mu seen_t=" " seen_p=" "
  set -f
  for tok in $(printf '%s' "$1" | tr '[:upper:]' '[:lower:]'); do
    case "$tok" in
      [a-z]=*) case "$seen_t" in *" ${tok%%=*} "*) printf '%s\n' "${tok%%=*}" ;; *) seen_t="$seen_t${tok%%=*} " ;; esac ;;
    esac
    mu=${tok#*=}
    case "$tok" in
      [a-z]=?*/?*) case "$mu" in */*/*) printf '%s\n' "$tok"; continue ;; esac ;;
      *) printf '%s\n' "$tok"; continue ;;
    esac
    case "$seen_p" in *" $mu "*) printf '%s\n' "$mu" ;; *) seen_p="$seen_p$mu " ;; esac
  done
  return 0
}

# THE IMAGE HOLDING A PID. Prints the image name and returns 0 when a process holds the pid; 1 when
# none does; 2 when the probe could not look — an absent or non-numeric pid, a missing tool, a tool
# that exited non-zero — because a tool that answered nothing is not a `no`. Under MSYS the probe is
# `tasklist` and its OUTPUT decides: MEASURED on node `a`, 2026-09-16, it exits 0 for a live pid AND
# for a dead one (printing `INFO: No tasks are running`), so the exit code decides nothing; and
# `kill -0` on a live Windows pid reports `No such process` there, so the POSIX arm alone would read
# every live run on this fleet as dead. The row is `<image> <pid> <session> <session#> <mem>`, and
# the image is every field BEFORE the one equal to the pid, so an image with a space survives.
# Elsewhere `kill -0` decides existence and `ps -o comm=` names the image, UNVERIFIED (no registered
# node is POSIX).
read_pid_image() { # pid -> image on stdout; 0 held · 1 no such process · 2 the probe answered nothing
  local pid="$1" out img
  case "$pid" in ""|absent|*[!0-9]*) return 2 ;; esac
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*)
      command -v tasklist >/dev/null 2>&1 || return 2
      out=$(tasklist //FI "PID eq $pid" //NH 2>/dev/null) || return 2
      img=$(printf '%s\n' "$out" | tr -s '\r\t ' '   ' | awk -v p="$pid" '{ for (i = 2; i <= NF; i++) if ($i == p) { s = $1; for (j = 2; j < i; j++) s = s " " $j; print s; exit } }')
      [ -n "$img" ] || return 1
      printf '%s\n' "$img" ;;
    *)
      kill -0 "$pid" 2>/dev/null || return 1
      img=$(ps -o comm= -p "$pid" 2>/dev/null | sed 's/^ *//; s/ *$//'); printf '%s\n' "${img:-unknown}" ;;
  esac
}

# WHEN THE HOLDER OF A PID STARTED, as a UTC stamp at second precision. Under MSYS a PowerShell
# `Get-CimInstance Win32_Process` read (`wmic` is gone from this fleet's Windows 11; `Get-Process`
# hands back a null `StartTime` for a process it cannot open, `System` included), invariant `s`
# format so no culture's time separator leaks in; MEASURED on node `a`, 2026-09-21: 300-450 ms a
# call, and a pid nothing holds prints nothing. Elsewhere `ps -o lstart=` re-read by `date -u`,
# UNVERIFIED (no registered node is POSIX). Returns 2 and prints nothing when the probe answered
# nothing, because a start time nobody read is not a start time.
read_pid_start() { # pid -> the holder's start as a UTC stamp on stdout; 0 read · 2 the probe answered nothing
  local pid="$1" out=""
  case "$pid" in ""|absent|*[!0-9]*) return 2 ;; esac
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*)
      command -v powershell.exe >/dev/null 2>&1 || return 2
      out=$(powershell.exe -NoProfile -NonInteractive -Command "(Get-CimInstance Win32_Process -Filter 'ProcessId=$pid').CreationDate.ToUniversalTime().ToString('s')" </dev/null 2>/dev/null | tr -d '\r')
      [ -z "$out" ] || out="${out}Z" ;;
    *)
      out=$(ps -o lstart= -p "$pid" 2>/dev/null) && [ -n "$out" ] && out=$(date -u -d "$out" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null) ;;
  esac
  case "$out" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]T[0-9][0-9]:[0-9][0-9]:[0-9][0-9]Z) printf '%s\n' "$out" ;;
    *) return 2 ;;
  esac
}

# DOES THE RECORDED PID EXIST, AND IS IT THE RECORDED PROCESS. `yes`, `no` or `unknown`: `unknown`
# when the probe could not look; `no` when nothing holds the pid, OR when something does and the
# recorded image does not match it — the recycled-pid case, and a tree kill aimed there lands on the
# owner's new interactive session, an IDE, or `explorer.exe` and every child — OR when the holder
# STARTED AFTER the stamp the caller recorded it under (the closing review's round 2, defect E): a
# same-image recycle — a second `claude.exe` on a node whose job is running them, a second
# `bash.exe` on a bash-heavy one — passes the image and fails this, because the process that wrote
# a lease, or that a launch recorded, existed before the stamp, and any later holder of its number
# started after it. An image of `absent` or none at all matches anything, and so does an absent
# stamp: a lease written before either was recorded, or by a harness whose pid the probe could not
# see, keeps the pid-only reading it always had, and the header says so rather than pretending that
# lease is guarded. A start time the probe cannot read keeps the image reading — the compare is
# additive, never a `no` manufactured from a dead probe. Existence is not progress: a hung process
# is `yes`. MOVED from the driver by TOOL-aWokenSentinel-5's fold of the closing review; the pid half
# is unit 2's, unchanged in its verdicts.
check_pid_alive() { # pid · [image] · [not-after-utc] -> yes | no | unknown
  local img rc st
  img=$(read_pid_image "$1"); rc=$?
  case "$rc" in 2) echo unknown; return 0 ;; 1) echo no; return 0 ;; esac
  case "${2:-}" in ""|absent|"$img") ;; *) echo no; return 0 ;; esac
  case "${3:-}" in ""|absent) ;; *) if st=$(read_pid_start "$1") && [ "$st" \> "$3" ]; then echo no; return 0; fi ;; esac
  echo yes
}

# THE RESUME TICK'S REGISTRATION, one probe (TOOL-aMendedFleet-61 S4). The adopter's `--check` and
# the driver's `--preflight` both ask it, so it lives here rather than as a copy in each. Under MSYS
# `schtasks //query` — a single `/query` from bash is mangled to a Program Files path, measured
# 2026-09-16 — elsewhere the crontab listing. A probe command that is not on PATH could not ask, and
# that is not a `no`: it returns 2 with `TR_WHY` naming the missing command.
read_tick_registration() { # -> 0 registered · 1 not registered · 2 could not ask, TR_WHY says why
  TR_WHY=""
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*)
      command -v schtasks >/dev/null 2>&1 || { TR_WHY="schtasks is not on PATH"; return 2; }
      schtasks //query //tn gov-resume-tick >/dev/null 2>&1 || return 1 ;;
    *)
      command -v crontab >/dev/null 2>&1 || { TR_WHY="crontab is not on PATH"; return 2; }
      crontab -l 2>/dev/null | grep -qF resume-tick || return 1 ;;
  esac
  return 0
}

# ------------------------------------------------------------------------------- ids, anchored
# An id compared as a SUBSTRING joins `-1` to `-10`, and the joined pair is always the wrong one:
# `TOOL-x-1` is a prefix of every `TOOL-x-1N` a build with ten units will mint. The trailing class
# must exclude digits — that IS the `-1`/`-10` case — and excluding `-` keeps a hyphenated suffix
# from matching. `grep -w` is not enough: `-` is a word character to some greps and not others.
id_rows() {  # haystack-text · id  -> the lines carrying that id as a whole token
  printf '%s\n' "$1" | grep -E "(^|[^A-Za-z0-9-])$2([^A-Za-z0-9-]|\$)" || true
}
# PURE BASH, AND THIS ONE IS THE HOT PATH. `id_rows` forks a subshell and spawns a `grep` per
# call, and `pass_commit` calls this once per commit in its window -- 1528 calls in one run of
# `check-unattended.sh`, measured on node `a` 2026-09-07, which was the largest single spawn
# population left in the leg after the `git log -1` removal above it.
#
# THE PATTERN IS `id_rows`'S, and the two are EQUIVALENT on a multi-line haystack even though
# grep anchors per LINE and bash anchors per STRING: a newline is itself a member of the
# negated class each anchor alternates with, so every position where grep's `^` or `$` would
# match is a position where the character-class branch matches instead. That is the kind of
# claim that is obviously true and occasionally false, so it was checked differentially over
# seventeen cases -- both anchors, both multi-line edges, the `-1`/`-10` trap and the
# hyphenated suffix -- before this landed, and the leg's whole stdout is byte-identical
# across the change. TOOL-aQuenchedHarness-7.
#
# `id_rows` KEEPS its grep: it returns the matching LINES, which is a different job, and it is
# not called per commit.
id_in() {    # haystack-text · id  -> 0 when the id appears as a whole token
  [[ $1 =~ (^|[^A-Za-z0-9-])"$2"([^A-Za-z0-9-]|$) ]]
}
# A ROW'S OWN ID IS THE FIRST ON IT (TOOL-dRedeemedHarness-3 S5): a generated unit row leads with its
# link label, and its title may name any other unit. The two tests above ask whether a text MENTIONS an
# id; this asks which units a set of rows IS, which is what the driver's closing checks and check 24 ask.
# A bare id on its line is its own row, the shape `baseline_units` prints for a spec run. The match is
# the leftmost, as `grep -o | head -1` took it, with no process per row.
# WHAT THIS DOES NOT CHECK: that the line is a unit row. A line of prose yields its first id too.
read_row_ids() { # stdin: unit rows -> each row's own id, one per line, sorted and unique
  load_slug_class || return 2
  local _ri_row
  while IFS= read -r _ri_row || [ -n "$_ri_row" ]; do
    [[ $_ri_row =~ $UNIT_ID_ERE ]] && printf '%s\n' "${BASH_REMATCH[0]}"
  done | sort -u
}

# --------------------------------------------------------------------------- paths, normalised
# `memory`, `memory/` and `./memory` are ONE path. Compared as raw strings they are three, and a
# containment question answered on the strings reports two names of the same directory as disjoint —
# which turns every refusal built on it into a spelling test that one trailing slash passes.
normpath() {  # path -> the same path in one spelling
  _np=$1
  # REPEATED SLASHES COLLAPSE FIRST. Stripping the leading `./` before collapsing turns `.//x` into
  # the ABSOLUTE `/x` — a path in a different tree — and every containment answer after that is about
  # somewhere else. Found by the arm written for this function, which is the argument for writing it.
  # Pattern substitution, never `sed`: a spawn costs about a second on a loaded node `a`.
  while :; do case "$_np" in *//*) _np=${_np//\/\//\/} ;; *) break ;; esac; done
  while :; do case "$_np" in ./?*) _np=${_np#./} ;; *) break ;; esac; done
  # THE DOT SEGMENTS, interior and trailing. `a/./b`, `a/b/.` and `a/b/./` all name what `a/b` names,
  # and every containment answer in this kit is built on this function — so a declaration spelled with
  # a dot segment was compared as a different string and the guards judged one path while the leg
  # graded another. Both spellings are broken by ONE missing step, which is why fixing only the
  # interior one would have left the class open with an instance closed.
  while :; do case "$_np" in */./*) _np="${_np%%/./*}/${_np#*/./}" ;; *) break ;; esac; done
  while :; do case "$_np" in ?*/.) _np=${_np%/.} ;; *) break ;; esac; done
  while :; do case "$_np" in ?*/) _np=${_np%/} ;; *) break ;; esac; done
  printf '%s' "$_np"
}
# A HOT CALLER READS `_np` RATHER THAN `$(normpath ...)`: the function leaves its answer there, and a
# command substitution FORKS. `normpath x >/dev/null; v=$_np` runs in this shell. The fork was the
# whole cost of `--claims`: 87 of 107 s on node `a` under load, in `covers` and the generated-index
# resolver, each `$(...)` about a second there (TOOL-aMeteredSweep-1).
# `covers a b` — b is a, or sits under it. DIRECTIONAL, and what a "may this pass write here"
# question wants. `overlaps` is what every DISJOINTNESS question wants, and disjointness is what the
# dispatch refusals are actually asking: testing one direction only refuses the narrow declarations
# and admits the one that claims everything, because the widest path is under nothing.
covers() {
  normpath "$1" >/dev/null; _ca=$_np; normpath "$2" >/dev/null; _cb=$_np
  case "$_cb" in "$_ca"|"$_ca"/*) return 0 ;; esac
  return 1
}
overlaps() { covers "$1" "$2" || covers "$2" "$1"; }
# `check_generated_output path pairs` — the index half of one `index:generator` pair covers the path,
# through `covers`, so the path is a generated output's and not a pass's own write.
check_generated_output() { # path · generated-indexes (`index:generator` pairs, space-separated) -> 0 when one index half covers the path
  local _cgo_q
  for _cgo_q in $2; do covers "${_cgo_q%%:*}" "$1" && return 0; done
  return 1
}
# THE GENERATOR KEYS BY WHERE IT IS, as well as by how it is spelled (TOOL-aRepatriatedFork-24 S4,
# the owner's F2 (a)). A conf seeded before the adopter stamped paths names the AUTHORING repo's
# prefix, and it is adopter-owned after that first write. At any other prefix that spelling names no
# file, the real generator never matched it, and this refusal could not fire. When the declared path
# names nothing, the ONE tracked file ending in its `<dir>/<file>` keys too. The declared spelling
# still keys, so nothing that refused before can stop refusing; two tracked candidates key neither.
resolve_generator() { # declared generator -> its spelling, then the tracked file it resolves to when that differs
  local _g _t _hit
  normpath "$1" >/dev/null; _g=$_np; printf '%s\n' "$_g"
  [ -e "$ROOT/$_g" ] && return 0
  case "$_g" in */*) _t=${_g%/*}; _t="${_t##*/}/${_g##*/}" ;; *) return 0 ;; esac
  _hit=$(git -C "$ROOT" ls-files -- "$_t" "*/$_t" 2>/dev/null)
  case "$_hit" in *"
"*|"") ;; *) printf '%s\n' "$_hit" ;; esac
}
# IS AN UNDECLARED PATH HELD, AND BY WHAT (TOOL-aCountedHours-38). `--check-commit`, `pass-tree.sh --merge`
# and check 23 ask this one function, so the commit, the merge and the close cannot answer three ways.
# Three holders, asked in this order: a shared record; another open unit, by a declared path no generated
# index covers; and a generator of an index an open unit declares, the pairing `--dispatch` refuses.
# `overlaps` and never `covers`, as `--dispatch` compares, so a containment holds in either direction.
# CALL IT AS A PLAIN COMMAND: a `$(...)` around it would lose `_ph` and the generators it remembers.
# It works over strings. Only the third test spawns, once per generator of an index an open unit
# declared, whatever number of paths the caller asks about.
# WHAT IT DOES NOT CHECK: whether the rows are the open passes. Each caller derives those.
# Where `core.ignorecase` is true two letter cases name one file, so `check_held_overlap` folds both sides.
# The setting is read once per process, and one git cannot read folds, since holding a path is the safe side.
# ponytail: `,,` folds what the shell's locale folds, so ASCII alone under LC_ALL=C.
declare -gA _PH_GENS=(); _PH_FOLD=""
check_held_overlap() { # path · path -> 0 where either covers the other, in the letter case this clone tells apart
  if [ -z "$_PH_FOLD" ]; then
    _PH_FOLD=$(git -C "${ROOT:-.}" config --type=bool --get core.ignorecase 2>/dev/null)
    case "$?:$_PH_FOLD" in 1:|0:false) _PH_FOLD=false ;; *) _PH_FOLD=true ;; esac
  fi
  if [ "$_PH_FOLD" = true ]; then overlaps "${1,,}" "${2,,}"; else overlaps "$1" "$2"; fi
}
check_path_held() { # path · rows `<unit> <declared paths>`, one per line · shared records · index pairs -> 0 held with the holder's phrase in _ph, 1 free
  local _h_q _h_r _h_g _h_idx _h_gen
  _ph=""
  for _h_q in $3; do check_held_overlap "$_h_q" "$1" && { _ph="a shared record"; return 0; }; done
  while IFS= read -r _h_r; do
    for _h_q in ${_h_r#* }; do
      check_generated_output "$_h_q" "$4" && continue
      check_held_overlap "$_h_q" "$1" && { _ph="declared by ${_h_r%% *}"; return 0; }
    done
  done <<<"$2"
  while IFS= read -r _h_r; do
    for _h_q in ${_h_r#* }; do
      for _h_g in $4; do
        _h_idx=${_h_g%%:*}; _h_gen=${_h_g#*:}
        [ "$_h_idx" != "$_h_g" ] && check_held_overlap "$_h_idx" "$_h_q" || continue
        [ -n "${_PH_GENS[$_h_gen]:-}" ] || _PH_GENS[$_h_gen]=$(resolve_generator "$_h_gen")
        for _h_gen in ${_PH_GENS[$_h_gen]}; do  # the declared spelling, then the file it resolves to
          check_held_overlap "$_h_gen" "$1" && { _ph="the generator of $_h_idx, which ${_h_r%% *} declares"; return 0; }
        done
      done
    done
  done <<<"$2"
  return 1
}
# The whole-repository spellings, which normalise to something no containment test can express: `.`
# covers everything and is under nothing, and an empty path is not a path. Named here so the driver
# and any later reader refuse the same set.
is_repo_root() {
  normpath "$1" >/dev/null
  case "$_np" in ""|"."|"./") return 0 ;; esac
  return 1
}

# ------------------------------------------------ condition 3's two keys, resolved and compared once
# TOOL-dDerivedDocket-20 S1. `SHARED_RECORDS` and `GENERATED_INDEXES` are the two halves of the build
# method's condition 3, and `--dispatch` answers each by its own rule: a shared record may never be
# declared, a generated index may be declared alone. One path under BOTH keys is answered by whichever
# rule the verb reaches first, and makes the other declaration mean nothing. So the pair is refused at
# conf load by the driver AND by the gate leg, through the one predicate below — the driver alone would
# let the bar pass a conf no run has read yet, and the leg alone would let a run start on one.
#
# THE DEFAULT IS RESOLVED HERE TOO, and that is half the point. An UNDECLARED `SHARED_RECORDS` means a
# memory tree at its conventional layout, `<memory root>/DECISIONS.md <memory root>/backlog`; a DECLARED
# blank means the empty set, which is why both callers initialise the key to the sentinel below rather
# than to blank. The driver used to resolve that default inline while the leg read the key as blank, so
# a conf leaving it undeclared would have been refused by one reader and passed by the other — two
# readers of one config, one of them re-deriving it (memory/gotchas/two-readers-of-one-config-one-re-derived.md).
# The sentinel itself, spelled ONCE. Both callers initialise the key to it before the conf is read,
# and a second spelling in either would be a sentinel this comparison never recognises.
# THE VALUE BASH SOURCING WOULD ASSIGN, read without sourcing (closing review r1, M8): `map_lib.load_conf`
# tolerates an `export ` prefix, an inline comment and CRLF, and a reader re-deriving the same key more
# strictly is two answers to one question. Whitespace right after `=` is an empty value, a quoted value
# ends at its matching quote, an unquoted one at the first whitespace, and the last assignment wins.
read_conf_value() { # conf file · key -> its value; exit 1 when the file or the key is absent, so a BLANK value is told from none
  awk -v k="$2" '
    { sub(/\r$/, ""); s = $0; sub(/^[ \t]+/, "", s); sub(/^export[ \t]+/, "", s)
      if (index(s, k "=") != 1) next
      v = substr(s, length(k) + 2)
      if (v ~ /^[ \t]/) v = ""
      else if (v ~ /^"/)    { v = substr(v, 2); i = index(v, "\"");   if (i) v = substr(v, 1, i - 1) }
      else if (v ~ /^\047/) { v = substr(v, 2); i = index(v, "\047"); if (i) v = substr(v, 1, i - 1) }
      else sub(/[ \t].*$/, "", v)
      out = v; got = 1 }
    END { if (got) print out; else exit 1 }' "$1" 2>/dev/null
}
SHARED_RECORDS_UNDECLARED="__kit-default__"
resolve_shared_records() { # declared value · memory root -> the effective set
  if [ "$1" = "$SHARED_RECORDS_UNDECLARED" ]; then
    printf '%s' "$2/DECISIONS.md $2/backlog"
  else
    printf '%s' "$1"
  fi
}
# WHERE THIS KIT SITS IN ITS REPOSITORY, by the logical walk and never by asking git
# (TOOL-aGraftedHelix-27). In a linked worktree git exports an absolute GIT_DIR into its hooks, and
# with no GIT_WORK_TREE beside it git takes the current directory for the work tree's top, so a
# prefix asked of a kit directory came back empty inside `commit-msg` alone. The walk reads no
# environment, and through a junction it keeps the ADOPTING repository where git answers the target:
# memory/gotchas/inherited-git-dir-pins-the-work-tree-to-the-cwd.md. Carried inline, byte-identical,
# because a copy-installed kit cannot source gov's lib dir; the resolve-python self-test grades it.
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
# THE GENERATED OUTPUTS, DECLARED BY THE KITS THAT GENERATE THEM - TOOL-aWindowedPass-4. Every reader
# of `GENERATED_INDEXES` (check 23, check 38, `--dispatch`'s condition 3, and the build-commit pick in
# the pass-order and brief-recorded legs) calls this at conf load, as they call
# `resolve_shared_records`, so the effective set has ONE derivation. It reads the `[[generated]]`
# tables of every `kit.toml` one directory beside this kit — the descriptors ship inside their kits,
# so an adopter reads the same declarations gov does — resolves `{memory_root}`, `{map_root}` and
# `{kit}`, and prints the `index:generator` pairs space-separated: the kits' rows first, then every
# pair the conf adds, once each. Before this a hand-typed conf list named four of this repo's six
# generated outputs and the shipped example two, so a hook-forced regeneration of the rest counted as
# an undeclared write.
#
# A ROW MAY CARRY `when = "<conf file>:<KEY>=<value>"` (closing review r1, B1): it applies only when
# that conf, at the repo root, assigns KEY exactly that value. memory-tree's backlog rows carry one,
# because the backlog is GENERATED only under `BACKLOG_MODE=builds`; under the default it is authored,
# is correctly a shared record, and an unconditional row refused every adopter's conf at load.
# OR `when = "exists:<path>"` (TOOL-dWitnessedBar-54 S1): it applies only when that path exists under
# the repo root, its `{prefix}`, `{kit}`, `{memory_root}` and `{map_root}` resolved as `regen.py`'s
# `resolve_argv` resolves them, `{prefix}` being this reader's tool root or `.`. A `when` of neither
# shape, an `exists:` with an empty path, one left holding a token, and one whose resolved path is
# absolute (`/…`, `X:…`) or holds a `..` segment, by `read_gate_policy`'s containment pattern
# (TOOL-dWitnessedBar-62 S22), is named on stderr with its descriptor and its `when` and skipped, as
# `regen.py` and govkit selfcheck refuse it. A false conf `when`, and an `exists:` path absent from
# the tree, is a silent skip: the row does not apply, which is no reader failure.
#
# A `<segment>/..` PAIR IN A ROW'S PATH IS FOLDED (TOOL-aCountedHours-38), so `{kit}/../gate-legs.json`
# names the file it is and not a spelling no path has. A `..` with no segment before it stays. The fold is
# here and not in `normpath`, because `--dispatch` relies on that one to see a `..` and refuse it.
#
# WHAT IT DOES NOT CHECK: that a declared generator really writes the declared path — govkit selfcheck
# grades the row's shape and that the generator ships, and no reader here runs a generator. A row whose
# path holds another token is named on stderr and skipped, never guessed.
resolve_generated_indexes() { # repo root · declared GENERATED_INDEXES · memory root -> the effective pairs
  local _rg_root=$1 _rg_decl=$2 _rg_mem=$3 _rg_here _rg_kitrel _rg_tool _rg_map _rg_d _rg_krel _rg_rows
  local _rg_out="" _rg_p _rg_g _rg_w _rg_kv _rg_seen=" " _rg_rest _rg_s
  _rg_here=$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd) || _rg_here=""
  # The walk above, not git: a hook's inherited GIT_DIR emptied git's answer (TOOL-aGraftedHelix-27).
  # No .git above this library is the one state with no tool root to cut, so it is SAID, then read as
  # the root install it would be; under `--check-commit` an unresolved output is refused anyway.
  _rg_kitrel=$(derive_self_rel "${_rg_here:-.}") || {
    _rg_kitrel=""
    printf 'lib-unattended: resolve_generated_indexes found no .git at or above %s, so only the repository-root kits and the conf pairs were read\n' "${_rg_here:-.}" >&2
  }
  case "$_rg_kitrel" in */*) _rg_tool=${_rg_kitrel%/*} ;; *) _rg_tool="" ;; esac
  # ABSENT takes the kit default; present and BLANK is kept, as `map_lib.load_conf` keeps it, and then
  # `{map_root}/` resolves to nothing rather than to an absolute `/` (closing review r2, L5).
  _rg_map=$(read_conf_value "$_rg_root/.codebase-map.conf" MAP_ROOT) || _rg_map="memory/map"
  # Both loops read SCRATCH FILES, never a pipe, a process substitution or a here-string over one:
  # memory/gotchas/bounded-through-a-pipe-is-unbounded.md, and the shell-hygiene leg that bans it.
  local _rg_lf _rg_rf
  _rg_lf=$(mktemp) && _rg_rf=$(mktemp) || { printf 'lib-unattended: resolve_generated_indexes cannot create a scratch file, so only the conf pairs are read\n' >&2; printf '%s' "$_rg_decl"; return 0; }
  git -C "$_rg_root" ls-files -- ":(glob)${_rg_tool:+$_rg_tool/}*/kit.toml" >"$_rg_lf" 2>/dev/null || :
  # ONE awk over every descriptor, each row tagged with the file it came from, never one awk per kit:
  # a spawn is about a second on a loaded node `a` (TOOL-aMeteredSweep-1). A row still closes at the
  # end of ITS file, as the per-file END did, so a table never runs into the next kit. Tagged by
  # FILENAME and not by a count, because an empty descriptor opens no first line to count.
  local -a _rg_fs=()
  while IFS= read -r _rg_d; do
    [ -n "$_rg_d" ] || continue
    _rg_fs+=("$_rg_root/$_rg_d")
  done <"$_rg_lf"
  [ "${#_rg_fs[@]}" -gt 0 ] && awk '
      function val(s) { sub(/^[^=]*=[ \t]*"/, "", s); sub(/".*$/, "", s); return s }
      function flush() { if (t && p != "") print f "\t" p "\t" g "\t" w; t = 0; p = ""; g = ""; w = "" }
      FILENAME != f               { flush(); f = FILENAME }
      { sub(/\r$/, "") }
      /^\[\[generated\]\][ \t]*$/ { flush(); t = 1; next }
      /^\[/                       { flush(); next }
      t && /^path[ \t]*=/         { p = val($0) }
      t && /^generator[ \t]*=/    { g = val($0) }
      t && /^when[ \t]*=/         { w = val($0) }
      END { flush() }' "${_rg_fs[@]}" >"$_rg_rf" 2>/dev/null
  [ "${#_rg_fs[@]}" -gt 0 ] || : >"$_rg_rf"
  # Each row is read WHOLE and cut at its TABs by expansion (TOOL-dWitnessedBar-63 S22): a TAB IFS is
  # whitespace to `read`, so it folds an empty generator and the `when` would land in its place. The
  # `when` is graded on every row carrying a path, BEFORE the generator test, so a generator-less row
  # with a malformed `when` is named too. An `exists:` path has every `\` folded to `/` before the
  # containment test, and a colon anywhere refuses it (S9, §8 F6): `..\x`, `\\server\share` and `a:b`
  # are skipped with the line, as govkit's `derive_contained_rel` and regen's `check_when` refuse them.
  # So is a path this kit's `normpath` reads as `.`, such as `.` or `./.` (TOOL-dWitnessedBar-65 S2,
  # §8 F5): the Python readers refuse a normal form of `.`, and `[ -e "$root/." ]` would keep it. A
  # pattern refusal sets `_np` to `.` so both reach the one skip line.
  local _rg_ln
  {
    while IFS= read -r _rg_ln; do
      _rg_d=${_rg_ln%%$'\t'*}; _rg_ln=${_rg_ln#*$'\t'}
      _rg_p=${_rg_ln%%$'\t'*}; _rg_ln=${_rg_ln#*$'\t'}
      _rg_g=${_rg_ln%%$'\t'*}; _rg_w=${_rg_ln#*$'\t'}
      _rg_d=${_rg_d#"$_rg_root/"}; _rg_krel=${_rg_d%/kit.toml}
      [ -n "$_rg_p" ] || continue
      case "$_rg_w" in
        "") ;;
        exists:?*)
          _rg_kv=${_rg_w#exists:}
          _rg_kv=${_rg_kv//\{prefix\}/${_rg_tool:-.}}; _rg_kv=${_rg_kv//\{kit\}/$_rg_krel}
          _rg_kv=${_rg_kv//\{memory_root\}/$_rg_mem}; _rg_kv=${_rg_kv//\{map_root\}/$_rg_map}
          _rg_kv=${_rg_kv//\\//}
          case "$_rg_kv" in
            *"{"*|*"}"*) printf 'lib-unattended: %s declares a [[generated]] when with a token this reader cannot resolve, so it is skipped: %s\n' "$_rg_d" "$_rg_w" >&2; continue ;;
            /*|*:*|..|../*|*/..|*/../*) _np=. ;;
            *) normpath "$_rg_kv" >/dev/null ;;
          esac
          [ "$_np" != . ] || { printf 'lib-unattended: %s declares a [[generated]] when this reader cannot evaluate, so it is skipped: %s\n' "$_rg_d" "$_rg_w" >&2; continue; }
          [ -e "$_rg_root/$_rg_kv" ] || continue ;;
        *:*=*)
          _rg_kv=${_rg_w#*:}
          case "${_rg_w%%:*}:${_rg_kv%%=*}" in
            :*|*:) printf 'lib-unattended: %s declares a [[generated]] when this reader cannot evaluate, so it is skipped: %s\n' "$_rg_d" "$_rg_w" >&2; continue ;;
          esac
          [ "$(read_conf_value "$_rg_root/${_rg_w%%:*}" "${_rg_kv%%=*}")" = "${_rg_kv#*=}" ] || continue ;;
        *) printf 'lib-unattended: %s declares a [[generated]] when this reader cannot evaluate, so it is skipped: %s\n' "$_rg_d" "$_rg_w" >&2; continue ;;
      esac
      [ -n "$_rg_g" ] || continue
      [ -n "$_rg_map" ] || _rg_p=${_rg_p//\{map_root\}\//}
      _rg_p=${_rg_p//\{memory_root\}/$_rg_mem}; _rg_p=${_rg_p//\{map_root\}/$_rg_map}
      _rg_p=${_rg_p//\{kit\}/$_rg_krel}
      case "$_rg_p" in
        *"{"*|*"}"*) printf 'lib-unattended: %s declares a [[generated]] path with a token this reader cannot resolve, so it is skipped: %s\n' "$_rg_d" "$_rg_p" >&2; continue ;;
      esac
      normpath "$_rg_p" >/dev/null; _rg_p=$_np
      case "/$_rg_p/" in */../*)
        _rg_rest=$_rg_p/; _rg_p=""
        while [ -n "$_rg_rest" ]; do
          _rg_s=${_rg_rest%%/*}; _rg_rest=${_rg_rest#*/}
          case "$_rg_s:$_rg_p" in
            ..:|..:..|..:*/..) _rg_p="${_rg_p:+$_rg_p/}.." ;;
            ..:*/*) _rg_p=${_rg_p%/*} ;;
            ..:*) _rg_p="" ;;
            *) _rg_p="${_rg_p:+$_rg_p/}$_rg_s" ;;
          esac
        done
        _rg_p=${_rg_p:-.} ;;
      esac
      normpath "$_rg_krel/$_rg_g" >/dev/null; _rg_g=$_np
      case "$_rg_seen" in *" $_rg_p:$_rg_g "*) continue ;; esac
      _rg_seen="$_rg_seen$_rg_p:$_rg_g "; _rg_out="$_rg_out $_rg_p:$_rg_g"
    done <"$_rg_rf"
  }
  rm -f "$_rg_lf" "$_rg_rf"
  for _rg_p in $_rg_decl; do
    case "$_rg_seen" in *" $_rg_p "*) continue ;; esac
    _rg_seen="$_rg_seen$_rg_p "; _rg_out="$_rg_out $_rg_p"
  done
  printf '%s' "${_rg_out# }"
}
# One `<shared record><TAB><index>` line per pair that overlaps, on `overlaps` — CONTAINMENT, in either
# direction, never string equality: `memory` shared beside a `memory/LIVE.md` index is the same
# contradiction as the two spelled alike, and so is the reverse nesting. Only the INDEX half of a
# `GENERATED_INDEXES` pair is compared, because the generator is product code a pass may write. Read
# into arrays rather than word-split, so a glob character in a value is compared as written rather than
# expanded against the working tree. Prints nothing when the keys agree; it reads no memory-tree state.
scan_shared_index_overlaps() { # shared-records · generated-indexes -> the overlapping pairs
  local -a _so_shared=() _so_pairs=()
  local _so_s _so_p _so_i
  read -ra _so_shared <<<"$1"
  read -ra _so_pairs <<<"$2"
  for _so_s in "${_so_shared[@]}"; do
    [ -n "$_so_s" ] || continue
    for _so_p in "${_so_pairs[@]}"; do
      _so_i=${_so_p%%:*}
      [ -n "$_so_i" ] || continue
      # A whole-repository spelling contains everything and is under nothing, so `overlaps` cannot
      # say so; it is a contradiction with every index there is.
      if is_repo_root "$_so_s" || is_repo_root "$_so_i" || overlaps "$_so_s" "$_so_i"; then
        printf '%s\t%s\n' "$_so_s" "$_so_i"
      fi
    done
  done
  return 0
}

# --------------------------------------------------- the paths a unit's brief rows name, once
# Prints, one per line and normalised, every path a ` brief · item <unit> · reason ` row names in
# the run-state file AS IT STANDS AT <commit>. Two consumers, one parser: `pass_commit` subtracts
# this set before it calls a commit a pass commit, and check 23 subtracts the same set before it
# grades what that commit carried. When the exclusion lived in check 23 alone, a `{run-state,
# brief}` bookkeeping commit naming the unit — the ordinary shape, since `--brief` requires the
# brief TRACKED and stages the run-state file beside it — was SELECTED as the pass commit, graded
# clean once the brief was forgiven, and the pass's real commit was never read. The closing diff
# review of aRatifiedRulings, finding 7. Only the leg was fooled: the driver's condition 1 also
# requires an `overlaps` hit against the declared set before it closes a pass, and a brief overlaps
# nothing an ordinary pass declares.
#
# THE TREE AT THE COMMIT, never the working copy: a row appended after the commit is outside it by
# construction, which is what keeps a post-hoc `--brief` from excusing a stray write. Selected on
# the whole field with both separators, so `-1` is not a prefix of `-10`; parsed with
# `check-brief-recorded.sh`'s own expansions, so a grammar change breaks every reader the same way.
# A FILE, NEVER A COMMAND SUBSTITUTION, for the reason `pass_commit`'s header states in full twenty
# lines below. The blob used to land in a VARIABLE the loop then read through a heredoc, and the
# variable was assigned from `$(GIT show …)`: a substitution reads until EOF, EOF arrives when the
# LAST inherited write end closes, and `GIT` is a shell FUNCTION — so the substitution forks a
# subshell which forks `git`, and the reader waits on a grandchild's write end. Same class, same
# file, one function apart. `pass_commit` calls this once per commit in its window, so `--dispatch`
# on this build's run inherited it a hundred-odd times per row and stopped completing at all: four
# runs died without writing a row, the last on a one-hour bound at 11350 s. The walk therefore runs
# in the CURRENT shell with its stdout redirected to a scratch file and the loop reads that file by
# redirect. No pipe exists, so no EOF has to arrive.
# `memory/gotchas/bounded-through-a-pipe-is-unbounded.md` is the class. TOOL-cMendedVintage-12.
#
# WHY THE GATE DID NOT SEE IT, which is the half worth carrying: the `shell hygiene` leg refuses a
# loop fed by a substitution repo-wide, and this loop was fed by a heredoc over a VARIABLE assigned
# from one on the line above. The predicate did not follow the assignment, so the instance sat in
# the blind spot of the check written to catch it. That predicate now follows one assignment.
#
# A SCRATCH FILE THAT CANNOT BE CREATED IS A NAMED REFUSAL, `pass_commit`'s rule for its reason: an
# empty answer here MEANS "this pass declared no brief paths", which is a legitimate and common
# state, so a broken TMPDIR answered with silence would read as a correct answer and forgive a write
# nothing declared. The stderr line is the only thing that makes it visible.
#
# THREE CONDITIONS, AND A ROW MEETING TWO OF THEM COVERS NOTHING. TOOL-dDerivedDocket-30 S1, which
# finishes what TOOL-aLeakedHandle-7 ruled and TOOL-aRatifiedRulings-2 built as the first of them.
#   * THE UNIT: the row names THIS unit, so a pass cannot carry a sibling's brief unreported.
#   * THE DIRECTORY: the path lies under the build's own `prompts/`, the folder beside the run-state
#     file, so a row cannot name a product file and excuse it. The folder itself is not under itself.
#   * THE BLOB: the path's blob AT <commit> starts with the row's twelve-hex hash, so a brief EDITED
#     after `--brief` hashed it is not excused — that edit is exactly the write the declare-before-
#     dispatch rule exists to see. A hash that is not twelve lowercase hex digits matches nothing.
# All three are applied HERE and nowhere else, because this function's two consumers must excuse one
# set: narrowed in check 23 alone, `pass_commit` would still skip a commit carrying an edited brief as
# bookkeeping, and the commit that edited it would never be the one graded. The blob is read from
# the COMMIT, never the working copy, because the question is what that commit wrote; it goes through
# a scratch file for the substitution reason stated above, the same file reused per row.
read_brief_paths() {  # commit · unit · run-state-path
  _rb_f=$(mktemp) || { printf 'lib-unattended: read_brief_paths cannot create a scratch file, so it cannot say which paths a brief row declared\n' >&2; return 2; }
  _rb_b=$(mktemp) || { rm -f "$_rb_f"; printf 'lib-unattended: read_brief_paths cannot create a scratch file, so it cannot say which paths a brief row declared\n' >&2; return 2; }
  GIT show "$1:$3" >"$_rb_f" 2>/dev/null || :
  normpath "$3" >/dev/null; _rb_d=$_np; _rb_d=${_rb_d%/*}/prompts/
  # THE `|| [ -n … ]` REPLACES A GUARANTEE THE HEREDOC GAVE FREE. Command substitution stripped the
  # trailing newlines and the heredoc put exactly one back, so every line was terminated; a FILE may
  # end without one, and a bare `read` drops that last line. Without this the repair would silently
  # return a smaller path set than the shape it replaced — which is the one way this change could
  # move a disjointness verdict while claiming to fix a stall.
  while IFS= read -r _rb_r || [ -n "$_rb_r" ]; do
    case "$_rb_r" in *" brief · item $2 · reason "*) ;; *) continue ;; esac
    _rb_r=${_rb_r#* · reason }
    _rb_h=${_rb_r%% *}; normpath "${_rb_r#* }" >/dev/null; _rb_p=$_np
    case "$_rb_h" in [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]) ;; *) continue ;; esac
    case "$_rb_p" in "$_rb_d"?*) ;; *) continue ;; esac
    GIT rev-parse --verify --quiet "$1:$_rb_p" </dev/null >"$_rb_b" 2>/dev/null || continue
    _rb_o=""; IFS= read -r _rb_o <"$_rb_b" || :
    case "$_rb_o" in "$_rb_h"*) printf '%s\n' "$_rb_p" ;; esac
  done <"$_rb_f"
  rm -f "$_rb_f" "$_rb_b"
}

# --------------------------------------------- is this path the pass's own deviation record, once
# TOOL-dFreeFlow-2 S5. Under `build.divergence: proceed-recorded` a builder commits one deviation record
# per spec mismatch in its pass commit, outside the write set it declared, so the three readers that
# subtract `read_brief_paths` above forgive this one set too: `pass_commit`'s selector, `--check-commit`
# and check 23, which is why it is one predicate and not three spellings. A path is forgiven exactly when,
# normalised, it is `<folder of the run-state file>/build/<date>-build-<unit>-deviation-<n>.md`, `<n>` one
# or more digits: the pass's own unit, in its own build, and nothing else. It reads no git and no file,
# and it admits under both key values, because a record is evidence either way. WHAT IT DOES NOT CHECK:
# whether the file is a well-formed record, which the memory hygiene leg and the deviation join grade.
check_deviation_path() { # path · unit · run-state-path -> 0 when the path is that unit's own deviation record
  [ -n "$2" ] || return 1
  normpath "$1" >/dev/null; _dv_p=$_np
  normpath "$3" >/dev/null; _dv_d=${_np%/*}/build/
  case "$_dv_p" in "$_dv_d"?*) ;; *) return 1 ;; esac
  _dv_n=${_dv_p#"$_dv_d"}
  _dv_r=${_dv_n#[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-build-}
  [ "$_dv_r" != "$_dv_n" ] || return 1
  case "$_dv_r" in "$2-deviation-"?*.md) ;; *) return 1 ;; esac
  _dv_k=${_dv_r#"$2-deviation-"}; _dv_k=${_dv_k%.md}
  case "$_dv_k" in ''|*[!0-9]*) return 1 ;; esac
  return 0
}

# ------------------------------------------------------------- has this pass committed yet, once
# Prints the FIRST pass commit after <anchor> and returns 0; prints nothing and returns 1 while the
# pass is still open. Three callers need this and each spelled it separately before: the driver's
# condition 1, the driver's re-declaration rule, and the leg's write-set grading.
#
# A RUN-STATE BOOKKEEPING COMMIT IS NOT A PASS COMMIT, and the skip is the load-bearing half.
# `--dispatch` STAGES the run-state file, so the run commits that declaration itself — and that
# commit's subject names the unit, because it is about that unit. Counting it closes a pass before
# the pass has written a byte, and the whole disjointness proof then runs over an empty sibling set.
# THE BRIEF `--brief` STAGED IS THE SAME KIND OF BOOKKEEPING: a commit whose touch set minus the
# run-state file minus the paths its brief rows name is EMPTY moved nothing the pass wrote, and the
# walk continues to the commit that did (`read_brief_paths` above).
#
# The window is `<anchor>..HEAD` and the answer is the FIRST qualifying commit, never a later one: a
# pass's own review fold or spec bump lands after its group has ended and is not the commit that
# closed it.
#
# THE UPPER BOUND is optional and defaults to HEAD. A unit legitimately owns several dispatch rows at
# several anchors — M6 defines five pass kinds — and with an unbounded window row one is graded
# against row two's commit, which is another pass's work. The bound does not change what counts as a
# pass commit; it changes which commits are even offered. TOOL-dUnstalledConvoy-23 S3.
pass_commit() {  # anchor · unit · run-state-path · [upper-bound, default HEAD]
  _pa=$1; _pu=$2; _prel=$3; _pto=${4:-HEAD}
  GIT rev-parse --verify --quiet "$_pa^{commit}" >/dev/null 2>&1 || return 1
  # THE SUBJECT COMES OUT OF THE SAME WALK AS THE SHA. It used to cost a `git log -1` per
  # commit in the window, on every call, and this function is called once per (anchor, unit)
  # pair -- so the same commits were re-read once per pair. Profiled on node `a` 2026-09-07
  # over a full run of `bash <prefix>/unattended/check-unattended.sh`: 1528 of that run's 2513
  # git spawns were this one line, against 31 for the `--follow` walk everyone assumes is the
  # expensive one. `%H%x09%s` gets both out of one walk. TOOL-aQuenchedHarness-7.
  #
  # A FILE, NEVER A PIPE AND NO LONGER A HEREDOC. The heredoc was here for a real reason and the
  # reason still stands: a piped `while` runs in a subshell and this loop RETURNS from the function,
  # so the `return 0` below would exit the subshell and the function would fall through. What the
  # heredoc solved in one direction it broke in the other, because its body was a COMMAND
  # SUBSTITUTION: `$( )` reads until EOF, EOF arrives when the LAST inherited write end closes, and
  # `GIT` is a shell FUNCTION — so the substitution forks a subshell which forks `git`, and the
  # reader waits on a grandchild's write end. On 2026-09-10 that never closed: the `unattended kit
  # gate` leg sat at zero CPU for 63 minutes, with the forked subshell holding both ends of its own
  # pipe on fd 3 and fd 4 and no descendant alive, until an operator killed it.
  #
  # The walk therefore runs in the CURRENT shell with its stdout redirected to a scratch file, and
  # the loop reads that file by redirect. No pipe exists, so no EOF has to arrive; a redirect from a
  # file creates no subshell, so `return 0` still returns from `pass_commit`. Both properties at
  # once, which is what the heredoc could not do.
  # `memory/gotchas/bounded-through-a-pipe-is-unbounded.md` is the class; the `shell hygiene (a loop
  # fed by a command substitution)` merge-bar leg now refuses it repo-wide. TOOL-aLeakedHandle-1.
  #
  # A SCRATCH FILE THAT CANNOT BE CREATED IS A NAMED REFUSAL, not a fall-through to `return 1`.
  # `return 1` already MEANS "this pass has not committed yet", so answering a broken TMPDIR with it
  # would report every open pass as open forever and read as a correct answer. Both callers spell
  # `$(pass_commit … || true)`, so rc 2 reaches them as the same empty answer rc 1 does — the
  # difference is the stderr line, which is the only thing that makes a broken TMPDIR visible.
  _pf=$(mktemp) || { printf 'lib-unattended: pass_commit cannot create a scratch file, so it cannot say whether this pass committed\n' >&2; return 2; }
  # THE `Pass:` TRAILER RIDES THE SAME WALK - TOOL-aWindowedPass-2. Attribution is PER COMMIT: a commit
  # carrying any `Pass:` trailer is attributed by that trailer ALONE, so `Pass: none` attributes it to
  # nothing and its subject is never read; a commit with no trailer keeps the subject match a landed
  # record was graded by. Before this a records commit whose subject named a unit, or a range such as
  # `-1..4`, was taken as that unit's pass.
  # THE WALK IS THE ONE TRAILER READER'S (TOOL-dDeclaredLoop-23 S5): `read_attribution_tokens` below
  # prints one tokenised line per commit, `<sha> PASSTRAILER <ids>` for a trailered commit and
  # `<sha> <subject tokens>` otherwise, with the one token rule applied and a `none` already cleared,
  # so the unit is matched here as a whole token of the line. A reader that cannot answer says why on
  # stderr, and that is rc 2 for the reason the scratch-file refusal above gives.
  read_attribution_tokens --reverse "$_pa..$_pto" >"$_pf" || { rm -f "$_pf"; return 2; }
  # It reads LINES rather than word-splitting because a subject holds spaces: the sha is the first
  # word and everything after it is the line's tokens.
  while read -r _pc _psub; do
    [ -n "$_pc" ] || continue
    case " $_psub " in *" $_pu "*) ;; *) continue ;; esac
    _ptouch=$(GIT diff-tree --no-commit-id --name-only -r "$_pc" 2>/dev/null | grep -vxF -- "$_prel" || true)
    [ -n "$_ptouch" ] || continue
    # EXACT membership against the newline-wrapped set, deliberately not `covers`: a row naming a
    # directory must forgive nothing under it. Same test check 23 makes, on the same set.
    _pnl=$'\n'; _pbrief="$_pnl$(read_brief_paths "$_pc" "$_pu" "$_prel")$_pnl"
    _pleft=""
    # TOOL-dFreeFlow-2 S5 - and the pass's own deviation records, by the predicate the graders ask.
    for _pp in $_ptouch; do
      case "$_pbrief" in *"$_pnl$_pp$_pnl"*) ;; *) check_deviation_path "$_pp" "$_pu" "$_prel" || { _pleft=1; break; } ;; esac
    done
    [ -n "$_pleft" ] || continue
    printf '%s\n' "$_pc"
    rm -f "$_pf"
    return 0
  done <"$_pf"
  rm -f "$_pf"
  return 1
}

# ------------------------------------------------- which paths may a dispatched pass write, once
# Prints one line per KEY, where a key is an anchor and a unit, in the shape of a raw dispatch row:
#   <utc of the key's first row> dispatch · item <anchor> <unit> · reason <paths>
# `<paths>` is every path of every row under that key, in first-appearance order, each once, and
# keys print in the order they first appear. With a second argument `current`, each unit keeps only
# the key holding its LAST row: the window a commit made NOW is graded in. A file holding no
# dispatch row prints nothing. TOOL-aGraftedHelix-39.
#
# EVERY ROW UNDER ONE KEY STANDS AND THE PASS MAY WRITE THEIR UNION. That is the rule the verbs
# contract states ("A DECLARATION IS APPEND-ONLY", "both rows stand", TOOL-cMendedVintage-15), and
# check 23 and `--audit` already graded it. Four readers answered "which paths may this pass write"
# three different ways before this: the driver's openness test closed an earlier same-anchor row
# whenever a later one carried a different set, so a re-declaration naming only the paths it ADDED
# read as one that REPLACED them, and `--check-commit` refused the earlier paths; and that verb also
# unioned a pass committed at HEAD with a later open row, so a path the earlier pass declared leaked
# into the later one, which check 23 grades alone. Every reader asks this function now.
#
# ONE AWK PROCESS, a file and no pipe: the walk cannot wait on a grandchild's write end. The key is
# cut with the same expansions every reader of a row already uses, so a grammar change moves them all.
read_pass_declarations() {  # run-state file · [current]
  awk -v cur="${2:-}" '
    index($0, " dispatch · item ") && index($0, " · reason ") {
      k = $0; sub(/^.* dispatch · item /, "", k); sub(/ · reason .*$/, "", k)
      p = $0; sub(/^.* · reason /, "", p)
      if (!(k in at)) { at[k] = $0; sub(/ dispatch · item .*$/, "", at[k]); ord[++n] = k; ps[k] = "" }
      m = split(p, a, " ")
      for (i = 1; i <= m; i++) if (!((k, a[i]) in seen)) { seen[k, a[i]] = 1; ps[k] = ps[k] (ps[k] == "" ? "" : " ") a[i] }
      u = k; sub(/^[^ ]* /, "", u); last[u] = k
    }
    END { for (i = 1; i <= n; i++) { k = ord[i]; u = k; sub(/^[^ ]* /, "", u)
            if (cur == "current" && last[u] != k) continue
            print at[k] " dispatch · item " k " · reason " ps[k] } }' "$1" 2>/dev/null || :
}

# A UNIT SET ASIDE WITH `--rescope --act defer` (TOOL-aSwiftRefusal-2): its spec reads DEFERRED AND
# its last row among its `dispatch` rows and its `rescope · item defer` rows is a defer row. Both
# halves, because a DEFERRED status with no defer row is a hand edit the close's carry-forward
# refuses, and a dispatch after the defer row re-takes the unit (dOrderedCharter's unit 31). The id
# is read only in the item field, anchored at line start and on ` · reason `, as the order gate's
# dispatch-row grep reads it: `id_rows` matches an id anywhere, a reason field included. The status
# is passed in because every caller already holds it. An unreadable file answers 2 (awk's exit),
# so a failed read keeps the unit blocking, never admits it.
check_unit_deferred() { # run-state file · unit · spec status -> 0 deferred, 1 not
  [ "$3" = DEFERRED ] || return 1
  awk -v u="$2" '
    $0 ~ ("^[0-9][0-9-]*T[0-9:]*Z dispatch · item [0-9a-f]+ " u " · reason ") { k = "d" }
    $0 ~ ("^[0-9][0-9-]*T[0-9:]*Z rescope · item defer " u " · reason ")      { k = "f" }
    END { exit (k == "f") ? 0 : 1 }' "$1" 2>/dev/null
}

# ONE ANSWER TO "did this change touch only gen regions" (TOOL-aWindowedPass-3). Check 23 asks it of a
# commit against its parent, `--check-commit` of the index against HEAD; two copies of the strip would
# let the close forgive what the commit-time step refused. Regions NEST, the build README's unit table
# inside its index, so the strip counts depth rather than toggling. WHAT THIS DOES NOT SEE: a hand edit
# inside a gen region is not told from a render. The strip is the marker-region factory's
# `gen_region_awk` (TOOL-dLinkedLibrary-18 S3), INLINED byte-identically from the canonical copy named on
# its marker line and gated by the resolve-python self-test's parity table: each marker pattern is
# anchored at the end of the line, so a gen marker carrying trailing text reads as content.
# >>> gen_region_awk -- canonical copy: region.sh in the gov lib dir (byte-identical; gated)
GEN_REGION_AWK='{ sub(/\r$/, "") } /^<!-- gen:[^ ]+ -->$/ { g++; next } /^<!-- \/gen:[^ ]+ -->$/ { if (g > 0) g--; next } !g'
# <<< gen_region_awk
check_gen_region_only() { # before object · after object -> 0 when both exist and differ only inside gen regions
  local _ga _gb
  _ga=$(GIT show "$1" 2>/dev/null) || return 1
  _gb=$(GIT show "$2" 2>/dev/null) || return 1
  [ "$(printf '%s\n' "$_ga" | awk "$GEN_REGION_AWK")" = "$(printf '%s\n' "$_gb" | awk "$GEN_REGION_AWK")" ]
}

# THE ATTRIBUTION TOKENS OF A COMMIT, one `<sha> <tokens>` line per commit - TOOL-aWindowedPass-2. The
# build-commit pick and its callers' subject caches all read this, so a commit is attributed one way
# everywhere: a commit carrying a `Pass:` trailer yields `PASSTRAILER <its ids>` and NOT its subject,
# so `Pass: none` names no unit; one with no trailer yields its subject's tokens, as before. Tokens
# are runs of `[A-Za-z0-9-]`, the shape a whole-token `case " $id "` match reads.
#
# THE LINES ARE THE KIT'S ONE TRAILER READER'S (TOOL-dDeclaredLoop-23 S5): the `tokens` verb of
# `commit_trailers.py` beside this library, its `replace` view, run with the launcher the caller's own
# inline `resolve_python` answers, as `resolve_index_generator` asks it. NO LAUNCHER IS A NAMED
# REFUSAL, status 2 with nothing printed, never an empty answer: an empty answer reads every unit as
# unbuilt and looks like a correct one. An install holding no trailer key table reads the reader's
# floor keys, `Pass` among them, and its one note goes to stderr (TOOL-dDeclaredLoop-40); the
# reader's own refusal reaches stderr and is this function's status. The CRs a Windows interpreter ends its
# lines with are dropped here. The pins `GIT` carries are the reader's own runner's, for every caller
# (TOOL-dDeclaredLoop-39), so this call sets none.
read_attribution_tokens() { # git-log revision arguments -> one tokenised line per commit
  local _rt_py="" _rt_d
  declare -F resolve_python >/dev/null && _rt_py=$(resolve_python 2>/dev/null) || _rt_py=""
  [ -n "$_rt_py" ] || { printf '%s\n' 'lib-unattended: read_attribution_tokens found no python launcher, so no commit is attributed' >&2; return 2; }
  case "${BASH_SOURCE[0]}" in */*) _rt_d=${BASH_SOURCE[0]%/*} ;; *) _rt_d=. ;; esac
  "$_rt_py" "$_rt_d/commit_trailers.py" tokens "$@" | tr -d '\r'
  return "${PIPESTATUS[0]}"
}

# ------------------------------------------------------- what a commit touched, asked once for all
# THE FILE LISTS, IN ONE READ (TOOL-aForeignRunner-3 S2). One `git show` fills the caller's `_BC_FILES`
# with the paths of every commit it is given, and `build_commit` reads a commit's list there before it
# starts a `git show` of its own. Opt in by `declare -A _BC_FILES=()`, only where HEAD does not move.
# It must be `show`: `log` prints no diff for a merge, where `show` prints the combined one.
#
# A line ending in a raw tab opens a commit, and git quotes a path that holds one. The output is
# captured whole and split in memory, because `read` takes a pipe one byte at a time.
#
# NO ANSWER IS NEVER AN EMPTY LIST: an empty list reads as "touched only records", so its unit would
# read unbuilt. A failed read keeps nothing, and a commit that printed no line gets no entry. An answer
# short of commits was cut, so the last list it opened is dropped as well. A commit without an entry is
# read alone. What this cannot see: an answer cut inside its very last list by a git that exits 0.
read_commit_paths() { # commit… -> 0 always; `_BC_FILES` holds the newline-joined paths of each commit answered
  local _cp_c="" _cp_l _cp_out
  local -A _cp_ask=()
  compgen -A arrayvar -X '!_BC_FILES' _BC_FILES >/dev/null || return 0
  for _cp_l in "$@"; do [ -n "${_BC_FILES[$_cp_l]+set}" ] || _cp_ask[$_cp_l]=1; done
  # An empty request would answer for HEAD.
  [ "${#_cp_ask[@]}" -gt 0 ] || return 0
  _cp_out=$(printf '%s\n' "${!_cp_ask[@]}" | GIT show --pretty=format:%H%x09 --name-only --stdin 2>/dev/null) || return 0
  local - IFS=$'\n'; set -f
  for _cp_l in $_cp_out; do
    case "$_cp_l" in
      *$'\t') _cp_c=${_cp_l%$'\t'}; _BC_FILES[$_cp_c]=""; unset "_cp_ask[$_cp_c]" ;;
      *) [ -z "$_cp_c" ] || _BC_FILES[$_cp_c]+=$_cp_l$'\n' ;;
    esac
  done
  [ "${#_cp_ask[@]}" = 0 ] || [ -z "$_cp_c" ] || unset "_BC_FILES[$_cp_c]"
  return 0
}

# THE SURFACE IS TESTED IN ONE PLACE (TOOL-aForeignRunner-3 S3), whichever read brought the list. Each
# prefix is a regular expression to `grep`, so a dot in one matches any character. Bash tests the same
# expression and starts no process, but only where the build folder and every prefix hold nothing but
# letters, digits, `_`, `.`, `/` and `-`, which mean one thing to both engines: the prefixes are conf
# values. Any other spelling takes the `grep` pair. Which paths are the surface, and why, is
# `build_commit`'s header below.
check_build_paths() { # newline-joined paths · build folder · generated-indexes · shared-records -> 0 when a path lies outside the record surface
  local _bp_p _bp_ex="" _bp_re _bp_plain=1 _bp_root=${2%/*}
  _bp_re="$2/|$_bp_root/[^/]*/BACKLOG\\.md\$|$_bp_root/[^/]*/README\\.md\$"
  for _bp_p in $3; do
    _bp_p=${_bp_p%%:*}
    [ -z "$_bp_p" ] || { _bp_ex="$_bp_ex -e ^$_bp_p"; _bp_re+="|$_bp_p"; }
  done
  for _bp_p in $4; do _bp_ex="$_bp_ex -e ^$_bp_p"; _bp_re+="|$_bp_p"; done
  case "$2${_bp_ex//-e ^/}" in *[!A-Za-z0-9_./\ -]*) _bp_plain=0 ;; esac
  if [ "$_bp_plain" = 0 ]; then
    grep -v '^$' <<<"$1" | grep -qv -e "^$2/" -e "^$_bp_root/[^/]*/BACKLOG\.md\$" \
      -e "^$_bp_root/[^/]*/README\.md\$" $_bp_ex
    return
  fi
  local - IFS=$'\n'; set -f
  for _bp_p in $1; do [[ $_bp_p =~ ^($_bp_re) ]] || return 0; done
  return 1
}

# ------------------------------------------------------------- which commit BUILT this unit, once
# ONE PREDICATE, TWO WINDOWS. This is the whole build-commit definition and every caller passes its
# own window rather than its own copy. A second copy would be two answers to one question, and the
# copy would be the one that drifts.
#
# LIFTED OUT OF `check-pass-order.sh` BY TOOL-aHoistedPass-7, and the lift is the work rather than
# the bookkeeping. It lived there as `_find_build_commit`, INDENTED inside that leg's per-unit loop
# together with the only other function that file has, so neither existed until the block ran and no
# sibling could source the file and call either. The symbol was reusable and the SEAM was not, which
# a grep for the name cannot tell apart. Sourcing the file and invoking the name can, and that is the
# test this move owes.
#
# THE WINDOW ARGUMENTS ARE OPTIONAL AND DEFAULT TO THE IN-RANGE WALK — unbounded, `--reverse` —
# because that is the question every caller but one asks. Dropping them to fit a five-argument
# signature would have deleted the pre-anchor violation class rather than moved it.
#
# THE EXCLUSION IS THE BUILD'S WHOLE FOLDER PLUS THE GENERATED INDEXES AND THE SHARED RECORDS, and
# getting this wrong made a CONFORMING run unlandable, twice. It was `spec/` and `reviews/` alone,
# and a spec pass legitimately writes more than those two: the regenerated index, the build README,
# the run-state file and the month ledger all sit outside them. So a SPEC commit naming the unit id
# won the selection and its caller then graded ITS parent — where, correctly, no spec exists yet.
# `SHARED_RECORDS` was omitted after that and it is not a corner. A backlog row is owed only by a
# unit planned before its spec, and a run that plans one writes that row in the same commit as the
# spec, which put the commit back outside the exclusion and redded a run that followed the method
# exactly. So the exclusion is whatever the project DECLARES, in either backlog mode: every
# `SHARED_RECORDS` path, and the index half of every `GENERATED_INDEXES` pair, whether the row lands
# in a shared shard or as an ask in the run's own build. `GENERATED_INDEXES` arrives as
# `index:generator` pairs; the generator half is never excluded, because a commit touching the
# GENERATOR is touching product code.
#
# EVERY BUILD'S `BACKLOG.md` AND `README.md` DIRECTLY UNDER THE BUILDS ROOT IS RECORD SURFACE TOO
# (TOOL-aIndexedAnchor-2), the root being the parent of the build folder handed in. The ask door
# `gov_record.py new build-readme --asks` refuses an ask filed in the new build's own `BACKLOG.md`,
# so a build opened for an ask writes its row into the build that raised it, and the index render
# rewrites that build's README, both in the new build's spec commit. The two patterns are quoted on
# the grep line, never appended to `$_bp_ex`, whose unquoted expansion would glob `[^/]*`.
build_commit() {  # rev-range · unit-id · build-dir · generated-indexes · shared-records · [cap] · [order]
  _bc_range=$1; _bc_id=$2; _bc_dir=$3; _bc_gen=$4; _bc_shared=$5
  _bc_cap=${6:-}
  # `$#` AND NOT `${7:-...}`: the pre-anchor caller passes an EMPTY order deliberately, meaning
  # newest-first, and a `:-` default cannot tell that from an absent argument.
  if [ "$#" -ge 7 ]; then _bc_ord=$7; else _bc_ord=--reverse; fi
  # THE CAP BOUNDS THE ENUMERATION, not only the loop body. `for _c in $(rev-list ...)` runs the
  # whole traversal in a command substitution BEFORE the first iteration, so a loop-only cap bounds
  # the VERDICT and not the WORK — the `bounded-through-a-pipe-is-unbounded` class. The pre-anchor
  # window is the entire history behind an anchor, so `--max-count` is what bounds it.
  #
  # THE TWO WINDOWS WALK IN OPPOSITE DIRECTIONS, and getting that wrong is what made the pre-anchor
  # probe unable to see its own target. The IN-RANGE walk wants the EARLIEST build commit, so it is
  # `--reverse`. The PRE-ANCHOR probe wants ANY violating commit behind the anchor, and the nearest
  # is both the likeliest and the one that must survive truncation — so it walks NEWEST-FIRST and
  # truncates the FAR end.
  #
  # WHAT WENT WRONG, because it is worth one reader's minute. `rev-list --reverse --max-count=N`
  # applies the count during traversal and reverses AFTER, so the anchor is the LAST element of the
  # window, not the first. The probe was written `--reverse` for both windows on the belief that it
  # yielded the commits nearest the anchor; it yields the farthest. So the one commit the probe
  # exists to reach was dropped by the cap whenever the history behind it was deeper — and the
  # truncation arm could not see that, because it used the record-only fixture, where the correct and
  # the broken behaviour give the same verdict.
  #
  # Truncation is therefore reported AFTER the walk, on the count actually emitted.
  #
  # `cap+1` FETCHED, `cap` GRADED, so truncation is EXACT. With `--max-count=$cap` a complete walk of
  # an exactly-cap-deep window is indistinguishable from a truncated one, and the caller reported
  # TRUNCATED for a probe that had in fact seen everything. Fetching one extra is the only way to
  # know there was more.
  # Which caches does the caller declare? Asked ONCE, outside the walk, and by NAME: `declare -p` prints
  # the whole array to answer, 13 ms for the 17426 subjects and more for the memo's lists (PINNED 2026-12-30).
  # `compgen` sees an array only where it was declared with a value, so opt in as `declare -A <name>=()`.
  # It completes a prefix, so `-X '!<name>'` drops every longer name: an array `_SUBJ_OLD` opts into nothing.
  _bc_cache=0; _bc_memo=0; _bc_map=0; _bc_files=0
  if compgen -A arrayvar -X '!_SUBJ' _SUBJ >/dev/null; then _bc_cache=1; fi
  if compgen -A arrayvar -X '!_BC_MEMO' _BC_MEMO >/dev/null; then _bc_memo=1; fi
  if [ "$_bc_cache$_bc_memo" = 11 ] && compgen -A arrayvar -X '!_BC_CANDS' _BC_CANDS >/dev/null; then _bc_map=1; fi
  if compgen -A arrayvar -X '!_BC_FILES' _BC_FILES >/dev/null; then _bc_files=1; fi
  # THE ANSWER IS ALSO LEFT IN `_BC_OUT` (TOOL-aSparedSpawn-11 S5), so a caller can call this in its
  # own shell and read the answer without a `$(…)`. It must, to keep a memo: a memo written inside a
  # command substitution dies with the subshell.
  _BC_OUT=""
  _bc_mc=""
  [ -n "$_bc_cap" ] && _bc_mc="--max-count=$((_bc_cap+1))"
  # THE WALK IS MEMOISED ONLY WHERE THE CALLER DECLARED `_BC_MEMO`, opt-in exactly as `_SUBJ` is. The
  # two history checkers ask one range once per unit id, and HEAD does not move during a check, so
  # every id after the first re-ran the same `rev-list`. The driver declares nothing, because it can
  # commit between two calls, and a range naming symbolic HEAD would then answer from before the
  # commit. The key is the WHOLE argument tuple that reaches `rev-list`, order and count included:
  # the two windows walk in opposite directions over the same range string.
  _bc_key="$_bc_ord|$_bc_mc|$_bc_range"
  # The index below answers first: even asking whether the memo holds a key copies its list, up to 700 KB.
  # An empty memo is one its caller reset, and no index outlives it.
  if [ "$_bc_map" = 1 ] && [ "${#_BC_MEMO[@]}" -gt 0 ] && [ "${_BC_AT_KEY-}" = "$_bc_key" ] && [ "$_BC_AT_OK" = 1 ]; then
    _bc_list=""
  elif [ "$_bc_memo" = 1 ] && [ -n "${_BC_MEMO[$_bc_key]+set}" ]; then
    _bc_list=${_BC_MEMO[$_bc_key]}
  else
    _bc_list=$(GIT rev-list $_bc_ord $_bc_mc $_bc_range 2>/dev/null)
    # A fresh list drops the index, which may be of the same key under a memo since reset.
    if [ "$_bc_memo" = 1 ]; then _BC_MEMO[$_bc_key]=$_bc_list; _BC_AT_KEY=""; fi
  fi
  # THE CANDIDATE MAP (TOOL-aForeignRunner-3 S1). `_BC_CANDS` maps a unit id to the commits whose
  # attribution tokens carry it, in any order, and is honoured only beside `_SUBJ` and `_BC_MEMO`,
  # since all three rest on a HEAD that does not move. The list is indexed once per key, commit to
  # place, and one index is held: units come grouped by build, so one serves a whole build. A commit
  # `_SUBJ` lacks marks the key NOT COVERED, a range outside HEAD's history whose commits the map
  # cannot hold, and the whole walk runs there as it does for a caller with no map.
  if [ "$_bc_map" = 1 ] && [ "${_BC_AT_KEY-}" != "$_bc_key" ]; then
    declare -gA _BC_AT=()
    _BC_AT_KEY=$_bc_key; _BC_AT_N=0; _BC_AT_OK=1
    for _bc_c in $_bc_list; do
      _BC_AT[$_bc_c]=$((++_BC_AT_N))
      [[ ${_SUBJ[$_bc_c]-} ]] || { _BC_AT_OK=0; break; }
    done
  fi
  # NO CALLER CACHE, ONE READ (TOOL-dDeclaredLoop-56 S42): a caller that declares no `_SUBJ`, the
  # driver's DoD read among them, gets a map local to this call, filled from ONE
  # `read_attribution_tokens` over the walk's own revision arguments before the walk, so no commit
  # starts an interpreter of its own. The per-commit read below runs only for a commit a caller's
  # declared `_SUBJ` lacks.
  local -A _bc_tok=()
  local _bc_lines _bc_l
  if [ "$_bc_cache" = 0 ]; then
    mapfile -t _bc_lines < <(read_attribution_tokens $_bc_ord $_bc_mc $_bc_range 2>/dev/null)
    for _bc_l in "${_bc_lines[@]}"; do
      case "$_bc_l" in *" "*) _bc_tok[${_bc_l%% *}]=" ${_bc_l#* } " ;; ?*) _bc_tok[$_bc_l]="  " ;; esac
    done
  fi
  # THE VISITS, place to commit, which one loop takes in the order of their places: every commit of the
  # list, or only the unit's candidates that have a place in it. A place is what the cap is read
  # against, never the count of candidates, and a list longer than the cap keeps its (cap+1)-th place
  # visited, so candidates that run out short of it still answer TRUNCATED.
  local -a _bc_vis=()
  if [ "$_bc_map" = 1 ] && [ "$_BC_AT_OK" = 1 ]; then
    for _bc_c in ${_BC_CANDS[$_bc_id]-}; do
      _bc_n=${_BC_AT[$_bc_c]-}
      [ -z "$_bc_n" ] || _bc_vis[_bc_n]=$_bc_c
    done
    [ -z "$_bc_cap" ] || [ "$_BC_AT_N" -le "$_bc_cap" ] || _bc_vis[_bc_cap+1]=-
  else
    _bc_vis=(- $_bc_list); unset '_bc_vis[0]'
  fi
  for _bc_n in "${!_bc_vis[@]}"; do
    _bc_c=${_bc_vis[_bc_n]}
    # the (cap+1)-th commit is the SENTINEL: proof that more exists, never graded.
    if [ -n "$_bc_cap" ] && [ "$_bc_n" -gt "$_bc_cap" ]; then _BC_OUT=TRUNCATED; printf 'TRUNCATED'; return 0; fi
    # FROM THE CALLER'S SUBJECT CACHE WHEN THERE IS ONE, and this is not an optimisation you may drop.
    # `check-pass-order.sh` builds `_SUBJ` in one `git log` over all of HEAD and asserts its size
    # against `rev-list --count`, then walks 10,811 commits through here. Reading a subject per commit
    # instead costs a `git log` AND a `printf|tr` on every one of them, and the leg's own ledger prices
    # the difference at 591 s cached against 3977-5401 s uncached — the second of which straddles its
    # own 5400 s ceiling, so the leg stops being able to answer at all.
    #
    # IT WAS ORPHANED BY THE LIFT THAT CREATED THIS FUNCTION. The cache and its reader were one
    # inline block; the reader moved here and the read did not come with it, so `_SUBJ` was still
    # BUILT and size-asserted by the caller and consulted by nothing. Caught at the push boundary by
    # a 6.7x leg-level regression, not by anything that reads the code.
    #
    # THE PROBE IS DECLARED-ONCE, not per commit: it is a builtin but this loop runs tens of
    # thousands of times, and a caller that declares no `_SUBJ` must not error under `set -u`.
    if [ "$_bc_cache" = 1 ]; then _bc_subj=${_SUBJ[$_bc_c]-}; else _bc_subj=${_bc_tok[$_bc_c]-}; fi
    # A cached value is ALREADY tokenised and space-padded on both ends, so an empty read is a MISS
    # and nothing else — an empty subject caches as two spaces. A miss falls back to the pair of
    # processes the cache replaced rather than reading as "this commit does not name the id", which
    # would grade the unit unbuilt and report a clean bill.
    #
    # THE WHOLE-TOKEN MATCH is `memory/gotchas/id-matched-as-a-substring`: every id ending in a 1-up
    # sequence is a prefix of nine others, so an unanchored `TOOL-x-1` matches `TOOL-x-19`'s commit.
    [ -n "$_bc_subj" ] || [ "$_bc_cache" = 0 ] || _bc_subj=" $(read_attribution_tokens -1 "$_bc_c" | cut -d' ' -f2-) "
    case "$_bc_subj" in *" $_bc_id "*) ;; *) continue ;; esac
    # Did it touch anything outside this build's own record surface? Its list comes from `_BC_FILES`
    # where a batch answered for this commit, and from one `git show` of it otherwise.
    if [ "$_bc_files" = 1 ] && [ -n "${_BC_FILES[$_bc_c]+set}" ]; then
      _bc_paths=${_BC_FILES[$_bc_c]}
    else
      _bc_paths=$(GIT show --pretty=format: --name-only "$_bc_c" 2>/dev/null)
    fi
    if check_build_paths "$_bc_paths" "$_bc_dir" "$_bc_gen" "$_bc_shared"; then
      _BC_OUT=$_bc_c; printf '%s' "$_bc_c"; return 0
    fi
  done
  return 1
}

# ------------------------------------------------------------------- the run's OWN commits
# TOOL-dDerivedDocket-17 S2/section 8 F5. The commits reachable from an ENDPOINT, not reachable from
# a BASE, and not reachable from any of the one or more EXCLUSION TIPS it is handed.
#
# WHY THE EXCLUSIONS EXIST AT ALL, because `base..endpoint` looks like the whole answer. Under
# `in-place` landing `--close` runs on a PREPARED MERGE whose first parent is the advertised tip, so
# every default-branch commit landed since the base is reachable from the endpoint too — and a
# foreign build's row landed in that window would be read as something this run wrote. Excluding the
# advertised tip is what leaves exactly the run's own commits; the alternative that was rejected,
# excluding the first parent of the first two-parent commit, misreads a run branch that merged the
# default branch plainly.
#
# MORE THAN ONE TIP, because unit 19's terminal walk excludes one parent at each merge it reads. The
# T4 caller passes exactly one and the arity costs it nothing.
#
# IT REFUSES RATHER THAN NARROWING. An endpoint or a base this clone cannot resolve would make
# `rev-list` print nothing, and an empty list here reads as "this run wrote no commits" — the exact
# reassuring zero a dead probe must never produce. An exclusion tip that does not resolve is refused
# for the mirror reason: dropping it WIDENS the set silently, which is the direction that grades
# somebody else's commit as this run's.
read_run_commits() {  # endpoint · base · exclusion-tip…
  _rrc_end=$1; _rrc_base=$2; shift 2
  _rrc_ex=""
  [ -n "$_rrc_end" ] && GIT rev-parse --verify --quiet "$_rrc_end^{commit}" >/dev/null 2>&1 || return 1
  [ -n "$_rrc_base" ] && GIT rev-parse --verify --quiet "$_rrc_base^{commit}" >/dev/null 2>&1 || return 1
  for _rrc_t in "$@"; do
    [ -n "$_rrc_t" ] || continue
    GIT rev-parse --verify --quiet "$_rrc_t^{commit}" >/dev/null 2>&1 || return 1
    _rrc_ex="$_rrc_ex ^$_rrc_t"
  done
  GIT rev-list "$_rrc_end" "^$_rrc_base" $_rrc_ex 2>/dev/null
}

# ------------------------------------------------- the remote ladder, and the declared landing branch's tip
# The remote ladder (TOOL-dLadderedRemote-2), INLINED byte-identically from the canonical copy
# named on its marker line and gated by the resolve-python self-test.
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
# TOOL-aNamedLanding-2. THE ONE STEP by which the kit's four live reads of the remote's HEAD follow
# `.governance/landing-branch`: `observe_anchor` and `read_advertised_tip` in the driver, `read_advertised_head`
# below, and the kit gate's observation. The file is read AT THE COMMIT THE REMOTE ADVERTISES FOR ITS OWN HEAD,
# never at a local ref and never on the branch it names, so a run's branch cannot choose the run's anchor.
# Where a branch is declared the remote is asked ONCE more, for that branch's tip, through the caller's own
# bounded runner and scratch file; where none is, nothing is asked. A name the remote does not hold is a refusal
# and never the default branch.
#
# A COMMIT THIS CLONE LACKS answers 0 with nothing declared, because its file cannot be read. Every caller then
# tests that the tip is here and refuses it in its own words, which is why no caller may drop that test. That
# answer names the default branch, so where the last fetched copy of it holds the file, readable or not,
# LT_UNKNOWN=1 and LT_WHY say the declaration went unread, and a caller handing over that tracking ref names no
# branch. The run can write that ref, so it only ever WITHHOLDS an answer: no branch name is read from it, and
# without that evidence each caller says what it says in a repository that declares nothing.
#
# THE ROW IS MATCHED WHOLE: git matches an `ls-remote` pattern at the tail of a ref, so a pushed branch named
# `x/refs/heads/land` is listed beside `land`, and ahead of it wherever its name sorts first.
LT_REF=""; LT_SHA=""; LT_WHY=""; LT_UNKNOWN=0
read_declared_tip() { # <runner> <outfile> <remote> <sha of HEAD> [tracking ref of HEAD's branch] -> 0, LT_REF and LT_SHA set, or both empty where nothing is declared
  # 1 with LT_WHY: the declaration is refused, or the remote holds no such branch. 5: the remote did not answer.
  # 124: the runner's wall-clock bound fired. The runner takes `<outfile> <git args…>` and prints nothing.
  local RR_GIT=GIT RR_LANDING="" RR_WHY="" _dt_rc
  LT_REF=""; LT_SHA=""; LT_WHY=""; LT_UNKNOWN=0
  if ! GIT cat-file -e "$4^{commit}" 2>/dev/null; then
    if [ -n "${5:-}" ] && [ -n "$(GIT ls-tree --full-tree "$5" -- .governance/landing-branch 2>/dev/null)" ]; then
      LT_UNKNOWN=1
      LT_WHY="the remote $3 advertises ${4:0:8} for its own HEAD, a commit this clone does not have, so the .governance/landing-branch it may hold could not be read; fetch ${5#"refs/remotes/$3/"} and read again"
    fi
    return 0
  fi
  read_landing_sh "$4" || { LT_WHY=${RR_WHY%.}; return 1; }
  [ -n "$RR_LANDING" ] || return 0
  "$1" "$2" ls-remote --exit-code "$3" "refs/heads/$RR_LANDING"; _dt_rc=$?
  case "$_dt_rc" in
    0|2) ;;   # 2 is git's own "answered, no matching ref"
    124) LT_WHY="the observation of refs/heads/$RR_LANDING, the declared landing branch, was killed by this kit's own wall-clock bound, so its tip is unknown"; return 124 ;;
    *) LT_WHY="the remote $3 did not answer for refs/heads/$RR_LANDING, the declared landing branch, so its tip is unknown"; return 5 ;;
  esac
  LT_SHA=$(awk -F'\t' -v ref="refs/heads/$RR_LANDING" '{ sub(/\r$/, "", $2) } $2 == ref && $1 ~ /^[0-9a-f]+$/ { print $1; exit }' "$2" 2>/dev/null)
  if [ -z "$LT_SHA" ]; then
    LT_WHY=".governance/landing-branch at $4 names $RR_LANDING, and the remote $3 holds no refs/heads/$RR_LANDING"; return 1
  fi
  LT_REF="refs/heads/$RR_LANDING"
  return 0
}

# ------------------------------------------------- the advertised tip, for the two history legs
# TOOL-dUnstuckLanding-17 S1. `pass-order history` and `brief-recorded` grade only the commits the
# closing run adds on top of the tip the REMOTE advertises, and this is the one place either learns
# that tip. ONE bounded `ls-remote --symref --exit-code <remote> HEAD`, and a second for the landing branch
# the advertised commit declares, where it declares one (`read_declared_tip`). Nothing else names the tip:
# never a local ref, never `refs/remotes/<remote>/HEAD`, never an environment variable. Every one of
# those is a value the graded run controls, and a range the run names is a range the run can empty.
# The one variable read, GATE_PUSH_BASE, can only refuse the tip, never supply one (M6 below).
#
# THE BOUNDS ARE THE DRIVER'S, READ AS DATA. `REMOTE_BOUND`, `REMOTE_CONNECT_BOUND` and
# `REMOTE_LOWSPEED_BYTES` are file constants in the driver; this reads their quoted values out of the
# file named by the first argument, the way the kit gate's `core_of` does, and never sources it, since
# a script whose tail runs a verb would run the verb. A constant that does not read is a refusal and
# never a default.
#
# EVERY FAILURE IS A RETURN OF 1 WITH THE REASON IN `ADVH_WHY`, and the caller widens to grading the
# WHOLE history, never to an empty range. An unanswered observation that narrowed the range would be a
# probe reading zero. The refusals: no remote or more than one, a constant that does not read, a fetch
# URL that is not the push URL, no working `timeout -k` (the bound would be inert), the bound firing, a
# remote advertising no HEAD, a landing declaration that cannot be followed or could not be read, a tip the
# push's own ref line contradicts, and an advertised object this clone does not hold.
#
# THE FETCH URL MUST BE THE PUSH URL, and in pre-push the tip must be GATE_PUSH_BASE (closing review
# round 1, M6). `ls-remote` follows `remote.<name>.url` and `insteadOf`, so a run pointing the fetch URL
# at a seeded copy advertising an older tip narrowed both legs while its push went to the real remote.
# The driver's anchor observation refuses that split at fail 25; this reader now widens on it. The
# pre-push hook writes GATE_PUSH_BASE from git's own ref line, the push connection's answer, so a tip
# disagreeing with it is refused. Both tests can only WIDEN: an equal pair narrows nothing it did not.
#
# WHAT THIS DOES NOT DO: share the kit gate's observation or the driver's `read_advertised_tip`. Three
# bounded observations of one advertisement is a known residual, stated in the unit's spec. Nor does it
# defeat a run that points BOTH URLs at one seeded relay, outside pre-push, where nothing ties the tip
# to the push: both are config the run writes, protocol section 9's limit for a check under its uid.
ADVH_SHA=""; ADVH_WHY=""
# CAPTURED THROUGH A FILE, never a command substitution, for the driver's measured reason: a
# substitution waits for the last inherited write end, which a surviving descendant holds while
# `timeout` reports on schedule.
run_history_remote() { # <outfile> <git args…> -> rc (124 = the bound fired); the bounds are its caller's _ah_ locals
  local _hr_out=$1; shift
  timeout -k 5s "$_ah_b" \
    env GIT_TERMINAL_PROMPT=0 \
        "GIT_SSH_COMMAND=ssh -o ConnectTimeout=$_ah_cb -o BatchMode=yes" \
    git -c "$GIT_PIN_REPLACE" -c "$GIT_PIN_GRAFTADV" \
        -c credential.interactive=never \
        -c "http.lowSpeedLimit=$_ah_lb" -c "http.lowSpeedTime=$_ah_b" \
        "$@" >"$_hr_out" 2>/dev/null
}
read_advertised_head() { # driver path -> 0 with ADVH_SHA set · 1 with ADVH_WHY set
  local _ah_drv=${1:-} _ah_k _ah_l _ah_v _ah_b="" _ah_cb="" _ah_lb="" _ah_rems _ah_n _ah_rem _ah_fu _ah_pu _ah_f _ah_rc _ah_sha _ah_ref
  ADVH_SHA=""; ADVH_WHY=""
  if [ -z "$_ah_drv" ] || [ ! -f "$_ah_drv" ]; then
    ADVH_WHY="the driver that holds the remote bounds is not readable: ${_ah_drv:-<none given>}"; return 1
  fi
  for _ah_k in REMOTE_BOUND REMOTE_CONNECT_BOUND REMOTE_LOWSPEED_BYTES; do
    _ah_v=""
    while IFS= read -r _ah_l || [ -n "$_ah_l" ]; do
      _ah_l=${_ah_l%$'\r'}
      case "$_ah_l" in "$_ah_k=\""*'"') _ah_v=${_ah_l#"$_ah_k=\""}; _ah_v=${_ah_v%\"}; break ;; esac
    done < "$_ah_drv"
    # A POSITIVE integer, not merely digits: `timeout 0` DISABLES the bound, and the driver is a
    # tracked file the graded run can commit, so a zero is the unbounded observation by another name.
    case "$_ah_v" in
      ''|*[!0-9]*) ADVH_WHY="the driver's $_ah_k does not read as a single integer, so the remote observation would run unbounded: $_ah_drv"; return 1 ;;
    esac
    if [ "${#_ah_v}" -gt 9 ] || [ "$_ah_v" -le 0 ]; then
      ADVH_WHY="the driver's $_ah_k is not a positive integer a bound can use, and a zero bound is no bound: $_ah_drv"; return 1
    fi
    case "$_ah_k" in
      REMOTE_BOUND) _ah_b=$_ah_v ;;
      REMOTE_CONNECT_BOUND) _ah_cb=$_ah_v ;;
      *) _ah_lb=$_ah_v ;;
    esac
  done
  _ah_rems=$(GIT remote 2>/dev/null)
  _ah_n=$(printf '%s' "$_ah_rems" | grep -c . || true)
  case "${_ah_n:-0}" in
    0) ADVH_WHY="this clone declares no remote to observe"; return 1 ;;
    1) _ah_rem=$_ah_rems ;;
    *) ADVH_WHY="this clone declares $_ah_n remotes, and which one the landing reaches is not this reader's to guess"; return 1 ;;
  esac
  _ah_fu=$(GIT ls-remote --get-url "$_ah_rem" 2>/dev/null); _ah_pu=$(GIT remote get-url --push "$_ah_rem" 2>/dev/null)
  if [ -z "$_ah_fu" ] || [ "$_ah_fu" != "$_ah_pu" ]; then
    ADVH_WHY="the remote $_ah_rem is read from ${_ah_fu:-nothing} and pushed to ${_ah_pu:-nothing}, so a tip read from the first is not the one a push lands on"; return 1
  fi
  if ! timeout -k 1s 10 true >/dev/null 2>&1; then
    ADVH_WHY="this node has no working 'timeout -k', so the remote observation cannot be bounded"; return 1
  fi
  _ah_f=$(mktemp 2>/dev/null) || { ADVH_WHY="no scratch file could be created to capture the remote advertisement"; return 1; }
  run_history_remote "$_ah_f" ls-remote --symref --exit-code "$_ah_rem" HEAD
  _ah_rc=$?
  _ah_sha=$(awk -F'\t' '{ sub(/\r$/, "", $2) } $2 == "HEAD" && $1 ~ /^[0-9a-f]+$/ { print $1; exit }' "$_ah_f" 2>/dev/null)
  # FOLLOWED BEFORE THE COMPARISON BELOW: a push moves the declared branch, so GATE_PUSH_BASE is its tip.
  if [ "$_ah_rc" = 0 ] && [ -n "$_ah_sha" ]; then
    _ah_ref=$(awk -F'\t' '{ sub(/\r$/, "", $2) } $2 == "HEAD" && sub(/^ref: refs\/heads\//, "", $1) { print $1; exit }' "$_ah_f" 2>/dev/null)
    # An unread declaration is said here: compared below, the default branch's tip would only disagree with the push.
    if ! read_declared_tip run_history_remote "$_ah_f" "$_ah_rem" "$_ah_sha" "refs/remotes/$_ah_rem/$_ah_ref" \
       || [ "$LT_UNKNOWN" = 1 ]; then
      rm -f "$_ah_f"; ADVH_WHY=$LT_WHY; return 1
    fi
    _ah_sha=${LT_SHA:-$_ah_sha}
  fi
  rm -f "$_ah_f"
  case "$_ah_rc" in
    0) ;;
    124) ADVH_WHY="the remote observation was killed by the driver's own ${_ah_b}s bound, so the tip is unknown"; return 1 ;;
    2) ADVH_WHY="the remote $_ah_rem answered and advertised no HEAD, so it names no default-branch tip"; return 1 ;;
    *) ADVH_WHY="the remote $_ah_rem did not answer"; return 1 ;;
  esac
  if [ -z "$_ah_sha" ]; then
    ADVH_WHY="the remote $_ah_rem answered and advertised no HEAD, so it names no default-branch tip"; return 1
  fi
  if [ -n "${GATE_PUSH_BASE:-}" ] && [ "$_ah_sha" != "$GATE_PUSH_BASE" ]; then
    ADVH_WHY="the remote advertises ${_ah_sha:0:8} and the push's own ref line names ${GATE_PUSH_BASE:0:8} as the default branch it moves, so the two observations disagree"; return 1
  fi
  if ! GIT rev-parse --verify --quiet "$_ah_sha^{commit}" >/dev/null 2>&1; then
    ADVH_WHY="the remote $_ah_rem advertises ${_ah_sha:0:8}, a tip this clone does not hold; fetch and read again"; return 1
  fi
  ADVH_SHA=$_ah_sha
  return 0
}

# THE RANGE RULE, ONE SPELLING FOR BOTH HISTORY LEGS (TOOL-dUnstuckLanding-17 S2). RANGE mode when the
# advertised tip resolves AND HEAD carries at least one commit the tip does not; every commit walk the
# leg makes then excludes the tip's history. Otherwise WHOLE mode, which grades what the leg always
# graded, and the reason is named so WHOLE is never silent. Sets HR_MODE (range|whole), HR_TIP (the
# tip, RANGE only), HR_EXCL (the `^<tip>` token, empty in WHOLE) and HR_FIELD, the summary field.
HR_MODE=whole; HR_TIP=""; HR_EXCL=""; HR_FIELD=""
read_history_range() { # driver path -> sets HR_MODE, HR_TIP, HR_EXCL, HR_FIELD; always returns 0
  local _hr_n _hr_h
  HR_MODE=whole; HR_TIP=""; HR_EXCL=""
  if ! read_advertised_head "$1"; then
    HR_FIELD="range whole (the tip did not resolve: $ADVH_WHY)"; return 0
  fi
  _hr_n=$(GIT rev-list --count "$ADVH_SHA..HEAD" 2>/dev/null)
  case "$_hr_n" in ''|*[!0-9]*) _hr_n=0 ;; esac
  if [ "$_hr_n" -eq 0 ]; then
    HR_FIELD="range whole (HEAD carries nothing the tip ${ADVH_SHA:0:8} lacks)"; return 0
  fi
  _hr_h=$(GIT rev-parse HEAD 2>/dev/null)
  HR_MODE=range; HR_TIP=$ADVH_SHA; HR_EXCL="^$ADVH_SHA"
  HR_FIELD="range ${ADVH_SHA:0:8}..${_hr_h:0:8}"
  return 0
}

# ----------------------------------------------- is a commit touching a path reachable from here
# TOOL-dDerivedDocket-54. Given a COMMIT, a BASE and a PATH: is a commit since BASE that touched PATH
# reachable from COMMIT? The terminal-record exclusion asks it once per PARENT of each merge on a
# witness's tail and reads the pair of answers, so the subject is always a parent - and a parent may
# itself be a merge, which is the one subject at which the two spellings of this walk disagree.
#
# THREE ANSWERS, AND THE THIRD IS NOT THE SECOND. Status 0 is yes. Status 1 is no: the walk ran to
# completion and reached none, which is the answer the caller's fail-closed rule trusts. Status 2 is
# CANNOT ANSWER, with one stderr line naming the commit and the path - the channel `pass_commit`
# uses for the same shape - and stdout stays empty on every answer. A caller that folds 2 into 1
# turns a broken probe into a confident negative, so read the status with `case`, never with `if`.
#
# THE WALK IS UNSIMPLIFIED ON PURPOSE, and the path restriction does not make the flag redundant: a
# path-limited walk prunes every other side of a merge that is TREESAME to one side for that path,
# so a parent that is itself a merge resolving the path back to one side's content answers NO for a
# touching commit it does reach - and what comes back is EXISTENCE only, never which commit, and
# never who wrote either side.
# Measured in a scratch repo on git 2.54.0: from such a nested-merge parent the simplified walk
# prints nothing and `--full-history` prints the merge, while from a plain parent the two agree, so
# the flag changes the answer only where the pruning does. The drift report's product-commit walk
# records the same class for the same flag.
#
# BASE IS REFUSED BEFORE THE WALK unless it RESOLVES TO A COMMIT, and a non-empty test is not that
# test. The caller reads BASE out of the record being graded, so the run supplies it. An empty BASE
# under the range spelling is `HEAD..<commit>`, which exits 0 printing nothing - byte-identical to an
# honest no. A blob or tree sha is a legal object, so `^<object>` excludes no commit and the walk
# answers a confident YES over the whole history. The two fail in OPPOSITE directions, which is why
# one refusal in front of the walk covers both and neither is left to whatever the walk prints.
#
# IT CHECKS THAT BASE IS A COMMIT, NEVER THAT IT IS THE RIGHT ONE. A run-written BASE naming another
# real commit moves the range, and this answers faithfully over the moved range; whether the record
# pins the commit it should is the leg's check 9, not a question this predicate can ask.
#
# A SHALLOW CLONE CANNOT ANSWER. Both ends of the range are computed over grafted roots there: the
# walk from COMMIT can stop short of a touching commit, and "not reachable from BASE" can hold for a
# commit that is BASE's ancestor through history the clone does not have - a wrong answer of either
# sign, so neither is given.
#
# THE PATH IS ONE PATH. A pathspec is a pattern language, and a glob or `:(exclude)` in the value
# would widen or invert the question, so the walk runs under `--literal-pathspecs`.
#
# `--max-count=1` prints one commit at most, so a yes never enumerates the range into this shell. A
# no walks the whole range, and a bound on that belongs to the caller's budget.
check_touching_commit_reachable() { # commit · base · path -> status 0 yes · 1 no · 2 cannot answer
  _tc_c=$1; _tc_b=$2; _tc_p=$3
  _tc_why="lib-unattended: check_touching_commit_reachable cannot answer for commit [$_tc_c] and path [$_tc_p]"
  case $_tc_b in
    *[![:space:]]*) ;;
    *) printf '%s: the BASE is empty or blank, so no walk was started over a range nobody resolved\n' "$_tc_why" >&2
       return 2 ;;
  esac
  _tc_bs=$(GIT rev-parse --verify --quiet "$_tc_b^{commit}" 2>/dev/null) || _tc_bs=""
  if [ -z "$_tc_bs" ]; then
    printf '%s: the BASE [%s] does not resolve to a commit, and a BASE that is not one excludes nothing from the walk\n' "$_tc_why" "$_tc_b" >&2
    return 2
  fi
  _tc_cs=""
  [ -n "$_tc_c" ] && { _tc_cs=$(GIT rev-parse --verify --quiet "$_tc_c^{commit}" 2>/dev/null) || _tc_cs=""; }
  if [ -z "$_tc_cs" ]; then
    printf '%s: the commit does not resolve to a commit in this history\n' "$_tc_why" >&2
    return 2
  fi
  case $_tc_p in
    *[![:space:]]*) ;;
    *) printf '%s: the path is empty or blank, and an empty pathspec is not a path\n' "$_tc_why" >&2
       return 2 ;;
  esac
  case $(GIT rev-parse --is-shallow-repository 2>/dev/null) in
    false) ;;
    true) printf '%s: this clone is shallow, so both ends of the range are computed over grafted history\n' "$_tc_why" >&2
          return 2 ;;
    *) printf '%s: this repository could not say whether it is shallow\n' "$_tc_why" >&2
       return 2 ;;
  esac
  _tc_hit=$(GIT --literal-pathspecs rev-list --full-history --max-count=1 "$_tc_cs" "^$_tc_bs" -- "$_tc_p" 2>/dev/null) || {
    printf '%s: the walk itself failed, so its empty output is not a completed walk\n' "$_tc_why" >&2
    return 2
  }
  [ -n "$_tc_hit" ] && return 0
  return 1
}

# ------------------------------------------------------------------------ the grant grammar
# TOOL-dDerivedDocket-19 S3. A build README may carry ONE front-matter key, `may:`, whose value is one
# physical line of space-separated GRANTS or the single word `none`. A grant is a decision id in the
# grammar `expand_id_runs` reads, or a repo-relative PATH: no leading `/`, no `..` segment, no
# backslash, and a `/` or a file extension somewhere in it. Either may be bare or wrapped in
# backticks, the form an ask row's `may` clause uses, so an owner copying a proposal verbatim and one
# typing it bare pin the SAME bytes.
#
# ONE FUNCTION, TWO CALLERS, and that is why it is here. `--preflight` normalises the README's line
# into the pinned `may:` fact and the leg normalises the same line again to compare against that
# fact. Two spellings would make the comparison depend on how the owner copied the grant, and the leg
# would then red an honest record or pass a forged one according to a backtick.
#
# STATUS 0 prints the grants, backticks stripped and one space apart, or `none`. STATUS 1 prints the
# ONE token it refused, as written, so the refusal can name it — nothing when the value is empty.
# `none` beside a grant is refused like any other token that is neither an id nor a path: a value
# that says both "nothing" and "this" has no honest reading.
#
# WHAT IT DOES NOT CHECK: that an id RESOLVES in the decision log, or that a path EXISTS. It is a typo
# guard over shape, and whether a grant covers a given change is the run's M3 judgement, which no
# code here observes. Split by `read -a`, never by an unquoted expansion, so a token that happens to
# be a glob is refused as the token it is rather than expanded into file names.
parse_grants() { # may: value -> status 0 the grants (or `none`) · status 1 the refused token
  local _pg_w _pg_t _pg_s _pg_out=""
  load_slug_class || return 2
  read -r -a _pg_w <<<"$1"
  [ "${#_pg_w[@]}" -gt 0 ] || return 1
  if [ "${#_pg_w[@]}" = 1 ] && [ "${_pg_w[0]}" = none ]; then printf 'none'; return 0; fi
  for _pg_t in "${_pg_w[@]}"; do
    _pg_s=$_pg_t
    case $_pg_s in \`?*\`) _pg_s=${_pg_s#\`}; _pg_s=${_pg_s%\`} ;; esac
    if ! [[ $_pg_s =~ ^${UNIT_ID_ERE}$ ]]; then
      case $_pg_s in
        /*|*\\*|*\`*|..|../*|*/..|*/../*) printf '%s' "$_pg_t"; return 1 ;;
        */*|*?.?*) ;;
        *) printf '%s' "$_pg_t"; return 1 ;;
      esac
    fi
    _pg_out="$_pg_out${_pg_out:+ }$_pg_s"
  done
  printf '%s' "$_pg_out"
}

# ------------------------------------------- the terminal record's exclusions, read by content
# TOOL-dDerivedDocket-19 section 4 and section 8 F8. Given a terminal record's WITNESS, its BASE and
# its RUN-STATE PATH: the tips `read_run_commits` must exclude so that what is left is the commits the
# run itself made. Unit 22's S17 applies the same function to a landing commit.
#
# THE RUN SIDE OF A MERGE IS READ BY CONTENT, never by parent order and never from a default-branch
# tip. At every two-parent commit on the witness's tail, the witness included, the parent from which
# a commit since BASE touching the run-state path is reachable is the run's side: the other parent is
# printed as an exclusion and the walk descends the run side, so nested merges are read in turn. That
# one rule reads unit 2's prepared merge, a plain reconcile on the run branch, the primary lander's
# `--no-ff` landing merge and push-main's own reconcile on the default branch, whichever parent each
# puts the run on. A single-parent commit passes the walk to its parent.
#
# THE RUN-STATE PATH IS THE BUILD FOLDER'S `RUN.md`, even for an archived record: every record commit
# the run made touched that path, and rotation happens after them.
#
# IT STOPS, ADDING NOTHING, where it cannot tell — the fail-closed direction, because an exclusion
# nobody earned removes a run commit from the arm's range. That is a merge where neither parent or
# both reach such a commit, a commit BASE holds, a root, and a commit with more than two parents.
# The walk is bounded by the witness's history since BASE, read ONCE with `rev-list --parents` into
# this shell rather than one git call per step.
#
# STATUS 0 is a completed walk; the exclusions are on stdout, one per line. STATUS 2 is CANNOT
# ANSWER: the witness or BASE does not resolve, or a reachability probe could not answer — its own
# reason line is on stderr — and whatever was printed before that point stands, fewer exclusions
# rather than invented ones. It makes no remote observation, so a stale tip moves no terminal range.
#
# STATED RESIDUAL: it tells a merge's sides by where the record's commits are, not by who made the
# other commits. A side carrying run commits but no commit touching the run-state path since BASE
# reads as default-branch content, and only a branch forked outside the run's history has that shape.
read_run_exclusions() { # witness · base · run-state path -> the exclusion tips, one per line · status 0 read · 2 cannot answer
  local _re_w="${1:-}" _re_b="${2:-}" _re_p="${3:-}" _re_ws _re_bs _re_map _re_cur _re_par _re_p1 _re_p2 _re_rest _re_r1 _re_r2
  _re_ws=$(GIT rev-parse --verify --quiet "$_re_w^{commit}" 2>/dev/null) || _re_ws=""
  _re_bs=$(GIT rev-parse --verify --quiet "$_re_b^{commit}" 2>/dev/null) || _re_bs=""
  if [ -z "$_re_w" ] || [ -z "$_re_b" ] || [ -z "$_re_ws" ] || [ -z "$_re_bs" ]; then
    printf 'lib-unattended: read_run_exclusions cannot answer for witness [%s] and base [%s]: one of them does not resolve to a commit\n' "$_re_w" "$_re_b" >&2
    return 2
  fi
  _re_map=$(GIT rev-list --parents "$_re_ws" "^$_re_bs" 2>/dev/null) || {
    printf 'lib-unattended: read_run_exclusions cannot answer for witness [%s]: the walk of its history since BASE failed\n' "$_re_w" >&2
    return 2
  }
  _re_map=$'\n'"$_re_map"$'\n'
  _re_cur=$_re_ws
  while :; do
    # A COMMIT OUTSIDE THE MAP IS ONE BASE HOLDS, because the map is exactly the witness's history
    # not reachable from BASE. The line is `<commit> <parent>…`, so a match on "\n<commit>" is a
    # match at the start of that commit's own line and never inside another's parent list.
    case $_re_map in *$'\n'"$_re_cur"*) ;; *) break ;; esac
    _re_par=${_re_map#*$'\n'"$_re_cur"}
    _re_par=${_re_par%%$'\n'*}
    read -r _re_p1 _re_p2 _re_rest <<<"$_re_par"
    if [ -z "$_re_p1" ] || [ -n "$_re_rest" ]; then break; fi
    if [ -z "$_re_p2" ]; then _re_cur=$_re_p1; continue; fi
    check_touching_commit_reachable "$_re_p1" "$_re_bs" "$_re_p"; _re_r1=$?
    check_touching_commit_reachable "$_re_p2" "$_re_bs" "$_re_p"; _re_r2=$?
    if [ "$_re_r1" = 2 ] || [ "$_re_r2" = 2 ]; then return 2; fi
    if [ "$_re_r1" = 0 ] && [ "$_re_r2" = 1 ]; then
      printf '%s\n' "$_re_p2"; _re_cur=$_re_p1
    elif [ "$_re_r1" = 1 ] && [ "$_re_r2" = 0 ]; then
      printf '%s\n' "$_re_p1"; _re_cur=$_re_p2
    else
      break
    fi
  done
  return 0
}

# ------------------------------------------------------------ the derived terminal (unit 22)
# TOOL-dDerivedDocket-22, owner ruling D12-i2. A LANDING record whose OWN commit is reachable from
# the tip the remote advertises is landed, and that is DERIVED by the readers rather than written by
# a verb after the push. These four answer the parts both the driver and the gate leg must agree on.
#
# THE LANDING COMMIT, found by CONTENT and never by subject or by walking back. The in-place close
# commits under a fixed subject and a primary close under whatever the agent wrote, so a subject key
# finds one mode's records. And the run-state path is REUSED after a rotation, so walking the path's
# history back to the newest LANDING copy passes a staged, uncommitted LANDING and finds an EARLIER
# run's landing commit - which is on the remote, and would derive the new run landed.
#
# So: the record must match HEAD's copy, and HEAD's copy must read `phase: LANDING`; then the answer
# is the commit that last changed the path, as HEAD's history simplifies it. A staged LANDING has no
# landing commit and cannot derive, which is right: no history a remote could carry holds it. An
# unreadable HEAD copy is NOT LANDING, never read as one. Status 1 prints nothing.
#
# THE SEVEN LEASE-FACT LINES, and nothing else, may differ. `keepalive`, `session`, `pid`, `host`,
# `pid-image` and `lease-utc` are the lines `write_lease` writes together, and `prior-session` the
# one the holder row writes beside them (TOOL-aGraftedHelix-20); a difference that adds,
# removes or rewrites only those holds, and an equal file holds trivially. The header lines before
# the first hunk are git's, never the file's, so the scan starts at the first `@@`. Two callers and
# no third: `read_landing_commit` below, and `--landed`'s `primary` clean check in the driver.
check_lease_only_diff() { # run-state file -> 0 when it differs from HEAD in lease-fact lines alone
  local _ld_f="${1:-}" _ld_d
  [ -n "$_ld_f" ] || return 1
  _ld_d=$(GIT diff -U0 HEAD -- "$_ld_f" 2>/dev/null) || return 1
  [ -n "$_ld_d" ] || return 0
  printf '%s\n' "$_ld_d" | awk '
    /^@@ / { h = 1; next }
    !h { next }
    /^\\/ { next }
    /^[+-]/ { l = substr($0, 2); sub(/\r$/, "", l)
              if (l !~ /^(keepalive|session|pid|host|pid-image|lease-utc|prior-session):( |$)/) bad = 1 }
    END { exit bad ? 1 : 0 }'
}

# "MATCH" IS `check_lease_only_diff`, not byte equality (TOOL-dDerivedDocket-61 S8). `--resume
# --keepalive-id` re-binds a pushed landing `--landed` has not yet observed, and that re-bind rewrites
# the lease-fact lines of a record the push already carried. Committing it would move HEAD off
# the pushed tip, so it stays a working-copy difference, and a difference confined to those seven lines
# is read as none. Every other byte, the phase line among them, must still match.
#
# TOOL-dUnstuckLanding-14 S1 - THE OPTIONAL SECOND ARGUMENT is the hand-off code list, and with it
# HEAD's copy may also read `phase: HELD` under a `hold-code` in that list: the hand-off commit is
# the run's last act on its own branch, so a landing that carries it carries the work it hands off.
# Both callers pass the driver's own constant, so the list is spelled once. Without the argument
# nothing changes: a HELD copy is no landing.
read_landing_commit() { # run-state file · [hand-off codes] -> the commit that carries it, or status 1
  local _lc_f="${1:-}" _lc_ph _lc_c _lc_hc
  [ -n "$_lc_f" ] || return 1
  check_lease_only_diff "$_lc_f" || return 1
  _lc_ph=$(GIT show "HEAD:$_lc_f" 2>/dev/null | extract_run_facts | sed -n 's/^phase: *//p' | head -1 | tr -d '\r')
  if [ "$_lc_ph" = HELD ] && [ -n "${2:-}" ]; then
    _lc_hc=$(GIT show "HEAD:$_lc_f" 2>/dev/null | extract_run_facts | sed -n 's/^hold-code: *//p' | head -1 | tr -d '\r')
    case " $2 " in *" $_lc_hc "*) [ -n "$_lc_hc" ] && _lc_ph=LANDING ;; esac
  fi
  [ "$_lc_ph" = LANDING ] || return 1
  _lc_c=$(GIT log -1 --format=%H HEAD -- "$_lc_f" 2>/dev/null)
  [ -n "$_lc_c" ] || return 1
  printf '%s\n' "$_lc_c"
}

# THE DATE A RECORD'S OWN RUN BEGAN, for a cutoff that grandfathers by age. It answers a DATE, never
# a sha: `resolve_introducing_commit` in the leg answers the sha a re-derivation needs and refuses
# `--follow` for it, which is a different question with a different ruling (TOOL-dDerivedDocket-52).
#
# `--follow` IS WHAT KEEPS A ROTATION FROM RE-DATING A RECORD. Without it an archived record dates to
# the rotation commit that added its archived name, which moves a pre-cutoff record into the graded
# set: aPacedTurnstile's `RUN.LANDED.a1fd98d8.md` reads 2026-08-20 without it and 2026-08-18 with it.
#
# WHAT `--follow` DOES NOT DO, and the direction of its error. It takes the OLDEST add along the
# followed history, so an archive in a folder that rotated more than once can date to an EARLIER
# run's first commit. Where the cutoff grandfathers by age that errs toward the laxer rule. Where the
# record's own rows need the later rule, as a fold row past SPEC_FOLD_CUTOFF does, it is a permanent
# red on an append-only archive, which is what `tenancy` below exists for.
#
# THE FLOOR, for the LIVE path. A live `RUN.md` in a folder that has rotated is recorded `M` at the
# rotation and never re-added, so its oldest add is the PREVIOUS run's preflight and the record would
# grade older than it is. Its tenancy of the path began at the newest FIRST TOUCH of an archived
# sibling in the same folder - the rotation - so the date is floored there. First touch rather than
# an add search, because a rotation landing inside a merge records no add at all.
#
# `nofloor` SKIPS THE FLOOR, for a cutoff that predates it. Flooring moves a live record YOUNGER,
# into a graded set it was never graded by, and where that record is already terminal no verb may
# add what the cutoff asks for; the caller that passes it says which record that would be.
#
# `tenancy` FLOORS A ROTATED PATH TOO, by the newest first touch of a sibling archive that HISTORY
# places before the path's own first touch, so a record dates to the run that wrote it. It is an
# opt-in for the one cutoff whose grandfathered rule is the stricter one: as a default it would move
# every archive under LANDED_FACTS_CUTOFF into a graded set no verb can repair. "Before" is ancestry
# and never `%cs`: two rotations can land on one day, and a day compare would floor the first archive
# on the second and read its pre-cutoff run as past the cutoff. A first archive has no such sibling.
# The floor reads an archive's first touch, so a file named like one moves the record beside it,
# which is why check 2 reds an archive added on or after that cutoff that no rotation wrote.
#
# `--follow` ALSO FOLLOWS COPIES: at a record's first commit it may continue into another file that
# shares more than half its lines, and date by that one's add. On a real history the source is the
# older file, so the error is again toward grandfathering.
#
# THE WALK STARTS AT every commit that adds the path, and not at HEAD (TOOL-aBusyIdler-4). Git cannot
# prune a `--follow` walk, so from HEAD it compares every commit with its parent, and the ones above
# the newest add print nothing. The adds come from a pruned read. ALL of them are handed over, because
# one alone loses an answer HEAD gives. Added, removed, then added again as a copy of an older file: the
# oldest touch and the oldest add both read the path's own first add, not the older file's date. First
# entered inside a merge commit, removed, then added again: the oldest touch is that merge, which is no
# add, and it reads nothing, which a caller takes for NEW. With no add at all, `--stdin` is empty and
# git starts at HEAD.
# IT IS NOT THE WALK FROM HEAD, and the two CAN DIFFER wherever the path has more than one add, or where
# a merge joins a line of history that lacks the path. This walk's date can then be earlier or later than
# HEAD's, and no caller is promised either. Three shapes were seen to differ: a merge joining a line that
# lacks the path and holds a similar file, which this walk never enters; a merge of two lines that both
# add the path; and a path removed and added again with commit dates out of order.
#
# NOTHING PRINTED is "this path has no committed history", which a caller reads as NEW - the one
# thing a record with no first commit certainly is.
read_first_commit_date() { # record path · [nofloor|tenancy] -> YYYY-MM-DD, or nothing
  local _fd_p="${1:-}" _fd_d _fd_s _fd_h _fd_t _fd_own="" _fd_floor=""
  [ -n "$_fd_p" ] || return 0
  _fd_d=$(GIT log --full-history --diff-filter=A --format=%H -- "$_fd_p" 2>/dev/null | GIT log --stdin --follow --diff-filter=A --format=%cs -- "$_fd_p" 2>/dev/null | tail -1)
  if [ "${_fd_p##*/}" != RUN.md ] && [ "${2:-}" = tenancy ]; then
    _fd_own=$(GIT log --full-history --format=%H -- "$_fd_p" 2>/dev/null | tail -1)
  fi
  if { [ "${_fd_p##*/}" = RUN.md ] && [ "${2:-}" != nofloor ]; } || [ -n "$_fd_own" ]; then
    while IFS= read -r _fd_s; do
      [ -n "$_fd_s" ] && [ "$_fd_s" != "$_fd_p" ] || continue
      _fd_h=$(GIT log --full-history --format='%H %cs' -- "$_fd_s" 2>/dev/null | tail -1)
      [ -n "$_fd_h" ] || continue
      if [ -n "$_fd_own" ]; then
        [ "${_fd_h%% *}" != "$_fd_own" ] || continue
        GIT merge-base --is-ancestor "${_fd_h%% *}" "$_fd_own" 2>/dev/null || continue
      fi
      _fd_t=${_fd_h#* }
      if [ -z "$_fd_floor" ] || [[ "$_fd_t" > "$_fd_floor" ]]; then _fd_floor=$_fd_t; fi
    done < <(GIT ls-files -- "${_fd_p%/*}/RUN.*.md" 2>/dev/null)
  fi
  if [ -n "$_fd_floor" ] && { [ -z "$_fd_d" ] || [[ "$_fd_floor" > "$_fd_d" ]]; }; then _fd_d=$_fd_floor; fi
  printf '%s' "$_fd_d"
}

# IS THIS RECORD GRADED by the landed fact-set arm. Status 0 graded · 1 grandfathered · 2 the arm is
# OFF because the cutoff is blank. A record with no committed history is graded: nothing that has
# not been committed yet can predate a cutoff that has.
#
# THE LAST COMMIT FIRST, because it is one cheap walk and the first-commit read is a `--follow` walk
# per record: a path nothing wrote to at or after the cutoff cannot have begun after it, and on this
# repo that answers almost every record. Its stated limit is a history whose commit DATES run
# backwards along its parents, where the shortcut can grandfather a record the full read would grade.
#
# A STAGED ROTATION ANSWERS FIRST. `--preflight` stages it and the spec commit uses `git commit
# --only`, so a `RUN.md` can reach a spec exit uncommitted, and the shortcut would read the PREVIOUS
# tenant's last commit. A staged archive beside the record means a new tenant with no committed
# history, which is the sentence above. A record with no opt-in reaches this too, and none can differ:
# `--preflight`'s own call runs before the rotation is staged, and the leg's needs a LANDED or LANDING
# population, which a new tenant's record is not. The test is `read_pinned_base`'s, and a
# `--name-status` read of `RUN.md` never fires, because a staged rotation records that path `M`.
#
# The third argument is `read_first_commit_date`'s second, and an empty one is the default read.
check_landed_facts_due() { # record path · cutoff · [tenancy] -> 0 graded · 1 grandfathered · 2 off
  local _ld_d _ld_l
  [ -n "${2:-}" ] || return 2
  if [ "${1##*/}" = RUN.md ] \
     && [ -n "$(GIT diff --cached --name-only --diff-filter=A -- "${1%/*}/RUN.*.md" 2>/dev/null)" ]; then
    return 0
  fi
  _ld_l=$(GIT log -1 --format=%cs -- "$1" 2>/dev/null)
  [ -n "$_ld_l" ] && [[ "$_ld_l" < "$2" ]] && return 1
  _ld_d=$(read_first_commit_date "$1" "${3:-}")
  [ -z "$_ld_d" ] && return 0
  [[ "$_ld_d" < "$2" ]] && return 1
  return 0
}

# TOOL-aQuotedBrief-4 S1 - PROMPT_BRIEF_CUTOFF AS THE CONF AT A COMMIT DECLARES IT, read the
# SPEC_AUDIT_DEFAULT way in check_authorization and for its reasons: the working copy is a file the run
# commits itself, so a run that blanked the key, or moved it past its README's `opened:`, turned off
# the grading of its own brief (closing review round 1, H1 and M1). The key is BLANKED first, so a
# conf predating it cannot inherit the working copy's value through the environment; the sentinel is
# printed FROM INSIDE the eval'd text, on a descriptor the blob's own redirect does not cover, so it
# appears iff evaluation reached the end whatever the last statement's status. The TWO newlines of
# glue are that read's: without the first a blob ending in a comment swallows the printf, without the
# second a last line ending in a backslash continuation joins the sentinel as a temp-env prefix.
# Prints the value and returns 0, prints nothing for an ABSENT blob (off), and returns 2 for a blob
# that ends before the read - a return, an exit, an unbound reference, a syntax error - or for no
# commit at all, since an unknown side is not an absent key.
# TOOL-aRoutedQuill-7 S1 - the optional second argument names a sibling date key read the same way,
# PROMPT_BRIEF_SKELETON_CUTOFF; it is only ever a literal from this file, never a conf value.
read_brief_cutoff() { # commit · key -> the value on stdout · 2 when it cannot be known
  local _cf _v _k=${2:-PROMPT_BRIEF_CUTOFF}
  [ -n "${1:-}" ] || return 2
  _cf=$(GIT show "$1:.unattended.conf" 2>/dev/null) || return 0
  _v=$( eval "$_k=''"; exec 3>&1
        eval "$_cf"$'\n\n''printf "OK %s" "${'"$_k"':-}" >&3' >/dev/null 2>&1 )
  case "$_v" in "OK "*) printf '%s' "${_v#OK }" ;; *) return 2 ;; esac
}

# THE SPEC_FOLD_CUTOFF ONE RECORD ANSWERS TO (TOOL-dFoldedAudit-9), read from the conf blob at the
# default-branch side of its BASE, for PROMPT_BRIEF_CUTOFF's reason: a run that wrote the key moved
# itself onto the fold rule, and a run that blanked it stepped off it. The driver and check 2 both call
# this, so one record gets one date.
#
# THE MERGE-BASE IS UNCONDITIONAL. `check_authorization` selects on an ANCHOR_KIND it derived in its own
# shell, and a later verb holds only the recorded `anchor-kind`, a value the run wrote. Nothing has to
# select: on the first anchor BASE is an ancestor of the anchor, so the merge-base is BASE.
#
# NO RUN-STATE FILE READS THE SOURCED CONF, because an attended caller has no BASE and has an owner.
# UNKNOWN IS NEVER OFF: a record with no `base:`, a merge-base git cannot answer, a blob that ends before
# the read and a value that is no date each return 2, and every caller refuses. Blank is a real answer.
#
# WHAT IT DOES NOT CHECK. An absent `anchor-sha:` reads at `base:`, a branch for fixtures, because every
# tracked record with a spec row carries the fact. A run that deletes it and wrote its own BASE reads a
# date it chose, and one whose `base:` then resolves to nothing reads as an absent blob, so blank. The
# edit shows in the diff, and check 9 still grades the BASE.
read_fold_cutoff() { # run-state file -> the value on stdout · 2 when it cannot be known
  local _fc_f _fc_b _fc_a _fc_c _fc_v
  [ -f "$1" ] || { printf '%s' "${SPEC_FOLD_CUTOFF:-}"; return 0; }
  _fc_f=$(extract_run_facts < "$1" | awk '{ sub(/\r$/, "") } /^base:/ && !sb { sb = 1; b = substr($0, 6); sub(/^ +/, "", b) } /^anchor-sha:/ && !sa { sa = 1; a = substr($0, 12); sub(/^ +/, "", a) } END { print b "|" a }')
  _fc_b=${_fc_f%%|*}; _fc_a=${_fc_f#*|}
  [ -n "$_fc_b" ] || return 2
  _fc_c=$_fc_b
  [ -z "$_fc_a" ] || _fc_c=$(GIT merge-base "$_fc_a" "$_fc_b" 2>/dev/null) || _fc_c=""
  _fc_v=$(read_brief_cutoff "$_fc_c" SPEC_FOLD_CUTOFF) || return 2
  case "$_fc_v" in ""|[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) printf '%s' "$_fc_v" ;; *) return 2 ;; esac
}

is_terminal() { case " $PHASES_TERMINAL " in *" $1 "*) return 0;; esac; return 1; }
# AN HONEST ROTATION: <commit> adds only archives named `RUN.<PHASE>.<8 hex>.md`, each hex the prefix
# of the blob it adds, and its parent's committed record is one `--preflight` retires.
check_honest_rotation() { # commit · run-state file -> 0 when it is one
  local c=$1 rel=$2 dir p n=0 blob
  dir=${rel%/RUN.md}
  while IFS= read -r p; do
    [ -n "$p" ] || continue
    n=$((n + 1))
    [[ "${p##*/}" =~ ^RUN\.[A-Z]+\.([0-9a-f]{8})\.md$ ]] || return 1
    blob=$(GIT rev-parse -q --verify "$c:$p" 2>/dev/null) || return 1
    [ "${blob:0:8}" = "${BASH_REMATCH[1]}" ] || return 1
  done < <(GIT diff-tree --root --no-commit-id --no-renames -r --diff-filter=A --name-only "$c" -- "$dir/RUN.*.md" 2>/dev/null)
  [ "$n" -gt 0 ] && check_retired_blob "$c^:$rel"
}
# A RECORD `--preflight` RETIRES, read from a committed blob: a terminal phase; a LANDING or a HELD
# hand-off, each retired once it derives LANDED, its archive then reading LANDED; or `abandoned`
# beside `work-landed-at`. A shape, not a derivation: the derivation needs the tip it was made at.
check_retired_blob() { # rev:path -> 0 when that blob is one
  local ph
  ph=$(read_blob_fact "$1" phase)
  [ -n "$ph" ] || return 1
  if is_terminal "$ph" || [ "$ph" = LANDING ] || [ "$ph" = HELD ]; then return 0; fi
  [ -n "$(read_blob_fact "$1" abandoned)" ] && [ -n "$(read_blob_fact "$1" work-landed-at)" ]
}
read_blob_fact() { # rev:path · key -> that key's value in the blob's Run facts section
  GIT show "$1" 2>/dev/null | extract_run_facts | K="$2:" awk 'index($0, ENVIRON["K"]) == 1 { v = substr($0, length(ENVIRON["K"]) + 1); sub(/\r$/, "", v); sub(/^ +/, "", v); print v; exit }'
}

# THE LANDED FACT SET, one predicate for two callers: the leg's fact-set arm, and `--preflight`,
# which refuses to retire a record that arm would then red for ever. Three populations, each named
# for what makes a record belong to it:
#
#   landed   a recorded LANDED with no `landed-derived` - `--landed` wrote it, so it carries every fact
#            that verb writes: `landed-anchor`, `units-at-landing`, `unpushed-at-landing`
#   derived  a recorded LANDED carrying `landed-derived`, which only the rotation writes - the roster
#            the close froze, and the derivation itself
#   landing  a committed LANDING under in-place landing - the roster `--close` froze beside the phase
#   attended a recorded LANDED carrying `landed-by: attended` - a hand-off an owner landed, written by
#            `--settle` or the rotation: the hand-off's roster, the derivation, and who landed it
#            (TOOL-dUnstuckLanding-14 S8)
#
# `asks-at-landing` is not here: the freeze-presence arm grades it, and one fact graded by two arms
# is two answers to one question. PRESENCE of the key line is the test; a value is a record's own.
# Prints the missing keys, space-separated, and nothing when the set is complete.
read_missing_landed_facts() { # record file · landed|derived|landing|attended -> the missing keys
  local _mf_f="${1:-}" _mf_k _mf_want _mf_out=""
  case "${2:-}" in
    landed)  _mf_want="landed-anchor units-at-landing unpushed-at-landing" ;;
    derived) _mf_want="units-at-landing landed-derived" ;;
    landing) _mf_want="units-at-landing" ;;
    attended) _mf_want="units-at-landing landed-derived landed-by" ;;
    *) return 2 ;;
  esac
  for _mf_k in $_mf_want; do
    { extract_run_facts < "$_mf_f"; } 2>/dev/null | grep -q "^$_mf_k:" || _mf_out="$_mf_out${_mf_out:+ }$_mf_k"
  done
  printf '%s' "$_mf_out"
}

# TOOL-dUnstuckLanding-14 S4 - DID THIS RUN'S WORK LAND, decided by CONTENT and never by witness
# ancestry. `--abort` writes `witness` = HEAD and commits the record on top of it, so every record
# read from the tip has its witness on the tip by construction, and a witness equal to `base`, or
# taken from another tree's commit, is on every later tip too (review item H1). Landed is all three:
#
#   (i)   the witness is not an ancestor of `base`, and `base..witness` holds at least one commit
#         ATTRIBUTABLE to the run: its subject names the slug as a word, or it touches the build folder;
#   (ii)  every attributable commit is an ancestor of the tip;
#   (iii) no commit on the tip's first-parent line since the witness carries a `This reverts commit
#         <sha>` line naming one of them, or naming a merge that brought one of them onto the tip.
#
# 0 landed · 1 not landed · 2 UNDECIDABLE, the reason in WL_WHY either way. A missing `base`, a
# `base`, `witness` or tip this clone cannot resolve, or a range git will not walk is undecidable,
# never a guess. Two callers, `--settle` and the leg's check 15, so the writer and the grader cannot
# disagree about one record. The slug and folder come from the record's path, `<builds>/<slug>/RUN*.md`.
# CALLED AS A PLAIN COMMAND: WL_WHY is a global, and a substitution would discard it.
WL_WHY=""
check_work_landed() { # record file · advertised tip -> 0 landed · 1 not · 2 undecidable; WL_WHY
  local _wl_f="${1:-}" _wl_t="${2:-}" _wl_b _wl_w _wl_d _wl_s _wl_all _wl_own _wl_c _wl_x="" _wl_n=0 _wl_log _wl_rv
  local _wl_p1 _wl_p2 _wl_a
  WL_WHY=""
  _wl_b=$({ extract_run_facts < "$_wl_f"; } 2>/dev/null | sed -n 's/^base: *//p' | head -1 | tr -d '\r')
  _wl_w=$({ extract_run_facts < "$_wl_f"; } 2>/dev/null | sed -n 's/^witness: *//p' | head -1 | tr -d '\r')
  [ -n "$_wl_b" ] || { WL_WHY="the record carries no base fact, so the run's own range cannot be opened"; return 2; }
  GIT rev-parse --verify --quiet "$_wl_b^{commit}" >/dev/null 2>&1 \
    || { WL_WHY="its base $_wl_b does not resolve in this clone"; return 2; }
  GIT rev-parse --verify --quiet "${_wl_w:-none}^{commit}" >/dev/null 2>&1 \
    || { WL_WHY="its witness ${_wl_w:-none} does not resolve in this clone"; return 2; }
  GIT rev-parse --verify --quiet "${_wl_t:-none}^{commit}" >/dev/null 2>&1 \
    || { WL_WHY="the tip ${_wl_t:-none} does not resolve in this clone"; return 2; }
  if GIT merge-base --is-ancestor "$_wl_w" "$_wl_b" 2>/dev/null; then
    WL_WHY="its witness ${_wl_w:0:8} is its base ${_wl_b:0:8} or an ancestor of it, so the run committed nothing of its own"
    return 1
  fi
  _wl_d=${_wl_f%/*}; _wl_s=${_wl_d##*/}
  _wl_all=$(GIT log --format='%H %s' "$_wl_b..$_wl_w" 2>/dev/null) \
    || { WL_WHY="the range ${_wl_b:0:8}..${_wl_w:0:8} cannot be read"; return 2; }
  _wl_own=$(GIT log --format=%H "$_wl_b..$_wl_w" -- "$_wl_d/" 2>/dev/null) \
    || { WL_WHY="the range ${_wl_b:0:8}..${_wl_w:0:8} cannot be read"; return 2; }
  # The rows are split into an array, and NOT read by a loop fed by a here-string: the shell-hygiene
  # leg refuses a loop whose redirect holds a substitution's output (`_wl_all` above).
  local -a _wl_rows=()
  mapfile -t _wl_rows <<< "$_wl_all"
  for _wl_c in "${_wl_rows[@]}"; do
    [ -n "$_wl_c" ] || continue
    case "$_wl_own" in
      *"${_wl_c%% *}"*) ;;
      *) [[ " ${_wl_c#* } " =~ [^A-Za-z0-9]"$_wl_s"[^A-Za-z0-9] ]] || continue ;;
    esac
    _wl_x="$_wl_x ${_wl_c%% *}"; _wl_n=$((_wl_n + 1))
  done
  if [ "$_wl_n" = 0 ]; then
    WL_WHY="no commit in ${_wl_b:0:8}..${_wl_w:0:8} names $_wl_s in its subject or touches $_wl_d/, so its witness is not this run's work"
    return 1
  fi
  for _wl_c in $_wl_x; do
    GIT merge-base --is-ancestor "$_wl_c" "$_wl_t" 2>/dev/null \
      || { WL_WHY="its commit ${_wl_c:0:8} is not on the tip ${_wl_t:0:8}"; return 1; }
  done
  _wl_log=$(GIT log --first-parent --format=%B "$_wl_t" "^$_wl_w" 2>/dev/null) \
    || { WL_WHY="the tip's first-parent line since ${_wl_w:0:8} cannot be read"; return 2; }
  _wl_rv=$(printf '%s\n' "$_wl_log" | sed -n 's/.*This reverts commit \([0-9a-f]\{7,40\}\).*/\1/p')
  for _wl_c in $_wl_rv; do
    case "$_wl_x" in *" $_wl_c"*)
      WL_WHY="a commit on the tip's first-parent line reverts its commit ${_wl_c:0:8}"; return 1 ;;
    esac
    # A LANDING IS A --no-ff MERGE, and its usual back-out is `git revert -m 1 <merge>`, whose line
    # names the MERGE and none of the run's own commits (implementation review round 1, M4). A named
    # merge reverts the run when it brought an attributable commit in: on its second parent's side
    # and not already on its first.
    _wl_p1=$(GIT rev-parse --verify --quiet "$_wl_c^1^{commit}" 2>/dev/null) || continue
    _wl_p2=$(GIT rev-parse --verify --quiet "$_wl_c^2^{commit}" 2>/dev/null) || continue
    for _wl_a in $_wl_x; do
      if GIT merge-base --is-ancestor "$_wl_a" "$_wl_p2" 2>/dev/null \
         && ! GIT merge-base --is-ancestor "$_wl_a" "$_wl_p1" 2>/dev/null; then
        WL_WHY="a commit on the tip's first-parent line reverts the merge ${_wl_c:0:8}, which brought its commit ${_wl_a:0:8} onto the tip"
        return 1
      fi
    done
  done
  WL_WHY="$_wl_n commit(s) of its own in ${_wl_b:0:8}..${_wl_w:0:8}, every one on the tip ${_wl_t:0:8} and none reverted"
  return 0
}

# IS A RECORD'S `work-landed-at: <witness> <tip>` UPHELD - the leg's check 15, and the drift kit's
# parity arm holding its own `upheld` reading to this one (implementation review round 1, L6). The
# fact is graded AT THE TIP IT RECORDS, never at today's (M9): `--settle` wrote it after reading the
# work landed there, and a revert landing later is a fact about the default branch, not about that
# write, which no verb could clear. Upheld is all three: its first field is the record's witness; its
# tip resolves and is an ancestor of <advertised tip>, so it names a landing the default branch
# carries; and `check_work_landed` reads the work landed at that tip.
#
# 0 upheld · 1 not upheld · 2 undecidable, the reason in WL_WHY. On 0, WLF_NOW is EMPTY, or the
# reason the predicate no longer reads the work landed at <advertised tip> - the report line a later
# revert becomes - and WLF_UNDECIDED is EMPTY, or the reason it could not re-judge that at all
# (implementation review round 2, L8): a probe that cannot read the tip's first-parent line is not a
# revert anybody observed. CALLED AS A PLAIN COMMAND, for WL_WHY's reason.
#
# WHAT IT DOES NOT CHECK: the record's phase or its date against HANDOFF_CUTOFF, which check 15
# grades beside it; nor that the recorded tip was the one advertised when `--settle` ran.
WLF_NOW=""; WLF_UNDECIDED=""
check_work_landed_fact() { # record file · advertised tip -> 0 upheld · 1 not · 2 undecidable; WL_WHY, WLF_NOW, WLF_UNDECIDED
  local _wf_f="${1:-}" _wf_adv="${2:-}" _wf_v _wf_n _wf_t="" _wf_wit _wf_full _wf_rc
  WLF_NOW=""; WLF_UNDECIDED=""; WL_WHY=""
  _wf_v=$({ extract_run_facts < "$_wf_f"; } 2>/dev/null | sed -n 's/^work-landed-at: *//p' | head -1 | tr -d '\r')
  _wf_wit=$({ extract_run_facts < "$_wf_f"; } 2>/dev/null | sed -n 's/^witness: *//p' | head -1 | tr -d '\r')
  _wf_n=${_wf_v%% *}
  case "$_wf_v" in *" "*) _wf_t=${_wf_v#* }; _wf_t=${_wf_t%% *} ;; esac
  if [ -z "$_wf_n" ] || [ "$_wf_n" != "$_wf_wit" ]; then
    _wf_full=$(GIT rev-parse --verify --quiet "${_wf_wit:-none}^{commit}" 2>/dev/null)
    if [ -z "$_wf_n" ] || [ "$_wf_n" != "$_wf_full" ]; then
      WL_WHY="its work-landed-at names ${_wf_n:0:8} and its witness is ${_wf_wit:0:8}, so the fact is not about this run's own work"
      [ -n "$_wf_n" ] || WL_WHY="its work-landed-at names no commit, so the fact is not about this run's own work"
      return 1
    fi
  fi
  GIT rev-parse --verify --quiet "${_wf_adv:-none}^{commit}" >/dev/null 2>&1 \
    || { WL_WHY="the advertised tip ${_wf_adv:-none} does not resolve in this clone"; return 2; }
  if ! GIT rev-parse --verify --quiet "${_wf_t:-none}^{commit}" >/dev/null 2>&1 \
     || ! GIT merge-base --is-ancestor "$_wf_t" "$_wf_adv" 2>/dev/null; then
    WL_WHY="the tip its work-landed-at records, ${_wf_t:0:8}, is not on the advertised tip ${_wf_adv:0:8}, so it names no landing the default branch carries"
    [ -n "$_wf_t" ] || WL_WHY="its work-landed-at records no tip, so it names no landing the default branch carries"
    return 1
  fi
  check_work_landed "$_wf_f" "$_wf_t"; _wf_rc=$?
  [ "$_wf_rc" = 0 ] || return "$_wf_rc"
  check_work_landed "$_wf_f" "$_wf_adv"; _wf_rc=$?
  case "$_wf_rc" in
    1) WLF_NOW="$WL_WHY" ;;
    2) WLF_UNDECIDED="$WL_WHY" ;;
  esac
  WL_WHY="its witness ${_wf_n:0:8} reads landed at the tip the fact records, ${_wf_t:0:8}"
  return 0
}

# THE NEXT ANCHOR for a unit after <anchor>, or empty when this is the unit's last row. Chosen by
# ANCESTRY rather than by the order rows appear in the file: the record is append-only and a run may
# park rows in any order, so file order is not history order. The earliest strict descendant wins,
# which is the one that closes this row's window.
next_anchor() {  # anchor · newline-separated candidate anchors
  _na=$1; _nbest=""
  for _nc in $2; do
    [ -n "$_nc" ] || continue
    [ "$_nc" = "$_na" ] && continue
    GIT merge-base --is-ancestor "$_na" "$_nc" 2>/dev/null || continue
    if [ -z "$_nbest" ] || GIT merge-base --is-ancestor "$_nc" "$_nbest" 2>/dev/null; then
      _nbest=$_nc
    fi
  done
  printf '%s' "$_nbest"
}
# THE ROSTER A RUN ENTERED ITS LIVE PHASE WITH — the single answer to "what units did this run start
# with", called by BOTH the checker (check 24, which compares) and the driver (check 48, which
# decides whether an `add` row is late-but-true or a fabrication). TOOL-dUnstalledConvoy-33.
#
# It lived only in the checker, and the driver decided the same question a different way — "is the
# unit in the units region NOW" — which is a different question with a different answer. The two
# together were unsatisfiable: a run whose roster grew before anybody recorded it could never record
# it, because by then the spec existed and the region carried the id. That is the owner's first
# observation, builds refuse to rescope, living in the driver written to let them.
#
# CONTRACT. Prints the baseline units REGION, verbatim, and exits 0 ONLY when it derived a region
# carrying at least one id.
#
# THE REGION TEXT, NOT A LIST OF IDS, and the closing review's blocker is why. The first draft
# printed bare ids; check 24's second loop then asked `id_rows "$rs_was" "$rsid" | grep -q
# "| WONTDO |"`, which can never match a bare id — so its "was it ALREADY retired at the baseline"
# exemption went dead and every build carrying a WONTDO unit from before its run would have redded
# for a retirement nobody performed. The callers want membership and STATUS, and only the region
# carries both. Membership still works: `id_in` matches a whole token anywhere in the text. Exits 1 otherwise, with the reason as its ONLY output — one line, no prefix, so a caller
# can drop it straight into its own message. The reason goes to STDOUT and not stderr, so one
# capture gets either the ids or the reason and the exit code says which; a caller juggling two
# streams for one answer is a caller that will drop one. Empty is a FAILURE and not an empty success: an empty baseline
# makes every unit read as added, which is vacuously accusatory rather than vacuously true.
#
# THE BASELINE IS THE COMMIT THE RUN ENTERED ITS LIVE PHASE AT, never the pinned BASE. A run that
# classifies a unit MISSING and authors its spec is obeying the build method, and every such spec is
# absent at BASE — keying on BASE would red a run for following the method.
#
# TOOL-dTrueNorth-7 S2 - THE AUTHORED FALLBACK, AND THE SECOND OUTPUT SHAPE IT BRINGS. A spec run
# enters its live phase before it has specced anything, so the generated region at its baseline is a
# well-formed pair naming no unit, and the refusal below then left every chain spec run unclosable.
# There, and only there, the authored `roster:units` pair at the SAME commit answers instead, through
# `read_roster_at`, and what prints is that pair's slug-scoped IDS, one per line, not region rows.
# Two shapes from one producer is the format-derived-from-arity class, so every reader was checked
# against both: condition 2 asks membership through `id_in`, and `--rescope --act add` and check 24's
# ADD arm through `read_row_ids`, and a bare id answers either. Check 24's RETIRE arm falls back to this
# output for a unit the pinned roster lacks and asks it for the own ids of its WONTDO rows; a bare id
# carries no status, so it takes its strict direction and asks for the row, which is right, because a
# region naming no unit held no WONTDO unit. A region naming SOME unit is the roster as before: the
# union of the two was rejected (the unit's section 4).
# When the authored pair refuses too, one reason names both regions; every refusal above it, the
# `UNITS_REGION_CUTOFF` grandfather included, still comes first.
# The units region as it stood at a NAMED commit. A SEPARATE PREDICATE from `baseline_units`, not a
# parameterised one: the two answer different questions - "what roster did this run enter its live
# phase with" and "what roster did the owner authorize" - and one predicate serving callers whose
# edges disagree is the shape four adversarial rounds failed to make correct in this kit's dispatch
# grading. The blob read below is the shared half; the commit CHOICE is what differs.
#
# IT VALIDATES ITS COMMIT, and its sibling does not need to. `baseline_units` CHOOSES its commit by
# walking history, so it cannot be handed a bad one; this one is GIVEN one, and an EMPTY value does
# not fail the read - `GIT show ":<path>"` is INDEX syntax and SUCCEEDS, returning plausible bytes.
# A run-state file with an absent or truncated `base:` would therefore silently grade the working
# INDEX instead of the pinned BASE, and the caller's unreadable-baseline skip would never fire
# because the read worked. That is the same degeneration the driver's own `check_authorization`
# header records from an empty base turning a provenance test into a read of the git index.
pinned_units() {  # commit · build-README-path · [cutoff-date]
  _pu_c=$1; _pu_bre=$2; _pu_cut=${3:-}
  load_slug_class || return 1
  command -v region >/dev/null 2>&1 || {
    echo "pinned_units needs a region() in the calling shell and this one has none, so the units region would read as empty and be reported as an empty roster"
    return 1
  }
  case "$_pu_c" in
    [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]*) ;;
    *) echo "the pinned commit is absent or is not sha-shaped, and an empty value reads as INDEX syntax rather than failing, so the comparison would silently grade the working index: [$_pu_c]"
       return 1 ;;
  esac
  GIT cat-file -e "$_pu_c^{commit}" 2>/dev/null || {
    echo "the pinned commit does not resolve to a commit in this history: $_pu_c"
    return 1
  }
  _pu_blob=$(GIT show "$_pu_c:$_pu_bre" 2>/dev/null || true)
  _pu_date=$(GIT show -s --format=%cs "$_pu_c" 2>/dev/null || true)
  if [ -z "$_pu_blob" ]; then
    echo "no build README at the pinned commit, so there is no authorized roster to compare against"
    return 1
  fi
  if ! printf '%s\n' "$_pu_blob" | grep -qxF -- '<!-- gen:build-units -->'; then
    echo "the build README at the pinned commit carries no units region, so the comparison would be vacuous over an empty set"
    return 1
  fi
  if [ -n "$_pu_cut" ] && [ -n "$_pu_date" ] && ! printf '%s\n%s\n' "$_pu_cut" "$_pu_date" | sort -C; then
    echo "the pinned commit predates UNITS_REGION_CUTOFF, so its absent region is grandfathered rather than a defect"
    return 1
  fi
  if ! _pu_was=$(printf '%s\n' "$_pu_blob" | region - '<!-- gen:build-units -->' '<!-- /gen:build-units -->' 2>/dev/null); then
    echo "the build README at the pinned commit carries a units marker but not exactly one well-formed pair, so there is no single roster to compare"
    return 1
  fi
  # THE EMPTY-ROSTER REFUSAL, which the sibling also carries and for the same reason: `region` exits
  # 0 with empty stdout for a well-formed pair enclosing nothing, so a BASE README with an id-less
  # units region would otherwise return SUCCESS with an empty roster — and every caller's membership
  # test then answers "absent" for every unit in the build. Seven tracked build READMEs were in that
  # state at ed281374b (2026-08-31).
  # Counting the two functions' refusal branches would NOT catch this: both have seven,
  # and the sets differ rather than the sizes.
  _pu_ids=$(printf '%s\n' "$_pu_was" | grep -oE "$UNIT_ID_ERE" | sort -u)
  if [ -z "$_pu_ids" ]; then
    echo "the roster at the pinned commit names no unit, so every membership test against it answers absent and the comparison would be vacuous rather than clean"
    return 1
  fi
  printf '%s\n' "$_pu_was"
}

# THE `## Run facts` SECTION of a run-state text on stdin, heading to next `## ` heading, CRs kept.
# TOOL-aRepatriatedFork-6, closing review round 2 M1. The driver's `fact` and the leg's `fact_of`
# read a FILE, a line at a time; the readers that take a blob (a `git show`, a whole file) through a
# pipe route through this instead, so every reader of a run fact answers from the one section
# `set_fact` writes. The first match over the whole file took a `phase: LANDED` above the heading
# ahead of the real one. The leg's check 36 reds a key-shaped run-state read that routes nowhere.
extract_run_facts() { awk '/^## /{ sec = (index($0, "## Run facts") == 1); next } sec'; }

baseline_units() {  # run-state-path · build-README-path · [cutoff-date] · [fallback-commit]
  _bu_rel=$1; _bu_bre=$2; _bu_cut=${3:-}; _bu_fb=${4:-}
  load_slug_class || return 1
  # IT CALLS `region`, WHICH THIS LIBRARY DOES NOT DEFINE. Both current callers define their own —
  # two spellings, in the driver and in the checker, and the legs that compare them are the marker
  # contract's, which this build moved off and back onto the automatic bar. A third caller that
  # forgot would get `region: command not found` on stderr and an EMPTY region, which this function
  # would then report as an empty roster: a wrong answer wearing a legitimate refusal. Named and
  # checked rather than assumed, because a dependency a file does not state is one nobody maintains.
  command -v region >/dev/null 2>&1 || {
    echo "baseline_units needs a region() in the calling shell and this one has none, so the units region would read as empty and be reported as an empty roster"
    return 1
  }
  _bu_base=""
  # THIS RUN'S COMMITS ONLY (TOOL-aRepatriatedFork-50). A re-run build keeps the finished run's
  # history at the same path, so the first live commit was THAT run's, and every unit specced between
  # the two runs read as added mid-run: 19 of them redded check 24 on aRepatriatedFork at 6e7cb0df.
  # A run is its pinned `base:`, so a commit whose record pins another base belongs to another run.
  # ponytail: a run re-preflighted at the SAME base still walks from the earlier run's first live
  # commit; that baseline is a subset of this one's, so the ceiling is a row owed, never one skipped.
  # A record with no base filters nothing, which is the walk this function made before. Every read
  # keeps the `| extract_run_facts | grep -m1 ` spelling that check 36's staged breaks rewrite.
  _bu_cur=$(cat "$_bu_rel" 2>/dev/null | extract_run_facts | grep -m1 '^base:'); _bu_cur=${_bu_cur%$'\r'}
  for _bu_c in $(GIT log --reverse --format=%H -- "$_bu_rel" 2>/dev/null); do
    _bu_blob=$(GIT show "$_bu_c:$_bu_rel" 2>/dev/null)
    if [ -n "$_bu_cur" ]; then
      _bu_b=$(printf '%s\n' "$_bu_blob" | extract_run_facts | grep -m1 '^base:'); _bu_b=${_bu_b%$'\r'}
      [ "$_bu_b" = "$_bu_cur" ] || continue
    fi
    case "$(printf '%s\n' "$_bu_blob" | extract_run_facts | grep -m1 '^phase:')" in
      *BUILDING*|*RUNNING*|*VERIFYING*|*LANDING*|*LANDED*) _bu_base="$_bu_c"; break ;;
    esac
  done
  # THE FALLBACK IS THE CALLER'S, passed in rather than assumed. The checker hands its pinned BASE
  # so a run-state file with no live-phase commit still gets compared; the driver hands nothing, so
  # the same case refuses an `add` rather than deciding on a baseline it did not derive.
  [ -n "$_bu_base" ] || _bu_base=$_bu_fb
  if [ -z "$_bu_base" ]; then
    echo "the run-state file has no commit carrying a live phase and no fallback was given, so there is no baseline commit"
    return 1
  fi
  _bu_blob=$(GIT show "$_bu_base:$_bu_bre" 2>/dev/null || true)
  _bu_date=$(GIT show -s --format=%cs "$_bu_base" 2>/dev/null || true)
  if [ -z "$_bu_blob" ]; then
    echo "no build README at the baseline commit, so there is no authorized roster to compare against"
    return 1
  fi
  if ! printf '%s\n' "$_bu_blob" | grep -qxF -- '<!-- gen:build-units -->'; then
    echo "the baseline build README carries no units region, so the comparison would be vacuous over an empty set"
    return 1
  fi
  if [ -n "$_bu_cut" ] && [ -n "$_bu_date" ] && ! printf '%s\n%s\n' "$_bu_cut" "$_bu_date" | sort -C; then
    echo "the baseline predates UNITS_REGION_CUTOFF, so its absent region is grandfathered rather than a defect"
    return 1
  fi
  if ! _bu_was=$(printf '%s\n' "$_bu_blob" | region - '<!-- gen:build-units -->' '<!-- /gen:build-units -->' 2>/dev/null); then
    echo "the baseline build README carries a units marker but not exactly one well-formed pair, so there is no single roster to compare"
    return 1
  fi
  # The ids are derived only to decide EMPTINESS. An empty baseline is not a comparison and is not
  # vacuously true either — it is vacuously accusatory, because every unit the build has would read
  # as added.
  _bu_ids=$(printf '%s\n' "$_bu_was" | grep -oE "$UNIT_ID_ERE" | sort -u)
  if [ -z "$_bu_ids" ]; then
    # S2 - the authored pair at the SAME commit, ids one per line (the header above says why).
    if _bu_rr=$(read_roster_at "$_bu_base" "$_bu_bre"); then
      printf '%s\n' "$_bu_rr"
      return 0
    fi
    # The state, lifted off the sentence `read_roster_at` refused with, so its three states are
    # spelled once, there.
    _bu_st=${_bu_rr#"the authored roster:units pair at $_bu_base "}
    echo "the baseline roster names no unit in its generated region, and the authored roster:units pair at the same commit $_bu_st, so every unit this build has would read as added and the comparison would accuse rather than check"
    return 1
  fi
  printf '%s\n' "$_bu_was"
}

# TOOL-dTrueNorth-7 S1 - THE AUTHORED ROSTER AT A COMMIT: the `<!-- roster:units -->` pair a build
# README carries, read from its blob at a NAMED commit, and SCOPED TO THE BUILD'S OWN SLUG the way the
# driver's `roster_ids` scopes the working tree's, because a foreign id in a Carries or Clause column
# is a reference and not a unit. The slug is the README's parent folder. Prints the ids, one per line,
# sorted. Exits 1 with its reason as its ONLY output, the shape `pinned_units` gives, when the pair is
# absent, malformed or names no id of the slug: an empty roster is a refusal and never an empty
# success, for the reason `baseline_units` gives above. Each of the three reasons reads
# `the authored roster:units pair at <commit> <state>`, and `baseline_units` lifts the state off it.
# Called by `baseline_units` at its baseline and by the driver's `check_spec_run` at the pinned BASE.
# `check_prompt_brief`'s read of the same pair is the prior instance and is not routed here (its F7).
#
# WHAT IT DOES NOT CHECK: that a named id has a spec, or where in the README the pair sits.
read_roster_at() {  # commit · build-README-path -> the slug's unit ids that pair names there
  _rr_c=$1; _rr_bre=$2
  _rr_slug=${_rr_bre%/README.md}; _rr_slug=${_rr_slug##*/}
  command -v region >/dev/null 2>&1 || {
    echo "read_roster_at needs a region() in the calling shell and this one has none, so the authored roster would read as empty and be reported as an empty roster"
    return 1
  }
  # GIVEN its commit, as `pinned_units` is, so it validates it: an empty value is INDEX syntax to
  # `GIT show` and would read the working index rather than fail.
  if [ -z "$_rr_c" ] || ! GIT cat-file -e "$_rr_c^{commit}" 2>/dev/null; then
    echo "the authored roster:units pair cannot be read at a commit that does not resolve, and an empty value would read the working index instead: [$_rr_c]"
    return 1
  fi
  _rr_blob=$(GIT show "$_rr_c:$_rr_bre" 2>/dev/null || true)
  # ABSENT is neither marker; one marker without the other is MALFORMED, which `region` refuses.
  if [[ $_rr_blob != *'<!-- roster:units -->'* && $_rr_blob != *'<!-- /roster:units -->'* ]]; then
    echo "the authored roster:units pair at $_rr_c is absent"
    return 1
  fi
  if ! _rr_reg=$(printf '%s\n' "$_rr_blob" | region - '<!-- roster:units -->' '<!-- /roster:units -->' 2>/dev/null); then
    echo "the authored roster:units pair at $_rr_c is malformed"
    return 1
  fi
  _rr_ids=$(printf '%s\n' "$_rr_reg" | grep -oE "[A-Z]+-$_rr_slug-[0-9]+" | sort -u)
  if [ -z "$_rr_ids" ]; then
    echo "the authored roster:units pair at $_rr_c names no unit of this build"
    return 1
  fi
  printf '%s\n' "$_rr_ids"
}

# ------------------------------------------------------------------------- the ask FILING match
# TOOL-dDerivedDocket-16 S4. Property P5 asks one question of a `BACKLOG.md` blob: does this ask
# have a row there. The DRIVER asks it at preflight, over the blob at `m-base:`; the gate leg asks
# it again over the same blob when it re-derives the pinned facts. Two spellings of one grammar is
# the class this whole file exists for, so the match lives here and neither caller writes its own.
#
# FILING IS NOT STATUS, and that is the whole reason this can live in a shell library at all. A row
# says the ask EXISTS in a tree the run did not write; what its derived status IS comes from the
# declared generator's fold, which this kit neither carries nor re-implements.
#
# ANCHORED AT COLUMN 1 BY `index(...) == 1`, not by a regex, because the id is a value a caller
# supplies: a regex would give `.` and `*` in a malformed argument meaning they do not have, and a
# substring test would let a `SCOPE` row or a prose mention answer for a filing.
#
# THE PREFIX IS `- <ID> · filed `, the ask row's own opening as the memory kit's grammar spells it.
# A row whose separator or date field differs is not a filed ask and must not answer as one.
#
# ENVIRON RATHER THAN `awk -v`: a -v assignment expands backslash sequences, and the id is a caller's
# bytes. Same rule the sibling suite's fixture writer already states for its row bodies.
ask_filed_in() { # BACKLOG.md text · ask id -> 0 when that text FILES the ask
  printf '%s\n' "$1" | AFI_ID="$2" awk '
    BEGIN { p = "- " ENVIRON["AFI_ID"] " · filed " }
    index($0, p) == 1 { f = 1 }
    END { exit !f }'
}
# THE SAME GRAMMAR READ THE OTHER WAY: every id a blob files, in file order. `--plan --asks` needs
# the SET (the asks filed in a build's own folder), and deriving it by calling the match above once
# per candidate id would need a candidate list, which is the thing this answers.
asks_filed_in() { # BACKLOG.md text -> every filed ask id, one per line, in file order
  load_slug_class || return 2
  printf '%s\n' "$1" \
    | sed -nE "s/^- ($UNIT_ID_ERE) · filed .*/\\1/p"
}
# ...and the `unit` SUBSET. `- <ID> · filed <DATE> · unit · <TEXT>` is an ask that IS a unit of the
# build whose folder files it, so design section 19.4 makes it roster. `unit` is recognised as the
# WHOLE field after the date and never as a prefix of the text, which is the memory kit's own rule.
asks_unit_in() { # BACKLOG.md text -> every filed `unit` ask id, one per line, in file order
  load_slug_class || return 2
  printf '%s\n' "$1" \
    | sed -nE "s/^- ($UNIT_ID_ERE) · filed [0-9][0-9-]* · unit · .*/\\1/p"
}
# ------------------------------------------------------------ the id-run expander, and the home
# MOVED HERE FROM THE DRIVER by TOOL-dDerivedDocket-18, unchanged, for the reason the ask match
# above is here: the gate leg re-derives the pinned mandate and must answer "which ids is this run
# under" with the SAME bytes the driver answered it with. Two expanders disagree silently on the
# one input that matters - a range - and the leg would then red an honest record for a row it never
# looked for. The leg can source no driver, so a shared answer has to live in the shared file.
# THE MANDATE NO LONGER READS THROUGH IT: an `asks:` value is an IDLIST, and `read_id_list` below
# is its reader on both sides (closing diff review of dDerivedDocket, F2). This one stays the
# reader of BINDING LINES - spec-audit lines and status-header verbs - whose words it must skip.
#
# The RECORD-BINDING id grammar is WIDER than `_ids_of`'s, and reading it with the narrow one is
# wrong in both directions. `memory/HYGIENE.md` admits a trailing `@rev-N` and a contiguous run
# written `<family>-<slug>-N..M`, which EXPANDS at authoring time - and only `gen_build_index.py`
# expands it, which is the memory-tree kit's, and this kit copy-installs without it. Measured over
# this corpus: 18 of 123 tracked `spec-audit` binding lines use the range form. A join that does not
# expand blocks a unit that WAS audited under `TOOL-x-1..5`; a join that matches as a SUBSTRING lets
# `TOOL-x-19` satisfy `TOOL-x-1`. This emits whole tokens, one per line, for a `grep -qxF` join.
# `--keyed` (TOOL-dDeclaredLoop-112) reads `<a> TAB <b> TAB <words>` rows and prints `<a> TAB <b> TAB
# <id>` per id the words name, through this same program, so a batched reader of many specs' headers
# expands exactly as the per-spec one does. A keyed row with fewer than two TABs prints nothing.
expand_id_runs() { # [--keyed] · stdin: binding-line text, or keyed rows -> stdout: ids, ranges expanded, one per line
  local _keyed=""
  [ "${1:-}" != --keyed ] || _keyed=1
  load_slug_class || return 2
  awk -v keyed="$_keyed" -v idre="^$UNIT_ID_ERE\$" -v runre="^$UNIT_ID_ERE[.][.][0-9]+\$" '{
    s = $0; pre = ""
    if (keyed) {
      p = index(s, "\t"); if (p == 0) next
      pre = substr(s, 1, p); s = substr(s, p + 1)
      p = index(s, "\t"); if (p == 0) next
      pre = pre substr(s, 1, p); s = substr(s, p + 1)
    }
    n = split(s, w, /[ \t]+/)
    for (i = 1; i <= n; i++) {
      t = w[i]
      sub(/@rev-[0-9]+$/, "", t)
      if (t ~ runre) {
        p = index(t, "..")
        head = substr(t, 1, p - 1); hi = substr(t, p + 2) + 0
        match(head, /[0-9]+$/); lo = substr(head, RSTART) + 0
        stem = substr(head, 1, RSTART - 1)
        for (k = lo; k <= hi; k++) print pre stem k
      } else if (t ~ idre) print pre t
    }
  }'
}
# WHICH IDS A BUILD'S SPEC-AUDIT RECORDS NAME, for the `specs-audited` term and check 2, which is the
# kind's second instance (TOOL-dFoldedAudit-10). THE INDEX, not the worktree, and the first twelve
# UNFENCED lines, not the whole file. The index is this kit's stated per-run population and the reason
# --preflight stages the run-state file; the twelve-line window is the binding grammar's own, and
# without it a review record QUOTING another record's binding line satisfies the join for a unit nobody
# audited. Through GIT() so the object-substitution lever stays inert.
# THE `git grep` NARROWS THE WALK AND DECIDES NOTHING: the window and the fence test stay the awk's. It
# exists because check 2 runs on every bar, where the loop it replaced spawned two processes per `.md`
# file of the build.
read_spec_audit_ids() { # build folder -> stdout: ids its tracked spec-audit binding lines name, one per line
  local f
  for f in $(GIT grep --cached -l -E '^\*\*Serves:\*\*[[:space:]]*spec-audit([[:space:]]|$)' -- "$1/*.md" 2>/dev/null); do
    GIT show ":$f" 2>/dev/null | awk '
      /^```/ { fence = !fence; next }
      fence  { next }
      { n++ }
      n > 12 { exit }
      /^\*\*Serves:\*\*[ \t]*spec-audit([ \t]|$)/ { print }'
  done | expand_id_runs
}
# IS THIS CHAIN STOPPED, asked once for `derive_chain_verdict` and for check 2. Each once read the owner's row by a
# rule of its own, and a row naming an earlier round was a stop to the check and nothing to the verdict, so a
# forged audit claim passed under a line saying no verdict read it. ONLY THE HIGHEST ROUND'S ROW ANSWERS, wherever
# it sits: a round recorded after the stop takes the verdict back. A line outside the row shape is skipped here,
# and naming one a fault stays the verdict's. WHAT IT DOES NOT CHECK: the cited path, which the next function
# holds to the folder and the index to git (TOOL-dRedeemedHarness-3).
CHAIN_PATH_CLASS='[A-Za-z0-9._/-]' # a cited path's class, whole, and no quantifier: a refusal prints it and a regex anchors it
read_owner_stop() { # chain record, or empty -> the path its highest round's owner-stop row cites, or nothing
  awk -v pathre="^record $CHAIN_PATH_CLASS+\$" '
    { sub(/\r$/, ""); k = split($0, f, " · ") }
    split(f[1], w, " ") != 2 || w[1] != "round" || w[2] !~ /^[1-9][0-9]*$/ { next }
    w[2] + 0 > last { last = w[2] + 0; stop = "" }
    w[2] + 0 == last && k == 3 && f[2] == "owner-stop" && f[3] ~ pathre { stop = substr(f[3], 8) }
    END { if (stop != "") print stop }' "${1:-/dev/null}"
}
check_stop_path() { # build folder · cited path -> 0 for a name directly under the folder's prompts/ and inside the class
  local _sp=${2#"$1/prompts/"}
  [ "$_sp" != "$2" ] && [ -n "$_sp" ] && [[ $_sp != */* ]] && [[ $2 =~ ^$CHAIN_PATH_CLASS+$ ]]
}
# ------------------------------------------------------- the IDLIST reader, ALL OR NOTHING
# THE `asks:` VALUE IS AN IDLIST, NOT A BINDING LINE, and the expander above is the wrong reader for
# it (closing diff review of dDerivedDocket, round 1, F2). A binding line carries words, so that
# expander takes the ids out of it and DROPS everything else without a word - which over a mandate
# dropped every form the IDLIST grammar admits and it did not know (`-5`, `-5..6`) and every form
# that grammar refuses (`<id>,`, an elision). The producer's own `read_idlist` reads the same value
# all or nothing and refuses those by name, so the set a run pinned was silently narrower than the
# one the owner wrote, and every check keyed on it passed over the narrowed set.
#
# THIS IS THAT GRAMMAR, token for token, and a parity arm runs both readers over one table:
#   an id `<FAMILY>-<slug>-<n>`, a trailing `@rev-<n>` dropped · a run `<FAMILY>-<slug>-<lo>..<hi>`
#   with lo <= hi, expanded · a continuation `-<n>` or `-<lo>..<hi>` taking the family and slug of
#   the id before it · and NOTHING ELSE. An elision (`...` or `…` anywhere in a token), a trailing
#   comma, a run counting backwards, a continuation with no id before it and any other word refuse
#   the WHOLE list.
# WHAT IT DOES NOT CHECK: that a family is DECLARED. The producer reads the family set out of its own
# conf, which this kit copy-installs without, so an undeclared family reads here and is refused by the
# witness every caller runs next.
#
# DUPLICATES ARE KEPT, where the producer collapses them: the producer returns a set to iterate, this
# returns the owner's own listing, and a caller that needs a set collapses it (`read_ask_scope` does).
# The parity arm compares the two after that collapse.
read_id_tokens() { # stdin: an IDLIST value -> `id<TAB><id>` and `bad<TAB><token><TAB><why>` lines, in token order
  load_slug_class || return 2
  awk -v idre="^$UNIT_ID_ERE(@rev-[0-9]+)?\$" -v runre="^$UNIT_ID_ERE[.][.][0-9]+\$" '
    function refuse(t, why) { printf "bad\t%s\t%s\n", t, why }
    {
      n = split($0, w, /[ \t\r]+/)
      for (i = 1; i <= n; i++) {
        t = w[i]
        if (t == "") continue
        if (index(t, "...") || index(t, "\342\200\246")) {
          refuse(t, "carries an elision, which names no id; write every one, or a lo..hi range"); continue
        }
        if (t ~ /^-[0-9]+(\.\.[0-9]+)?$/) {
          if (stem == "") { refuse(t, "a continuation with no id before it to continue"); continue }
          lo = substr(t, 2); hi = lo; p = index(lo, "..")
          if (p) { hi = substr(lo, p + 2); lo = substr(lo, 1, p - 1) }
          if (hi + 0 < lo + 0) { refuse(t, "a range that counts backwards"); continue }
          for (k = lo + 0; k <= hi + 0; k++) printf "id\t%s-%d\n", stem, k
          continue
        }
        if (t ~ idre) {
          sub(/@rev-[0-9]+$/, "", t)
          printf "id\t%s\n", t
          stem = t; sub(/-[0-9]+$/, "", stem)
          continue
        }
        if (t ~ runre) {
          p = index(t, ".."); head = substr(t, 1, p - 1); hi = substr(t, p + 2) + 0
          match(head, /[0-9]+$/); lo = substr(head, RSTART) + 0; s = substr(head, 1, RSTART - 2)
          if (hi < lo) { refuse(t, "a range that counts backwards"); continue }
          for (k = lo; k <= hi; k++) printf "id\t%s-%d\n", s, k
          stem = s
          continue
        }
        refuse(t, "neither an id, an id range, nor a -N continuation")
      }
    }'
}
# The ids, or NOTHING and rc 1. A caller holding rc 1 names the refusal through the reader below;
# one that prints what did parse is the narrowing this reader exists to refuse.
read_id_list() { # IDLIST value -> its ids, one per line, in listing order; rc 1 and nothing printed when any token is refused
  local _rows
  _rows=$(printf '%s\n' "$1" | read_id_tokens)
  case $'\n'"$_rows" in *$'\n'bad$'\t'*) return 1 ;; esac
  [ -z "$_rows" ] || printf '%s\n' "$_rows" | awk -F'\t' '{ print $2 }'
}
read_id_list_refusals() { # IDLIST value -> every refused token and why, on ONE line; nothing when the list reads whole
  printf '%s\n' "$1" | read_id_tokens \
    | awk -F'\t' '$1 == "bad" { printf "%s`%s` (%s)", (k++ ? "; " : ""), $2, $3 } END { if (k) print "" }'
}
# The build folder an ask is FILED in: the slug segment of its own id. An id nobody filed still
# names its home this way, which is what lets the P5 refusal say WHERE to go and look. MOVED HERE
# from the driver with the expander above, and for the same reason: the leg reads the same blob per
# home and a second spelling of "which folder" would send the two readers at different files.
ask_home_of() { # ask id -> the slug segment, printed and left in `_ask_home` (TOOL-aSparedSpawn-8)
  local _t="${1#*-}"; _ask_home=${_t%-*}; printf '%s' "$_ask_home"  # census: kept slug-grammar the first and the last segment stripped
}
# One spelling of a set's identity, whoever brings its hashes: the piece records below, or an attended caller's `--set`,
# so an order or a space the caller chose is never read as another set.
render_set_identity() { # hashes, split at commas and line ends -> each trimmed, sorted in the C locale and comma-joined, or nothing where none is left
  local _v _all=${1//,/$'\n'}
  local -a _in=()
  mapfile -t _in <<< "$_all"
  _all=""
  for _v in "${_in[@]}"; do
    _v=${_v#"${_v%%[![:space:]]*}"}; _v=${_v%"${_v##*[![:space:]]}"}
    [ -z "$_v" ] || _all+=$_v$'\n'
  done
  [ -n "$_all" ] || return 0
  _all=$(LC_ALL=C sort <<< "${_all%$'\n'}")
  printf '%s\n' "${_all//$'\n'/,}"
}
# A playbook run's set identity (TOOL-dIndexedDesign-11), which the set writer, the close and the set check each ask.
derive_set_identity() { # records root · run -> the run's piece hashes, sorted in the C locale and comma-joined, or nothing where it has no piece record
  local _r _t _v _all=""
  while IFS= read -r -d '' _r; do
    [ -f "$_r" ] || continue
    _t=$'\n'$(<"$_r"); _t=${_t//$'\r'/}
    [[ $_t == *$'\nrun: '* ]] || continue
    _v=${_t#*$'\nrun: '}
    [ "${_v%%$'\n'*}" = "$2" ] && [[ $_t == *$'\nhash: '* ]] || continue
    _v=${_t#*$'\nhash: '}
    _all+=${_v%%$'\n'*}$'\n'
  done < <(GIT -c core.quotePath=false ls-files -z -- ":(glob)$1/*.md")
  [ -z "$_all" ] || render_set_identity "$_all"
}
# The history store's bash face and its one `cat-file --batch` coprocess (TOOL-dQuietDisk-1 S8, S10),
# inline because `<prefix>/lib/` travels to nobody: the store's items and tip through this kit's own
# history_store.py beside this file, one python process per call, and the reader's four verbs. Usage
# and return codes are the canonical's header; the history legs that source this library carry
# resolve_python, which init_hs calls.
# >>> history_store_sh — canonical copy: history-store.sh in gov's lib dir (byte-identical; gated)
init_hs() { # <leg> <code path>... -> 0 with HS_PY, HS_MODULE, HS_ARGS and HS_RESOLVED set; 2 with no python or no code path
  local _hs_p _hs_d
  [ "$#" -ge 2 ] || { echo "init_hs: a leg and at least one code path" >&2; return 2; }
  HS_ARGS=(--leg "$1"); shift
  for _hs_p in "$@"; do HS_ARGS+=(--code "$_hs_p"); done
  case ${BASH_SOURCE[0]} in */*) _hs_d=${BASH_SOURCE[0]%/*} ;; *) _hs_d=. ;; esac
  case $_hs_d in /*|[A-Za-z]:*) ;; *) _hs_d=$PWD/$_hs_d ;; esac
  HS_MODULE=$_hs_d/history_store.py
  HS_PY=$(resolve_python) || return 2
  if HS_RESOLVED=$("$HS_PY" "$HS_MODULE" "${HS_ARGS[@]}" resolve 2>/dev/null) && [ -n "$HS_RESOLVED" ]
  then export HS_RESOLVED; else unset HS_RESOLVED; fi
}
read_hs_tip() { # -> the leg's last graded tip in this worktree, or nothing
  "$HS_PY" "$HS_MODULE" "${HS_ARGS[@]}" tip
}
read_hs_items() { # <file> -> one <item id>TAB<hit|miss>TAB<body> line per line of the file
  "$HS_PY" "$HS_MODULE" "${HS_ARGS[@]}" lookup < "$1"
}
write_hs_items() { # <file> [<tip>] -> each line's item written, then the tip, then the daily prune
  if [ -n "${2:-}" ]; then
    "$HS_PY" "$HS_MODULE" "${HS_ARGS[@]}" store --tip "$2" < "$1"
  else
    "$HS_PY" "$HS_MODULE" "${HS_ARGS[@]}" store < "$1"
  fi
}
init_bh() { # [<repo>] -> 0 with the coprocess BH running; 2 where it did not start
  remove_bh
  coproc BH { exec git -C "${1:-.}" cat-file --batch 2>/dev/null; }
  [ -n "${BH_PID:-}" ] || return 2
}
read_bh_info() { # <name> -> 0 with BH_OID BH_TYPE BH_SIZE BH_TEXT set; 1 missing or ambiguous; 2 dead
  local LC_ALL=C _bh_line _bh_rest _bh_chunk _bh_left
  BH_OID="" BH_TYPE="" BH_SIZE="" BH_TEXT=""
  case $1 in *$'\n'*) return 2 ;; esac
  [ -n "${BH_PID:-}" ] && [ -n "${BH[1]:-}" ] && kill -0 "$BH_PID" 2>/dev/null || return 2
  printf '%s\n' "$1" >&"${BH[1]}" || return 2
  IFS= read -r _bh_line <&"${BH[0]}" || return 2
  case $_bh_line in *' missing'|*' ambiguous') return 1 ;; esac
  BH_OID=${_bh_line%% *}; _bh_rest=${_bh_line#* }; BH_TYPE=${_bh_rest%% *}; BH_SIZE=${_bh_rest#* }
  [[ $BH_OID =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ && $BH_SIZE =~ ^[0-9]+$ ]] || return 2
  _bh_left=$BH_SIZE
  while [ "$_bh_left" -gt 0 ]; do
    IFS= read -r -d '' -n "$_bh_left" _bh_chunk <&"${BH[0]}" || return 2
    BH_TEXT+=$_bh_chunk
    if [ "${#_bh_chunk}" -lt "$_bh_left" ]; then _bh_left=$((_bh_left - ${#_bh_chunk} - 1)); else _bh_left=0; fi
  done
  IFS= read -r -d '' -n 1 _bh_chunk <&"${BH[0]}" || return 2
  [ "$_bh_chunk" = $'\n' ] || return 2
}
read_bh_blob() { # <name> -> read_bh_info's answer; 3 where BH_TEXT holds fewer bytes than BH_SIZE
  local LC_ALL=C
  read_bh_info "$1" || return
  [ "${#BH_TEXT}" -eq "$BH_SIZE" ] || return 3
}
remove_bh() { # -> the coprocess BH closed and reaped, if one runs
  local _bh_pid=${BH_PID:-}
  [ -n "$_bh_pid" ] || return 0
  [ -z "${BH[1]:-}" ] || exec {BH[1]}>&-
  wait "$_bh_pid" 2>/dev/null
  return 0
}
# <<< history_store_sh
