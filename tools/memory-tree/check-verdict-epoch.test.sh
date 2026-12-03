#!/usr/bin/env bash
# Self-test for check-verdict-epoch.sh. Every arm runs in a throwaway repo with a synthetic engine,
# because the arm that matters — "the engine moved and the version did not" — cannot be staged in
# this tree without leaving the merge bar red.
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
check_suite_grant "${0##*/}" "the verdict-epoch self-test leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-verdict-epoch.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# TOOL-aRepatriatedFork-46: this kit's own directory NAME, which every fixture below mirrors.
KIT_NAME="${KIT_REL##*/}"
GATE="$HERE/check-verdict-epoch.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
# Fixture identity and config for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global config.
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t.test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t.test
export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false \
  GIT_CONFIG_KEY_1=commit.gpgsign GIT_CONFIG_VALUE_1=false
fails=0
# THE EXIT CODE IS PART OF THE ASSERTION. The first cut captured `rc` and only printed it, so the
# message and the verdict were never checked together: mutating the gate's FAILED branch from
# `exit 1` to `exit 0` left all ten arms green and printed PASS, while run-gates.sh judges a leg
# purely by its exit status. A gate that has been turned into a printer is exactly the shape this
# repo exists to catch, and this harness could not see it happen to its own gate.
# GATE_PUSH_BASE IS THE ARM'S TO SET, never inherited (TOOL-aMendedFleet-65): it moves the gate's
# base and its verdict, and a suite run under a pre-push bar inherits one naming a gov sha. An arm
# that wants it passes ARM_GPB.
arm() { # label · want-rc · expected-substring · dir · [base]
  local label=$1 wantrc=$2 want=$3 dir=$4 base=${5:-}
  local out rc bad=0
  out=$(cd "$dir" && unset GATE_PUSH_BASE && { [ -z "${ARM_GPB:-}" ] || export GATE_PUSH_BASE=$ARM_GPB; } \
        && bash "$GATE" $base 2>&1); rc=$?
  [ "$rc" = "$wantrc" ] || bad=1
  case "$out" in *"$want"*) ;; *) bad=1 ;; esac
  if [ "$bad" = 0 ]; then printf 'arm ok    %s\n' "$label"; return; fi
  fails=$((fails+1))
  printf 'arm FAIL  %s — wanted rc=%s + %s, got rc=%s\n' "$label" "$wantrc" "$want" "$rc"
  printf '%s\n' "$out" | sed 's/^/      /'
}

engine() { # $1=dir $2=version $3=extra-body-line
  mkdir -p "$1/${PFX}${KIT_NAME}"
  { printf '#!/usr/bin/env bash\n'
    printf 'KIT_MEMORY_TREE_VERSION=%s   # gov:kit memory-tree@%s — engine identity\n' "$2" "$2"
    printf '# a comment line that never changes behaviour\n'
    printf 'echo hygiene\n'
    [ -n "$3" ] && printf '%s\n' "$3"
  } > "$1/${PFX}${KIT_NAME}/check-memory-hygiene.sh"
  # PLAY-dOrderedCharter-16 S5: the gate runs its import walk from the graded tree's kit directory,
  # so every fixture lays the walk beside its engine, as an install does.
  cp "$HERE/import_walk.py" "$1/${PFX}${KIT_NAME}/import_walk.py"
}

commit_engine() { # $1=dir $2=version $3=extra-body-line $4=message
  engine "$1" "$2" "$3"
  ( cd "$1" && git add -A && git commit -qm "$4" --no-verify ) >/dev/null
}

newrepo() { # $1=name -> echoes the dir
  local d="$TMP/$1"
  mkdir -p "$d"
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  printf '%s' "$d"
}

# ---- 1. the defect, reproduced: the engine's behaviour moves, the constant does not ----------------
A=$(newrepo moved); engine "$A" 1.5 ""
( cd "$A" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_A=$(cd "$A" && git rev-parse HEAD)
engine "$A" 1.5 "echo an extra behaviour-bearing line"
( cd "$A" && git add -A && git commit -qm change --no-verify ) >/dev/null
arm 'an engine change with no bump FAILS' 1 'changes KIT_MEMORY_TREE_VERSION (still 1.5)' "$A" "$BASE_A"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fails:-0}" = 0 ] && echo "PASS (${probe_n:-1} assertions)" || echo "FAIL (${probe_n:-1} assertions)"; [ "${fails:-0}" = 0 ] && exit 0; exit 1; fi
arm '...and the remedy names all three files' 1 'kit-dogfood-parity.test.sh --render' "$A" "$BASE_A"

