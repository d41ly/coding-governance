#!/usr/bin/env bash
# push-main.sh — the sanctioned lander for a push to the default branch (TOOL-aLeasedGauntlet-1,
# ports adopter ic ARCH-aLeasedGauntlet-1).
#
# Reconciles the default branch BEFORE the pre-push full gate runs, so the gate never runs on an
# already-stale tree; if origin advances DURING the gate the push is rejected and this re-reconciles
# + re-gates, bounded by GOV_PUSH_MAIN_MAX_RETRIES (default 3). It sets a marker the pre-push hook
# requires, so a raw `git push` to the default branch is refused and steered here. Bypass:
# git push --no-verify.
#
# First push to a BRAND-NEW remote (no default-branch ref yet): seed it once with `git push
# --no-verify origin <branch>` — push-main reconciles an EXISTING branch and can't bootstrap one.
#
# USAGE
#   push-main.sh                             the attended landing: from the primary tree, with the
#                                            default branch checked out, pushing that branch.
#   push-main.sh            --slug <slug>    the attended landing, fenced on that build's lease.
#   push-main.sh --prepare  --slug <slug>   merge THIS branch onto the tip the remote advertises,
#                                            in place, and move the branch to that merge.
#   push-main.sh --land     --slug <slug>    push that prepared merge, and nothing else, as the
#                                            default branch.
#   push-main.sh --land     --slug <slug> --records-after-close
#                                            the same landing for a landed build's records alone, where
#                                            this session holds no lease to fence it on.
#   push-main.sh --carry    --slug <slug>    print what such a push would publish that rode in
#                                            through the LOCAL default branch; exit 1 on a commit
#                                            belonging to another build.
#   push-main.sh --prepared --slug <slug>    exit 0 when HEAD carries a prepared merge; read-only.
#   push-main.sh --release  --slug <slug>    drop that build's landing ticket, for a landing that was
#                                            abandoned; exit 1 when the remote holds none of its.
#   push-main.sh --post-merge <sha> --slug <slug>
#                                            start the post-merge bar on a landed commit, unless a run
#                                            for it already shows. Lands nothing and takes no ticket.
#
# THE LANDING TICKET (TOOL-aQueuedLanding-1). Where `.unattended.conf` reads RUN_CLAIMS="on", one landing at
# a time holds `refs/gov/landing-ticket/<branch>` on the remote, so no other landing moves the default
# branch under the merge it prepared. `--prepare` takes it before it reads the tip and keeps it, or gives
# back what it took when it fails; `--land` renews it, gives it back once the push landed and keeps it on a
# failure; the attended landing holds it until it exits. Another holder's live ticket is waited for, then
# exit 6; until that ticket's own expiry a read that fails is one more poll of the wait. A landing that waits
# holds a numbered place, `refs/gov/landing-place/<branch>/<n>`, and a free ticket goes to the lowest live
# number (TOOL-aNumberedPlace-1). A remote that refuses the ref costs one line, and the landing goes on without
# a ticket: the fast-forward push stays the check. The ticket names a build, or a digest of the clone for a
# landing with no slug, and never the machine or a path, since anyone who reads the remote reads it. Two
# variables, one to six digits of seconds each, else exit 2:
#   GOV_LANDING_TICKET_LIFE   10800        how long a ticket lives after its last write; one value per fleet
#   GOV_LANDING_TICKET_WAIT   the life     how long to wait for another holder; 0 stops at once
# What it does NOT do: refuse a push that ignored it, or order a lander from before the places, which reads
# none. `--land` names what moved the default branch since the ticket was taken, and an attended landing does
# where its own push met it.
#
# KIT VERSIONS ARE MINTED HERE, NOT ON A BRANCH (TOOL-aMendedFleet-65). The minting `--prepare` runs
# the deployer's `govkit.py mint` over the advertised tip..the branch tip and writes each kit version
# the landing owes, and that of each kit those writes themselves moved, once per kit, INTO the
# prepared merge; the attended landing mints over the fetched tip and commits the result as
# `mint: kit versions onto <remote>/<branch> at <sha8> for <unit>`, the
# newest unit the pushed range names, with a `Pass: none` trailer (TOOL-aRoutedQuill-3). A branch therefore
# owes no bump: the version check grades one only at the push boundary. Where no deployer resolves beside
# this lander, which is every adopter, both paths say so in one line and land as before. A mint writes
# no kickoff-manifest stamp and owes none: the manifest checker's check 5 passes over a change of
# version markers alone.
#
# GENERATED OUTPUTS ARE REGENERATED HERE TOO (TOOL-aPrimedIndex-4). After the mint, both paths run
# the run-gates kit's `regen.py --write` over the tree about to be pushed: a reconcile merge leaves
# the `merge=ours` indexes stale, and the push bar refuses a stale declared output before its first
# leg. `--prepare` folds what it moved into the prepared merge beside the mint; the attended landing
# commits it as `regen: generated outputs onto <remote>/<branch> at <sha8> for <unit>`, `Pass: none`.
# In `--prepare`, gov first's walk is folded before the regeneration, so a generator reading HEAD sees
# it committed (PLAY-dOrderedCharter-85), the order the attended landing's own commits keep.
# Each lander commit, and each fold, is made only when the stage holds a diff (`write_staged_change`,
# TOOL-dSettledStage-1): a regeneration staging no change makes no commit, and the landing goes on to
# the bar. A stage which fails refuses the landing with no push, and refuses the fold, rather than
# reading as nothing staged (TOOL-dSettledStage-3). A failed write refuses the landing as a refused
# mint does. No regen.py beside this lander
# says so in one line and lands as before. What it does NOT do: prove the result fresh -- the push bar's
# preflight is that check, and a regeneration cannot fix a check red for another reason.
# AFTER A LANDING (TOOL-aFrugalTurnstile-8). Both landing paths read `GATE_POST_MERGE` from the
# gate-env file committed at the landed tip; `local` starts the run-gates kit's post-merge bar on that
# tip, detached, and returns at once, logging to `<common-dir>/gate-post-merge-<sha8>.log` and
# recording the start in `<common-dir>/gate-post-merge.start`; `ci` says remote CI owns it. What
# this does NOT check: whether that bar ever finished, or what it published. The start record is one file, so
# `<common-dir>/gate-post-merge-<sha8>.started` keeps each commit's own time beside its log (DEPL-dShippedRelease-106 S59).
# `--post-merge <sha>` is the same start asked for by name (DEPL-dShippedRelease-13 S4), by the unattended
# kit's `--deploy core`: it runs under an undeclared key and under `ci` too, since its caller decided that a
# local run is owed, and prints `post-merge bar already shows for <sha8>` and starts none where the start
# record or the per-sha log names the sha. Exit 0 started or shown, 1 not started, 2 a <sha> that is no commit.
#
# THE FENCED PUSH (TOOL-dPlacedRequest-15). Given `--slug`, under `--land` or the attended landing,
# each attempt first asks the unattended driver beside this lander for the fence, `--lease fence
# build <slug>`, once and before it clears the hook's verdict files. A fence line names the lease
# ref, the tip the driver read and a beat parented on it; the push then carries the branch and the
# beat in ONE `git push --atomic` under `--force-with-lease=<lease ref>:<tip>`, so a holder replaced
# between that read and the push lands nothing, and the landed beat joins this node's change feed.
# `fence — none` (leases off, no lease on the remote) and no driver beside this lander push as before;
# a `lease refused` line, a beat that is the tip or not parented on it, and any read that is no
# well-formed line refuse, exit 1, nothing pushed. A fenced push that fails with the default branch
# unchanged reads the lease once: moved is `fenced`, the lease lost; unmoved is `unfenced`, the remote
# refused the atomic push, which never falls back to an unfenced one. What this does NOT check: the
# remote's support for `--atomic` before the bar runs, so such a remote spends a bar to say `unfenced`.
# A MOVE BY THIS HOLDER'S OWN WRITE IS `refenced` (TOOL-dPlacedRequest-29): a lease that moved is first
# re-read with `--lease fence build <slug> --after <the tip read>`, and a fence line there, this
# session's lease at the same epoch on a tip descending from the one read, retries the push within
# the same attempt bound and without re-preparing, the next attempt's fence read fencing on the new
# tip; only a refusal, a later epoch or another holder, is `fenced`. A re-fence read that does not
# answer, `lease refused — offline`, is `unreachable`, exit 1 with no abort remedy (TOOL-dPlacedRequest-43).
# THE `landed` NOTICE RIDES THE SAME PUSH (TOOL-dWellOiledMachine-60). After a fence line, each attempt
# asks the driver for the notice of the sha it will push, `--mail landing <slug> <sha>`: a `notice —
# <mail ref> <tip> <chain tip>` line adds the chain as a third refspec under its own
# `--force-with-lease`, so the branch, the beat and the notice land together or not at all, and an
# `unfenced` line names all three refspecs; `notice — none` (no dependent, leases off) pushes the two;
# a refused or unparsed notice refuses the landing, nothing pushed. The beat must release nothing: one
# whose `status` differs from the tip's or whose `renews` is not `no` is refused before the push, so
# the lease lives on after the landing. A re-run whose sha the remote already holds says `already
# held` and pushes nothing, no beat and no notice.
#
# WHY THE FLAGS EXIST — TOOL-dDerivedDocket-2. The attended path lands only from the primary tree
# with the default branch checked out, and it pushes that branch, which every build on the node
# shares. A run that is never on it therefore had to leave its own tree to land, and its landing
# could publish another build's unpushed commits. The flags land IN PLACE: the merge is made in the
# run's own worktree ONTO the advertised tip, exactly that merge is pushed as the default branch,
# and a commit that rode in through the local one and belongs to another build refuses the landing.
#
# EXIT CODES UNDER A FLAG. 0 done · 1 the landing was refused or failed · 2 an ARGUMENT refusal ·
# 3 an OBSERVATION failure: not a repository, an undeterminable default branch, an `ls-remote` or a
# fetch that did not answer. Two codes and not one, because a driver reads them differently: a 2
# says its own invocation is wrong and no retry will help, a 3 says the clone or the network is.
# 4 the push LANDED UNGATED: git reported success and the hook left no allow record for the pushed
# commit, so no bar certified what is now on the remote (TOOL-aSignalledHook-1). Retrying cannot
# help, because the push already happened; the landing needs a bar and a decision.
# 6 another landing holds the ticket, or waits ahead for it, and the wait ran out: nothing was pushed, and
# the same command is the retry (TOOL-aQueuedLanding-1).
# 5 the landing queue holds this build back: another build lands first, or its owner has not said
# `land-next`. Nothing was pushed, and this build's ticket is given back (DEPL-dShippedRelease-12).
# The no-argument invocation keeps BASE's codes, its own exit 2 included, and adds the 6; with `--slug`
# it adds the 5. A queue that could not be asked is no 5: a remote that did not answer it is the 3, and any
# other failure of it the 1 (DEPL-dShippedRelease-72).
#
# A LANDED BUILD'S RECORDS (DEPL-dShippedRelease-68, DEPL-dShippedRelease-94). `--records-after-close`, under `--land`
# alone, lands what a build still owes once its run holds its lease no more: the record of its close, made after the lease
# ended, which the fence refuses for good, or after a landing that defers units handed it to the next run. It passes the
# fence, and so asks for no notice, only while the loop kit's `deploy_items.py` answers BOTH of its verbs with exit 0:
# `late-records`, which reads the build lease `terminal`, or another run's or nobody's after a landing that carries units
# forward, and `records-landing`, which says HEAD would land that build's records and nothing else. Both are read before the
# turn is taken, in place of the queue's order, which a records landing skips, and again before each push. A lease this
# session holds, a lease not ended whose build's landing deferred nothing, any other commit, a kit that is absent and a read
# that does not answer each refuse, exit 1, nothing pushed. It takes the landing ticket and runs the bar as any `--land`
# does. It starts no post-merge bar, since the tree it lands from is taken away after it, and names the command
# that does.
#
# THE LANDING QUEUE AND THE FENCED TURN (DEPL-dShippedRelease-12). Under `--slug`, `--land` and the attended
# landing ask the loop kit's `deploy_items.py admit --slug <slug>` once, before they take the ticket, and ONLY ITS
# EXIT 0 LANDS (DEPL-dShippedRelease-72): its exit 3 is the exit 5 above, `held`; its exit 4, a remote that did not
# answer, the observation code, `unreachable`; and every other exit, a refused read or a crash, the exit 1,
# `admission-error`, as is no python to ask with. Each names the exit and pushes nothing. Where RUN_CLAIMS is not on, with
# no `--slug`, or with no loop kit beside this lander, there is no queue to ask: one `push-main: no landing turn —
# <why>` line says so and the landing goes on as it did. The push of a landing that holds the
# ticket carries the ticket too, renewed, under a lease on the ticket read, in one `--atomic` push: a holder
# another landing replaced lands nothing, and reads as a race.
#
# THE OUTCOME RECORD (DEPL-dShippedRelease-12). `--land` and the attended landing write
# `<common-dir>/gov/landing-outcome/<sha>` at every exit but an argument refusal: `key: value` lines of `class`,
# `landing_prior_tip`, `allow`, `run`, `bar`, `remote-before` and `remote-after`, `run` the gate run id the allow
# record of this sha names (DEPL-dShippedRelease-1), else `none`. The classes are `landed-gated`,
# `landed-ungated`, `nothing-pushed`, `held`, `unreachable`, `admission-error` and `refused`; an exit 2 is the caller's own and has
# no record. A second attempt at one sha replaces the first, and nothing prunes them. What it does NOT record:
# a lander that was killed.
#
# A SQUASH (DEPL-dShippedRelease-27). Both landings read the commits about to be pushed for a squash, by the policy key
# `commits.squash`: under `refuse` one is refused, exit 1 with nothing pushed; else what was found is printed and lands, and
# the landing record's `carries` names a loss. `check_squash_landing` below states the rest.
#
# THE QUEUE EXIT (DEPL-dShippedRelease-93). After that record a landing of the class `landed-gated`, `landed-ungated` or
# `nothing-pushed` takes its build out of the queue through `deploy_items.py queue-exit --why landed`. The landing
# stands either way: a row that could not be written prints `queue exit not written · <why>` and moves no exit code.
# One the queue admitted and a later step `refused` takes its build out too, `--why refused`, so a landing typed by hand
# holds nobody back (DEPL-dShippedRelease-106 S56); the loop kit's `land` writes that row itself, so it is left to it. A landing of a
# build's records alone writes neither row (DEPL-dShippedRelease-125 S34).
set -u
# The lander's version, read by its descriptor's `version_from` (TOOL-dWellOiledMachine-10 S14).
PUSH_MAIN_VERSION=1.12   # gov:kit push-main@1.12 — the deployer's read

# ---- ARGUMENTS, parsed before the first git call ------------------------------------------------
# BASE accepted no arguments and IGNORED any it was given, so a mistyped `--land` ran the attended
# path and pushed the local default branch — the exact hazard these flags exist to remove. Anything
# that is not one of the six flags, its `--slug` or `--land`'s own `--records-after-close` is therefore
# refused, and that refusal is the one observable change to the no-flag contract. It reaches only an
# invocation that passed something.
MODE=""
SLUG=""
SLUG_SET=""
PM_SHA=""   # `--post-merge`'s value
RECORDS_AFTER_CLOSE=""   # set by `--records-after-close`, for `--land` alone
while [ "$#" -gt 0 ]; do
  case "$1" in
    --prepare|--land|--carry|--prepared|--release|--post-merge)
      if [ -n "$MODE" ]; then
        echo "push-main: '$1' and '--$MODE' are two different acts — run one flag per invocation." >&2
        exit 2
      fi
      MODE=${1#--}; shift
      [ "$MODE" = post-merge ] || continue
      if [ -z "${1:-}" ]; then
        echo "push-main: --post-merge needs the landed sha as its value." >&2
        exit 2
      fi
      PM_SHA=$1; shift ;;
    --slug)
      if [ "$#" -lt 2 ]; then
        echo "push-main: --slug needs the build slug as its value." >&2
        exit 2
      fi
      SLUG=$2; SLUG_SET=1; shift 2 ;;
    --records-after-close)
      if [ -n "$RECORDS_AFTER_CLOSE" ]; then
        echo "push-main: --records-after-close is given twice." >&2
        exit 2
      fi
      RECORDS_AFTER_CLOSE=1; shift ;;
    --slug=*)
      echo "push-main: spell the slug as two words, '--slug <slug>': $1" >&2
      exit 2 ;;
    *)
      echo "push-main: unrecognised argument '$1' — the flags are --prepare, --land, --carry, --prepared, --release and --post-merge <sha>, each with --slug <slug>, and --land takes --records-after-close too; no argument at all is the attended landing, and '--slug <slug>' alone is the attended landing fenced on that build's lease." >&2
      exit 2 ;;
  esac
done
if [ -n "$RECORDS_AFTER_CLOSE" ] && [ "$MODE" != land ]; then
  echo "push-main: --records-after-close is --land's alone: push-main.sh --land --slug <slug> --records-after-close" >&2
  exit 2
fi
# THE ATTENDED LANDING TAKES `--slug` TOO (TOOL-dPlacedRequest-15 S6): with it the landing fences on
# that build's lease, and without it the landing names no build and covers no lease.
if [ -n "$MODE" ] || [ -n "$SLUG_SET" ]; then
  # A slug reaches a commit message and a lease ref, so a traversal or a blank is refused here, before
  # anything runs; the slug grammar itself is asked below, once the kit resolver is defined, and still
  # before anything is written (TOOL-dTotalRecall-5 S7).
  case "$SLUG" in
    *[!A-Za-z0-9-]* | "" | [!A-Za-z]*)
      echo "push-main: ${MODE:+--$MODE needs }--slug <slug>, a build-folder name: a letter, then letters, digits or dashes: '$SLUG'" >&2
      exit 2 ;;
  esac
fi
# What an OBSERVATION failure exits with. BASE spells 2 for every one of them and that spelling is
# kept for the no-flag path; under a flag they are 3, so a driver can tell "your invocation is
# wrong" from "the remote did not answer" (S7).
obs=2
[ -n "$MODE" ] && obs=3

# This script's own directory, read BEFORE the cd below: a relative $0 resolves from the caller's
# directory and nowhere else. It is the tool root the lexicon kit is looked for in (TOOL-aMendedFleet-3).
self_dir=$(cd "$(dirname "$0")" 2>/dev/null && pwd) || self_dir=""
top=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "push-main: not a git repo" >&2; exit "$obs"; }
cd "$top" || exit "$obs"

# THE REMOTE FIRST, then ITS default branch (TOOL-aRepatriatedFork-8 S1). This read `origin/HEAD`
# before it knew which remote it would push to, so on a node whose remote is named anything else
# (adopter ic's node `d` names it after the project) it exited 2 before its first fetch. The ladder
# is the lib dir's canonical since TOOL-dLadderedRemote-1, inlined below and gated byte-identical, so
# every probe that asks which ref "landed" means now answers as this lander does. Several remotes and
# none configured is a refusal: guessing picks a remote nobody chose.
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
branch=$(git symbolic-ref --short HEAD 2>/dev/null || true)
if ! resolve_remote_sh; then
  echo "push-main: can't determine which remote to land on — $RR_WHY" >&2
  exit "$obs"
fi
remote=$RR_REMOTE
if [ -z "$remote" ]; then
  echo "push-main: this repository has no remote to land on. Add one: git remote add <name> <url>." >&2
  exit "$obs"
fi

# Resolve the default branch, GOV_DEFAULT_BRANCH first then that remote's HEAD. Fail CLOSED if neither
# is set — silently assuming 'main' would let a push to a real 'develop'/'master' default run un-gated.
def=$RR_BRANCH
if [ -z "$def" ]; then
  echo "push-main: can't determine the default branch ($remote/HEAD unset, GOV_DEFAULT_BRANCH unset) —" >&2
  echo "  set it with 'git remote set-head $remote -a', or export GOV_DEFAULT_BRANCH=<branch>." >&2
  exit "$obs"
fi
max=${GOV_PUSH_MAIN_MAX_RETRIES:-3}
gd=$(git rev-parse --git-dir)
# THE TRUSTED HOOKS (TOOL-dWellOiledMachine-10 S14). A landing runs the hooks core.hooksPath names, and only
# the copy check-wiring's session arm takes from the default branch, `<git-common-dir>/gov/hooks`, is one a
# branch cannot have weakened; a landing under any other value is refused, exit 2, naming both paths. The
# two read-only flags and `--post-merge` land nothing and are not refused. WHAT THIS DOES NOT CHECK: the copy's freshness, and
# a `-c core.hooksPath=` given to a git this script does not start.
# Both sides pass through ONE normaliser (TOOL-dWellOiledMachine-79 S22), so `C:\…`, `C:/…` and `/c/…` spellings
# of one directory compare equal: `pwd -W` where the shell has it (MSYS), else `pwd -P`.
derive_abs_dir() { # <dir> -> its absolute spelling on stdout; rc 1 where it is no directory
  (cd "$1" 2>/dev/null && { pwd -W 2>/dev/null || pwd -P; })
}
case "$MODE" in
  carry|prepared|post-merge) ;;
  *) _hp_trusted=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)/gov/hooks
     _hp_cur=$(git config core.hooksPath 2>/dev/null || true)
     _hp_a=$(derive_abs_dir "$_hp_trusted") || _hp_a=""
     _hp_b=""; [ -z "$_hp_cur" ] || _hp_b=$(derive_abs_dir "$_hp_cur") || _hp_b=""
     # TOOL-dWellOiledMachine-90 S24: a Windows path compares case-blind, so `C:/PROJECTS/…` is `c:/projects/…`.
     case "${OSTYPE:-}" in msys*|cygwin*) _hp_a=${_hp_a,,}; _hp_b=${_hp_b,,} ;; esac
     # A clone not yet moved (§4 Rollout, §8 F11): with no trusted copy, one line, and the landing goes on.
     if [ -z "$_hp_a" ]; then
       echo "hooks-path — no trusted copy yet · run check-wiring.sh --fix in the primary tree" >&2
     elif [ "$_hp_a" != "$_hp_b" ]; then
       echo "push-main: REFUSING — core.hooksPath is '${_hp_cur:-unset}', not the trusted copy $_hp_trusted, so the hooks that would grade this landing are not the default branch's. Run: bash ${self_dir:-<prefix>}/check-wiring.sh --fix" >&2
       exit 2
     fi ;;
