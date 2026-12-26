#!/usr/bin/env bash
# cross-component.test.sh — the DRIVER and then the LEG, over ONE tree.
#
# TOOL-aPromptedMandate-6, closing TOOL-aStandingWrit-8: this kit had driver arms, leg arms and
# Skill-parity arms, and ZERO arms that ran the driver and THEN the leg against the same repository.
# Both halves could agree with themselves and disagree with each other, and nothing looked. Every
# arm below was first performed BY HAND during this build; the reproduction record under
# memory/builds/aPromptedMandate/build/ carries the observed output each one asserts.
#
# WHY A SEPARATE LEG rather than arms in the driver suite: that suite pins a single unit-branch
# commit and never pushes. The arms here deliberately MOVE the advertised branch tip, and
# retrofitting that into a shared fixture would perturb every existing arm in a 1600-line file.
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
check_suite_grant "${0##*/}" "the unattended cross-component leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "cross-component.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
st=0; n=0
hit()  { n=$((n+1)); grep -qF -- "$2" <<<"$1" || { echo "FAIL missing: $2"; st=1; }; }
miss() { n=$((n+1)); if grep -qF -- "$2" <<<"$1"; then echo "FAIL unexpected: $2"; st=1; fi; }
same() { n=$((n+1)); [ "$2" = "$3" ] || { echo "FAIL $1: expected [$3], got [$2]"; st=1; }; }
# THE LEG'S ANNOUNCEMENTS ARE NOT OUTPUT A SILENT LEG WITHHOLDS. Check 45 and its neighbour print the effective
# LANDER_MODE and SELFTESTS_OWED_PATHS on the DEFAULT channel on every run, by
# design - the checker header's THREE, TOOL-dDerivedDocket-3 S1 and TOOL-dDerivedDocket-5 S1/S2 - so
# every whole-output control below that expects nothing compares through this filter, which removes
# exactly those shapes and nothing else: a FAILED line, or any other line, still reaches the arm. It
# was copied from the filter of the same name in the leg's own suite beside this file, and the two
# suites share no sourced helper, so a new announcement shape in the leg is owed to both.
# Check 23's BUILDS line is one too, printed on every run that grades a pass and never failing the
# leg; arm 3b redded on it from its landing until TOOL-aGraftedHelix-34 S4 added it here and asserted
# it in that arm instead. Check 2's bounds line, which names the source the review bounds came from on
# every run, is one more (TOOL-dRedeemedHarness-2 S10).
remove_announcements() { # leg output -> the same output without the check-2/23/45/46 announcement lines
  printf '%s\n' "$1" | grep -v -E '^unattended: (LANDER_MODE [^ ]+ \((declared|defaulted)\) — |SELFTESTS_OWED_PATHS is blank — |SELFTESTS_OWED_PATHS entry [^ ]+ — resolves to tracked paths$|check 23 builds — |check 2 grades each subject.s review rounds against )'
}

# ---- THE KIT RUNNER'S PARSER, before the fixture because it needs none: --checks takes no mode,
# ---- and a mode given beside it is REFUSED by name rather than dropped silently — it used to set
# ---- MODE, skip both the no-mode refusal and the self-test block, and print a GREEN summary with
# ---- no mode token (aBatchedArm closing review D10). The runner resolves its root from its own
# ---- path, so the cwd here does not matter.
_o=$(bash "$HERE/run-unattended-gates.sh" --checks --pooled 2>&1); _rc=$?
same "--checks --pooled is refused" "$_rc" "2"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
hit "$_o" "--checks takes no mode; --pooled was given"

# LOUD SKIP, never a silent one: a host that cannot host the fixture must not score a missing
# capability as a pass. The adopter suite's junction arm is spelled the same way for the same reason.
WORK=$(mktemp -d 2>/dev/null) || { echo "SKIP cross-component: no mktemp -d on this host"; exit 0; }
trap 'rm -rf "$WORK"' EXIT
cd "$WORK" || { echo "SKIP cross-component: cannot enter the scratch tree"; exit 0; }

