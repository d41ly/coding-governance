#!/usr/bin/env bash
# The governance change feed, canonical copy (TOOL-dPlacedRequest-13, I4).
#
# USAGE: `<prefix>/lib/` ships nothing, so a writer cannot source this file. Each writer that carries
# the `gov_ref_sh` block carries the block between the markers below INLINE beside it, byte-identical,
# or reaches it through a library it sources, as the unattended driver reaches the kit library's copy
# (TOOL-dWellOiledMachine-83), and the parity table in `resolve-python.test.sh` beside this file reds a copy that drifts. Every
# carrier also holds the `health_log_sh` block inline, or reaches it through a library it sources,
# because the lock's self-heals append through it (TOOL-dPlacedRequest-36). A probe
# sources this file whole, beside gov-ref.sh. The writer census BELOW the closing marker is no
# carrier's: only the lib test and a probe read it, from here.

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

# THE WRITER CENSUS (TOOL-dPlacedRequest-13 S9), outside the block, so no carrier ships it. The shape is
# check 51's in the unattended kit gate: ONE declared helper level. THE LINES IT READS
# (TOOL-dPlacedRequest-34 S17): each `\`-continued line is joined to the lines it continues, one space
# between, and reported at its first line; a line whose first non-blank byte is `#` is skipped. THE
# SCOPES IT JUDGES (S16): each `name() {` (or `function name`) to the column-0 `}` that closes it, and
# each file's top-level body, every line outside a function, as one more. Limb 1: a scope holding a
# line carrying the whole word `push` and, on any line of the scope, a lease flag, the push's own or a
# variable or array assigned it, must call a name on FEED_WRITER_HELPER_FNS; otherwise each of its
# push lines prints `<file>:<line>` unless FEED_WRITER_EXEMPT_FNS names its function. Limb 2: a joined
# line carrying the word `push` and a governance ref prefix and no lease flag prints `<file>:<line>` in
# any scope, since such a write is no compare-and-swap. Both
# lists are graded both ways: a helper entry that is no function of the files read, or whose body
# neither appends to the feed log nor calls another entry, and an exempt entry naming a function
# limb 1 would not hit, each print a line naming the entry; a scan that finds no scope holding a push
# and a lease prints one line saying so, never a pass. Returns 1 when it printed anything.
# The tokens it matches are assembled from pieces, so this file's own source never matches them.
# WHAT THIS DOES NOT CHECK: a push whose ref is spelled through a variable and carries no lease; a
# lease flag spelled in another file than its push; a writer in Python; a helper of a helper.
# THE LANDING ARM (TOOL-dTotalRecall-24 S7): a landing line is a joined line carrying the default
# branch's ref, `refs/heads/` then `$def` or `${def}`, that runs `git` with the word `push` after it,
# or calls a name on FEED_LANDING_PUSH_FNS, the lander's one push. Each scope holding one must call
# `add_record_events`, or each such line prints `<file>:<line> landing`. An entry of that list naming
# no function of the files read, or whose body holds no `git push` line, prints a line naming it, and a
# scan that finds no landing line prints one line saying so. WHAT IT DOES NOT CHECK: a default branch
# held in a variable other than `def`; a landing pusher off the list whose call line runs no `git push`.
FEED_WRITER_HELPER_FNS="add_feed_event write_feed_success write_gov_ref write_feed_lines"
FEED_WRITER_EXEMPT_FNS=""
FEED_LANDING_PUSH_FNS="write_effect_push"
scan_feed_writers() { # file… -> one line per hit, rc 1; nothing, rc 0
  local out
  out=$(FW_HELPERS="$FEED_WRITER_HELPER_FNS" FW_EXEMPT="$FEED_WRITER_EXEMPT_FNS" FW_LANDING="$FEED_LANDING_PUSH_FNS" awk '
    function write_held_scope(sc,   name) {
      name = (sc == "F" ? fn : "")
      if (sc == "F" && fn != "") seen[fn] = 1
      if (sp[sc] != "" && sl[sc]) {
        nl++
        if (!sh[sc]) { if (name != "") cand[name] = 1; if (name == "" || !(name in ex)) hits = hits sp[sc] }
      }
      if (lp[sc] != "" && !lr[sc]) land = land lp[sc]
      sp[sc] = ""; sl[sc] = 0; sh[sc] = 0; lp[sc] = ""; lr[sc] = 0
      if (sc == "F") fn = ""
    }
    function scan(s, at, sc,   h, gp, lc) {
      for (h in helper) if (h != fn && match(s, "(^|[^A-Za-z0-9_])" h "([^A-Za-z0-9_]|$)")) { sh[sc] = 1; if (fn != "") calls[fn] = 1 }
      if (fn != "" && s ~ />>/ && index(s, LOG) > 0) apnd[fn] = 1
      if (index(s, LEASE) > 0) sl[sc] = 1
      if (match(s, "(^|[^A-Za-z0-9_])" REC "([^A-Za-z0-9_]|$)")) lr[sc] = 1
      gp = match(s, GW) && substr(s, RSTART + RLENGTH - 1) ~ PW
      if (gp && fn != "") gpf[fn] = 1
      lc = 0
      for (h in landfn) if (h != fn && match(s, "(^|[^A-Za-z0-9_])" h "([^A-Za-z0-9_]|$)")) lc = 1
      if ((gp || lc) && (index(s, DEF1) > 0 || index(s, DEF2) > 0)) { nland++; lp[sc] = lp[sc] "\n" at " landing" }
      if (s !~ PW) return
      if (index(s, LEASE) == 0 && index(s, GOV) > 0) lim2 = lim2 "\n" at
      else sp[sc] = sp[sc] "\n" at
    }
    BEGIN { LEASE = "--force-" "with-lease"; GOV = "refs/" "gov/"; LOG = "gov-" "feed.log"
            PW = "(^|[^-A-Za-z0-9_])p" "ush([^-A-Za-z0-9_]|$)"
            k = split(ENVIRON["FW_HELPERS"], a, /[ \t]+/); for (i = 1; i <= k; i++) if (a[i] != "") helper[a[i]] = 1
            k = split(ENVIRON["FW_EXEMPT"], a, /[ \t]+/); for (i = 1; i <= k; i++) if (a[i] != "") ex[a[i]] = 1
            k = split(ENVIRON["FW_LANDING"], a, /[ \t]+/); for (i = 1; i <= k; i++) if (a[i] != "") landfn[a[i]] = 1
            DEF1 = "refs/" "heads/$" "def"; DEF2 = "refs/" "heads/${" "def}"; REC = "add_" "record_events"
            GW = "(^|[^-A-Za-z0-9_])g" "it([^-A-Za-z0-9_]|$)" }
    FNR == 1 { if (fn != "") write_held_scope("F"); write_held_scope("T"); jb = "" }
    { ln = $0; gsub(/\r/, "", ln)
      if (jb == "") { c = ln; sub(/^[ \t]+/, "", c); if (c ~ /^#/) next; jat = FILENAME ":" FNR }
      if (substr(ln, length(ln)) == "\\") { jb = jb substr(ln, 1, length(ln) - 1) " "; next }
      ln = jb ln; jb = ""; at = jat; c = ln; sub(/^[ \t]+/, "", c) }
    ln ~ /^function[ \t]+[A-Za-z_][A-Za-z0-9_:-]*/ || ln ~ /^[A-Za-z_][A-Za-z0-9_:-]*[ \t]*\(\)[ \t]*\{/ {
      if (fn != "") write_held_scope("F")
      fn = ln; sub(/^function[ \t]+/, "", fn); sub(/[ \t(].*$/, "", fn); sub(/\{.*$/, "", fn)
      body = ln; sub(/^[^{]*\{/, "", body); scan(body, at, "F")
      if (ln ~ /\}[ \t;]*$/) write_held_scope("F")
      next }
    ln ~ /^\}/ { if (fn != "") write_held_scope("F"); next }
    { scan(c, at, fn != "" ? "F" : "T") }
    END { if (fn != "") write_held_scope("F"); write_held_scope("T")
          for (e in ex) if (!(e in cand)) hits = hits "\nFEED_WRITER_EXEMPT_FNS names " e "(), which is no function holding a lease-carrying line without a feed call"
          for (h in helper) {
            if (!(h in seen)) hits = hits "\nFEED_WRITER_HELPER_FNS names " h "(), which is no function of the files read"
            else if (!(h in apnd) && !(h in calls)) hits = hits "\nFEED_WRITER_HELPER_FNS names " h "(), whose own body neither appends to the feed log nor calls another entry"
          }
          if (nl == 0) hits = hits "\nno line of the files read carries a lease-carrying write, so the census matched nothing and passes nothing"
          for (h in landfn) {
            if (!(h in seen)) land = land "\nFEED_LANDING_PUSH_FNS names " h "(), which is no function of the files read"
            else if (!(h in gpf)) land = land "\nFEED_LANDING_PUSH_FNS names " h "(), whose own body holds no git push line"
          }
          if (nland == 0) land = land "\nno line of the files read carries a landing push of the default branch, so the landing arm matched nothing and passes nothing"
          printf "%s", substr(hits lim2 land, 2) }' "$@")
  [ -n "$out" ] || return 0
  printf '%s\n' "$out"
  return 1
}