esac
marker="$gd/push-main-active"
# THE HOOK'S VERDICT (S2): `<token><TAB><message>`, written by .githooks/pre-push on every refusal and
# on a red bar, cleared by it on every run and by this script before every push.
refusal="$gd/pre-push-refusal"
# THE BAR THE HOOK VETTED (closing review round 1 H1): `<class><TAB><path><TAB><blob>`, written by the
# hook once it has vetted the bar and before it runs it, cleared by it on every run and by this script
# before every push. The lander marker is written only when it reads `default` or `tracked`.
barfile="$gd/pre-push-bar"
# THE HOOK'S ALLOW RECORD (TOOL-aSignalledHook-1): `<pushed sha><TAB><gate run id>`, written by the
# hook only at its one success exit on a default-branch push, cleared by it on every run and by this
# script before every push. git's exit 0 is not a verdict: on Git for Windows a hook that dies by a
# signal, KILL included, is read as success, and the push lands with no bar. Read by check_push_allow.
allowfile="$gd/pre-push-allow"

# The marker is a SOFT advisory guard: a SIGKILL/OOM/power-loss during the gate can leak it (this
# trap can't catch those). Worst case a later raw push skips reconcile-before-gate and wastes ONE
# gate run; nothing red reaches origin, and the next push-main run's EXIT trap clears a stale marker.
#
# NOT INSTALLED FOR THE TWO READ-ONLY FLAGS. `--carry` and `--prepared` answer a question and write
# nothing, and a trap that removes a file is a write — one a concurrent `--land` in this same
# worktree would feel. Their claim to write nothing is kept true here rather than asserted. `--post-merge`
# pushes nothing and holds no ticket, so it installs none either.
#
# THE EXIT TRAP ALSO DROPS THE LANDING TICKET (TOOL-aQueuedLanding-1) where TICKET_DROP is set. The signal
# trap does not: a signal that resumes leaves a landing which still needs its ticket.
# THE SAME TRAP WRITES THE OUTCOME RECORD (DEPL-dShippedRelease-12 S7), since it alone sees every exit; LAND_ACT
# is empty until a landing starts, so an exit before that writes none. A landed class then takes the build out of
# the landing queue (DEPL-dShippedRelease-93 S2), before the ticket is dropped, so the next landing finds both free.
TICKET_DROP=""
LAND_ACT=""      # the ref this landing pushes: `HEAD` or `refs/heads/<def>`
LAND_SHA=""      # the commit the last push of this attempt named
LAND_PRIOR=""    # the default branch's tip read before that push
LAND_TRIED=""    # the last push's exit, or empty before one, so the hook's allow and bar files are this run's
LAND_LOST=""     # set where a probe of the remote failed and nothing had refused
LAND_UNASKED=""  # set where the landing queue neither admitted this landing nor held it back
LAND_CLASS=""    # the class the outcome record was written for, empty where none was
case "$MODE" in
  carry|prepared|post-merge) ;;
  # A signal RESUMES here, deliberately, unlike the F5 fix in run-selftests. bash defers a trap until
  # the foreground `git push` returns, so an exiting handler would publish the push and then exit
  # before write_lander_marker: a landed push with no marker, which `--landed` refuses. Resuming lets
  # the push and its record finish together (closing review round 2, F1).
  *) trap 'rm -f "$marker"' INT TERM
     trap 'LAND_RC=$?; rm -f "$marker"; [ -z "$LAND_ACT" ] || { write_landing_outcome "$LAND_RC"; write_queue_leave; }; [ -z "$TICKET_DROP" ] || remove_landing_ticket' EXIT ;;
esac

# KEEP THE CONNECTION ALIVE ACROSS THE GATE. The gate runs INSIDE the push: git connects and
# negotiates refs BEFORE `pre-push` fires - that is how the hook receives remote_sha on stdin - and
# the socket then idles for the entire bar. A server closes an idle SSH session, so the push dies at
# the very end, AFTER a green gate, with "Connection closed by remote host" and "unable to write
# flush packet: Broken pipe". The refusal this script prints for that case names auth, permissions
# and protocol, which is why it reads as anything except a timeout.
#
# It is not intermittent. It is a deadline race that a slow bar loses every time, so the longer the
# adopter's bar, the more certain the failure - and the failure lands on the attempt that did
# everything right.
#
# Measured on adopter ic (node `a`, 2026-08-27), same objects and same auth throughout: a push
# to a scratch ref, whose hook ran only a ~4-minute subset, SUCCEEDED; four pushes to main, whose hook
# ran the 16-to-65-minute full bar, all died this way, two of them after the gate printed PASSED.
# Setting these three options and changing nothing else landed it first try. That repo's charter had
# recorded the same failure a fortnight earlier as "unrelated to code".
#
# THIS REPO PUSHES OVER HTTPS and so cannot exercise it, which is exactly why it went unnoticed here:
# the exposure belongs to every adopter that installs this lander and pushes over SSH.
#
# `:=` so a caller who has their own GIT_SSH_COMMAND keeps it - theirs may carry an identity or a
# proxy this must not drop. ServerAliveCountMax is deliberately large: the product with the interval
# is the tolerated silence, and it has to outlast the SLOWEST bar an adopter can produce, not the
# fastest. Costs one 32-byte keepalive every 30 s on an otherwise idle socket.
# The wiring checker derives `core.sshCommand` from the definition line below by reading this file,
# never sourcing it, so its shape is a contract: ONE line, `GOV_SSH_KEEPALIVE='...'`, single-quoted.
GOV_SSH_KEEPALIVE='ssh -o ServerAliveInterval=30 -o ServerAliveCountMax=120 -o TCPKeepAlive=yes'
: "${GIT_SSH_COMMAND:=$GOV_SSH_KEEPALIVE}"
export GIT_SSH_COMMAND

# ---- SHARED BY BOTH PATHS -----------------------------------------------------------------------
# Lifted out of the attended path by TOOL-dDerivedDocket-2 so the in-place landing writes the same
# record and classifies a failure by the same reading. Two spellings of either would be two answers
# to one question, and the copy is always the one that drifts. What each one READS is
# TOOL-aRepatriatedFork-5 and -8's: the hook's own verdict and the bar it vetted, never the push's words.

# THE ORDER OF EVIDENCE is adopter ic's: the hook's own verdict; else a probe of the push URL, so that
# unreachability is OBSERVED rather than inferred; else fetch and ancestry, a race or a failure the
# hook did not claim. An absent verdict is the cue to probe, never a pass: a hook that predates the
# channel, or a push that died before the hook ran, writes none. The push's own output is never an
# input here (the attended push says why, S2). Every class but `race` has already said why on
# stderr; a caller retries on `race` and `refenced` and exits 1 otherwise.
derive_push_failure() {  # -> refused | unreachable | unchanged | refenced | fenced | unfenced | race on stdout
  local tok msg lt fr ft rc
  tok=""; msg=""
  # THE RECORD DOOR REFUSED BEFORE ANY PUSH (TOOL-dWellOiledMachine-58 S2): its line is printed.
  [ -z "$PUSH_DOOR_REFUSED" ] || { echo refused; return 0; }
  [ -f "$refusal" ] && IFS=$'\t' read -r tok msg < "$refusal"
  case "$tok" in
    gate-red)
      echo "push-main: the bar RAN and is RED, so nothing was pushed — read $gd/gate-last-summary.txt, fix it, and re-run push-main." >&2
      echo refused; return 0 ;;
    head-moved)
      echo "push-main: the bar ran GREEN but HEAD moved while it ran, so the green does not describe the pushed tree — re-run push-main. ($msg)" >&2
      echo refused; return 0 ;;
    signalled)
      # TOOL-aSignalledHook-1: the hook was sent a signal, so a bar may have run and been stopped
      # part-way. Nothing was pushed; whatever sent the signal decides whether to try again.
      echo "push-main: the pre-push hook was sent a signal and refused, stopping any bar it had started, so nothing was pushed — re-run push-main when whatever stopped it is done. ($msg)" >&2
      echo refused; return 0 ;;
    ?*)
      echo "push-main: pre-push refused the push ($tok) — a precondition; no leg ran: $msg" >&2
      echo refused; return 0 ;;
  esac
  if ! git ls-remote "$(git remote get-url --push "$remote" 2>/dev/null || printf '%s' "$remote")" "refs/heads/$def" >/dev/null 2>&1; then
    echo "push-main: could not reach $remote — a probe of its push URL failed after the push did, and the hook left no verdict; retry when the remote is reachable." >&2
    echo unreachable; return 0
  fi
  git fetch "$remote" "$def" 2>/dev/null || true
  if git merge-base --is-ancestor "$remote/$def" HEAD 2>/dev/null; then
    echo "push-main: the push failed, $remote/$def is unchanged and reachable, and the hook left no verdict — the remote refused it or the hook predates its refusal channel; read the push output above." >&2
    # A FENCED PUSH READS ITS LEASE ONCE, here and only here (TOOL-dPlacedRequest-15 S4): moved from
    # the tip the fence read is `refenced` where the driver re-fences on it and `fenced` otherwise
    # (TOOL-dPlacedRequest-29 S2), unmoved is `unfenced`; a read that fails stays `unchanged`.
    if [ -z "$FENCE_REF" ]; then
      ! check_ticket_moved || { echo race; return 0; }
      echo unchanged; return 0
    fi
    if ! lt=$(git ls-remote "$remote" "$FENCE_REF" 2>/dev/null); then
      echo "push-main: the lease $FENCE_REF could not be read after the fenced push failed, so whether it was taken is unknown; nothing landed." >&2
      echo unchanged; return 0
    fi
    lt=${lt%%[[:space:]]*}
    if [ "$lt" != "$FENCE_TIP" ]; then
      # The re-fence runs in this function's own subshell, so the FENCE_ names it sets die with it;
      # the next attempt's fence read is the one its push carries (S3).
      fr=$FENCE_REF; ft=$FENCE_TIP
      read_fence_line "$ft" && rc=0 || rc=$?
      if [ "$rc" = 0 ] && [ -n "$FENCE_REF" ]; then
        echo "push-main: the lease moved under this holder's own write; re-fencing on ${FENCE_TIP:0:8} (attempt $((attempt + 1))/$max)" >&2
        echo refenced; return 0
      fi
      # THE RE-FENCE READ DID NOT ANSWER (TOOL-dPlacedRequest-43 S28): whether the lease was taken is
      # unknown, so the holder is told to retry, never to abort. ONLY AN EXPLICIT REFUSAL BY THE LEASE
      # IS `fenced` (TOOL-dPlacedRequest-99 S3): `read_fence_line`'s 1. Its 3 offline, its 4 for every
      # read it could not use, a `lease not written` line and a bad beat among them, and a `none`
      # answer are `unreachable`, a retry with no abort remedy.
      if [ "$rc" != 1 ]; then
        echo "push-main: unreachable — the lease $fr moved from ${ft:0:8} and the re-fence read gave no answer this lander can use (return $rc), so whether it was taken is unknown; nothing landed, retry when the remote answers." >&2
        echo unreachable; return 0
      fi
      echo "push-main: fenced — the lease $fr was taken after the fence read it at ${ft:0:8} and is now ${lt:-deleted}, so the atomic push landed nothing; end the run with --abort $SLUG --code claim-lost." >&2
      echo fenced; return 0
    fi
    # THE TICKET AFTER THE LEASE (DEPL-dShippedRelease-12 S5): a landing whose turn was taken over lost a race.
    ! check_ticket_moved || { echo race; return 0; }
    echo "push-main: unfenced — the remote refused the atomic push of $PUSH_REFSPECS while the lease $FENCE_REF still reads ${FENCE_TIP:0:8}, so nothing landed; a remote without atomic pushes cannot fence a landing, and leases stay off there: RUN_CLAIMS=\"off\" in .unattended.conf lands unfenced again." >&2
    echo unfenced; return 0
  fi
  echo race
}

# THE LANDER MARKER, when the project declares one. It carries the pushed COMMIT, not just its own
# existence: a bare touched file is satisfied by any previous landing, which is the
# pass-by-finding-anything shape the unattended kit's own Definition of Done was stuck in before
# this. The unattended verb compares the sha, so evidence of an earlier landing cannot stand in
# for this one. Written only on the branch where the push actually succeeded, which is the whole
# point of it being evidence.
#
# SOURCED, not sed-parsed. The driver SOURCES this conf, so parsing it here with a pattern that
# only matches a double-quoted value read a DIFFERENT value than the reader did for any unquoted
# or single-quoted declaration - one half honouring a key the other could not see. A subshell
# source is the driver's exact semantics without polluting this script's namespace.
# check_push_allow — after git reports a push successful, require the hook's allow record to name
# the pushed commit (TOOL-aSignalledHook-1). Without it the push is on the remote and no bar
# certified it: the hook was killed, and on Git for Windows a hook that dies by a signal reads as
# success. The trap in the hook turns every catchable signal into a refusal, so what reaches this
# line is a KILL or a TerminateProcess. It cannot be undone here, only refused the name `landed`:
# no lander marker, a line saying what happened, and exit 4 from the caller. The lander's own EXIT
# trap still clears its marker file.
# THE PUSHED SHA AND THE REMOTE'S TIP ARE CAPTURED BEFORE THE PUSH and passed in, never re-read after
# it: a commit landing in this tree during the upload would otherwise read as a push no hook allowed.
# NOTHING PUSHED IS NOT UNGATED. When the remote already held the commit, git runs the hook with no ref
# lines, the hook exits as `skip-nondefault` and writes no record, and git still exits 0; that
# re-run of a landing that already happened is reported as such (closing review round 1).
# THE UNGATED LANDING IS RECORDED (TOOL-dWitnessedBar-2 S3): one `bypass=ungated-landing` line through
# `write_bypass_line`, under the `hooks.bypass` value `check_landing_verdict` read, its `tree_verdict`
# the runner-written per-tree verdict of the pushed SHA's tree as the run-gates kit's `local-hook`
# reader reads it: GREEN or RED as its line reads, `none` for every other state or where no reader
# answers. So a hook killed after a green bar is told from a push no bar judged. The exit is unmoved.
check_push_allow() {  # pushed sha · the remote's tip before the push -> 0 when the hook allowed it; else the UNGATED report and 1
  local pushed=$1 was=$2 sha="" run="" tv=none got py dir out
  if [ "$pushed" = "$was" ]; then
    echo "push-main: $remote/$def already held ${pushed:0:8} before this push, so nothing was pushed and no hook verdict is owed." >&2
    return 0
  fi
  [ -f "$allowfile" ] && IFS=$'\t' read -r sha run < "$allowfile"
  [ -n "$sha" ] && [ "$sha" = "$pushed" ] && return 0
  echo "push-main: landed UNGATED — git reports ${pushed:0:8} pushed to $remote/$def, but the pre-push hook left no allow record for it${sha:+ (its record names ${sha:0:8})} in $allowfile. The hook was killed before it decided: on Git for Windows a hook that dies by a signal reads as success. The commit is on $remote and NO bar certified it; NOT writing the lander marker. Run the bar on $remote/$def and decide whether to keep it." >&2
  if got=$(resolve_lander_kit run-gates verdict_backends.py); then
    py=${got%%$'\t'*} dir=${got#*$'\t'}
    out=$(cd "$top" && "$py" "$top/$dir/verdict_backends.py" read --backend local-hook --sha "$pushed" 2>/dev/null)
    case "$out" in
      *"verdict: local-hook · GREEN · "*) tv=GREEN ;;
      *"verdict: local-hook · RED · "*) tv=RED ;;
    esac
  fi
  write_bypass_line ungated-landing "$pushed" "${HOOKS_BYPASS:-allowed}" "$tv"
  return 1
}

# `write_bypass_line <kind> <sha> <policy> [<tree verdict>]` records one hook bypass (TOOL-dWitnessedBar-2
# S2): one `ev=once` line, `decision=bypass`, in the pushes journal, `runlog/pushes.log` under the git
# common dir, in the runlog kit's grammar, and one `bypass:` line on stderr. BYTE-IDENTICAL in the
# lander and the pre-push hook, which ships verbatim and sources no kit; the lander suite holds the
# pair. EVIDENCE, NEVER AN INPUT: nothing branches on the line, a failed append prints one line and
# moves no exit, and `GOV_RUNLOG=0` writes no journal line. Every value is a fixed token or hex, so
# none needs the grammar's escaping, and the line is far under its cap.
write_bypass_line() { # kind · sha · policy · [tree verdict] -> one journal line and one stderr line
  local t gcd tab=$'\t'
  if [ -n "${EPOCHREALTIME:-}" ]; then t=${EPOCHREALTIME/,/.}; else printf -v t '%(%s)T' -1; fi
  echo "bypass: $1 · ${2:0:8} · hooks.bypass $3${4:+ · tree verdict $4} · recorded in runlog/pushes.log" >&2
  [ "${GOV_RUNLOG:-}" != 0 ] || return 0
  gcd=$(cd "$(git rev-parse --git-common-dir 2>/dev/null)" 2>/dev/null && pwd) || gcd=""
  if [ -n "$gcd" ] && { [ -d "$gcd/runlog" ] || mkdir "$gcd/runlog" 2>/dev/null; } \
     && { printf '%s\n' "v=1${tab}t=$t${tab}p=pushes${tab}ev=once${tab}decision=bypass${tab}bypass=$1${tab}sha=$2${tab}policy=$3${4:+${tab}tree_verdict=$4}" >> "$gcd/runlog/pushes.log"; } 2>/dev/null; then
    return 0
  fi
  echo "${0##*/}: run log — cannot append to ${gcd:-(no git dir resolved)}/runlog/pushes.log, so this bypass is not recorded there; the exit is unaffected" >&2
  return 0
}

write_lander_marker() {  # -> 1 when the push landed but the record could not be written
  local lm _gcd bar barpath barblob
  [ -f .unattended.conf ] || return 0
  lm=$(. ./.unattended.conf 2>/dev/null; printf '%s' "${LANDER_MARKER:-}")
  # A STUB-GATED PUSH IS NOT A LANDING (TOOL-aRepatriatedFork-5). GOV_GATE_CMD_TEST is the hook's
  # one declared escape: it lets an untracked stub stand in for the bar so the hook can be tested
  # at all. The marker is what `unattended.sh --landed` accepts as a landing through this lander,
  # so writing it here would let a push nobody's bar gated read as a gated landing.
  #
  # READ FROM THE HOOK'S VERDICT, NEVER FROM THIS ENVIRONMENT (closing review round 1 H1). This
  # tested GOV_GATE_CMD_TEST in its own environment, and the hook also takes it from the
  # gate-env.sh it sources, so a stub-gated push got the marker. No verdict at all, from a hook
  # that predates the file or never reached the bar, is not a gated landing either.
  bar=""; barpath=""; barblob=""
  [ -f "$barfile" ] && IFS=$'\t' read -r bar barpath barblob < "$barfile"
  case "$bar" in
    default|tracked) ;;
    stub) [ -n "$lm" ] && echo "push-main: pushed $def, and the hook vetted the bar as a declared STUB (GOV_GATE_CMD_TEST); NOT writing the lander marker ($lm), because a stub-gated push is not a landing." >&2
          lm="" ;;
    *)    [ -n "$lm" ] && echo "push-main: pushed $def, but the hook recorded no vetted bar in $barfile, so nothing says a bar gated this push; NOT writing the lander marker ($lm)." >&2
          lm="" ;;
  esac
  [ -n "$lm" ] || return 0
  # RESOLVED AGAINST THE GIT COMMON DIR, which is the only directory both halves agree on. It
  # was tree-relative and wrong twice: each half resolved it against its own cwd, and in a
  # LINKED WORKTREE `.git` is a FILE, so `.git/unattended-landed` fails with `Not a directory`
  # and no unattended run could ever land from one.
  #
  # AND THE FAILURE IS REPORTED. `2>/dev/null || true` meant a lander that pushed but could
  # not record it still printed `landed`, and `--landed` then refused blaming the lander for
  # writing nothing - the one diagnosis guaranteed to send the reader at the wrong half.
  _gcd=$(cd "$(git rev-parse --git-common-dir 2>/dev/null)" 2>/dev/null && pwd) || _gcd=""
  if [ -z "$_gcd" ]; then
    echo "push-main: pushed $def, but could not resolve the git common dir to write the lander marker ($lm). The push SUCCEEDED and is not recorded." >&2
    return 1
  fi
  # The pushed commit FIRST, since `--landed` reads the line's first sha; then the bar the hook
  # vetted, by class, path and blob (M1), so a reader can tell the whole bar from a cheap one.
  if ! printf 'landed %s at %s by push-main bar %s %s %s\n' "$def" "$(git rev-parse HEAD)" "$bar" "$barpath" "$barblob" > "$_gcd/$lm"; then
    echo "push-main: pushed $def, but could not write the lander marker at $_gcd/$lm. The push SUCCEEDED and is not recorded." >&2
    return 1
  fi
  return 0
}