git init -q --bare origin.git 2>/dev/null || { echo "SKIP cross-component: git init --bare unavailable"; exit 0; }
# The bare repo must ADVERTISE a HEAD symref. `git init --bare` leaves HEAD pointing at whatever
# init.defaultBranch says, which then dangles — and `ls-remote --symref --exit-code HEAD` exits 2
# against that, which is the anchor observation's own refusal. Without this line every arm below
# would die on a defect in the FIXTURE while reading as a defect in the kit.
git --git-dir=origin.git symbolic-ref HEAD refs/heads/main
git init -q repo && cd repo
git config user.email t@t; git config user.name t; git config commit.gpgsign false
git checkout -q -b main

mkdir -p memory/guides ${PFX}unattended .claude/skills/unattended
# The REAL files, not stubs. Measured during this build: an incomplete fixture makes the leg fail on
# checks that have nothing to do with the subject, and a naive arm reading "the leg failed" scores
# that as a correct refusal. This is `fixture-passes-by-finding-nothing` inverted — the fixture fails
# by finding the WRONG thing — which is why the completeness precondition below runs before any arm.
# THE LEG'S INPUT SET, and the merge grew it from two directions at once. Check 28 compares the
# `declared_list` parser inlined in the driver AND in the playbook leg, then runs it over the
# shipped template's own declaration line - so a scratch tree missing either takes the
# "missing from one of the pair" branch and every arm below grades that refusal. Separately,
# check 22 joins the protocol key table against the EXAMPLE CONF and refuses when it is absent.
# Both sides of this merge added files here for different checks; the union is the only answer
# that leaves both checks reading what they were written to read.
cp "$HERE/unattended.sh" "$HERE/check-unattended.sh" "$HERE/lib-unattended.sh" "$HERE/PROTOCOL.template.md" \
   "$HERE/SKILL.template.md" "$HERE/check-playbook.sh" "$HERE/PLAYBOOK-TEMPLATE.template.md" \
   "$HERE/.unattended.conf.example" "$HERE/VERBS.template.md" ${PFX}unattended/
cp "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/memory/guides/BUILD-METHOD.md" memory/guides/
cp "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/memory/guides/UNATTENDED-PROTOCOL.md" memory/guides/
cp "$HERE/VERBS.template.md" memory/guides/UNATTENDED-VERBS.md
cp "$HERE/ASKS.template.md" "${PFX}unattended/"
cp "$HERE/ASKS.template.md" memory/guides/UNATTENDED-ASKS.md
# THE LOOP, MEMORY-TREE AND POLICY KITS, WHOLE, beside the unattended kit where its resolver probes
# (TOOL-dRedeemedHarness-1). Whole and not the short list the other suites take: a second dispatch draws on the
# loop kit's rework budget, whose `budget.py` reaches across the loop and memory-tree kits.
. "$HERE/fixture-kits.sh"
seed_fixture_kits "${PFX}unattended" --whole loop memory-tree policy || exit 1
sed -e 's|{{MEMORY_ROOT}}|memory|g' -e 's|{{KIT_DIR}}|'"${PFX}unattended"'|g' \
    -e 's|{{KEEPALIVE_CREATE}}|CronCreate|g' -e 's|{{KEEPALIVE_DELETE}}|CronDelete|g' \
    -e 's|{{KEEPALIVE_INTERVAL}}|every 10 minutes|g' -e 's|{{LANDER}}|bash '"${PFX}push-main.sh"'|g' \
    -e 's|{{ANCHOR_SCOPE}}|published|g' -e 's|{{TOOL_ROOT}}|'"${PFX}"'|g' -e 's|{{MEMORY_TREE_DIR}}|'"${PFX}memory-tree"'|g' -e 's|{{AUTH_PARAM}}|--prompt|g'     "$HERE/SKILL.template.md" > .claude/skills/unattended/SKILL.md
