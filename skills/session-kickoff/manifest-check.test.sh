#!/usr/bin/env bash
# Runnable scenario suite for manifest-check.sh (spec: the manifest-ratchet design record).
# Run: bash skills/session-kickoff/manifest-check.test.sh    (exit 0 = all pass)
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
check_suite_grant "${0##*/}" "the manifest-check self-test leg"
unset CLAUDECODE
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null   # a runner's core.hooksPath/init.templateDir must not reach the throwaway repos
CHECK="$(cd "$(dirname "$0")" && pwd)/manifest-check.sh"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/mfcheck.XXXXXX")
# FORWARD SLASHES (TOOL-dPlacedRequest-99 S1): MSYS `mktemp` keeps an inherited backslashed TMPDIR, and
# every card-store plant reds on a backslashed path, an awk escape warning on each read.
if command -v cygpath >/dev/null 2>&1; then TMP=$(cygpath -m "$TMP"); fi
# render_path_entry <dir> — that directory as one PATH entry, in the POSIX spelling: the mixed form above
# carries a drive colon, which splits PATH, and the stub behind it is never found (TOOL-dSteadyHold-8 S1).
render_path_entry() { if command -v cygpath >/dev/null 2>&1; then cygpath -u "$1"; else printf '%s\n' "$1"; fi; }
trap 'rm -rf "$TMP"' EXIT
pass=0; fail=0
# NO SESSION VERSION LEAKS INTO A CARD WRITE (TOOL-aSparedSpawn-11 S6). Every `--card --write` derives
# the `cli —` cell, and under a Claude Code session `AI_AGENT` names a version, so each write started
# the REAL `claude --version`, about a second apiece. Only the `cli —` block below asks that question,
# and it sets and restores AI_AGENT itself. Whether the runner set one is kept, because the arm that
# proves the unset can red only where there was something to unset.
mf_aa_launched=${AI_AGENT+1}
unset AI_AGENT
echo 0 > "$TMP/.now"   # file-backed fake clock — stamp_line runs in subshells, so a plain
                       # variable would never advance and same-anchor re-stamps would no-op

# run <name> <repo> <want_exit> <want_grep|-> [args...]
run() {
  local name=$1 repo=$2 want=$3 pat=$4; shift 4
  local out got
  out=$(cd "$repo" && bash "$CHECK" "$@" 2>&1); got=$?
  if [ "$got" != "$want" ]; then
    echo "FAIL $name (exit $got, want $want)"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  if printf '%s' "$out" | grep -q 'fatal:'; then   # the no-raw-fatal contract holds on EVERY path
    echo "FAIL $name (raw git fatal leaked)"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  if [ "$pat" != "-" ] && ! printf '%s' "$out" | grep -qF "$pat"; then
    echo "FAIL $name (output lacks '$pat')"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  if [ "$pat" = "-" ] && printf '%s' "$out" | grep -vE '^(WARN:|NOTE:)' | grep -q .; then
    echo "FAIL $name (green run not silent-clean)"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  echo "ok   $name"; pass=$((pass+1))
}

# runm <name> <repo> <want_exit> <pat>... — one invocation, many signatures. `run` takes a single
# pattern, and check 2's missing-key branches are three independent `||` statements over one block:
# they all fire on the same fixture, so re-running it once per pattern would triple the git work to
# assert what one run already emitted.
runm() {
  local name=$1 repo=$2 want=$3; shift 3
  local out got pt bad=0
  out=$(cd "$repo" && bash "$CHECK" 2>&1); got=$?
  if [ "$got" != "$want" ]; then
    echo "FAIL $name (exit $got, want $want)"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  if printf '%s' "$out" | grep -q 'fatal:'; then
    echo "FAIL $name (raw git fatal leaked)"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return
  fi
  for pt in "$@"; do
    printf '%s' "$out" | grep -qF "$pt" || { echo "FAIL $name (output lacks '$pt')"; bad=1; }
  done
  if [ "$bad" = 1 ]; then printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); return; fi
  echo "ok   $name"; pass=$((pass+1))
}

# Every mkrepo starts from a byte-identical base repo — so build it ONCE and copy per case,
# turning 36 `git init`+config+commit chains into 1. The suite's whole cost was repo
# construction (~3m of git process spawns on Windows); cp -r of a single-commit repo with no
# remotes/worktrees/alternates carries no absolute paths, so the copies are fully independent.
TEMPLATE="$TMP/.template"; mkdir -p "$TEMPLATE/docs"
git -C "$TEMPLATE" init -q -b main
git -C "$TEMPLATE" config user.email t@test; git -C "$TEMPLATE" config user.name t; git -C "$TEMPLATE" config commit.gpgsign false
git -C "$TEMPLATE" config core.autocrlf false
printf 'all:\n\ttrue\n' > "$TEMPLATE/Makefile"; echo gov > "$TEMPLATE/docs/GOV.md"
git -C "$TEMPLATE" add -A; git -C "$TEMPLATE" commit -qm base
# write_card_store <tree> — the card's store in that tree (TOOL-dWellOiledMachine-38): the engine stores a session
# card through the runtime kit's session_binding.py, which it finds at <tree>/<home>, so the tree gets that writer
# and the modules it imports, excluded from git so no status or tracked-file count moves. Derived, never spelled.
MC_RT=$(cd "${CHECK%/*}" && git ls-files --full-name -- ':/*/session_binding.py' 2>/dev/null | head -1); MC_RT=${MC_RT%/*}
MC_RT_ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "${CHECK%/*}" rev-parse --show-toplevel)
write_card_store() {
  local m d="$1/${MC_RT##*/}"
  mkdir -p "$d" && for m in session_binding journal launch locks; do cp "$MC_RT_ROOT/$MC_RT/$m.py" "$d/" || return 1; done
  mkdir -p "$(git -C "$1" rev-parse --path-format=absolute --git-common-dir)/info" \
    && printf '/%s/\n' "${MC_RT##*/}" >> "$(git -C "$1" rev-parse --path-format=absolute --git-common-dir)/info/exclude"
}
[ -n "$MC_RT" ] && write_card_store "$TEMPLATE" \
  || { echo "FAIL the base repo has no card store: no runtime kit session_binding.py is tracked beside $CHECK"; fail=$((fail+1)); }
mkrepo() { R="$TMP/$1"; cp -r "$TEMPLATE" "$R"; }   # $1=name → sets R; a copy of the base repo (Makefile watch + docs/GOV.md anchor)

stamp_line() {
  local n; n=$(( $(cat "$TMP/.now") + 1 )); echo "$n" > "$TMP/.now"
  printf 'last-audit: 2026-07-12T12:%02d:%02d+00:00 @ %s' $((n/60)) $((n%60)) "$1"
}