# THE POST-MERGE BAR, where the landed tip declares one (TOOL-aFrugalTurnstile-8, design D10). The
# declaration is `GATE_POST_MERGE` in the gate-env file AS COMMITTED AT THE LANDED TIP, read by
# `git show` and parsed by `read_policy_key`, a byte-identical copy of the pre-push hook's (the hook
# ships verbatim and sources no kit; push-main.test.sh holds the pair). Never the working tree, never
# R, never this environment: the bar that runs is the one the landed commit asks for.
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
# `local` starts the run-gates kit's post-merge script on the landed tip, DETACHED: all three streams
# redirected and under nohup, because a background job that keeps the lander's stdout makes every
# `$(...)` capture of push-main wait for the whole bar. The start goes to stderr and to a key-per-line
# record, `<common-dir>/gate-post-merge.start`; the log is per sha so a second landing cannot truncate
# a bar still writing. `ci` and a value outside the set print one line and start nothing; undeclared
# prints nothing. Always 0: the landing already happened, so a failure to start is a line, not a code.
# WHAT THIS DOES NOT CHECK: whether the bar it started ever finished or published a verdict.
# THE BAR IS NOT THIS LANDER'S (TOOL-aTetheredBrood-5 S5): it starts with `outer_owners`, the owner chain
# this lander was handed before it joined it, and with `--owner` it declares itself a detached owner of
# its legs. The python goes as a path: the script admits files alone and an override may be a bare name.
outer_owners=${PROCMON_OWNERS:-}; owner_py=""; owner_kit=""
# GIVEN A SHA AND `undeclared`, by `--post-merge` alone, it starts on that sha whatever `local`, `ci` or no
# value it declares (DEPL-dShippedRelease-13 S4): the caller read the key, and asks because a local run is owed.
run_post_merge() {  # [sha, HEAD by default · `undeclared`] -> 0 always; one stderr line whenever the landed tip declares anything
  local tip=${1:-} blob pm py dir gcd log pid winpid got rc
  local -a own=()
  [ -n "$tip" ] || tip=$(git rev-parse HEAD 2>/dev/null) || return 0
  blob=$(git show "$tip:.githooks/gate-env.sh" 2>/dev/null) || blob=""
  pm=$(read_policy_key "$blob" GATE_POST_MERGE)
  if [ "${2:-}" = undeclared ]; then case "$pm" in ''|ci) pm=local ;; esac; fi
  case "$pm" in
    '')    return 0 ;;
    ci)    echo "push-main: post-merge bar — GATE_POST_MERGE=ci at ${tip:0:8}, so remote CI runs it; nothing started here." >&2
           return 0 ;;
    local) [ -z "$RECORDS_AFTER_CLOSE" ] || {
             echo "push-main: post-merge bar — not started from this tree, which goes with its landing. From one that stays: push-main.sh --post-merge ${tip:0:8} --slug $SLUG" >&2
             return 0; } ;;
    *)     echo "push-main: post-merge bar NOT started — GATE_POST_MERGE at ${tip:0:8} is '$pm', outside 'local ci'." >&2
           return 0 ;;
  esac
  got=$(resolve_lander_kit run-gates post-merge.sh); rc=$?
  if [ "$rc" = 1 ]; then
    echo "push-main: post-merge bar NOT started — no usable python launcher, so the run-gates kit could not be located. The landing stands." >&2
    return 0
  fi
  if [ "$rc" != 0 ]; then
    echo "push-main: post-merge bar NOT started — no run-gates kit holding post-merge.sh beside this lander. The landing stands." >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  gcd=$(cd "$(git rev-parse --git-common-dir 2>/dev/null)" 2>/dev/null && pwd) || gcd=""
  if [ -z "$gcd" ]; then
    echo "push-main: post-merge bar NOT started — the git common dir could not be resolved. The landing stands." >&2
    return 0
  fi
  log="$gcd/gate-post-merge-${tip:0:8}.log"; { : >"$log"; } 2>/dev/null   # made here, not by the job below: `--post-merge` looks for it at once
  [ -z "$owner_kit" ] || own=(--owner "$(type -P "$owner_py")" "$owner_kit")
  PROCMON_OWNERS=$outer_owners nohup "${BASH:-bash}" "$top/$dir/post-merge.sh" "$tip" --remote "$remote" ${own[@]+"${own[@]}"} </dev/null >"$log" 2>&1 &
  pid=$!
  winpid=$(cat "/proc/$pid/winpid" 2>/dev/null || true)
  # The stamp first, under the commit's own name: a later landing writes over the start record, and the log's time moves.
  got=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  { printf 'sha\t%s\nstarted\t%s\n' "$tip" "$got" >"$gcd/gate-post-merge-${tip:0:8}.started"; } 2>/dev/null
  if printf 'sha\t%s\npid\t%s\nwinpid\t%s\nlog\t%s\nstarted\t%s\nby\tpush-main\n' \
      "$tip" "$pid" "$winpid" "$log" "$got" > "$gcd/gate-post-merge.start" 2>/dev/null; then
    echo "push-main: post-merge bar started on ${tip:0:8} — pid $pid, log $log" >&2
  else
    echo "push-main: post-merge bar started on ${tip:0:8} — pid $pid, log $log; the start record could not be written." >&2
  fi
  return 0
}

# `--post-merge <sha>`: the one start, asked for by name. A run SHOWS where the start record's `sha` or the
# per-sha log is that commit's, whoever started it and whether or not it ended: the record it leaves says that.
cmd_post_merge() { # exits 0 started or already shown · 1 not started, its line printed · 2 <sha> names no commit here
  local sha gcd val
  sha=$(git rev-parse -q --verify "$PM_SHA^{commit}" 2>/dev/null) || sha=""
  [ -n "$sha" ] || { echo "push-main: --post-merge $PM_SHA names no commit in this repository." >&2; exit 2; }
  gcd=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || exit "$obs"
  val=""
  [ ! -f "$gcd/gate-post-merge.start" ] || { IFS= read -r val <"$gcd/gate-post-merge.start"; val=${val#sha$'\t'}; }   # its first line is `sha<TAB><sha>`
  if [ "$val" = "$sha" ] || [ -f "$gcd/gate-post-merge-${sha:0:8}.log" ]; then
    echo "push-main: post-merge bar already shows for ${sha:0:8}" >&2
    exit 0
  fi
  run_post_merge "$sha" undeclared
  [ -f "$gcd/gate-post-merge-${sha:0:8}.log" ] || exit 1
  exit 0
}

# ---- THE FENCE, read once per attempt and pushed atomically — TOOL-dPlacedRequest-15 -------------
# The fence read's result: the lease ref, the tip the driver read and the beat on it, or all three
# empty for no fence. Set by `read_fence_line` and read by the push and by `derive_push_failure`.
FENCE_REF=""; FENCE_TIP=""; FENCE_BEAT=""

# `check_fence_beat <tip> <beat>` holds the beat to the one shape the remote checks: a commit other
# than the tip whose first parent is the tip. A beat equal to the tip re-pushes an unchanged lease
# ref, for which git sends no command, so nothing would compare it; it is refused before any push.
# THE LANDING RELEASES NOTHING (TOOL-dWellOiledMachine-60 S4): a beat whose record's `status` differs
# from the tip's, or whose `renews` is not `no`, is refused too, so the lease lives on after the landing
# for the Deploy items after it, and a build dying between its landing and its close keeps a lease that
# expires or hands over by the lease rules.
check_fence_beat() {  # tip · beat -> 0 when the beat is parented on the tip, is not it and releases nothing; else its line and 1
  local p a b
  if [ "$1" = "$2" ]; then
    echo "push-main: the fence beat ${2:0:8} IS the lease tip, an unchanged lease ref the remote never checks, so the landing would carry no fence; nothing was pushed." >&2
    return 1
  fi
  p=$(git rev-parse --verify --quiet "$2^" 2>/dev/null) || p=""
  if [ "$p" != "$1" ]; then
    echo "push-main: the fence beat ${2:0:8} has ${p:-no parent here} as its first parent, not the lease tip ${1:0:8}, so it does not stand on the tip the fence read; nothing was pushed." >&2
    return 1
  fi
  a=$(git log -1 --format=%B "$1" 2>/dev/null | tr -d '\r' | sed -n 's/^status: //p' | head -n 1)
  b=$(git log -1 --format=%B "$2" 2>/dev/null | tr -d '\r' | sed -n 's/^status: //p' | head -n 1)
  if [ -z "$b" ] || [ "$a" != "$b" ]; then
    echo "push-main: the landing beat must release nothing (status) — the beat ${2:0:8} reads '${b:-none}' where the lease tip reads '${a:-none}'; nothing was pushed." >&2
    return 1
  fi
  b=$(git log -1 --format=%B "$2" 2>/dev/null | tr -d '\r' | sed -n 's/^renews: //p' | head -n 1)
  [ "$b" = no ] && return 0
  echo "push-main: the landing beat must release nothing (renews) — the beat ${2:0:8} reads '${b:-none}', not 'no'; nothing was pushed." >&2
  return 1
}

# `check_records_after_close` — may this landing go without a fence (DEPL-dShippedRelease-68 S1)? The loop kit's own
# program answers both halves, the lease by `late-records` (DEPL-dShippedRelease-94 S3) and the range by `records-landing`,
# and the first is taken only by its exit 0 and its whole line together. WHAT THIS DOES NOT CHECK: a lease written after the
# read. A tombstone is for good, so none follows it; a lease handed over may be taken by the next run in between, and then one
# landing of this build's records alone reaches the default branch beside that run.
RECORDS_LEASE=""   # the tail of the fence line, naming `carry-forward` where the lease is not terminal
check_records_after_close() {  # -> 0 the build lease of SLUG lets records by and HEAD would land its records alone, RECORDS_LEASE set; 1 refused, its line printed
  local loop out rc why verb
  RECORDS_LEASE=""
  if ! loop=$(resolve_lander_kit loop deploy_items.py); then why=$loop
  else
    for verb in late-records records-landing; do
      out=$("${loop%%$'\t'*}" "$top/${loop#*$'\t'}/deploy_items.py" "$verb" --slug "$SLUG" 2>&1 </dev/null); rc=$?
      out=${out//$'\r'/}; out=${out##*$'\n'}
      case "$verb $rc:$out" in
        "late-records 0:late-records — $SLUG · terminal") continue ;;
        "late-records 0:late-records — $SLUG · carry-forward · "?*) RECORDS_LEASE=" · carry-forward"; continue ;;
        late-records\ *) why="its lease does not let them by, late-records exit $rc: $out" ;;
        "records-landing 0:"*) return 0 ;;
        *) why="HEAD is not its records alone, records-landing exit $rc: $out" ;;
      esac
      break
    done
  fi
  echo "push-main: --records-after-close refused for '$SLUG', so nothing was pushed (exit 1): $why" >&2
  return 1
}

# `read_fence_line` asks the unattended driver beside this lander, `--lease fence build <slug>`, and
# parses its result in ONE place, failing closed. No `--slug`, or no driver beside this lander, is no
# fence, and so is exit 0 with one `fence — none · …` line. Exit 0 with one `fence — <lease ref> <tip>
# <beat>` line is a fence, each field checked and the beat held by `check_fence_beat`. Exit 1 with
# one `lease refused — …` line refuses. Anything else, an empty, multi-line or odd-exit read included,
# refuses as unparsed: only a missing driver means no fence. A driver beside this lander that no
# python finds refuses too, as `run_gov_first` does. Handed the tip a failed push fenced on, it asks
# `--after <tip>`, the re-fence `derive_push_failure` reads (TOOL-dPlacedRequest-29 S2).
# ITS FOUR RETURNS (TOOL-dPlacedRequest-99 S3), so a reader can tell a lease that refused from a read
# that never answered: 0 a fence, or none; 1 an explicit `lease refused — <cause>` line other than
# `offline`, the one answer that says the lease is another's; 3 `lease refused — offline`; 4 every
# non-answer, an unparsed, multi-line or empty read, an exit-2 `lease not written — …` line, the
# no-python branch and a `check_fence_beat` failure on a fence line the driver did answer. Both
# first-fence callers test `if ! read_fence_line`, so 3 and 4 refuse the landing there as 1 does.
read_fence_line() {  # [tip a failed push fenced on] -> 0 with FENCE_REF, FENCE_TIP and FENCE_BEAT set, or all empty for none; 1 refused by the lease, 3 the read did not answer (`lease refused — offline`), 4 no answer it can use; its line printed
  local got rc dir out rest fr ft fb kit=unattended anchor=unattended.sh
  FENCE_REF=""; FENCE_TIP=""; FENCE_BEAT=""
  [ -n "$SLUG" ] || return 0
  if [ -n "$RECORDS_AFTER_CLOSE" ]; then
    check_records_after_close || return 1
    echo "push-main: fence — none · terminal build$RECORDS_LEASE" >&2
    return 0
  fi
  got=$(resolve_lander_kit "$kit" "$anchor"); rc=$?
  if [ "$rc" = 1 ]; then
    if [ -f "$self_dir/$kit/$anchor" ] || [ -f "$self_dir/../$kit/$anchor" ]; then
      echo "push-main: the fence read did not run — an unattended driver is beside this lander and no usable python launcher finds it, so the landing of '$SLUG' cannot be fenced; nothing was pushed." >&2
      return 4
    fi
    rc=2
  fi
  if [ "$rc" != 0 ]; then
    echo "push-main: fence — none · no unattended driver beside this lander, so no lease is fenced" >&2
    return 0
  fi
  dir=${got#*$'\t'}
  out=$("${BASH:-bash}" "$top/$dir/$anchor" --lease fence build "$SLUG" ${1:+--after "$1"}); rc=$?
  out=${out//$'\r'/}
  case "$rc:$out" in
    *$'\n'*) ;;
    "0:fence — none · "?*)
      echo "push-main: $out" >&2
      return 0 ;;
    "0:fence — "*)
      rest=${out#"fence — "}; fr=${rest%% *}; rest=${rest#* }; ft=${rest%% *}; fb=${rest#* }
      if [ "$fr" = "refs/gov/leases/$SLUG/build" ] && [[ $ft =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]] && [[ $fb =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]]; then
        echo "push-main: $out" >&2
        check_fence_beat "$ft" "$fb" || return 4
        FENCE_REF=$fr; FENCE_TIP=$ft; FENCE_BEAT=$fb
        return 0
      fi ;;
    "1:lease refused — offline · "*)
      # AN UNANSWERED READ IS NO REFUSAL BY THE LEASE (TOOL-dPlacedRequest-43 S28): returned apart, 3,
      # so the re-fence reads it `unreachable` and never tells a holder to abort.
      echo "push-main: the fence read of '$SLUG' did not answer, so nothing was pushed — $out" >&2
      LAND_LOST=1
      return 3 ;;
    "1:lease refused — "?*)
      echo "push-main: the fence refused the landing of '$SLUG', so nothing was pushed — $out" >&2
      return 1 ;;
    "2:lease not written — "?*)
      echo "push-main: the fence read of '$SLUG' wrote no answer, so nothing was pushed — $out" >&2
      return 4 ;;
  esac
  rest=${out%%$'\n'*}
  echo "push-main: fence read unparsed — exit $rc · ${rest:-(empty)}" >&2
  return 4
}

# THE LANDING'S NOTICE (TOOL-dWellOiledMachine-60 S2, S3): the mail ref, the tip the driver read, empty
# for a ref the remote lacks, and the chain tip, or all three empty for none. Set by `read_notice_line`.
NOTICE_REF=""; NOTICE_TIP=""; NOTICE_CHAIN=""
# The refspecs the landing's push sent, for `derive_push_failure`'s `unfenced` line (S5).
PUSH_REFSPECS=""
# Set where the record door refused a coordination refspec before the push (TOOL-dWellOiledMachine-58 S2).
PUSH_DOOR_REFUSED=""

# `read_notice_line <sha>` asks the driver beside this lander for the `landed` notice of the sha it will
# push, `--mail landing <slug> <sha>`, once per fenced attempt after the fence read, so a `refenced`
# retry reads the mail tip afresh; with no fence it reads nothing, and the push is the single ref.
# One `notice — <mail ref> <tip or 0> <chain tip>` line is a notice, each field checked; one `notice —
# none · …` line is none, the push carrying the branch and the beat; anything else, the driver's exit-2
# refusal of a message included, refuses the landing, exit 1, nothing pushed.
read_notice_line() {  # sha to push -> 0 with NOTICE_REF, NOTICE_TIP and NOTICE_CHAIN set, or all empty for none; 1 refused; its line printed
  local got out rc rest nr nt nc kit=unattended anchor=unattended.sh
  NOTICE_REF=""; NOTICE_TIP=""; NOTICE_CHAIN=""
  [ -n "$FENCE_REF" ] || return 0
  if ! got=$(resolve_lander_kit "$kit" "$anchor"); then
    echo "push-main: the landing notice of '$SLUG' was not built — the driver that fenced it no longer resolves; nothing was pushed." >&2
    return 1
  fi
  out=$("${BASH:-bash}" "$top/${got#*$'\t'}/$anchor" --mail landing "$SLUG" "$1"); rc=$?
  out=${out//$'\r'/}
  case "$rc:$out" in
    *$'\n'*) ;;
    "0:notice — none · "?*)
      echo "push-main: $out" >&2
      return 0 ;;
    "0:notice — "*)
      rest=${out#"notice — "}; nr=${rest%% *}; rest=${rest#* }; nt=${rest%% *}; nc=${rest#* }
      if [[ $nr == refs/gov/mail/"$SLUG"/?*/?* ]] && [[ $nt =~ ^(0|[0-9a-f]{40}([0-9a-f]{24})?)$ ]] && [[ $nc =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]]; then
        echo "push-main: $out" >&2
        [ "$nt" != 0 ] || nt=""
        NOTICE_REF=$nr; NOTICE_TIP=$nt; NOTICE_CHAIN=$nc
        return 0
      fi ;;
    "2:notice — not built · "?*)
      echo "push-main: the landing notice of '$SLUG' was refused, so nothing was pushed — $out" >&2
      return 1 ;;
  esac
  echo "push-main: notice read unparsed, so nothing was pushed — exit $rc · ${out%%$'\n'*}" >&2
  return 1
}

# THE RECORD DOOR ON THE LANDING'S COORDINATION REFSPECS (TOOL-dWellOiledMachine-58 S2): the lease beat and
# the notice chain are pushed here, outside `write_gov_ref`, so each runs the memory-tree kit's
# `gov_record.py door <ref> <tip read> <src>` first, under GOV_DOOR_VERB `land`; a refusal, or a door that
# does not resolve, prints its line and pushes nothing. Its stderr is this lander's, so the owner's
# terminal reaches it.
check_push_door() {  # ref · tip read or empty · src -> 0 admitted; 1 refused, its line printed
  local got out
  if ! got=$(resolve_lander_kit memory-tree gov_record.py); then
    echo "push-main: door — not wired · $1 · $got, so the landing's coordination write is refused; nothing was pushed." >&2
    return 1
  fi
  out=$(GOV_DOOR_VERB=land "${got%%$'\t'*}" "$top/${got#*$'\t'}/gov_record.py" door "$1" "$2" "$3") && return 0
  out=${out//$'\r'/}
  echo "push-main: ${out##*$'\n'} — nothing was pushed." >&2
  return 1
}

# `write_effect_push <refspec>` is the landing's one push. With no fence it is the single-ref push
# both paths always made; with one, the refspec and the beat go in ONE `--atomic` push whose lease is
# the fence's tip, and once it lands the beat joins this node's change feed (TOOL-dPlacedRequest-13).
# With a notice (TOOL-dWellOiledMachine-60 S3) the chain tip rides as a third refspec under its own
# `--force-with-lease=<mail ref>:<mail tip>`, a ref the remote lacks expected absent, and once it lands
# each chain commit joins the feed oldest first, as the beat does.
# THE TICKET RIDES LAST (DEPL-dShippedRelease-12 S5): under `--slug`, a landing that holds the landing ticket
# pushes it renewed under a lease on the ticket it read, with or without a fence, so a holder replaced before
# the push lands nothing. The renewal is what makes git send the ref: an unchanged tip sends no command and
# nothing would compare it. A remote without atomic pushes refuses such a landing.
# Its output is SHOWN and never read (S2); a failure is classified by `derive_push_failure`.
write_effect_push() {  # refspec -> git's exit
  local rc c next="" until
  local -a leases=() specs=("$1")
  PUSH_REFSPECS=$1; PUSH_DOOR_REFUSED=""; TICKET_SENT=""
  if [ -n "$SLUG" ] && [ -n "$TICKET_STATE" ]; then
    printf -v until '%(%s)T' -1; until=$((until + TICKET_LIFE))
    [ "$until" -gt "$TICKET_UNTIL" ] || until=$((TICKET_UNTIL + 1))
    if ! next=$(build_ticket_commit "$until" "$TICKET_SINCE" "$TICKET_BASE"); then
      echo "push-main: landing ticket — this clone could not make its renewal, so the landing would carry no turn; nothing was pushed." >&2
      PUSH_DOOR_REFUSED=1; return 1
    fi
  fi
  if [ -z "$FENCE_REF$next" ]; then
    git push "$remote" "$1" >&2
    return
  fi
  if [ -n "$FENCE_REF" ]; then
    leases+=("--force-with-lease=$FENCE_REF:$FENCE_TIP"); specs+=("$FENCE_BEAT:$FENCE_REF")
    check_push_door "$FENCE_REF" "$FENCE_TIP" "$FENCE_BEAT" || { PUSH_DOOR_REFUSED=1; return 1; }
  fi
  if [ -n "$NOTICE_REF" ]; then
    leases+=("--force-with-lease=$NOTICE_REF:$NOTICE_TIP"); specs+=("$NOTICE_CHAIN:$NOTICE_REF")
    check_push_door "$NOTICE_REF" "$NOTICE_TIP" "$NOTICE_CHAIN" || { PUSH_DOOR_REFUSED=1; return 1; }
  fi
  if [ -n "$next" ]; then
    leases+=("--force-with-lease=$TICKET_REF:$TICKET_TIP"); specs+=("$next:$TICKET_REF")
    check_push_door "$TICKET_REF" "$TICKET_TIP" "$next" || { PUSH_DOOR_REFUSED=1; return 1; }
    TICKET_SENT=$TICKET_TIP
  fi
  PUSH_REFSPECS="${specs[*]}"
  git push --atomic "${leases[@]}" "$remote" "${specs[@]}" >&2 && rc=0 || rc=$?
  [ "$rc" = 0 ] || return "$rc"
  if [ -n "$next" ]; then
    TICKET_TIP=$next; TICKET_UNTIL=$until
    write_feed_success "$TICKET_REF" "$next"
  fi
  [ -n "$FENCE_REF" ] || return 0
  write_feed_success "$FENCE_REF" "$FENCE_BEAT"   # the cache names the landed beat (TOOL-dPlacedRequest-34 S6)
  if [ -n "$NOTICE_REF" ]; then
    for c in $(git rev-list --reverse --first-parent "$NOTICE_CHAIN" ${NOTICE_TIP:+"^$NOTICE_TIP"} 2>/dev/null); do
      write_feed_success "$NOTICE_REF" "$c"
    done
  fi
  return 0
}

# The change feed's appender and the health log's, inlined byte-identical from the lib dir's
# canonical copies (TOOL-dPlacedRequest-13, -36), as every writer of a governance ref carries them.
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

# ---- THE LANDING TICKET — TOOL-aQueuedLanding-1 --------------------------------------------------
# One ref on the landing remote, a commit over the empty tree with no parent, its message `holder:`,
# `until:`, `since:` and `base:`, written by compare-and-swap. Its author is `gov-landing`, never `gov-claim`:
# `check_feed` reads a ref of that author as an append-only chain and would report each replaced ticket.
# It grants nothing. The hook, the fence and the fast-forward rule still decide every push.
TICKET_REF="refs/gov/landing-ticket/$def"
TICKET_TIP=""; TICKET_HOLDER=""; TICKET_UNTIL=0; TICKET_SINCE=0   # the ticket as last read or written
TICKET_BASE=""    # the default branch's tip when the ticket was taken; empty in a ticket that names none
TICKET_MAIN=""    # the default branch's tip in the ticket's own last read
TICKET_UNREAD=""  # set while the last read failed, so the names above say nothing about the remote
TICKET_STATE=""   # what the last take did: `took`, `renewed`, or empty where no ticket is held
TICKET_WHY=""     # why the last read or write failed
TICKET_SENT=""    # the ticket the last push leased, or empty where it carried none
TICKET_ON=""      # the conf's RUN_CLAIMS; only `on` takes a ticket
TICKET_ME=""      # this landing as a holder: `build:<slug>`, else `attended:` and a digest of TICKET_CLONE
TICKET_CLONE=""   # `<host>:<absolute git dir>` of a landing with no slug: for this terminal, never for a push
TICKET_LIFE=${GOV_LANDING_TICKET_LIFE:-10800}; TICKET_WAIT=${GOV_LANDING_TICKET_WAIT:-$TICKET_LIFE}
TICKET_LIST=""    # the listing the last read of the ticket was made from; the places are read out of it
# THE PLACES OF THE LANDINGS THAT WAIT (TOOL-aNumberedPlace-1): one ref a waiter, a commit as the ticket's with
# `holder:` and `until:` alone. THE NUMBER IS THE ORDER, so no two machines compare clocks to say who came first.
PLACE_REF="refs/gov/landing-place/$def"
PLACE_LIFE=900; PLACE_TRIES=3                          # seconds a place lives after a write; refused writes in a row before a call stops, and polls spent on a place that does not come
PLACE_N=0; PLACE_TIP=""; PLACE_UNTIL=0                 # this landing's own place; 0 for none
PLACE_NEXT=1; PLACE_DEAD=""                            # one more than the highest number listed; `<n> <tip>` of a long-dead place
PLACE_LOST=""                                          # the numbers whose object did not come, none behind this landing's own, a blank between two
AHEAD_N=0; AHEAD_HOLDER=""; AHEAD_UNTIL=0              # the lowest live place of another holder ahead of this landing; 0 for none
# Emptied before the conf is sourced, so a value this process inherited decides nothing.
case "$MODE" in
  carry|prepared|post-merge) ;;
  *) [ ! -f .unattended.conf ] || TICKET_ON=$(RUN_CLAIMS=""; . ./.unattended.conf >/dev/null 2>&1; printf '%s' "${RUN_CLAIMS:-}") ;;