# TOOL-aNamedGesture-1 - this chain is a SECOND hand-kept renderer, and nothing downstream reads the
# file it writes closely enough to notice a placeholder nobody added an entry for. So the fixture
# asserts its own render, which is what turns an omission here into a failure instead of a silent
# divergence from adopt-unattended.sh.
if grep -qE '\{\{[A-Z_]+\}\}' .claude/skills/unattended/SKILL.md; then
  echo "FAIL the fixture render carries a surviving placeholder - this sed chain is missing an entry:"
  grep -oE '\{\{[A-Z_]+\}\}' .claude/skills/unattended/SKILL.md | sort -u | sed 's/^/    /'
  exit 1
fi
# SPEC_TOKENS_CLI BLANK, for KICKOFF_ENGINE's reason: the real conf declares the memory kit's
# spec-token checker and this tree does not host it, so every `--dispatch` below would refuse on
# the declared-but-absent file before reaching the driver/leg seam these arms exist to cross. The
# announced skip is what the driver prints for a blank key; the checker itself is armed in the
# driver suite's F3 block, over a fixture that copies it in. (aDeferredBar closing fold, F3.)
# LANDER_MODE PRIMARY and GATE_PROFILE_CMD BLANK, for that same reason. The real conf declares
# `in-place` (TOOL-dDerivedDocket-3 S1), whose `--preflight` probes the declared lander with `--carry`
# and `--prepared` (S2); this tree hosts no lander, so bash's 127 refused every preflight below as
# check 61 and seven arms graded that refusal instead of the seam. The profile command
# (TOOL-dDerivedDocket-27 S2) names a runner this tree does not host either, and blank is the state
# the driver reads as "no profile", exactly as it reads a profile that exits non-zero. `primary` is
# DECLARED, not blanked: a blank mode announces its default on stderr, which drive() merges into
# every output an arm reads. The in-place probes are the driver suite's, over a stub lander.
# The two brief cutoffs are BLANKED: this suite's prompt-mode READMEs carry no prompt record, and the
# brief rules have their own arms in the driver suite (held job, 2026-10-10: check 115, then 117).
# RUN_CLAIMS OFF, for LANDER_MODE's reason: the real conf turns it on, this tree wires no record door, and check 109
# then refuses every preflight below. The claim arms are the driver suite's.
sed -e 's/^ANCHOR_SCOPE=.*/ANCHOR_SCOPE="published"/' -e 's|^GATE_CMD=.*|GATE_CMD="true"|' \
    -e 's|^WIRING_CHECK=.*|WIRING_CHECK="true"|' -e 's|^KICKOFF_ENGINE=.*|KICKOFF_ENGINE=""|' \
    -e 's|^SPEC_TOKENS_CLI=.*|SPEC_TOKENS_CLI=""|' \
    -e 's/^LANDER_MODE=.*/LANDER_MODE="primary"/' -e 's|^GATE_PROFILE_CMD=.*|GATE_PROFILE_CMD=""|' \
    -e 's|^RUN_CLAIMS=.*|RUN_CLAIMS="off"|' \
    -e 's|^UNDECLARED_WRITE_BUDGET=.*|UNDECLARED_WRITE_BUDGET="0"|' \
    -e 's|^PROMPT_BRIEF_CUTOFF=.*|PROMPT_BRIEF_CUTOFF=""|' -e 's|^PROMPT_BRIEF_SKELETON_CUTOFF=.*|PROMPT_BRIEF_SKELETON_CUTOFF=""|' \
    "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/.unattended.conf" > .unattended.conf
git add -A >/dev/null && git commit -q -m base --no-verify
git remote add origin ../origin.git && git push -q origin main