# The sealed region every fixture manifest carries, taken from the checker's own verb so the fixture
# cannot drift from the constant again (KICK-aOrientedCast-1 S7). An arm that needs another region
# sets TASK_REGION for its write_manifest call and restores it after.
TASK_SKELETON_OUT=$(bash "$CHECK" --task-skeleton)
TASK_REGION=$TASK_SKELETON_OUT
write_manifest() { # $1=repo $2=sha $3=watch $4=vpaths [$5=marker] [$6=extra-body] [$7=last-body-change] [$8=extra audit-block line]
  local marker="${5:-kickoff-manifest: v1.5}"
  # The FIRST location `--locations` prints. The repo-root spelling this helper used to write is no
  # longer a discovery location, and most cases here call the checker with no path argument.
  mkdir -p "$1/memory/guides"
  cat > "$1/memory/guides/SESSION-KICKOFF.md" <<EOF
# Kickoff manifest — test
<!-- $marker · test instance -->
<!-- manifest-audit
$(stamp_line "$2")
watch: $3
verify-paths: $4
last-body-change: ${7:-$2}
${8:-}
-->
## §A
$TASK_REGION
## §B
gate fence:
\`\`\`bash
make all
\`\`\`
${6:-}
EOF
}

restamp() { # $1=repo $2=sha — rewrite the last-audit line (datetime always advances)
  local nl; nl=$(stamp_line "$2")
  sed -i "s|^last-audit: .*|$nl|" "$1/memory/guides/SESSION-KICKOFF.md"
}

commit_all() { git -C "$1" add -A; git -C "$1" commit -qm "$2"; }
head_sha() { git -C "$1" rev-parse HEAD; }

# ---- 1 clean pass -------------------------------------------------------
mkrepo clean
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "clean pass → 0, silent" "$R" 0 -
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

# ---- 2 surviving placeholder → C1 --------------------------------------
mkrepo c1
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "{{GATE_COMMANDS}}"
commit_all "$R" manifest
run "surviving {{PLACEHOLDER}} → C1" "$R" 1 "unfilled {{PLACEHOLDER}} survives in"

# ---- 3 Actions/Go-template braces are NOT placeholders ------------------
mkrepo c1ok
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" 'echo ${{ secrets.X }} && docker inspect --format {{.State.Status}} c'
commit_all "$R" manifest
run "\${{ secrets }} / {{.Go}} in fence → 0" "$R" 0 -

# ---- 4 missing block (v1.1 marker) → C2 ---------------------------------
mkrepo noblock
mkdir -p "$R/memory/guides"; cat > "$R/memory/guides/SESSION-KICKOFF.md" <<'EOF'
# manifest
<!-- kickoff-manifest: v1.1 · test -->
body only
EOF
commit_all "$R" manifest
run "missing audit block → C2" "$R" 1 "no manifest-audit block in"

# ---- 5 empty watch value → C2 -------------------------------------------
mkrepo emptywatch
write_manifest "$R" "$(head_sha "$R")" " ; " "docs/GOV.md"
commit_all "$R" manifest
run "empty watch value → C2" "$R" 1 "watch: holds no usable pathspec after splitting — list the gate-defining pathspecs (a missing watch silently disables the drift check)."

# ---- 6 bogus sha → C3 unknown -------------------------------------------
mkrepo bogus
write_manifest "$R" "0123456789abcdef0123456789abcdef01234567" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "bogus sha → C3 unknown" "$R" 1 "is unknown to this repo — the stamp is foreign or predates a history rewrite; re-verify §B, then re-stamp last-audit '<ISO datetime> @ <sha>' with"

# ---- 7 valid-but-non-ancestor sha → C3 second remedy --------------------
mkrepo nonanc
git -C "$R" checkout -qb side; echo s > "$R/side.txt"; commit_all "$R" side; SIDE=$(head_sha "$R")
git -C "$R" checkout -q main
write_manifest "$R" "$SIDE" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "non-ancestor sha → C3 rewrite remedy" "$R" 1 "is not an ancestor of HEAD — history was rewritten or the stamp was squash-merged; re-verify §B, then re-stamp last-audit '<ISO datetime> @ <sha>' with"

# ---- 8 dead verify-path → C4 --------------------------------------------
mkrepo deadvp
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GONE.md"
commit_all "$R" manifest
run "dead verify-path → C4" "$R" 1 "' is not tracked content — the tree restructured or the anchor is dead; fix the path (or the §B pointer it anchors)."

# ---- 9 untracked file at verify-path → C4 -------------------------------
mkrepo untrackvp
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/LOCAL.md"
commit_all "$R" manifest
echo local > "$R/docs/LOCAL.md"   # exists on disk, never tracked
run "untracked verify-path → C4" "$R" 1 "is not tracked content"

# ---- 10 watch commit without re-stamp → C5 ------------------------------
mkrepo drift
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nx:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "watch drift"
run "watch commit, no re-stamp → C5" "$R" 1 "watched files changed since last-audit with no re-stamp at/after the change"

# ---- 11 bundled watch+re-stamp commit → 0 (W==S reflexive) --------------
mkrepo bundle
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\ny:\n\ttrue\n' > "$R/Makefile"
restamp "$R" "$(head_sha "$R")"          # stamps the PARENT sha — the one-commit remedy
commit_all "$R" "bundle: drift + re-stamp"
run "bundled drift+re-stamp → 0" "$R" 0 -

# ---- 12 follow-up re-stamp (frozen anchor, datetime moves) → 0 ----------
mkrepo followup
ANCHOR=$(head_sha "$R")
write_manifest "$R" "$ANCHOR" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nz:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "watch drift"
restamp "$R" "$ANCHOR"                    # same anchor sha, new datetime — must still commit
commit_all "$R" "follow-up re-stamp"
run "follow-up re-stamp, frozen anchor → 0" "$R" 0 -

# ---- 13 cross-mode pair: staged bundle → C5s green, then full C5 green --
mkrepo xmode
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nw:\n\ttrue\n' > "$R/Makefile"
restamp "$R" "$(head_sha "$R")"
git -C "$R" add -A
run "cross-mode: staged bundle → C5s green" "$R" 0 - --staged
commit_all "$R" "bundle"
run "cross-mode: same commit → full C5 green" "$R" 0 -

# ---- 14 true-merge laundering probe → RED, then post-merge re-stamp → 0 -
mkrepo laundering
ANCHOR=$(head_sha "$R")
write_manifest "$R" "$ANCHOR" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
git -C "$R" checkout -qb feat
printf 'all:\n\ttrue\nfeat:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "unaudited drift on feat"
git -C "$R" checkout -q main
restamp "$R" "$ANCHOR"; commit_all "$R" "independent mainline re-stamp"   # pre-merge stamp
git -C "$R" merge -q --no-ff --no-edit feat
run "true-merge laundering → C5 RED" "$R" 1 "check 5 FAILED"
restamp "$R" "$(head_sha "$R")"; commit_all "$R" "post-merge fresh audit"
run "post-merge re-stamp → 0" "$R" 0 -

# ---- 15 no-remote squash-merge with merge-base stamp → 0 ----------------
mkrepo squash
MAIN0=$(head_sha "$R")
write_manifest "$R" "$MAIN0" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
MB=$(head_sha "$R")                       # branch point = merge-base vs main
git -C "$R" checkout -qb work
printf 'all:\n\ttrue\nsq:\n\ttrue\n' > "$R/Makefile"
restamp "$R" "$MB"                        # §2 stamp rule: merge-base, not branch HEAD
commit_all "$R" "bundle on branch"
git -C "$R" checkout -q main
git -C "$R" merge -q --squash work >/dev/null
git -C "$R" commit -qm "squashed landing"
run "no-remote squash landing → 0 (C3+C5 hold)" "$R" 0 -

# ---- 16 merged orphan-root watch history → clean fail, no raw fatal -----
mkrepo orphan
write_manifest "$R" "$(head_sha "$R")" "Makefile; vendor/" "docs/GOV.md"
mkdir -p "$R/vendor"; echo t > "$R/vendor/seed.txt"   # keeps the vendor/ watch pathspec alive (C6)
commit_all "$R" manifest
git -C "$R" checkout -q --orphan lonely
git -C "$R" rm -qrf . >/dev/null 2>&1
mkdir -p "$R/vendor"; echo o > "$R/vendor/orphan.txt"   # watched path, no overlap with main
git -C "$R" add -A; git -C "$R" commit -qm "orphan root touching watch"
git -C "$R" checkout -q main
git -C "$R" merge -q --no-edit --allow-unrelated-histories lonely
run "merged orphan watch root → clean C5 red (no fatal)" "$R" 1 "check 5 FAILED"

# ---- 17 staged watch without staged stamp → C5s -------------------------
mkrepo stagedbad
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nsb:\n\ttrue\n' > "$R/Makefile"; git -C "$R" add Makefile
run "staged watch, no staged stamp → C5s" "$R" 1 "staged changes touch watched files" --staged

# ---- 18 staged watch + unrelated manifest edit → C5s --------------------
mkrepo stagedside
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nss:\n\ttrue\n' > "$R/Makefile"
printf '\nunrelated trap note\n' >> "$R/SESSION-KICKOFF.md"     # manifest edit, stamp untouched
git -C "$R" add -A
run "staged watch + unrelated manifest edit → C5s" "$R" 1 "check 5 FAILED" --staged

# >>> version-only arms
# ---- KICK-aFullMint-2: a change that moved version markers alone owes no stamp, in C5 and in C5s. Each red arm
# moves the markers too, so it reds on the one thing beside them.
write_markers() { # repo · number -> both watched marker files at that number, every other byte the same
  printf '#!/bin/sh\nKIT_X="%s"   # gov:kit x@%s of 3 kits\necho body\n' "$2" "$2" > "$1/kit.sh"
  printf '<!-- gov:kit x@%s -->\n# doc\nbody\n' "$2" > "$1/doc.md"
}
mkrepo .markers; VO_BASE=$R
write_markers "$R" 1.4; mkdir -p "$R/watched"; echo a > "$R/watched/a.txt"; echo b > "$R/watched/b.txt"
echo 'A=1.4 # gov:kit x@1.4 gov:kit y@1.7' > "$R/watched/pair.sh"; commit_all "$R" "kit at 1.4"
write_manifest "$R" "$(head_sha "$R")" "kit.sh; doc.md; watched/" "docs/GOV.md"; commit_all "$R" manifest
write_marker_repo() { R="$TMP/$1"; cp -r "$VO_BASE" "$R"; } # name -> R, a copy of the base above, stamped at 1.4
C5_RED="check 5 FAILED"

write_marker_repo vo-alone
write_markers "$R" 1.5; commit_all "$R" "version commit"
run "markers alone moved → 0, no stamp owed" "$R" 0 -

for vo_case in other-line other-text other-number uneven-value other-id cr newline line-added file-added file-removed mode; do
  write_marker_repo "vo-$vo_case"
  write_markers "$R" 1.5
  case $vo_case in
    other-line)   sed -i 's/^echo body/echo other/' "$R/kit.sh" ;;
    other-text)   sed -i 's/of 3 kits/of 3 parts/' "$R/kit.sh" ;;
    other-number) sed -i 's/of 3 kits/of 4 kits/' "$R/kit.sh" ;;
    uneven-value) sed -i 's/^KIT_X="1\.5"/KIT_X="1.6"/' "$R/kit.sh" ;;
    other-id)     sed -i 's/gov:kit x@/gov:kit y@/' "$R/kit.sh" ;;
    cr)           sed -i 's/of 3 kits$/&\r/' "$R/kit.sh" ;;
    newline)      printf '<!-- gov:kit x@1.5 -->\n# doc\nbody' > "$R/doc.md" ;;
    line-added)   echo more >> "$R/kit.sh" ;;
    file-added)   echo c > "$R/watched/c.txt" ;;
    file-removed) rm "$R/watched/b.txt" ;;
    mode)         chmod +x "$R/kit.sh"; git -C "$R" add kit.sh; git -C "$R" update-index --chmod=+x kit.sh ;;
  esac
  commit_all "$R" "version commit and $vo_case"
  run "markers moved beside $vo_case → C5" "$R" 1 "$C5_RED"
done

# Two markers on one line at different numbers: each masked number stays tied to its own marker's id.
write_marker_repo vo-pair
echo 'A=1.5 # gov:kit x@1.5 gov:kit y@1.8' > "$R/watched/pair.sh"; commit_all "$R" "version commit of both kits"
run "two markers on one line moved, the constant with its own → 0" "$R" 0 -
write_marker_repo vo-pair-crossed
echo 'A=1.8 # gov:kit x@1.5 gov:kit y@1.8' > "$R/watched/pair.sh"; commit_all "$R" "the constant takes the other kit's number"
run "two markers on one line, the constant moved to the other's number → C5" "$R" 1 "$C5_RED"

write_marker_repo vo-below
echo more >> "$R/doc.md"; commit_all "$R" "real change"
write_markers "$R" 1.5; echo more >> "$R/doc.md"; commit_all "$R" "version commit"
run "a real change below a version commit → C5" "$R" 1 "$C5_RED"

write_marker_repo vo-between
echo more >> "$R/doc.md"; commit_all "$R" "real change"
restamp "$R" "$(head_sha "$R")"; commit_all "$R" "stamp"
write_markers "$R" 1.5; echo more >> "$R/doc.md"; commit_all "$R" "version commit"
run "a stamp between the real change and the version commit → 0" "$R" 0 -

# The merges. `side` holds a real watched change with its own stamp, or none; the merge folds the raised versions.
write_marker_repo vo-merge1
git -C "$R" checkout -qb side; echo s > "$R/side.txt"; commit_all "$R" "unwatched side work"
git -C "$R" checkout -q main; echo m > "$R/main.txt"; commit_all "$R" "unwatched main work"
git -C "$R" merge -q --no-ff --no-commit side; write_markers "$R" 1.5; commit_all "$R" "prepared merge"
run "a merge that folded the versions, against its first parent → 0" "$R" 0 -

for vo_case in clean watched; do
  write_marker_repo "vo-merge2-$vo_case"
  git -C "$R" checkout -qb side; echo more >> "$R/doc.md"; restamp "$R" "$(head_sha "$R")"; commit_all "$R" "audited watched change"
  git -C "$R" checkout -q main; echo m > "$R/main.txt"; commit_all "$R" "unwatched main work"
  git -C "$R" merge -q --no-ff --no-commit side; write_markers "$R" 1.5; echo more >> "$R/doc.md"
  if [ "$vo_case" = clean ]; then
    commit_all "$R" "prepared merge"
    run "a merge that folded the versions, against its second parent → 0" "$R" 0 -
  else
    sed -i 's/^echo body/echo other/' "$R/kit.sh"; commit_all "$R" "prepared merge and a watched line"
    run "a merge that folded the versions and moved a watched line → C5" "$R" 1 "$C5_RED"
  fi
done

write_marker_repo vo-both
git -C "$R" checkout -qb side; echo more >> "$R/doc.md"; restamp "$R" "$(head_sha "$R")"; commit_all "$R" "audited change of doc.md"
git -C "$R" checkout -q main; echo 'echo main' >> "$R/kit.sh"; commit_all "$R" "watched change of kit.sh"
git -C "$R" merge -q --no-ff --no-commit side
sed -i 's/1\.4/1.5/g' "$R/kit.sh" "$R/doc.md"; commit_all "$R" "prepared merge of both"
run "a merge that joins a watched change of each side → C5" "$R" 1 "$C5_RED"

# Both sides raised the markers, and the merge raised them again: neither side holds content the merge left out.
write_marker_repo vo-merge-markers
git -C "$R" checkout -qb side; write_markers "$R" 1.5; commit_all "$R" "version commit of the side"
git -C "$R" checkout -q main; write_markers "$R" 1.5; echo m > "$R/main.txt"; commit_all "$R" "version commit of main"
git -C "$R" merge -q --no-ff --no-commit side; write_markers "$R" 1.6; commit_all "$R" "prepared merge"
run "a merge whose other side moved version markers alone → 0" "$R" 0 -

# `old` forks below the audited change, so the merge that keeps its files drops that change, wherever the stamp
# stands: in a commit of its own, or bundled with the change, when it names the fork. A commit of `old`'s own,
# which touches nothing watched, makes `old` no ancestor of the commit the stamp names. Where `old` raises its
# markers in that commit, the merge equals `old` and git leaves it out of the path walk.
for vo_case in stamp-fork stamp-past stamp-raised bundled-fork bundled-past; do
  write_marker_repo "vo-dropped-$vo_case"
  git -C "$R" branch old; echo more >> "$R/doc.md"
  case $vo_case in
    stamp-*) commit_all "$R" "watched change"; restamp "$R" "$(head_sha "$R")"; commit_all "$R" "stamp over it" ;;
    *)       restamp "$R" "$(head_sha "$R")"; commit_all "$R" "watched change with its stamp" ;;
  esac
  git -C "$R" checkout -q old
  case $vo_case in
    *-past)   echo o > "$R/old.txt"; commit_all "$R" "unwatched old work" ;;
    *-raised) write_markers "$R" 1.5; commit_all "$R" "version commit of old" ;;
  esac
  git -C "$R" merge -q --no-ff --no-commit main; write_markers "$R" 1.5; commit_all "$R" "merge that keeps the old files"
  run "a merge back to files below the audited change, $vo_case → C5" "$R" 1 "$C5_RED"
done

# Which stamp vouches: the one HEAD carries, never the newest by date. `old` holds a stamp of its own that is newer
# than main's, or none, or main's picked without the change it names, which --ancestry-path leaves out. Each merge takes
# main's manifest and keeps the old files, with the markers raised or, in the last three, with no marker moved.
VO_MF=memory/guides/SESSION-KICKOFF.md
for vo_case in newer-stamp-raised newer-stamp no-stamp picked-stamp; do
  write_marker_repo "vo-other-$vo_case"
  git -C "$R" branch old; echo more >> "$R/doc.md"; commit_all "$R" "watched change"
  restamp "$R" "$(head_sha "$R")"; commit_all "$R" "stamp over it"
  git -C "$R" checkout -q old
  case $vo_case in
    newer-*)  restamp "$R" "$(head_sha "$R")"; GIT_COMMITTER_DATE="2030-01-01T00:00:00 +0000" commit_all "$R" "stamp of old" ;;
    no-stamp) echo o > "$R/old.txt"; commit_all "$R" "unwatched old work" ;;
    picked-*) GIT_COMMITTER_DATE="2030-01-01T00:00:00 +0000" git -C "$R" cherry-pick main >/dev/null 2>&1 ;;
  esac
  git -C "$R" merge -q --no-ff --no-commit main >/dev/null 2>&1; git -C "$R" checkout -q main -- "$VO_MF"
  case $vo_case in *-raised) write_markers "$R" 1.5 ;; *) write_markers "$R" 1.4 ;; esac
  commit_all "$R" "merge that keeps the old files"
  run "a merge that drops the change HEAD's stamp covers, $vo_case → C5" "$R" 1 "$C5_RED"
done

write_marker_repo vo-moved
mkdir -p "$R/.claude"; git -C "$R" mv "$VO_MF" .claude/SESSION-KICKOFF.md; commit_all "$R" "pure rename of the manifest"
write_markers "$R" 1.5; commit_all "$R" "version commit"
run "a stamp, a pure rename of the manifest, then markers alone → 0" "$R" 0 -

write_marker_repo vo-merge-stamped
git -C "$R" checkout -qb side; echo more >> "$R/doc.md"; commit_all "$R" "watched change of doc.md"
git -C "$R" checkout -q main; echo 'echo main' >> "$R/kit.sh"; commit_all "$R" "watched change of kit.sh"
VO_SHA=$(head_sha "$R"); git -C "$R" merge -q --no-ff --no-commit side; restamp "$R" "$VO_SHA"; commit_all "$R" "merge of both with its own stamp"
run "a merge that joins a watched change of each side and stamps itself → 0" "$R" 0 -
sed -i 's/1\.4/1.5/g' "$R/kit.sh" "$R/doc.md"; commit_all "$R" "version commit"
git -C "$R" config log.diffMerges off   # the operator's setting must not hide the merge that made the stamp
run "markers alone on a merge that stamped itself → 0" "$R" 0 -

write_marker_repo vo-undone
echo more >> "$R/doc.md"; commit_all "$R" "watched change"
write_markers "$R" 1.4; commit_all "$R" "the change undone"
run "a watched change undone, no marker moved → 0" "$R" 0 -

# The dropped file holds no marker and stands at HEAD as at the commit the stamp names, so only the compared commit shows it.
write_marker_repo vo-dropped-unmarked
git -C "$R" branch old; echo more >> "$R/watched/a.txt"; restamp "$R" "$(head_sha "$R")"; commit_all "$R" "watched change with its stamp"
VO_SHA=$(head_sha "$R"); git -C "$R" checkout -q old
git -C "$R" merge -q --no-ff --no-commit main; echo a > "$R/watched/a.txt"; write_markers "$R" 1.5; commit_all "$R" "merge that keeps the old files"
runm "a dropped file with no marker → C5 names it and the commit that made the stamp" "$R" 1 "$C5_RED" "watched/a.txt" "$VO_SHA"

# A stamp no commit holds yet, as in a fresh install or a repair before its commit, vouches for the commit it names.
write_marker_repo vo-uncommitted
VO_SHA=$(head_sha "$R"); echo more >> "$R/doc.md"; commit_all "$R" "watched change"
restamp "$R" "$(head_sha "$R")"
run "an uncommitted stamp that names HEAD → 0" "$R" 0 -
restamp "$R" "$VO_SHA"
run "an uncommitted stamp that names a commit below the change → C5" "$R" 1 "$C5_RED"

write_marker_repo vo-staged
write_markers "$R" 1.5; git -C "$R" add -A
echo unstaged >> "$R/doc.md"      # the working tree is not what is staged
run "staged markers alone → C5s owes no stamp" "$R" 0 - --staged
git -C "$R" add -A; write_markers "$R" 1.5
run "staged markers beside another line → C5s" "$R" 1 "staged changes touch watched files" --staged

# The operator's diff settings reach neither answer, and a git call that fails is content.
printf '#!/bin/sh\nexit 0\n' > "$TMP/vo-ext.sh"; chmod +x "$TMP/vo-ext.sh"
for vo_case in alone other-line; do
  write_marker_repo "vo-config-$vo_case"
  echo '*.sh diff=vo' > "$R/.gitattributes"; commit_all "$R" "a diff driver"
  git -C "$R" config color.ui always; git -C "$R" config diff.vo.command "$TMP/vo-ext.sh"
  git -C "$R" config diff.vo.textconv "sed s/other/body/"
  write_markers "$R" 1.5
  if [ "$vo_case" = alone ]; then
    commit_all "$R" "version commit"
    GIT_EXTERNAL_DIFF="$TMP/vo-ext.sh" run "the operator's diff settings, markers alone → 0" "$R" 0 -
  else
    sed -i 's/^echo body/echo other/' "$R/kit.sh"; commit_all "$R" "version commit and a line"
    GIT_EXTERNAL_DIFF="$TMP/vo-ext.sh" run "the operator's diff settings, another line → C5" "$R" 1 "$C5_RED"
  fi
done

write_marker_repo vo-gitfail
write_markers "$R" 1.5; commit_all "$R" "version commit"
write_git_stub() { # folder under $TMP · shell line the stub runs before it passes the call on to the git found now, $real
  mkdir -p "$TMP/$1"
  printf '#!/bin/sh\nreal="%s"\n%s\nexec "$real" "$@"\n' "$(command -v git)" "$2" > "$TMP/$1/git"; chmod +x "$TMP/$1/git"
}
write_git_stub vo-bin-empty '[ "$1" = diff-tree ] && exit 128'
PATH="$(render_path_entry "$TMP/vo-bin-empty"):$PATH" run "a diff-tree that fails → C5, never an empty change" "$R" 1 "$C5_RED"
write_git_stub vo-bin-patch '[ "$1" = diff-tree ] && { "$real" "$@"; exit 128; }'
PATH="$(render_path_entry "$TMP/vo-bin-patch"):$PATH" run "a diff-tree that fails after a version-only patch → C5" "$R" 1 "$C5_RED"
write_git_stub vo-bin-log 'case " $* " in *" log "*) "$real" "$@"; exit 128 ;; esac'
PATH="$(render_path_entry "$TMP/vo-bin-log"):$PATH" run "a log that fails after it names the stamp's commit → C5" "$R" 1 "$C5_RED"
# <<< version-only arms

# ---- KICK-aTrimmedHook-1: the staged leg's early exit and C6's one listing -----
# The exit fires only when nothing staged touches the manifest, its watch list or its verify-paths;
# a placeholder the leg would report proves the leg did not run. Arm 17 above (a staged watch with no
# re-stamp) is the C5s half and must stay red. Each other input class gets its own arm.
mkrepo earlyexit
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "{{PLACEHOLDER}} survives here"
commit_all "$R" manifest
echo note > "$R/unrelated.txt"; git -C "$R" add unrelated.txt
run "staged leg: nothing it reads is staged → one NOTE, exit 0" "$R" 0 "staged leg skipped — nothing staged touches the manifest" --staged
printf '\nmore\n' >> "$R/memory/guides/SESSION-KICKOFF.md"; git -C "$R" add -A
run "staged leg: a staged manifest edit still runs C1" "$R" 1 "check 1 FAILED" --staged

mkrepo earlyvp
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
git -C "$R" rm -q docs/GOV.md
run "staged leg: a staged verify-path deletion still runs C4" "$R" 1 "is not tracked content" --staged

# C6 counts each literal pathspec from ONE listing: a directory spec and a file spec pass, a glob is
# asked of git on its own, and arm 20 above keeps the dead-spec red.
mkrepo c6one
write_manifest "$R" "$(head_sha "$R")" "Makefile;docs/;Make*" "docs/GOV.md"
commit_all "$R" manifest
run "C6: a file, a directory and a glob pathspec all count as alive" "$R" 0 -

# ---- TOOL-aTrimmedHook-7 (L2): a watch directory of 101 tracked files, one of them non-ASCII, still
# draws the breadth WARN. The default quoting printed that name C-quoted, so it matched no case and
# the count stood at 100.
mkrepo c6utf
mkdir -p "$R/bulk2"; for i in $(seq 1 100); do echo x > "$R/bulk2/f$i.txt"; done
echo x > "$R/bulk2/é.txt"
commit_all "$R" bulk2
write_manifest "$R" "$(head_sha "$R")" "bulk2/; Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "C6: a non-ASCII name counts toward the breadth WARN (101 files)" "$R" 0 "matches 101 tracked files"

# ---- 19 trailing semicolon in watch → parsed clean → 0 ------------------
mkrepo trailsemi
write_manifest "$R" "$(head_sha "$R")" "Makefile;" "docs/GOV.md;"
commit_all "$R" manifest
run "trailing ';' → parsed clean, 0" "$R" 0 -

# ---- 20 dead watch pathspec → C6 ----------------------------------------
mkrepo deadwatch
write_manifest "$R" "$(head_sha "$R")" "gone-dir/" "docs/GOV.md"
commit_all "$R" manifest
run "dead watch pathspec → C6" "$R" 1 "' matches no tracked file — update the watch list to the restructured paths."

# ---- 21 broad watch pathspec → breadth WARN, still 0 --------------------
mkrepo broad
mkdir -p "$R/bulk"; for i in $(seq 1 101); do echo x > "$R/bulk/f$i.txt"; done
commit_all "$R" bulk
write_manifest "$R" "$(head_sha "$R")" "bulk/; Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "watch matches 101 files → WARN + 0" "$R" 0 "WARN: watch pathspec"

# ---- 22 unmanaged manifest (no marker) → NOTE + 0 -----------------------
mkrepo unmanaged
mkdir -p "$R/memory/guides"; cat > "$R/memory/guides/SESSION-KICKOFF.md" <<'EOF'
# Session kickoff template (prototype — deliberately unmanaged)
No marker here; stable preamble; stream map.
EOF
commit_all "$R" manifest
run "unmanaged manifest → NOTE + 0" "$R" 0 "NOTE:"

# ---- 23 v1.0 marker, no block → C2 with retrofit ------------------------
mkrepo v10
mkdir -p "$R/memory/guides"; cat > "$R/memory/guides/SESSION-KICKOFF.md" <<'EOF'
# manifest
<!-- kickoff-manifest: v1.0 · instantiated from coding-governance -->
old body
EOF
commit_all "$R" manifest
run "v1.0 marker, no block → C2 retrofit" "$R" 1 "marker to v1.5 LAST"

# ---- 24 v1.0 marker WITH valid block → version WARN, 0 ------------------
mkrepo v10block
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "kickoff-manifest: v1.0"
commit_all "$R" manifest
run "v1.0 + valid block → WARN + 0" "$R" 0 "WARN: manifest format v1.0"

# ---- 25 shallow clone → WARN + skip C3/C5 → 0 ---------------------------
mkrepo shallowsrc
ANCHOR=$(head_sha "$R")
write_manifest "$R" "$ANCHOR" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nmore:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" more   # depth-1 clone misses ANCHOR
git clone -q --depth 1 "file://$R" "$TMP/shallow" 2>/dev/null
run "shallow clone → WARN, C3+C5 skipped, 0" "$TMP/shallow" 0 "WARN: shallow clone"

# ---- 26 exit 2 contract --------------------------------------------------
mkdir -p "$TMP/nogit"
run "non-repo → exit 2" "$TMP/nogit" 2 "env ERROR"
mkrepo nomanifest
run "no manifest → exit 2" "$R" 2 "env ERROR"

# ---- 27 manifest rename after unaudited drift → still C5 RED -------------
mkrepo rename
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nrn:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "unaudited drift"
git -C "$R" mv memory/guides/SESSION-KICKOFF.md .claude/SESSION-KICKOFF.md 2>/dev/null   || { mkdir -p "$R/.claude"; git -C "$R" mv memory/guides/SESSION-KICKOFF.md .claude/SESSION-KICKOFF.md; }
commit_all "$R" "pure rename of the manifest"
run "manifest renamed after drift → C5 RED (no laundering)" "$R" 1 "check 5 FAILED"

# ---- 28 body decoy last-audit line does not count as a re-stamp ----------
mkrepo decoy
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" 'last-audit: decoy @ 0000000000000000000000000000000000000000'
commit_all "$R" manifest
printf 'all:\n\ttrue\ndc:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "unaudited drift"
sed -i 's/^last-audit: decoy @ 0\{40\}/last-audit: decoy2 @ 0000000000000000000000000000000000000000/' "$R/memory/guides/SESSION-KICKOFF.md"
commit_all "$R" "edit only the body decoy line"
run "body decoy edit after drift → C5 RED" "$R" 1 "check 5 FAILED"

# ---- 29 block reorder without value change does not count ----------------
mkrepo reorder
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nro:\n\ttrue\n' > "$R/Makefile"; commit_all "$R" "unaudited drift"
# The resolver, INLINE. This kit is copy-installed as a standalone directory, so `../lib/` does
# not exist in an adopting repo. The block below is byte-identical to <prefix>/lib/resolve-python.sh
# and <prefix>/lib/resolve-python.test.sh reds if any copy drifts.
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
PYBIN=$(resolve_python) || { echo "manifest-check.test: no usable python"; exit 2; }
"$PYBIN" - "$R/memory/guides/SESSION-KICKOFF.md" <<'PY'
import sys
p = sys.argv[1]; lines = open(p, encoding='utf-8').read().split('\n')
la = next(i for i,l in enumerate(lines) if l.startswith('last-audit:'))
w  = next(i for i,l in enumerate(lines) if l.startswith('watch:'))
lines[la], lines[w] = lines[w], lines[la]      # swap the two lines, values untouched
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
PY
if git -C "$R" diff --quiet -- memory/guides/SESSION-KICKOFF.md; then
  echo "FAIL block reorder after drift → C5 RED (mutation never landed — python missing?)"; fail=$((fail+1))
else
  commit_all "$R" "reorder block lines only"
  run "block reorder after drift → C5 RED" "$R" 1 "check 5 FAILED"
fi

# ---- 30 staged decoy line does not satisfy C5s ---------------------------
mkrepo stageddecoy
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
printf 'all:\n\ttrue\nsd:\n\ttrue\n' > "$R/Makefile"
printf 'last-audit: fake @ 0000000000000000000000000000000000000000\n' >> "$R/SESSION-KICKOFF.md"
git -C "$R" add -A
run "staged body decoy → C5s RED" "$R" 1 "check 5 FAILED" --staged

# ---- 31 repo-escaping watch pathspec → C6 red, no fatal ------------------
mkrepo escape
write_manifest "$R" "$(head_sha "$R")" "../outside; Makefile" "docs/GOV.md"
commit_all "$R" manifest
run "repo-escaping watch pathspec → C6, no fatal" "$R" 1 "check 6 FAILED"

# ---- 32 unborn HEAD (orphan checkout) → guided C3, no fatal --------------
mkrepo unborn
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
git -C "$R" checkout -q --orphan void
run "unborn HEAD → C3 'no commits', no fatal" "$R" 1 "HEAD has no commits on this branch — make the first commit, then re-verify §B and re-stamp last-audit at it."

# ---- 33 malformed datetime → C2 ------------------------------------------
mkrepo baddate
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
sed -i 's/^last-audit: [^@]*@/last-audit: banana breakfast @/' "$R/memory/guides/SESSION-KICKOFF.md"
commit_all "$R" manifest
run "malformed datetime → C2" "$R" 1 "') — want '<ISO-8601 datetime with offset> @ <full 40-hex sha>'."

# ---- 34 relative path arg from a subdirectory ----------------------------
mkrepo subdir
mkdir -p "$R/docs"
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
mv "$R/memory/guides/SESSION-KICKOFF.md" "$R/docs/SESSION-KICKOFF.md"
commit_all "$R" manifest
run "relative arg from subdir resolves" "$R/docs" 0 - "SESSION-KICKOFF.md"

# ---- 34b outside-repo path argument → env error 2 (relative ../ and absolute)
mkrepo escapearg
echo x > "$TMP/SESSION-KICKOFF.md"          # sibling of the repo, outside it
run "relative ../ arg escaping repo → 2" "$R" 2 "resolves outside" "../SESSION-KICKOFF.md"
run "absolute arg outside repo → 2" "$R" 2 "resolves outside" "$TMP/SESSION-KICKOFF.md"
rm -f "$TMP/SESSION-KICKOFF.md"

# ---- 36 two audit blocks → C2 'exactly one' ------------------------------
# The block is found by a `grep -c` and read by an awk that STOPS at the first `-->`. With two
# blocks the second one is unreachable — every value silently comes from the first — so a manifest
# that grew a second block during a merge would enforce against half of itself.
mkrepo twoblocks
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
cat >> "$R/memory/guides/SESSION-KICKOFF.md" <<'EOF'
<!-- manifest-audit
last-audit: 2026-07-12T13:00:00+00:00 @ 0000000000000000000000000000000000000000
watch: Makefile
verify-paths: docs/GOV.md
-->
EOF
commit_all "$R" manifest
run "two audit blocks → C2 'exactly one'" "$R" 1 "— exactly one is allowed; merge them."

# ---- 37 block present, all three keys absent → C2 x3 ---------------------
# The three key checks are independent `||` statements, so ONE fixture fires all three. A block with
# no keys is the shape a hand-written retrofit produces, and each missing key disables a different
# part of the gate: no watch is a silent false-green on drift, no verify-paths is a dead anchor set,
# no last-audit is no anchor at all.
mkrepo nokeys
mkdir -p "$R/memory/guides"; cat > "$R/memory/guides/SESSION-KICKOFF.md" <<'EOF'
# manifest
<!-- kickoff-manifest: v1.1 · test -->
<!-- manifest-audit
(the retrofit added the fences and forgot every key)
-->
## §B
EOF
commit_all "$R" manifest
runm "audit block with no keys → C2 names all three" "$R" 1 \
  "manifest-audit block lacks a last-audit value — stamp '<ISO datetime> @ <full sha>' after verifying §B." \
  "manifest-audit block lacks a watch value — list the gate-defining pathspecs (a missing watch silently disables the drift check)." \
  "manifest-audit block lacks a verify-paths value — list the 2-3 anchor paths."

# ---- 38 verify-paths that splits to nothing → C2 ------------------------
# The watch twin of this is scenario 5. Both matter: the split DROPS empty elements, so a value that
# is nothing but separators is non-empty as a string and empty as a list — two different branches,
# and the array one is the branch that stops `git ls-files` from being handed ''.
mkrepo emptyvp
write_manifest "$R" "$(head_sha "$R")" "Makefile" " ; "
commit_all "$R" manifest
run "verify-paths splits to nothing → C2" "$R" 1 \
  "verify-paths: holds no usable path after splitting — list the 2-3 anchor paths."

# ---- 35 unit-branch: bundle at merge-base anchor, then same-anchor re-stamp
mkrepo branchunit
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
MB=$(head_sha "$R")                       # branch point = merge-base vs main
git -C "$R" checkout -qb unit
printf 'all:\n\ttrue\nbu:\n\ttrue\n' > "$R/Makefile"
restamp "$R" "$MB"; commit_all "$R" "bundle on unit branch"
restamp "$R" "$MB"; commit_all "$R" "second same-anchor re-stamp (datetime only)"
n=$(git -C "$R" rev-list --count HEAD)
if [ "$n" -ne 4 ]; then echo "FAIL branch same-anchor re-stamps (want 4 commits, got $n — a re-stamp no-oped)"; fail=$((fail+1)); else
  run "unit branch: merge-base bundle + same-anchor re-stamp → 0" "$R" 0 -
fi

# ---- C7 size, C8 line length, C9 maintenance stall ---------------------------------------------
# Every arm below asserts the branch's OWN failure sentence, which is what the harness meta-gate
# counts. The sentences lead with literal prose and put the measured values LAST, because an
# interpolation splits a message into runs and a run under twelve characters cannot be asserted on.

# C7 — the limit arrives by environment so the fixture need not be 25 KiB. That override exists for
# this arm and says so in the failure text; it is not an adopter escape hatch.
mkrepo c7; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
out=$(cd "$R" && MAX_MANIFEST_BYTES=200 bash "$CHECK" 2>&1); got=$?
{ [ "$got" = 1 ] && printf '%s' "$out" | grep -qF "the manifest is over its size limit and must be trimmed, not have the limit raised"; } \
  && { echo "ok   C7 oversize manifest → check 7"; pass=$((pass+1)); } \
  || { echo "FAIL C7 oversize manifest → check 7"; printf '%s\n' "$out" | sed 's/^/    /'; fail=$((fail+1)); }
# and the same manifest passes under the real limit — the arm above is not passing by finding nothing
run "C7 a normal manifest is under the limit" "$R" 0 -

# C8 — a long BODY line reds; the audit block and fenced blocks do not. The exemption arm is the one
# that matters: the watch list is one machine-maintained line that grows as pathspecs are added.
mkrepo c8
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "$(printf 'x%.0s' $(seq 1 450))"
commit_all "$R" manifest
run "C8 an over-long body line → check 8" "$R" 1 "a manifest line is over the 400-byte limit; wrap the prose or move the detail out"
mkrepo c8b
LONGWATCH="Makefile$(printf '; docs/GOV.md%.0s' $(seq 1 40))"
write_manifest "$R" "$(head_sha "$R")" "$LONGWATCH" "docs/GOV.md"; commit_all "$R" manifest
run "C8 exempts the audit block's own long watch line" "$R" 0 -

# C2 — the fourth key. Absent is a NAMED failure carrying the retrofit instruction, never a skip.
mkrepo c2k; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
sed -i '/^last-body-change:/d' "$R/memory/guides/SESSION-KICKOFF.md"; commit_all "$R" "drop the key"
run "C2 a missing last-body-change is named" "$R" 1 "manifest-audit block lacks a last-body-change value — add the full sha of the commit where this manifest's BODY was last genuinely revised; it is what check 9 measures the stall against."
# ...and a caller's EXPORTED `LBC` does not survive the absent key: `getval` empties it first, and
# without that line check 2 never fires. The temporary assignment reaches the checker `run` starts.
LBC=$(head_sha "$R") run "C2 an exported LBC does not hide the missing key" "$R" 1 "manifest-audit block lacks a last-body-change value — add the full sha of the commit where this manifest's BODY was last genuinely revised; it is what check 9 measures the stall against."

# C9 — the four ways a recorded baseline can be unusable, then the two thresholds.
mkrepo c9a; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "" "not-a-sha"
commit_all "$R" manifest
run "C9 a malformed baseline sha is named" "$R" 1 "last-body-change is not a full 40-hex sha, so the stall check has no baseline to measure from: '"

mkrepo c9b; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "" "0000000000000000000000000000000000000000"
commit_all "$R" manifest
run "C9 a baseline unknown to the repo is named" "$R" 1 "last-body-change names a commit unknown to this repository, so the stall baseline is foreign or predates a history rewrite"

# THE ARM THE PREVIOUS DESIGN COULD NOT SATISFY. A path-scoped log reports a `git mv` as an ADD, so a
# history walk read a relocated manifest as freshly created. A recorded baseline is indifferent to
# the rename, and this asserts that indifference rather than asserting the walk was fixed.
mkrepo c9r; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
mkdir -p "$R/.claude"; git -C "$R" mv memory/guides/SESSION-KICKOFF.md .claude/SESSION-KICKOFF.md
commit_all "$R" "relocate the manifest"
run "C9 survives a git mv of the manifest" "$R" 0 -

# A baseline on a side branch is real but unreachable from HEAD — the squash-merge shape.
mkrepo c9anc
git -C "$R" checkout -qb side2; echo s2 > "$R/s2.txt"; commit_all "$R" side2; SIDE2=$(head_sha "$R")
git -C "$R" checkout -q main
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "" "$SIDE2"
commit_all "$R" manifest
run "C9 a non-ancestor baseline is named" "$R" 1 "last-body-change is not an ancestor of HEAD, so the stall baseline was squash-merged or rewritten and measures nothing"

# THE COMMIT THRESHOLD. Ten non-merge commits touching a watched pathspec since the baseline. The
# manifest is re-stamped each time so C5 stays green and C9 is the only thing this fixture measures.
mkrepo c9n
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" manifest
BASE9=$(head_sha "$R")
sed -i "s|^last-body-change: .*|last-body-change: $BASE9|" "$R/memory/guides/SESSION-KICKOFF.md"
commit_all "$R" rebaseline
for i in $(seq 1 11); do
  printf 'all:\n\ttrue\nr%s:\n\ttrue\n' "$i" > "$R/Makefile"
  restamp "$R" "$(head_sha "$R")"
  commit_all "$R" "watched churn $i"
done
run "C9 ten or more watched commits since the baseline" "$R" 1 "the manifest body has not changed across ten or more watched commits, so its front-loaded claims are drifting unverified; re-read §B and advance last-body-change to a current sha"

# THE ELAPSED-TIME THRESHOLD, with fewer than ten commits so only the age arm can fire. The fixture
# AGES the baseline commit rather than waiting: committer date is what C9 reads, because a rebase
# preserves author date and the question is when this history last moved.
mkrepo c9age
export GIT_COMMITTER_DATE="2025-01-01T00:00:00 +0000" GIT_AUTHOR_DATE="2025-01-01T00:00:00 +0000"
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
commit_all "$R" "aged manifest"
AGED=$(head_sha "$R")
unset GIT_COMMITTER_DATE GIT_AUTHOR_DATE
sed -i "s|^last-body-change: .*|last-body-change: $AGED|" "$R/memory/guides/SESSION-KICKOFF.md"
restamp "$R" "$AGED"; commit_all "$R" rebaseline
run "C9 three months or more since the baseline" "$R" 1 "the manifest body has not changed in three months or more, so its front-loaded claims are drifting unverified; re-read §B and advance last-body-change to a current sha"

# ---- C10 the sealed task region -----------------------------------------------------------------
# Absence is a NAMED failure, never a skip: every manifest written before this format version has no
# region at all, so a skip would make the seal dormant in exactly the population it exists for.
mkrepo c10a; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
python_del() { grep -v '<!-- kickoff:task -->' "$1" | grep -v '<!-- /kickoff:task -->' > "$1.t" && mv "$1.t" "$1"; }
python_del "$R/memory/guides/SESSION-KICKOFF.md"; commit_all "$R" "strip the markers"
run "C10 an absent sealed region is named" "$R" 1 "the manifest carries no sealed task region, so its §A field set is prose that any edit can silently change; paste the region printed by this script's --task-skeleton verb into §A of"

# ONE CHARACTER inside the region. This is the whole point of the unit: §A used to be prose that any
# edit could change silently.
mkrepo c10b; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
sed -i 's/\*\*IN scope:\*\*/**IN SCOPE:**/' "$R/memory/guides/SESSION-KICKOFF.md"; commit_all "$R" "edit the sealed region"
run "C10 a one-character edit inside the region is caught" "$R" 1 "the sealed task region differs from the task contract this script carries, and that region is not hand-authorable; restore it from the --task-skeleton verb rather than editing it in"

# A TRANSPOSED pair satisfies a count-only check. The lifted region() refuses it; this asserts that.
mkrepo c10c; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
sed -i 's|<!-- /kickoff:task -->|<!-- KICKOFF-CLOSE-PLACEHOLDER -->|; s|<!-- kickoff:task -->|<!-- /kickoff:task -->|; s|<!-- KICKOFF-CLOSE-PLACEHOLDER -->|<!-- kickoff:task -->|' "$R/memory/guides/SESSION-KICKOFF.md"
commit_all "$R" "transpose the markers"
run "C10 a transposed marker pair is named" "$R" 1 "the sealed task region's markers are malformed, so the region cannot be compared with the contract it copies; the pair must be exactly one open and one close, close after open, each alone on its line in"

# A CRLF manifest must not read as drift — the region() lifted here CR-normalises, and this is the
# arm that fails if that half is dropped.
mkrepo c10d; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
sed -i 's/$/\r/' "$R/memory/guides/SESSION-KICKOFF.md"; commit_all "$R" manifest
run "C10 a CRLF manifest is not reported as region drift" "$R" 0 -

# FORMAT 1.4's region (KICK-aOrientedCast-1 AC8), typed here and NOT read from the checker: it is
# frozen, and a guard reading the constant it guards would pass an edit to that constant. Under a
# marker older than 1.5 it passes with the format WARN and the re-paste NOTE; under a 1.5 marker, or
# edited by one character, it is the "differs" failure. RED against the base checker, whose format
# was 1.4 and whose own region this was: no WARN, no NOTE, and a 1.5 marker passed it.
TASK_REGION_1_4='<!-- kickoff:task -->
> - **Title:** …
> - **Goal (1–2 sentences):** …
> - **IN scope:** …
> - **OUT / non-goals** (explicit cut-line): …
> - **Acceptance check** (the observation that proves THIS change — a test it adds, a gate it
>   moves, an observed behavior; *not* an unrelated green check): …
> - **Gates it must pass:** …
<!-- /kickoff:task -->'
TASK_REGION=$TASK_REGION_1_4
mkrepo c10e; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "kickoff-manifest: v1.4"; commit_all "$R" manifest
runm "C10 the 1.4 region under a 1.4 marker passes with the format WARN and the re-paste NOTE" "$R" 0 \
  "WARN: manifest format v1.4 < kit format v1.5" \
  "NOTE: the sealed task region is format 1.4's; re-paste it from --task-skeleton, then bump the marker to v1.5"
mkrepo c10f; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "kickoff-manifest: v1.5"; commit_all "$R" manifest
run "C10 the 1.4 region under a 1.5 marker differs" "$R" 1 "the sealed task region differs from the task contract this script carries, and that region is not hand-authorable; restore it from the --task-skeleton verb rather than editing it in"
mkrepo c10g; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "kickoff-manifest: v1.4"
sed -i 's/\*\*IN scope:\*\*/**IN SCOPE:**/' "$R/memory/guides/SESSION-KICKOFF.md"; commit_all "$R" manifest
run "C10 an edited 1.4 region under a 1.4 marker differs" "$R" 1 "the sealed task region differs from the task contract this script carries, and that region is not hand-authorable; restore it from the --task-skeleton verb rather than editing it in"
TASK_REGION=$TASK_SKELETON_OUT

# THE SHIPPED SEED. gov-only: the template an adopter instantiates must carry the same region the
# checker enforces, or the seed produces a manifest the gate rejects on arrival.
SEED="$(cd "$(dirname "$CHECK")" && pwd)/MANIFEST-TEMPLATE.md"
if [ -f "$SEED" ]; then
  if diff -q <(bash "$CHECK" --task-skeleton) \
             <(awk '/<!-- kickoff:task -->/{f=1} f{print} /<!-- \/kickoff:task -->/{if(f)exit}' "$SEED") >/dev/null; then
    echo "ok   the shipped seed's region equals the constant"; pass=$((pass+1))
  else
    echo "FAIL the shipped seed's region equals the constant"; fail=$((fail+1))
  fi
  # EVERY KEY THE CARD VERB READS is in the seed's audit block, or a fresh adopter's every card reads
  # UNKNOWN with no version WARN to say why. The list is the verb's, spelled here once.
  seedblock=$(awk '/<!-- manifest-audit/{f=1;next} f&&/-->/{exit} f' "$SEED")
  for k in registry; do
    if printf '%s\n' "$seedblock" | grep -qE "^[[:space:]]*$k:"; then
      echo "ok   the shipped seed's audit block carries the card key '$k:'"; pass=$((pass+1))
    else
      echo "FAIL the shipped seed's audit block carries the card key '$k:'"; fail=$((fail+1))
    fi
  done
fi

# ---- C11 the per-bullet traps cap ---------------------------------------------------------------
TRAPS_OK='
### Environment traps worth front-loading

- a short trap, well under the cap.
- another short one.
'
TRAPS_BIG="
### Environment traps worth front-loading

- a short trap, well under the cap.
- $(printf 'y%.0s' $(seq 1 450))
"
mkrepo c11a; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "$TRAPS_OK"
commit_all "$R" manifest
run "C11 short traps bullets pass" "$R" 0 -

mkrepo c11b; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "$TRAPS_BIG"
commit_all "$R" manifest
run "C11 an over-cap traps bullet is named" "$R" 1 "an environment-traps bullet is over the 400-byte cap; the template asks for one line each with the detail linked out, and a record under the memory tree is where the detail belongs"

# The cap is scoped to the traps SECTION. A long bullet elsewhere in §B is C8's business (per LINE),
# not C11's (per BULLET) — without the section scope C11 would silently police the whole document.
mkrepo c11c
write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md" "" "
### Some other section

- $(printf 'z%.0s' $(seq 1 200))
  $(printf 'z%.0s' $(seq 1 200))
  $(printf 'z%.0s' $(seq 1 200))
"
commit_all "$R" manifest
run "C11 does not police bullets outside the traps section" "$R" 0 -

# ---- the orientation card (--card --write | --replay | --path) ------------------------------------
# Every arm runs in a scratch CLONE of the repository that hosts the checker, inside a LINKED
# WORKTREE of that clone — never in this tree, because the card home is the git common dir every
# worktree on the node shares, and a fixture card left there is one a sibling session trips on. The
# last arm lists this repository's real common dir and asserts the suite left nothing in it.
# Session ids carry a per-run nonce so that listing can tell the suite's cards from anyone else's.
# One fixture commit in the clone, before the worktrees exist (KICK-aReplayedCard-2): the WORKING
# TREE's `corpus_ids.py`, so the reader the append spawns is the one under test like the checker
# is, and a spec whose H1 defines `TOOL-zCardFixture-10` while its prose cites
# `TOOL-zCardFixture-11` — the id a mention-grep would pass. Two linked worktrees: the sibling-tree
# arms append from the second. The commit also drops `.unattended.conf`, so every card these arms
# write skips the `overlaps —` read rather than starting the real driver per card; that cell's own
# arms run over a stub (KICK-aMendedFleet-2).
NONCE="mfc$$"
GOVROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$(dirname "$CHECK")" rev-parse --show-toplevel)
# THE READER IS FOUND THE WAY THE CHECKER FINDS IT (TOOL-aRepatriatedFork-18 S3): the checker's own
# `resolve_id_reader` and `resolve_kit_dir`, read out of it and run here, never a second spelling of
# where the memory-tree and memory-recall kits live. This suite ships beside the checker, and a
# spelled kit path resolved at gov's prefix only. An empty answer is the checker's own "id
# citations unchecked" state, and the fixture below then fails naming the clone step.
eval "$(awk '/^resolve_kit_dir\(\) \{$/,/^}$/' "$CHECK")"
eval "$(awk '/^resolve_kit_file\(\) \{$/,/^}$/' "$CHECK")"   # the id reader's body since TOOL-aGraftedHelix-2 S3 and KICK-aMendedFleet-2 S3
eval "$(awk '/^resolve_id_reader\(\) \{$/,/^}$/' "$CHECK")"
MC_PY=$(resolve_python 2>/dev/null) || MC_PY=""
READER=$(ROOT="$GOVROOT" MC_DIR="$(dirname "$CHECK")" resolve_id_reader)
READER_REL=${READER#"$GOVROOT"/}
RECALL_REL=$(resolve_kit_dir "$MC_PY" memory-recall extract.py "$GOVROOT/$(dirname -- "$READER_REL")" 2>/dev/null) || RECALL_REL=""
CCLONE="$TMP/card-clone"; CWT="$TMP/card-wt"; CWT2="$TMP/card-wt2"
git clone -q "$GOVROOT" "$CCLONE" \
  && git -C "$CCLONE" config user.email t@test && git -C "$CCLONE" config user.name t && git -C "$CCLONE" config commit.gpgsign false \
  && [ -n "$READER" ] && cp "$READER" "$CCLONE/$READER_REL" \
  && mkdir -p "$CCLONE/memory/builds/zCardFixture/spec" \
  && printf '# TOOL-zCardFixture-10 — a fixture unit, defined by this H1 alone\n\n**Status:** SPECCED · rev-1 · 2026-09-14 · node z · Tier-1\n\nThis prose CITES TOOL-zCardFixture-11 and nothing defines it.\n' \
       > "$CCLONE/memory/builds/zCardFixture/spec/2026-09-14-spec-TOOL-zCardFixture-10.md" \
  && rm -f "$CCLONE/.unattended.conf" \
  && git -C "$CCLONE" add -A && git -C "$CCLONE" commit -q --no-verify -m "fixture: the reader under test and TOOL-zCardFixture-10" \
  && git -C "$CCLONE" worktree add -q "$CWT" -b card-wt && git -C "$CCLONE" worktree add -q "$CWT2" -b card-wt2 \
  || { echo "FAIL card fixture: cannot clone $GOVROOT, commit the fixture and add two worktrees under $TMP"; fail=$((fail+1)); }
# The card's home is the session binding (TOOL-dWellOiledMachine-38): its card view, after the `<!-- card -->`
# line, is read through the runtime kit's `session_binding.py read <sid> --card` in the card's tree and written
# through its `put-card`, the kit's path derived from the index, never spelled.
CARD_HOME="$CCLONE/.git/gov/session-bindings"
CARD_SB="$GOVROOT/$(git -C "$GOVROOT" ls-files -- '*/session_binding.py' 2>/dev/null | head -1)"
# read_card_copy <tree> <sid> — the path of a fresh copy of that session's card view, empty where none is stored.
read_card_copy() {
  local f="$TMP/view.${1##*/}.$2"
  (cd "$1" && "$MC_PY" "$CARD_SB" read "$2" --card) > "$f" 2>/dev/null || : > "$f"
  printf '%s\n' "$f"
}
# write_card_view <tree> <sid> — that session's card view replaced by stdin, every byte above its marker kept.
write_card_view() { (cd "$1" && "$MC_PY" "$CARD_SB" put-card "$2"); }
CUSER="${USERNAME:-${USER:-}}"
# The node cell answers GOV_NODE first (TOOL-dPlacedRequest-49 S23), so an ambient one would move every
# user-matched node row below; the GOV_NODE arm sets it per call.
unset GOV_NODE

# run_card <name> <repo> <want_exit> <want_grep|-> [args...] — stdout+stderr to $CARD_OUT, stdin
# from /dev/null so the hook channel is provably empty; `run` cannot serve here because it strips
# the trailing newline AC1 compares, and a card's bytes are the thing under test.
CARD_OUT="$TMP/card.out"
run_card() {
  local name=$1 repo=$2 want=$3 pat=$4; shift 4
  local got
  (cd "$repo" && bash "$CHECK" "$@" </dev/null > "$CARD_OUT" 2>&1); got=$?
  if [ "$got" != "$want" ]; then
    echo "FAIL $name (exit $got, want $want)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); return 1
  fi
  if grep -q 'fatal:' "$CARD_OUT"; then
    echo "FAIL $name (raw git fatal leaked)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); return 1
  fi
  if [ "$pat" != "-" ] && ! grep -qF -- "$pat" "$CARD_OUT"; then
    echo "FAIL $name (output lacks '$pat')"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); return 1
  fi
  echo "ok   $name"; pass=$((pass+1))
}
# check_eq <name> <want> <got>
check_eq() {
  if [ "$2" = "$3" ]; then echo "ok   $1"; pass=$((pass+1)); else
    echo "FAIL $1"; printf '    want: %s\n    got:  %s\n' "$2" "$3"; fail=$((fail+1)); fi
}
read_cell() { grep -m1 "^$1 — " "$(read_card_copy "$CCLONE" "$2")"; }   # $1=cell $2=session id
# extract_card_lines <file> — a card verb's output less the default load's one `load —` line and its closing `next —`
# line (TOOL-dWellOiledMachine-23), the card file's `took over:` line, printed when another session held the tree's
# file, and a kit-less tree's `card: NOTE - ` lines, for the arms that compare the card's own bytes; no map renderer
# resolves in these trees, so no map lines are printed.
extract_card_lines() { grep -v -e '^load — ' -e '^next — ' -e '^card-file — took over: ' -e '^card: NOTE - ' "$1"; }
# The two lines a replay prints between the stored card and its `now —` line, over a card that routes no build and
# with no transcript named (KICK-dKeptSession-15, KICK-dKeptSession-14).
REPLAY_STATE=$'position — skipped: the card routes no build\ncontext — skipped: no transcript path names the session'
# TOOL-aRoutedQuill-12 AC1 — `read_memory_root` reads the conf as bash does, every spelling bash accepts.
eval "$(awk '/^read_memory_root\(\) \{$/,/^}$/' "$CHECK")"
mkdir -p "$TMP/mr"
for q_conf in 'export MEMORY_ROOT=memory' 'MEMORY_ROOT=memory  # note' 'MEMORY_ROOT="memory"' 'MEMORY_ROOT=other
MEMORY_ROOT=memory'; do
  printf '%s\n' "$q_conf" > "$TMP/mr/.memory-tree.conf"
  check_eq "AC1 read_memory_root reads '$(printf '%s' "$q_conf" | tr '\n' ';')' as bash does" "memory" "$(ROOT="$TMP/mr" read_memory_root)"
done
rm -f "$TMP/mr/.memory-tree.conf"
(ROOT="$TMP/mr" read_memory_root >/dev/null); check_eq "AC1 ...and returns 1 for a tree with no conf" "1" "$?"
# TOOL-dPlacedRequest-56 AC7 AC8 — the `claims —` cell's skip line, staged by a FILE where the parent of
# CARD_DIR should be, so `mkdir -p` refuses on every node; a mode-bit stage leaves the directory
# creatable under Git Bash on NTFS. The stage is asserted to take before any cell is judged (S8), and
# the skip returns before `run_driver_bounded`, so no driver stub is needed. CARD_DIR is derived from
# the git common dir in the checker, so the case sets it in this shell after the eval.
eval "$(awk '/^derive_claims_line\(\) \{/,/^}$/' "$CHECK")"
s=$(mktemp -d "$TMP/dcl.XXXXXX"); : > "$s/f"; CARD_DIR="$s/f/sub"
if mkdir -p "$CARD_DIR" 2>/dev/null; then echo "FAIL DPR56 AC8 the scratch-directory stage did not take"; fail=$((fail+1))
else check_eq "DPR56 AC7 derive_claims_line skips the cell when no scratch directory can be made under CARD_DIR" \
  "claims — skipped: no scratch directory under $CARD_DIR to capture the read in" "$(derive_claims_line write 2>/dev/null)"; fi
unset CARD_DIR

# Two fixture registries. REG1: the Remote column repeats the user on EVERY row (a row-wide match
# hits all three), the matching Machine/user cell is BACKTICKED (equality after stripping), one
# decoy row carries the user after an `@` (never a match), a registry-shaped table sits BEFORE the
# heading with a matching row (`y`), and a second registry-shaped table sits AFTER the first one
# under another heading with a matching row (`z`). Exactly one row may answer, and it is `q`.
# REG2: the same Remote column, and no Machine/user cell matches.
cat > "$CWT/REG1.md" <<EOF
# fixture registry

| Tag | Machine/user | Primary tree | Remote |
|-----|--------------|--------------|--------|
| \`y\` | $CUSER | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |

## Node registry

| Tag | Machine/user | Primary tree | Remote |
|-----|--------------|--------------|--------|
| \`p\` | someone-else @ \`HOST1\` | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |
| \`q\` | \`$CUSER\` | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |
| \`r\` | other @ \`$CUSER\` | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |

## §2 — Nodes

| Tag | Machine/user | Primary tree | Remote |
|-----|--------------|--------------|--------|
| \`z\` | $CUSER @ \`HOST2\` | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |
EOF
cat > "$CWT/REG2.md" <<EOF
## Node registry

| Tag | Machine/user | Primary tree | Remote |
|-----|--------------|--------------|--------|
| \`p\` | ${CUSER}x | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |
| \`q\` | x$CUSER @ \`HOST\` | \`/x\` | \`origin\` (github \`$CUSER/repo\`) |
EOF

# AC1 — the write verb, in the linked worktree, with the manifest naming the real registry.
write_manifest "$CWT" "$(git -C "$CWT" rev-parse HEAD)" "AGENTS.md" "AGENTS.md" "" "" "" "registry: AGENTS.md"
t0=$(date +%s)
run_card "AC1 --card --write writes the card and prints it" "$CWT" 0 "orientation — $NONCE-t1 · written " --card --write --session "$NONCE-t1"
t1=$(date +%s)
[ -s "$(read_card_copy "$CCLONE" "$NONCE-t1")" ] && { echo "ok   AC1 the card is the card view of <common-dir>/gov/session-bindings/<sid>.md (wall $((t1-t0))s)"; pass=$((pass+1)); } \
  || { echo "FAIL AC1 the card is the card view of <common-dir>/gov/session-bindings/<sid>.md"; ls "$CCLONE/.git" | sed 's/^/    /'; fail=$((fail+1)); }
# TOOL-dWellOiledMachine-38 AC1: the binding carries the marker line, and the retired per-session home is never written.
check_eq "WOM38 AC1 the binding holds one <!-- card --> line and no card is written at the retired home" "1|absent" \
  "$(grep -cx '<!-- card -->' "$CARD_HOME/$NONCE-t1.md" 2>/dev/null)|$([ -e "$CCLONE/.git/orientation/$NONCE-t1.md" ] && echo present || echo absent)"
if extract_card_lines "$CARD_OUT" | cmp -s - "$(read_card_copy "$CCLONE" "$NONCE-t1")"; then echo "ok   AC1 stdout equals the card's bytes, then the load's lines"; pass=$((pass+1)); else
  echo "FAIL AC1 stdout equals the card's bytes, then the load's lines"; extract_card_lines "$CARD_OUT" | diff - "$(read_card_copy "$CCLONE" "$NONCE-t1")" | sed 's/^/    /'; fail=$((fail+1)); fi
check_eq "WOM23 S5 the write's last line is its one next — line" "next|1" "$(tail -1 "$CARD_OUT" | cut -c1-4)|$(grep -c '^next — ' "$CARD_OUT")"

# AC2 — every startup cell, each derived by the suite from git and compared to the card.
wt_top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT" rev-parse --show-toplevel); wt_head=$(git -C "$CWT" rev-parse HEAD)
wt_dirty=$(git -C "$CWT" status --porcelain | wc -l | tr -d '[:space:]')
check_eq "AC2 tree — the toplevel in git's own spelling, worktree, branch, BASE, dirty count" \
  "tree — $wt_top · worktree · branch card-wt · BASE $wt_head · dirty $wt_dirty" "$(read_cell tree "$NONCE-t1")"
check_eq "AC2 worktrees — the count of git worktree list" \
  "worktrees — $(git -C "$CWT" worktree list | wc -l | tr -d '[:space:]')" "$(read_cell worktrees "$NONCE-t1")"
memroot=$(sed -n 's/^MEMORY_ROOT=//p' "$CWT/.memory-tree.conf" 2>/dev/null | head -1 | tr -d '"')
if [ -n "$memroot" ] && [ -f "$CWT/$memroot/LIVE.md" ]; then
  check_eq "AC2 live — the table rows of LIVE.md minus its header" \
    "live — LIVE.md · $(grep -c '^| \[' "$CWT/$memroot/LIVE.md") non-terminal builds" "$(read_cell live "$NONCE-t1")"
else
  echo "skip AC2 live — this tree declares no memory root with a LIVE.md, so the count arm has no oracle (AC10 covers the skipped: shape)"
fi
check_eq "AC2 recent — the five subjects of git log --oneline -5" \
  "$(git -C "$CWT" log --oneline -5)" "$(awk '/^recent —/{f=1;next} /^READY —/{exit} f' "$(read_card_copy "$CCLONE" "$NONCE-t1")")"
check_eq "AC2 the card ends with the READY sentinel" "READY — none yet" "$(tail -1 "$(read_card_copy "$CCLONE" "$NONCE-t1")")"
grep -qE "^orientation — $NONCE-t1 · written [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}[+-][0-9]{4} · by manifest-check.sh --card --write$" "$(read_card_copy "$CCLONE" "$NONCE-t1")" \
  && { echo "ok   AC2 the header names the session, the ISO time and the writer verb"; pass=$((pass+1)); } \
  || { echo "FAIL AC2 the header names the session, the ISO time and the writer verb"; head -1 "$(read_card_copy "$CCLONE" "$NONCE-t1")" | sed 's/^/    /'; fail=$((fail+1)); }
# Counted with tr, not grep: an MSYS grep handed a CR pattern matches EVERY line (measured: 12 of 12 on a LF card).
[ "$(tr -dc '\r' < "$(read_card_copy "$CCLONE" "$NONCE-t1")" | wc -c | tr -d '[:space:]')" = 0 ] && { echo "ok   AC2 the card is LF"; pass=$((pass+1)); } || { echo "FAIL AC2 the card is LF"; fail=$((fail+1)); }

# AC3 — no session id on either channel, then a path-shaped one; nothing is written under any of them.
before=$(ls "$CARD_HOME" | wc -l | tr -d '[:space:]')
run_card "AC3 no id on stdin and no --session → exit 2 naming both channels" "$CWT" 2 "none in the JSON on stdin (the SessionStart hook's channel) and no --session <sid> given" --card --write
run_card "AC3 a session id carrying '..' is refused" "$CWT" 2 "carries '..' and is not joined into a path" --card --write --session "$NONCE-..-t3"
run_card "AC3 a session id carrying a path separator is refused" "$CWT" 2 "carries a path separator or a byte outside" --card --write --session "$NONCE/t3"
run_card "AC3 an empty --session value is refused" "$CWT" 2 "has no session id" --card --write --session ""
check_eq "AC3 the refused ids wrote no binding" "$before" "$(ls "$CARD_HOME" | wc -l | tr -d '[:space:]')"
# The hook channel: the SessionStart JSON on stdin, no --session.
(cd "$CWT" && printf '{"session_id":"%s","hook_event_name":"SessionStart"}\n' "$NONCE-t2" | bash "$CHECK" --card --write > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && [ -s "$(read_card_copy "$CCLONE" "$NONCE-t2")" ] && { echo "ok   AC3 the session id is read from the hook's JSON on stdin"; pass=$((pass+1)); } \
  || { echo "FAIL AC3 the session id is read from the hook's JSON on stdin (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }

# TOOL-cMendedVintage-9 — stdin held OPEN across the call. `run_card` cannot serve: it feeds
# /dev/null, and a stdin that is already at EOF is the case that passed before the fix. A fifo
# opened READ-WRITE never reports EOF and needs no holder process, so a `sleep` that outlives the
# bound does not charge its own wall to every green run. The liveness arm is first and is not
# decoration: if the fifo is not open the verb returns for the wrong reason and the arm below
# certifies the fix while observing nothing.
mkfifo "$TMP/openstdin" 2>/dev/null
exec 9<>"$TMP/openstdin"
timeout 2 cat <&9 >/dev/null 2>&1; got=$?
[ "$got" = 124 ] && { echo "ok   S4 liveness: the held stdin reports no EOF, so the arm below can fail"; pass=$((pass+1)); } \
  || { echo "FAIL S4 liveness: the held stdin returned $got, not 124 — it is NOT open (no fifo support?), and the arm below would pass by finding nothing"; fail=$((fail+1)); }
# The question is "returned rather than blocked", so the bound is a HANG BOUND of 120 s the pass
# path never reaches (TOOL-aSparedSpawn-15 S6); the 10 s it replaced was a speed ceiling on a host
# where one spawn costs up to 818 ms loaded. Only the red path, a verb that blocks, pays it.
t0=$EPOCHSECONDS
(cd "$CWT" && timeout 120 bash "$CHECK" --card --path --session "$NONCE-t9s" <&9 > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && grep -qF -- "/gov/session-bindings/$NONCE-t9s.md" "$CARD_OUT" \
  && { echo "ok   S4 --session returns with stdin held open (wall $((EPOCHSECONDS - t0))s)"; pass=$((pass+1)); } \
  || { echo "FAIL S4 --session blocked on an open stdin (exit $got; 124 = the 120 s hang bound fired) — read_session_id read stdin although --session had answered"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
exec 9>&-; rm -f "$TMP/openstdin"

# AC4 — the node cell: the real registry at HEAD, then the two fixtures, then no key at all.
if [ "$CUSER" = daily-agent ]; then
  check_eq "AC4 node — resolves this node from the real AGENTS.md" "node — a · daily-agent @ DESKTOP-V6FBSJD" "$(read_cell node "$NONCE-t1")"
else
  echo "skip AC4 the exact tag against the real AGENTS.md: this node's user is '$CUSER', and the row the spec names is node a's (the fixture arms below decide the predicate)"
fi
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: REG1.md"
run_card "AC4 --card --write against fixture registry REG1" "$CWT" 0 - --card --write --session "$NONCE-t4a"
check_eq "AC4 node — exactly one Machine/user cell matches, backticks stripped, first table only" "node — q · $CUSER" "$(read_cell node "$NONCE-t4a")"
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: REG2.md"
run_card "AC4 --card --write against fixture registry REG2" "$CWT" 0 - --card --write --session "$NONCE-t4b"
check_eq "AC4 node — no Machine/user cell matches, and the Remote column does not vote" "node — UNKNOWN: no Machine/user cell in REG2.md matches $CUSER" "$(read_cell node "$NONCE-t4b")"
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: NOPE.md"
run_card "AC4 --card --write against a registry that is not a file" "$CWT" 0 - --card --write --session "$NONCE-t4c"
check_eq "AC4 node — a registry path that is not a file is UNKNOWN, and the card still writes" "node — UNKNOWN: registry NOPE.md is not a file in this tree" "$(read_cell node "$NONCE-t4c")"
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md"
run_card "AC4 --card --write with no registry key" "$CWT" 0 - --card --write --session "$NONCE-t4d"
check_eq "AC4 node — an absent registry key is UNKNOWN: no registry" "node — UNKNOWN: no registry" "$(read_cell node "$NONCE-t4d")"
# TOOL-dPlacedRequest-49 AC23 — GOV_NODE first: naming row `q` under row `p`'s user, the cell names `q`,
# where a cell reading the user alone names `p`; naming no row, the cell is UNKNOWN and says so.
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: REG1.md"
GOV_NODE=q USERNAME=someone-else run_card "DPR49 AC23 --card --write with GOV_NODE=q under row p's user" "$CWT" 0 - --card --write --session "$NONCE-t23a"
check_eq "DPR49 AC23 node — GOV_NODE names row q, not the user's row p" "node — q · $CUSER" "$(read_cell node "$NONCE-t23a")"
# TOOL-dPlacedRequest-99 S2 — the resolver arm TOOL-dPlacedRequest-43 S20 owed: the user is case-folded,
# so USERNAME spelled upper case still names row q's user and its tag, never UNKNOWN. Staged against the
# case-sensitive compare, the cell reads UNKNOWN. GOV_NODE stays unset, as the block above leaves it.
USERNAME="${CUSER^^}" run_card "TOOL-dPlacedRequest-99 S2 --card --write with USERNAME upper-cased" "$CWT" 0 - --card --write --session "$NONCE-t99a"
check_eq "TOOL-dPlacedRequest-99 S2 node — an upper-cased USERNAME resolves row q's tag, not UNKNOWN" "node — q · $CUSER" "$(read_cell node "$NONCE-t99a")"
GOV_NODE=w USERNAME=someone-else run_card "DPR49 AC23 --card --write with a GOV_NODE no row carries" "$CWT" 0 - --card --write --session "$NONCE-t23b"
check_eq "DPR49 AC23 node — a GOV_NODE naming no row is UNKNOWN with the reason" "node — UNKNOWN: GOV_NODE w names no Tag cell in REG1.md" "$(read_cell node "$NONCE-t23b")"
printf '## Node registry\n\n| Tag | Machine/user |\n|-----|--------------|\n| `q` | one |\n| `q` | two |\n' > "$CWT/REG3.md"
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: REG3.md"
GOV_NODE=q run_card "DPR49 AC23 --card --write with GOV_NODE=q over two rows tagged q" "$CWT" 0 - --card --write --session "$NONCE-t23c"
check_eq "DPR49 AC23 node — a GOV_NODE two Tag cells carry is UNKNOWN, never the first" "node — UNKNOWN: 2 Tag cells in REG3.md read GOV_NODE q" "$(read_cell node "$NONCE-t23c")"
rm -f "$CWT/REG3.md"

# AC5 — replay: the playbook kit's instruction map (PLAY-dOrderedCharter-4), the stored bytes, one
# `now —` line, the file untouched; a missing card is written fresh under the replay's own name, node
# cell resolved. The map is the clone's own `map` verb, found as the checker finds it.
cp "$(read_card_copy "$CCLONE" "$NONCE-t1")" "$TMP/t1.before"
cwt_map=$(ROOT="$CWT" MC_DIR="${CHECK%/*}" resolve_kit_file playbook instruction_units.py)
run_card "AC5 --card --replay prints the stored card" "$CWT" 0 "orientation — $NONCE-t1 · written " --card --replay --session "$NONCE-t1"
check_eq "AC5 replay = the instruction map, the stored bytes, the position and context lines, then exactly one now — line" \
  "$("$MC_PY" "$cwt_map" map --root "$CWT" </dev/null | tr -d '\r'; cat "$TMP/t1.before"; printf '%s\n' "$REPLAY_STATE"; printf 'now — HEAD %s · card-wt · dirty %s · %s · keys view fresh · remote evidence\n' "$wt_head" "$(git -C "$CWT" status --porcelain | wc -l | tr -d '[:space:]')" "$wt_top")" "$(extract_card_lines "$CARD_OUT")"
cmp -s "$TMP/t1.before" "$(read_card_copy "$CCLONE" "$NONCE-t1")" && { echo "ok   AC5 the file on disk is byte-identical after the replay"; pass=$((pass+1)); } \
  || { echo "FAIL AC5 the file on disk is byte-identical after the replay"; fail=$((fail+1)); }
run_card "AC5 a second replay" "$CWT" 0 - --card --replay --session "$NONCE-t1"
check_eq "AC5 a second replay still prints exactly one now — line" "1" "$(grep -c '^now — ' "$CARD_OUT")"
write_manifest "$CWT" "$wt_head" "AGENTS.md" "AGENTS.md" "" "" "" "registry: REG1.md"
run_card "AC5 --card --replay for a session with no card writes one" "$CWT" 0 "orientation — $NONCE-t5 · written " --card --replay --session "$NONCE-t5"
grep -q "^orientation — $NONCE-t5 · written .* · by manifest-check.sh --card --replay$" "$(read_card_copy "$CCLONE" "$NONCE-t5")" \
  && { echo "ok   AC5 the replay-written card names --card --replay as its writer"; pass=$((pass+1)); } \
  || { echo "FAIL AC5 the replay-written card names --card --replay as its writer"; head -1 "$(read_card_copy "$CCLONE" "$NONCE-t5")" | sed 's/^/    /'; fail=$((fail+1)); }
check_eq "AC5 the replay-written card resolves the node cell" "node — q · $CUSER" "$(read_cell node "$NONCE-t5")"
check_eq "AC5 the replay-written card is followed by one now — line" "1" "$(grep -c '^now — ' "$CARD_OUT")"

# TOOL-dDeclaredLoop-8 AC6 — the card's second line is the `keys —` cell over the loop kit's
# `claims.py card-keys`, found as the checker finds it; with the clone's copy hidden it reads skipped:
# and the card still writes. RED against a `render_card` that prints no `keys —` cell.
check_eq "DL8 AC6 the card's second line opens keys — view k1:" "keys — view k1:" "$(sed -n 2p "$(read_card_copy "$CCLONE" "$NONCE-t1")" | grep -o '^keys — view k1:')"
dl_ck=$(ROOT="$CWT" MC_DIR="${CHECK%/*}" resolve_kit_file loop claims.py)
[ -n "$dl_ck" ] && mv "$dl_ck" "$TMP/claims.py.hidden"
run_card "DL8 AC6 --card --write with the loop kit hidden" "$CWT" 0 "keys — skipped: no loop kit resolves in this tree" --card --write --session "$NONCE-k6"
check_eq "DL8 AC6 ...and the card is written, the skipped cell its second line" "keys — skipped: no loop kit resolves in this tree" "$(sed -n 2p "$(read_card_copy "$CCLONE" "$NONCE-k6")")"
[ -n "$dl_ck" ] && mv "$TMP/claims.py.hidden" "$dl_ck"
# AC7 — a replay in a worktree after a commit moved its HEAD names that worktree's toplevel, reads the
# view key re-derived, re-renders the `tree —` cell and keeps the stored TAIL (its READY line and
# `## route`) and `claims —` cell byte for byte; a second replay over the unmoved tree reads fresh and
# leaves the file byte-identical. The TAIL is written into the stored card here, as an append would.
# RED against a replay that prints the stored card whatever the key.
CWT3="$TMP/card-wt3"; git -C "$CCLONE" worktree add -q "$CWT3" -b card-wt3
run_card "DL8 AC7 setup: --card --write in a third worktree" "$CWT3" 0 - --card --write --session "$NONCE-k7"
sed 's/^READY — none yet$/## route\n- build: zCardFixture\nREADY — kickoff · base 0000000/' "$(read_card_copy "$CCLONE" "$NONCE-k7")" > "$TMP/k7.x" \
  && write_card_view "$CCLONE" "$NONCE-k7" < "$TMP/k7.x"
cp "$(read_card_copy "$CCLONE" "$NONCE-k7")" "$TMP/k7.before"
git -C "$CWT3" commit -q --allow-empty --no-verify -m "move the third worktree's HEAD"
wt3_top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT3" rev-parse --show-toplevel); wt3_head=$(git -C "$CWT3" rev-parse HEAD)
run_card "DL8 AC7 --card --replay after the commit" "$CWT3" 0 "· $wt3_top · keys view re-derived · remote evidence" --card --replay --session "$NONCE-k7"
check_eq "DL8 AC7 the TAIL, READY line and route included, is byte-identical" "$(awk '/^## route/,0' "$TMP/k7.before")" "$(awk '/^## route/,0' "$(read_card_copy "$CCLONE" "$NONCE-k7")")"
check_eq "DL8 AC7 the claims — cell is the stored one" "$(grep -m1 '^claims — ' "$TMP/k7.before")" "$(grep -m1 '^claims — ' "$(read_card_copy "$CCLONE" "$NONCE-k7")")"
check_eq "DL8 AC7 the tree — cell names the moved HEAD" "1" "$(grep -c "^tree — .* · BASE $wt3_head · " "$(read_card_copy "$CCLONE" "$NONCE-k7")")"
cp "$(read_card_copy "$CCLONE" "$NONCE-k7")" "$TMP/k7.after"
run_card "DL8 AC7 a second replay over the unmoved tree reads fresh" "$CWT3" 0 "· $wt3_top · keys view fresh · remote evidence" --card --replay --session "$NONCE-k7"
cmp -s "$TMP/k7.after" "$(read_card_copy "$CCLONE" "$NONCE-k7")" && { echo "ok   DL8 AC7 the fresh replay leaves the card byte-identical"; pass=$((pass+1)); } \
  || { echo "FAIL DL8 AC7 the fresh replay leaves the card byte-identical"; diff "$TMP/k7.after" "$(read_card_copy "$CCLONE" "$NONCE-k7")" | sed 's/^/    /'; fail=$((fail+1)); }

# ---- the card file (PLAY-dOrderedCharter-8 S2, S3) -------------------------------------------------
# The stored card rendered, inside its level-1 envelope, into the tree of the SessionStart payload's
# `cwd`: run from the clone's primary tree with the second worktree as `cwd`, so a file landing in the
# tree the verb ran in is a red. The envelope lines are spelled here, not derived: this suite ships
# beside the checker, and the lib dir their canonical lives in travels to nobody.
CF_REL=.claude/orientation-card.md
CF_SID="$NONCE-cf1"
printf -v CF_PAYLOAD '{"session_id":"%s","cwd":"%s","hook_event_name":"SessionStart"}' "$CF_SID" "$CWT2"
check_card_file() {   # $1=name: the opener, the owner line (no transcript_path in the payload), the stored card's bytes, the closer
  { printf '[%s · Level 1 · %s]\n' "$CF_REL" "the build's card: where this session stands; level 0 outranks it"
    printf 'card-owner — %s · absent\n' "$CF_SID"
    cat "$(read_card_copy "$CCLONE" "$CF_SID")"; printf '[/%s]\n' "$CF_REL"; } > "$TMP/cf.want"
  cmp -s "$TMP/cf.want" "$CWT2/$CF_REL" && { echo "ok   $1"; pass=$((pass+1)); } \
    || { echo "FAIL $1"; diff "$TMP/cf.want" "$CWT2/$CF_REL" 2>&1 | sed 's/^/    /'; fail=$((fail+1)); }
}
run_card_file() {   # $1=verb: the verb from the primary tree with the payload on stdin; exit to $got
  (cd "$CCLONE" && printf '%s\n' "$CF_PAYLOAD" | bash "$CHECK" --card "--$1" > "$CARD_OUT" 2>&1); got=$?
}
run_card_file write
check_eq "card file AC2: --card --write with a payload exits 0" "0" "$got"
# KICK-dReboundCard-1 AC1: the stored card's tree cell names the payload's worktree, not the primary
# tree the verb ran in. RED at 8eb20618, whose cell names the clone's primary tree.
check_eq "dReboundCard AC1: the tree cell names the payload's worktree" \
  "tree — $(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT2" rev-parse --show-toplevel) · worktree · branch card-wt2 · BASE $(git -C "$CWT2" rev-parse HEAD) · " \
  "$(grep -m1 '^tree — ' "$(read_card_copy "$CCLONE" "$CF_SID")" | grep -o '^tree — .* · BASE [0-9a-f]* · ')"