esac
if [ "$TICKET_ON" = on ]; then
  if ! [[ $TICKET_LIFE =~ ^[0-9]{1,6}$ && $TICKET_WAIT =~ ^[0-9]{1,6}$ ]] || [ "$TICKET_LIFE" -eq 0 ]; then
    echo "push-main: GOV_LANDING_TICKET_LIFE and GOV_LANDING_TICKET_WAIT are each one to six digits of seconds, and the life is above 0: '$TICKET_LIFE' and '$TICKET_WAIT'" >&2
    exit 2
  fi
  TICKET_LIFE=$((10#$TICKET_LIFE)); TICKET_WAIT=$((10#$TICKET_WAIT))
  if [ -n "$SLUG" ]; then TICKET_ME="build:$SLUG"
  else
    TICKET_CLONE="${HOSTNAME:-$(uname -n)}:$(git rev-parse --absolute-git-dir)"
    TICKET_ME=$(git hash-object --stdin <<<"$TICKET_CLONE"); TICKET_ME="attended:${TICKET_ME:0:12}"
  fi
fi

# Spells an epoch as a UTC time for the ticket's lines, into a variable, so no line costs a fork.
print_utc() { # the variable's name · epoch seconds -> that variable set, `2026-12-23T14:03:07Z`
  TZ=UTC printf -v "$1" '%(%Y-%m-%dT%H:%M:%SZ)T' "$2"
}

# Reads the landing ticket off the remote into the TICKET_ names. The object is fetched with no
# destination, so no local ref moves. A ticket dropped or replaced between the listing and the fetch is
# read again, since a waiter meets exactly that moment. A message that is no ticket reads as expired. The
# default branch's tip comes from the same listing, so a take can record what the branch held at that moment.
read_landing_ticket() { # -> 0 read, TICKET_TIP empty where the remote holds none; 1 the remote did not answer
  local was=""
  while :; do
    TICKET_TIP=""; TICKET_HOLDER=""; TICKET_UNTIL=0; TICKET_SINCE=0; TICKET_BASE=""; TICKET_MAIN=""; TICKET_UNREAD=1
    TICKET_WHY="$remote did not answer the read of $TICKET_REF"
    TICKET_LIST=$(git ls-remote "$remote" "$TICKET_REF" "refs/heads/$def" "$PLACE_REF/*" 2>/dev/null) || return 1
    # A pattern matches the tail of a longer ref name too, so the whole name is compared.
    [[ $'\n'$TICKET_LIST$'\n' =~ $'\n'([0-9a-f]+)$'\t'"refs/heads/$def"$'\r'?$'\n' ]] && TICKET_MAIN=${BASH_REMATCH[1]}
    [[ $'\n'$TICKET_LIST$'\n' =~ $'\n'([0-9a-f]+)$'\t'"$TICKET_REF"$'\r'?$'\n' ]] || { TICKET_UNREAD=""; return 0; }
    TICKET_TIP=${BASH_REMATCH[1]}
    git cat-file -e "$TICKET_TIP" 2>/dev/null && break
    git fetch -q --no-tags --no-write-fetch-head "$remote" "$TICKET_REF" >/dev/null 2>&1
    git cat-file -e "$TICKET_TIP" 2>/dev/null && break
    [ "$TICKET_TIP" != "$was" ] || return 1
    was=$TICKET_TIP
  done
  read_hold_message "$TICKET_TIP"
  TICKET_HOLDER=$HOLD_HOLDER; TICKET_UNTIL=$HOLD_UNTIL; TICKET_SINCE=$HOLD_SINCE; TICKET_BASE=$HOLD_BASE; TICKET_UNREAD=""
  return 0
}

# Reads the message of a ticket or a place. One that is neither reads as expired, its HOLD_UNTIL 0.
read_hold_message() { # commit -> 0 always, the HOLD_ names set
  local line
  HOLD_HOLDER=""; HOLD_UNTIL=0; HOLD_SINCE=0; HOLD_BASE=""
  while IFS= read -r line; do
    line=${line%$'\r'}
    case "$line" in
      "holder: "*) HOLD_HOLDER=${line#holder: }; HOLD_HOLDER=${HOLD_HOLDER//[[:cntrl:]]/} ;;
      "until: "*)  HOLD_UNTIL=${line#until: } ;;
      "since: "*)  HOLD_SINCE=${line#since: } ;;
      "base: "*)   HOLD_BASE=${line#base: } ;;
    esac
  done < <(git log -1 --format=%B "$1" 2>/dev/null)
  [[ $HOLD_SINCE =~ ^[0-9]{1,12}$ ]] || HOLD_SINCE=0
  [[ -n $HOLD_HOLDER && $HOLD_UNTIL =~ ^[0-9]{1,12}$ ]] || HOLD_UNTIL=0
  [[ $HOLD_BASE =~ ^[0-9a-f]{40,64}$ ]] || HOLD_BASE=""
  HOLD_SINCE=$((10#$HOLD_SINCE)); HOLD_UNTIL=$((10#$HOLD_UNTIL))
}

# THE LIVE RULE of a ticket and of a place: `until` is ahead of now and no further ahead than one life plus
# 300 s of clock drift between two machines, so a dead holder or a wrong clock never keeps the branch.
check_hold_live() { # until · now · life -> 0 live
  [ "$1" -gt "$2" ] && [ "$1" -le $(($2 + $3 + 300)) ]
}

write_hold_commit() { # message -> the commit on stdout, over the empty tree with no parent; nothing where git could not make it
  GIT_AUTHOR_NAME=gov-landing GIT_AUTHOR_EMAIL=gov-landing@invalid GIT_COMMITTER_NAME=gov-landing \
    GIT_COMMITTER_EMAIL=gov-landing@invalid git commit-tree "$(git mktree </dev/null)" 2>/dev/null <<<"$1"
}

# Reads the places out of the ticket's own listing, so a poll stays one listing. A place's object is fetched
# once for each write of it. This landing's own place is the lowest live one that names it, so a run started
# again finds the number an earlier run left. A place behind that one is never ahead of this landing, so it is no
# loss where its object did not come.
read_landing_places() { # now -> 0 with the PLACE_ and AHEAD_ names set; 1 where a place that may be ahead, or this landing's own, did not come, PLACE_LOST naming it
  local rows row tip n lost
  PLACE_N=0; PLACE_TIP=""; PLACE_UNTIL=0; PLACE_NEXT=1; PLACE_DEAD=""; PLACE_LOST=""; AHEAD_N=0; AHEAD_HOLDER=""; AHEAD_UNTIL=0
  mapfile -t rows <<<"$TICKET_LIST"
  for row in "${rows[@]}"; do
    tip=${row%%$'\t'*}; n=${row#*$'\t'}; n=${n%$'\r'}; n=${n#"$PLACE_REF/"}
    [[ $n =~ ^[1-9][0-9]{0,8}$ ]] || continue
    [ "$n" -lt "$PLACE_NEXT" ] || PLACE_NEXT=$((n + 1))
    git cat-file -e "$tip" 2>/dev/null \
      || git fetch -q --no-tags --no-write-fetch-head "$remote" "$PLACE_REF/$n" >/dev/null 2>&1
    git cat-file -e "$tip" 2>/dev/null || { PLACE_LOST="${PLACE_LOST:+$PLACE_LOST }$n"; continue; }
    read_hold_message "$tip"
    if check_hold_live "$HOLD_UNTIL" "$1" "$PLACE_LIFE"; then
      # The listing sorts by text, 10 before 2, so the lowest is found by comparing.
      if [ "$HOLD_HOLDER" = "$TICKET_ME" ]; then
        if [ "$PLACE_N" = 0 ] || [ "$n" -lt "$PLACE_N" ]; then PLACE_N=$n; PLACE_TIP=$tip; PLACE_UNTIL=$HOLD_UNTIL; fi
      elif [ "$AHEAD_N" = 0 ] || [ "$n" -lt "$AHEAD_N" ]; then AHEAD_N=$n; AHEAD_HOLDER=$HOLD_HOLDER; AHEAD_UNTIL=$HOLD_UNTIL; fi
    elif [ "$HOLD_UNTIL" -lt $(($1 - PLACE_LIFE)) ]; then PLACE_DEAD="$n $tip"; fi
  done
  if [ "$PLACE_N" != 0 ]; then
    [ "$AHEAD_N" -lt "$PLACE_N" ] || AHEAD_N=0
    lost=$PLACE_LOST; PLACE_LOST=""
    for n in $lost; do [ "$n" -gt "$PLACE_N" ] || PLACE_LOST="${PLACE_LOST:+$PLACE_LOST }$n"; done
  fi
  [ -z "$PLACE_LOST" ]
}

# Moves the ticket's ref or a place's from the tip last read to one commit, or deletes it: the record door, one
# push under that tip's lease, the change feed. A push that failed is judged by a second read of the ticket and
# the places and never by its output, so a write whose answer was lost still counts.
write_landing_ref() { # ref · its tip, or empty for none · commit, or empty for a deletion -> 0 the remote holds it; 1 refused, the ref as it was; 2 another write moved it
  local tip=""
  if ! TICKET_WHY=$(check_push_door "$1" "$2" "$3" 2>&1); then
    TICKET_WHY=${TICKET_WHY//$'\r'/}; TICKET_WHY=${TICKET_WHY##*$'\n'}; TICKET_WHY=${TICKET_WHY#push-main: }
    TICKET_WHY=${TICKET_WHY%" — nothing was pushed."}; TICKET_WHY=${TICKET_WHY%"; nothing was pushed."}
    return 1
  fi
  if ! git push -q "--force-with-lease=$1:$2" "$remote" "$3:$1" >/dev/null 2>&1; then
    read_landing_ticket || return 1
    [[ $'\n'$TICKET_LIST$'\n' =~ $'\n'([0-9a-f]+)$'\t'"$1"$'\r'?$'\n' ]] && tip=${BASH_REMATCH[1]}
    if [ "$tip" != "$3" ]; then
      TICKET_WHY="another landing wrote it first"
      [ "$tip" = "$2" ] || return 2
      TICKET_WHY="$remote, or this clone's pre-push hook, refused the write of $1"
      return 1
    fi
  fi
  write_feed_success "$1" "$3"
  return 0
}

write_landing_ticket() { # commit, or empty for a deletion -> write_landing_ref's answers, over the ticket
  write_landing_ref "$TICKET_REF" "$TICKET_TIP" "$1" || return $?
  TICKET_TIP=$1
}

write_landing_place() { # number · its tip, or empty for a new place -> write_landing_ref's answers; the own place set on 0
  local c until
  [ "$1" -le 999999999 ] || { TICKET_WHY="no number of nine digits is left under $PLACE_REF"; return 1; }
  printf -v until '%(%s)T' -1; until=$((until + PLACE_LIFE))
  c=$(write_hold_commit "holder: $TICKET_ME"$'\n'"until: $until") || c=""
  # An empty commit name would be a deletion, so it never reaches the write.
  [ -n "$c" ] || { TICKET_WHY="this clone could not make the place's commit"; return 1; }
  write_landing_ref "$PLACE_REF/$1" "$2" "$c" || return $?
  PLACE_N=$1; PLACE_TIP=$c; PLACE_UNTIL=$until
}

# Drops the ticket this process holds, from the EXIT trap. The holder is compared here as well as the
# tip leased: the tip last read may be the ticket of the holder this landing was waiting for. A LAST READ
# THAT FAILED NAMES NO HOLDER, so the ticket is read once more: `--prepare` may have left one there.
remove_landing_ticket() { # -> 0 dropped, or, in silence, none of this landing's to drop; 1 not dropped, its line printed
  [ -z "$TICKET_UNREAD" ] || read_landing_ticket \
    || { echo "push-main: landing ticket — not dropped: $TICKET_WHY" >&2; return 1; }
  [ -n "$TICKET_TIP" ] && [ "$TICKET_HOLDER" = "$TICKET_ME" ] || return 0
  if write_landing_ticket ""; then
    echo "push-main: landing ticket — dropped by $TICKET_ME" >&2
    return 0
  fi
  echo "push-main: landing ticket — not dropped: $TICKET_WHY" >&2
  return 1
}

# Makes one ticket of this landing's, the take's and the landing push's renewal alike. An empty name would be
# read as a deletion, so a clone that cannot make the commit answers 1.
build_ticket_commit() { # until · since · base or empty -> the commit on stdout; 1 where git cannot make it
  local c
  printf -v c 'holder: %s\nuntil: %s\nsince: %s' "$TICKET_ME" "$1" "$2"
  [ -z "$3" ] || c=$c$'\n'"base: $3"
  c=$(write_hold_commit "$c") && [ -n "$c" ] && printf '%s\n' "$c"
}

# Whether the ticket the failed push leased is still the one on the remote (DEPL-dShippedRelease-12 S5). Asked
# once, by `derive_push_failure`, whose subshell keeps this read to itself. A read that fails says so and
# answers no, since a turn nobody saw move is no race.
check_ticket_moved() { # -> 0 another write moved it, its holder named; 1 it stands, none was sent, or it was not read
  local was=$TICKET_SENT utc
  [ -n "$was" ] || return 1
  read_landing_ticket || { echo "push-main: landing ticket — not read after the push failed: $TICKET_WHY" >&2; return 1; }
  [ "$TICKET_TIP" != "$was" ] || return 1
  print_utc utc "$TICKET_UNTIL"
  echo "push-main: landing ticket — this landing's turn was taken over while it pushed: ${TICKET_HOLDER:-nobody} holds $TICKET_REF now${TICKET_HOLDER:+, until $utc}, so the atomic push landed nothing." >&2
  return 0
}

# Takes, renews or waits for the ticket. What blocks it is another holder's live ticket, or, where the ticket is
# free, the live place of a landing that waits ahead of this one. THE WAIT ENDS ON A SIGNAL: this lander's trap
# resumes, so the default stands from the first line that says it waits until just before a write of the ticket,
# and the place stays until its expiry. ONE FAILED POLL DOES NOT END IT: the blocker last seen counts until its
# own expiry, and past that a failed read takes the exit a failed first read does. A write that lost has just read
# the ticket, so that read is judged here as a poll's is: its holder is recorded, and its failure reaches the sleep.
# A PLACE THAT CANNOT BE FETCHED LEAVES THE TURN OPEN, unless this landing has a live place before it: it may be
# a landing ahead or this landing's own, so for PLACE_TRIES sleeping polls no free ticket is taken and no place is
# created, and after them it counts for nobody.
run_ticket_take() { # -> 0 go on, TICKET_STATE set; 6 another landing holds the ticket, or waits ahead for it, past the wait, its line printed
  local now end left live block open c state since base hint text utc nap=2
  local rc=""                  # the last write's answer; set where that write has already read the ticket again
  local who="" until=0 spot=0  # the blocker a read last found, its expiry, and its place; 0 for the ticket's holder
  local said="" told=0         # the blocker and the own place as last printed
  local miss=""                # the listing that last had a place whose object did not come
  local lost="" polls=0        # the places that did not come, and the sleeping polls spent on them
  local refused=0 keepdead=""  # refused writes of the own place in a row; set once a dead place's removal was refused
  TICKET_STATE=""; PLACE_N=0
  [ "$TICKET_ON" = on ] || return 0
  printf -v now '%(%s)T' -1; end=$((now + TICKET_WAIT))
  while :; do
    [ -n "$rc" ] || read_landing_ticket || :   # a failed read is judged below, by TICKET_UNREAD
    rc=""; printf -v now '%(%s)T' -1; live=""; block=1; open=""
    if [ -n "$TICKET_UNREAD" ]; then
      if [ "$until" -le "$now" ]; then
        [ -n "$lost" ] && [ "$polls" -lt "$PLACE_TRIES" ] || break
        block=""; open=1
      fi
    else
      ! check_hold_live "$TICKET_UNTIL" "$now" "$TICKET_LIFE" || live=1
      if [ -n "$live" ] && [ "$TICKET_HOLDER" = "$TICKET_ME" ]; then block=""
      else
        read_landing_places "$now" || open=1
        # Recorded before any second read, which may fail.
        if [ -n "$live" ]; then who=$TICKET_HOLDER; until=$TICKET_UNTIL; spot=0
        elif [ "$AHEAD_N" != 0 ]; then who=$AHEAD_HOLDER; until=$AHEAD_UNTIL; spot=$AHEAD_N
        else
          block=""
          # This read saw the last blocker gone, unless its place is one that did not come.
          [ -z "$open" ] || [[ " $PLACE_LOST " == *" $spot "* ]] || until=0
        fi
        [ "$PLACE_LOST" = "$lost" ] || { lost=$PLACE_LOST; polls=0; }
        if [ -n "$open" ]; then
          # A place that moved between the listing and its fetch is read again at once, and the same listing twice waits.
          [ "$TICKET_LIST" = "$miss" ] || { miss=$TICKET_LIST; continue; }
          if [ "$polls" -ge "$PLACE_TRIES" ]; then
            open=""
            [ "$polls" -gt "$PLACE_TRIES" ] || echo "push-main: landing ticket — place ${lost// / and } could not be read; going on without it" >&2
            polls=$((PLACE_TRIES + 1))
          fi
        fi
      fi
    fi
    if [ -n "$block$open" ]; then
      left=$((end - now)); print_utc utc "$until"; text="$who holds it until $utc"
      [ "$spot" = 0 ] || text="it is free, and $who waits ahead at place $spot, live until $utc"
      [ -n "$block" ] || text="it is free, but place ${lost// / and } could not be read"
      if [ "$left" -le 0 ]; then
        # The holder is remote text, so it enters a command line only as a slug.
        hint="An attended landing's ticket has no release verb; it expires"
        # An expiry clears no place that cannot be read. PLACE_TRIES polls pass it, and they sleep 14 s in all.
        if [ -z "$block" ]; then hint="The object of place ${lost// / and } did not come from $remote; a wait of 30 s or more goes on without it"; text="$text,"
        elif [ "$spot" != 0 ]; then hint="A place has no release verb; it expires"; text="$text,"
        elif [[ $who =~ ^build:[A-Za-z][A-Za-z0-9-]*$ ]]; then hint="If that landing was abandoned, drop its ticket first: push-main.sh --release --slug ${who#build:}"; fi
        [ -z "$TICKET_UNREAD" ] || hint="$hint. The last read failed: $TICKET_WHY"
        # The own place is renewed for the run that comes back, and the line gives the expiry it really has.
        if [ "$PLACE_N" != 0 ] && [ -z "$TICKET_UNREAD" ] && [ "$refused" -lt "$PLACE_TRIES" ]; then
          write_landing_place "$PLACE_N" "$PLACE_TIP" || [ -n "$TICKET_UNREAD" ] || read_landing_places "$now" || :
        fi
        if [ "$PLACE_N" != 0 ] && [ "$PLACE_UNTIL" -gt "$now" ]; then
          print_utc utc "$PLACE_UNTIL"; hint="Run by $utc, it keeps place $PLACE_N. $hint"
        fi
        echo "push-main: landing ticket — $text and the wait of ${TICKET_WAIT}s is over, so nothing was pushed (exit 6). Run the same command again: push-main.sh${MODE:+ --$MODE}${SLUG:+ --slug $SLUG}. $hint." >&2
        return 6
      fi
      trap - INT TERM
      if [ "$said" != "$text" ]; then
        said=$text
        echo "push-main: landing ticket — $text; waiting up to ${left}s more for it" >&2
      fi
      if [ "$PLACE_N" != 0 ] && [ "$PLACE_N" != "$told" ]; then
        told=$PLACE_N
        echo "push-main: landing ticket — this landing waits at place $PLACE_N" >&2
      fi
      # At most one write a turn: a place of its own, that place renewed, or a long-dead one removed.
      if [ -z "$TICKET_UNREAD" ] && [ "$refused" -lt "$PLACE_TRIES" ]; then
        if [ "$PLACE_N" = 0 ]; then [ -n "$open" ] || { write_landing_place "$PLACE_NEXT" "" && rc=0 || rc=$?; }
        elif [ $((PLACE_UNTIL - now)) -lt $((PLACE_LIFE / 2)) ]; then write_landing_place "$PLACE_N" "$PLACE_TIP" && rc=0 || rc=$?
        elif [ -n "$PLACE_DEAD" ] && [ -z "$keepdead" ]; then
          write_landing_ref "$PLACE_REF/${PLACE_DEAD% *}" "${PLACE_DEAD#* }" "" && rc=0 || rc=$?
          # A remote that refuses deletions still lets this landing renew its own place.
          if [ "$rc" = 1 ] && [ -z "$TICKET_UNREAD" ]; then keepdead=1; rc=""; fi
        fi
        case "$rc" in
          0) refused=0 ;;
          1) [ -z "$TICKET_UNREAD" ] || continue
             refused=$((refused + 1))
             [ "$refused" -lt "$PLACE_TRIES" ] || echo "push-main: landing ticket — no place kept: $TICKET_WHY; waiting on without one" >&2 ;;
          2) continue ;;
        esac
        rc=""
      fi
      [ -z "$open" ] || polls=$((polls + 1))
      [ "$nap" -le "$left" ] || nap=$left
      sleep "$nap" </dev/null >/dev/null 2>&1   # its own streams, so a killed wait leaves no reader waiting
      nap=$((nap < 15 ? nap * 2 : 30))
      continue
    fi
    trap 'rm -f "$marker"' INT TERM
    # A renewal keeps the base as it keeps `since`, a missing one too: this read's tip is no older hold's.
    state=took; since=$now; base=$TICKET_MAIN
    if [ -n "$live" ]; then state=renewed; base=$TICKET_BASE; [ "$TICKET_SINCE" = 0 ] || since=$TICKET_SINCE; fi
    # An empty commit name would be a deletion, so it never reaches the write.
    c=$(build_ticket_commit $((now + TICKET_LIFE)) "$since" "$base") && [ -n "$c" ] \
      || { TICKET_WHY="this clone could not make the ticket's commit"; break; }
    write_landing_ticket "$c" && rc=0 || rc=$?
    case "$rc" in
      0) print_utc utc $((now + TICKET_LIFE))
         echo "push-main: landing ticket — ${state/took/taken} by $TICKET_ME, until $utc${TICKET_CLONE:+; this clone is $TICKET_CLONE}" >&2 ;;
      2) continue ;;
      1) [ -z "$TICKET_UNREAD" ] || continue ;;
    esac
    break
  done
  trap 'rm -f "$marker"' INT TERM
  [ "$rc" = 0 ] || echo "push-main: landing ticket — not taken: $TICKET_WHY; landing without one" >&2
  # With the ticket or without, this landing waits no more. A plain renewal read no place, so it removes none.
  [ "$PLACE_N" = 0 ] || write_landing_ref "$PLACE_REF/$PLACE_N" "$PLACE_TIP" "" \
    || echo "push-main: landing ticket — place $PLACE_N not removed: $TICKET_WHY; it expires" >&2
  [ "$rc" = 0 ] || return 0
  # Set last, since a removal that failed has read the ticket again.
  TICKET_TIP=$c; TICKET_UNREAD=""; TICKET_HOLDER=$TICKET_ME; TICKET_UNTIL=$((now + TICKET_LIFE)); TICKET_SINCE=$since; TICKET_BASE=$base; TICKET_STATE=$state
  return 0
}