# ---- 1b. THE ENDPOINT HOLE. A bump ANYWHERE in the range used to satisfy this gate, so one early
# ---- bump excused every verdict change after it. These four arms are the whole of
# ---- TOOL-aBatchedTribunal-7 and none of them could exist under the endpoint rule.
H=$(newrepo topo)
commit_engine "$H" 1.5 "" base
BASE_H=$(cd "$H" && git rev-parse HEAD)
commit_engine "$H" 1.6 "echo one" "bump BUNDLED with the change"
arm 'a bump bundled with the change is clean (W == S)' 0 'the version moved 1.5 -> 1.6' "$H" "$BASE_H"
commit_engine "$H" 1.6 "echo one
echo two" "a LATER change with no bump"
arm 'a change AFTER the bump is caught' 1 'verdict-epoch: FAILED — the bump is OLDER than the change it claims to date.' "$H" "$BASE_H"
arm '...and the failure names both commits' 1 'last KIT_MEMORY_TREE_VERSION change' "$H" "$BASE_H"
commit_engine "$H" 1.7 "echo one
echo two" "bump placed AFTER the last change"
arm '...and re-bumping after it clears' 0 'the version moved 1.5 -> 1.7' "$H" "$BASE_H"

# A range that changes the engine and carries NO bump at all is a different message from a
# mis-ordered one — "you never dated this" and "you dated it too early" are different mistakes.
N=$(newrepo nobump)
commit_engine "$N" 1.5 "" base
BASE_N=$(cd "$N" && git rev-parse HEAD)
commit_engine "$N" 1.5 "echo one" "change, no bump anywhere"
arm 'a range with no bump at all says so' 1 'NO' "$N" "$BASE_N"

# A DECOY: the constant's LINE moves, its VALUE does not. `-G` finds the commit; the parent
# comparison must reject it, or a comment reflow on that line would launder every later change.
K=$(newrepo decoy)
commit_engine "$K" 1.5 "" base
BASE_K=$(cd "$K" && git rev-parse HEAD)
commit_engine "$K" 1.5 "echo one" "change, no bump"
( cd "$K" && sed -i 's/# gov:kit memory-tree@1.5/# gov:kit memory-tree@1.5 — engine identity, reworded/' \
    $KIT_REL/check-memory-hygiene.sh && git add -A && git commit -qm "reword the comment ON the constant line" --no-verify ) >/dev/null
arm 'touching the constant LINE without its VALUE is not a bump' 1 'NO' "$K" "$BASE_K"

# A COMMENT-ONLY commit after a correct bump must not re-open the range: W is the newest
# BEHAVIOUR-bearing commit, not the newest touching one.
M=$(newrepo trailing)
commit_engine "$M" 1.5 "" base
BASE_M=$(cd "$M" && git rev-parse HEAD)
commit_engine "$M" 1.6 "echo one" "bump + change"
( cd "$M" && printf '# a trailing comment\n' >> $KIT_REL/check-memory-hygiene.sh \
    && git add -A && git commit -qm "comment only, after the bump" --no-verify ) >/dev/null
arm 'a comment-only commit after the bump does not re-open it' 0 'the version moved 1.5 -> 1.6' "$M" "$BASE_M"

# A DELEGATE change after the bump is caught too — 8 of the 19 verdicts live in those modules, and
# the population is only real if a change there behaves like a change to the shell engine.
P=$(newrepo delegate)
commit_engine "$P" 1.5 "" base
BASE_P=$(cd "$P" && git rev-parse HEAD)
commit_engine "$P" 1.6 "echo one" "bump + change"
( cd "$P" && printf 'print("classify")\n' > $KIT_REL/gotchas.py \
    && git add -A && git commit -qm "a delegate moves after the bump" --no-verify ) >/dev/null
arm 'a DELEGATE change after the bump is caught' 1 'the bump is OLDER than the change' "$P" "$BASE_P"