check_card_file "card file AC2: the payload's worktree holds the envelope around the stored card"
[ ! -e "$CCLONE/$CF_REL" ] && { echo "ok   card file AC2: the primary tree, where the verb ran, holds no card file"; pass=$((pass+1)); } \
  || { echo "FAIL card file AC2: the primary tree, where the verb ran, holds no card file"; fail=$((fail+1)); }
check_eq "card file AC4: git status lists no card file" "" "$(git -C "$CWT2" status --porcelain --untracked-files=all | grep orientation-card)"
run_card_file write
check_eq "card file AC4: the clone's exclude carries the line once after two writes" "1" "$(grep -cxF "/$CF_REL" "$CCLONE/.git/info/exclude")"
run_card_file replay
check_card_file "card file AC3: the replay re-renders it"
(cd "$CWT2" && printf -- '- TOOL-zCardFixture-10\n' | bash "$CHECK" --card --append --session "$CF_SID" > "$CARD_OUT" 2>&1); got=$?
check_eq "card file AC3: the append, in the worktree, exits 0" "0" "$got"
check_card_file "card file AC3: the append re-renders it"
check_eq "card file AC3: the re-rendered file carries the appended line" "1" "$(grep -cx -- '- TOOL-zCardFixture-10' "$CWT2/$CF_REL")"
# PLAY-dOrderedCharter-49 S54: a second session writing a card into the same tree leaves the first's card,
# its owner line naming the first, and prints the one skipped: line naming the owner. The first session
# writes again with a transcript touched now, since an owner with none is dead (PLAY-dOrderedCharter-54).
: > "$TMP/cf1.jsonl"
printf -v CF_PAYLOAD '{"session_id":"%s","cwd":"%s","transcript_path":"%s","hook_event_name":"SessionStart"}' "$CF_SID" "$CWT2" "$TMP/cf1.jsonl"
run_card_file write
printf -v CF_PAYLOAD2 '{"session_id":"%s","cwd":"%s","hook_event_name":"SessionStart"}' "$NONCE-cf2" "$CWT2"
cp "$CWT2/$CF_REL" "$TMP/cf.first"
(cd "$CCLONE" && printf '%s\n' "$CF_PAYLOAD2" | bash "$CHECK" --card --write > "$CARD_OUT" 2>&1); got=$?
check_eq "card owner: a second session's --card --write exits 0" "0" "$got"
check_eq "card owner: it prints the skip line naming the first session" "1" \
  "$(grep -cxF "card-file — skipped: another live session $CF_SID owns this tree" "$CARD_OUT")"
cmp -s "$TMP/cf.first" "$CWT2/$CF_REL" && { echo "ok   card owner: the first session's card survives"; pass=$((pass+1)); } \
  || { echo "FAIL card owner: the first session's card survives"; diff "$TMP/cf.first" "$CWT2/$CF_REL" | sed 's/^/    /'; fail=$((fail+1)); }
# Unwritable: the path a directory. Each verb keeps its exit and prints one skipped: line.
rm -f "$CWT2/$CF_REL"; mkdir "$CWT2/$CF_REL"
for cf_verb in write replay; do
  run_card_file "$cf_verb"
  check_eq "card file AC3: --$cf_verb over an unwritable card file exits 0 with one skipped: line" "0 1" "$got $(grep -c '^card-file — skipped: ' "$CARD_OUT")"
done
(cd "$CWT2" && printf -- '- TOOL-zCardFixture-10\n' | bash "$CHECK" --card --append --session "$CF_SID" > "$CARD_OUT" 2>&1); got=$?
check_eq "card file AC3: --append over an unwritable card file exits 0 with one skipped: line" "0 1" "$got $(grep -c '^card-file — skipped: ' "$CARD_OUT")"
rmdir "$CWT2/$CF_REL"
# KICK-dReboundCard-5 M3 — over the third worktree DL8 AC7 added, which no later arm reads, so worktree B's
# card files and owners stay as the arms below compare them: a write from the clone with GIT_DIR exported
# and the payload's `cwd` naming the third worktree reads that worktree's state as it located it. RED at
# e2b506d8, whose cell names the clone's branch.
printf -v rb5_payload '{"session_id":"%s","cwd":"%s","hook_event_name":"SessionStart"}' "$NONCE-rb5g" "$CWT3"
(cd "$CCLONE" && printf '%s\n' "$rb5_payload" | GIT_DIR="$CCLONE/.git" bash "$CHECK" --card --write > "$CARD_OUT" 2>&1); got=$?
check_eq "RB5 M3 a write under an exported GIT_DIR with a payload naming the third worktree exits 0" "0" "$got"
check_eq "RB5 M3 ...and its tree cell names that worktree's branch and HEAD" \
  "tree — $wt3_top · worktree · branch card-wt3 · BASE $(git -C "$CWT3" rev-parse HEAD) · " \
  "$(grep -m1 '^tree — ' "$(read_card_copy "$CCLONE" "$NONCE-rb5g")" | grep -o '^tree — .* · BASE [0-9a-f]* · ')"
# KICK-dReboundCard-5 M6, dReboundCard-1 AC4 — the `drift —` cell keeps the hook tree's HEAD while the
# `tree —` cell names the payload's: a history naming the clone's HEAD, the third worktree a commit
# further on. A pin, green at e2b506d8; red with render_tree_cell's HEAD locals removed, which leaks
# the worktree's HEAD into the drift comparison. The history is removed after, as no other arm keeps one here.
git -C "$CWT3" commit -q --allow-empty --no-verify -m "rb5: the third worktree a commit further on"
rb5_dh="$CCLONE/.git/drift-history.tsv"
{ printf '#utc\tsha\tbase_ref\tbase_sha\tsignal\tstate\tvalue\tof\tkey_hash\n'
  printf '2026-12-14T00:00:00Z\t%s\torigin/main\tx\tsigLive\tlive\t1\t2\t-\n' "$(git -C "$CCLONE" rev-parse HEAD)"; } > "$rb5_dh"
printf -v rb5_payload '{"session_id":"%s","cwd":"%s","hook_event_name":"SessionStart"}' "$NONCE-rb5d" "$CWT3"
(cd "$CCLONE" && printf '%s\n' "$rb5_payload" | bash "$CHECK" --card --write > "$CARD_OUT" 2>&1); got=$?
check_eq "RB5 M6 a write with the payload naming the third worktree over a history at the clone's HEAD exits 0" "0" "$got"
check_eq "RB5 M6 ...and its drift — cell reads HEAD" "1" "$(grep -m1 '^drift — ' "$(read_card_copy "$CCLONE" "$NONCE-rb5d")" | grep -c ' · HEAD · ')"
check_eq "RB5 M6 ...while its tree — cell names the third worktree's HEAD" "1" \
  "$(grep -m1 '^tree — ' "$(read_card_copy "$CCLONE" "$NONCE-rb5d")" | grep -c " · BASE $(git -C "$CWT3" rev-parse HEAD) · ")"
rm -f "$rb5_dh"