# Names the commits that moved the default branch while this landing held a live ticket: a push that
# ignored it, by `--no-verify` or by a lander from before the ticket.
print_ticket_breach() { # the tip this landing stood on, or empty for none known · the tip now -> up to twenty commits on stderr; 0 always
  local now log utc
  printf -v now '%(%s)T' -1
  [ -n "$TICKET_STATE" ] && [ "$TICKET_UNTIL" -gt "$now" ] && [ -n "$1" ] || return 0
  log=$(git log --first-parent --max-count=20 --format='  %h %s' "$1..$2" 2>/dev/null) || log=""
  [ -n "$log" ] || return 0
  print_utc utc "$TICKET_SINCE"
  echo "push-main: landing ticket — $remote/$def moved while $TICKET_ME held the ticket, since $utc. What moved it did not wait for the ticket:" >&2
  printf '%s\n' "$log" >&2
}

# ---- THE LANDING QUEUE AND THE OUTCOME RECORD — DEPL-dShippedRelease-12 ---------------------------
# Asks the loop kit whether the landing queue admits this build, once per landing. Only its exit 0 goes on
# (DEPL-dShippedRelease-72). On its exit 3 the ticket an earlier `--prepare` took is read and set to drop, since the
# queue's head would otherwise wait on a build the queue holds back; every other stop leaves that ticket as any
# failure of `--land` does. The three states with no queue to ask are no turn, said in one line, and the landing
# goes on. WHAT THIS DOES NOT CHECK: that a queue which did not answer would have held this build back.
QUEUE_ASKED=""
QUEUE_ADMITTED=""  # set once the queue admitted this landing
QUEUE_RECORDS=""   # set where it is a landing of the build's records alone, which took no place in the queue
QUEUE_RC=""        # `resolve_queue_program`'s answer, empty before it is asked
QUEUE_PY=""        # the python that runs the queue's program, and that program
QUEUE_PROGRAM=""
QUEUE_WHY=""
# The queue's program, resolved once for the admission and the exit below; no queue at all is said here, once.
resolve_queue_program() { # -> 0 with QUEUE_PY and QUEUE_PROGRAM set · 1 no python to ask with, QUEUE_WHY says so · 2 no queue here, its line printed
  local got
  [ -z "$QUEUE_RC" ] || return "$QUEUE_RC"
  QUEUE_RC=2
  if [ "$TICKET_ON" != on ]; then QUEUE_WHY="RUN_CLAIMS reads '$TICKET_ON' in .unattended.conf, not 'on'"
  elif [ -z "$SLUG" ]; then QUEUE_WHY="this landing names no build with --slug"
  else
    got=$(resolve_lander_kit loop deploy_items.py); QUEUE_RC=$?
    if [ "$QUEUE_RC" = 0 ]; then QUEUE_PY=${got%%$'\t'*}; QUEUE_PROGRAM="$top/${got#*$'\t'}/deploy_items.py"
    else QUEUE_WHY=$got; fi
  fi
  [ "$QUEUE_RC" != 2 ] || echo "push-main: no landing turn — $QUEUE_WHY" >&2
  return "$QUEUE_RC"
}
check_queue_admission() { # -> 0 go on; else the lander's exit, its lines printed: 5 held · $obs no answer, LAND_LOST set · 1 refused
  local out rc
  [ -z "$QUEUE_ASKED" ] || return 0
  QUEUE_ASKED=1
  # Records alone wait for no order, so their own test is asked here, before the turn (DEPL-dShippedRelease-68 S1).
  if [ -n "$RECORDS_AFTER_CLOSE" ]; then check_records_after_close; return; fi
  resolve_queue_program; rc=$?
  [ "$rc" != 2 ] || return 0
  if [ "$rc" != 0 ]; then
    LAND_UNASKED=1
    echo "push-main: the landing queue could not be asked about '$SLUG', $QUEUE_WHY, so nothing was pushed (exit 1)." >&2
    return 1
  fi
  out=$("$QUEUE_PY" "$QUEUE_PROGRAM" admit --slug "$SLUG" 2>&1 </dev/null); rc=$?
  out=${out//$'\r'/}
  printf '%s\n' "$out" >&2
  case "$rc" in
    0) QUEUE_ADMITTED=1; [ "${out##*$'\n'}" != "admit — $SLUG · records-only · no queue order" ] || QUEUE_RECORDS=1
       return 0 ;;
    3) read_landing_ticket || :   # an unread ticket is read once more by the drop itself
       TICKET_DROP=1
       echo "push-main: the landing queue holds '$SLUG' back, so nothing was pushed (exit 5). Run the same command again once it is this build's turn." >&2
       return 5 ;;
    4) LAND_LOST=1
       echo "push-main: $remote did not answer the landing queue's read for '$SLUG', admit exit 4, so nothing was pushed (exit $obs). Run the same command again once it answers." >&2
       return "$obs" ;;
    *) LAND_UNASKED=1
       echo "push-main: the landing queue did not admit '$SLUG', admit exit $rc, so nothing was pushed (exit 1). Only its exit 0 lands: repair what it names above, then run the same command again." >&2
       return 1 ;;
  esac
}

# Takes the landed build out of the landing queue, from the EXIT trap once the outcome is recorded, so a landing typed
# by hand leaves it as `deploy_items.py land` does (DEPL-dShippedRelease-93 S2). Every earlier entry of the build goes,
# whatever its tree. A landing found already on the remote takes out the entries whose own commit it holds, a row for each tree of
# them, since the lander that made it may have died before this line. An entry whose commit it does not hold is another run's of the
# build and stands. A landing the queue admitted and a later step refused takes each of its trees out as well, unless the
# loop kit's `land` runs this lander, which names GOV_ADMIT_MARK and writes that row itself (DEPL-dShippedRelease-106 S56). What
# was landed or refused stands whatever happens here, so a failure is one line and never the exit. WHAT THIS DOES NOT DO:
# write a row for a landing that admission stopped, whose build keeps its place, for one that names no build, or for one of a
# build's records alone, landed or refused: it took no place, and an entry of the build is its next run's (DEPL-dShippedRelease-125 S34).
write_queue_leave() { # -> 0 always; the row's line, or why it was not written
  local out rc stands="The landing stands" why=landed
  local -a what=()
  [ -z "$QUEUE_RECORDS$RECORDS_AFTER_CLOSE" ] || return 0
  case "$LAND_CLASS" in
    landed-gated|landed-ungated) what=(--tree "$(git rev-parse -q --verify "$LAND_SHA^{tree}" 2>/dev/null)") ;;
    nothing-pushed) why=contained what=(--sha "$LAND_SHA") ;;
    refused) [ -n "$QUEUE_ADMITTED" ] && [ -z "${GOV_ADMIT_MARK:-}" ] || return 0
             why=refused stands="Nothing was pushed" ;;
    *) return 0 ;;
  esac
  resolve_queue_program; rc=$?
  [ "$rc" != 2 ] || return 0
  out=$QUEUE_WHY
  if [ "$rc" = 0 ]; then
    out=$("$QUEUE_PY" "$QUEUE_PROGRAM" queue-exit --slug "$SLUG" ${what[@]+"${what[@]}"} --why "$why" 2>&1 </dev/null); rc=$?
    out=${out//$'\r'/}; out=${out##*$'\n'}
    [ "$rc" != 0 ] || { echo "push-main: $out" >&2; return 0; }
  fi
  echo "push-main: queue exit not written · ${out:-queue-exit exit $rc}. $stands, and any entry of '$SLUG' keeps its place in the landing queue until deploy_items.py queue-exit --slug $SLUG${what[*]:+ ${what[*]}} --why $why is run." >&2
  return 0
}

# Whether a tip holds a commit: it is that commit, or a descendant of it this clone knows.
check_tip_holds() { # tip or empty · sha -> 0 it does
  [ -n "$1" ] || return 1
  [ "$1" = "$2" ] || git merge-base --is-ancestor "$2" "$1" 2>/dev/null
}

# Writes the outcome record of this landing, from the EXIT trap, with that exit. The class is read in this
# order: what the remote held before, what it holds now, then the exit. What it holds now says that THIS landing landed only where the tip
# read before it lacked the commit, or a push was tried: with neither, the commit is whatever this branch stood on, and another build
# may have landed it, so a landing that the queue or the ticket held back is `held`. `landed-gated` needs the allow record of
# this sha AND a real bar's record; a stub, or no record, is `landed-ungated`. A re-run that pushed nothing keeps
# the prior tip the sha's first record names, since the tip it read itself is the landed commit. A record that says a
# sha landed is never replaced: a later run adds the class it found as `again` (DEPL-dShippedRelease-78 S52).
write_landing_outcome() { # the exit -> 0 always; one line where it could not be written
  local rc=$1 sha=$LAND_SHA prior=$LAND_PRIOR after=unread allow=none run=none bar=none cls=refused s="" b="" g="" had="" d t
  [ -n "$sha" ] || sha=$(git rev-parse -q --verify "$LAND_ACT^{commit}" 2>/dev/null) || return 0
  [ "$rc" != 2 ] || [ -n "$LAND_LOST" ] || return 0   # an argument refusal, keyed by no sha
  if [ -n "$LAND_TRIED" ]; then
    # Split and not read by a tab: `read` drops an empty first field, and a path would then stand as the bar's class.
    [ ! -f "$allowfile" ] || { IFS= read -r s < "$allowfile"; s+=$'\t\t'; g=${s#*$'\t'}; g=${g%%$'\t'*}; s=${s%%$'\t'*}; }
    [ "$s" != "$sha" ] || { allow=$sha; run=${g:-none}; }
    [ ! -f "$barfile" ] || { IFS= read -r b < "$barfile"; b=${b%%$'\t'*}; }
    bar=${b:-none}
  fi
  if [ "$rc" != 3 ] && [ -z "$LAND_LOST" ] && s=$(git ls-remote "$remote" "refs/heads/$def" 2>/dev/null); then
    s=${s%%[[:space:]]*}; after=${s:-unread}
  fi
  d=$(cd "$(git rev-parse --git-common-dir 2>/dev/null)" 2>/dev/null && pwd)/gov/landing-outcome
  if check_tip_holds "$prior" "$sha"; then
    cls=nothing-pushed
    [ ! -f "$d/$sha" ] || had=$(sed -n 's/^landing_prior_tip: //p' "$d/$sha")
    [ -z "$had" ] || [ "$had" = "$sha" ] || prior=$had
  elif [ "$LAND_TRIED" = 0 ] || { [ -n "$LAND_TRIED$prior" ] && [ "$after" != unread ] && check_tip_holds "$after" "$sha"; }; then
    cls=landed-ungated
    [ "$allow" = none ] || case "$bar" in default|tracked) cls=landed-gated ;; esac
  elif [ "$rc" = 5 ] || [ "$rc" = 6 ]; then cls=held
  elif [ "$rc" = 3 ] || [ -n "$LAND_LOST" ]; then cls=unreachable
  elif [ -n "$LAND_UNASKED" ]; then cls=admission-error
  fi
  s=$(sed -n '/^again: /d; p' "$d/$sha" 2>/dev/null)
  case "$s" in
    'class: landed-gated'*|'class: landed-ungated'*) s+=$'\n'"again: $cls" ;;
    *) printf -v s 'class: %s\nlanding_prior_tip: %s\nallow: %s\nrun: %s\nbar: %s\nremote-before: %s\nremote-after: %s' \
         "$cls" "${prior:--}" "$allow" "$run" "$bar" "${LAND_PRIOR:-unread}" "$after" ;;
  esac
  if ! { mkdir -p "$d" && derive_temp_path t "$d/$sha" && printf '%s\n' "$s" > "$t" && mv -f "$t" "$d/$sha"; } 2>/dev/null; then
    echo "push-main: the outcome of ${sha:0:8}, $cls, could not be recorded at $d/$sha" >&2
  fi
  LAND_CLASS=$cls LAND_SHA=$sha   # what `write_queue_leave` reads next
  return 0
}

# `--release`: drops the named build's ticket, live or not, and takes none.
cmd_release() { # exits 0 dropped · 1 none of this build's to drop, what was found named · 3 the remote did not answer
  local since until
  if [ "$TICKET_ON" != on ]; then
    echo "push-main: landing ticket — none is taken here: RUN_CLAIMS reads '$TICKET_ON' in .unattended.conf, not 'on'. Nothing was written." >&2
    exit 1
  fi
  read_landing_ticket || { echo "push-main: landing ticket — not released: $TICKET_WHY" >&2; exit 3; }
  if [ -z "$TICKET_TIP" ]; then
    echo "push-main: landing ticket — $remote holds no $TICKET_REF, so there is nothing to release" >&2
    exit 1
  fi
  if [ "$TICKET_HOLDER" != "$TICKET_ME" ]; then
    echo "push-main: landing ticket — held by '$TICKET_HOLDER', not by $TICKET_ME, so it was left as it is" >&2
    exit 1
  fi
  print_utc since "$TICKET_SINCE"; print_utc until "$TICKET_UNTIL"
  write_landing_ticket "" || { echo "push-main: landing ticket — not released: $TICKET_WHY" >&2; exit 1; }
  echo "push-main: landing ticket — released: $TICKET_ME, held since $since, until $until"
  exit 0
}

# ---- THE IN-PLACE LANDING (TOOL-dDerivedDocket-2) -----------------------------------------------
# Nothing below reads or writes the LOCAL default branch, with one exception that is the point of
# the carry set: `--land` READS it, to refuse publishing what rode in through it.

# R, the tip the remote ADVERTISES. Advertised and not fetched, because the fetched ref is a local
# copy of an earlier answer and this landing has to sit on what the remote holds now.
resolve_tip() {  # -> R on stdout
  local out rc
  out=$(git ls-remote "$remote" "refs/heads/$def" 2>/dev/null); rc=$?
  out=$(printf '%s\n' "$out" | awk 'NR==1{print $1}')
  if [ "$rc" -ne 0 ] || [ -z "$out" ]; then
    echo "push-main: could not observe $remote/$def — 'git ls-remote $remote refs/heads/$def' answered nothing, so the tip this landing must sit on is unknown." >&2
    return 1
  fi
  printf '%s\n' "$out"
}

# THE LANDING BRANCH, ASKED AGAIN AFTER THE FETCH (TOOL-aNamedLanding-1). `$def` was chosen from this clone's copy of
# the branch <remote>/HEAD names, and the fetch may have moved the file there that names another. The hook asks after
# the fetch, so a push of the old branch would be no landing to it, and would land with no bar. That branch is fetched
# here where it is not `$def`; where the file names `$def` a fetch of it that fails refuses, since a changed or
# removed declaration would go unseen. NOT SEEN: a declaration made after this. Where `$def` is that branch the push is
# then no fast-forward and is rejected; where it is not, this landing still goes to the branch declared until then.
check_landing_branch() { # -> 0 this landing is still for $def; 1 it is not, or nothing can tell, said on stderr
  case "$RR_HEAD" in
    ""|"refs/remotes/$remote/$def") ;;
    *) if ! git fetch -q --no-tags --no-write-fetch-head "$remote" "+refs/heads/${RR_HEAD#"refs/remotes/$remote/"}:$RR_HEAD" 2>/dev/null && [ -n "$RR_LANDING" ]; then
         echo "push-main: 'git fetch $remote ${RR_HEAD#"refs/remotes/$remote/"}' failed, so whether $def is still the branch builds land on is unknown. Nothing was pushed; any merge an earlier attempt of this run made is still on the checked-out branch." >&2
         return 1
       fi ;;
  esac
  if ! GOV_REMOTE=$remote resolve_remote_sh; then
    echo "push-main: the branch builds land on cannot be told after the fetch — $RR_WHY Nothing was pushed; any merge an earlier attempt of this run made is still on the checked-out branch. Run again once that is done." >&2
    return 1
  fi
  [ "$RR_BRANCH" != "$def" ] || return 0
  echo "push-main: the landing branch changed — $remote now names '$RR_BRANCH', and this landing was for '$def'. Nothing was pushed; any merge an earlier attempt of this run made is still on the checked-out branch. Run again." >&2
  return 1
}

# R's OBJECT, which a merge onto it and a walk that excludes it both need present. The fetched ref
# is cross-checked against the advertisement: a disagreement is a race between two reads of one
# remote, and acting on either answer would be acting on a tip that is no longer there.
read_tip_object() {  # R
  local f
  if ! git fetch "$remote" "$def" 2>/dev/null; then
    echo "push-main: 'git fetch $remote $def' failed, so the advertised tip ${1:0:8} is not here to land onto." >&2
    return 1
  fi
  check_landing_branch || return 1
  f=$(git rev-parse --verify --quiet "refs/remotes/$remote/$def" 2>/dev/null || true)
  if [ -n "$f" ] && [ "$f" != "$1" ]; then
    echo "push-main: $remote/$def moved between two reads — advertised ${1:0:8}, fetched ${f:0:8}. Nothing was changed; re-run." >&2
    return 1
  fi
  if ! git cat-file -e "$1^{commit}" 2>/dev/null; then
    echo "push-main: $remote advertises ${1:0:8} for $def but fetching $def did not bring that commit here." >&2
    return 1
  fi
  return 0
}

# THE PREPARED MERGE, re-derived from the graph and never read from a file. Three facts, and the
# refusal names the one that failed:
#   1. a merge T sits on HEAD's first-parent line, every commit before it carrying one parent;
#   2. T's FIRST parent is the tip the remote advertises NOW;
#   3. T has a second parent and HEAD contains T.
# `rev-list --first-parent --min-parents=2 --max-count=1` is fact 1 whole: it walks the first-parent
# line and yields the NEAREST merge, so a second merge stacked on T is what comes back and fails
# fact 2 — which is the refusal AC10 asks for. A plain `git merge <remote>/<def>` on the branch
# produces a merge whose first parent is the old branch tip, and fails fact 2 the same way.
check_prepared_merge() {  # R -> T on stdout
  local t p1 p2
  t=$(git rev-list --first-parent --min-parents=2 --max-count=1 HEAD 2>/dev/null || true)
  if [ -z "$t" ]; then
    echo "push-main: HEAD carries no prepared merge — no merge commit sits on its first-parent line. Run 'push-main.sh --prepare --slug $SLUG' first." >&2
    return 1
  fi
  p1=$(git rev-parse --verify --quiet "$t^1" 2>/dev/null || true)
  p2=$(git rev-parse --verify --quiet "$t^2" 2>/dev/null || true)
  if [ "$p1" != "$1" ]; then
    echo "push-main: the merge ${t:0:8} on HEAD's first-parent line has ${p1:0:8} as its first parent, not the advertised tip ${1:0:8}." >&2
    echo "  A plain 'git merge $remote/$def', a second merge stacked on the prepared one, or a tip that moved since it was prepared all read this way." >&2
    echo "  Run 'push-main.sh --prepare --slug $SLUG', which merges this branch ONTO the advertised tip." >&2
    return 1
  fi
  if [ -z "$p2" ]; then
    echo "push-main: ${t:0:8} has no second parent, so it carries no branch to land." >&2
    return 1
  fi
  if ! git merge-base --is-ancestor "$t" HEAD 2>/dev/null; then
    echo "push-main: ${t:0:8} is not contained in HEAD, so the prepared merge is not what this push would publish." >&2
    return 1
  fi
  printf '%s\n' "$t"
}

# THE CARRY SET: the commits this push would publish that rode in through the LOCAL default branch.
#
#   C = rev-list HEAD --not R   ∩   rev-list refs/heads/<def> --not R
#
# The intersection is what makes it the right set. `T minus local <def>` EXCLUDES exactly the
# commits that came in through a merge of the local default branch, so it can never name one — and
# naming one is the whole job. A clone with no local default branch carries nothing in through it,
# so the set is empty rather than unknown.
derive_carry_set() {  # R · output-file
  local a b
  a=$(mktemp) || return 1
  b=$(mktemp) || return 1
  git rev-list HEAD --not "$1" 2>/dev/null | sort > "$a"
  if git rev-parse --verify --quiet "refs/heads/$def" >/dev/null 2>&1; then
    git rev-list "refs/heads/$def" --not "$1" 2>/dev/null | sort > "$b"
  else
    : > "$b"
  fi
  comm -12 "$a" "$b" > "$2"
  rm -f "$a" "$b"
  return 0
}