drive() { bash $KIT_REL/unattended.sh "$@" 2>&1; }
leg()   { bash $KIT_REL/check-unattended.sh 2>&1; }
mk() { # slug · optional extra front-matter line
  mkdir -p "memory/builds/$1"
  { echo '---'; echo "slug: $1"; [ -n "${2:-}" ] && echo "$2"; echo 'streams: tooling'; echo '---'
    echo; echo "# $1"; echo; echo '<!-- roster:units -->'; echo '| # | Unit |'; echo '|---|---|'
    echo '| 1 | the unit |'; echo '<!-- /roster:units -->'
    echo; echo '<!-- gen:build-index -->'
    # TOOL-aBoundedVerdict-11 S5 - the NESTED units pair. Check 21 requires it on every tracked build
    # README, so a fixture that omits it reds the leg on the fixture rather than on the kit.
    # TOOL-dHonouredPark-4 fallout: the region is POPULATED and a matching spec is written. An empty
    # region plus no spec makes `--plan` refuse, so check 30 of the leg walked ZERO builds whose
    # `--plan` returned a verdict and redded on its own liveness assertion — five arms here failed for
    # a fixture that had never satisfied a check added after it. The status is deliberately NON
    # terminal: check 30 flags a build whose every tracked spec is terminal, so `CLOSED` here would
    # trade one red for another.
    echo '<!-- gen:build-units -->'
    echo '| Unit | Status | Rev | Last change |'; echo '|---|---|---|---|'
    echo "| [ARCH-$1-1 — the unit](spec/one.md) | SPECCED | rev-1 | 2026-08-01 |"
    echo '<!-- /gen:build-units -->'
    echo '<!-- /gen:build-index -->'; } > "memory/builds/$1/README.md"
  mkdir -p "memory/builds/$1/spec"
  printf '# ARCH-%s-1 the unit

**Status:** SPECCED · rev-1 · 2026-08-01 · node a · Tier-1 · base 00000000 · streams tooling

## 2. Scope

- the unit writes `work/build`.

## 5. Acceptance criteria

- AC1: `work/build` exists on the run branch.

## 7. Gates

- the leg is silent over the tree the pass produced.

## 8. Open questions

none
' "$1" > "memory/builds/$1/spec/one.md"
}

# ---- PRECONDITION: the fixture is COMPLETE before anything perturbs it. An arm that runs against a
# ---- half-built tree tests the fixture, not the kit, and reports it as a kit verdict.
git checkout -q -b unit
out=$(leg)
same "fixture precondition: the leg is silent over the untouched fixture" "$(remove_announcements "$out")" ""

# ---- ARM 1: a build folder the RUN authored, branch NOT pushed. Nothing published authorizes it.
# DECLARES A MODE (TOOL-dNarrowedAnchor-1). This whole suite runs under ANCHOR_SCOPE="published"
# (set at the top), so every run in it reaches the SECOND anchor — and a bare `mk` writes no
# `authorized-by:` key, which reads as `slug` and is refused there. The fixture, not the arm, was
# what went stale when the anchor became per-mode.
mk tRun "authorized-by: prompt"
git add -A >/dev/null && git commit -q -m "run-authored build folder" --no-verify
before=$([ -f memory/builds/tRun/RUN.md ] && git hash-object memory/builds/tRun/RUN.md || echo none)
out=$(drive --preflight tRun --keepalive-id k1)
hit "$out" "the remote advertises no tip for the branch this run is on, so nothing published authorizes it"
same "arm 1 wrote no run-state file" "$([ -f memory/builds/tRun/RUN.md ] && git hash-object memory/builds/tRun/RUN.md || echo none)" "$before"

# ---- ARM 2: the SAME tree with the branch pushed. Two commands is the whole difference, and that
# ---- is protocol section 1 cost 1 stated as an executable fact rather than as prose.
git push -q origin unit
out=$(drive --preflight tRun --keepalive-id k1)
hit "$out" "preflight OK"
hit "$(cat memory/builds/tRun/RUN.md)" "anchor-kind: run-branch"