# ---- 2. the same range with the version bumped is clean ------------------------------------------
B=$(newrepo bumped); engine "$B" 1.5 ""
( cd "$B" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_B=$(cd "$B" && git rev-parse HEAD)
engine "$B" 1.6 "echo an extra behaviour-bearing line"
( cd "$B" && git add -A && git commit -qm bump --no-verify ) >/dev/null
arm 'the same change WITH a bump is clean' 0 'the version moved 1.5 -> 1.6' "$B" "$BASE_B"

# ---- 3. a COMMENT-only change does not demand a bump ----------------------------------------------
# Without this the gate would demand a version bump for editing prose, and the next person would
# start bumping reflexively — which makes the constant meaningless in the other direction.
C=$(newrepo comment); engine "$C" 1.5 ""
( cd "$C" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_C=$(cd "$C" && git rev-parse HEAD)
printf '# one more comment, and a blank line follows\n\n' >> "$C/${PFX}${KIT_NAME}/check-memory-hygiene.sh"
( cd "$C" && git add -A && git commit -qm prose --no-verify ) >/dev/null
arm 'a comment-only change needs no bump' 0 'no behaviour-bearing engine line moved' "$C" "$BASE_C"

# ---- 4. an INDENTED comment counts as a comment; an indented statement does not -------------------
D=$(newrepo indent); engine "$D" 1.5 ""
( cd "$D" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_D=$(cd "$D" && git rev-parse HEAD)
printf '    # an indented comment\n' >> "$D/${PFX}${KIT_NAME}/check-memory-hygiene.sh"
( cd "$D" && git add -A && git commit -qm indented --no-verify ) >/dev/null
arm 'an indented comment is still a comment' 0 'no behaviour-bearing engine line moved' "$D" "$BASE_D"
printf '    echo indented statement\n' >> "$D/${PFX}${KIT_NAME}/check-memory-hygiene.sh"
( cd "$D" && git add -A && git commit -qm stmt --no-verify ) >/dev/null
arm '...and an indented STATEMENT is not' 1 'changes KIT_MEMORY_TREE_VERSION (still 1.5)' "$D" "$BASE_D"

# ---- 5. the misconfigured cases are NAMED, never silently green ----------------------------------
E=$(newrepo noengine)
( cd "$E" && printf 'x\n' > README.md && git add -A && git commit -qm base --no-verify ) >/dev/null
arm 'a missing engine is a named failure' 2 'is missing' "$E"
# A repo with no `main` at all — a fresh clone of a differently-named default, or a detached probe.
# The skip must SAY it skipped: silence here is indistinguishable from "the constant is fine", which
# is the exact failure this gate exists for.
F="$TMP/nomain"; mkdir -p "$F"
( cd "$F" && git init -q --template= -b work . ) >/dev/null 2>&1
engine "$F" 1.5 ""
( cd "$F" && git add -A && git commit -qm base --no-verify ) >/dev/null
arm 'an unresolvable base is a REFUSAL, not a pass' 1 'verdict-epoch: FAILED — no mainline base to compare against, so this gate cannot judge' "$F"
arm 'a bogus base is a named failure' 2 'is not a commit in this repo' "$A" deadbeefdeadbeef

# ---- 5b. THE PUSH BOUNDARY (TOOL-aMendedFleet-65 S7). The lander mints the bump, so a branch owes
# none: off the boundary an undated engine move is `owed at the lander` and exits 0, and with
# GATE_PUSH_BASE set the same tree FAILS as it always did. Then the minted merge's shape — the bump
# made INSIDE a merge onto the base — dates the move, which a `-G` that skips merges never saw.
# Observed RED against the base gate, which failed the first arm and the merge arm alike.
G=$(newrepo boundary); engine "$G" 1.5 ""
( cd "$G" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_G=$(cd "$G" && git rev-parse HEAD)
( cd "$G" && git checkout -qb feat ) >/dev/null 2>&1
commit_engine "$G" 1.5 "echo an unbumped behaviour line" "move, no bump"
arm 'off the push boundary an undated move is owed at the lander, exit 0' 0 'owed at the lander' "$G"
ARM_GPB=$BASE_G arm '...and with GATE_PUSH_BASE set the same move FAILS' 1 'changes KIT_MEMORY_TREE_VERSION (still 1.5)' "$G"
# TOOL-aMendedFleet-111 AC3: an ALL-ZERO GATE_PUSH_BASE, which the hook exports on a push creating the
# default branch, reads as UNSET: the merge-base fallback, so the same move is owed at the lander.
# Observed RED against the base gate, which exited 2 naming the all-zero commit.
ARM_GPB=0000000000000000000000000000000000000000 arm '...and an all-zero GATE_PUSH_BASE reads as unset, owed at the lander' 0 'owed at the lander' "$G"
( cd "$G" && git checkout -q --detach "$BASE_G" && git merge -q --no-ff --no-commit feat ) >/dev/null 2>&1
engine "$G" 1.6 "echo an unbumped behaviour line"
( cd "$G" && git add -A && git commit -qm "merge: minted" --no-verify ) >/dev/null
ARM_GPB=$BASE_G arm '...and a bump minted INTO the merge onto the base dates it' 0 'the version moved 1.5 -> 1.6' "$G"

# ---- 5c. EVERY KIT-VERSION PICKAXE READS MERGES AND PRINTS NO PATCH (TOOL-aMendedFleet-111 AC6). A
# minted version is introduced by a MERGE, which a pickaxe skips without `--diff-merges=first-parent`;
# that option alone prints the merge's patch, which a `tail -1` or a sha loop then reads as a commit.
# Over the tracked scripts of the repository this suite runs in. LIVE: zero hits is a dead probe,
# since this kit's own gate carries one. Staged red by deleting `--no-patch` from the gate's search.
pk=$(cd "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)" && git grep -nE 'log.* -[SG].*KIT_[A-Z_]*_VERSION' -- '*.sh' '*.py' '*.js' 2>/dev/null)
pk_bad=$(printf '%s\n' "$pk" | grep -v -e '^$' | grep -v -e '--no-patch.*--diff-merges=first-parent' -e '--diff-merges=first-parent.*--no-patch')
if [ -z "$pk" ]; then
  fails=$((fails+1)); printf 'arm FAIL  %s\n' 'the kit-version pickaxe scan matched nothing, so it graded nothing (DEAD PROBE)'
elif [ -n "$pk_bad" ]; then
  fails=$((fails+1)); printf 'arm FAIL  %s\n' 'a kit-version pickaxe lacks --no-patch or --diff-merges=first-parent:'
  printf '%s\n' "$pk_bad" | sed 's/^/      /'
else
  printf 'arm ok    %s\n' "every kit-version pickaxe reads merges and prints no patch ($(printf '%s\n' "$pk" | grep -c .) site(s))"
fi

# ---- 5d. A VENDORED ENGINE IS READ AGAINST ITS INSTALL RECEIPT (TOOL-aClassedKnob-3). An adopter's pull
# writes gov's bytes in two commits, the bump FIRST: the topological rule alone reads that as a bump
# older than its change. The control runs before the receipt exists; the receipt then vouches for the
# blob at HEAD; a later local edit and a receipt naming another version each fall back to the rule.
write_receipt() { # $1=dir $2=version -> commits a receipt vouching for every blob of the kit directory at HEAD
  local d="${PFX}${KIT_NAME}"; mkdir -p "$1/.governance"
  ( cd "$1" && git ls-tree -r HEAD -- "$d" ) | awk -F'\t' -v e="$d/check-memory-hygiene.sh" -v v="$2" '
    { split($1, m, " "); ver = ($2 == e) ? "\"version\": \"KIT_MEMORY_TREE_VERSION=" v "   # gov:kit memory-tree@" v "\", " : ""
      rows = rows (NR > 1 ? ", " : "") "{\"path\": \"" $2 "\", \"role\": \"engine\", \"kit\": \"memory-tree\", " ver "\"oid\": \"" m[3] "\", \"gov_oid\": \"" m[3] "\"}" }
    END { printf "{\"schema\": 3, \"files\": [%s]}\n", rows }' > "$1/.governance/install.json"
  ( cd "$1" && git add -A && git commit -qm receipt --no-verify ) >/dev/null
}
V=$(newrepo vendored); commit_engine "$V" 1.5 "" base
BASE_V=$(cd "$V" && git rev-parse HEAD)
commit_engine "$V" 1.6 "" 'pull 1: the constant'
commit_engine "$V" 1.6 "echo gov's engine change" 'pull 2: the engine bytes'
ARM_GPB=$BASE_V arm 'a two-commit pull, bump first, with no receipt FAILS (control)' 1 'the bump is OLDER' "$V"
write_receipt "$V" 1.6
ARM_GPB=$BASE_V arm '...and a receipt vouching for every scanned blob at HEAD reads it clean' 0 "vendored at gov's memory-tree 1.6" "$V"
commit_engine "$V" 1.6 "echo gov's engine change
echo a local edit" 'local edit, no bump'
ARM_GPB=$BASE_V arm '...and a local edit the receipt does not record still FAILS' 1 'the bump is OLDER' "$V"
V2=$(newrepo vendored-mismatch); commit_engine "$V2" 1.5 "" base
BASE_V2=$(cd "$V2" && git rev-parse HEAD)
commit_engine "$V2" 1.6 "" 'pull 1: the constant'
commit_engine "$V2" 1.6 "echo gov's engine change" 'pull 2: the engine bytes'
write_receipt "$V2" 1.5
ARM_GPB=$BASE_V2 arm '...and a receipt naming another version than the constant still FAILS' 1 'the bump is OLDER' "$V2"

# ---- 5e. THE DELEGATES' IMPORT CLOSURE (TOOL-dTrueNorth-25). A module a delegate hands off to was
# missing from DELEGATES four times, so its change moved a verdict while this gate printed `clean`.
# The first fixture is H3's shape: `asbuilt_view.py` imports `deviation_join.py`'s reader, the
# closure line counts both, and an edit of that reader with no bump FAILS naming it. The second
# fixture's `design_lib.py` imports a sibling the list omits, inside a function, so a walk of the
# module level alone misses it; then the same file does not parse. The base gate, whose list lacked
# `deviation_join.py` and which walked no import, exits 0 clean on every one of them.
J=$(newrepo closure)
engine "$J" 1.5 ""
printf 'def render(root):\n    from deviation_join import read_record\n    return read_record(root)\n' > "$J/$KIT_REL/asbuilt_view.py"
printf 'def read_record(path):\n    return path\n' > "$J/$KIT_REL/deviation_join.py"
# TOOL-dTrueNorth-31 S13: a scanned file that is no sibling, the checker DELEGATES folds
# `../check-spec-tokens.py` to at the tool root, is counted apart from the two siblings; red against
# the label that counted every scanned file a sibling, which read 3.
printf 'X = 1\n' > "$J/${PFX}check-spec-tokens.py"
( cd "$J" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_J=$(cd "$J" && git rev-parse HEAD)
arm 'a delegate list holding every sibling its delegates import prints the closure line, the non-sibling counted apart (control)' 0 "the delegates' import closure is 3 sibling module(s) and 1 other scanned file(s), every sibling in DELEGATES" "$J" "$BASE_J"
printf 'def read_record(path):\n    return path.strip()\n' > "$J/$KIT_REL/deviation_join.py"
( cd "$J" && git add -A && git commit -qm "the record reader moves, no bump" --no-verify ) >/dev/null
arm '...and an edit of deviation_join.py with no bump FAILS naming it' 1 "moved: $KIT_REL/deviation_join.py" "$J" "$BASE_J"
Q=$(newrepo outgrown)
engine "$Q" 1.5 ""
printf 'def load():\n    import newmod\n    return newmod\n' > "$Q/$KIT_REL/design_lib.py"
printf 'X = 1\n' > "$Q/$KIT_REL/newmod.py"
( cd "$Q" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_Q=$(cd "$Q" && git rev-parse HEAD)
arm 'a sibling a delegate imports and DELEGATES omits exits 2 naming both' 2 "$KIT_REL/newmod.py is imported by $KIT_REL/design_lib.py and is not in DELEGATES" "$Q" "$BASE_Q"
printf 'def load(:\n    import newmod\n' > "$Q/$KIT_REL/design_lib.py"
arm '...and a delegate that does not parse exits 2 naming it' 2 "$KIT_REL/design_lib.py does not parse, so its imports were not read" "$Q" "$BASE_Q"

# ---- 5f. THE GRAMMAR IS A DELEGATE (PLAY-dOrderedCharter-18). The id grammar moved out of the recall
# kit into this kit's `id_grammar.py`, so its change dates a verdict the way any delegate's does: a
# behaviour-bearing edit with the constant unmoved FAILS naming it. Then the same tree is graded by a
# copy of this gate whose DELEGATES drops `${_kit}id_grammar.py`, and the import-closure walk exits 2
# naming it and the delegate that imports it. The copy sits beside the gate, where its own-directory
# derivation reads the same kit prefix, and is removed by the EXIT trap. The gate before the move,
# which scanned the grammar only through a resolved recall kit, exits 0 clean on the first fixture.
GR=$(newrepo grammar)
engine "$GR" 1.5 ""
printf 'def grammar(root):\n    import id_grammar\n    return id_grammar.grammar_for(root)\n' > "$GR/$KIT_REL/corpus_ids.py"
printf 'ERAS = ("flat",)\n' > "$GR/$KIT_REL/id_grammar.py"
( cd "$GR" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_GR=$(cd "$GR" && git rev-parse HEAD)
printf 'ERAS = ("flat", "session")\n' > "$GR/$KIT_REL/id_grammar.py"
( cd "$GR" && git add -A && git commit -qm "the grammar widens an era, no bump" --no-verify ) >/dev/null
arm 'an id_grammar.py edit with no bump FAILS naming it' 1 "moved: $KIT_REL/id_grammar.py" "$GR" "$BASE_GR"
MUT="$HERE/check-verdict-epoch.mut$$.sh"
trap 'rm -rf "$TMP" "$MUT"' EXIT
sed 's/ \${_kit}id_grammar\.py / /' "$GATE" > "$MUT"
if grep -q '{_kit}id_grammar\.py' "$MUT"; then
  fails=$((fails+1)); printf 'arm FAIL  %s\n' 'the DELEGATES-drop plant did not remove id_grammar.py from the gate copy'
else
  GATE_SAVED=$GATE; GATE=$MUT
  arm '...and a gate whose DELEGATES drops id_grammar.py exits 2 naming it and its importer' 2 "$KIT_REL/id_grammar.py is imported by $KIT_REL/corpus_ids.py and is not in DELEGATES" "$GR" "$BASE_GR"
  GATE=$GATE_SAVED
fi
rm -f "$MUT"

# ---- 5g. THE WALK IS LIFTED, ITS READING KEPT (PLAY-dOrderedCharter-16 S5). The closure moved into
# `import_walk.py`, which the layer check shares and which also yields `dynamic` loads; this gate
# keeps its static reading. A delegate reaching one sibling through a nested `from` import and
# another module only through `importlib.import_module` prints the closure line the inline walk
# printed, the dynamic load counted nowhere. Red against a walk that counts dynamic rows, which
# exits 2 naming `newmod.py`.
L=$(newrepo lifted)
engine "$L" 1.5 ""
printf 'import importlib\ndef render(root):\n    from deviation_join import read_record\n    return read_record(root), importlib.import_module("newmod")\n' > "$L/$KIT_REL/design_lib.py"
printf 'def read_record(path):\n    return path\n' > "$L/$KIT_REL/deviation_join.py"
printf 'X = 1\n' > "$L/$KIT_REL/newmod.py"
printf 'X = 1\n' > "$L/${PFX}check-spec-tokens.py"
( cd "$L" && git add -A && git commit -qm base --no-verify ) >/dev/null
BASE_L=$(cd "$L" && git rev-parse HEAD)
arm 'the lifted walk prints the inline walk'"'"'s closure line, a dynamic load no sibling' 0 "the delegates' import closure is 3 sibling module(s) and 1 other scanned file(s), every sibling in DELEGATES" "$L" "$BASE_L"

# ---- 6. this repo, right now --------------------------------------------------------------------
# The live tree must be clean, and it must be clean because the constant MOVED — not because nothing
# changed. Asserting the message discriminates the two.
# `verdict-epoch:` prefixes EVERY message this gate emits, failures included — an early cut asserted
# that and could not fail while its own comment claimed it discriminated. `clean —` appears on the
# two passing messages and on NEITHER failure, so it separates the verdicts.
#
# It cannot demand a specific clean REASON: which of the two holds depends on whether this branch
# currently carries an engine change, and both are correct answers. The arms above pin each reason to
# a fixture where only one of them can be right.
#
# OFF THE PUSH BOUNDARY a branch carrying an undated engine move is `owed at the lander`, exit 0
# (TOOL-aMendedFleet-65 S7), which is the third correct answer here; `clean —` or that phrase, and
# never a FAILED, is what this arm accepts.
live=$(cd "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)" && unset GATE_PUSH_BASE && bash "$GATE" 2>&1); lrc=$?
case "$lrc:$live" in
  0:*"clean —"*|0:*"owed at the lander"*) printf 'arm ok    %s\n' 'the live tree passes, and says so as a clean or owed verdict' ;;
  *) fails=$((fails+1)); printf 'arm FAIL  %s — got rc=%s\n' 'the live tree passes' "$lrc"
     printf '%s\n' "$live" | sed 's/^/      /' ;;
esac

if [ "$fails" = 0 ]; then echo "PASS — check-verdict-epoch: all arms held"; exit 0; fi
echo "FAIL — $fails arm(s) failed"
exit 1