# Does a merge given to this build hold only that build's work: the content rule that the comment of
# `resolve_commit_build` states. It answers 0 for a commit that is no merge, and any failed read refuses.
check_merge_content() {  # sha · memory-root · advertised tip -> 1 when a merge carries what is not this build's
  local parents out paths gen one lf=$'\n'
  parents=$(git rev-parse "$1^@" 2>/dev/null) || return 1
  set -- "$1" "$2" "$3" $parents   # $4 the first parent, $5 the second
  [ "$#" -gt 4 ] || return 0
  [ "$#" = 5 ] || return 1
  out=$(git rev-list --no-merges "$5" --not "$4" "$3" 2>/dev/null) || return 1
  for one in $out; do [ "$(resolve_commit_build "$one" "$2" "$3")" = "$SLUG" ] || return 1; done
  out=$(git --attr-source="$3" -c core.quotePath=false merge-tree --write-tree --name-only --no-messages "$4" "$5" 2>/dev/null)
  [ "$?" -le 1 ] || return 1
  paths=$(git -c core.quotePath=false diff --no-renames --ignore-submodules=none --name-only "${out%%$lf*}" "$1" -- 2>/dev/null) || return 1
  [ -n "$paths" ] || return 0
  gen=$(printf '%s\n' "$paths" | git -c core.quotePath=false check-attr --source="$3" --stdin merge 2>/dev/null | sed -n 's/: merge: ours$//p')
  # Split on newlines alone, with no globbing. Every caller reads this function in a `$( )`, so `set -f` does not leak.
  set -f; local IFS=$lf
  for one in $paths; do
    case "$one" in "$2/builds/$SLUG/"* | "$2/map/generated/"*) continue ;; esac
    case "$lf$gen$lf" in *"$lf$one$lf"*) continue ;; esac
    case "$one" in '"'* | "$2/builds/"*/*) return 1 ;; esac
    case "$lf${out#*$lf}$lf" in *"$lf$one$lf"*) ;; *) return 1 ;; esac
  done
}

# WHICH BUILD A COMMIT BELONGS TO. A commit is this build's only when every signal it carries says
# so; `unknown` counts as FOREIGN, because a landing may publish what it can account for and failing
# open here would give back the hazard this refusal exists to close.
#
# THE BUILD FOLDERS IT TOUCHES DECIDE FIRST. Any `<memory-root>/builds/<slug>/` other than this
# build's makes it that build's. A moved file touches both the folder it left and the one it came to, and every
# name is read unquoted (TOOL-aProvenMerge-2).
#
# A SUBJECT CLAIMS OWNERSHIP ONLY AT ITS HEAD: a `<verb>(<slug>):` prefix, a `<verb>(<unit id>):`
# prefix, which claims the build the id names, a unit id followed by a colon, or `merge: <unit id>`.
# The unit-id scope is read before the bare scope, whose `t` would end the script first; a scope
# that only looks like an id, `TOOL-x-1`, has no slug in its middle and reads as itself. An id
# anywhere else is a CITATION and never ownership. This used to take the first id ANYWHERE in the
# subject, before the folders, so another build's records commit
# leading with this build's id — `records(<other>): <this build's id> closes …`, an ordinary shape
# once one build disposes another's ask — read as this build's and was published unflagged (closing
# diff review round 1, F7). A claim naming another build is FOREIGN even when every folder it
# touches is this build's; a claim naming no build (`fix(unattended):`) is FOREIGN by the same
# comparison.
#
# A MERGE THAT ONLY BRINGS IN THE DEFAULT BRANCH IS ITS FIRST PARENT'S (TOOL-aQueuedLanding-3), where no
# folder and no claim answered. It has exactly two parents. Its first is outside the advertised tip and its
# second is an ancestor of that tip, so the merge adds no commit the remote does not hold. A first parent
# that has landed says nothing about who made the merge: any session can start from it. And its tree is the
# one git itself makes of the two parents, with no conflict: a tree a hand decided can revert what another
# build landed, and the folder read above cannot see that, because `git show` on a merge omits every path
# equal to one parent. Only stdout's first line is read, the tree. Here and in the next rule, git makes that
# tree with the attributes of the advertised tip. From the worktree it would read this build's own unlanded
# `merge=ours` and drop a landed edit just as the merge did. A git without `--attr-source` fails, and refuses.
#
# A MERGE THAT A FOLDER OR A CLAIM GIVES TO THIS BUILD KEEPS THAT ONLY BY ITS CONTENT (TOOL-aProvenMerge-1);
# otherwise it is `unknown`. `check_merge_content` holds the rule. The merge has exactly two parents. Every
# commit that is no merge and that only its second parent brings, reachable from neither the first parent nor
# the advertised tip, is this build's; a merge among them is in the carry set and is graded on its own line.
# And its tree is the one git makes of the two parents, apart from this build's own folder, generated files
# (`merge=ours` at the advertised tip, so a build cannot widen its own allowance in the landing that uses it,
# and all under `<memory-root>/map/generated/`), and files git reported a conflict in that no other build's
# folder holds.
# NOT CHECKED: a conflict resolved wrongly in shared code, a bad edit inside a generated file, one in another
# build's folder included, and who typed the merge.
resolve_commit_build() {  # sha · memory-root · advertised tip -> a build slug, or `unknown`
  local subj claim folders one clean
  load_slug_class || return 2
  subj=$(git log -1 --format=%s "$1" 2>/dev/null || true)
  claim=$(printf '%s\n' "$subj" | sed -nE \
    -e "s/^[a-z][a-z-]*\\([A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+\\):.*/\\1/p" -e 't' \
    -e 's/^[a-z][a-z-]*\(([A-Za-z0-9_.-]+)\):.*/\1/p' -e 't' \
    -e "s/^[A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+:.*/\\1/p" -e 't' \
    -e "s/^merge: [A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+( .*)?\$/\\1/p" | head -n 1)
  folders=$(git show --no-renames --pretty=format: --name-only -z "$1" 2>/dev/null | tr '\0' '\n' \
    | awk -v p="$2/builds/" 'index($0,p)==1 { r=substr($0,length(p)+1); i=index(r,"/"); if (i>1) print substr(r,1,i-1) }' \
    | sort -u)
  if [ -n "$folders" ]; then
    for one in $folders; do
      [ "$one" = "$SLUG" ] || { printf '%s\n' "$one"; return 0; }
    done
    # Every folder is this build's, and a head claim naming another build still contradicts them.
    claim=${claim:-$SLUG}
  fi
  if [ -n "$claim" ]; then
    [ "$claim" != "$SLUG" ] || check_merge_content "$1" "$2" "$3" || claim=unknown
    printf '%s\n' "$claim"
    return 0
  fi
  set -- "$1" "$2" "$3" $(git rev-parse "$1^@" 2>/dev/null)   # $4 the first parent, $5 the second
  if [ "$#" = 5 ] && [ -n "$(git rev-list -n 1 "$4" --not "$3" 2>/dev/null)" ] \
    && git merge-base --is-ancestor "$5" "$3" 2>/dev/null \
    && clean=$(git --attr-source="$3" merge-tree --write-tree "$4" "$5" 2>/dev/null) \
    && [ "${clean%%$'\n'*}" = "$(git rev-parse "$1^{tree}" 2>/dev/null)" ]; then
    resolve_commit_build "$4" "$2" "$3"
    return
  fi
  printf 'unknown\n'
}

# The carry set, graded. ONE spelling, which both `--carry` and `--land` call: two derivations of
# one predicate can disagree about one landing, and the disagreement would surface at the push.
check_carry_set() {  # R -> 1 when a member belongs to another build
  local f mroot sha bld subj foreign
  mroot=$(. ./.unattended.conf 2>/dev/null; printf '%s' "${MEMORY_ROOT:-}")
  [ -n "$mroot" ] || mroot=memory
  f=$(mktemp) || return 1
  derive_carry_set "$1" "$f" || { rm -f "$f"; return 1; }
  foreign=0
  while read -r sha; do
    [ -n "$sha" ] || continue
    bld=$(resolve_commit_build "$sha" "$mroot" "$1")
    subj=$(git log -1 --format=%s "$sha" 2>/dev/null || true)
    if [ "$bld" = "$SLUG" ]; then
      printf 'carry %s · %s · %s\n' "${sha:0:8}" "$bld" "$subj"
    else
      printf 'carry %s · %s · %s  FOREIGN\n' "${sha:0:8}" "$bld" "$subj"
      echo "push-main: this push would publish ${sha:0:8}, which belongs to build '$bld' and not to '$SLUG': $subj" >&2
      foreign=1
    fi
  done < "$f"
  rm -f "$f"
  if [ "$foreign" = 1 ]; then
    echo "push-main: REFUSING — the landing would publish a commit of another build that rode in through the local $def. Land that build's work from its own run, or drop the merge that brought it in." >&2
    return 1
  fi
  return 0
}

# THE ACT BINDINGS OF THE LANDING (TOOL-dWellOiledMachine-39 S8): the runtime kit's `bindings.py --check`
# over `R..HEAD`, R the tip `resolve_tip` has just read, so the range starts at the CURRENT default and
# never at a frozen base. Its lines are printed after the carry lines, and any exit but 0 refuses: an
# act-made commit whose binding neither this clone nor the remote holds, a `Gov-Act:` naming no act,
# a half-marked commit, or a check that could not answer. Found the way the merge-loss check finds the
# lexicon kit, from this script's own directory; no python or no runtime kit prints one line and
# returns 0, because an install without the kit launches no act.
check_carry_bindings() {  # R -> 1 when the act bindings check exits anything but 0
  local got rc py dir out
  got=$(resolve_lander_kit runtime bindings.py); rc=$?
  if [ "$rc" != 0 ]; then
    echo "push-main: the act bindings check did not run — $got." >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  out=$("$py" "$top/$dir/bindings.py" --check --repo "$top" --default-tip "$1" 2>&1); rc=$?
  printf '%s\n' "${out//$'\r'/}"
  [ "$rc" = 0 ] && return 0
  echo "push-main: REFUSING — the act bindings check over ${1:0:8}..HEAD exited $rc: an act-made commit this landing would publish is not bound, or the check could not answer." >&2
  return 1
}

# A SQUASH IN THE LANDING (DEPL-dShippedRelease-27 S4). A squash of git's own message holds the trailers of its commits as text,
# which no reader of a commit reads. `check_squash_landing PRIOR SHA` reads `commits.squash` as `read_verdict_tree` reads its
# key, then asks the loop kit's `deploy_items.py check-squash` over the commits the push would publish, whose one line it
# prints. Only `refuse` refuses: there a squash does not land, nor does a landing the check could not read. Under any other
# value a lossy squash lands and its landing record says so, and a check that did not answer is one line. WHAT THIS DOES NOT
# CHECK: a squash whose message was written by hand, and one that a host's button made, which never runs this lander.
check_squash_landing() {  # the tip before · sha -> 0 lands; 1 refused under `refuse`, its line printed
  local got rc py dir v=re-emit-union out why=""
  if got=$(resolve_lander_kit policy policy.py); then
    py=${got%%$'\t'*} dir=${got#*$'\t'}
    v=$(cd "$top" && "$py" "$top/$dir/policy.py" get commits.squash 2>/dev/null) || v=""
    v=${v%$'\r'}
    case "$v" in
      re-emit-union|refuse|accept-loss) ;;
      *) echo "push-main: commits.squash reads its catalogue default, re-emit-union: the reader, policy.py get, answered '${v:-nothing}'" >&2
         v=re-emit-union ;;
    esac
  else
    echo "push-main: commits.squash reads its catalogue default, re-emit-union: $got" >&2
  fi
  if got=$(resolve_lander_kit loop deploy_items.py); then
    out=$("${got%%$'\t'*}" "$top/${got#*$'\t'}/deploy_items.py" check-squash "$1" "$2" --mode "$v" --root "$top" 2>&1 </dev/null); rc=$?
    out=${out//$'\r'/}
    case "$rc:${out##*$'\n'}" in
      "0:squash — "*) printf 'push-main: %s\n' "${out##*$'\n'}" >&2; return 0 ;;
      "1:squash — "*" · refused · "*)
        printf 'push-main: %s\n' "${out##*$'\n'}" >&2
        echo "push-main: REFUSING — commits.squash is refuse, and this landing holds a squash (named above). Land its commits as they were made, or set commits.squash to another value." >&2
        return 1 ;;
      *) why="deploy_items.py check-squash exited $rc: ${out##*$'\n'}" ;;
    esac
  else
    why=$got
  fi
  if [ "$v" = refuse ]; then
    echo "push-main: REFUSING — commits.squash is refuse, and whether this landing holds a squash was not read: $why." >&2
    return 1
  fi
  echo "push-main: the squash check did not run, and commits.squash $v lands either way — $why." >&2
  return 0
}

# ---- MERGE LOSS, before --prepare moves the branch — TOOL-aMendedFleet-3 ------------------------
# The two resolvers below are the pre-push hook's, inlined byte-identically from the canonical copies
# their marker lines name and gated by the resolve-python self-test's parity table. TOOL-aMendedFleet-65
# reuses them for its version minter rather than adding a second resolver to this script.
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
# `resolve_lander_kit <kit home> <file>` is every lander stage's ONE kit resolution
# (TOOL-dSafePassage-26 S52): the python the resolver runs, then the kit directory `resolve_kit_dir`
# finds from THIS script's own directory, and the FILE test under the toplevel (TOOL-aMendedFleet-111
# S2: the resolver answers relative to this script's tree, and `$top` is the cwd's, so a tree without
# the kit made python exit 2 and read as a DEAD PROBE). It echoes `<python><TAB><kit dir>` and
# returns 0; else it echoes the skip reason and returns 1 for no python, 2 for no kit. Each stage
# prints its own line from that code, and `run_gov_first` turns a missing python into a refusal.
resolve_lander_kit() {  # kit home · file -> "<python>\t<kit dir>" · 0; else the reason · 1 no python, 2 no kit
  local py dir
  if ! py=$(resolve_python 2>/dev/null); then
    echo "no usable python launcher"
    return 1
  fi
  if ! dir=$(resolve_kit_dir "$py" "$1" "$2" "$self_dir" 2>/dev/null) || [ ! -f "$top/$dir/$2" ]; then
    echo "no $1 kit holding $2 beside this lander"
    return 2
  fi
  printf '%s\t%s\n' "$py" "$dir"
}
# THE SLUG GRAMMAR (TOOL-dTotalRecall-5 S7): the memory-tree kit's hygiene script beside this lander
# prints it as `--print-slug-re`, asked once and kept in SLUG_CLASS for every slug and id reader below.
# This kit requires no memory-tree, so where that kit or a python is not installed the inline legacy
# shape applies, said once on stderr; a kit that answers nothing usable refuses, never guessed.
# >>> slug_legacy_sh — canonical copy: check-memory-hygiene.sh in the memory-tree kit (byte-identical; gated)
SLUG_LEGACY_ERE='[a-z][A-Za-z]{2,}'
# <<< slug_legacy_sh
SLUG_CLASS=""
load_slug_class() {  # -> 0 with SLUG_CLASS set; 2 with a named refusal on stderr
  [ -n "$SLUG_CLASS" ] && return 0
  local _sg _re=""
  if _sg=$(resolve_lander_kit memory-tree check-memory-hygiene.sh); then
    _re=$("${BASH:-bash}" "$top/${_sg#*$'\t'}/check-memory-hygiene.sh" --print-slug-re 2>/dev/null | tr -d '\r')
    case "$_re" in
      '^('*')$') SLUG_CLASS=${_re#'^('}; SLUG_CLASS=${SLUG_CLASS%')$'}; return 0 ;;
    esac
    echo "push-main: the memory-tree kit's slug grammar did not answer --print-slug-re, so no slug is read: ${_re:-no answer}" >&2
    return 2
  fi
  echo "slug grammar: memory-tree not installed, the legacy shape applies" >&2
  SLUG_CLASS=$SLUG_LEGACY_ERE
  return 0
}
# `check_merge_losses R T` runs the lexicon kit's `--merge-losses` over `R..T`, the merges a prepared
# landing would publish, so a merge that LOST a definition a parent carried is refused here, before
# the branch moves, rather than after the bar at the push. Exit 1 of the mode returns 1 with its
# lines; a DEAD PROBE, no python and no kit each print one line and return 0, because the pre-push
# hook grades the same range again at the push and binds there. The kit is found from THIS script's
# own directory, the tool root it was installed into, never from a typed prefix. The kit is a declared
# slot (PLAY-dOrderedCharter-17): no kit prints `slot point.flow.leg-pack · not-installed: <fallback>`,
# and a run prints `searched-empty` (no loss) or `filled` (a loss) on stderr. `run_minter` and
# `run_gov_first` print the same grammar at `point.flow.version`.
check_merge_losses() {  # R · T -> 1 when a merge in R..T loses a definition; 0 otherwise, any skip printed
  local py dir out rc got
  got=$(resolve_lander_kit lexicon lexicon.py); rc=$?
  if [ "$rc" = 1 ]; then
    echo "push-main: the merge-loss check did NOT run — no usable python launcher; the pre-push hook grades the landing again." >&2
    return 0
  fi
  if [ "$rc" != 0 ]; then
    echo "push-main: slot point.flow.leg-pack · not-installed: the pre-push hook grades the landing again — no lexicon kit beside this lander." >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  out=$("$py" "$top/$dir/lexicon.py" --merge-losses "$1..$2" 2>&1); rc=$?
  case "$rc" in
    0) echo "push-main: slot point.flow.leg-pack · searched-empty" >&2; return 0 ;;
    1) echo "push-main: slot point.flow.leg-pack · filled" >&2; printf '%s\n' "$out" | sed 's/^/  /' >&2; return 1 ;;
  esac
  echo "push-main: DEAD PROBE — the merge-loss check could not answer, so this prepare continues; the pre-push hook binds the landing:" >&2
  printf '%s\n' "$out" | sed 's/^/  /' >&2
  return 0
}

# ---- GENERATED OUTPUTS, regenerated at the landing — TOOL-aPrimedIndex-4 -------------------------
# `run_regen` runs the run-gates kit's `regen.py --write` over the WORKING TREE; the caller commits
# what it wrote. Found the way the minter finds the deployer, from this script's own directory, and
# the file test under the toplevel for the merge-loss check's reason: the kit can resolve beside
# this lander while the tree being landed lacks the file. No python or no regen.py prints one line
# and returns 0, and the push bar's preflight then grades the outputs. A stage that moved nothing is
# not echoed. On a failed write or a refused declaration the verb's output goes to stderr and this
# returns 1.
run_regen() {  # -> 0 regenerated or announced-skipped · 1 a write failed or the declaration was refused
  local py dir out rc got
  got=$(resolve_lander_kit run-gates regen.py); rc=$?
  if [ "$rc" = 1 ]; then
    echo "push-main: generated outputs were NOT regenerated — no usable python launcher; the push bar's preflight grades them."
    return 0
  fi
  if [ "$rc" != 0 ]; then
    echo "push-main: generated outputs were NOT regenerated — no regen.py beside this lander; the push bar's preflight grades them."
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  # The remote is handed on: `--prepare` runs this with HEAD detached, where a generator that asks for it again has
  # no branch to read it from and, of two remotes, can choose none (TOOL-aLapsedWaiver-2).
  out=$(GOV_REMOTE=$remote "$py" "$top/$dir/regen.py" --write 2>&1); rc=$?
  if [ "$rc" -eq 0 ]; then
    printf '%s\n' "$out" | grep -v -e ' · moved: none$' || true
    return 0
  fi
  echo "push-main: the generated outputs could NOT be regenerated (regen.py exit $rc):" >&2
  printf '%s\n' "$out" | sed 's/^/  /' >&2
  return 1
}

# `remove_new_untracked <snapshot>` cleans every untracked file the snapshot does not hold, the snapshot
# being what the snapshot writer below wrote before the stage. The reset after a failed stage
# restores tracked files only, and a stage also CREATES files (a new ledger shard, a render's
# temporary, gov first's receipt, before-images and orders), which then dirtied the tree the next
# landing requires clean (TOOL-aPrimedIndex-8). NUL-safe end to end; an unreadable state cleans nothing.
#
# The snapshot writer, given <file>, writes into it the sorted NUL-separated list of untracked,
# not-ignored paths `git ls-files` prints, <file> being the caller's `mktemp`. It returns
# non-zero when <file> is empty (the `mktemp` failed), or `git ls-files` or the sort fails, read
# through PIPESTATUS, and each caller refuses on that before its stage runs, so a snapshot that
# cannot be written never falls through to a walk or a regeneration (TOOL-dSafePassage-35 S10, S11).
# `remove_new_untracked` writes its current set with it too. Its three stage callers, each on a tree
# it required clean, so every path cleaned is one the stage made:
# `cmd_prepare`'s one snapshot, before gov first and kept through the regeneration, its tree the
# minted merge (TOOL-dSafePassage-27); the attended path's gov-first snapshot, its tree the mint
# commit (TOOL-dSafePassage-25 S2); and the attended regeneration's, its tree gov first's commit.
write_untracked_snapshot() {  # snapshot file -> nothing on stdout
  local st
  [ -n "${1:-}" ] && [ -f "$1" ] || return 1
  git ls-files --others --exclude-standard -z 2>/dev/null | LC_ALL=C sort -z > "$1"
  st="${PIPESTATUS[0]}${PIPESTATUS[1]}"
  [ "$st" = "00" ]
}

remove_new_untracked() {  # snapshot file -> nothing on stdout
  local now
  [ -f "${1:-}" ] || return 0
  now=$(mktemp) || return 0
  # the current set from the snapshot's own writer, so the two sets `comm` compares are one shape
  # (TOOL-dSafePassage-42 S18)
  if write_untracked_snapshot "$now"; then
    LC_ALL=C comm -z -13 "$1" "$now" | xargs -0 -r git clean -f -q -- >/dev/null 2>&1 || true
  fi
  rm -f "$now"
}

# `write_staged_change` stages the working tree and answers whether the stage now differs from HEAD,
# the one place the lander stages before its four commits: the mint, gov first and regeneration
# commits of the attended landing, and `write_merge_fold` (TOOL-dSettledStage-1). A dirty status does
# not imply a staged diff. Landing 12764ec21 aborted before its bar because the regeneration rewrote
# a tracked file checked out with CRLF bytes with its committed LF bytes under `core.autocrlf=true`:
# status reported it modified on its cached size alone, staging normalized it back to the committed
# blob, nothing was staged, and the commit failed. A stage equal to HEAD answers 1, as a clean tree
# does, and its caller commits nothing, silently. An error from `git diff` answers 0, so the caller's
# commit runs and refuses with its own line rather than landing a tree the lander never committed.
# A failed status or stage answers 2, and every caller refuses on it rather than reading it as
# nothing staged (the closing review's item 1, TOOL-dSettledStage-3).
write_staged_change() {  # -> 0 the index differs from HEAD · 1 the tree was clean, or staging left nothing · 2 staging failed
  local dirt
  dirt=$(git status --porcelain --ignore-submodules=untracked 2>/dev/null) || return 2
  [ -n "$dirt" ] || return 1
  git add -A || return 2
  git diff --cached --quiet && return 1
  return 0
}