# ---- ARM 3: the LEG over arm 2's tree. Exit 0 AND no output — a leg that fails silently and a leg
# ---- that passes share an exit code, so the code alone cannot tell them apart. This build's first
# ---- leg run returned 0 for one arm while other checks were failing.
git add -A >/dev/null && git commit -q -m runstate --no-verify && git push -qf origin unit
out=$(leg); rc=$?
same "arm 3: the leg accepts a run-branch anchor, exit code" "$rc" "0"
same "arm 3: the leg accepts a run-branch anchor, output" "$(remove_announcements "$out")" ""

# ---- ARM 3b: THE DRIVER MUST NOT REFUSE WHAT ITS OWN LEG CALLS LEGAL. This is the class that produced
# ---- a terminal stall: `check-unattended.sh` states in capitals that it is keyed on (group, unit)
# ---- BECAUSE one unit legitimately owns several rows at several anchors, while the driver had been
# ---- re-keyed on the unit alone and refused the second row as a narrowing. An unattended run has no
# ---- owner turn, so that refusal ends the unit.
# ----
# ---- It lives HERE and not in either suite because the defect is exactly the disagreement between
# ---- the two, and a fixture that hand-writes its rows with `drow` cannot see it: drive the DRIVER,
# ---- then run the LEG over what the driver actually produced, and assert both are quiet.
out=$(drive --dispatch tRun --pass ARCH-tRun-1 --writes work/spec)
hit "$out" "dispatch declared"
git add -A >/dev/null && git commit -q -m "ARCH-tRun-1 declare dispatch" --no-verify
# The first pass produced NO change, which M6 sanctions and the leg has its own arm for, so nothing
# ever commits for it and its row stays open. The next pass kind of the SAME unit must still declare.
out=$(drive --dispatch tRun --pass ARCH-tRun-1 --writes work/build)
hit "$out" "dispatch declared"
miss "$out" "narrowing is not"
n=$((n+1))
[ "$(grep -c ' dispatch · item .* ARCH-tRun-1 · reason ' memory/builds/tRun/RUN.md)" = 2 ] \
  || { echo "FAIL the driver did not park a second row, so the leg has one declaration for two passes"; st=1; }
git add -A >/dev/null && git commit -q -m "ARCH-tRun-1 declare second dispatch" --no-verify
# ...AND THE SECOND PASS ACTUALLY COMMITS. Round 4 found this arm never let either pass commit, so
# the leg's window never opened and the driver/leg seam the arm is named for was never entered — a
# fixture passing by containing no instance of what it names. The commit is inside the declared lane,
# so the leg must still be silent; that silence is now evidence rather than an artefact of an empty
# window.
mkdir -p work && printf 'b\n' > work/build
git add -A >/dev/null && git commit -q -m "ARCH-tRun-1 builds its unit" --no-verify
git push -qf origin unit
out=$(leg); rc=$?
same "arm 3b: the leg is silent over what the driver produced, exit code" "$rc" "0"
same "arm 3b: the leg is silent over what the driver produced, output" "$(remove_announcements "$out")" ""
# ...and the builds line it no longer counts as noise SAYS the silence: the pass was graded, and its
# write was inside the lane. A graded population of zero would make "0 undeclared" a probe that read
# nothing, so that is refused beside it.
hit  "$out" "unattended: check 23 builds — 0 undeclared write(s) over "
miss "$out" "undeclared write(s) over 0 graded pass(es)"