# ---- the card file's owner (PLAY-dOrderedCharter-54) ----------------------------------------------
# One scratch repository, a folder of transcripts and one payload per session. The owner line names
# the session and its transcript; another session's owner is live while that transcript moved within
# CARD_OWNER_BOUND, and a dead owner's card, or any owner under a `clear` payload, is taken over with
# one printed line. Staged red by reading every other owner as live (AC4), by ignoring `source` (AC5),
# or by recording `absent` on a session's own payload-less write (AC2).
mkrepo owner; OW="$R"; OW_FILE="$OW/$CF_REL"; OWT="$TMP/owner-tx"; mkdir -p "$OWT"
# write_owner_payload <stem> <sid> <transcript> [source] — $TMP/<stem>.json, the transcript in its native
# spelling with JSON's doubled backslashes where cygpath gives one; OW_TX the `/` spelling the line holds.
write_owner_payload() {
  local p=$3
  command -v cygpath >/dev/null 2>&1 && p=$(cygpath -w "$3")
  printf '{"session_id":"%s","cwd":"%s","transcript_path":"%s","source":"%s","hook_event_name":"SessionStart"}\n' \
    "$2" "$OW" "${p//\\/\\\\}" "${4:-startup}" > "$TMP/$1.json"
  OW_TX=${p//\\//}
}
run_owner_card() { (cd "$OW" && bash "$CHECK" --card "$@" > "$CARD_OUT" 2>&1); got=$?; }   # stdin is the caller's
read_owner_line() { sed -n 2p "$OW_FILE" | tr -d '\r'; }
# write_owner_card <line> — the kept card with its second line replaced, or dropped when <line> is empty.
write_owner_card() { { head -n 1 "$TMP/ow.keep"; [ -z "$1" ] || printf '%s\n' "$1"; tail -n +3 "$TMP/ow.keep"; } > "$OW_FILE"; }
write_owner_payload s1 s1 "$OWT/t1.jsonl"; OW_T1=$OW_TX
write_owner_payload s1b s1 "$OWT/t1b.jsonl"; OW_T1B=$OW_TX
write_owner_payload s2 s2 "$OWT/t2.jsonl"; OW_T2=$OW_TX
write_owner_payload s2-clear s2 "$OWT/t2.jsonl" clear
: > "$OWT/t1.jsonl"; : > "$OWT/t1b.jsonl"; : > "$OWT/t2.jsonl"
run_owner_card --write < "$TMP/s1.json"
check_eq "owner AC1: a payload's write names the session and its transcript, spelled with /" "0|card-owner — s1 · $OW_T1" "$got|$(read_owner_line)"
cp "$OW_FILE" "$TMP/ow.keep"
run_owner_card --replay --session s1 </dev/null
check_eq "owner AC2: the owner's payload-less replay keeps its transcript" "card-owner — s1 · $OW_T1" "$(read_owner_line)"
mkrepo owner3
(cd "$R" && bash "$CHECK" --card --write --session s3 </dev/null > "$CARD_OUT" 2>&1)
check_eq "owner AC2: a first payload-less write records absent" "card-owner — s3 · absent" "$(sed -n 2p "$R/$CF_REL" | tr -d '\r')"
touch "$OWT/t1.jsonl"; write_owner_card "card-owner — s1 · $OW_T1"
run_owner_card --write < "$TMP/s2.json"
check_eq "owner AC3: a live owner's card is skipped, naming it, and kept" \
  "1|card-owner — s1 · $OW_T1" "$(grep -cxF 'card-file — skipped: another live session s1 owns this tree' "$CARD_OUT")|$(read_owner_line)"
# The age is read at the write, so it may pass 3600 by the seconds the write itself took, and no more.
ow_t0=$EPOCHSECONDS; touch -d "@$((ow_t0 - 3600))" "$OWT/t1.jsonl"; write_owner_card "card-owner — s1 · $OW_T1"
run_owner_card --write < "$TMP/s2.json"
ow_age=$(sed -n 's/^card-file — took over: session s1 · transcript \([0-9]*\)s old$/\1/p' "$CARD_OUT")
check_eq "owner AC4: a transcript dated 3600 s back is a dead owner, taken over, its age 3600 s and the write's own" \
  "card-owner — s2 · $OW_T2|1" "$(read_owner_line)|$([ -n "$ow_age" ] && (( ow_age >= 3600 && ow_age <= 3600 + EPOCHSECONDS - ow_t0 )) && echo 1)"
rm -f "$OWT/t1.jsonl"
for ow_case in "card-owner — s1 · $OW_T1|s1" "card-owner — s1 · absent|s1" "card-owner — s1|s1" "|none"; do
  write_owner_card "${ow_case%|*}"
  run_owner_card --write < "$TMP/s2.json"
  check_eq "owner AC4: '${ow_case%|*}' is a dead owner, taken over" \
    "card-owner — s2 · $OW_T2|1" "$(read_owner_line)|$(grep -cxF "card-file — took over: session ${ow_case##*|} · transcript absent" "$CARD_OUT")"
done
: > "$OWT/t1.jsonl"; write_owner_card "card-owner — s1 · $OW_T1"
run_owner_card --write < "$TMP/s2-clear.json"
check_eq "owner AC5: a clear payload takes over a live owner's card" \
  "card-owner — s2 · $OW_T2|1" "$(read_owner_line)|$(grep -cxF 'card-file — took over: session s1 · source clear' "$CARD_OUT")"
write_owner_card "card-owner — s1 · $OW_T1"
run_owner_card --write < "$TMP/s1b.json"
check_eq "owner AC6: the owner's own write with a new transcript records it, printing no verdict" \
  "card-owner — s1 · $OW_T1B|0" "$(read_owner_line)|$(grep -cE '^card-file — (skipped|took over):' "$CARD_OUT")"

# AC6 — --path prints one line and touches nothing.
run_card "AC6 --card --path prints the card's path, the session binding's (TOOL-dWellOiledMachine-38 AC2)" "$CWT" 0 "/gov/session-bindings/$NONCE-t6.md" --card --path --session "$NONCE-t6"
check_eq "AC6 --card --path prints exactly one line" "1" "$(wc -l < "$CARD_OUT" | tr -d '[:space:]')"
[ ! -s "$(read_card_copy "$CCLONE" "$NONCE-t6")" ] && { echo "ok   AC6 --card --path wrote no card"; pass=$((pass+1))
 } || { echo "FAIL AC6 --card --path wrote no card"; fail=$((fail+1)); }
# TOOL-dWellOiledMachine-38 S5, the legacy arm: with no binding, the retired per-session card is the card read,
# an upgrade step; once it is gone, the session has no card.
mkdir -p "$CCLONE/.git/orientation"
printf 'orientation — %s · written 2026-09-14T00:00:00+0000 · by manifest-check.sh --card --write\n- `skills/session-kickoff/SKILL.md`\nREADY — none yet\n' "$NONCE-tL" \
  > "$CCLONE/.git/orientation/$NONCE-tL.md"
run_card "WOM38 AC6 --card --check reads the legacy card where no binding holds one" "$CWT" 0 - --card --check --session "$NONCE-tL"
rm -f "$CCLONE/.git/orientation/$NONCE-tL.md"
run_card "WOM38 AC6 ...and with the legacy card gone the session has none" "$CWT" 2 "no card for session $NONCE-tL at " --card --check --session "$NONCE-tL"

# TOOL-dWellOiledMachine-73 — the card with no runtime kit: a base repo with its runtime copy removed, so no
# session_binding.py resolves, stores the card at its legacy home <common-dir>/orientation/<sid>.md and says so
# once, `--card --path` prints that file, and the write gate admits a routed write on that card as it does on a
# binding's. Staged red by a door that stores through `put-card` unconditionally, which leaves no card here.
# WHAT THIS DOES NOT CHECK: a kit found with no Python to run it (unit 90's), and the gate's other rows.
mkrepo nokit; NK=$R; rm -rf "${NK:?}/${MC_RT##*/}"
run_card "WOM73 AC1 --card --write with no runtime kit says the legacy home" "$NK" 0 "card — legacy home · runtime kit not installed" --card --write --session "$NONCE-n1"
check_eq "WOM73 AC1 the card is at the legacy home, no binding is written, and the line prints once" "present|absent|1" \
  "$([ -s "$NK/.git/orientation/$NONCE-n1.md" ] && echo present || echo absent)|$([ -e "$NK/.git/gov/session-bindings/$NONCE-n1.md" ] && echo present || echo absent)|$(grep -c '^card — legacy home' "$CARD_OUT")"
if extract_card_lines "$CARD_OUT" | grep -v '^card — legacy home' | cmp -s - "$NK/.git/orientation/$NONCE-n1.md"; then echo "ok   WOM73 AC1 stdout is the legacy card's bytes, then the home line"; pass=$((pass+1)); else
  echo "FAIL WOM73 AC1 stdout is the legacy card's bytes, then the home line"; extract_card_lines "$CARD_OUT" | diff - "$NK/.git/orientation/$NONCE-n1.md" | sed 's/^/    /'; fail=$((fail+1)); fi
run_card "WOM73 AC1 --card --path prints the legacy file" "$NK" 0 "/orientation/$NONCE-n1.md" --card --path --session "$NONCE-n1"
# AC2: each repo routes one buildable unit on its card, the no-kit one in its legacy file and the kit one in its
# binding, and the gate decides a product write in each; a session with no card is refused, the arm's liveness.
mkrepo kitroute; KR=$R
run_card "WOM73 AC2 --card --write with the runtime kit" "$KR" 0 - --card --write --session "$NONCE-n2"
wom73_sg=$(ROOT="$GOVROOT" MC_DIR="${CHECK%/*}" resolve_kit_file hooks scratch-guard.js)
if ! command -v node >/dev/null 2>&1 || [ -z "$wom73_sg" ]; then
  echo "skip WOM73 AC2 the write gate on a no-kit card: no node, or no scratch-guard.js resolves beside this checker"
else
  wom73_spec=memory/builds/zNoKit/spec/2026-12-07-spec-TOOL-zNoKit-1.md
  wom73_route=$'## route\n- build: zNoKit\n- unit: TOOL-zNoKit-1 · spec '"$wom73_spec"
  for r in "$NK" "$KR"; do
    mkdir -p "$r/${wom73_spec%/*}" "$r/src"
    printf 'MEMORY_ROOT=memory\nROUTED_PATHS=src/\n' > "$r/.memory-tree.conf"
    printf '# TOOL-zNoKit-1 — a fixture unit\n\n**Status:** INPROGRESS · rev-1 · 2026-12-07 · node z · Tier-1\n' > "$r/$wom73_spec"
    commit_all "$r" "a routed unit"
  done
  awk -v r="$wom73_route" '/^READY — /{ print r } { print }' "$NK/.git/orientation/$NONCE-n1.md" > "$TMP/wom73.card" \
    && cp "$TMP/wom73.card" "$NK/.git/orientation/$NONCE-n1.md"
  awk -v r="$wom73_route" '/^READY — /{ print r } { print }' "$(read_card_copy "$KR" "$NONCE-n2")" | write_card_view "$KR" "$NONCE-n2" >/dev/null 2>&1
  # read_route_verdict <tree> <sid> — the gate's answer to a Write under src/: allow, deny or witness.
  read_route_verdict() {
    (cd "$1" && node -e "const g = require(process.argv[1]); const W = process.cwd();
      const v = g.checkRouted({ tool_name: 'Write', tool_input: { file_path: W + '/src/a.txt' }, cwd: W, session_id: process.argv[2] }, { CLAUDE_PROJECT_DIR: W });
      console.log(v === null ? 'allow' : v.deny ? 'deny' : 'witness')" "$wom73_sg" "$2" 2>&1)
  }
  check_eq "WOM73 AC2 the gate admits the routed write on the legacy card and on the binding, and refuses a session with none" \
    "allow|allow|deny" "$(read_route_verdict "$NK" "$NONCE-n1")|$(read_route_verdict "$KR" "$NONCE-n2")|$(read_route_verdict "$NK" "$NONCE-n0")"
fi

# AC7 — the cap forced under the startup card's size: a refusal naming cap and overage, no file.
(cd "$CWT" && CARD_CAP_BYTES=100 bash "$CHECK" --card --write --session "$NONCE-t7" </dev/null > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q "over the 100-byte cap" "$CARD_OUT" && [ ! -s "$(read_card_copy "$CCLONE" "$NONCE-t7")" ] \
  && { echo "ok   AC7 a card over CARD_CAP_BYTES is refused with exit 2, naming the cap, and leaves no file"; pass=$((pass+1)); } \
  || { echo "FAIL AC7 a card over CARD_CAP_BYTES is refused with exit 2, naming the cap, and leaves no file (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# The arm above proves the mechanism for 100, a value it substituted. The SHIPPED value is the
# spec's 8192, the one constant the append verb of the next unit refuses against too, and a
# startup card cannot reach it — so the value is pinned by reading it, or a silent edit to the
# default would leave every arm here green.
grep -qE '^CARD_CAP_BYTES=\$\{CARD_CAP_BYTES:-8192\}$' "$CHECK" \
  && { echo "ok   AC7 the shipped CARD_CAP_BYTES default is 8192"; pass=$((pass+1)); } \
  || { echo "FAIL AC7 the shipped CARD_CAP_BYTES default is 8192"; grep -n '^CARD_CAP_BYTES=' "$CHECK" | sed 's/^/    /'; fail=$((fail+1)); }
# TOOL-dWellOiledMachine-12 AC3 — a hook run (the session id from the payload on stdin) never ends silent: an
# over-cap render prints `card — not delivered` and the `now —` line at exit 0, where the hand-run above exits 2.
printf '{"session_id":"%s-h7","source":"compact","hook_event_name":"SessionStart"}' "$NONCE" \
  | (cd "$CWT" && CARD_CAP_BYTES=100 bash "$CHECK" --card --replay > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && grep -q '^card — not delivered · .*over the 100-byte cap' "$CARD_OUT" && grep -q '^now — HEAD ' "$CARD_OUT" \
  && { echo "ok   WOM12 AC3 a hook-run replay over the cap says card — not delivered and now —, exit 0"; pass=$((pass+1)); } \
  || { echo "FAIL WOM12 AC3 a hook-run replay over the cap says card — not delivered and now —, exit 0 (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# AC8 — with no measured reattach-cap-bytes row the card's `cap —` line says CARD_CAP_BYTES stands alone.
grep -q '^cap — [0-9]* bytes · CARD_CAP_BYTES alone: ' "$(read_card_copy "$CCLONE" "$NONCE-t5")" \
  && { echo "ok   WOM12 AC8 a card read under no measured reattach-cap-bytes names CARD_CAP_BYTES on its cap — line"; pass=$((pass+1)); } \
  || { echo "FAIL WOM12 AC8 a card read under no measured reattach-cap-bytes names CARD_CAP_BYTES on its cap — line"; sed 's/^/    /' "$(read_card_copy "$CCLONE" "$NONCE-t5")"; fail=$((fail+1)); }

# The dispatch itself: --card with no verb refuses; --write WITHOUT --card still reaches the manifest
# catch-all exactly as before this verb family existed.
run_card "--card with no verb → exit 2" "$CWT" 2 "--card needs one of --write, --replay, --path, --append, --check, --publish, --follow, --lookup, --pointers, --boundary, --rebind or --fixture-run" --card --session "$NONCE-t8"
run_card "--write without --card is still a manifest path argument" "$CWT" 2 "'--write' not found" --write

# AC9 — no fetch and no ref move: a remote one commit ahead, refs identical after, no FETCH_HEAD.
mkrepo aheadremote; AHEAD_R="$R"
git clone -q "$AHEAD_R" "$TMP/aheadlocal" 2>/dev/null; write_card_store "$TMP/aheadlocal"
echo ahead > "$AHEAD_R/ahead.txt"; commit_all "$AHEAD_R" "remote moves ahead"
h_before=$(git -C "$TMP/aheadlocal" rev-parse HEAD); o_before=$(git -C "$TMP/aheadlocal" rev-parse origin/main)
rm -f "$TMP/aheadlocal/.git/FETCH_HEAD"
run_card "AC9 --card --write in a repo whose remote is ahead, and with no manifest at all" "$TMP/aheadlocal" 0 "node — UNKNOWN: no registry" --card --write --session "$NONCE-t9"
check_eq "AC9 HEAD and origin/main are unchanged after the card" "$h_before $o_before" \
  "$(git -C "$TMP/aheadlocal" rev-parse HEAD) $(git -C "$TMP/aheadlocal" rev-parse origin/main)"
[ ! -e "$TMP/aheadlocal/.git/FETCH_HEAD" ] && { echo "ok   AC9 no FETCH_HEAD was written"; pass=$((pass+1)); } || { echo "FAIL AC9 no FETCH_HEAD was written"; fail=$((fail+1)); }
check_eq "AC9 a primary tree's card says primary" "tree — $(unset GIT_DIR GIT_WORK_TREE; git -C "$TMP/aheadlocal" rev-parse --show-toplevel) · primary · branch main · BASE $h_before · clean" "$(grep -m1 '^tree — ' "$(read_card_copy "$TMP/aheadlocal" "$NONCE-t9")")"

# AC10 — no .memory-tree.conf: exit 0 and a skipped: live cell, never a refusal.
mkrepo noconf; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
run_card "AC10 --card --write with no .memory-tree.conf exits 0" "$R" 0 "live — skipped: no .memory-tree.conf in this tree" --card --write --session "$NONCE-t10"

# KICK-aMendedFleet-1 — the `drift —` cell over a hand-written history in the common dir: two
# groups (the cell names the SECOND), then a replay after a third group, an absent file, a header
# missing `signal`, and a truncated last line. Staged red by deleting the `derive_drift_line` call.
mkrepo drifthist; DH="$R/.git/drift-history.tsv"; dh_head=$(head_sha "$R")
{ printf '#utc\tsha\tbase_ref\tbase_sha\tsignal\tstate\tvalue\tof\tkey_hash\n'
  printf '2026-10-01T00:00:00Z\taaaaaaaabbbbbbbb\torigin/main\tx\tsigOld\tlive\t9\t9\th\n'
  for r in 'sigLive\tlive\t2\t76' 'sigZero\tlive\t0\t10' 'sigDead\tdead\t0\t0'; do
    printf "2026-10-02T00:00:00Z\t%s\torigin/main\tx\t$r\t-\n" "$dh_head"; done; } > "$DH"
dh_want="drift — last bar 2026-10-02T00:00:00Z at ${dh_head:0:8} · HEAD · 3 signals · 1 nonzero · 1 dead · sigDead DEAD, sigLive=2/76"
read_drift_cell() { grep -m1 '^drift — ' "$(read_card_copy "$R" "$NONCE-$1")"; }
run_card "drift cell: --card --write over a two-group history" "$R" 0 - --card --write --session "$NONCE-t76a"
check_eq "drift cell: the LAST group's utc, sha, counts and names, dead first" "$dh_want" "$(read_drift_cell t76a)"
check_eq "drift cell: sits after worktrees — and before live —" "worktrees drift live" \
  "$(grep -oE '^(worktrees|drift|live) — ' "$(read_card_copy "$R" "$NONCE-t76a")" | cut -d' ' -f1 | tr '\n' ' ' | sed 's/ $//')"
printf '2026-10-03T00:00:00Z\t%s\to\tx\tsigNew\tdead\t0\t0\t-\n' "$dh_head" >> "$DH"
run_card "drift cell: --card --replay after a third group" "$R" 0 - --card --replay --session "$NONCE-t76a"
check_eq "drift cell: the replay prints the stored cell, not the new group" "$dh_want" "$(grep -m1 '^drift — ' "$CARD_OUT")"
head -n 5 "$DH" > "$TMP/dh.keep"; rm -f "$DH"
run_card "drift cell: an absent history is a skipped: line at exit 0" "$R" 0 "drift — skipped: no drift-history.tsv in the git common dir" --card --write --session "$NONCE-t76b"
sed '1s/\tsignal\t/\tsignalX\t/' "$TMP/dh.keep" > "$DH"
run_card "drift cell: a header lacking signal is UNKNOWN naming it" "$R" 0 "drift — UNKNOWN: drift-history.tsv header lacks signal" --card --write --session "$NONCE-t76c"
{ cat "$TMP/dh.keep"; printf '2026-10-04T00:00:00Z\tdeadbeef\to'; } > "$DH"
run_card "drift cell: a truncated last line is a write in progress" "$R" 0 - --card --write --session "$NONCE-t76d"
check_eq "drift cell: the truncated line is not counted" "$dh_want" "$(read_drift_cell t76d)"

# KICK-aMendedFleet-2 — the `overlaps —` cell over a stub driver the resolver finds at the repo's
# own unattended kit driver: no conf, an answer of seven rows, a refusal, and a driver that
# outlives a one-second bound. Staged red by deleting the `derive_overlaps_line` call.
mkrepo ovcell
run_card "overlaps cell: no .unattended.conf is a skipped: line at exit 0" "$R" 0 "overlaps — skipped: no .unattended.conf in this tree" --card --write --session "$NONCE-t77a"
ov_kit=unattended; ov_drv="$R/$ov_kit/$ov_kit.sh"; mkdir -p "$R/$ov_kit"; : > "$R/.unattended.conf"
ov_head="unattended: overlap probe — 7 unmerged remote ref(s) read as of this clone's last fetch, 0 aged out past 14 days, 0 unreadable, 7 sharing a path; this run is NOT blocked"
{ printf '#!/usr/bin/env bash\n[ "$1" = --overlaps ] || exit 3\necho "%s"\n' "$ov_head"
  printf 'for i in 1 2 3 4 5 6 7; do echo "  origin/b$i · deadbeef · 0d old · 1 shared: src/x.sh (diff)"; done\n'; } > "$ov_drv"
commit_all "$R" "the stub driver and an empty conf"
run_card "overlaps cell: --card --write over a driver that answers" "$R" 0 - --card --write --session "$NONCE-t77b"
check_eq "overlaps cell: the probe's first line prints verbatim" "overlaps — $ov_head" "$(grep -m1 '^overlaps — ' "$(read_card_copy "$R" "$NONCE-t77b")")"
check_eq "overlaps cell: five rows, indented by two spaces" "5" "$(grep -c '^  origin/b' "$(read_card_copy "$R" "$NONCE-t77b")")"
check_eq "overlaps cell: the rest are counted" "  … 2 more" "$(grep -m1 '^  … ' "$(read_card_copy "$R" "$NONCE-t77b")")"
check_eq "overlaps cell: sits after drift — and before live —" "worktrees drift overlaps live" \
  "$(grep -oE '^(worktrees|drift|overlaps|live) — ' "$(read_card_copy "$R" "$NONCE-t77b")" | cut -d' ' -f1 | tr '\n' ' ' | sed 's/ $//')"
printf '#!/usr/bin/env bash\necho "unattended: a stub refusal"; exit 2\n' > "$ov_drv"
run_card "overlaps cell: a refusing driver is a skipped: line naming its first line" "$R" 0 "overlaps — skipped: unattended: a stub refusal" --card --write --session "$NONCE-t77c"
printf '#!/usr/bin/env bash\nsleep 5\n' > "$ov_drv"
export CARD_OVERLAP_BOUND=1
run_card "overlaps cell: a driver past the bound is unknown, not none" "$R" 0 "overlaps — skipped: --overlaps did not answer within 1s" --card --write --session "$NONCE-t77d"
unset CARD_OVERLAP_BOUND

# PLAY-dOrderedCharter-4 — the replay's `map —` block over a stub instruction map the resolver finds as
# the repo's one tracked `instruction_units.py`: no module, a map of two known lines (an envelope pair),
# a refusal, and a map that outlives a one-second bound. Each replay is the block, the stored card's
# bytes, then one `now —` line; the startup writer prints no map. Staged red by moving the
# `derive_map_block` call after the card in `print_replay`.
# check_replay <name> <session> <want first lines> — $CARD_OUT against the stored card, one now — line.
check_replay() {
  local n s="$TMP/card.out.s"; n=$(printf '%s\n' "$3" | wc -l | tr -d '[:space:]')
  extract_card_lines "$CARD_OUT" > "$s"
  check_eq "$1: the map's lines come first" "$3" "$(head -n "$n" "$s")"
  check_eq "$1: then the stored card's bytes, the position and context lines, one now — line, then the next — line" \
    "$(<"$(read_card_copy "$R" "$NONCE-$2")")"$'\n'"$REPLAY_STATE|1|now|next" \
    "$(sed -n "$((n + 1)),\$p" "$s" | sed '$d')|$(grep -c '^now — ' "$s")|$(tail -1 "$s" | cut -c1-3)|$(tail -1 "$CARD_OUT" | cut -c1-4)"
}
mkrepo mapnone
run_card "map block: setup, a card with no playbook module" "$R" 0 - --card --write --session "$NONCE-t79a"
run_card "map block: no module replays at exit 0" "$R" 0 - --card --replay --session "$NONCE-t79a"
check_replay "map block: no module" t79a "map — skipped: no playbook instruction map resolves in this tree"
mkrepo mapcell; mp_kit=playbook; mp_mod="$R/$mp_kit/instruction_units.py"; mkdir -p "$R/$mp_kit"
mp_two=$'[AGENTS.md · Level 0 · a stub map]\n[/AGENTS.md]'
# The stub prints for the `map` verb alone: a card write calls the `pockets` verb of the same module
# (TOOL-dPlacedRequest-9 S4), and a stub printing for any argv would land its lines in that section.
printf 'import sys\nif sys.argv[1:2] == ["map"]:\n    print("[AGENTS.md · Level 0 · a stub map]")\n    print("[/AGENTS.md]")\n' > "$mp_mod"
commit_all "$R" "the stub instruction map"
run_card "map block: the startup writer over a stub map" "$R" 0 - --card --write --session "$NONCE-t79b"
check_eq "map block: the startup writer prints no map — line and no envelope line" "0" "$(grep -cE '^(map — |\[)' "$CARD_OUT")"
cp "$(read_card_copy "$R" "$NONCE-t79b")" "$TMP/t79b.before"
run_card "map block: a replay over a stub map" "$R" 0 - --card --replay --session "$NONCE-t79b"
check_replay "map block: a stub map" t79b "$mp_two"
cmp -s "$TMP/t79b.before" "$(read_card_copy "$R" "$NONCE-t79b")" && { echo "ok   map block: the stored card is byte-identical after the replay"; pass=$((pass+1)); } \
  || { echo "FAIL map block: the stored card is byte-identical after the replay"; fail=$((fail+1)); }
printf 'import sys\nprint("boom")\nsys.exit(3)\n' > "$mp_mod"
run_card "map block: a refusing map replays at exit 0" "$R" 0 - --card --replay --session "$NONCE-t79b"
check_replay "map block: a refusing map" t79b "map — skipped: boom"
printf 'import time\ntime.sleep(5)\n' > "$mp_mod"
export CARD_MAP_BOUND=1
run_card "map block: a map past the bound replays at exit 0" "$R" 0 - --card --replay --session "$NONCE-t79b"
check_replay "map block: a map past the bound" t79b "map — skipped: the map did not answer within 1s"
unset CARD_MAP_BOUND

# TOOL-dWellOiledMachine-23 — the default load and the `next —` line, over a base repo carrying copies of the
# runtime and policy kits, found in gov as the checker finds them and excluded from git, a committed
# `.governance/policy.toml` per value, a capability table planted under GOV_HARNESS_TABLES, a stub `next.py` in
# the runtime copy and a stub level-0 renderer `gov_map.py` in its memory-tree home. Staged red by the
# base script, which loads the card alone and prints no `next —` line.
# WHAT THIS DOES NOT CHECK: the real `next` verb and the real renderer, which their own units' suites observe.
WL_TAB="$TMP/wl.tables"; mkdir -p "$WL_TAB"
WL_NEXT='next — item.build.unit · actor builder · key k1'
write_load_cap() { # bytes, or empty for no measured row
  if [ -n "$1" ]; then
    printf '[[capability]]\nname = "session-start-output-cap"\nvalue = %s\nmeasured-on = "2026-12-07"\nbinary-version = "2.1.330"\n' "$1"
  fi > "$WL_TAB/claude-code.toml"
}
write_load_policy() { printf '[memory]\n"default-load" = "%s"\n' "$1" > "$WL/.governance/policy.toml"; commit_all "$WL" "default-load $1"; }
# write_load_stub <file> <python body> — a stub the engine runs, its stdout UTF-8 on every node.
write_load_stub() { printf 'import sys, time\nsys.stdout.reconfigure(encoding="utf-8")\n%s\n' "$2" > "$1"; }
# run_load <name> <session> <verb> — the verb under the planted table, a hand run naming its session.
run_load() { GOV_HARNESS_TABLES="$WL_TAB" run_card "$1" "$WL" 0 - --card "--$3" --session "$NONCE-$2"; }
# read_load_tail — the output from its `load —` line on, less the card file's `took over:` line, `|`-joined, or the
# last line where none prints.
read_load_tail() { { grep -q '^load — ' "$CARD_OUT" && sed -n '/^load — /,$p' "$CARD_OUT" || tail -1 "$CARD_OUT"; } | grep -v '^card-file — took over: ' | tr -d '\r' | tr '\n' '|' | sed 's/|$//'; }
mkrepo hookload; WL=$R; WL_RT="$WL/${MC_RT##*/}"
wl_pk=$(ROOT="$GOVROOT" MC_DIR="${CHECK%/*}" resolve_kit_file policy policy.py)
WL_MT="$WL/memory-tree"
mkdir -p "$WL/.governance" "$WL_MT" "$WL/memory" "$WL/policy"
{ cp -r "$MC_RT_ROOT/$MC_RT/." "$WL_RT/" && rm -rf "$WL_RT/fixtures" && cp -r "${wl_pk%/*}/." "$WL/policy/" \
  && printf '/policy/\n' >> "$WL/.git/info/exclude"; } \
  || { echo "FAIL WOM23 fixture: no runtime or policy kit to copy from $GOVROOT"; fail=$((fail+1)); }
write_load_stub "$WL_RT/next.py" "print('engine line')
print('$WL_NEXT')"
write_load_stub "$WL_MT/gov_map.py" "print('map-line-1'); print('map-line-2'); print('map-line-3')"
printf 'live line 1\nlive line 2\n' > "$WL/memory/LIVE.md"
write_load_cap 100000
# AC1 — each value: `card` adds nothing, `card-and-map` the stub renderer's stdout, `card-and-live` LIVE.md's bytes.
write_load_policy card
run_load "WOM23 AC1 a write under card" wl1 write
check_eq "WOM23 AC1 card prints no load — line, and the next — line last" "0|$WL_NEXT" "$(grep -c '^load — ' "$CARD_OUT")|$(read_load_tail)"
write_load_policy card-and-map
run_load "WOM23 AC1 a write under card-and-map" wl1 write
check_eq "WOM23 AC1 card-and-map prints the renderer's stdout under its load — line, then next —" \
  "load — card-and-map · 33 bytes|map-line-1|map-line-2|map-line-3|$WL_NEXT" "$(read_load_tail)"
write_load_policy card-and-live
run_load "WOM23 AC1 a write under card-and-live" wl1 write
check_eq "WOM23 AC1 card-and-live prints LIVE.md's bytes under its load — line, then next —" \
  "load — card-and-live · 24 bytes|live line 1|live line 2|$WL_NEXT" "$(read_load_tail)"
# AC2 — an act session loads no extra.
write_load_policy card-and-map
(cd "$WL" && "$MC_PY" "$CARD_SB" set "$NONCE-wl2" owner act-0123456789ab) >/dev/null 2>&1
run_load "WOM23 AC2 a write for an act session" wl2 write
check_eq "WOM23 AC2 an act session prints no load — line and no map" "0|0|$WL_NEXT" \
  "$(grep -c '^load — ' "$CARD_OUT")|$(grep -c '^map-line-' "$CARD_OUT")|$(read_load_tail)"
# AC6 — no measured row: the card alone, named.
write_load_cap ""
run_load "WOM23 AC6 a write under an unmeasured cap" wl1 write
check_eq "WOM23 AC6 an unmeasured cap loads the card alone and says so" \
  "load — card only: the hook output cap is unmeasured for claude-code|$WL_NEXT" "$(read_load_tail)"
write_load_cap 100000
# AC3 — a compaction's replay ends with the next — line, after now —; a silent verb is the terminal line.
printf -v wl_pay '{"session_id":"%s-wl1","source":"compact","hook_event_name":"SessionStart"}' "$NONCE"
printf '%s' "$wl_pay" | (cd "$WL" && GOV_HARNESS_TABLES="$WL_TAB" bash "$CHECK" --card --replay > "$CARD_OUT" 2>&1); got=$?
check_eq "WOM23 AC3 a compact replay exits 0, its last line the next — line, now — before it" "0|$WL_NEXT|now" \
  "$got|$(tail -1 "$CARD_OUT")|$(grep -v -e '^map-line-' -e '^load — ' "$CARD_OUT" | tail -2 | head -1 | cut -c1-3)"
cp "$WL_RT/next.py" "$TMP/wl.next"; write_load_stub "$WL_RT/next.py" "time.sleep(15)"
printf '%s' "$wl_pay" | (cd "$WL" && CARD_NEXT_BOUND=1 GOV_HARNESS_TABLES="$WL_TAB" bash "$CHECK" --card --replay > "$CARD_OUT" 2>&1); got=$?
check_eq "WOM23 AC3 a next verb past its bound ends the replay with the terminal line" "0|next — none · unanswered · next verb did not answer in 1s" "$got|$(tail -1 "$CARD_OUT")"
cp "$TMP/wl.next" "$WL_RT/next.py"
grep -qE '^CARD_NEXT_BOUND=\$\{CARD_NEXT_BOUND:-10\}$' "$CHECK" && grep -qE '^CARD_LOAD_BOUND=\$\{CARD_LOAD_BOUND:-5\}$' "$CHECK" \
  && { echo "ok   WOM23 S2 S5 the shipped bounds are CARD_NEXT_BOUND 10 and CARD_LOAD_BOUND 5"; pass=$((pass+1)); } \
  || { echo "FAIL WOM23 S2 S5 the shipped bounds are CARD_NEXT_BOUND 10 and CARD_LOAD_BOUND 5"; grep -nE '^CARD_(NEXT|LOAD)_BOUND=' "$CHECK" | sed 's/^/    /'; fail=$((fail+1)); }
# AC7 — an 8000-byte map under a 6000-byte cap is withheld and named; under 400 only three lines print.
write_load_stub "$WL_MT/gov_map.py" "print('\\n'.join(('map-line-%d' % n).ljust(79, '.') for n in range(1, 101)))"
commit_all "$WL" "an 8000-byte map"
write_load_cap 6000
run_load "WOM23 AC7 a replay with the map over a 6000-byte cap" wl1 replay
check_eq "WOM23 AC7 over the cap: the map withheld, one over-cap line, next — last, at most 6000 bytes" "0|1|$WL_NEXT|1" \
  "$(grep -c '^map-line-' "$CARD_OUT")|$(grep -c '^load — over cap · [0-9]* bytes · cap 6000 · withheld map$' "$CARD_OUT")|$(tail -1 "$CARD_OUT")|$([ "$(wc -c < "$CARD_OUT")" -le 6000 ] && echo 1)"
write_load_cap 400
run_load "WOM23 AC7 a replay whose card alone is over a 400-byte cap" wl1 replay
check_eq "WOM23 AC7 the card over the cap too: only the over-cap, now — and next — lines" "load|now|next" \
  "$(sed 's/ — .*//' "$CARD_OUT" | tr -d '\r' | tr '\n' '|' | sed 's/|$//')"
write_load_cap 100000
# AC9 — no renderer in the tree, then a renderer past CARD_LOAD_BOUND: the card alone, named, next — last.
git -C "$WL" rm -q "${WL_MT##*/}/gov_map.py" && commit_all "$WL" "no renderer"
run_load "WOM23 AC9 a write with no map renderer" wl1 write
check_eq "WOM23 AC9 no renderer: the card alone, named, and next — last" "load — card only: no map renderer|$WL_NEXT" "$(read_load_tail)"
mkdir -p "$WL_MT"   # the `git rm` above took the emptied directory with it
write_load_stub "$WL_MT/gov_map.py" "time.sleep(10)"; commit_all "$WL" "a silent renderer"
CARD_LOAD_BOUND=1 run_load "WOM23 AC9 a write with a renderer past the bound" wl1 write
check_eq "WOM23 AC9 a silent renderer: the card alone, named, no map" "load — card only: the map renderer did not answer|$WL_NEXT|0" \
  "$(read_load_tail)|$(grep -c '^map-line-' "$CARD_OUT")"

# TOOL-dPlacedRequest-9 AC5 — the card's `## pockets` section over a stub `pockets` verb the resolver finds
# as the repo's one tracked `instruction_units.py`: the section sits immediately above `recent —` and the
# room the verb is handed is the cap less the card's other parts, which the stub prints back; a stub that
# exits 2 is one `pockets — skipped:` line in the section's place, and the card still writes. Staged red
# by a stub that exits 2 under the first arm. WHAT THIS DOES NOT CHECK: the real verb's fit, which the
# step's own `card` and `card-cap` fixture cases observe.
mkrepo pockcell; pk_mod="$R/$mp_kit/instruction_units.py"; mkdir -p "$R/$mp_kit"
printf 'import sys\nif sys.argv[1:2] == ["pockets"]:\n    print("## pockets")\n    print("- room " + sys.argv[sys.argv.index("--room") + 1])\n' > "$pk_mod"
commit_all "$R" "the stub pockets verb"
run_card "pockets: a card over a stub pockets verb" "$R" 0 - --card --write --session "$NONCE-t81a"
pk_card="$(read_card_copy "$R" "$NONCE-t81a")"
check_eq "pockets: the section sits immediately above recent —, handed the room the cap leaves" \
  "## pockets|- room $(( 8192 - $(grep -v -e '^## pockets$' -e '^- room [0-9]*$' "$pk_card" | wc -c | tr -d '[:space:]') ))|recent —" \
  "$(awk '/^## pockets$/{f=1} f{print} /^recent —/{exit}' "$pk_card" | tr '\n' '|' | sed 's/|$//')"
printf 'import sys\nprint("pockets: refused · a stub refusal")\nsys.exit(2)\n' > "$pk_mod"
run_card "pockets: a refusing verb still writes the card" "$R" 0 - --card --write --session "$NONCE-t81b"
check_eq "pockets: the refusal is one skipped: line, immediately above recent —" \
  "pockets — skipped: pockets: refused · a stub refusal|recent —" \
  "$(awk '/^recent —/{print prev "|" $0; exit} {prev=$0}' "$(read_card_copy "$R" "$NONCE-t81b")")"
printf 'import time\ntime.sleep(5)\n' > "$pk_mod"
export CARD_POCKETS_BOUND=1
run_card "pockets: a verb past the bound still writes the card" "$R" 0 - --card --write --session "$NONCE-t81c"
check_eq "pockets: a verb past the bound is one skipped: line naming the bound" \
  "pockets — skipped: the pockets verb did not answer within 1s" \
  "$(grep -m1 '^pockets — ' "$(read_card_copy "$R" "$NONCE-t81c")")"
unset CARD_POCKETS_BOUND

# PLAY-dOrderedCharter-11 S5 — the injected load points measured at a card write: the playbook kit's
# load_sets.py and the sibling modules it imports, found in gov as the checker finds every sibling and copied beside the fixture's root, over
# one agent file, with a scratch cap below the agent list's bytes and then one above it. Staged red by
# deleting the `derive_injected_breaches` call in `write_card`.
mkrepo injcell
ij_src=$(ROOT="$GOVROOT" MC_DIR="${CHECK%/*}" resolve_kit_file playbook load_sets.py); ij_kit=playbook
mkdir -p "$R/$ij_kit" "$R/.claude/agents"
cp "${ij_src%/*}"/*.py "$R/$ij_kit/" \
  || { echo "FAIL injected cell: no load_sets.py resolves from $GOVROOT"; fail=$((fail+1)); }
printf -- '---\nname: a\ndescription: An agent that does one thing well.\n---\nbody\n' > "$R/.claude/agents/a.md"
commit_all "$R" "the load-set module and one agent file"
CARD_INJECTED_CAPS="agent-list=5" run_card "injected cell: a cap below the agent list prints its breach" "$R" 0 "injected — breach · agent list" --card --write --session "$NONCE-t78a"
check_eq "injected cell: the breach line is appended to the stored card" "1" "$(grep -c '^injected — breach · agent list' "$(read_card_copy "$R" "$NONCE-t78a")")"
CARD_INJECTED_CAPS="agent-list=5000" run_card "injected cell: a cap above it writes the card" "$R" 0 - --card --write --session "$NONCE-t78b"
check_eq "injected cell: no breach line under the cap" "0" "$(grep -c '^injected — ' "$(read_card_copy "$R" "$NONCE-t78b")")"

# PLAY-dOrderedCharter-14 AC4, AC5 — the `memory —` cell: gov's playbook `memory_index.py` and its policy
# reader, found as the checker finds every sibling and copied beside the fixture's root, over a scratch
# HOME holding an index where the module's own `derive_index_dir` puts it, so the card spells no project
# key. No module, no memory directory, and a stub past a one-second bound are each one `memory — skipped:`
# line at exit 0. Staged red by moving the `derive_memory_line` call after `derive_claims_line`.
mkrepo memnone
run_card "memory cell: no playbook module is a skipped: line at exit 0" "$R" 0 "memory — skipped: no playbook memory_index.py resolves in this tree" --card --write --session "$NONCE-t80a"
mkrepo memcell; mm_home="$TMP/memhome"; mm_kit=playbook; mkdir -p "$R/$mm_kit" "$mm_home"
mm_src=$(ROOT="$GOVROOT" MC_DIR="${CHECK%/*}" resolve_kit_file playbook memory_index.py)
{ cp "$mm_src" "$R/$mm_kit/memory_index.py" && cp "${mm_src%/*}/policy_value.py" "$R/$mm_kit/policy_value.py"; } \
  || { echo "FAIL memory cell: no memory_index.py resolves from $GOVROOT"; fail=$((fail+1)); }
commit_all "$R" "the index measure and its policy reader"
mm_dir=$("$MC_PY" -c 'import pathlib, sys; sys.path.insert(0, sys.argv[1]); import memory_index as m; print(m.derive_index_dir(sys.argv[2], sys.argv[3]).as_posix())' "$R/playbook" "$R" "$mm_home" | tr -d '\r')
mkdir -p "$mm_dir" && printf -- '- [a rule](a-rule.md) — one rule\n' > "$mm_dir/MEMORY.md"
printf -- '---\nname: a-rule\ndescription: one rule\ntype: feedback\n---\nbody\n' > "$mm_dir/a-rule.md"
HOME="$mm_home" run_card "memory cell: --card --write over a HOME holding an index" "$R" 0 - --card --write --session "$NONCE-t80b"
check_eq "memory cell: one line, which reached the index and read its budget" "1|memory.load-budget" \
  "$(grep -c '^memory — ' "$(read_card_copy "$R" "$NONCE-t80b")")|$(grep -m1 '^memory — ' "$(read_card_copy "$R" "$NONCE-t80b")" | grep -o 'memory\.load-budget' | head -1)"
check_eq "memory cell: sits after live — and before claims —" "live memory claims" \
  "$(grep -oE '^(live|memory|claims) — ' "$(read_card_copy "$R" "$NONCE-t80b")" | cut -d' ' -f1 | tr '\n' ' ' | sed 's/ $//')"
HOME="$TMP/memempty" run_card "memory cell: no memory directory is a skipped: line at exit 0" "$R" 0 "memory — skipped: no auto-memory index at" --card --write --session "$NONCE-t80c"
printf 'import time\ntime.sleep(5)\n' > "$R/$mm_kit/memory_index.py"
export CARD_MEMORY_BOUND=1
run_card "memory cell: a measure past the bound is a skipped: line at exit 0" "$R" 0 "memory — skipped: the measure did not answer within 1s" --card --write --session "$NONCE-t80d"
unset CARD_MEMORY_BOUND

# TOOL-dLinkedLibrary-10 AC3 AC4 AC5 AC9 — the `retrofit —` cell over a stub `retrofit_progress.py` the
# resolver finds as the repo's one tracked file of that name, rewritten between card writes: its head line
# and rows after `health —` and before `recent —`, the regrammared segment and row, the row cap, and each
# other state one line with the card still written. Staged red by moving the `derive_retrofit_line` call
# after the `recent —` print. WHAT THIS DOES NOT CHECK: the real module's figures, which its own
# `retrofit progress selftest` leg holds.
mkrepo none-retro
run_card "retrofit cell: no module is a skipped: line at exit 0" "$R" 0 "retrofit — skipped: no memory-tree retrofit_progress.py resolves in this tree" --card --write --session "$NONCE-t82a"
mkrepo retrocell; rp_kit=memory-tree; rp_mod="$R/$rp_kit/retrofit_progress.py"; mkdir -p "$R/$rp_kit"
printf 'print("pa\\tarmed\\t9\\t5\\t2")\nprint("pb\\tabsent\\t-\\t-\\t-")\n' > "$rp_mod"
commit_all "$R" "the stub progress read"
read_retro_cell() { awk '/^retrofit — /{f=1; print; next} f && /^  /{print; next} f{exit}' "$(read_card_copy "$R" "$1")" | tr '\n' '|' | sed 's/|$//'; }
run_card "retrofit cell: --card --write over a stub progress read" "$R" 0 - --card --write --session "$NONCE-t82b"
check_eq "retrofit cell: the head line sums the armed population, its row below, the absent one uncounted" \
  "retrofit — 1 populations · 9→5 · drained 2 this period · reads not installed|  pa 9→5 · drained 2" "$(read_retro_cell "$NONCE-t82b")"
check_eq "retrofit cell: sits after health — and before recent —" "health retrofit recent" \
  "$(grep -oE '^(health|retrofit|recent) —' "$(read_card_copy "$R" "$NONCE-t82b")" | cut -d' ' -f1 | tr '\n' ' ' | sed 's/ $//')"
printf 'print("pa\\tarmed\\t9\\t5\\t2")\nprint("pr\\tregrammared\\t-\\t4\\t2")\n' > "$rp_mod"
run_card "retrofit cell: a regrammared population" "$R" 0 - --card --write --session "$NONCE-t82c"
check_eq "retrofit cell: a regrammared population is a head segment and its own row, never summed" \
  "retrofit — 1 populations · 9→5 · drained 2 this period · 1 regrammared · reads not installed|  pa 9→5 · drained 2|  pr regrammared · 4 now · drained 2" \
  "$(read_retro_cell "$NONCE-t82c")"
: > "$rp_mod"; for rp_i in 1 2 3 4 5 6 7; do printf 'print("p%s\\tarmed\\t%s\\t%s\\t0")\n' "$rp_i" "$((rp_i * 10))" "$rp_i" >> "$rp_mod"; done
run_card "retrofit cell: seven armed populations" "$R" 0 - --card --write --session "$NONCE-t82d"
check_eq "retrofit cell: five rows by count now, then the rest counted" \
  "retrofit — 7 populations · 280→28 · drained 0 this period · reads not installed|  p7 70→7 · drained 0|  p6 60→6 · drained 0|  p5 50→5 · drained 0|  p4 40→4 · drained 0|  p3 30→3 · drained 0|  … 2 more" \
  "$(read_retro_cell "$NONCE-t82d")"
printf 'print("pa\\tabsent\\t-\\t-\\t-")\nprint("pb\\tunarmed\\t-\\t-\\t-")\n' > "$rp_mod"
run_card "retrofit cell: no population armed is not seeded at exit 0" "$R" 0 "retrofit — not seeded: 2 populations registered, none armed" --card --write --session "$NONCE-t82e"
: > "$rp_mod"
run_card "retrofit cell: no population registered is a skipped: line at exit 0" "$R" 0 "retrofit — skipped: no ledger population is registered" --card --write --session "$NONCE-t82f"
printf 'import sys\nprint("retrofit_progress: a stub refusal", file=sys.stderr)\nsys.exit(2)\n' > "$rp_mod"
run_card "retrofit cell: a refusal is its stderr line at exit 0" "$R" 0 "retrofit — skipped: retrofit_progress: a stub refusal" --card --write --session "$NONCE-t82g"
printf 'import time\ntime.sleep(5)\n' > "$rp_mod"
export CARD_RETROFIT_BOUND=1
run_card "retrofit cell: a read past the bound is a skipped: line at exit 0" "$R" 0 "retrofit — skipped: the progress read did not answer within 1s" --card --write --session "$NONCE-t82h"
unset CARD_RETROFIT_BOUND

# TOOL-aSparedSpawn-11 S6, AC9 — a card write OUTSIDE the `cli —` block starts no `claude`. A stub that
# appends to a log stands first on PATH for one write; the log must not exist after it. Staged red by
# deleting the prologue's `unset AI_AGENT`, which this arm can observe only when the runner set
# AI_AGENT (any Claude Code session does), so a run without one says so beside the verdict.
mf_bin="$TMP/claudelog"; mf_log="$TMP/claude-calls.log"; mkdir -p "$mf_bin"
printf '#!/usr/bin/env bash\necho call >> "%s"\necho "2.1.178 (Claude Code)"\n' "$mf_log" > "$mf_bin/claude"; chmod +x "$mf_bin/claude"
mkrepo aaleak
(export PATH="$(render_path_entry "$mf_bin"):$PATH"; cd "$R" && bash "$CHECK" --card --write --session "$NONCE-aa1" </dev/null >/dev/null 2>&1)
if [ -e "$mf_log" ]; then mf_seen=called; else mf_seen=none; fi
check_eq "a card write outside the cli block starts no claude" none "$mf_seen"
[ -n "$mf_aa_launched" ] || echo "note this run's environment set no AI_AGENT, so the arm above cannot see the unset it guards; run it from a Claude Code session to arm it"

# KICK-aMendedFleet-4 — the `cli —` cell over a stub `claude` first on PATH, under four AI_AGENT
# values and an unset one, then a stub printing no number, no `claude` on PATH at all, and a stub
# that outlives a one-second bound. Staged red by swapping the integer comparison for a string one,
# which orders 2.1.99 after 2.1.178. AI_AGENT and PATH are restored after the block.
mkrepo clicell; CL="$R"; CLI_BIN="$TMP/clibin"; mkdir -p "$CLI_BIN"
cli_aa_set=${AI_AGENT+1}; cli_aa=${AI_AGENT-}; cli_path=$PATH
printf '#!/usr/bin/env bash\necho "2.1.178 (Claude Code)"\n' > "$CLI_BIN/claude"; chmod +x "$CLI_BIN/claude"
export PATH="$(render_path_entry "$CLI_BIN"):$cli_path"
cli_card() {   # $1=session suffix $2=AI_AGENT value, or - for unset; run in THIS shell so it counts
  if [ "$2" = - ]; then unset AI_AGENT; else export AI_AGENT="$2"; fi
  run_card "cli cell: --card --write under AI_AGENT=$2" "$CL" 0 - --card --write --session "$NONCE-$1"
}
cli_cell() { grep -m1 '^cli — ' "$(read_card_copy "$CL" "$NONCE-$1")"; }
cli_card t4a claude-code_2-1-286_agent
check_eq "cli cell: a PATH claude older than the session is a NOTE" \
  "cli — NOTE: PATH claude 2.1.178 is older than this session's 2.1.286, so a session started from PATH runs the older CLI" \
  "$(cli_cell t4a)"
check_eq "cli cell: sits directly after node —" "cli" \
  "$(grep -A1 '^node — ' "$(read_card_copy "$CL" "$NONCE-t4a")" | sed -n 2p | cut -d' ' -f1)"
cli_card t4b claude-code_2-1-99_harness
check_eq "cli cell: fields compare as integers, so 2.1.178 is newer than 2.1.99" \
  "cli — PATH claude 2.1.178 is newer than this session's 2.1.99" "$(cli_cell t4b)"
cli_card t4c claude-code_2-1-178_agent
check_eq "cli cell: equal versions match" "cli — 2.1.178 · PATH claude matches this session" "$(cli_cell t4c)"
cli_card t4d claude-code_2-1-290_harness
check_eq "cli cell: 2.1.290 makes PATH older" \
  "cli — NOTE: PATH claude 2.1.178 is older than this session's 2.1.290, so a session started from PATH runs the older CLI" \
  "$(cli_cell t4d)"
cli_card t4e -
check_eq "cli cell: an unset AI_AGENT is no session version" "cli — skipped: AI_AGENT names no Claude Code version" "$(cli_cell t4e)"
cli_card t4f claude-code_x_agent
check_eq "cli cell: a non-numeric field is no session version" "cli — skipped: AI_AGENT names no Claude Code version" "$(cli_cell t4f)"
printf '#!/usr/bin/env bash\necho "Claude Code"\n' > "$CLI_BIN/claude"
cli_card t4g claude-code_2-1-286_agent
check_eq "cli cell: a PATH claude printing no number is skipped" "cli — skipped: claude --version printed no version" "$(cli_cell t4g)"
printf '#!/usr/bin/env bash\nsleep 10\necho "2.1.178 (Claude Code)"\n' > "$CLI_BIN/claude"
export CARD_CLI_BOUND=1
cli_card t4h claude-code_2-1-286_agent
check_eq "cli cell: a PATH claude past the bound is skipped" "cli — skipped: claude --version did not answer within 1s" "$(cli_cell t4h)"
unset CARD_CLI_BOUND
cli_noc=""; IFS=: read -r -a cli_dirs <<< "$cli_path"
for d in "${cli_dirs[@]}"; do
  [ -n "$d" ] || continue
  [ -e "$d/claude" ] || [ -e "$d/claude.exe" ] || [ -e "$d/claude.cmd" ] || cli_noc="${cli_noc:+$cli_noc:}$d"
done
export PATH="$cli_noc"
cli_card t4i claude-code_2-1-286_agent
check_eq "cli cell: no claude on PATH is skipped" "cli — skipped: no claude on PATH" "$(cli_cell t4i)"
export PATH="$cli_path"
if [ -n "$cli_aa_set" ]; then export AI_AGENT="$cli_aa"; else unset AI_AGENT; fi

# ---- KICK-aReplayedCard-2: --card --append and --card --check ------------------------------------
# Every arm runs in the clone's linked worktrees, whose common dir holds the cards. The reader the
# append spawns is the clone's copy of the memory-tree id reader, which the fixture commit above
# made the working tree's; `TOOL-zCardFixture-10` is defined there by a spec H1 alone and
# `TOOL-zCardFixture-11` is cited by its prose and defined nowhere.
# A body cites the tracked SKILL.md by its whole path: a basename a second tracked file shares is annotated
# ambiguous, which reds every arm wanting a clean card (TOOL-dSteadyHold-8 S4).
K2A="$NONCE-k2a"
run_card "K2 setup: a card for the append arms" "$CWT" 0 - --card --write --session "$K2A"
render_ready_line() { printf 'READY — aTest · node a · card-wt · base %s · Tier-2 · gates x' "$1"; }   # $1=base sha
# render_task_section [title] — a `## task` section with all eight fields filled (KICK-aOrientedCast-1).
# Every arm whose body carries a real READY line takes its task from here, so the field refusal never
# answers for an arm that observes another refusal. No value holds a path- or id-shaped token, so an
# arm's token and miss counts stay its own rows'. It also leaves the section in `_render_task_section`,
# as `rec` does in unattended-build.test.sh, so a caller wanting the text reads that and forks nothing.
render_task_section() {
  printf -v _render_task_section '## task\n- **Title:** %s\n- **Goal (1–2 sentences):** refuse a kickoff whose task is unfilled\n- **IN scope:** the append verb\n- **OUT / non-goals** (explicit cut-line): the stored card\n- **To-do:** grade the fields, then store the body\n- **Reuse:** the presence refusal beside it\n- **Acceptance check** (the observation that proves THIS change): an arm sees it\n- **Gates it must pass:** the checker self-test\n' "${1:-t}"
  printf '%s' "$_render_task_section"
}

# AC1 — a clean body: appended, no annotation, ONE ls-files and ONE reader spawn from the checker.
# The counters are SHIMS on PATH, logging their argv: the reader's own hygiene probe is a bash
# grandchild that spawns `git ls-files memory/` on its own account, and the checker's is the one
# spelled `ls-files -- …`, so the argv shape tells them apart. Python's own subprocess spawns never
# reach a shim (CreateProcess wants an .exe), which is fine — they are not the checker's.
export SPAWN_LOG="$TMP/spawns" REAL_GIT="$(command -v git)" REAL_PY="$(command -v "$(resolve_python)")"; : > "$SPAWN_LOG"   # REAL_PY is RESOLVED by running, never named
SHIM="$TMP/shim"; mkdir -p "$SHIM"
cat > "$SHIM/git" <<'SHIM_GIT'
#!/usr/bin/env bash
printf '%s\n' "$*" >> "$SPAWN_LOG"
exec "$REAL_GIT" "$@"
SHIM_GIT
cat > "$SHIM/python" <<'SHIM_PY'
#!/usr/bin/env bash
printf '%s\n' "$*" >> "$SPAWN_LOG"
exec "$REAL_PY" "$@"
SHIM_PY
chmod +x "$SHIM/git" "$SHIM/python"
# The record row cites the ask's FILED home, never a line of `memory/backlog/TOOL.md`: that file is
# a generated family view since TOOL-dDerivedDocket-7 and -34 ("Cite ids, never line numbers"), and
# the `:455` it used to cite fell past its end at the switch-over.
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:47-60` — the skeleton\n## records\n- TOOL-cBriefedPilot-11 — one clause — memory/builds/cBriefedPilot/BACKLOG.md\n%s\n' "$(render_ready_line "$wt_head")"; } \
  | (cd "$CWT" && PATH="$(render_path_entry "$SHIM"):$PATH" GOV_PYTHON=python bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?   # gov:literal-python — names the SHIM on PATH, which exec's the resolved REAL_PY
[ "$got" = 0 ] && grep -q '^- TOOL-cBriefedPilot-11 — one clause' "$(read_card_copy "$CCLONE" "$K2A")" && ! grep -q 'UNVERIFIED' "$(read_card_copy "$CCLONE" "$K2A")" \
  && { echo "ok   K2 AC1 a clean body is appended with no UNVERIFIED line"; pass=$((pass+1)); } \
  || { echo "FAIL K2 AC1 a clean body is appended with no UNVERIFIED line (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# The card store's one lookup of its writer, `ls-files -- session_binding.py …`, is the runtime kit's, and the
# recall check's of its verb, `ls-files -- map_diff.py …`, the codebase-map kit's, and the map cell's of the
# renderer, `ls-files -- gov_map.py …`, the memory-tree kit's: none is the citation check's.
check_eq "K2 AC1 the checker spawned git ls-files exactly once" "1" "$(grep '^ls-files -- ' "$SPAWN_LOG" | grep -vc 'session_binding\.py\|map_diff\.py\|gov_map\.py')"
check_eq "K2 AC1 the checker spawned the id reader exactly once" "1" "$(grep -c 'corpus_ids.py --print-defined-ids$' "$SPAWN_LOG")"
check_eq "K2 AC1 the card ends with the body's READY line" "$(render_ready_line "$wt_head")" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2A")")"
# AC6, clean half — before the misses arrive.
run_card "K2 AC6 --card --check over a clean card exits 0" "$CWT" 0 - --card --check --session "$K2A"
check_eq "K2 AC6 --card --check over a clean card prints nothing" "0" "$(grep -c . "$CARD_OUT")"

# AC2 — four misses, each annotated beneath its own row; the defined id and the tracked range pass. The first
# row opens with a cell's word: a typed line is graded, whatever it opens with and wherever it sits, and the
# exemption is the stored card's startup part's alone (TOOL-dSteadyHold-11 S1, whose arm is below).
{ render_task_section; printf '## read\nhealth — `nope/missing.md:1-2` — untracked\n- `skills/session-kickoff/SKILL.md:1-99999` — past the end\n- `skills/session-kickoff/SKILL.md:1-3` — inside\n## records\n- TOOL-zCardFixture-11 — cited by a record, defined by none\n- TOOL-zCardFixture-1 — a substring of the defined -10\n- TOOL-zCardFixture-10 — defined\n%s\n' "$(render_ready_line "$wt_head")"; } \
  | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC2 the append with misses exits 0" "0" "$got"
read_next_line() { awk -v r="$1" 'f{print; exit} index($0,r)==1{f=1}' "$(read_card_copy "$CCLONE" "$K2A")"; }   # the line after the row that starts with $1
skill_lines=$(awk 'END{print NR}' "$CWT/skills/session-kickoff/SKILL.md")
check_eq "K2 AC2 an untracked path is annotated beneath its row" "UNVERIFIED — nope/missing.md:1-2" "$(read_next_line 'health — `nope/missing.md:1-2`')"
check_eq "K2 AC2 a range past the end is annotated with the count" "UNVERIFIED — skills/session-kickoff/SKILL.md:1-99999 (past end: $skill_lines lines)" "$(read_next_line '- `skills/session-kickoff/SKILL.md:1-99999`')"
check_eq "K2 AC2 a range inside the file is not annotated" "## records" "$(read_next_line '- `skills/session-kickoff/SKILL.md:1-3`')"
check_eq "K2 AC2 a cited-but-undefined id is annotated" "UNVERIFIED — TOOL-zCardFixture-11" "$(read_next_line '- TOOL-zCardFixture-11')"
check_eq "K2 AC2 X-1 does not pass on the defined X-10" "UNVERIFIED — TOOL-zCardFixture-1" "$(read_next_line '- TOOL-zCardFixture-1 ')"
check_eq "K2 AC2 the defined id is not annotated" "$(render_ready_line "$wt_head")" "$(read_next_line '- TOOL-zCardFixture-10')"
check_eq "K2 AC2 the stdout names every miss" "4" "$(grep -c '^UNVERIFIED — ' "$CARD_OUT")"
# AC6, the miss half: the stored annotations are skipped, the four misses are found again.
run_card "K2 AC6 --card --check over an annotated card prints the misses and exits 1" "$CWT" 1 "UNVERIFIED — TOOL-zCardFixture-1 · line" --card --check --session "$K2A"
check_eq "K2 AC6 --card --check reports each miss once, never its own annotation lines" "4" "$(grep -c '^UNVERIFIED — ' "$CARD_OUT")"
check_eq "K2 AC6 --card --check counts the cell lines it did not grade" "1" "$(grep -c '^not graded — [1-9][0-9]* line(s) of the cells whose inputs sit outside the tree' "$CARD_OUT")"
# TOOL-dSteadyHold-11 AC1: a typed line above any heading that opens with a cell's word is graded by the append
# and by the next check, whose own cells stay ungraded. Red with the exemption back in `extract_card_tokens`.
K2S="$NONCE-k2s"
run_card "SH11 AC1 setup: a fresh card" "$CWT" 0 - --card --write --session "$K2S"
printf 'memory — nope/preamble.md\n## read\n- `skills/session-kickoff/SKILL.md:1`\n' \
  | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2S" > "$CARD_OUT" 2>&1); got=$?
check_eq "SH11 AC1 the append exits 0 and counts the preamble line's miss" "0 1" "$got $(grep -c '^UNVERIFIED — nope/preamble.md' "$CARD_OUT")"
check_eq "SH11 AC1 ...its closing line counts 1 unverified" "1" "$(grep -c ' · 1 unverified · ' "$CARD_OUT")"
check_eq "SH11 AC1 ...and the stored card holds the annotation under that row" "UNVERIFIED — nope/preamble.md" \
  "$(awk 'f{print; exit} index($0,"memory — nope/preamble.md")==1{f=1}' "$(read_card_copy "$CCLONE" "$K2S")")"
run_card "SH11 AC1 the next check reports the same path" "$CWT" 1 "UNVERIFIED — nope/preamble.md · line" --card --check --session "$K2S"
check_eq "SH11 AC1 ...and nothing else, the card's own cells ungraded" "1" "$(grep -c '^UNVERIFIED — ' "$CARD_OUT")"
# TOOL-dSteadyHold-11 AC9: one planted line per ungraded word, directly above `recent —`, each naming its own
# untracked path, and a graded sixth as the control. The words are typed here, not read from the checker, so
# dropping any one of them from CARD_OUTSIDE_CELLS reds this arm with that word's path.
awk '/^recent —/ && !done { done = 1; n = split("cli worktrees drift memory health live", w, " ")
  for (i = 1; i <= n; i++) print w[i] " — nope/" w[i] ".md" } { print }' "$(read_card_copy "$CCLONE" "$K2S")" \
  | grep -v 'nope/preamble\.md' > "$TMP/k2.x" && write_card_view "$CCLONE" "$K2S" < "$TMP/k2.x"
check_eq "SH11 AC9 the six planted lines are in the stored card" "6" "$(grep -c '^[a-z]* — nope/' "$(read_card_copy "$CCLONE" "$K2S")")"
run_card "SH11 AC9 --card --check over the six planted lines exits 1" "$CWT" 1 - --card --check --session "$K2S"
check_eq "SH11 AC9 ...and names the sixth's path alone" "nope/live.md" \
  "$(sed -n 's/^UNVERIFIED — \([^ ]*\) · line.*/\1/p' "$CARD_OUT" | tr '\n' ' ' | sed 's/ $//')"
# KICK-dKeptSession-13 S2: a `## pointers` section lacking a POINTER_LINES word is refused by that
# word, one POINTERS line per word; the card is restored byte for byte after the arm.
cp "$(read_card_copy "$CCLONE" "$K2A")" "$TMP/k2card.pointers.bak"
{ cat "$TMP/k2card.pointers.bak"; printf '## pointers\nrecords — r\nitem — i\nbudget — b\nmail — m\nsessions — s\n'; } > "$TMP/k2.x" \
  && write_card_view "$CCLONE" "$K2A" < "$TMP/k2.x"
run_card "K13 --card --check names the pointers word the section lacks and exits 1" "$CWT" 1 "POINTERS — the '## pointers' section has no 'forks —' line, which POINTER_LINES lists; --card --pointers --build <slug> --session" --card --check --session "$K2A"
check_eq "K13 --card --check prints one POINTERS line per missing word" "1" "$(grep -c '^POINTERS — ' "$CARD_OUT")"
# TOOL-dWellOiledMachine-35 AC6: the section's `sessions —` line, read out of the checker and run in the clone's
# worktree, never as `--card --pointers`, whose build-card store could reach the clone's origin. Two bindings of
# build zSess35 and one of zOther35 in the clone's common dir; fixture tables under GOV_HARNESS_TABLES whose
# claude-code `[sessions]` argv prints an id-to-status map, AI_AGENT naming claude-code. The line lists the two
# with their status and never the third; a build with no binding reads `sessions — none`; and a section lacking
# the line fails `--card --check` naming `sessions`. Staged against a pointers writer omitting the line, or one
# listing every binding, a row reds.
eval "$(awk '/^render_sessions_line\(\) \{ /,/^}$/' "$CHECK")"
K35_SN=$(ROOT="$CCLONE" MC_DIR="${CHECK%/*}" resolve_kit_file runtime session_node.py)
K35_S1=35000001-aaaa-4aaa-8aaa-aaaaaaaaaaaa; K35_S2=35000002-bbbb-4bbb-8bbb-bbbbbbbbbbbb; K35_S3=35000003-cccc-4ccc-8ccc-cccccccccccc
mkdir -p "$TMP/k35t" "$TMP/k35c"
for k35_f in "${K35_SN%/*}"/harnesses/*.toml; do cp "$k35_f" "$TMP/k35t/"; done
{ grep -v '^argv = \["claude", "agents", "--json"\]$' "${K35_SN%/*}/harnesses/claude-code.toml" | grep -v '^\[sessions\]$'
  printf "\n[sessions]\nargv = ['%s', '-c', 'import json; print(json.dumps({\"%s\": \"running\", \"%s\": \"idle\", \"%s\": \"idle\"}))']\n" \
    "$MC_PY" "$K35_S1" "$K35_S2" "$K35_S3"; } > "$TMP/k35t/claude-code.toml"
for k35_s in "$K35_S1:zSess35" "$K35_S2:zSess35" "$K35_S3:zOther35"; do
  (cd "$CWT" && "$MC_PY" "$CARD_SB" set "${k35_s%%:*}" build "${k35_s#*:}")
done
render_k35_line() { ( ROOT="$CWT" MC_DIR="${CHECK%/*}" CARD_TMP="$TMP/k35c" CARD_CLAIMS_BOUND=60 \
  GOV_HARNESS_TABLES="$TMP/k35t" AI_AGENT=claude-code_k35 render_sessions_line "$1" ); }
check_eq "K35 AC6 the sessions — line lists zSess35's two bindings with their listed status, not zOther35's" \
  "sessions — ${K35_S1:0:8} running · ${K35_S2:0:8} idle" "$(render_k35_line zSess35)"
check_eq "K35 AC6 a build no binding names reads sessions — none" "sessions — none" "$(render_k35_line zNone35)"
{ cat "$TMP/k2card.pointers.bak"; printf '## pointers\nrecords — r\nforks — none\nitem — i\nbudget — b\nmail — m\n'; } > "$TMP/k2.x" \
  && write_card_view "$CCLONE" "$K2A" < "$TMP/k2.x"
run_card "K35 AC6 --card --check over a section lacking the sessions — line names sessions and exits 1" "$CWT" 1 "POINTERS — the '## pointers' section has no 'sessions —' line" --card --check --session "$K2A"
check_eq "K35 AC6 ...and it is the one POINTERS line" "1" "$(grep -c '^POINTERS — ' "$CARD_OUT")"
write_card_view "$CCLONE" "$K2A" < "$TMP/k2card.pointers.bak"

# The refusals: each leaves the card byte-identical. `run_card` feeds /dev/null, so every body
# goes through the pipe form.
cp "$(read_card_copy "$CCLONE" "$K2A")" "$TMP/k2.before"
check_card_unchanged() { cmp -s "$TMP/k2.before" "$(read_card_copy "$CCLONE" "$K2A")" && { echo "ok   $1"; pass=$((pass+1)); } || { echo "FAIL $1"; fail=$((fail+1)); }; }
# AC3 — no token at all.
printf 'nothing here\n%s\n' "$(render_ready_line "$wt_head")" | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 1 ] && grep -q 'DEAD PROBE' "$CARD_OUT" && { echo "ok   K2 AC3 a token-free body is DEAD PROBE, exit 1"; pass=$((pass+1)); } \
  || { echo "FAIL K2 AC3 a token-free body is DEAD PROBE, exit 1 (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_card_unchanged "K2 AC3 the card is byte-identical after DEAD PROBE"
# AC4 — the cap, forced to the card's own size plus a few bytes; a no-READY body, because a real one
# replaces the tail and can shrink the card. Since TOOL-dPlacedRequest-9 an append refits the card's
# `## pockets` section to the room the body leaves, so a short body now lands; this body is padded
# past the card's own size, so the card's other parts pass the cap with no section at all.
k2cap=$(( $(wc -c < "$(read_card_copy "$CCLONE" "$K2A")" | tr -d '[:space:]') + 8 ))
k2pad=$(printf '%*s' "$k2cap" '' | tr ' ' x)
printf '## open\n- `skills/session-kickoff/SKILL.md:1`\n%s\n' "$k2pad" | (cd "$CWT" && CARD_CAP_BYTES=$k2cap bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -qE "the card would be [0-9]+ bytes, [0-9]+ over the $k2cap-byte cap" "$CARD_OUT" \
  && { echo "ok   K2 AC4 a body past CARD_CAP_BYTES is refused with exit 2 naming the overage"; pass=$((pass+1)); } \
  || { echo "FAIL K2 AC4 a body past CARD_CAP_BYTES is refused with exit 2 naming the overage (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_card_unchanged "K2 AC4 the card is byte-identical after the cap refusal"
# AC8 — a READY line eight commits behind HEAD.
stale=$(git -C "$CWT" rev-parse HEAD~8)
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n%s\n' "$(render_ready_line "$stale")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q "base $stale is not HEAD $wt_head" "$CARD_OUT" \
  && { echo "ok   K2 AC8 a stale base is refused with exit 2 naming both shas"; pass=$((pass+1))
 } || { echo "FAIL K2 AC8 a stale base is refused with exit 2 naming both shas (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_card_unchanged "K2 AC8 the card is byte-identical after the stale-base refusal"
# S5 — two real READY lines in one body.
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n%s\n%s\n' "$(render_ready_line "$wt_head")" "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q 'the body carries 2 READY lines' "$CARD_OUT" && { echo "ok   K2 S5 a body with two READY lines is refused"; pass=$((pass+1)); } \
  || { echo "FAIL K2 S5 a body with two READY lines is refused (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# S1 — the reader could not answer: a launcher that exits non-zero, then one whose first line is
# not the grammar, then a git that fails on ls-files. The launcher is a SHIM named by GOV_PYTHON, which
# the resolver echoes as given once it RUNS, that hands every call to the real python but the id reader's
# `--print-defined-ids`, where it exits 1 or prints READER_SAYS: a launcher failing more than that call is
# passed over by the resolver, or never reads the stored card, and never reaches the reader's refusal.
SHIMBAD="$TMP/shimbad"; mkdir -p "$SHIMBAD"
cat > "$SHIMBAD/python" <<'SHIM_BAD'
#!/usr/bin/env bash
case " $* " in *" --print-defined-ids "*) [ -z "${READER_SAYS:-}" ] || { printf '%s\n' "$READER_SAYS"; exit 0; }; exit 1 ;; esac
exec "$REAL_PY" "$@"
SHIM_BAD
chmod +x "$SHIMBAD/python"
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && GOV_PYTHON="$SHIMBAD/python" bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q 'the id reader exited 1, so the defined-id set is unknown rather than empty' "$CARD_OUT" \
  && { echo "ok   K2 S1 a failing id reader is a refusal, not an empty set"; pass=$((pass+1)); } \
  || { echo "FAIL K2 S1 a failing id reader is a refusal, not an empty set (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && READER_SAYS="no grammar here" GOV_PYTHON="$SHIMBAD/python" bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q "the id reader's first line is not the id grammar" "$CARD_OUT" \
  && { echo "ok   K2 S1 a reader whose first line is not the grammar is a refusal"; pass=$((pass+1)); } \
  || { echo "FAIL K2 S1 a reader whose first line is not the grammar is a refusal (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
SHIMFAIL="$TMP/shimfail"; mkdir -p "$SHIMFAIL"
cat > "$SHIMFAIL/git" <<'SHIM_FAIL'
#!/usr/bin/env bash
case "$1 $2" in "ls-files --") echo "fatal: staged failure" >&2; exit 128 ;; esac
exec "$REAL_GIT" "$@"
SHIM_FAIL
chmod +x "$SHIMFAIL/git"
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && PATH="$(render_path_entry "$SHIMFAIL"):$PATH" bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q 'git ls-files failed over the cited paths, so the tracked set is unknown' "$CARD_OUT" \
  && { echo "ok   K2 S1 a failing git ls-files is a refusal, not an empty set"; pass=$((pass+1)); } \
  || { echo "FAIL K2 S1 a failing git ls-files is a refusal, not an empty set (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_card_unchanged "K2 S1 the card is byte-identical after the reader refusals"
# The dispatch: no card, no session, a corrupt card.
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && bash "$CHECK" --card --append --session "$NONCE-k2none" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q "no card for session $NONCE-k2none .* write one with --card --write --session $NONCE-k2none" "$CARD_OUT" \
  && { echo "ok   K2 an append with no card is refused naming --card --write"; pass=$((pass+1)); } \
  || { echo "FAIL K2 an append with no card is refused naming --card --write (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
run_card "K2 a check with no card is refused naming --card --write" "$CWT" 2 "write one with --card --write --session $NONCE-k2none" --card --check --session "$NONCE-k2none"
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && bash "$CHECK" --card --append > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q 'stdin is the body, so pass --session <sid>' "$CARD_OUT" && { echo "ok   K2 --append with no --session is refused: stdin is the body"; pass=$((pass+1)); } \
  || { echo "FAIL K2 --append with no --session is refused: stdin is the body (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
{ cat "$(read_card_copy "$CCLONE" "$K2A")"; printf 'READY — a second one\n'; } > "$TMP/k2.x" && write_card_view "$CCLONE" "$K2A" < "$TMP/k2.x"
printf '## task\n- `skills/session-kickoff/SKILL.md:1`\n' | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 2 ] && grep -q 'holds 2 READY lines after its startup lines, not one' "$CARD_OUT" && { echo "ok   K2 a card holding two READY lines is refused, not stacked"; pass=$((pass+1)); } \
  || { echo "FAIL K2 a card holding two READY lines is refused, not stacked (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
write_card_view "$CCLONE" "$K2A" < "$TMP/k2.before"

# AC9 — a unique basename resolves; an ambiguous one is annotated with the tracked count.
n_readme=$(git -C "$CWT" ls-files | awk -F/ '$NF=="README.md"' | wc -l | tr -d '[:space:]')
{ render_task_section; printf '## read\n- `manifest-check.sh:60` — unique\n- `README.md:1` — many\n%s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2A" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC9 the basename append exits 0" "0" "$got"
check_eq "K2 AC9 a unique basename citation resolves and is not annotated" '- `README.md:1` — many' "$(read_next_line '- `manifest-check.sh:60`')"
check_eq "K2 AC9 an ambiguous basename is annotated with the tracked count" "UNVERIFIED — README.md:1 (ambiguous: $n_readme matches)" "$(read_next_line '- `README.md:1`')"

# AC5 — the sentinel: a body whose only READY line is the sentinel leaves it; a real one replaces
# it; a body without one goes in before it and leaves it.
K2B="$NONCE-k2b"
run_card "K2 AC5 setup: a fresh card with the sentinel" "$CWT" 0 - --card --write --session "$K2B"
printf '## open\n- `skills/session-kickoff/SKILL.md:1`\nREADY — none yet\n' | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2B" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC5 a body whose only READY line is the sentinel exits 0" "0" "$got"
check_eq "K2 AC5 ...and the card holds exactly one READY line" "1" "$(grep -c '^READY — ' "$(read_card_copy "$CCLONE" "$K2B")")"
check_eq "K2 AC5 ...which is the sentinel, last" "READY — none yet" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2B")")"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n%s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2B" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC5 a real READY line replaces the sentinel: one READY line" "1" "$(grep -c '^READY — ' "$(read_card_copy "$CCLONE" "$K2B")")"
check_eq "K2 AC5 ...and it is the body's" "$(render_ready_line "$wt_head")" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2B")")"
check_eq "K2 AC5 ...and the earlier no-READY body went with the tail" "0" "$(grep -c '^## open' "$(read_card_copy "$CCLONE" "$K2B")")"
printf '## open\n- parked: `skills/session-kickoff/SKILL.md:2`\n' | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2B" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC5 a second append without a READY line leaves the real one, last" "$(render_ready_line "$wt_head")" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2B")")"
check_eq "K2 AC5 ...before which the new body sits" '- parked: `skills/session-kickoff/SKILL.md:2`' "$(tail -2 "$(read_card_copy "$CCLONE" "$K2B")" | head -1)"
check_eq "K2 AC5 ...and the card still holds one READY line and one task section" "1 1" "$(grep -c '^READY — ' "$(read_card_copy "$CCLONE" "$K2B")") $(grep -c '^## task' "$(read_card_copy "$CCLONE" "$K2B")")"

# TOOL-cMendedVintage-16 — the charter-conformant READY line. The charter's [r1] makes an emitted micro-format
# a markdown list item, so the form a kickoff actually writes carries a leading `- `. Before the
# anchor was widened all four arms below failed: the body read as carrying NO READY line, so the
# append took the no-READY branch, left the sentinel last, skipped the `tree —` re-render, and
# `--card --check` then saw no real READY line and never demanded the `## task` section. A WIDENING,
# not a swap — the bare form the AC5 block above exercises is every card already on disk.
K2R="$NONCE-k2r"
run_card "K2 R1 setup: a fresh card with the sentinel" "$CWT" 0 - --card --write --session "$K2R"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n- %s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2R" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 R1 a list-item READY line appends" "0" "$got"
check_eq "K2 R1 ...replaces the sentinel, which is gone" "0" "$(grep -c 'READY — none yet' "$(read_card_copy "$CCLONE" "$K2R")")"
check_eq "K2 R1 ...and is the card's last line" "- $(render_ready_line "$wt_head")" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2R")")"
printf '## open\n- parked: `skills/session-kickoff/SKILL.md:2`\n' | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2R" > "$CARD_OUT" 2>&1)
check_eq "K2 R1 a later bodiless-READY append still moves it last, not duplicated" "1 - $(render_ready_line "$wt_head")" \
  "$(grep -c 'READY — ' "$(read_card_copy "$CCLONE" "$K2R")") $(tail -1 "$(read_card_copy "$CCLONE" "$K2R")")"
sed 's/^## task$/## tsk/' "$(read_card_copy "$CCLONE" "$K2R")" > "$TMP/k2.x" && write_card_view "$CCLONE" "$K2R" < "$TMP/k2.x"
run_card "K2 R1 --card --check counts it as a REAL READY line and demands ## task" "$CWT" 1 "carries a real READY line and no '## task' section" --card --check --session "$K2R"

# AC11 — a real READY line with no `## task` beneath it.
sed 's/^## task$/## tsk/' "$(read_card_copy "$CCLONE" "$K2B")" > "$TMP/k2.x" && write_card_view "$CCLONE" "$K2B" < "$TMP/k2.x"
run_card "K2 AC11 --card --check refuses a real READY line with no ## task section" "$CWT" 1 "carries a real READY line and no '## task' section" --card --check --session "$K2B"
sed 's/^## tsk$/## task/' "$(read_card_copy "$CCLONE" "$K2B")" > "$TMP/k2.x" && write_card_view "$CCLONE" "$K2B" < "$TMP/k2.x"
run_card "K2 AC11 --card --check over a card holding both exits 0" "$CWT" 0 - --card --check --session "$K2B"

# AC10 — written in worktree A, appended from sibling worktree B: B's tree cell, the other startup
# lines byte-identical; a second full body from B replaces the first under a cap two would breach.
# extract_unrebound_lines <card> — its lines less the `tree —` cell, the READY line and the `## pockets` section,
# the three parts a write from another tree moves: every door write refits the section to the room the body leaves.
extract_unrebound_lines() { awk '/^## pockets$/ || /^pockets — skipped: /{ s = 1 } /^recent —/{ s = 0 } !s' "$1" | grep -v -e '^tree — ' -e 'READY — '; }
K2C="$NONCE-k2c"
run_card "K2 AC10 setup: a card written in worktree A" "$CWT" 0 - --card --write --session "$K2C"
cp "$(read_card_copy "$CCLONE" "$K2C")" "$TMP/k2c.before"
k2c_startup=$(extract_unrebound_lines "$TMP/k2c.before" | wc -l | tr -d '[:space:]')   # a fresh card is STARTUP + the sentinel, a READY line
b_head=$(git -C "$CWT2" rev-parse HEAD)
render_big_body() { render_task_section "$1"; printf '## read\n'; awk 'BEGIN{for(i=0;i<60;i++) print "- `skills/session-kickoff/SKILL.md:1` — padding row " i}'; printf 'READY — aTest · node a · card-wt2 · base %s · Tier-2 · gates x\n' "$b_head"; }
k2c_cap=$(( $(wc -c < "$(read_card_copy "$CCLONE" "$K2C")" | tr -d '[:space:]') + $(render_big_body one | wc -c | tr -d '[:space:]') * 3 / 2 ))
render_big_body one | (cd "$CWT2" && CARD_CAP_BYTES=$k2c_cap bash "$CHECK" --card --append --session "$K2C" > "$CARD_OUT" 2>&1); got=$?
check_eq "K2 AC10 the append from worktree B exits 0" "0" "$got"
check_eq "K2 AC10 the tree cell names B's toplevel, kind, branch, BASE and dirty count" \
  "tree — $(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT2" rev-parse --show-toplevel) · worktree · branch card-wt2 · BASE $b_head · $(n=$(git -C "$CWT2" status --porcelain | wc -l | tr -d '[:space:]'); [ "$n" = 0 ] && echo clean || echo "dirty $n")" \
  "$(grep -m1 '^tree — ' "$(read_card_copy "$CCLONE" "$K2C")")"
# The append adds one startup line, its `project-map —` cell (TOOL-dFurnishedOrders-13), which is dropped here too.
check_eq "K2 AC10 the other startup lines but the pockets section are byte-identical" \
  "$(extract_unrebound_lines "$TMP/k2c.before")" "$(extract_unrebound_lines "$(read_card_copy "$CCLONE" "$K2C")" | grep -v '^project-map — ' | head -n "$k2c_startup")"
render_big_body two | (cd "$CWT2" && CARD_CAP_BYTES=$k2c_cap bash "$CHECK" --card --append --session "$K2C" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && { echo "ok   K2 AC10 a second full body from B lands under a cap two bodies would breach"; pass=$((pass+1)); } \
  || { echo "FAIL K2 AC10 a second full body from B lands under a cap two bodies would breach (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_eq "K2 AC10 ...and the card holds one READY line, one task section, the second title" "1 1 1 0" \
  "$(grep -c '^READY — ' "$(read_card_copy "$CCLONE" "$K2C")") $(grep -c '^## task' "$(read_card_copy "$CCLONE" "$K2C")") $(grep -c 'Title:\*\* two' "$(read_card_copy "$CCLONE" "$K2C")") $(grep -c 'Title:\*\* one' "$(read_card_copy "$CCLONE" "$K2C")")"

# ---- the aReplayedCard closing review, round 1: F1, F7, F8 and F9, each observed RED first -------
# F1 — memory-tree installed WITHOUT memory-recall: the reader is present and so is its grammar,
# which is the memory-tree kit's own `id_grammar.py` since PLAY-dOrderedCharter-18. The recall kit's
# extractor is hidden in the worktree for the one arm and restored after it, and the append still
# CHECKS the card's id citations — no "id citations unchecked" NOTE — and judges the paths.
K2E="$NONCE-k2e"
run_card "F1 setup: a card for the no-grammar arm" "$CWT" 0 - --card --write --session "$K2E"
# PLAY-dOrderedCharter-17 S10: the recall kit is a declared slot. With none to hide the hidden-reader
# arm skips with the slot line, its 2 assertions counted.
if [ -z "$RECALL_REL" ]; then
  echo "skip slot point.memory.consult · not-installed: the hidden-reader arm F1 skips, no memory-recall kit resolving to hide; its 2 assertions are counted, not run"
  pass=$((pass+2))
else
mv "$CWT/$RECALL_REL/extract.py" "$CWT/$RECALL_REL/extract.py.hid"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n%s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2E" > "$CARD_OUT" 2>&1); got=$?
mv "$CWT/$RECALL_REL/extract.py.hid" "$CWT/$RECALL_REL/extract.py"
[ "$got" = 0 ] && ! grep -q '^NOTE: id citations unchecked' "$CARD_OUT" && grep -q ' 1 tokens · 0 unverified ' "$CARD_OUT" \
  && { echo "ok   F1 a reader with no memory-recall kit still checks ids, no NOTE, the path is judged, the append lands (exit 0)"; pass=$((pass+1)); } \
  || { echo "FAIL F1 a reader with no memory-recall kit still checks ids, no NOTE, the path is judged, the append lands (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
check_eq "F1 ...and the card ends with the body's READY line" "$(render_ready_line "$wt_head")" "$(tail -1 "$(read_card_copy "$CCLONE" "$K2E")")"
fi
# F7 — a root-level tracked file cited by NAME is a path token (the spec-token lint's "exact tracked
# path" half); a slashless dotted word that is not tracked (`e.g`) is nothing, never an UNVERIFIED.
{ render_task_section; printf '## read\n- read AGENTS.md first, e.g. before TOOL-zCardFixture-10\n%s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2E" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && grep -q ' 2 tokens · 0 unverified ' "$CARD_OUT" \
  && { echo "ok   F7 a root-level tracked file cited by name and an id are 2 tokens, 0 unverified, and e.g is nothing (exit 0)"; pass=$((pass+1)); } \
  || { echo "FAIL F7 a root-level tracked file cited by name and an id are 2 tokens, 0 unverified, and e.g is nothing (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# F8 — a `..` citation is a claim about some other tree: skipped, never handed to `git ls-files`,
# whose `outside repository` fatal used to refuse the whole body.
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md` and ../../outside.md\n%s\n' "$(render_ready_line "$wt_head")"; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$K2E" > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && grep -q ' 1 tokens · 0 unverified ' "$CARD_OUT" \
  && { echo "ok   F8 a ..-segment citation beside a tracked path is skipped and the body lands (exit 0)"; pass=$((pass+1)); } \
  || { echo "FAIL F8 a ..-segment citation beside a tracked path is skipped and the body lands (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# F9 — `--card --check` grades what the SESSION wrote: a commit subject in the writer's `recent —`
# block naming an untracked path is git's text, blanked before the check, never an UNVERIFIED.
K2F="$NONCE-k2f"
git -C "$CWT2" commit -q --no-verify --allow-empty -m "drop vendor/gone.sh from the bar" \
  || { echo "FAIL F9 setup: the fixture commit in worktree B failed"; fail=$((fail+1)); }
f9_head=$(git -C "$CWT2" rev-parse HEAD)
run_card "F9 setup: a card whose recent block names vendor/gone.sh" "$CWT2" 0 "drop vendor/gone.sh from the bar" --card --write --session "$K2F"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\nREADY — aTest · node a · card-wt2 · base %s · Tier-2 · gates x\n' "$f9_head"; } | (cd "$CWT2" && bash "$CHECK" --card --append --session "$K2F" > "$CARD_OUT" 2>&1); got=$?
check_eq "F9 setup: the body over that card appends" "0" "$got"
run_card "F9 --card --check over a card whose only miss is a commit subject exits 0" "$CWT2" 0 - --card --check --session "$K2F"
check_eq "F9 ...and prints nothing" "0" "$(grep -c . "$CARD_OUT")"

# ---- KICK-dReboundCard-2: --card --rebind re-points a stored card to the tree the verb runs in -----
# A card written in worktree A and given a kickoff body there is rebound from worktree B: the tree cell
# names B, the READY line B's branch and HEAD, and every other line but the `## pockets` section, which
# every door write re-derives, keeps its bytes. RED at 8eb20618, which refuses `--rebind` as no verb.
RB="$NONCE-rb1"
run_card "dReboundCard-2 setup: a card in worktree A" "$CWT" 0 - --card --write --session "$RB"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n'; render_ready_line "$(git -C "$CWT" rev-parse HEAD)"; echo; } | (cd "$CWT" && bash "$CHECK" --card --append --session "$RB" > "$CARD_OUT" 2>&1); got=$?
check_eq "dReboundCard-2 setup: the kickoff body appends in worktree A" "0" "$got"
cp "$(read_card_copy "$CCLONE" "$RB")" "$TMP/rb1.before"
rb_a=$(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT" rev-parse --show-toplevel); rb_b=$(unset GIT_DIR GIT_WORK_TREE; git -C "$CWT2" rev-parse --show-toplevel)
rb_head=$(git -C "$CWT2" rev-parse HEAD)
run_card "dReboundCard-2 AC1 --card --rebind in worktree B exits 0 naming both trees" "$CWT2" 0 " · tree $rb_a → $rb_b" --card --rebind --session "$RB"
check_eq "dReboundCard-2 AC1 the tree cell names worktree B, its branch and HEAD" \
  "tree — $rb_b · worktree · branch card-wt2 · BASE $rb_head · " "$(grep -m1 '^tree — ' "$(read_card_copy "$CCLONE" "$RB")" | grep -o '^tree — .* · BASE [0-9a-f]* · ')"
check_eq "dReboundCard-2 AC1 the READY line carries worktree B's branch and HEAD" \
  "READY — aTest · node a · card-wt2 · base $rb_head · Tier-2 · gates x" "$(grep '^READY — ' "$(read_card_copy "$CCLONE" "$RB")")"
check_eq "dReboundCard-2 AC2 every other line but the pockets section is byte-identical" \
  "$(extract_unrebound_lines "$TMP/rb1.before")" "$(extract_unrebound_lines "$(read_card_copy "$CCLONE" "$RB")")"
# The refusals: a missing card exits 2, a `READY — none yet` card exits 1 naming the kickoff, and each
# leaves the card byte-identical. RED at 8eb20618, whose refusal is the unknown-verb line.
run_card "dReboundCard-2 AC4 --card --rebind over a missing card exits 2" "$CWT2" 2 "so there is no card to rebind" --card --rebind --session "$NONCE-rbnosuch"
run_card "dReboundCard-2 AC4 setup: a none-yet card in worktree B" "$CWT2" 0 - --card --write --session "$NONCE-rb5"
cp "$(read_card_copy "$CCLONE" "$NONCE-rb5")" "$TMP/rb5.before"
run_card "dReboundCard-2 AC4 --card --rebind over a none-yet card exits 1 naming /session-kickoff" "$CWT2" 1 "still reads READY — none yet: no kickoff has appended to it, so there is nothing to re-point; run /session-kickoff in this tree" --card --rebind --session "$NONCE-rb5"
cmp -s "$TMP/rb5.before" "$(read_card_copy "$CCLONE" "$NONCE-rb5")" && { echo "ok   dReboundCard-2 AC4 ...and the none-yet card is byte-identical"; pass=$((pass+1)); } \
  || { echo "FAIL dReboundCard-2 AC4 ...and the none-yet card is byte-identical"; diff "$TMP/rb5.before" "$(read_card_copy "$CCLONE" "$NONCE-rb5")" | sed 's/^/    /'; fail=$((fail+1)); }
# KICK-dReboundCard-5 M5 — the rebind's four other refusals, each leaving its card byte-identical: pins,
# green at e2b506d8, each red under its criterion's staged break. check_card_same <name> <copy> <card>, one row.
check_card_same() {
  cmp -s "$2" "$3" && { echo "ok   $1"; pass=$((pass+1)); } \
    || { echo "FAIL $1"; diff "$2" "$3" | sed 's/^/    /'; fail=$((fail+1)); }
}
cp "$(read_card_copy "$CCLONE" "$RB")" "$TMP/rb1.rebound"
run_card "RB5 M5 --card --rebind --build exits 2 naming the build card's flag" "$CWT2" 2 "--build is the build card's flag" --card --rebind --build x --session "$RB"
check_card_same "RB5 M5 ...and the card is byte-identical" "$TMP/rb1.rebound" "$(read_card_copy "$CCLONE" "$RB")"
sed '/^READY — /s/ · base [0-9a-f]*//' "$TMP/rb1.rebound" > "$TMP/rbnp.before"; write_card_view "$CCLONE" "$NONCE-rbnp" < "$TMP/rbnp.before"
run_card "RB5 M5 --card --rebind over a READY line with no pair exits 2 naming it" "$CWT2" 2 "carries no '<branch> · base <sha>' pair" --card --rebind --session "$NONCE-rbnp"
check_card_same "RB5 M5 ...and that card is byte-identical" "$TMP/rbnp.before" "$(read_card_copy "$CCLONE" "$NONCE-rbnp")"
{ cat "$TMP/rb1.rebound"; grep '^READY — ' "$TMP/rb1.rebound"; } > "$TMP/rbtwo.before"; write_card_view "$CCLONE" "$NONCE-rbtwo" < "$TMP/rbtwo.before"
run_card "RB5 M5 --card --rebind over two READY lines exits 2 naming them" "$CWT2" 2 "holds 2 READY lines" --card --rebind --session "$NONCE-rbtwo"
check_eq "RB5 M5 ...its line is the pre-check's, ending in the rewrite remedy" "1" \
  "$(grep -c "not one; rewrite it with --card --write --session $NONCE-rbtwo\$" "$CARD_OUT")"
check_card_same "RB5 M5 ...and that card is byte-identical" "$TMP/rbtwo.before" "$(read_card_copy "$CCLONE" "$NONCE-rbtwo")"
git init -q "$TMP/rbunborn" && write_card_store "$TMP/rbunborn" && write_card_view "$TMP/rbunborn" "$NONCE-rbu" < "$TMP/rb1.rebound" \
  || { echo "FAIL RB5 M5 setup: no unborn repository under $TMP"; fail=$((fail+1)); }
run_card "RB5 M5 --card --rebind in a repository with no commit exits 2 naming it" "$TMP/rbunborn" 2 "has no commit" --card --rebind --session "$NONCE-rbu"
check_card_same "RB5 M5 ...and that card is byte-identical" "$TMP/rb1.rebound" "$(read_card_copy "$TMP/rbunborn" "$NONCE-rbu")"
# KICK-dReboundCard-5 L1 — the usage header's `--card` verbs and the `--card needs one of` list are each the
# parser's set, read from the checker's own text, so a verb the parser takes and either omits reds. RED at
# e2b506d8, whose header omits rebind. An empty parser read stands as its own text, so it never matches.
render_verb_set() { sort -u | tr '\n' ' '; }   # stdin, one verb a line -> the set, sorted, on one line
rb5_parser=$(grep -E '^    1--.*CARD_VERB=' "$CHECK" | grep -oE '1--[a-z-]+' | cut -c4- | render_verb_set)
[ -n "$rb5_parser" ] || rb5_parser="(the parser's CARD_VERB lines read no verb)"
check_eq "RB5 L1 the usage header's --card verbs are the parser's" "$rb5_parser" \
  "$(grep -oE '^#   manifest-check\.sh --card --[a-z-]+' "$CHECK" | sed 's/.* --card --//' | render_verb_set)"
check_eq "RB5 L1 the --card needs one of list is the parser's" "$rb5_parser" \
  "$(grep -m1 -- '--card needs one of' "$CHECK" | sed 's/.*--card needs one of //; s/".*//' | grep -oE -- '--[a-z-]+' | cut -c3- | render_verb_set)"

# ---- KICK-aRoutedQuill-1: the brief skeleton, the route rules and the `## task` refusal ----------
# Worktree B is free after F9. One fixture commit there: a second spec defining
# `TOOL-zCardFixture-12`, a tracked brief under the fixture build's `prompts/`, and a spec in another
# build; an untracked spec stays beside them. Every refusal leaves its card byte-identical. Each arm
# but AC10's pair is RED against the base checker, which has no skeleton verb and appends any route
# and any task-less READY body; AC10's pair guards the spawn count the route rules must not move.
# AC1 — the skeleton verb answers outside any repository; the ceiling keeps git from finding $TMP's.
mkdir -p "$TMP/nogit"
(cd "$TMP/nogit" && GIT_CEILING_DIRECTORIES="$TMP" git rev-parse --git-dir >/dev/null 2>&1); got=$?
check_eq "KQ AC1 liveness: the skeleton's directory is outside any repository" "128" "$got"
(cd "$TMP/nogit" && GIT_CEILING_DIRECTORIES="$TMP" bash "$CHECK" --brief-skeleton > "$TMP/brief.sk" 2>&1); got=$?
check_eq "KQ AC1 --brief-skeleton exits 0 outside a repository" "0" "$got"
check_eq "KQ AC1 ...and prints the brief's sections, its sub-heads and the route, in order" \
  "## The prompt|## The brief|### Goal|### Items|### Acceptance|### Gates|### Non-goals|### Limitations|### Reuse|## Drawn from the session|## Owner confirmation|## route|" \
  "$(grep -E '^##+ ' "$TMP/brief.sk" | tr '\n' '|')"
check_eq "KQ AC1 ...and the three route line shapes" "1 1 1" \
  "$(grep -c '^- build: <build>$' "$TMP/brief.sk") $(grep -c '^- unit: <FAMILY-slug-seq> · spec <' "$TMP/brief.sk") $(grep -c '^- brief: <' "$TMP/brief.sk")"

QB=memory/builds/zCardFixture
QS10="$QB/spec/2026-09-14-spec-TOOL-zCardFixture-10.md"; QS12="$QB/spec/2026-09-14-spec-TOOL-zCardFixture-12.md"
QSO=memory/builds/zCardOther/spec/2026-09-14-spec-TOOL-zCardOther-1.md; QBRIEF="$QB/prompts/2026-09-14-prompt-TOOL-zCardFixture-10-brief.md"
mkdir -p "$CWT2/$QB/prompts" "$CWT2/${QSO%/*}" \
  && printf '# TOOL-zCardFixture-12 — a second fixture unit\n\n**Status:** SPECCED · rev-1 · 2026-09-14 · node z · Tier-1\n' > "$CWT2/$QS12" \
  && printf '# Brief — zCardFixture: a fixture\n\n**Serves:** research TOOL-zCardFixture-10\n' > "$CWT2/$QBRIEF" \
  && printf '# TOOL-zCardOther-1 — a unit of another build\n' > "$CWT2/$QSO" \
  && git -C "$CWT2" add -A && git -C "$CWT2" commit -q --no-verify -m "fixture: a second unit, a brief, another build" \
  || { echo "FAIL KQ setup: the route fixture commit in worktree B failed"; fail=$((fail+1)); }
printf '# an untracked spec\n' > "$CWT2/$QB/spec/2026-09-14-spec-untracked.md"
q_head=$(git -C "$CWT2" rev-parse HEAD)
print_route_ready() { printf 'READY — aTest · node a · card-wt2 · base %s · Tier-2 · gates x\n' "$q_head"; }
print_route_body() { printf '## route\n- build: zCardFixture\n- unit: %s · spec %s\n- brief: %s\n' "$1" "$2" "${3:-$QBRIEF}"; }   # $1=id $2=spec [$3=brief]
run_route_append() { (cd "$CWT2" && bash "$CHECK" --card --append --session "$1" > "$CARD_OUT" 2>&1); }   # stdin = the body
# check_route_refusal <name> <sid> <want_exit> <want_text> — the body on stdin; the card must stay byte-identical
# to "$TMP/<sid>.before". Called with a redirect, never at a pipe's end, so its counters survive.
check_route_refusal() {
  local got; run_route_append "$2"; got=$?
  if [ "$got" = "$3" ] && grep -qF -- "$4" "$CARD_OUT" && cmp -s "$TMP/$2.before" "$(read_card_copy "$CCLONE" "$2")"; then
    echo "ok   $1"; pass=$((pass+1))
  else
    echo "FAIL $1 (exit $got, want $3, the text '$4' and the card byte-identical)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1))
  fi
}
KQ="$NONCE-kq"
run_card "KQ setup: a card in worktree B" "$CWT2" 0 - --card --write --session "$KQ"
{ render_task_section; printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n'; print_route_ready; } | run_route_append "$KQ"; got=$?
check_eq "KQ setup: a kickoff body lands on it" "0" "$got"

# AC2 + AC10 — a conforming route with no READY line, under the K2 spawn shims.
: > "$SPAWN_LOG"
print_route_body TOOL-zCardFixture-10 "$QS10" | (cd "$CWT2" && PATH="$(render_path_entry "$SHIM"):$PATH" GOV_PYTHON=python bash "$CHECK" --card --append --session "$KQ" > "$CARD_OUT" 2>&1); got=$?   # gov:literal-python — names the SHIM on PATH, which exec's the resolved REAL_PY
check_eq "KQ AC2 a conforming route with no READY line appends" "0" "$got"
check_eq "KQ AC2 ...above the card's last line, its READY line" "- brief: $QBRIEF|$(print_route_ready)|" "$(tail -2 "$(read_card_copy "$CCLONE" "$KQ")" | tr '\n' '|')"
check_eq "KQ AC10 the route rules add no git ls-files spawn" "1" "$(grep '^ls-files -- ' "$SPAWN_LOG" | grep -vc 'session_binding\.py')"
check_eq "KQ AC10 ...and no id reader spawn" "1" "$(grep -c 'corpus_ids.py --print-defined-ids$' "$SPAWN_LOG")"
# AC3 — a second route takes the first's place. TOOL-dWellOiledMachine-38 AC2: the append rewrites the card view
# alone, so the binding's header and its `## delivery` section, planted first, stand byte for byte above the marker.
printf 'delivered — startup · 1 · 2026-09-14T00:00:00Z\n' | (cd "$CWT2" && "$MC_PY" "$CARD_SB" put-section "$KQ" delivery)
sed '/^<!-- card -->$/q' "$CARD_HOME/$KQ.md" > "$TMP/kq.above"
print_route_body TOOL-zCardFixture-12 "$QS12" | run_route_append "$KQ"; got=$?
check_eq "KQ AC3 a second route naming another tracked spec appends" "0" "$got"
check_eq "WOM38 AC2 a route append keeps every byte above the card marker, the delivery section's included" "1|0" \
  "$(grep -c '^## delivery$' "$TMP/kq.above")|$(sed '/^<!-- card -->$/q' "$CARD_HOME/$KQ.md" | cmp -s - "$TMP/kq.above"; echo $?)"
check_eq "KQ AC3 ...and the card holds one route section, the second's" "1 1 0" \
  "$(grep -c '^## route' "$(read_card_copy "$CCLONE" "$KQ")") $(grep -cxF -- "- unit: TOOL-zCardFixture-12 · spec $QS12" "$(read_card_copy "$CCLONE" "$KQ")") $(grep -c '^- unit: TOOL-zCardFixture-10 ' "$(read_card_copy "$CCLONE" "$KQ")")"
# TOOL-aRoutedQuill-12 AC19 — a heading with trailing whitespace is the route the write gate reads
# after its trim, so it replaces the stored route rather than sitting beside it.
print_route_body TOOL-zCardFixture-10 "$QS10" | sed '1s/$/ /' | run_route_append "$KQ"; got=$?
check_eq "KQ AC19 a route whose heading carries a trailing space appends" "0" "$got"
check_eq "KQ AC19 ...and the card holds one route heading, the new one's" "1 1" \
  "$(grep -c '^[[:space:]]*## route[[:space:]]*$' "$(read_card_copy "$CCLONE" "$KQ")") $(grep -c '^- unit: TOOL-zCardFixture-10 ' "$(read_card_copy "$CCLONE" "$KQ")")"

# AC4 — each unresolved route line is refused by its rule, never annotated.
cp "$(read_card_copy "$CCLONE" "$KQ")" "$TMP/$KQ.before"
print_route_body TOOL-zCardFixture-11 "$QS10" > "$TMP/qb"; check_route_refusal "KQ AC4 R3 an id no spec H1 defines is refused" "$KQ" 1 "route R3 REFUSED — line 3: - unit: TOOL-zCardFixture-11" < "$TMP/qb"
print_route_body TOOL-zCardFixture-12 "$QS10" > "$TMP/qb"; check_route_refusal "KQ AC4 R4 an id paired with a spec whose H1 defines another is refused" "$KQ" 1 "carries no unfenced H1 whose first token is TOOL-zCardFixture-12" < "$TMP/qb"
print_route_body TOOL-zCardFixture-10 "$QB/spec/2026-09-14-spec-untracked.md" > "$TMP/qb"; check_route_refusal "KQ AC4 R4 an untracked spec is refused" "$KQ" 1 "route R4 REFUSED — line 3:" < "$TMP/qb"
grep -q 'is not a tracked file' "$CARD_OUT" && ! grep -q UNVERIFIED "$(read_card_copy "$CCLONE" "$KQ")" && { echo "ok   KQ AC4 ...naming the untracked file, never an UNVERIFIED annotation"; pass=$((pass+1)); } \
  || { echo "FAIL KQ AC4 ...naming the untracked file, never an UNVERIFIED annotation"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
print_route_body TOOL-zCardOther-1 "$QSO" > "$TMP/qb"; check_route_refusal "KQ AC4 R4 a spec outside the build's spec/ folder is refused" "$KQ" 1 "is outside $QB/spec/" < "$TMP/qb"
print_route_body TOOL-zCardFixture-10 "$QS10" AGENTS.md > "$TMP/qb"; check_route_refusal "KQ AC4 R5 a brief outside the build folder is refused" "$KQ" 1 "route R5 REFUSED — line 4: - brief: AGENTS.md" < "$TMP/qb"
print_route_body TOOL-zCardFixture-10 "$QS10" "$QS10" > "$TMP/qb"; check_route_refusal "KQ AC4 R5 the unit's own spec as its brief is refused" "$KQ" 1 "is neither under $QB/prompts/ nor $QB/README.md" < "$TMP/qb"
# KICK-dReboundCard-3 AC1 — a brief written and not added is refused with the git add that admits it;
# RED at 8eb20618, whose refusal names no remedy. The brief stays untracked for AC2's pin below.
QBUN="$QB/prompts/2026-09-14-prompt-TOOL-zCardFixture-10-unstaged.md"; printf '# an unstaged brief\n' > "$CWT2/$QBUN"
print_route_body TOOL-zCardFixture-10 "$QS10" "$QBUN" > "$TMP/qb"; check_route_refusal "RB3 AC1 R5 an untracked brief in the tree is refused naming git add -- '<path>'" "$KQ" 1 \
  "route R5 REFUSED — line 4: - brief: $QBUN — $QBUN is not a tracked file: it is in this tree untracked, and git add -- '$QBUN' admits it;" < "$TMP/qb"
# KICK-dReboundCard-5 M1, M2, M7 — R5's remedy is offered only for a plain in-folder brief that is a
# regular file under the root; every other untracked brief gets the bare refusal. check_route_refusal_bare
# <name> <brief>: the refusal naming the brief bare, then no `git add` in its output, two rows. The M1 and
# M2 arms are RED at e2b506d8, which offers the remedy; the M7 arms are pins, red with the checker's
# `[ -f ]` test staged as `true`.
check_route_refusal_bare() {
  print_route_body TOOL-zCardFixture-10 "$QS10" "$2" > "$TMP/qb"
  check_route_refusal "$1" "$KQ" 1 "route R5 REFUSED — line 4: - brief: $2 — $2 is not a tracked file;" < "$TMP/qb"
  check_eq "$1 ...and the output offers no git add" "0" "$(grep -c 'git add' "$CARD_OUT")"
}
check_route_refusal_bare "RB5 M1 R5 a path out of the tree, a file in worktree A, is refused bare" ../card-wt/AGENTS.md
check_route_refusal_bare "RB5 M1 R5 the untracked brief reached through a dot segment is refused bare" "$QB/prompts/../prompts/${QBUN##*/}"
printf '# notes outside prompts/\n' > "$CWT2/$QB/2026-09-14-rb5-notes.md"
check_route_refusal_bare "RB5 M2 R5 an untracked file in the build folder outside prompts/ is refused bare" "$QB/2026-09-14-rb5-notes.md"
rm -f "$CWT2/$QB/2026-09-14-rb5-notes.md"
check_route_refusal_bare "RB5 M7 R5 a prompts/ path naming no file is refused bare" "$QB/prompts/2026-09-14-prompt-rb5-absent.md"
mkdir "$CWT2/$QB/prompts/rb5-dir"
check_route_refusal_bare "RB5 M7 R5 an empty directory under prompts/ is refused bare" "$QB/prompts/rb5-dir"
rmdir "$CWT2/$QB/prompts/rb5-dir"
# AC5 — a malformed route names its shape and --brief-skeleton.
printf '## route\n- unit: TOOL-zCardFixture-10 · spec %s\n- brief: %s\n' "$QS10" "$QBRIEF" > "$TMP/qb"
check_route_refusal "KQ AC5 R2 a route with no - build: line is refused" "$KQ" 1 "the section carries 0 - build: lines, and takes exactly one; the shape is what manifest-check.sh --brief-skeleton prints, and nothing was appended" < "$TMP/qb"
printf '## route\n- build: zCardFixture\n- brief: %s\n' "$QBRIEF" > "$TMP/qb"
check_route_refusal "KQ AC5 R2 a route with no - unit: line is refused" "$KQ" 1 "the section carries no - unit: line; the shape is what manifest-check.sh --brief-skeleton prints" < "$TMP/qb"
{ print_route_body TOOL-zCardFixture-10 "$QS10"; printf -- '- brief: %s\n' "$QBRIEF"; } > "$TMP/qb"
check_route_refusal "KQ AC5 R2 a route with two - brief: lines is refused" "$KQ" 1 "the section carries 2 - brief: lines, and takes exactly one; the shape is what manifest-check.sh --brief-skeleton prints" < "$TMP/qb"
{ print_route_body TOOL-zCardFixture-10 "$QS10"; printf -- '- note: a stray line\n'; } > "$TMP/qb"
check_route_refusal "KQ AC5 R2 a stray line in a route is refused" "$KQ" 1 "line 5: - note: a stray line — a line outside the route grammar" < "$TMP/qb"
{ print_route_body TOOL-zCardFixture-10 "$QS10"; print_route_body TOOL-zCardFixture-12 "$QS12"; } > "$TMP/qb"
check_route_refusal "KQ AC5 R1 a body with two route sections is refused" "$KQ" 1 "route R1 REFUSED — the body carries 2 '## route' sections, and a card holds one; the shape is what manifest-check.sh --brief-skeleton prints" < "$TMP/qb"
# AC7 — a real READY line and no `## task`; the K2 AC3 arm above keeps DEAD PROBE for a token-free one.
{ printf '## open\n- `skills/session-kickoff/SKILL.md:1`\n'; print_route_ready; } > "$TMP/qb"
check_route_refusal "KQ AC7 a real READY body with no ## task section is refused" "$KQ" 1 "MANIFEST env ERROR — the body carries a real READY line and no '## task' section: a kickoff that left no scope does not land on the card, and nothing was appended" < "$TMP/qb"
# AC8 — a route the tree cannot check: no MEMORY_ROOT, then a reader with no grammar (exit 3, as F1).
# The memory-tree reader itself exits non-zero over a conf with no MEMORY_ROOT, which refuses before
# the route rules run; R0's own words are reached in the tree that has neither, the reader hidden.
cp "$CWT2/.memory-tree.conf" "$TMP/qconf"; sed -i '/^MEMORY_ROOT=/d' "$CWT2/.memory-tree.conf"
print_route_body TOOL-zCardFixture-10 "$QS10" > "$TMP/qb"; check_route_refusal "KQ AC8 a route in a tree whose conf declares no MEMORY_ROOT exits 2" "$KQ" 2 "MANIFEST env ERROR — " < "$TMP/qb"
if [ -n "$READER_REL" ]; then
  q_reader="$CWT2/$READER_REL"; mv "$q_reader" "$q_reader.hid"
  check_route_refusal "KQ AC8 R0 ...and, with no id reader either, R0 names the missing MEMORY_ROOT" "$KQ" 2 "route R0: this tree's .memory-tree.conf declares no MEMORY_ROOT" < "$TMP/qb"
  mv "$q_reader.hid" "$q_reader"
else
  echo "skip KQ AC8 R0 with no id reader — gov resolved no id reader, so there is none to hide and R0's MEMORY_ROOT words go unexercised"
fi
cp "$TMP/qconf" "$CWT2/.memory-tree.conf"
# The reader exits 3 only when ITS grammar is absent, which is the memory-tree kit's id_grammar.py.
q_grammar="$CWT2/${READER_REL%/*}/id_grammar.py"; mv "$q_grammar" "$q_grammar.hid"
check_route_refusal "KQ AC8 R0 a route whose id reader exits 3 exits 2" "$KQ" 2 "route R0: no defined-id set" < "$TMP/qb"
grep -q '^NOTE: id citations unchecked' "$CARD_OUT" && { echo "ok   KQ AC8 liveness: the reader took its exit-3 branch"; pass=$((pass+1)); } \
  || { echo "FAIL KQ AC8 liveness: the reader took its exit-3 branch"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
mv "$q_grammar.hid" "$q_grammar"
# AC6 — a route on a card no kickoff has appended to.
KQ6="$NONCE-kq6"
run_card "KQ AC6 setup: a fresh card with the sentinel" "$CWT2" 0 - --card --write --session "$KQ6"
cp "$(read_card_copy "$CCLONE" "$KQ6")" "$TMP/$KQ6.before"
print_route_body TOOL-zCardFixture-10 "$QS10" > "$TMP/qb"; check_route_refusal "KQ AC6 R6 a route on a card still reading READY — none yet is refused" "$KQ6" 1 "route R6 REFUSED — the card still reads READY — none yet: no kickoff has appended to it" < "$TMP/qb"
# KICK-dReboundCard-3 AC2 — the same brief, staged and not committed, appends: a pin, green at 8eb20618
# and at the tip, never red-first. After the last byte-identity arm, since it moves the KQ card; the
# brief is unstaged and removed after, so worktree B's index and HEAD are as the arms below expect.
git -C "$CWT2" add -- "$QBUN"
print_route_body TOOL-zCardFixture-10 "$QS10" "$QBUN" | run_route_append "$KQ"; got=$?
check_eq "RB3 AC2 a staged brief appends" "0" "$got"
check_eq "RB3 AC2 ...and the card names it once" "1" "$(grep -cxF -- "- brief: $QBUN" "$(read_card_copy "$CCLONE" "$KQ")")"
git -C "$CWT2" reset -q -- "$QBUN" && rm -f "$CWT2/$QBUN" && [ -z "$(git -C "$CWT2" status --porcelain -- "$QBUN")" ] \
  || { echo "FAIL RB3 AC2 cleanup: the brief is still staged or present in worktree B"; fail=$((fail+1)); }

# ---- KICK-aOrientedCast-1: the eight task fields, graded at the append ---------------------------
# Worktree B's HEAD is still q_head, so print_route_ready's line is real, and the KQ helpers append
# and check byte identity. Each arm is RED against the base checker, whose skeleton printed six
# fields and whose append landed a task section with any field missing, repeated or unfilled. The
# task values carry no path- or id-shaped token; each body's one token is its `## read` row.
# AC1 — the skeleton verb, outside any repository: eight field lines, in order, with To-do and Reuse
# spelled as the build's interface 6 pins them.
mkdir -p "$TMP/nogit"
(cd "$TMP/nogit" && GIT_CEILING_DIRECTORIES="$TMP" bash "$CHECK" --task-skeleton > "$TMP/task.sk" 2>&1); got=$?
check_eq "KC AC1 --task-skeleton exits 0 outside a repository" "0" "$got"
check_eq "KC AC1 ...and prints eight field lines, in order" \
  "Title|Goal (1–2 sentences)|IN scope|OUT / non-goals|To-do|Reuse|Acceptance check|Gates it must pass|" \
  "$(sed -n 's/^> - \*\*\([^*:]*\).*/\1/p' "$TMP/task.sk" | tr '\n' '|')"
check_eq "KC AC1 ...spelling **To-do:** and **Reuse:** as interface 6 does" "1 1" \
  "$(grep -c '^> - \*\*To-do:\*\* ' "$TMP/task.sk") $(grep -c '^> - \*\*Reuse:\*\* ' "$TMP/task.sk")"
KC="$NONCE-kc"
run_card "KC setup: a card in worktree B" "$CWT2" 0 - --card --write --session "$KC"
render_task_section >/dev/null; KC_TASK=${_render_task_section%$'\n'}
KC_TAIL=$(printf '## read\n- `skills/session-kickoff/SKILL.md:1`\n'; print_route_ready)
# AC2 — all eight filled: it lands, and the card carries the eight.
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | run_route_append "$KC"; got=$?
check_eq "KC AC2 a body filling all eight fields appends" "0" "$got"
check_eq "KC AC2 ...and the card carries the eight field lines" "8" \
  "$(grep -cE '^- \*\*(Title|Goal \(1–2 sentences\)|IN scope|OUT / non-goals|To-do|Reuse|Acceptance check|Gates it must pass)[:*]' "$(read_card_copy "$CCLONE" "$KC")")"
# AC6 — the grammar's admitted variants land: `> ` prefixes with every qualifier kept and the
# Acceptance qualifier across two lines; then no prefix and the OUT label closed `:**`.
printf '## task\n> - **Title:** t\n> - **Goal (1–2 sentences):** refuse a kickoff whose task is unfilled\n> - **IN scope:** the append verb\n> - **OUT / non-goals** (explicit cut-line): the stored card\n> - **To-do:** (the steps in order, each naming what it changes) grade the fields, then store the body\n> - **Reuse:** (each seam this extends, by path) the presence refusal beside it\n> - **Acceptance check** (the observation that proves THIS change — a test it adds, a gate it\n>   moves, an observed behavior; *not* an unrelated green check): an arm sees it\n> - **Gates it must pass:** the checker self-test\n%s\n' "$KC_TAIL" \
  | run_route_append "$KC"; got=$?
check_eq "KC AC6 > prefixes, every qualifier and a two-line Acceptance qualifier append" "0" "$got"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^- \*\*OUT \/ non-goals\*\* (explicit cut-line):/- **OUT \/ non-goals:**/' | run_route_append "$KC"; got=$?
check_eq "KC AC6 the OUT label written **OUT / non-goals:** appends" "0" "$got"
# TOOL-aOrientedCast-15 S5 — a space between the qualifier and its colon: a filled value still lands
# (green on the base too); its placeholder twin is refused below, RED against the base `value()`.
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*OUT \/ non-goals\*\* (explicit cut-line)\):/\1 :/' | run_route_append "$KC"; got=$?
check_eq "KC L1 an OUT label spaced before its colon appends a filled value" "0" "$got"
# AC7 — a body with no READY line and no `## task`, on a card whose READY line is real, is not graded.
printf '## open\n- parked: `skills/session-kickoff/SKILL.md:2`\n' | run_route_append "$KC"; got=$?
check_eq "KC AC7 a body with no READY line and no ## task still appends" "0" "$got"
cp "$(read_card_copy "$CCLONE" "$KC")" "$TMP/$KC.before"
KC_END="every field --task-skeleton prints is filled before a kickoff lands, and nothing was appended"
# AC3 — the six fields the base skeleton names: one refusal naming both new ones. Its text is spelled
# WHOLE, never through KC_END: the harness-arms leg reads assertion lines as written, and this is the
# arm that carries the refusal's signature.
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | grep -v -e '^- \*\*To-do:\*\*' -e '^- \*\*Reuse:\*\*' > "$TMP/qb"
check_route_refusal "KC AC3 a six-field body is refused naming To-do and Reuse" "$KC" 1 \
  "MANIFEST task REFUSED — the '## task' section has no To-do field; has no Reuse field; every field --task-skeleton prints is filled before a kickoff lands, and nothing was appended" < "$TMP/qb"
# AC4 — each placeholder form, in its own append.
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*Reuse:\*\*\) .*/\1 …/' > "$TMP/qb"
check_route_refusal "KC AC4 a Reuse of … is a placeholder" "$KC" 1 "the '## task' section leaves Reuse a placeholder ('…'); $KC_END" < "$TMP/qb"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*To-do:\*\*\) .*/\1/' > "$TMP/qb"
check_route_refusal "KC AC4 an empty To-do is empty" "$KC" 1 "the '## task' section leaves To-do empty; $KC_END" < "$TMP/qb"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*Gates it must pass:\*\*\) .*/\1 TBD/' > "$TMP/qb"
check_route_refusal "KC AC4 Gates of TBD is a placeholder" "$KC" 1 "the '## task' section leaves Gates it must pass a placeholder ('TBD'); $KC_END" < "$TMP/qb"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*IN scope:\*\*\) .*/\1 <the scope>/' > "$TMP/qb"
check_route_refusal "KC AC4 one angle-bracket slot is a placeholder" "$KC" 1 "the '## task' section leaves IN scope a placeholder ('<the scope>'); $KC_END" < "$TMP/qb"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*OUT \/ non-goals\*\* (explicit cut-line):\) .*/\1 none/' > "$TMP/qb"
check_route_refusal "KC AC4 an OUT of none is a placeholder" "$KC" 1 "the '## task' section leaves OUT / non-goals a placeholder ('none'); $KC_END" < "$TMP/qb"
printf '%s\n%s\n' "$KC_TASK" "$KC_TAIL" | sed 's/^\(- \*\*OUT \/ non-goals\*\* (explicit cut-line)\):.*/\1 : …/' > "$TMP/qb"
check_route_refusal "KC L1 an OUT of … spaced before its colon is a placeholder" "$KC" 1 "the '## task' section leaves OUT / non-goals a placeholder ('…'); $KC_END" < "$TMP/qb"
# AC5 — the shipped skeleton fails its own rule, or the rule could never refuse.
printf '## task\n%s\n%s\n' "$TASK_SKELETON_OUT" "$KC_TAIL" > "$TMP/qb"
check_route_refusal "KC AC5 the skeleton itself is refused naming all eight" "$KC" 1 \
  "the '## task' section leaves Title a placeholder ('…'); leaves Goal (1–2 sentences) a placeholder ('…'); leaves IN scope a placeholder ('…'); leaves OUT / non-goals a placeholder ('…'); leaves To-do a placeholder ('…'); leaves Reuse a placeholder ('…'); leaves Acceptance check a placeholder ('…'); leaves Gates it must pass a placeholder ('…'); $KC_END" < "$TMP/qb"
# AC6 — plain labels are not the field grammar, and a repeated field is refused.
printf '## task\n- Title: t\n- Goal: g\n- IN scope: i\n- OUT / non-goals: o\n- To-do: d\n- Reuse: r\n- Acceptance check: a\n- Gates it must pass: g\n%s\n' "$KC_TAIL" > "$TMP/qb"
check_route_refusal "KC AC6 plain labels are refused naming every field absent" "$KC" 1 \
  "the '## task' section has no Title field; has no Goal (1–2 sentences) field; has no IN scope field; has no OUT / non-goals field; has no To-do field; has no Reuse field; has no Acceptance check field; has no Gates it must pass field; $KC_END" < "$TMP/qb"
printf '%s\n- **Reuse:** a second answer\n%s\n' "$KC_TASK" "$KC_TAIL" > "$TMP/qb"
check_route_refusal "KC AC6 a Reuse field carried twice is refused" "$KC" 1 "the '## task' section carries Reuse twice; $KC_END" < "$TMP/qb"
# AC7 — the verdict order: DEAD PROBE still answers a token-free body first, and the task fields
# answer before the stale-BASE refusal (K2 AC8 holds the reverse: eight fields, then exit 2).
{ printf '## task\n- **Title:** t\n'; print_route_ready; } > "$TMP/qb"
check_route_refusal "KC AC7 a token-free READY body is still DEAD PROBE" "$KC" 1 "DEAD PROBE" < "$TMP/qb"
{ printf '## task\n- **Title:** t\n## read\n- `skills/session-kickoff/SKILL.md:1`\n'; render_ready_line "$wt_head"; printf '\n'; } > "$TMP/qb"
check_route_refusal "KC AC7 the task fields answer before a stale BASE" "$KC" 1 "the '## task' section has no Goal (1–2 sentences) field; has no IN scope field; has no OUT / non-goals field; has no To-do field; has no Reuse field; has no Acceptance check field; has no Gates it must pass field; $KC_END" < "$TMP/qb"

# S1 — a tree without the memory-tree kit: the id half announces its skip, and a startup card with
# no path citation is DEAD PROBE on --check.
mkrepo noreader; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
run_card "K2 S1 setup: a card in a tree with no id reader" "$R" 0 - --card --write --session "$NONCE-k2d"
run_card "K2 S1 --card --check with no reader announces the skip and is DEAD PROBE on a token-free card" "$R" 1 "NOTE: id citations unchecked" --card --check --session "$NONCE-k2d"
grep -q 'DEAD PROBE' "$CARD_OUT" && { echo "ok   K2 S7 --card --check over a token-free card is DEAD PROBE"; pass=$((pass+1)); } \
  || { echo "FAIL K2 S7 --card --check over a token-free card is DEAD PROBE"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }
# TOOL-dSteadyHold-11 AC8: this card's one path is the health log its `health —` line names absent, so the
# refusal says how many lines went ungraded and in which cells.
check_eq "SH11 AC8 the card's health cell names the absent health log" "1" \
  "$(grep -c '^health — none recorded: no runlog/health.log' "$(read_card_copy "$R" "$NONCE-k2d")")"
check_eq "SH11 AC8 the DEAD PROBE refusal counts the ungraded lines and names their cells" "1" \
  "$(grep -c 'DEAD PROBE: .* on a line the check grades; not graded — [1-9][0-9]* line(s) of the cells whose inputs sit outside the tree: cli worktrees drift memory health$' "$CARD_OUT")"

# L3 (aRepatriatedFork closing review, round 1) — the checker run from OUTSIDE the repo it grades,
# as the per-machine junction copy is, still finds a flat `memory-tree/` reader in that repo: the
# resolver is tried anchored at the repo root after its own dir. A stub reader defines
# `TOOL-zFlatReader-1`; the body cites `-2` as well, so graded ids make 2 tokens with 1 miss, and
# skipped ids make none at all (DEAD PROBE).
# TOOL-aRepatriatedFork-46: the reader's directory is spelled by the memory-tree kit's NAME in this
# install, resolved the way the checker resolves it: the sibling-kit resolver anchored at the
# checker's directory and then at the repo root, then the one reader the repo tracks, which is the
# checker's own last rung and the only one that reaches gov, whose kickoff kit sits under skills/.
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
MT_DIR=""
if _mt_py=$(resolve_python 2>/dev/null); then
  for _mt_here in "$(dirname "$CHECK")" "$GOVROOT"; do
    MT_DIR=$(resolve_kit_dir "$_mt_py" memory-tree corpus_ids.py "$_mt_here" 2>/dev/null) && break
  done
fi
[ -n "$MT_DIR" ] || MT_DIR=$(dirname "$(git -C "$GOVROOT" ls-files -- '*/corpus_ids.py' | head -1)")
MT_NAME=${MT_DIR##*/}
mkrepo flatreader; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"
mkdir -p "$R/$MT_NAME" "$TMP/junction"
printf 'print("# id-ere: TOOL-zFlatReader-[0-9]+")\nprint("TOOL-zFlatReader-1")\n' > "$R/$MT_NAME/corpus_ids.py"
cp "$CHECK" "$TMP/junction/manifest-check.sh"
L3_CHECK=$CHECK; CHECK="$TMP/junction/manifest-check.sh"
run_card "L3 setup: a card in a flat-layout tree, from a checker outside it" "$R" 0 - --card --write --session "$NONCE-l3"
printf '## records\n- TOOL-zFlatReader-2 — cited, undefined\n- TOOL-zFlatReader-1 — defined\n' | (cd "$R" && bash "$CHECK" --card --append --session "$NONCE-l3" > "$CARD_OUT" 2>&1); got=$?
CHECK=$L3_CHECK
[ "$got" = 0 ] && grep -q '^UNVERIFIED — TOOL-zFlatReader-2$' "$CARD_OUT" && grep -q ' 2 tokens · 1 unverified ' "$CARD_OUT" \
  && { echo "ok   L3 a checker outside the repo grades ids through the repo's flat memory-tree reader (exit 0)"; pass=$((pass+1)); } \
  || { echo "FAIL L3 a checker outside the repo grades ids through the repo's flat memory-tree reader (exit $got)"; sed 's/^/    /' "$CARD_OUT"; fail=$((fail+1)); }

# ---- TOOL-dFurnishedOrders-1 AC4 AC5 AC6: recall re-verified once, at the append -----------------
# A READY body citing the fixture's one record, which names `src/a.py` in a code span, a later commit having moved
# `src/a.py`: over the codebase-map kit copied in flat the row gains its `RECALL — stale` line and the append
# counts one, `--card --check` judges no token of that line, whose source sits in a directory so it would
# read as a path, and with the kit's `map_diff.py` gone one `RECALL — unchecked:` line sits under the
# heading, exit 0. The id reader is a stub, as L3's is. Staged red by dropping the `check_card_recall` call,
# and the check row alone by dropping `RECALL` from `extract_card_tokens`' blank rule. Neither
# break was run by the pass that wrote this, which probed the same behaviours over its own fixture.
# WHAT IT DOES NOT CHECK: the staleness rule, which the codebase-map kit's own selftest holds.
CM_DIR=""
if [ -n "$_mt_py" ]; then
  for _mt_here in "${CHECK%/*}" "$GOVROOT"; do
    CM_DIR=$(resolve_kit_dir "$_mt_py" codebase-map map_diff.py "$_mt_here" 2>/dev/null) && break
  done
fi
[ -n "$CM_DIR" ] || { CM_DIR=$(git -C "$GOVROOT" ls-files -- '*/map_diff.py' | head -1); CM_DIR=${CM_DIR%/*}; }
if [ ! -f "$GOVROOT/$CM_DIR/map_diff.py" ]; then
  echo "SKIP recall arms — no codebase-map kit holding map_diff.py resolves here"; RECALL_SKIPPED=5
else
  RECALL_SKIPPED=0; CM_NAME=${CM_DIR##*/}
  mkrepo recall; mkdir -p "$R/memory" "$R/src" "$R/$CM_NAME" "$R/$MT_NAME"
  cp "$GOVROOT/$CM_DIR"/*.py "$R/$CM_NAME/"; cp "$GOVROOT/$MT_DIR"/*.py "$R/$MT_NAME/"
  printf 'print("# id-ere: TOOL-zRecallArm-[0-9]+")\nprint("TOOL-zRecallArm-1")\n' > "$R/$MT_NAME/corpus_ids.py"
  printf 'MEMORY_ROOT=memory\n' > "$R/.memory-tree.conf"
  printf 'one\n' > "$R/src/a.py"; printf 'Read `src/a.py:%s`.\n' 1 > "$R/memory/rec.md"; commit_all "$R" "the record and its source"
  printf 'two\n' > "$R/src/a.py"; commit_all "$R" "the source moves"
  recall_blob=$(git -C "$R" rev-parse HEAD:src/a.py)
  write_recall_card() { # <sid> -> the append's exit, its output in $CARD_OUT and the card at $R/.git/orientation/<sid>.md
    (cd "$R" && bash "$CHECK" --card --write --session "$1" </dev/null >/dev/null 2>&1)
    { render_task_section; printf '## records\n- `memory/rec.md:1` — the design\n'; render_ready_line "$(head_sha "$R")"; echo; } \
      | (cd "$R" && bash "$CHECK" --card --append --session "$1" > "$CARD_OUT" 2>&1)
  }
  write_recall_card "$NONCE-rc1"; got=$?
  check_eq "recall AC4 the row citing a record whose source moved carries its stale line, exit 0" \
    "0 RECALL — stale memory/rec.md stale=src/a.py@${recall_blob:0:12}" "$got $(grep -A1 '^- `memory/rec.md:1`' "$R/.git/orientation/$NONCE-rc1.md" | tail -1)"
  check_eq "recall AC4 the appended line counts it" "1" "$(grep -c '^appended — .* · 1 stale · ' "$CARD_OUT")"
  (cd "$R" && bash "$CHECK" --card --check --session "$NONCE-rc1" > "$CARD_OUT" 2>&1)
  check_eq "recall AC6 --card --check judges no token of the stale line" "0" "$(grep -c 'src/a\.py' "$CARD_OUT")"
  git -C "$R" rm -q --cached "$CM_NAME/map_diff.py"; rm -f "$R/$CM_NAME/map_diff.py"; commit_all "$R" "no map kit"
  write_recall_card "$NONCE-rc2"; got=$?
  check_eq "recall AC5 with no map kit one unchecked line sits under the heading, exit 0" \
    "0 RECALL — unchecked: no codebase-map map_diff.py resolves in this tree" "$got $(grep -A1 '^## records' "$R/.git/orientation/$NONCE-rc2.md" | tail -1)"
  check_eq "recall AC5 the appended line counts no record as fresh or stale" "1" "$(grep -c '^appended — .* · ? stale · ' "$CARD_OUT")"
fi

# ---- TOOL-dFurnishedOrders-13 AC1 to AC5: the `project-map —` cell, placed and shape-checked at the append ----
# READY bodies with and without a cell, appended before and after a stub `gov_map.py` is tracked under the flat
# memory-tree home, and one under a lowered cap. The id reader is a stub whose grammar matches the id the
# not-installed cell names and defines none, as in an adopter's tree. Staged red by dropping the
# `check_card_map` call, which lands a card with no cell and refuses nothing; the cap row by placing the cell after
# the cap is measured; the check row by dropping `check_card`'s MAP_ABSENT rule; the rewrite row by dropping `keep`
# from the door's carry. No break was run by the pass that wrote this, which probed the same behaviours over its
# own fixture. WHAT IT DOES NOT CHECK: the renderer, or that the head is the header it prints now.
MAP_HEAD='project-map — map t1 · nodes 3 · lines 3'
MAP_CELL="$MAP_HEAD
  layer — a row long enough to weigh more than the card's one pockets line does on its own
  overlaps — zKit (gone/none.sh), a second row as long, so the cap below has no slack to hide in
"
MAP_NONE='project-map — not-installed: no gov_map.py in this tree (TOOL-dTotalRecall-14)'
mkrepo mapcell; mkdir -p "$R/$MT_NAME"
printf 'print("# id-ere: TOOL-[A-Za-z]+-[0-9]+")\nprint("TOOL-zMapArm-1")\n' > "$R/$MT_NAME/corpus_ids.py"
commit_all "$R" "no map renderer"
run_map_append() { # <sid> <cell text, or empty> -> the append's exit, its output in $CARD_OUT; the cell sits above a row citing a missing path
  { render_task_section; printf '%s## read\n- `docs/GOV.md:1`\n## records\n- `nope/missing.md:1` — a row\n' "$2"; render_ready_line "$(head_sha "$R")"; echo; } \
    | (cd "$R" && bash "$CHECK" --card --append --session "$1" > "$CARD_OUT" 2>&1)
}
check_map_refusal() { # <name> <sid> <cell text> <want text> — exit 1 naming the text, the card byte-identical
  local got; cp "$(read_card_copy "$R" "$2")" "$TMP/map.before"
  run_map_append "$2" "$3"; got=$?
  check_eq "$1" "1 1 0" "$got $(grep -cF -- "$4" "$CARD_OUT") $(cmp -s "$TMP/map.before" "$(read_card_copy "$R" "$2")"; echo $?)"
}
run_card "map cell: a card with no renderer" "$R" 0 - --card --write --session "$NONCE-mc1"
run_map_append "$NONCE-mc1" ""; got=$?
check_eq "map cell AC1 with no renderer the not-installed cell sits after live —, exit 0" "0 $MAP_NONE" \
  "$got $(grep -A1 '^live — ' "$(read_card_copy "$R" "$NONCE-mc1")" | tail -1)"
(cd "$R" && bash "$CHECK" --card --check --session "$NONCE-mc1" </dev/null > "$CARD_OUT" 2>&1)
check_eq "map cell: --card --check judges no token of the not-installed cell, and still the row's" "0 1" \
  "$(grep -c 'TOOL-dTotalRecall-14' "$CARD_OUT") $(grep -c '^UNVERIFIED — nope/missing.md:1 ' "$CARD_OUT")"
check_map_refusal "map cell AC2 a cell composed from no map is refused, the card untouched" "$NONCE-mc1" "$MAP_CELL" \
  "MANIFEST map REFUSED — the body carries a 'project-map —' cell, and the map is not installed: no gov_map.py in this tree, so the append writes that state itself; drop the cell, and nothing was appended"
printf '%s## read\n- `docs/GOV.md:1`\n' "$MAP_CELL" | (cd "$R" && bash "$CHECK" --card --append --session "$NONCE-mc1" > "$CARD_OUT" 2>&1); got=$?
check_eq "map cell S4 a cell in a body with no READY line is refused, the card untouched" "1 1 0" \
  "$got $(grep -cF -- "MANIFEST map REFUSED — the body carries a 'project-map —' cell and no READY line; the cell lands with the kickoff's READY body, and nothing was appended" "$CARD_OUT") $(cmp -s "$TMP/map.before" "$(read_card_copy "$R" "$NONCE-mc1")"; echo $?)"
printf 'print("map t1")\n' > "$R/$MT_NAME/gov_map.py"; commit_all "$R" "a stub renderer"
run_card "map cell: a card with the stub renderer" "$R" 0 - --card --write --session "$NONCE-mc2"
check_map_refusal "map cell AC4 a body with no cell is refused where the map is installed" "$NONCE-mc2" "" \
  "'project-map —' cells, and takes exactly one whose head is 'project-map — map <tree> · nodes <n> · lines <n>', the header line gov_map.py prints, copied verbatim; nothing was appended"
check_map_refusal "map cell AC4 a head off the grammar is refused" "$NONCE-mc2" "project-map — level 0
" "'project-map — map <tree> · nodes <n> · lines <n>'"
check_map_refusal "map cell S4 two cells are refused" "$NONCE-mc2" "$MAP_CELL$MAP_CELL" "carries 2 'project-map —' cells"
run_map_append "$NONCE-mc2" "$MAP_CELL"; got=$?
map_card=$(read_card_copy "$R" "$NONCE-mc2")
check_eq "map cell AC3 the head and both rows sit after live —, exit 0" "0 live|$MAP_HEAD|  layer|  overlaps|" \
  "$got $(grep -A3 '^live — ' "$map_card" | sed -e 's/^live — .*/live/' -e 's/^\(  [a-z]*\) — .*/\1/' | tr '\n' '|')"
check_eq "map cell AC3 the tail below recent — holds no cell" "0" "$(sed '1,/^recent —/d' "$map_card" | grep -c '^project-map — ')"
check_eq "map cell: each miss sits beneath its own row, one lifted with the cell and one in the tail" \
  "UNVERIFIED — gone/none.sh|UNVERIFIED — nope/missing.md:1" \
  "$(grep -A1 '^  overlaps — ' "$map_card" | tail -1)|$(grep -A1 '^- `nope/missing.md:1`' "$map_card" | tail -1)"
map_cap=$(( $(grep -v '^pockets — ' "$map_card" | wc -c) - $(awk '/^project-map — /{f=1} f && !/^(project-map — |  |UNVERIFIED — )/{f=0} f' "$map_card" | wc -c) + 10 ))
cp "$map_card" "$TMP/map.before"
CARD_CAP_BYTES=$map_cap run_map_append "$NONCE-mc2" "$MAP_CELL"; got=$?
check_eq "map cell AC5 a cell that takes the card over its cap is refused by the cap, the card untouched" "2 1 0" \
  "$got $(grep -c " over the $map_cap-byte cap" "$CARD_OUT") $(cmp -s "$TMP/map.before" "$(read_card_copy "$R" "$NONCE-mc2")"; echo $?)"
run_card "map cell: the card written again over its kickoff" "$R" 0 - --card --write --session "$NONCE-mc2"
check_eq "map cell: a fresh startup over a kept kickoff carries its cell" "$MAP_HEAD" \
  "$(grep -A1 '^live — ' "$(read_card_copy "$R" "$NONCE-mc2")" | tail -1)"
# TOOL-dFurnishedOrders-30 AC5 — a renderer that exits 1: a body with no cell lands and the card names the state and
# its exit, and `--card --check` judges no token of that cell. TOOL-dFurnishedOrders-37 AC10 — the stub notes each run
# beside itself: that body adds one, and a body carrying a valid cell lands with it and adds none. AC9 — a renderer that
# sleeps past the bound leaves the append returning with the cut-off named, and one that leaves a sleeper holding its
# stdout and exits 0 is answered at its own exit, the body refused for its missing cell. Staged red by running level 0
# for every READY body in `check_card_map`, under which the valid cell adds a run.
MAP_FAILED='project-map — unavailable: gov_map.py exited 1'; MAP_RUNS="$R/$MT_NAME/gov_map.py.runs"
printf 'open(__file__ + ".runs", "a").write("run\\n")\nraise SystemExit(1)\n' > "$R/$MT_NAME/gov_map.py"; commit_all "$R" "a failing renderer"
run_card "map cell: a card with a failing renderer" "$R" 0 - --card --write --session "$NONCE-mc3"
run_map_append "$NONCE-mc3" ""; got=$?
check_eq "map cell dFO30 AC5 a failing renderer's cell names its exit after live —, exit 0" "0 $MAP_FAILED" \
  "$got $(grep -A1 '^live — ' "$(read_card_copy "$R" "$NONCE-mc3")" | tail -1)"
(cd "$R" && bash "$CHECK" --card --check --session "$NONCE-mc3" </dev/null > "$CARD_OUT" 2>&1)
check_eq "map cell dFO30 AC5 --card --check judges no token of the unavailable cell, and still the row's" "0 1" \
  "$(grep -c 'gov_map\.py' "$CARD_OUT") $(grep -c '^UNVERIFIED — nope/missing.md:1 ' "$CARD_OUT")"
check_eq "map cell dFO37 AC10 the body with no cell ran the renderer once" "1" "$(grep -c . "$MAP_RUNS")"
rm -f "$MAP_RUNS"; run_map_append "$NONCE-mc3" "$MAP_CELL"; got=$?
check_eq "map cell dFO37 AC10 a valid cell over a failing renderer lands, and nothing is run" "0 $MAP_HEAD 0" \
  "$got $(grep -A1 '^live — ' "$(read_card_copy "$R" "$NONCE-mc3")" | tail -1) $([ -e "$MAP_RUNS" ]; echo $((1 - $?)))"
printf 'import time\ntime.sleep(60)\n' > "$R/$MT_NAME/gov_map.py"; commit_all "$R" "a renderer that hangs"
run_card "map cell: a card with a renderer that hangs" "$R" 0 - --card --write --session "$NONCE-mc4"
map_t0=$SECONDS; CARD_LOAD_BOUND=2 run_map_append "$NONCE-mc4" ""; got=$?
check_eq "map cell dFO37 AC9 a renderer past its bound is cut off and named, and the append returns" "0 1 1" \
  "$got $(grep -cE '^project-map — unavailable: gov_map\.py exited (124|137)$' "$(read_card_copy "$R" "$NONCE-mc4")") $([ $((SECONDS - map_t0)) -lt 60 ] && echo 1 || echo 0)"
printf 'import subprocess, sys\nsubprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])\n' > "$R/$MT_NAME/gov_map.py"
commit_all "$R" "a renderer that leaves a sleeper"
run_card "map cell: a card with a renderer that leaves a sleeper" "$R" 0 - --card --write --session "$NONCE-mc5"
map_t0=$SECONDS
CARD_LOAD_BOUND=30 check_map_refusal "map cell dFO37 AC9 a renderer that leaves a sleeper on its stdout answers at its own exit" \
  "$NONCE-mc5" "" "the body carries 0 'project-map —' cells"
check_eq "map cell dFO37 AC9 ...before the sleeper wakes" "1" "$([ $((SECONDS - map_t0)) -lt 60 ] && echo 1 || echo 0)"

# ---- TOOL-aGraftedHelix-2: the `claims —` cell, each arm observed RED on a staged break first ----
# Every arm writes in worktree A of the card clone, whose one remote is re-pointed at a bare
# repository of seeded claims and restored after the block. A claim is a real `gov-claim` commit over
# the empty tree, set by update-ref in the bare repository: the ref state the driver's push leaves.
# Ages count back from one clock read here, and the driver ages a claim by its own first sighting, the clone's
# change feed, so an aged claim's sighting is planted there. The stale split is the driver's
# `leases.expiry-hours`, 24 by default, over the claim's newest RENEWING beat, never read by the card.
# The driver is found the way the checker finds it, never by a spelled kit path. An arm that swaps
# the driver, the conf, the remote or PATH restores it before the next one.
CLB="$TMP/claims.git"; CLURL0=$(git -C "$CCLONE" remote get-url origin)
CLDRV=$(ROOT="$CWT" MC_DIR="$(dirname "$CHECK")" resolve_kit_file unattended unattended.sh)
CLDRV_REL=${CLDRV#"$CWT"/}
git init -q --bare "$CLB" && git -C "$CCLONE" remote set-url origin "$CLB" && [ -n "$CLDRV" ] \
  || { echo "FAIL claims fixture: no bare remote at $CLB, no re-pointed origin, or no driver resolved in $CWT"; fail=$((fail+1)); }
CLET=$(git -C "$CLB" hash-object -t tree -w --stdin </dev/null)
CLNOW=$(date +%s)
# seed_sighting <slug> <age in s> — the clone first saw that claim's tip that long ago.
seed_sighting() {
  local s
  s=$(awk -F'\t' '$1 ~ /^[0-9]+$/ { s = $1 } END { print s + 1 }' "$CCLONE/.git/gov-feed.log" 2>/dev/null)
  printf '%s\trefs/gov/runs/%s\truns\t%s\t%s\t%s\n' "${s:-1}" "$1" "$CLET" "$(git -C "$CLB" rev-parse "refs/gov/runs/$1")" \
    "$(date -u -d "@$((CLNOW - $2))" +%Y-%m-%dT%H:%M:%SZ)" >>"$CCLONE/.git/gov-feed.log"
}
# seed_claim <slug> <status> <beat age in s, or - for no beat-utc line> [age of its last renewing beat in s] — with
# the fourth, that beat is seeded and sighted first and the claim's tip is a `renews: no` beat over it.
seed_claim() {
  local b c l="" up=()
  b=$(date -u -d "@$((CLNOW - ${3/-/0}))" +%Y-%m-%dT%H:%M:%SZ)
  [ "$3" = - ] || l="beat-utc: $b"
  if [ -n "${4:-}" ]; then seed_claim "$1" "$2" "$4"; seed_sighting "$1" "$4"; up=(-p "refs/gov/runs/$1"); l="$l"$'\n'"renews: no"; fi
  c=$(printf 'gov-claim %s\n\nslug: %s\nnode: n1\nhost: h1\nsession: s1\nkeepalive: k1\nstatus: %s\nlease-utc: %s\n%s\n' "$1" "$1" "$2" "$b" "$l" \
    | GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@test git -C "$CLB" commit-tree ${up[@]+"${up[@]}"} "$CLET") \
    && git -C "$CLB" update-ref "refs/gov/runs/$1" "$c"
}
remove_claims() { git -C "$CLB" for-each-ref --format='delete %(refname)' refs/gov/runs/ | git -C "$CLB" update-ref --stdin; }
# Every arm below but AC14's off arm reads claims, which the driver does only where RUN_CLAIMS is `on`
# (TOOL-aGraftedHelix-32): this repository's conf says so, and a clone whose conf does not is switched
# on here, in the work tree alone, so these verdicts never rest on what the cloned repository declares.
# The card fixture commit deletes the conf so other cards skip the `overlaps —` read (KICK-aMendedFleet-2);
# this block puts the cloned one back, untracked, removes it after, and bounds that read at 1s, since
# the conf turns it on too and AC5's sleeping driver would otherwise hold each write for its default.
git -C "$CWT" show 'HEAD^:.unattended.conf' > "$CWT/.unattended.conf" 2>/dev/null \
  || { echo "FAIL claims fixture: the cloned tip carries no .unattended.conf to restore in $CWT"; fail=$((fail+1)); }
export CARD_OVERLAP_BOUND=1
# THE REAL DRIVER'S READ IS BOUNDED GENEROUSLY HERE (TOOL-aMeteredSweep-1). These arms grade what the
# cell says about the claims, never how fast the read is, and on a loaded node `a` `--claims` took
# 18 s against the shipped 15: nine arms read `skipped` and redded. The bound's own behaviour is
# AC5's, which sets its own, and S4 pins the shipped default; neither reads this value.
export CARD_CLAIMS_BOUND=120
grep -q '^RUN_CLAIMS="on"$' "$CWT/.unattended.conf" || printf 'RUN_CLAIMS="on"\n' >> "$CWT/.unattended.conf"
# The stored card's `claims —` cell, every numeric beat age masked: the clock moves between seed and read.
# It ends at the `health —` line TOOL-aGraftedHelix-8 puts between it and `recent —`.
read_claims_cell() { awk '/^claims — /{f=1} /^(health|recent) —/{exit} f' "$(read_card_copy "$CCLONE" "$1")" | sed -E -e 's/ · beat [0-9]+s · / · beat Ns · /' -e 's/ · key [^ ]+$/ · key K/'; }
read_lines() { if [ -f "$1" ]; then awk 'END{print NR}' "$1"; else echo 0; fi; }   # 0 for an absent file

# AC1, AC2, AC6 — seven claims: a fresh live one, a held one three days old, a live one two hours
# old over a renewing beat three days old (stale), a live one three days old (stale, hidden), a landed one two hours old (terminal), an
# aborted one three days old (terminal, hidden) and one with no beat-utc (unknown). Slugs sort in
# the REVERSE of the verdict order, so a slug-ordered cell cannot pass.
seed_claim zLive live 60; seed_claim yHeld held 259200; seed_claim wStale live 7200 259200; seed_claim uStaleOld live 259200
seed_claim vLanded landed 7200; seed_claim tAborted aborted 259200; seed_claim xBare live -
for cl_r in "zLive 60" "yHeld 259200" "wStale 7200" "uStaleOld 259200" "vLanded 7200" "tAborted 259200"; do seed_sighting "${cl_r%% *}" "${cl_r#* }"; done
{ git -C "$CWT" rev-parse HEAD; git -C "$CCLONE" for-each-ref refs/heads refs/remotes; } > "$TMP/cl.refs"
CLGD=$(git -C "$CWT" rev-parse --absolute-git-dir); rm -f "$CLGD/FETCH_HEAD" "$CCLONE/.git/FETCH_HEAD"
t0=$(date +%s%N)
run_card "AGH2 AC1 --card --write over the seven-claim remote" "$CWT" 0 "claims — 7 on the remote · 5 shown · 2 hidden" --card --write --session "$NONCE-c1"
cl_ms_on=$(( ($(date +%s%N) - t0) / 1000000 ))
check_eq "AGH2 AC1 the five kept claims in verdict order; the three-day stale and aborted ones hidden, the held and unknown ones not" \
  $'claims — 7 on the remote · 5 shown · 2 hidden\n  zLive · n1 · live · beat Ns · live · key K\n  yHeld · n1 · held · beat Ns · held · key K\n  xBare · n1 · live · beat - · unknown · key K\n  wStale · n1 · live · beat Ns · stale · key K\n  vLanded · n1 · landed · beat Ns · terminal · key K' \
  "$(read_claims_cell "$NONCE-c1")"
# TOOL-dDeclaredLoop-8 AC8 — the driver's row is six TAB fields, the sixth a `k1:` key, and the card's
# row ends ` · key ` and that key's eight characters after `k1:`. RED against a card awk reading five.
# The row is read through `--claims --with-key`, the one form printing the sixth field (TOOL-dDeclaredLoop-56 S9).
cl_k=$(cd "$CWT" && bash "$CLDRV" --claims --with-key 2>/dev/null | awk -F'\t' '$1 == "zLive" { print NF " " $6 }' | tr -d '\r')
check_eq "DL8 AC8 the driver's zLive row is six fields, the sixth a k1: key, and the card's row ends with its eight characters" \
  "6 k1: · key ${cl_k:5:8}" "${cl_k:0:5} $(grep -m1 '^  zLive · ' "$(read_card_copy "$CCLONE" "$NONCE-c1")" | sed -E 's/.*( · key [^ ]+)$/\1/' | sed 's/^ //')"
check_eq "AGH2 AC2 the claims — head sits directly below memory —, so the startup split files it before recent —" \
  "claims — 7 on the remote · 5 shown · 2 hidden" "$(awk '/^memory — /{getline; print; exit}' "$(read_card_copy "$CCLONE" "$NONCE-c1")")"
(cd "$CWT" && bash "$CHECK" --card --check --session "$NONCE-c1" </dev/null > "$CARD_OUT" 2>&1)
check_eq "AGH2 AC2 --card --check grades no row of the cell UNVERIFIED" "0" "$(grep -c 'UNVERIFIED' "$CARD_OUT")"
check_eq "AGH2 AC6 HEAD, every branch and every remote-tracking ref are unchanged by the read" \
  "$(cat "$TMP/cl.refs")" "$(git -C "$CWT" rev-parse HEAD; git -C "$CCLONE" for-each-ref refs/heads refs/remotes)"
[ ! -e "$CLGD/FETCH_HEAD" ] && [ ! -e "$CCLONE/.git/FETCH_HEAD" ] && { echo "ok   AGH2 AC6 the read wrote no FETCH_HEAD"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC6 the read wrote no FETCH_HEAD"; fail=$((fail+1)); }
check_eq "AGH2 AC6 liveness: the read reached the remote, its seven claims are in the driver's private cache and nowhere else" \
  "7" "$(git -C "$CCLONE" for-each-ref refs/gov/ | grep -c .)"

# TOOL-dPlacedRequest-1 AC15 AC18 — a LEASE row beside seed_claim's legacy rows: a build lease of tLease
# whose fleet-tag is `a` and whose node is n2, and the legacy zLive whose node is n1. The driver prints
# field 2 as the lease's fleet tag and the legacy claim's node, five fields each, and `--with-key` keys
# the lease over refs/gov/leases/tLease/build, never over the runs namespace. RED against a reader
# printing the node of a lease, or a key derived over refs/gov/runs/tLease. The lease is removed after,
# so every count below is the seven legacy claims'.
seed_lease() { # slug · fleet tag
  local b c
  b=$(date -u -d "@$CLNOW" +%Y-%m-%dT%H:%M:%SZ)
  printf -v c 'gov-claim %s/build\n\nslug: %s\nnode: n2\nhost: h1\nsession: s1\nkeepalive: k1\nstatus: live\nlease-utc: %s\nbeat-utc: %s\nepoch: 1\nkind: build\nfleet-tag: %s\nrenews: no\nwitness: -\noffer: -\noffer-deadline: -\nlast-fetch: -\n' "$1" "$1" "$b" "$b" "$2"
  c=$(printf '%s' "$c" | GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@test git -C "$CLB" commit-tree "$CLET") \
    && git -C "$CLB" update-ref "refs/gov/leases/$1/build" "$c"
}
seed_lease tLease a
cl_two=$(cd "$CWT" && bash "$CLDRV" --claims 2>/dev/null | awk -F'\t' '$1 == "tLease" || $1 == "zLive" { print $1 " " NF " " $2 }' | tr -d '\r' | sort | tr '\n' ' ')
check_eq "DPR1 AC15 the lease row's field 2 is its fleet tag and the legacy row's its node, five fields each" \
  "tLease 5 a zLive 5 n1 " "$cl_two"
cl_lk=$(cd "$CWT" && bash "$CLDRV" --claims --with-key 2>/dev/null | awk -F'\t' '$1 == "tLease" { print NF " " $6 }' | tr -d '\r')
cl_sha=$(git -C "$CLB" rev-parse refs/gov/leases/tLease/build)
cl_py=$(cd "$CWT" && resolve_python 2>/dev/null)
cl_ck=$(ROOT="$CWT" MC_DIR="${CHECK%/*}" resolve_kit_file loop claims.py)
cl_want=$(cd "$CWT" && printf 'refs/gov/leases/tLease/build@%s\trunstate=?\n' "$cl_sha" | "$cl_py" "$cl_ck" key --stdin 2>/dev/null | tr -d '\r')
cl_runs=$(cd "$CWT" && printf 'refs/gov/runs/tLease@%s\trunstate=?\n' "$cl_sha" | "$cl_py" "$cl_ck" key --stdin 2>/dev/null | tr -d '\r')
check_eq "DPR1 AC18 the lease row is six fields keyed over refs/gov/leases/tLease/build, never the runs namespace" \
  "6 $cl_want differs" "$cl_lk $([ "$cl_want" != "$cl_runs" ] && echo differs)"
git -C "$CLB" update-ref -d refs/gov/leases/tLease/build
git -C "$CCLONE" for-each-ref --format='delete %(refname)' refs/gov/remote/leases/ | git -C "$CCLONE" update-ref --stdin

# TOOL-dPlacedRequest-16 AC15 — two `released` claims beside the seven, a build lease handed over at a
# run's end: sRel first seen two hours ago and rRelOld three days ago, each sighting planted in the
# clone's change feed, the driver's observer clock. The cell counts nine, ranks sRel among the
# `terminal` rows and hides rRelOld past CARD_CLAIMS_HIDE_S, and never reads `skipped:`. RED against a
# card whose verdict set omits `released`: the whole cell reads skipped. Both are removed after, so
# every count below is the seven legacy claims'.
seed_claim sRel released 7200; seed_claim rRelOld released 259200
seed_sighting sRel 7200; seed_sighting rRelOld 259200
run_card "DPR16 AC15 --card --write over nine claims, two released" "$CWT" 0 "claims — 9 on the remote · " --card --write --session "$NONCE-c16"
cl_cell=$(read_claims_cell "$NONCE-c16")
cl_nold=0; cl_nskip=0
mapfile -t cl_lines <<<"$cl_cell"
for cl_l in "${cl_lines[@]}"; do
  if [[ $cl_l == *rRelOld* ]]; then cl_nold=$((cl_nold + 1)); fi
  if [[ $cl_l == *skipped:* ]]; then cl_nskip=$((cl_nskip + 1)); fi
done
check_eq "DPR16 AC15 sRel's row reads released, a terminal-rank row beside it, rRelOld hidden, no skipped line" \
  "  sRel · n1 · released · beat Ns · released · key K|terminal|0|0" \
  "$(printf '%s\n' "$cl_cell" | grep -m1 '^  sRel · ')|$(printf '%s\n' "$cl_cell" | grep -A1 '^  sRel · ' | tail -1 | sed -E 's/.* · ([a-z]+) · key K$/\1/')|$cl_nold|$cl_nskip"
git -C "$CLB" update-ref -d refs/gov/runs/sRel; git -C "$CLB" update-ref -d refs/gov/runs/rRelOld
git -C "$CCLONE" for-each-ref --format='delete %(refname)' refs/gov/remote/runs/sRel refs/gov/remote/runs/rRelOld | git -C "$CCLONE" update-ref --stdin

# AC10 and S7 — the replay reads no remote: with the remote broken, the stored head prints
# unchanged, and a replay that finds no card writes one whose cell made no read.
git -C "$CCLONE" remote set-url origin "$TMP/nope.git"
run_card "AGH2 AC10 --card --replay with the remote broken" "$CWT" 0 - --card --replay --session "$NONCE-c1"
check_eq "AGH2 AC10 the replay prints the stored claims — head unchanged" \
  "claims — 7 on the remote · 5 shown · 2 hidden" "$(grep -m1 '^claims — ' "$CARD_OUT")"
run_card "AGH2 S7 a replay that finds no stored card writes one whose cell reads no remote" "$CWT" 0 \
  "claims — skipped: --card --replay reads no remote" --card --replay --session "$NONCE-c1n"

# AC4 — a remote URL naming nothing: the driver's own refusal, never the empty answer.
run_card "AGH2 AC4 a remote that names nothing reads skipped: and the driver's check 109" "$CWT" 0 \
  "claims — skipped: UNATTENDED check 109 FAILED" --card --write --session "$NONCE-c4"
# The refusal is cut at 160 bytes after the `claims — skipped: ` prefix, and the driver's line is longer.
cl_len=$(grep -m1 '^claims — skipped: ' "$(read_card_copy "$CCLONE" "$NONCE-c4")" 2>/dev/null | LC_ALL=C awk '{ print length($0) - length("claims — skipped: ") }')
[ -s "$(read_card_copy "$CCLONE" "$NONCE-c4")" ] && ! grep -q 'none on the remote' "$(read_card_copy "$CCLONE" "$NONCE-c4")" && [ "${cl_len:-999}" -le 160 ] \
  && { echo "ok   AGH2 AC4 the card is written, a failed read never reads none on the remote, and the refusal is cut to ${cl_len} of 160 bytes"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC4 the card is written, a failed read never reads none on the remote, and the refusal is cut to 160 bytes (${cl_len:-no line})"; fail=$((fail+1)); }
git -C "$CCLONE" remote set-url origin "$CLB"

# AC3 — no .unattended.conf: the skipped: form, exit 0, and no driver start; its wall is AC10's
# figure without the cell, beside AC1's with it.
mv "$CWT/.unattended.conf" "$TMP/cl.conf"
t0=$(date +%s%N)
run_card "AGH2 AC3 no .unattended.conf reads skipped: and the card is written" "$CWT" 0 \
  "claims — skipped: no .unattended.conf in this tree" --card --write --session "$NONCE-c3"
cl_ms_off=$(( ($(date +%s%N) - t0) / 1000000 ))
mv "$TMP/cl.conf" "$CWT/.unattended.conf"
echo "info AGH2 AC10 card write wall: ${cl_ms_on} ms with the claims read, ${cl_ms_off} ms without"

# AC5 — a driver that never answers: the bound fires, the cell says so, and the write returns
# without waiting for the sleeper. It sleeps on `--claims` alone: the `overlaps —` read calls the same
# driver first, and its own bound plus kill grace would otherwise spend this arm's wall (KICK-aMendedFleet-2).
# The verdict is RELATIVE TO THE SLEEPER (TOOL-aMeteredSweep-1): a write that waited for it takes 120 s
# or more, and one that did not takes what a card write costs, which read 24 s on a loaded node `a`
# against the 10 s this arm used to demand.
printf '#!/bin/sh\n[ "$1" = --claims ] || exit 0\nsleep 120\n' > "$CLDRV"
export CARD_CLAIMS_BOUND=2; t0=$(date +%s)
run_card "AGH2 AC5 a driver that sleeps past CARD_CLAIMS_BOUND reads skipped: naming the bound" "$CWT" 0 \
  "claims — skipped: --claims did not answer within 2s" --card --write --session "$NONCE-c5"
cl_s=$(( $(date +%s) - t0 )); export CARD_CLAIMS_BOUND=120
[ "$cl_s" -lt 100 ] && { echo "ok   AGH2 AC5 the write returned in ${cl_s}s, under 100, not after the 120 s sleeper"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC5 the write returned in ${cl_s}s, not under 100: the read waited for the sleeper"; fail=$((fail+1)); }
# The arms above prove the bound for 2 and the hide age only between two hours and three days; the
# SHIPPED values are the spec's, pinned by reading them, as AC7's CARD_CAP_BYTES pin does.
grep -qE '^CARD_CLAIMS_BOUND=\$\{CARD_CLAIMS_BOUND:-15\}$' "$CHECK" && grep -qE '^CARD_CLAIMS_HIDE_S=86400$' "$CHECK" \
  && { echo "ok   AGH2 S4 S5 the shipped CARD_CLAIMS_BOUND default is 15 and CARD_CLAIMS_HIDE_S is 86400"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 S4 S5 the shipped CARD_CLAIMS_BOUND default is 15 and CARD_CLAIMS_HIDE_S is 86400"; grep -nE '^CARD_CLAIMS_(BOUND|HIDE_S)=' "$CHECK" | sed 's/^/    /'; fail=$((fail+1)); }
git -C "$CWT" checkout -q -- "$CLDRV_REL"

# TOOL-dDeclaredLoop-56 AC5 — kit skew: a stand-in driver released before `--with-key`, which ignores
# the flag and prints one five-field row, still fills the cell, the row's key read `-`. RED against
# the card awk placing `NF == 6` alone, which reads the row as a line it cannot read.
printf '%s\n' '#!/bin/sh' '[ "$1" = --claims ] || exit 0' "printf 'zFive\\tn1\\tlive\\t60\\tlive\\n'" > "$CLDRV"
run_card "DL56 AC5 --card --write over a driver printing five fields" "$CWT" 0 \
  "claims — 1 on the remote · 1 shown · 0 hidden" --card --write --session "$NONCE-c56"
check_eq "DL56 AC5 the five-field row is placed and its key prints -" \
  "  zFive · n1 · live · beat 60s · live · key -" "$(grep -m1 '^  zFive · ' "$(read_card_copy "$CCLONE" "$NONCE-c56")" 2>/dev/null)"
git -C "$CWT" checkout -q -- "$CLDRV_REL"

# TOOL-dPlacedRequest-52 AC19 — the skip signal: a driver whose own `--claims` prints `FAILED: boom` and
# exits 125 reaches the failure branch and its first line, never a skip with an empty or stale reason;
# AGH2 AC3 below holds the true skip, no .unattended.conf, to its reason. RED against callers that
# read rc 125 alone: the cell prints `claims — skipped: ` and whatever CARD_REF_WHY last held.
printf '%s\n' '#!/bin/sh' '[ "$1" = --claims ] || exit 0' 'echo "FAILED: boom"' 'exit 125' > "$CLDRV"
run_card "DPR52 AC19 --card --write over a driver whose --claims exits 125" "$CWT" 0 - --card --write --session "$NONCE-c52"
check_eq "DPR52 AC19 the driver's own 125 prints its first line, not a skip reason" \
  "claims — skipped: FAILED: boom" "$(grep -m1 '^claims — ' "$(read_card_copy "$CCLONE" "$NONCE-c52")" 2>/dev/null)"
git -C "$CWT" checkout -q -- "$CLDRV_REL"

# AC11 — ten kept claims, nine terminal ones and a live one whose slug sorts last: exactly
# CARD_CLAIMS_ROWS rows, read from the checker, the live one first, then one more row.
remove_claims
for s in bT1 bT2 bT3 bT4 bT5 bT6 bT7 bT8 bT9; do seed_claim "$s" landed 7200; done
seed_claim zzLive live 60
run_card "AGH2 AC11 --card --write over ten kept claims" "$CWT" 0 "claims — 10 on the remote · 10 shown · 0 hidden" --card --write --session "$NONCE-c11"
cl_cap=$(sed -n 's/^CARD_CLAIMS_ROWS=\([0-9][0-9]*\)$/\1/p' "$CHECK")
cl_want=$(printf 'claims — 10 on the remote · 10 shown · 0 hidden\n  zzLive · n1 · live · beat Ns · live · key K\n'
  i=1; while [ "$i" -lt "${cl_cap:-0}" ]; do printf '  bT%s · n1 · landed · beat Ns · terminal · key K\n' "$i"; i=$((i+1)); done
  printf '  … %s more' "$((10 - ${cl_cap:-0}))")
check_eq "AGH2 AC11 exactly CARD_CLAIMS_ROWS (${cl_cap:-unreadable}) rows, the live claim first, then the more row" "$cl_want" "$(read_claims_cell "$NONCE-c11")"

# AC12 — no driver; no working `timeout -k`; and the hook's never-closing stdin.
rm -f "$CLDRV"
run_card "AGH2 AC12 a driver that resolves nowhere reads skipped:, never bash ''" "$CWT" 0 \
  "claims — skipped: no unattended driver resolves in this tree" --card --write --session "$NONCE-c12a"
mkdir -p "$TMP/tshim"
printf '#!/bin/sh\nfor a in "$@"; do [ "$a" = -k ] && exit 125; done\nexec "%s" "$@"\n' "$(command -v timeout)" > "$TMP/tshim/timeout"
chmod +x "$TMP/tshim/timeout"
printf '#!/bin/sh\ntouch "%s"\necho "claims: none"\n' "$TMP/cl.marker" > "$CLDRV"; rm -f "$TMP/cl.marker"
(cd "$CWT" && PATH="$(render_path_entry "$TMP/tshim"):$PATH" bash "$CHECK" --card --write --session "$NONCE-c12b" </dev/null > "$CARD_OUT" 2>&1); got=$?
[ "$got" = 0 ] && grep -q '^claims — skipped: .*timeout -k' "$CARD_OUT" && [ ! -e "$TMP/cl.marker" ] \
  && { echo "ok   AGH2 AC12 with no working timeout -k the cell is skipped: naming it, and the driver never ran"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC12 with no working timeout -k the cell is skipped: naming it, and the driver never ran (exit $got)"; sed 's/^/    /' "$CARD_OUT"; ls "$TMP/cl.marker" 2>/dev/null | sed 's/^/    ran: /'; fail=$((fail+1)); }
(cd "$CWT" && bash "$CLDRV" >/dev/null 2>&1)
[ -e "$TMP/cl.marker" ] && { echo "ok   AGH2 AC12 liveness: the stub driver does touch its marker when run"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC12 liveness: the stub driver never touched its marker, so the arm above observes nothing"; fail=$((fail+1)); }
printf '#!/bin/sh\ncat >/dev/null\necho "claims: none"\n' > "$CLDRV"
mkfifo "$TMP/clstdin" 2>/dev/null; exec 9<>"$TMP/clstdin"
timeout 2 cat <&9 >/dev/null 2>&1; got=$?
check_eq "AGH2 AC12 liveness: the held stdin reports no EOF (124 = still open)" "124" "$got"
(cd "$CWT" && CARD_CLAIMS_BOUND=2 bash "$CHECK" --card --write --session "$NONCE-c12c" <&9 > "$CARD_OUT" 2>&1); got=$?
check_eq "AGH2 AC12 with the hook's stdin held open the driver still reads EOF and answers" "0 claims — none on the remote" "$got $(grep -m1 '^claims — ' "$CARD_OUT")"
exec 9>&-; rm -f "$TMP/clstdin"
git -C "$CWT" checkout -q -- "$CLDRV_REL"

# AC14 — a card write adds no line to the driver's journal, with GOV_RUNLOG unset in the caller;
# the driver called directly the same way does add one, so the count can move.
CLJ="$CCLONE/.git/runlog/driver.log"; cl_j0=$(read_lines "$CLJ")
(cd "$CWT" && env -u GOV_RUNLOG bash "$CHECK" --card --write --session "$NONCE-c14" </dev/null > "$CARD_OUT" 2>&1)
check_eq "AGH2 AC14 a card write adds no line to the driver's journal" "$cl_j0" "$(read_lines "$CLJ")"
(cd "$CWT" && env -u GOV_RUNLOG bash "$CLDRV" --claims </dev/null >/dev/null 2>&1)
[ "$(read_lines "$CLJ")" -gt "$cl_j0" ] && { echo "ok   AGH2 AC14 liveness: the driver called directly does write that journal"; pass=$((pass+1)); } \
  || { echo "FAIL AGH2 AC14 liveness: the driver called directly wrote no journal line at $CLJ, so the arm above observes nothing"; fail=$((fail+1)); }

# TOOL-aGraftedHelix-32 AC14 — RUN_CLAIMS off: the driver answers `claims: off` and reads nothing, and
# the cell names the switch. A git shim on PATH logs every git call, so its zero fetches is a reading:
# the card's own git calls land in the same log. The conf is switched in the work tree and restored.
# RED against the card's awk with the `claims: off` branch cut, which reads it as an unreadable line.
cp "$CWT/.unattended.conf" "$TMP/cl.on.conf"
sed -i 's/^RUN_CLAIMS=.*/RUN_CLAIMS="off"/' "$CWT/.unattended.conf"
mkdir -p "$TMP/gshim"; : > "$TMP/gshim/git.log"
printf '#!/bin/sh\necho "$*" >> "%s"\nexec "%s" "$@"\n' "$TMP/gshim/git.log" "$(command -v git)" > "$TMP/gshim/git"; chmod +x "$TMP/gshim/git"
(cd "$CWT" && PATH="$(render_path_entry "$TMP/gshim"):$PATH" bash "$CHECK" --card --write --session "$NONCE-c32" </dev/null > "$CARD_OUT" 2>&1)
check_eq "AGH32 AC14 RUN_CLAIMS off: the cell reads skipped, naming the switch" "claims — skipped: RUN_CLAIMS is off" "$(read_claims_cell "$NONCE-c32")"
check_eq "AGH32 AC14 ...the git shim logs no fetch" "0" "$(grep -c 'fetch' "$TMP/gshim/git.log")"
check_eq "AGH32 AC14 ...and it saw the card's own git calls, so that zero is a reading" "yes" "$([ -s "$TMP/gshim/git.log" ] && echo yes || echo no)"
cp "$TMP/cl.on.conf" "$CWT/.unattended.conf"
git -C "$CCLONE" remote set-url origin "$CLURL0"
rm -f "$CWT/.unattended.conf"; unset CARD_OVERLAP_BOUND CARD_CLAIMS_BOUND

# ---- TOOL-aGraftedHelix-8: the `health —` cell, each arm observed RED on a staged break first -----
# The log is the card clone's own `<common-dir>/runlog/health.log`, the journal's `health` producer
# (TOOL-dWellOiledMachine-34 S8), seeded here in grammar v1 and removed after; nothing else in this
# suite writes one. Epochs count back from one clock read: two events an hour old, one thirty hours old
# (outside the 24-hour window), and one line the grammar refuses. The cell is read as
# the line DIRECTLY ABOVE the `retrofit —` cell (TOOL-dLinkedLibrary-10 S3 puts it next), else above the
# `## pockets` section, or above `recent —` where the card carries none
# (TOOL-dPlacedRequest-9 S4 puts the section between them), the position the startup split needs. WHAT THIS DOES NOT CHECK:
# any writer, whose own suite owns its call site, or the journal's grammar, which the read verb owns.
HLOG="$CCLONE/.git/runlog/health.log"; HLNOW=$(date -u +%s); mkdir -p "${HLOG%/*}"
hl_h1=$((HLNOW - 3600)); hl_h30=$((HLNOW - 108000))
printf 'v=1\tt=%s\tp=health\tev=once\tclass=hookspath-set\tsource=check-wiring\tsession=none\tdetail=core.hooksPath -> .githooks · mode session\nv=1\tt=%s\tp=health\tev=once\tclass=retry-passed\tsource=run-gates\tsession=none\tdetail=x after a 3s timeout\nv=1\tt=%s\tp=health\tev=once\tclass=tree-killed\tsource=reap\tsession=none\tdetail=target 1 killed 1 survivors 0 unsignalable 0\n%s\tthree\tfields\n' \
  "$hl_h1" "$hl_h1" "$hl_h30" "$hl_h1" > "$HLOG"
run_card "AGH8 AC7 --card --write over a seeded health log" "$CWT" 0 - --card --write --session "$NONCE-h7"
check_eq "AGH8 AC7 the health — line counts the window, names its kinds and the unreadable line, directly above the pockets section" \
  "health — 2 in the last 24h of 3 logged · check-wiring hookspath-set ×1 · run-gates retry-passed ×1 · 1 unreadable" \
  "$(awk '/^(retrofit — |## pockets$|pockets — skipped: |recent —)/{print prev; exit} {prev=$0}' "$(read_card_copy "$CCLONE" "$NONCE-h7")")"
rm -f "$HLOG"
run_card "AGH8 AC8 --card --write with no health log" "$CWT" 0 - --card --write --session "$NONCE-h8"
check_eq "AGH8 AC8 an absent log reads none recorded on the same line position, never a zero it did not read" \
  "health — none recorded: no runlog/health.log in the git common dir" \
  "$(awk '/^(retrofit — |## pockets$|pockets — skipped: |recent —)/{print prev; exit} {prev=$0}' "$(read_card_copy "$CCLONE" "$NONCE-h8")")"

# C12 — the manifest carries no CR byte. Round 3's M1: the §B bullet ABOUT raw CR bytes had its own
# CR eaten twice by text-mode rewrites, leaving a sentence that said a newline becomes a newline.
# BOTH directions, because a check that has only ever been seen pass is an assertion about nothing,
# and this one was first written with `grep -q "$(printf ...)"` — which MSYS strips to an empty
# pattern that matches every line, so it red on a clean manifest and looked like it worked.
mkrepo c12a; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
run "C12 a clean manifest carries no CR and passes" "$R" 0 -

mkrepo c12b; write_manifest "$R" "$(head_sha "$R")" "Makefile" "docs/GOV.md"; commit_all "$R" manifest
printf 'a lone CR (0x0D) here:%bX
' "$(printf '\r')" >> "$R/memory/guides/SESSION-KICKOFF.md"
commit_all "$R" "embed a CR"
run "C12 a CR byte in the manifest is named" "$R" 1 "the manifest carries a CR byte (0x0D), and a text-mode rewrite silently converts it --"

# ---- TOOL-dPlacedRequest-2: the build card ----------------------------------------------------------
# First its flag refusals, each exit 2 naming its cause, and the cache path read with no session, in
# the card clone's worktree. Then card-store.fixture.sh beside this checker, whose plants each build
# their own scratch repository and bare remote and remove them, so they share nothing with the card
# clone: the publish and its parented second write (AC2), the follow at a move and at a terminal one
# (AC4), the lookup on a second clone whose stale cache is not trusted — the failing case — (AC6),
# R7's refusal of a route to an ended build (AC9) and a terminal follow run twice leaving one record
# (AC13); and TOOL-dPlacedRequest-33's three, the publish under RUN_CLAIMS off writing no ref and under
# it on writing one the feed names (its AC1, AC2), no conf, no driver and a driver refusal each named
# unwritten (its S2), and a driver that never answers bounded (its AC3). KICK-dKeptSession-13's five
# `pointers-` plants run the pointers and boundary verbs over the fixture's stub loop kit, the failing case
# a crossing that leaves the ref's `item —` unchanged (its AC1 to AC3, AC6, AC7, AC11). KICK-dKeptSession-26's
# five `budget-` plants run the `budget —` line over the fixture's stub `budget.py`, the failing case a
# stored card whose `## pointers` lacks `budget —` passing `--card --check` (its AC1 to AC4).
# A plant counts only when it exits 0 and printed a held line. The fixture is gov's and ships
# to no adopter (the deployer registry exempts it), so a copy of this suite with no fixture beside
# its checker says so and runs no fixture arm.
run_card "TOOL-dPlacedRequest-2 --card --publish with no --build is refused" "$CWT" 2 "--card --publish needs --build <slug>" --card --publish --session "$NONCE-b1"
run_card "TOOL-dPlacedRequest-2 --card --follow with no --to is refused" "$CWT" 2 "--card --follow needs --to <state>" --card --follow --build tFix
run_card "TOOL-dPlacedRequest-2 a --build that is no slug is never joined into a ref" "$CWT" 2 "is not a build slug" --card --lookup --build 'a/b' --session "$NONCE-b1"
run_card "TOOL-dPlacedRequest-2 --build on a session verb is refused" "$CWT" 2 "--build is the build card's flag" --card --write --build tFix --session "$NONCE-b1"
run_card "TOOL-dPlacedRequest-2 --to off the follow is refused" "$CWT" 2 "--to and --terminal are --card --follow's flags" --card --write --to designing --session "$NONCE-b1"
run_card "TOOL-dPlacedRequest-2 a publish with no session card is refused" "$CWT" 2 "so there is no card to publish" --card --publish --build tFix --session "$NONCE-b1"
run_card "TOOL-dPlacedRequest-2 --card --path --build prints the build card's cache path" "$CWT" 0 "/orientation/tFix.md" --card --path --build tFix
cs_fx="${CHECK%/*}/card-store.fixture.sh"
if [ -f "$cs_fx" ]; then
  bash "$cs_fx" --plant nosuch > "$TMP/cs.out" 2>&1; cs_rc=$?
  [ "$cs_rc" = 2 ] && grep -q "^card-store: no case 'nosuch'" "$TMP/cs.out" \
    && { echo "ok   TOOL-dPlacedRequest-2 card-store.fixture.sh refuses a case it does not hold (exit 2)"; pass=$((pass+1)); } \
    || { echo "FAIL TOOL-dPlacedRequest-2 card-store.fixture.sh refuses a case it does not hold (exit $cs_rc)"; sed 's/^/    /' "$TMP/cs.out"; fail=$((fail+1)); }
fi
[ -f "$cs_fx" ] || echo "skip TOOL-dPlacedRequest-2 the card-store plants: no card-store.fixture.sh beside $CHECK, gov's fixture, which ships to no adopter"
# EVERY PLANT THE FIXTURE HOLDS (TOOL-dPlacedRequest-99 S1), read from its own `--list` rather than a
# hand list, which gated 8 of its 30 and left the rest to run nowhere; a `--list` exiting non-zero is a
# named failure, never an empty list, and a liveness row holds the plants run to the count `--list`
# printed, `grep -c .` over the capture, which counts an empty capture as 0 where `wc -l` reads 1.
if [ -f "$cs_fx" ]; then
  cs_ran=0
  cs_list=$(bash "$cs_fx" --list 2>&1) \
    || { echo "FAIL TOOL-dPlacedRequest-99 S1 card-store.fixture.sh --list exited non-zero: $cs_list"; fail=$((fail+1)); cs_list=""; }
  cs_list=${cs_list//$'\r'/}
  for cs_plant in $cs_list; do
    TMPDIR="$TMP" timeout 300 bash "$cs_fx" --plant "$cs_plant" > "$TMP/cs.out" 2>&1; cs_rc=$?; cs_ran=$((cs_ran+1))
    if [ "$cs_rc" = 0 ] && grep -q ' · held$' "$TMP/cs.out" && ! grep -q ' · MISSED$' "$TMP/cs.out"; then
      echo "ok   TOOL-dPlacedRequest-2 the card-store plant $cs_plant holds"; pass=$((pass+1))
    else
      echo "FAIL TOOL-dPlacedRequest-2 the card-store plant $cs_plant (exit $cs_rc)"; sed 's/^/    /' "$TMP/cs.out"; fail=$((fail+1))
    fi
  done
  cs_n=0
  mapfile -t cs_lines <<<"$cs_list"
  for cs_l in "${cs_lines[@]}"; do if [ -n "$cs_l" ]; then cs_n=$((cs_n + 1)); fi; done
  check_eq "TOOL-dPlacedRequest-99 S1 the suite ran every plant --list names" "$cs_n" "$cs_ran"
fi

# AC11 — this repository's REAL common dir holds no card the suite wrote.
real_common=$(cd "$(git -C "$GOVROOT" rev-parse --git-common-dir)" && pwd)
leaked=$(ls "$real_common/orientation" 2>/dev/null | grep -c "^$NONCE-" || true)
check_eq "AC11 the suite left no card in this repository's shared common dir ($real_common/orientation)" "0" "$leaked"

# TOOL-cSettledDocket-5 — the agreed shape, so one leg can read every suite's count. This file
# ALREADY counted; the spec that proposed adding a counter here had grepped for another suite's
# spelling and reported a missing capability after measuring a missing convention.
# 165 = every arm that runs on EVERY node. The card section holds one arm more on node a alone (the
# exact tag against the real AGENTS.md, which the spec words as "on this node"); it announces its
# skip elsewhere, and a floor that counted it would red the suite on b, c and d for an arm that is
# not theirs to reach. KICK-aReplayedCard-1 (109), then the 56 append and check arms of
# KICK-aReplayedCard-2, then the 9 arms of the closing review's round-1 fold (F1, F7, F8, F9), then
# the 2 arms of TOOL-cMendedVintage-9 (the held-open stdin and its liveness probe). RAISED in the
# same commit as those arms: this floor and check-testsuite-counts.sh are both shrink-only, so an
# unraised floor is the one thing that lets a later edit delete the arms and red nothing.
# +2: C12's pair, the CR-byte check's green and red cases (round 3 M1's left-shift).
# +2: L3's pair, the junction-copy setup and its graded-ids arm (aRepatriatedFork round 1 L3).
# +8: the `overlaps —` cell's arms (KICK-aMendedFleet-2), counted off the block; no suite ran in the pass.
# +19: the `cli —` cell's nine card writes and ten cell checks (KICK-aMendedFleet-4), counted the same way.
# +9: the `drift —` cell's five run_card and four check_eq calls (KICK-aMendedFleet-1), landed unpriced
# and counted off the block by TOOL-aMendedFleet-112; no suite ran in that pass.
# +25: TOOL-aGraftedHelix-2's `claims —` block, every arm of which runs on every node.
# +4: TOOL-aGraftedHelix-8's `health —` block, two writes and the two cells they wrote.
# +3: TOOL-aGraftedHelix-32's RUN_CLAIMS-off arm, the cell, the fetch count and the shim's liveness.
# 248 = the base 180 + aMendedFleet's 36 + aGraftedHelix's 32, summed at their reconcile.
# +31: KICK-aRoutedQuill-1's block — the skeleton verb, the route rules, the `## task` refusal —
# counted off a scratch slice of the block; no suite ran in the pass.
# +1: TOOL-aSparedSpawn-11's AI_AGENT-leak arm, one check_eq, counted off the block; no suite ran in the pass.
# +4: KICK-aTrimmedHook-1's staged early exit and C6 one-listing arms, counted off the block; no
# suite ran in the pass, the block was observed through a slice.
# +1: TOOL-aTrimmedHook-7's non-ASCII breadth arm, observed through a slice; no suite ran in the pass.
# +23: KICK-aOrientedCast-1 — C10's three format-1.4 arms and the KC block's twenty (the eight-line
# skeleton, the field grammar's accepts and refusals, the verdict order), counted off the diff; no
# suite ran in the pass.
# +2: TOOL-aOrientedCast-15 S5 — the KC L1 pair, an OUT label spaced before its colon, filled and
# placeholder, counted off the diff; no suite ran in the pass.
# 310 = the base 279 + aSparedSpawn's 1 + local main's 30, summed at TOOL-aSparedSpawn-34's reconcile.
# +4: PLAY-dOrderedCharter-11 S5's injected cell, two run_card and two check_eq calls, counted off the
# block; no suite ran in the pass, the card write was probed alone over a scratch fixture.
# +16: PLAY-dOrderedCharter-4's `map —` block, six run_card, nine checks and one cmp, counted off the
# block; no suite ran in the pass, the replay was probed alone over a scratch fixture.
# +7: PLAY-dOrderedCharter-14's `memory —` cell, five run_card and two check_eq calls, counted off the
# block; no suite ran in the pass, the card write was probed alone over a scratch fixture.
# +11: TOOL-dDeclaredLoop-8's claim keys, the AC6 keys cell (three), the AC7 re-keyed replay (seven) and
# the AC8 six-field row (one), counted off the diff; no suite ran in the pass, each probed over a scratch clone.
# +2: TOOL-dDeclaredLoop-56 AC5's five-field stand-in driver, one run_card and one check_eq, counted off
# the block; no suite ran in the pass, the card's awk was probed alone over the stand-in's row.
# +2: TOOL-dPlacedRequest-16 AC15's two `released` seeds, one run_card and one check_eq, counted off the
# block; no suite ran in the pass, the card's awk was probed alone over nine rows.
# +6: TOOL-dPlacedRequest-9 AC5's `## pockets` block, three run_card and three check_eq calls, counted off
# the block; no suite ran in the pass, each card write was probed alone over a scratch fixture.
# +12: TOOL-dPlacedRequest-2's build card block, its seven run_card calls (six flag refusals and the
# cache path) and one check per card-store plant (five as counted, though its hand list ran eight, so
# three rows ran uncounted, left as slack by TOOL-dPlacedRequest-99), counted off the block; the fixture's
# unknown-case refusal is left uncounted. No suite ran in the pass: each command was run alone, each
# plant over its own scratch remote.
# +6: TOOL-dPlacedRequest-49 AC23's GOV_NODE block, three run_card and three check_eq calls, counted off
# the block; no suite ran in the pass, the three node resolvers were probed alone over the real
# registry and the cell's three GOV_NODE outcomes over scratch registries.
# +2: RAISED by TOOL-dPlacedRequest-52 AC19's skip-signal arm, one run_card and one check_eq, counted
# off the block; no suite ran in the pass, the four callers were probed alone over a stub driver.
# +1: RAISED by TOOL-dPlacedRequest-56's scratch-directory case (AC7), one check_eq on its green branch
# (its stage-failed branch counts a failure, never a pass), counted off the block; no suite ran in
# the pass, the case was probed alone over a scratch slice with its stage taken and with it left.
# +29: RAISED by TOOL-dPlacedRequest-99 — S1's loop over every plant `--list` prints, 34 where the hand
# list ran 8, so 26 more ok rows, and its liveness check_eq; S2's upper-cased USERNAME arm, one
# run_card and one check_eq. Counted off the block; no suite ran in the pass, each plant was run
# alone by direct CLI.
# +4: RAISED by KICK-dKeptSession-12 S6 — the four plants it adds to `--list` (fixture-stale,
# fixture-run, worktree-named, replay-order), one ok row each from the loop above; no suite ran in
# the pass, each plant was run alone by direct CLI.
# +5: RAISED by KICK-dKeptSession-13 S9 — the five plants it adds to `--list` (pointers-render,
# pointers-boundary, pointers-at-transitions, pointers-cap, pointers-replay), one ok row each from the
# loop above; no suite ran in the pass, each plant was run alone by direct CLI.
# +2: RAISED by the red-fix arming KICK-dKeptSession-13's POINTERS refusal (the K13 run_card and its count).
# +1: RAISED by KICK-dKeptSession-37 — the plant it adds to `--list` (fixture-run-cli), one ok row from
# the loop above; no suite ran in the pass, the plant was run alone by direct CLI.
# +2: RAISED by KICK-dKeptSession-38 — the two plants it adds to `--list` (fixture-cli-path-differs,
# fixture-cli-unknown), one ok row each from the loop above; no suite ran in the pass, each plant was
# run alone by direct CLI.
# +5: RAISED by KICK-dKeptSession-26 S4 — the five plants it adds to `--list` (budget-open, budget-spent,
# budget-unfrozen, budget-omitted, budget-no-kit), one ok row each from the loop above; no suite ran in
# the pass, each plant was run alone by direct CLI.
# +6: RAISED by KICK-dKeptSession-15 S6 — the six plants it adds to `--list` (position-act,
# position-awaiting, position-disagrees, position-skips, lead-compact, lead-resume), one ok row each from
# the loop above; no suite ran in the pass, each plant was run alone by direct CLI.
# +5: RAISED by KICK-dKeptSession-14 S7 — the five plants it adds to `--list` (fill-fresh-past,
# fill-under, fill-compact, fill-replay, fill-slow), one ok row each from the loop above; no suite ran in
# the pass, each plant was run alone by direct CLI.
# +3: RAISED by KICK-dKeptSession-5 S13 — the three plants it adds to `--list` (mail-open, mail-none,
# mail-off), one ok row each from the loop above; K13's plant gains its `mail — m` line, its one row as
# before. No suite ran in the pass, each plant was run alone by direct CLI.
# +1: RAISED by KICK-dKeptSession-10 — the plant it adds to `--list` (mail-boundary), one ok row from the
# loop above; no suite ran in the pass, the plant was run alone by direct CLI.
# +1: RAISED by KICK-dKeptSession-21 — the plant it adds to `--list` (mail-notice-boundary), one ok row
# from the loop above; no suite ran in the pass, the plant was run alone by direct CLI.
# +1: RAISED by KICK-dKeptSession-56 — the plant it adds to `--list` (fixture-cli-short), one ok row from
# the loop above, beside KICK-dKeptSession-38's two; no suite ran in the pass, the plant was run alone by
# direct CLI.
# +5: RAISED by KICK-aKeptRoute-1 S8 — the five plants it adds to `--list`, each named `tail-`: replay,
# lookup, pointers, race and lock, one ok row each from the loop above whatever count of held lines a
# plant prints; no suite ran in the pass, each plant was run alone by direct CLI.
# +1: RAISED by KICK-aKeptRoute-3 S3 — the plant it adds to `--list` (incident), one ok row from the loop
# above for its three held lines; no suite ran in the pass, the plant was run alone by direct CLI.
# +4: RAISED by TOOL-dWellOiledMachine-35 AC6 — the K35 block's three check_eq calls and one run_card, counted
# off the block; no suite ran in the pass, the block was probed alone over a scratch clone.
# +15: RAISED by KICK-dReboundCard-1..4 — unit 1's tree-cell row, unit 2's rebind block of ten rows, unit
# 3's three RB3 rows and the `pointers-bound` plant's loop row, which landed with the floor unraised;
# DERIVED by counting the ok-row emitters in `git diff 8eb20618..e2b506d8` of this file and the plant
# that range added to `--list`.
# +27: RAISED by KICK-dReboundCard-5 — the KQ block's five R5 arms (ten rows; the RB3 AC1 row moved to the
# quoted remedy adds none), the M3 GIT_DIR arm (two) and the M6 drift arm (three) after the card-file
# block, the four rebind refusals (nine), the `rebind-door` plant's loop row (one) and the L1 verb-parity
# pair (two); DERIVED as the spec's arms-table total. No suite ran in the pass: each arm was run alone
# over a scratch fixture.
# +12: RAISED by TOOL-dLinkedLibrary-10's `retrofit —` block, eight run_card and four check_eq calls,
# counted off the block; no suite ran in the pass, each stub state was probed alone over a scratch fixture.
# +5: RAISED by TOOL-dFurnishedOrders-1 — the recall block's five check_eq calls, counted off the block, which
# a tree with no codebase-map kit skips; no suite ran in the pass.
# +15: RAISED by TOOL-dFurnishedOrders-13 — the map-cell block's four run_card calls, seven check_eq calls and
# four check_map_refusal calls, counted off the block; no suite ran in the pass. +1: the no-READY refusal's check_eq.
# +4: RAISED by TOOL-dFurnishedOrders-30 — the failing renderer's run_card, two check_eq calls and one
# check_map_refusal call, counted off the block; no suite ran in the pass.
# +6: RAISED by TOOL-dFurnishedOrders-37 — two run_card, four check_eq and one check_map_refusal call, less the
# refusal of a cell over a failing renderer, which is retired; no suite ran in the pass.
# +11: RAISED by TOOL-dSteadyHold-11 — the SH11 rows, three run_card and eight check_eq calls, counted off the
# file; no suite ran in the pass, the same calls were probed over a scratch clone.
# 539 and 519 joined over 508 at dFurnishedOrders' merge of main: disjoint rows, so both increments count.
# +24: RAISED by KICK-aFullMint-2, the version-only block's `run` calls, its two loops counted per case; the
# block was run alone from a scratch script, no suite ran in the pass.
# +8: RAISED by KICK-aFullMint-2's fix pass, the arms its closing review asked for, four of them merges.
# +1: RAISED by its second fix pass, the merge that git leaves out of the path walk.
# +11: RAISED by its third fix pass, the arms on which commit a stamp vouches for, six of them merges and one a
# commit on such a merge; the failed `rev-list` became a failed `log`, which adds none.
FLOOR_ASSERTIONS=594
[ $((pass + ${RECALL_SKIPPED:-0})) -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $pass assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent; look for a block stranded past an exit or a return"; fail=$((fail+1)); }
# GUARDED on the failure count. Printing PASS unconditionally meant a suite with failing arms still
# reported success on its last line — the exact shape the floor above exists to catch, introduced
# by the conversion that added the floor. `pass` counts SUCCESSES, so it is `fail` that decides.
[ "$fail" = 0 ] && echo "PASS ($pass assertions)"
[ "$fail" = 0 ] || echo "---- $fail failed ----"
[ "$fail" = 0 ]