# ---- KIT VERSIONS, minted at the landing — TOOL-aMendedFleet-65 ----------------------------------
# `run_minter <base> [<head>]` runs the deployer's `mint` verb, which writes the next version of every
# kit whose shipped bytes moved in <base>..<head> with no bump dating the move, and of each kit its own
# writes moved, once per kit, into the WORKING TREE; the caller commits what it wrote. Found the way
# the merge-loss check finds its kit, from this script's own directory. No python or no deployer, which
# is every adopter because govkit stays in gov, prints one line and returns 0: the landing proceeds
# exactly as it did before this existed.
# The minter's lines go to stdout on success; on a refusal to stderr, and this returns 1.
run_minter() {  # base · [head] -> 0 minted, clean or announced-skipped · 1 the minter refused
  local py dir out rc got
  got=$(resolve_lander_kit govkit govkit.py); rc=$?
  if [ "$rc" = 1 ]; then
    echo "push-main: kit versions were NOT minted — no usable python launcher; the version check of the push bar grades the landing."
    return 0
  fi
  # A missing deployer is a skip, never a refusal.
  if [ "$rc" != 0 ]; then
    echo "push-main: slot point.flow.version · not-installed: the version check of the push bar grades the landing — no govkit deployer beside this lander, so kit versions were NOT minted."
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  out=$("$py" "$top/$dir/govkit.py" mint --base "$1" ${2:+--head "$2"} 2>&1); rc=$?
  if [ "$rc" -eq 0 ]; then
    printf '%s\n' "$out" | grep -v -e ' · clean$' -e ' · skip · ' || true
    echo "push-main: slot point.flow.version · filled" >&2
    return 0
  fi
  echo "push-main: the version minter REFUSED (exit $rc):" >&2
  printf '%s\n' "$out" | sed 's/^/  /' >&2
  return 1
}

# ---- GOV FIRST, at the landing — TOOL-dSafePassage-8 --------------------------------------------
# `run_gov_first` runs the deployer's `update --target <this tree> --write` in its SOURCE mode: every
# upgrade step this landing declares walks on gov's own tree before any adopter meets it, recorded in
# gov's source-mode receipt in the WORKING TREE, and the deployer's landing check re-runs each applied
# step's witness; the caller commits the receipt. Found the way the minter finds the deployer. No
# deployer beside the lander, which is every adopter, prints one line and returns 0. A deployer with
# no python REFUSES: no later gate runs a step on gov, so a skip would land a step gov never ran. The
# walk's lines go to stdout on success; on a refusal to stderr, and this returns 1.
run_gov_first() {  # -> 0 walked or announced-skipped · 1 a step, the landing check or the resolver refused
  local py dir out rc got kit=govkit anchor=govkit.py
  got=$(resolve_lander_kit "$kit" "$anchor"); rc=$?
  if [ "$rc" = 1 ]; then
    if [ -f "$self_dir/$kit/$anchor" ] || [ -f "$self_dir/../$kit/$anchor" ]; then
      echo "push-main: the upgrade steps could NOT be run on gov first — a govkit deployer is beside this lander and no usable python launcher runs it, and no later gate runs a step on gov." >&2
      return 1
    fi
    echo "push-main: slot point.flow.version · not-installed: the gov-first walk is skipped as not gov's tree — no govkit deployer beside this lander."
    return 0
  fi
  if [ "$rc" != 0 ]; then
    echo "push-main: slot point.flow.version · not-installed: the gov-first walk is skipped as not gov's tree — no govkit deployer beside this lander."
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  out=$("$py" "$top/$dir/govkit.py" update --target "$top" --write 2>&1); rc=$?
  if [ "$rc" -eq 0 ]; then
    printf '%s\n' "$out"
    echo "push-main: slot point.flow.version · filled" >&2
    return 0
  fi
  echo "push-main: the upgrade steps REFUSED on gov first (exit $rc):" >&2
  # The indent with no fork; a CR before a line end drops, as Git for Windows' `sed` drops it.
  out=${out//$'\r\n'/$'\n'}; out=${out%$'\r'}
  printf '  %s\n' "${out//$'\n'/$'\n  '}" >&2
  return 1
}

# `read_mint_unit <range>` prints the unit id the attended mint commit names (TOOL-aRoutedQuill-3
# S11): the newest one <range>'s own commits attribute, by the memory-tree kit's routed-commits
# reading, so the commit its pre-push leg grades names a unit like every other routed commit. Found
# the way the deployer is found. No python, no kit or no attributed commit prints nothing, and the
# mint then names no unit, which that leg reds exactly as it reds the range that owed the mint.
read_mint_unit() {  # range -> the unit id on stdout, or nothing
  local py dir out got
  got=$(resolve_lander_kit memory-tree routed_commits.py) || return 0
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  # Output and status apart (TOOL-aRoutedQuill-12 S11): a refusal prints on stdout and exits 2, and
  # piped straight into `head` its first line became the unit id.
  out=$("$py" "$top/$dir/routed_commits.py" --newest-unit "$1" 2>/dev/null) || return 0
  printf '%s\n' "$out" | head -n 1
}

# THE Gov-* TRAILERS (TOOL-dWellOiledMachine-33 S3). The lander is a commit site of its own: it asks the
# runtime kit's `commit_keys.py trailers` ONCE per run, under the binding it runs under, an act's (`GOV_ACT`)
# or the owner's session, and writes the lines into every commit it makes: the prepared merge's message, as
# its trailer paragraph, so each fold reuses it; the attended landing's reconcile merge, in a trailer
# paragraph of its own; and its `mint:`, `steps:` and `regen:` commits, in the paragraph holding `Pass: none`.
# No binding, no runtime kit or no python writes none and says why on one line.
GOV_TRAILERS="" gov_read=""
read_gov_trailers() {  # -> GOV_TRAILERS set, once per run · 0
  [ -n "$gov_read" ] && return 0
  gov_read=1
  local got rc py dir err out
  got=$(resolve_lander_kit runtime commit_keys.py); rc=$?
  if [ "$rc" != 0 ]; then
    echo "push-main: no binding to take Gov-* trailers from ($got)" >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  err=$(mktemp)
  if ! out=$(cd "$top" && "$py" "$top/$dir/commit_keys.py" trailers 2>"$err"); then
    echo "push-main: no binding to take Gov-* trailers from ($(tail -n 1 "$err" | tr -d '\r'))" >&2
    rm -f "$err"
    return 0
  fi
  rm -f "$err"
  GOV_TRAILERS=${out//$'\r'/}
}

# `write_merge_fold <first> <second> <message>` rewrites the detached prepared merge over the working
# tree, same parents and message, when the tree differs from HEAD, and leaves the new merge in the
# caller's `t`. `commit-tree`, so no pre-commit hook fires (the MINT note in `cmd_prepare`). Its two
# callers: after gov first's walk, so the regeneration meets the walk committed at HEAD, and after the
# regeneration (PLAY-dOrderedCharter-85). Each caller refuses on its own 1 with its own stage's text.
write_merge_fold() {  # first parent · second parent · message -> 0 HEAD is the merge over the tree, or the tree was HEAD's · 1 the stage, the commit or the ref move failed
  write_staged_change
  case $? in 1) return 0 ;; 2) return 1 ;; esac
  t=$(git commit-tree "$(git write-tree)" -p "$1" -p "$2" -m "$3") && git update-ref --no-deref HEAD "$t" || return 1
}

# `--prepare`: merge THIS branch onto the advertised tip, in place, and move the branch to it.
#
# THE SUBJECT NAMES THE SLUG AND NO UNIT ID. `build_commit` in the unattended kit joins a commit to
# a unit by the unit id as a whole token in its subject, so a unit id here would make the landing
# merge that unit's build commit and move every verdict derived from it.
# `read_verdict_tree` sets VERDICT_TREE to `verdict.tree` (TOOL-dWitnessedBar-4 S5), read through the
# policy kit's `policy.py get` (TOOL-dGroundRules-2), the kit found by `resolve_lander_kit`. Where
# either cannot run, or the reader prints no value of the key, it is the catalogue default
# `prepared-merge` (TOOL-dGroundRules-3), and one line on stderr says why.
read_verdict_tree() {
  local got rc py dir v
  VERDICT_TREE=prepared-merge
  got=$(resolve_lander_kit policy policy.py); rc=$?
  if [ "$rc" != 0 ]; then
    echo "push-main: verdict.tree reads its catalogue default, prepared-merge: $got" >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  if ! v=$(cd "$top" && "$py" "$top/$dir/policy.py" get verdict.tree 2>/dev/null); then
    echo "push-main: verdict.tree reads its catalogue default, prepared-merge: the reader, policy.py get, did not answer" >&2
    return 0
  fi
  v=${v%$'\r'}
  case "$v" in
    prepared-merge|build-tip) VERDICT_TREE=$v ;;
    *) echo "push-main: verdict.tree reads its catalogue default, prepared-merge: the reader printed '$v', which is no value of the key" >&2 ;;
  esac
}

# `check_landing_verdict <sha>` reads `verdict` before each landing push (TOOL-dWitnessedBar-6 S10),
# as `read_verdict_tree` reads its key: the policy kit found by `resolve_lander_kit`, then `policy.py
# get`. Under `local-hook` it lands as today. Under any other backend the run-gates kit's
# `verdict_backends.py read` judges the SHA about to be pushed, `check_backend` first, and only GREEN
# lands; under `peer-node` a SHA not yet GREEN is published as `refs/gov/candidate/<sha>` for a peer's
# `verify-peer`, and the lander exits rather than polling. A reader that refuses, or a value no row
# declares, refuses before any push. Only a lander with no policy kit beside it reads the catalogue
# default, said on one line. What it does NOT check: that a peer will ever run.
# `hooks.bypass` (TOOL-dWitnessedBar-2 S1, S6) is read here too, into HOOKS_BYPASS, which the UNGATED
# record names. Under `refused` the registry's `off-node` verb is asked whether the `verdict` row is
# off-node, before the `local-hook` return, and every landing is refused while it is not: a hook on
# this node cannot refuse its own bypass, so `refused` stands on an off-node witness or not at all. A
# reader that does not answer reads the catalogue default `allowed`, said on one line.
check_landing_verdict() {  # sha -> 0 lands; 1 refused, the state or the refusal named on stderr
  local sha=$1 got rc py dir v out state b
  HOOKS_BYPASS=allowed
  got=$(resolve_lander_kit policy policy.py); rc=$?
  if [ "$rc" != 0 ]; then
    echo "push-main: verdict reads its catalogue default, local-hook, and hooks.bypass its default, allowed: $got" >&2
    return 0
  fi
  py=${got%%$'\t'*} dir=${got#*$'\t'}
  if ! v=$(cd "$top" && "$py" "$top/$dir/policy.py" get verdict 2>&1); then
    echo "push-main: verdict does not read, so nothing is pushed: ${v//$'\n'/ · }" >&2
    return 1
  fi
  v=${v%$'\r'}
  b=$(cd "$top" && "$py" "$top/$dir/policy.py" get hooks.bypass 2>/dev/null) || b=""
  b=${b%$'\r'}
  case "$b" in
    allowed|refused) HOOKS_BYPASS=$b ;;
    *) echo "push-main: hooks.bypass reads its catalogue default, allowed: the reader, policy.py get, answered '${b:-nothing}'" >&2 ;;
  esac
  if [ "$HOOKS_BYPASS" = refused ]; then
    got=$(resolve_lander_kit run-gates verdict_backends.py); rc=$?
    if [ "$rc" != 0 ]; then
      echo "push-main: hooks.bypass is refused and no backend registry answers whether verdict $v is off-node ($got), so nothing is pushed" >&2
      return 1
    fi
    out=$(cd "$top" && "$py" "$top/${got#*$'\t'}/verdict_backends.py" off-node --backend "$v" 2>&1); rc=$?
    [ -z "$out" ] || printf '%s\n' "$out" >&2
    case "$rc" in
      0) ;;
      1) echo "push-main: hooks.bypass is refused and verdict $v is no off-node backend, so nothing is pushed: a hook on this node cannot refuse its own bypass, and only an off-node witness can; set verdict to one of the off-node backends: ${out##*off-node backends: }" >&2
         return 1 ;;
      *) echo "push-main: hooks.bypass is refused and the backend registry refused verdict $v (named above), so nothing is pushed" >&2
         return 1 ;;
    esac
  fi
  [ "$v" = local-hook ] && return 0
  got=$(resolve_lander_kit run-gates verdict_backends.py); rc=$?
  if [ "$rc" != 0 ]; then
    echo "push-main: verdict is $v and no backend reader answers ($got), so nothing is pushed" >&2
    return 1
  fi
  dir=${got#*$'\t'}
  out=$(cd "$top" && GOV_REMOTE=$remote "$py" "$top/$dir/verdict_backends.py" read --backend "$v" --sha "$sha" 2>&1); rc=$?
  [ -z "$out" ] || printf '%s\n' "$out" >&2
  [ "$rc" = 0 ] && return 0
  if [ "$rc" != 1 ]; then
    echo "push-main: verdict $v is refused (named above), so nothing is pushed" >&2
    return 1
  fi
  if [ "$v" = peer-node ]; then
    if git push --porcelain "--force-with-lease=refs/gov/candidate/$sha:" "$remote" "$sha:refs/gov/candidate/$sha" >/dev/null 2>&1; then
      write_feed_success "refs/gov/candidate/$sha" "$sha"
      echo "push-main: published refs/gov/candidate/$sha on $remote, for a peer node's verify-peer" >&2
    else
      echo "push-main: refs/gov/candidate/$sha could not be published on $remote" >&2
    fi
  fi
  state=$(printf '%s\n' "$out" | sed -n 's/^verdict: [^ ]* · \(.*\) · [0-9a-f]\{8\} · .*/\1/p' | head -1)
  echo "push-main: verdict $v reads ${state:-no state} for ${sha:0:8}, not GREEN, so nothing is pushed to $def" >&2
  return 1
}

# `print_merge_witness` — the one line naming which tree Test verifies: the value, HEAD and its tree.
print_merge_witness() {
  local h tr
  h=$(git rev-parse --verify HEAD 2>/dev/null) || h=""
  tr=$(git rev-parse -q --verify "HEAD^{tree}" 2>/dev/null) || tr=""
  echo "push-main: test.merge $VERDICT_TREE ${h:0:8} tree $tr"
}

# `check_run_branch` — HEAD is a run's own branch, not detached and not the default branch, over a
# clean tree. The branch on stdout; else the refusal on stderr and 1.
check_run_branch() {
  local branch dirt
  branch=$(git symbolic-ref --short HEAD 2>/dev/null || true)
  if [ -z "$branch" ]; then
    echo "push-main: HEAD is detached, and preparing a landing moves the branch it is made on — check the run's branch out first." >&2
    return 1
  fi
  if [ "$branch" = "$def" ]; then
    echo "push-main: on '$branch', which IS '$def' — --prepare merges a run's own branch onto the advertised tip, and there is no run branch here. The attended landing is push-main.sh with no argument." >&2
    return 1
  fi
  # A dirty tree makes the merge refuse to START — NOT a merge conflict; catch it here with the real
  # remedy instead of the misleading "CONFLICT" the merge-failure path would print. The ONE definition
  # of dirty the attended path and .githooks/pre-push spell (TOOL-aRepatriatedFork-8 S3): the hook
  # refuses an untracked file at `--land` anyway, so the retired `-uno` here only moved that refusal
  # past a merge it had already made.
  dirt=$(git status --porcelain --ignore-submodules=untracked 2>/dev/null) || dirt="(git status failed)"
  if [ -n "$dirt" ]; then
    echo "push-main: the working tree has uncommitted changes or untracked files — commit, stash or remove them before landing $def:" >&2
    printf '%s\n' "$dirt" | sed 's/^/    /' >&2
    return 1
  fi
  printf '%s\n' "$branch"
}

# `--prepare` reads `verdict.tree` first (TOOL-dWitnessedBar-4 S5, F3): under `prepared-merge` it merges
# the run's branch onto the advertised tip, as it always did; under `build-tip` it makes no merge and
# pins the branch tip, and `--land` makes the landing merge (F4). Either way it prints the witness line.
# THE LANDING TICKET COMES BEFORE THE TIP (TOOL-aQueuedLanding-1), so the tip read is the one nobody else
# moves. A failure below gives back only what this call took: a ticket an earlier call took is kept.
cmd_prepare() {  # -> 0 prepared (or already was) · 1 refused · 3 nothing could be observed · 6 another landing holds the ticket, or waits ahead for it
  local branch R rc
  branch=$(check_run_branch) || return 1
  run_ticket_take || return $?
  [ "$TICKET_STATE" != took ] || TICKET_DROP=1
  R=$(resolve_tip) || return 3
  read_tip_object "$R" || return 3
  read_verdict_tree
  if [ "$VERDICT_TREE" = build-tip ]; then
    echo "push-main: pinned $(git rev-parse --short=8 HEAD) — verdict.tree is build-tip, so no merge is made before the bar; --land makes the landing merge"
  else
    write_prepared_merge "$branch" "$R"; rc=$?
    [ "$rc" = 0 ] || return "$rc"
  fi
  print_merge_witness
  TICKET_DROP=""   # prepared, so the ticket is kept for --land
  return 0
}

# `write_prepared_merge <branch> <R>` — merge <branch>, checked out, onto the advertised tip R, mint,
# walk and regenerate into the merge, and move the branch to it: `--prepare`'s merge path, which
# `--land` takes too under `build-tip` (F4).
write_prepared_merge() {  # -> 0 prepared (or already was) · 1 refused
  local branch=$1 R=$2 oldb t msg gfsnap said unmerged
  oldb=$(git rev-parse --verify HEAD)
  # IDEMPOTENT. A branch whose tip is already a merge onto this very tip is already prepared, and
  # preparing it again would stack a second merge that `--land` then refuses.
  if [ -n "$(git rev-parse --verify --quiet HEAD^2 2>/dev/null || true)" ] && [ "$(git rev-parse HEAD^1)" = "$R" ]; then
    t=$(git rev-parse HEAD^2)
    echo "push-main: prepared ${oldb:0:8} — first parent ${R:0:8} (the advertised tip) · second parent ${t:0:8}"
    return 0
  fi
  read_gov_trailers   # before the checkout, so the kit it runs is the branch's
  if ! git checkout --detach "$R" >/dev/null 2>&1; then
    echo "push-main: could not check out the advertised tip ${R:0:8} to merge onto; nothing was changed." >&2
    return 1
  fi
  msg="merge: $SLUG — land onto $remote/$def at ${R:0:8}"
  [ -z "$GOV_TRAILERS" ] || msg="$msg"$'\n\n'"$GOV_TRAILERS"
  # GOV_REMOTE for the commit-msg hook, which asks what has landed with HEAD detached, as `run_regen` does.
  if ! said=$(GOV_REMOTE=$remote git merge --no-ff "$oldb" -m "$msg" 2>&1); then
    # READ BEFORE THE ABORT, which clears it: a merge with no unmerged path was refused by git or by a hook,
    # and reconciling would not help its author (TOOL-aLapsedWaiver-2 S11).
    unmerged=$(git ls-files -u 2>/dev/null) || unmerged=""
    git merge --abort >/dev/null 2>&1 || true
    git checkout "$branch" >/dev/null 2>&1 || true
    if [ -n "$unmerged" ]; then
      echo "push-main: merging '$branch' onto $remote/$def at ${R:0:8} CONFLICTS. Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
      echo "  Reconcile on the branch first — 'git merge $remote/$def' on '$branch', resolve, commit — then run --prepare again." >&2
    else
      printf '%s\n' "$said" >&2
      echo "push-main: the merge of '$branch' onto $remote/$def at ${R:0:8} was REFUSED, and not by a conflict: git or a hook said why above. Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
      echo "  Repair what is named there on '$branch', then run --prepare again." >&2
    fi
    return 1
  fi
  t=$(git rev-parse --verify HEAD)
  if [ "$t" = "$R" ]; then
    # `git merge` says "Already up to date" and creates nothing when the branch is contained in the
    # tip. There is then no landing to prepare, and HEAD must not be left detached at the tip.
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: '$branch' is already contained in $remote/$def at ${R:0:8} — there is nothing to land." >&2
    return 1
  fi
  # MINT INTO THE MERGE (TOOL-aMendedFleet-65 S3): the versions this landing owes are written over
  # the merged tree and the merge is REWRITTEN with them, same parents and subject, so the value
  # enters through the prepared merge itself and the idempotency check above still sees one merge
  # on the tip. `commit-tree`, not `--no-commit` and `git commit`: concluding a merge with
  # `git commit` fires the pre-commit staged legs over the whole landing diff, which `git merge`
  # never fires. A refusal takes the CONFLICT path's exit shape: the branch is left unmoved.
  if ! run_minter "$R" "$oldb"; then
    git reset -q --hard "$t" >/dev/null 2>&1 || true
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: the kit versions this landing owes could not be minted (named above). Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  # GOV FIRST INTO THE MERGE (TOOL-dSafePassage-8 S4): after the mint and before the regeneration,
  # so gov's receipt joins the one rewritten merge. ONE snapshot, taken before it and kept until the
  # regeneration passes (TOOL-dSafePassage-27), so a refused walk (TOOL-dSafePassage-25) and a
  # refused regeneration below both clean the receipt, the before-images and the orders the walk
  # created, which the reset leaves untracked. A snapshot taken after the walk would hold them.
  gfsnap=$(mktemp)
  if ! write_untracked_snapshot "$gfsnap"; then
    rm -f "$gfsnap"
    git reset -q --hard "$t" >/dev/null 2>&1 || true
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: gov first could not snapshot the untracked files before its walk, so the walk did not run. Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  if ! run_gov_first; then
    git reset -q --hard "$t" >/dev/null 2>&1 || true
    remove_new_untracked "$gfsnap"; rm -f "$gfsnap"
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: the upgrade steps this landing declares did not hold on gov first (named above). Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  # FOLD THE WALK BEFORE THE REGENERATION (PLAY-dOrderedCharter-85): the policy mirror renders only a
  # committed input, so the mint's and the walk's output enter the merge first. The refusals below
  # then reset to this folded `t`, and the checkout of the branch takes away what the walk created.
  if ! write_merge_fold "$R" "$oldb" "$msg"; then
    git reset -q --hard HEAD >/dev/null 2>&1 || true
    remove_new_untracked "$gfsnap"; rm -f "$gfsnap"
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: could not fold the upgrade steps' output into the merge before the regeneration. Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  # REGENERATE INTO THE MERGE (TOOL-aPrimedIndex-4): after the mint, because a minted version can
  # itself stale an output that stamps it; folded by the same rewrite, same parents and subject.
  if ! run_regen; then
    git reset -q --hard "$t" >/dev/null 2>&1 || true
    remove_new_untracked "$gfsnap"; rm -f "$gfsnap"
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: the generated outputs this landing owes could not be regenerated (named above). Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  rm -f "$gfsnap"
  if ! write_merge_fold "$R" "$oldb" "$msg"; then
    git reset -q --hard HEAD >/dev/null 2>&1 || true
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: could not commit the minted versions into the merge. Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    return 1
  fi
  # MERGE LOSS (TOOL-aMendedFleet-3): the CONFLICT path's exit shape, so a refused landing leaves the
  # branch exactly where it was. `R..t` holds this merge and every merge the branch carries past R.
  if ! check_merge_losses "$R" "$t"; then
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: landing '$branch' onto $remote/$def at ${R:0:8} would publish a merge that loses a definition one of its parents carried (named above). Nothing was changed: '$branch' is still ${oldb:0:8} and is checked out." >&2
    echo "  Restore it in a new commit on '$branch', or add 'superseded: <name> -> <successor>' to that merge's message, then run --prepare again." >&2
    return 1
  fi
  # COMPARE-AND-SWAP. `git branch -f` would not notice a sibling session moving the branch under
  # this merge; passing the old value refuses instead of silently discarding whatever arrived.
  if ! git update-ref "refs/heads/$branch" "$t" "$oldb" 2>/dev/null; then
    git checkout "$branch" >/dev/null 2>&1 || true
    echo "push-main: '$branch' moved while this merge was being made, so the merge was NOT kept. Re-run --prepare." >&2
    return 1
  fi
  if ! git checkout "$branch" >/dev/null 2>&1; then
    echo "push-main: prepared ${t:0:8} and moved '$branch' to it, but could not check '$branch' back out — HEAD is detached at the merge." >&2
    return 1
  fi
  echo "push-main: prepared ${t:0:8} — first parent ${R:0:8} (the advertised tip) · second parent ${oldb:0:8}"
  return 0
}