# ---- ARM 4a/4b: the SCOPE-INTEGRITY seam, RE-AIMED by the aBoundedVerdict merge. These arms were
# ---- written against the AUTHORED `roster:units` pair and byte-equality; TOOL-aBoundedVerdict-11 S6
# ---- moved the authorization subject to the GENERATED `gen:build-units` region and compares unit-ID
# ---- SETS, requiring the BASE set to be a SUBSET of HEAD. Perturbing the authored roster now moves
# ---- nothing this check reads, so these arms would have passed vacuously against a DELETED check -
# ---- which is the trap the original comment below warns about, one level up.
# ----
# ---- THE DIRECTIONS ARE NOT SYMMETRIC, and that is the design rather than a gap. An ADDITION comes
# ---- from a new spec, and `build-complete` then requires that unit terminal before close, so a run
# ---- cannot buy itself anything by widening. A REMOVAL is the attack: drop an unfinished unit and
# ---- build-complete passes over work nobody did. 4a proves an addition is admitted; 4b proves a
# ---- removal is refused.
# ----
# ---- Keyed on the DoD VERDICT, never on close output: --close evaluates the item as
# ---- `check_authorization ... >/dev/null 2>&1`, so every message it emits is discarded and an arm
# ---- reading that output is green whether the scope is legal, illegal, or the check is deleted.
UROW='| [TOOL-tRun-1 - the unit](spec/2026-08-19-spec-TOOL-tRun-1.md) | OPEN | rev-1 | 2026-08-19 |'
awk -v r="$UROW" '$0 == "<!-- /gen:build-units -->" { print r } { print }' memory/builds/tRun/README.md > "$WORK/r" && mv "$WORK/r" memory/builds/tRun/README.md
git add -A >/dev/null && git commit -q -m "scope grew" --no-verify && git push -qf origin unit
out=$(drive --close tRun)
miss "$out" "authorization-reachable"

# ---- 4b: the id present at the pinned BASE is REMOVED and the run does NOT re-push. BASE carries
# ---- TOOL-tRun-1 because arm 4a pushed it, HEAD does not, so BASE is no longer a subset and this
# ---- run narrowed the scope it was authorized for.
grep -v "TOOL-tRun-1 " memory/builds/tRun/README.md > "$WORK/r" && mv "$WORK/r" memory/builds/tRun/README.md
git add -A >/dev/null && git commit -q -m "scope narrowed, unpushed" --no-verify
out=$(drive --close tRun)
hit "$out" "authorization-reachable"
# ---- ARM 5: the PROMPT-MODE seam. The driver records the mode from the blob at BASE and the leg
# ---- re-derives it from that same blob independently. This is the driver/leg seam for the new mode
# ---- bit, and without it two other specs name a left-shift gate that does not cover them.
git checkout -qf -B unit2 main
mk tPrompt "authorized-by: prompt"
git add -A >/dev/null && git commit -q -m "prompt-authorized build folder" --no-verify
git push -qf origin unit2
out=$(drive --preflight tPrompt --keepalive-id k2)
hit "$out" "preflight OK"
hit "$(cat memory/builds/tPrompt/RUN.md)" "mode: prompt"
git add -A >/dev/null && git commit -q -m runstate2 --no-verify && git push -qf origin unit2
out=$(leg)
same "arm 5: the leg's own re-derivation agrees with the recorded mode" "$(remove_announcements "$out")" ""

# ---- ARM 5b: the record CLAIMS a mode its own BASE does not grant. It breaks the RECORD, not the
# ---- anchor - and it has to, because `mode:` and `base:` are both PINNED ONCE: a re-preflight after
# ---- editing the README cannot produce the disagreement, since neither fact moves. Measured while
# ---- writing this arm, which is exactly the fixture-that-cannot-trigger-its-own-rule class.
sed -i 's/^mode: prompt$/mode: slug/' memory/builds/tPrompt/RUN.md
git add -A >/dev/null && git commit -q -m "forged mode" --no-verify && git push -qf origin unit2
hit "$(leg)" "a run-state file records an authorization mode the build README at its own recorded BASE does not declare"

# RAISED 21 -> 23 by exactly arm 3b's builds-line pair, TOOL-aGraftedHelix-34 S4.
FLOOR_ASSERTIONS=23
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent; look for a block stranded past an exit or a return"; st=1; }
# THE TRAILER IS UNCONDITIONAL: a red-but-complete run must still carry one, or the pooled runner
# reads it as untrailed and writes no reading (aBatchedArm closing D4).
echo "  ($n assertions executed)"
[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