# `--land`: push the prepared merge, and only it, as the default branch. Under `verdict.tree` =
# `build-tip` (TOOL-dWitnessedBar-4 S5, F4) `--prepare` pinned the branch tip and made no merge, so
# where HEAD carries no prepared merge onto the advertised tip, `--land` makes it first, through
# `--prepare`'s merge path; on a race the loop comes back here and merges onto the new tip.
cmd_land() {
  local attempt R t rc cls pushed branch taken m moved
  attempt=1
  LAND_ACT=HEAD
  read_verdict_tree
  while [ "$attempt" -le "$max" ]; do
    LAND_SHA=""; LAND_TRIED=""
    # THE TIP, THEN THE TICKET, THEN THE TIP AGAIN (TOOL-aQueuedLanding-1): the take may have waited for
    # another landing, which moved the tip. A landing already held waits for nobody and takes nothing.
    # The queue is asked first, once, for a build that waits for its place must not hold the turn (DEPL-dShippedRelease-12 S6).
    taken=""
    while :; do
      R=$(resolve_tip) || exit 3
      LAND_PRIOR=$R
      read_tip_object "$R" || exit 3
      # A RE-RUN LANDING FINDS ITS SHA ALREADY HELD (TOOL-dWellOiledMachine-60 S6), before any fence or
      # notice is read: no beat, no notice and no push, so the first landing's notice is the only one.
      if [ "$(git rev-parse --verify HEAD)" = "$R" ]; then
        [ "$TICKET_ON" != on ] || [ -n "$taken" ] || read_landing_ticket || :
        TICKET_DROP=1   # the exit drops the ticket only where it is this holder's
        check_push_allow "$R" "$R"
        exit 0
      fi
      check_queue_admission || exit $?
      [ -z "$taken" ] && [ "$TICKET_ON" = on ] || break
      run_ticket_take || exit $?
      taken=1
    done
    if [ "$VERDICT_TREE" = build-tip ] && ! check_prepared_merge "$R" >/dev/null 2>&1; then
      echo "push-main: verdict.tree is build-tip and HEAD carries no merge onto ${R:0:8}, so the landing merge is made now" >&2
      branch=$(check_run_branch) || exit 1
      write_prepared_merge "$branch" "$R" >&2 || exit 1
    fi
    if ! t=$(check_prepared_merge "$R"); then
      [ "$attempt" -gt 1 ] && echo "push-main: $remote/$def moved again between the re-prepare and this attempt." >&2
      # WHAT MOVED THE TIP SINCE THE TICKET WAS TAKEN IGNORED IT (TOOL-aQueuedLanding-1). `renewed` says the
      # ticket is held now, never since when, so the old tip is the one the ticket recorded at its take: the
      # merge may be older, and another build may have landed in its turn between the two. Only where that
      # merge is this branch's own, made on a tip of the default branch.
      m=$(git rev-list --first-parent --min-parents=2 --max-count=1 HEAD 2>/dev/null) || m=""
      if [ "$TICKET_STATE" = renewed ] && [ -n "$m" ] && ! git merge-base --is-ancestor "$m" "$R" 2>/dev/null \
         && git merge-base --is-ancestor "$m^1" "$R" 2>/dev/null; then
        print_ticket_breach "$TICKET_BASE" "$R"
      fi
      exit 1
    fi
    check_carry_set "$R" || exit 1
    # arm-signature: this landing holds a squash (named above). Land its commits as they were made
    check_squash_landing "$R" "$(git rev-parse --verify HEAD)" || exit 1
    # arm-signature: not-local · 1 red
    check_carry_bindings "$R" || exit 1
    check_landing_verdict "$(git rev-parse --verify HEAD)" || exit 1
    # THE FENCE READ, once per attempt and before the verdict files are cleared (TOOL-dPlacedRequest-15
    # S3): a refusal has printed its line and pushes nothing, and the case below exits 1 on it. Then
    # the landing's notice for the sha it will push, beside the fence (TOOL-dWellOiledMachine-60 S3).
    if ! read_fence_line || ! read_notice_line "$(git rev-parse --verify HEAD)"; then
      cls=refused
    else
      # IN THIS WORKTREE'S OWN GIT DIR, which is the one the pre-push hook reads when the push is
      # issued from here. The lander marker below is the one resolved against the COMMON dir; the two
      # files answer different questions and live in different places on purpose. Touched BEFORE the
      # clear and held until the verdict files are read. A claim push from this git dir is not waited
      # on: the hook clears the verdict files only on a default-branch push (TOOL-dPlacedRequest-11).
      touch "$marker"
      # The hook's verdict and the bar it vetted are cleared before every push, as the attended path
      # clears them, so a file an earlier push's hook wrote cannot be read as this one's answer.
      rm -f "$refusal" "$barfile" "$allowfile"
      echo "push-main: gating + pushing ${t:0:8} to $def (attempt $attempt/$max)..." >&2
      # HEAD, never refs/heads/<def>: the local default branch is shared by every build on this node,
      # and publishing it is the defect these flags close. Its output is SHOWN and never read (S2).
      # THE SHA PUSHED, NOT THE PREPARED ONE (TOOL-aPrimedIndex-10): under in-place the close commits its
      # records on the prepared merge, so HEAD is what the hook vets and names in its allow record.
      pushed=$(git rev-parse --verify HEAD)
      LAND_SHA=$pushed
      write_effect_push "HEAD:refs/heads/$def"
      rc=$?; LAND_TRIED=$rc
      if [ "$rc" -eq 0 ]; then
        TICKET_DROP=1   # landed, so every exit below gives the ticket back (TOOL-aQueuedLanding-1)
        add_record_events "refs/heads/$def" "$pushed"   # the landed range's record events (TOOL-dTotalRecall-24 S5)
        check_push_allow "$pushed" "$R" || exit 4
        write_lander_marker || exit 1
        run_post_merge
        cls=landed
      else
        cls=$(derive_push_failure)
        [ "$cls" != unreachable ] || LAND_LOST=1
      fi
    fi
    rm -f "$marker"
    if [ "$cls" = landed ]; then
      echo "push-main: landed $def on $remote." >&2
      exit 0
    fi
    case "$cls" in
      race)
        # RE-PREPARE, rather than merging the new tip INTO the branch. That reconcile makes a merge
        # whose first parent is the old branch tip, which this run own precondition then refuses,
        # and it demotes the commits the remote gained onto a second parent of the default branch
        # first-parent line. Re-preparing keeps the invariant on every attempt, and the merge that
        # was already graded stays an ancestor of what is finally pushed.
        moved="$remote/$def advanced"
        [ "$(git rev-parse -q --verify "refs/remotes/$remote/$def")" != "$R" ] || moved="the landing ticket passed on"
        echo "push-main: push rejected — $moved during the gate; re-preparing onto the new tip and re-gating..." >&2
        print_ticket_breach "$R" "refs/remotes/$remote/$def"
        [ "$VERDICT_TREE" = build-tip ] || cmd_prepare || exit $?
        attempt=$((attempt + 1)) ;;
      refenced)
        # THIS HOLDER'S OWN WRITE MOVED THE LEASE (TOOL-dPlacedRequest-29 S3): the default branch did
        # not move, so the prepared merge stands; the next attempt's fence read fences on the new tip.
        attempt=$((attempt + 1)) ;;
      *)
        # refused, unreachable, unchanged, fenced or unfenced: derive_push_failure has said which,
        # and why; or a fence read refused, which read_fence_line has said.
        exit 1 ;;
    esac
  done
  echo "push-main: $remote/$def is moving faster than the gate ($max attempts exhausted) — land when the fleet is quieter, or coordinate." >&2
  exit 1
}

# `--carry`: the same set `--land` grades, printed and nothing else.
cmd_carry() {
  local R
  R=$(resolve_tip) || exit 3
  # The object is needed to exclude it from the walk. It is USUALLY already here — it is the
  # prepared merge first parent — so this fetches only when it is not, which keeps the one
  # observation this read-only verb is allowed.
  if ! git cat-file -e "$R^{commit}" 2>/dev/null; then
    read_tip_object "$R" || exit 3
  fi
  check_carry_set "$R" || exit 1
  # arm-signature: not-local · 1 red
  check_carry_bindings "$R" || exit 1
  exit 0
}

# `--prepared`: the precondition `--land` applies, asked as a question. One spelling, so the driver
# that gates on it and the lander that enforces it cannot disagree about one landing.
cmd_prepared() {
  local R t
  R=$(resolve_tip) || exit 3
  t=$(check_prepared_merge "$R") || exit 1
  echo "push-main: prepared ${t:0:8} — first parent ${R:0:8} (the advertised tip) · second parent $(git rev-parse "$t^2" | cut -c1-8)"
  exit 0
}

# THE SLUG IS ONE THE SLUG GRAMMAR ADMITS, its BUILD_SLUG_RE, asked before any verb writes a thing.
if [ -n "$SLUG" ]; then
  load_slug_class || exit 2
  [[ $SLUG =~ ^($SLUG_CLASS)$ ]] || {
    echo "push-main: ${MODE:+--$MODE needs }--slug <slug>, a build-folder name the slug grammar admits, ^($SLUG_CLASS)\$: '$SLUG'" >&2
    exit 2; }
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
# THE LANDER IS AN OWNER of what it starts, git, the hook and the bar, so a stopped landing is a
# leftover that can be ended (TOOL-aTetheredBrood-5 S2). The conf test is first: a repository without the
# kit's conf starts no python for it, and a kit that does not resolve says nothing. `owner_py` and
# `owner_kit` are the resolved pair, which run_post_merge hands on. The two read-only modes write nothing.
case "$MODE" in
  carry|prepared) ;;
  *) if [ -f "$top/.process-monitor.conf" ] && got=$(resolve_lander_kit process-monitor tether.py); then
       owner_py=${got%%$'\t'*} owner_kit=$top/${got#*$'\t'}/tether.py
       write_launcher_owner push-main "$owner_py" "$owner_kit"
     fi ;;
esac
case "$MODE" in
  prepare)  cmd_prepare; exit $? ;;
  land)     cmd_land ;;
  carry)    cmd_carry ;;
  prepared) cmd_prepared ;;
  release)  cmd_release ;;
  post-merge) cmd_post_merge ;;
esac

# ---- THE ATTENDED LANDING, from the primary tree with the default branch checked out -------------
# `branch` was read at the top, where the remote is resolved from it (TOOL-aRepatriatedFork-8 S1).
if [ "$branch" != "$def" ]; then
  echo "push-main: on '$branch', not '$def' — land $def from the primary tree on $def." >&2
  exit 2
fi

# A dirty tree makes the reconcile merge refuse to START — NOT a merge conflict; catch it here with
# the real remedy instead of the misleading "reconcile CONFLICT" the merge-failure path would print.
# ONE definition of dirty, spelled identically in .githooks/pre-push, which refuses the same tree
# (TOOL-aRepatriatedFork-8 S3, from adopter ic's ARCH-dWaryGatepost-1). `-uno`, the spelling this used,
# passed a brand-new untracked source file that the bar then certified and the push did not carry.
# `--ignore-submodules=untracked` also refuses a moved submodule pointer and a tracked edit inside a
# submodule, and ignores a submodule's own untracked files, which no commit here can carry.
dirt=$(git status --porcelain --ignore-submodules=untracked 2>/dev/null) || dirt="(git status failed)"
if [ -n "$dirt" ]; then
  echo "push-main: the working tree has uncommitted changes or untracked files — commit, stash or remove them before landing $def:" >&2
  printf '%s\n' "$dirt" | sed 's/^/    /' >&2
  exit 2
fi

LAND_ACT="refs/heads/$def"
read_gov_trailers
pass_para="Pass: none"
[ -z "$GOV_TRAILERS" ] || pass_para="$pass_para"$'\n'"$GOV_TRAILERS"
attempt=1
while [ "$attempt" -le "$max" ]; do
  # THE LANDING TICKET (TOOL-aQueuedLanding-1), before the fetch and until this process exits, whatever its
  # exit: this path makes its merge and lands it in one run, so nothing is left to hold it for. The landing
  # queue is asked first (DEPL-dShippedRelease-12 S6).
  LAND_SHA=""; LAND_TRIED=""
  check_queue_admission || exit $?
  run_ticket_take || exit $?
  TICKET_DROP=1
  git fetch "$remote" "$def" 2>/dev/null || { echo "push-main: 'git fetch $remote $def' failed." >&2; LAND_LOST=1; exit 2; }
  LAND_PRIOR=$(git rev-parse -q --verify "refs/remotes/$remote/$def") || LAND_PRIOR=""
  check_landing_branch || exit 2

  if ! git merge-base --is-ancestor "$remote/$def" HEAD 2>/dev/null; then
    echo "push-main: $remote/$def advanced — reconciling before the gate (attempt $attempt/$max)..." >&2
    if ! git merge --no-ff "$remote/$def" -m "Merge $remote/$def into $def (push-main reconcile)" ${GOV_TRAILERS:+-m "$GOV_TRAILERS"}; then
      git merge --abort
      echo "push-main: reconcile CONFLICT — resolve manually, commit, then re-run push-main. Aborted (no push)." >&2
      exit 1
    fi
  fi

  # MINT, on every attempt (TOOL-aMendedFleet-65 S4): this path has no prepared merge, so the versions
  # this landing owes over the fetched tip are their own commit. `--no-verify` for the reason
  # --prepare uses `commit-tree`; the pre-push bar below grades the commit like every other one it
  # pushes. It touches version carriers, which are product paths, so its SUBJECT names the newest
  # unit the pushed range attributes (TOOL-aRoutedQuill-3 S11) and its `Pass: none` trailer keeps
  # the unattended kit's pass reader from taking the mint for that unit's pass.
  mt=$(git rev-parse --verify "refs/remotes/$remote/$def")
  if ! run_minter "$mt"; then
    git reset -q --hard HEAD >/dev/null 2>&1 || true
    echo "push-main: the kit versions this landing owes could not be minted (named above). Aborted (no push)." >&2
    exit 1
  fi
  write_staged_change; staged=$?
  if [ "$staged" = 2 ]; then
    echo "push-main: could not stage the minted versions. Aborted (no push)." >&2
    exit 1
  fi
  if [ "$staged" = 0 ]; then
    mint_unit=$(read_mint_unit "$mt..HEAD")
    if ! git commit -q --no-verify -m "mint: kit versions onto $remote/$def at ${mt:0:8}${mint_unit:+ for $mint_unit}" -m "$pass_para"; then
      echo "push-main: could not commit the minted versions. Aborted (no push)." >&2
      exit 1
    fi
  fi

  # GOV FIRST, on every attempt, after the mint (TOOL-dSafePassage-8 S4): its own commit, named and
  # trailered as the mint commit is, so the routed-commits leg and the pass reader read it alike. A
  # refusal cleans what the walk created against a snapshot taken before it (TOOL-dSafePassage-25).
  gfsnap=$(mktemp)
  if ! write_untracked_snapshot "$gfsnap"; then
    rm -f "$gfsnap"
    echo "push-main: gov first could not snapshot the untracked files before its walk, so the walk did not run. Aborted (no push)." >&2
    exit 1
  fi
  if ! run_gov_first; then
    git reset -q --hard HEAD >/dev/null 2>&1 || true
    remove_new_untracked "$gfsnap"; rm -f "$gfsnap"
    echo "push-main: the upgrade steps this landing declares did not hold on gov first (named above). Aborted (no push)." >&2
    exit 1
  fi
  rm -f "$gfsnap"
  write_staged_change; staged=$?
  if [ "$staged" = 2 ]; then
    echo "push-main: could not stage gov's receipt of the upgrade steps. Aborted (no push)." >&2
    exit 1
  fi
  if [ "$staged" = 0 ]; then
    gf_unit=$(read_mint_unit "$mt..HEAD")
    if ! git commit -q --no-verify -m "steps: gov first onto $remote/$def at ${mt:0:8}${gf_unit:+ for $gf_unit}" -m "$pass_para"; then
      echo "push-main: could not commit gov's receipt of the upgrade steps. Aborted (no push)." >&2
      exit 1
    fi
  fi

  # REGENERATE, on every attempt, after the mint (TOOL-aPrimedIndex-4): its own commit, named and
  # trailered as the mint commit is, so the routed-commits leg and the pass reader read it alike.
  rgsnap=$(mktemp)
  if ! write_untracked_snapshot "$rgsnap"; then
    rm -f "$rgsnap"
    echo "push-main: the regeneration could not snapshot the untracked files before it ran, so it did not run. Aborted (no push)." >&2
    exit 1
  fi
  if ! run_regen; then
    git reset -q --hard HEAD >/dev/null 2>&1 || true
    remove_new_untracked "$rgsnap"; rm -f "$rgsnap"
    echo "push-main: the generated outputs this landing owes could not be regenerated (named above). Aborted (no push)." >&2
    exit 1
  fi
  rm -f "$rgsnap"
  write_staged_change; staged=$?
  if [ "$staged" = 2 ]; then
    echo "push-main: could not stage the regenerated outputs. Aborted (no push)." >&2
    exit 1
  fi
  if [ "$staged" = 0 ]; then
    regen_unit=$(read_mint_unit "$mt..HEAD")
    if ! git commit -q --no-verify -m "regen: generated outputs onto $remote/$def at ${mt:0:8}${regen_unit:+ for $regen_unit}" -m "$pass_para"; then
      echo "push-main: could not commit the regenerated outputs. Aborted (no push)." >&2
      exit 1
    fi
  fi

  # A RE-RUN LANDING FINDS ITS SHA ALREADY HELD (TOOL-dWellOiledMachine-60 S6), before the fence read:
  # no beat, no notice and no push.
  was=$(git rev-parse -q --verify "refs/remotes/$remote/$def") || was=""
  if [ "$(git rev-parse --verify "refs/heads/$def")" = "$was" ]; then
    check_push_allow "$was" "$was"
    exit 0
  fi
  # As in cmd_land. A remote with no such branch yet has no tip to read a range from (DEPL-dShippedRelease-27 S4).
  # arm-signature: this landing holds a squash (named above). Land its commits as they were made
  [ -z "$was" ] || check_squash_landing "$was" "$(git rev-parse --verify "refs/heads/$def")" || exit 1
  check_landing_verdict "$(git rev-parse --verify "refs/heads/$def")" || exit 1
  # THE FENCE READ under `--slug`, once per attempt and before the clear (TOOL-dPlacedRequest-15 S3,
  # S6); with no slug it reads nothing and the push below is today's. A refusal pushes nothing. Then
  # the landing's notice, beside the fence (TOOL-dWellOiledMachine-60 S3).
  if ! read_fence_line || ! read_notice_line "$(git rev-parse --verify "refs/heads/$def")"; then
    cls=refused
  else
    # The marker first, then the clear; the marker stays until the verdict files have been read. No
    # claim push is waited on (TOOL-dPlacedRequest-11).
    touch "$marker"
    rm -f "$refusal" "$barfile" "$allowfile"
    echo "push-main: gating + pushing $def (attempt $attempt/$max)..." >&2
    # THE PUSH'S OUTPUT IS SHOWN, NEVER READ (S2). It carries the bar's own output, so classifying on
    # its words let any leg that printed `connection` report a red bar as an unreachable remote
    # (TOOL-aHonedRuleset-10), and any leg that printed `rejected` fake a race and re-run the bar.
    # A fenced push names the branch in full, since a second refspec rides beside it.
    pushed=$(git rev-parse --verify "refs/heads/$def")
    was=$(git rev-parse -q --verify "refs/remotes/$remote/$def") || was=""
    LAND_SHA=$pushed   # what the outcome record is keyed by and judged on, as in cmd_land (DEPL-dShippedRelease-150)
    if [ -n "$FENCE_REF" ]; then write_effect_push "refs/heads/$def:refs/heads/$def"; else write_effect_push "$def"; fi
    rc=$?; LAND_TRIED=$rc
    if [ "$rc" -eq 0 ]; then
      add_record_events "refs/heads/$def" "$pushed"   # the landed range's record events (TOOL-dTotalRecall-24 S5)
      check_push_allow "$pushed" "$was" || exit 4
      write_lander_marker || exit 1
      run_post_merge
      cls=landed
    else
      # The hook's verdict first, then a probe, then ancestry: derive_push_failure, shared with --land.
      cls=$(derive_push_failure)
      [ "$cls" != unreachable ] || LAND_LOST=1   # recorded `unreachable`, as in cmd_land (DEPL-dShippedRelease-151)
    fi
  fi
  rm -f "$marker"
  if [ "$cls" = landed ]; then
    echo "push-main: landed $def on $remote." >&2
    exit 0
  fi
  case "$cls" in
    race)
      moved="$remote/$def advanced"
      [ "$(git rev-parse -q --verify "refs/remotes/$remote/$def")" != "$was" ] || moved="the landing ticket passed on"
      echo "push-main: push rejected — $moved during the gate; re-reconciling and re-gating..." >&2
      print_ticket_breach "$was" "refs/remotes/$remote/$def"
      attempt=$((attempt + 1)) ;;
    refenced)
      # TOOL-dPlacedRequest-29 S3: the lease moved under this holder's own write; nothing to reconcile.
      attempt=$((attempt + 1)) ;;
    *)
      exit 1 ;;
  esac
done

echo "push-main: $remote/$def is moving faster than the gate ($max attempts exhausted) — land when the fleet is quieter, or coordinate." >&2
exit 1
