#!/usr/bin/env bash
# Structured-memory-tree hygiene gate — the mechanized form of <MEMORY_ROOT>/HYGIENE.md.
# Config-driven (.memory-tree.conf: MEMORY_ROOT, DISCIPLINES, FAMILIES, TOMBSTONE_ROOTS,
# SPEC_FORMAT_CUTOFF). Single source
# of truth: HYGIENE.md's "Check" section, CI, the pre-commit hook, and the local gate runner all invoke
# THIS script — never hand-copy the checks. Part of the coding-governance memory-tree kit.
#
#   <prefix>/memory-tree/check-memory-hygiene.sh            # full check
#   <prefix>/memory-tree/check-memory-hygiene.sh --staged   # pre-commit fast leg (file-checks on staged paths)
#   <this script> --offenders                            # one `check <n><TAB><key>` per offender, nothing else
#   <this script> --only N[,M]                           # only the check blocks naming N or M (TOOL-aSparedSpawn-7)
#   <this script> --only 12 --spec <path> | --build <slug>   # check 12's block over one spec or one build, tracked or not
#
# `--only` runs every producer and only the check blocks whose `check_selected` call names a requested
# id. A block grading several ids runs whole and records them all, so `--only 12` reads `ran checks 12
# 25`, and 6, 7 and 8 are one unit over the waiver state they share. The selectable set is READ from
# this file's own `check_selected` calls, never typed. It takes no other argument: `--staged`,
# `--offenders` and the print modes each grade or print something `--only` does not select.
# `--spec` and `--build` are the one exception (TOOL-aTrimmedWait-2): beside `--only 12` or `--only 25`,
# check 12's block grades the named spec, its build's other specs read for their edges only, or every
# spec of the named build, untracked ones included, with the `base` resolve arm the full run runs. Any
# other use of either flag, a path check 12's selector does not select, an absent file, a build with no
# selectable spec, or a selection the format cutoff leaves empty refuses with exit 2 and grades nothing.
#
# `--staged` is NOT the full check with a narrower file list. Several checks whose population is the
# CORPUS rather than the diff are HELD: 13-16, 17-19, 21, the row-grammar arm and 26 (whose
# population is the commit GRAPH) all skip, and the full run at the push boundary is where they
# bind. Check 23 and check 12's edge joins are NARROWED instead: each grades what the commit stages
# against the staged files' own build folders, as their block comments say (TOOL-dPavedRoad-4). Checks 29 and 30 are not held by this file: each passes `--staged` through and its verb decides on the
# render's trigger, `check_index_input`, plus the carries checker for check 29 and DESIGN_RECORD and
# DESIGN_VIEW for check 30 (TOOL-dTrueNorth-16 S21, TOOL-dTrueNorth-20 S20). That rule is stated once, in the
# block comments of checks 29 and 30 below, and this header points at them rather than restating it.
# Check 22 is NOT among them and still walks every tracked review record here, and neither is check 25: its verdict is per spec, and its by-name
# resolution reads the whole tracked tree whichever files are staged. This line used to read "set-checks tree-wide", which was
# already false of 13-19 — one rule returning two verdicts, the
# `amendment-leaves-its-other-half-standing` class this repo catalogues.
#
# Exit 0 = clean. Four channels print at exit 0 and are NOT regressions: the corpus classifier's
# check-16 notices, any line opening `HYGIENE advisory `, under `--only` the one liveness line
# `HYGIENE --only <sel> ran checks <ids>`, and a `BUDGET WARN ` line, a check-6 or check-7 breach the
# policy kit's size switch warns on (TOOL-dGroundRules-9). Anything else printed is a regression. Under `--only`, a
# requested id whose `check_selected` call never ran exits 2: its verdict would be silence. A line in
# bash's runtime-error shape on this engine's stderr reds an otherwise clean run, and the stderr is
# replayed at exit (TOOL-aWitnessedCrash-1).
set -u
# --only N[,M]: parsed BEFORE the `cd` below, because the selectable set is read from "$0" and a
# relative "$0" names this file only from the caller's directory. Refused whole, before any check runs,
# when it shares the argv with anything else or names an id no `check_selected` call carries.
ONLY=""; ONLY_SEL=""; RAN=""; SCOPE_KIND=""; SCOPE_ARG=""; SCOPED=0
case " $* " in
  *" --only "*)
    if [ "${1:-}" = --only ] && [ "$#" = 4 ] && { [ "$3" = --spec ] || [ "$3" = --build ]; }; then
      SCOPE_KIND=${3#--}; SCOPE_ARG=$4; SCOPED=1
    else
      [ "${1:-}" = --only ] && [ "$#" = 2 ] \
        || { echo "HYGIENE — cannot run: --only takes one comma list and no other argument; --staged, --offenders and the print modes each grade or print something --only does not select"; exit 2; }
    fi
    ONLY_SEL=$2
    case "$ONLY_SEL" in
      ""|,*|*,|*,,*|*[!0-9,]*) echo "HYGIENE — cannot run: --only takes check numbers joined by commas, got '$ONLY_SEL'"; exit 2 ;;
    esac
    ONLY=${ONLY_SEL//,/ }
    _only_known=" $(awk '{ sub(/\r$/, "") } /^[ \t]*if check_selected [0-9][0-9 ]*; then$/ { sub(/^[ \t]*if check_selected /, ""); sub(/; then$/, ""); printf "%s ", $0 }' "$0")"
    for _o in $ONLY; do
      case "$_only_known" in
        *" $_o "*) ;;
        *) echo "HYGIENE — cannot run: --only names check $_o, which no check_selected call in this script carries; the selectable ids are: $(printf '%s\n' $_only_known | sort -un | tr '\n' ' ')"; exit 2 ;;
      esac
      [ "$SCOPED" = 0 ] || case "$_o" in 12|25) ;; *) echo "HYGIENE — cannot run: --$SCOPE_KIND scopes check 12's block only, so --only takes 12 or 25 beside it, got check $_o"; exit 2 ;; esac
    done ;;
  *" --spec "*|*" --build "*)
    echo "HYGIENE — cannot run: --spec and --build scope check 12's block and run only as --only 12 --spec <path> or --only 12 --build <slug>"; exit 2 ;;
esac
# --offenders: THE SIGNATURE THE MERGE BAR GRADES THIS LEG WITH (TOOL-dDerivedDocket-23 S3). The full
# check runs exactly as it does with no flag and exits as it does; what changes is stdout, which
# carries one `check <n><TAB><key>` line per offender each failing check lists and NOTHING ELSE — so
# every notice, header and count this engine prints goes to /dev/null, and the keys go to fd 3. The
# bar's red attribution compares two trees' offender SETS, so a key is the offender a check names —
# a path, an id, or both — with its line locator dropped, because one unrelated insertion above an
# inherited offender would otherwise move it into S(L) and out of S(R). A key repeating carries
# `#<k>`, its occurrence ordinal, so two identical offenders stay two. A refusal that exits 2 prints
# no key at all, which the bar reads as a probe that could not answer rather than as a clean set.
OFFENDERS=0; OFFENDER_KEYS=""
if [ "${1:-}" = "--offenders" ]; then OFFENDERS=1; exec 3>&1 1>/dev/null; fi
KIT_MEMORY_TREE_VERSION=2.221   # gov:kit memory-tree@2.221 — engine identity; set HERE, never from .memory-tree.conf (a project conf must not spoof it)
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
MEMORY_ROOT=memory
# DISCIPLINES is a CLOSED ENUM of stream values, not a directory list. Since 1.5 the tree is FLAT:
# every build lives at <MEMORY_ROOT>/builds/<slug>/ and the discipline is declared in each spec's
# status header as `streams <value>[+<value>]`. FAMILIES maps an enum value to its id prefix, its
# backlog shard, and the optional FAMILY qualifier in a recording filename.
DISCIPLINES="architecture deployment blocks design performance"
FAMILIES="architecture:ARCH deployment:DEPLOY blocks:BLOCK design:DES performance:PERF"
TOMBSTONE_ROOTS=""     # old tree root(s) a migrated project must keep empty (e.g. "docs"); blank = skip check 11
SPEC_FORMAT_CUTOFF=""  # date; specs whose filename date >= this must follow TEMPLATE-SPEC.md (check 12); blank = skip
STREAMS_CUTOFF=""      # date; specs whose filename date >= this MUST carry `· streams <value>` (check 12); blank = never required
SPEC_WITNESS_CUTOFF="" # date; specs whose filename date >= this MUST give every acceptance bullet a backticked witness (check 12); blank = never required
FORK_MARK_CUTOFF=""   # date; at/after it a terminal spec's §8 SECTION must carry the SHAPED resolution mark somewhere (check 12) - not per ITEM, see TEMPLATE-SPEC; blank = never required
# TOOL-dDerivedDocket-31, same RULE semantics as the siblings and preset for the same adopter argument.
# At/after it §8 is F-item shaped and each F-item carries its own mark; it SUPERSEDES the key above for
# the specs it reaches. The unattended planning verb reads this ONE declaration as text.
FORK_ITEM_CUTOFF=""   # date; specs dated >= this grade §8 PER F-ITEM, and a Tier-2 §8 must be F-item shaped (check 12); blank = never required
# TOOL-dBoundRoles-11, same RULE semantics: at/after it an F-item an `agent` mark resolves carries the fork
# RECORD in its span, its ranked options, its pick and the principle admitting them. Graded inside the
# per-item reading, so it reaches only specs FORK_ITEM_CUTOFF reaches too. The planning verb reads it as text.
FORK_RECORD_CUTOFF="" # date; specs dated >= this grade each agent-resolved F-item's fork record (check 12); blank = never required
REVIEW_VERDICT_CUTOFF="" # date; review records whose filename date >= this MUST carry one `## Verdict: <member>` line from the closed set (check 22); blank = never required
# The FOURTH cutoff, and the only one that ships WITH a value. Its three siblings above are rules
# that can be absent, so blank turns each of them off; this one SELECTS between two section canons
# and check 12 must pick one for every spec it grades. An empty string compares earlier than every
# date, so a blank declaration would silently demand the ten-section canon of every grandfathered
# spec in the tree — which is the one thing the cutoff mechanism exists to prevent. Blank therefore
# resolves FORWARD to this value, below the conf source (TOOL-aDeclaredBound-2).
SPEC10_CUTOFF="2026-08-04"  # date; specs dated >= this take the TEN-section canon (check 12)
_SPEC10_SHIPPED="$SPEC10_CUTOFF"   # captured BEFORE the source, so the fallback below needs no second literal
# The FIFTH cutoff, and it takes the THREE siblings' semantics rather than the fourth's: it switches
# an optional RULE on, so blank means OFF and the awk guards it with an explicit `ecut != ""` test.
# It does NOT resolve forward. SPEC10_CUTOFF must hold a value because it SELECTS between two canons
# and check 12 has to pick one for every spec; this one only ever adds a demand, and an adopter who
# ships it blank means off (TOOL-aProvenReuse-1).
#
# PRESET HERE, above the conf source, and that is load-bearing rather than tidy: this script runs
# `set -u`, and `adopt-memory-tree.sh` copies the example only when no conf exists — it never
# back-fills a key into one that does. Without this line the gate ABORTS on an unbound variable in
# every adopter tree whose .memory-tree.conf predates the key, which is a checker that fails to RUN
# rather than one that fails. Its four siblings are preset above for exactly this reason.
SPEC10_EVIDENCE_CUTOFF=""   # date; a Tier-2 spec dated >= this must RECORD its reuse audit (check 12); blank = never required
SPEC10_PROBE_CUTOFF=""      # date; past SPEC10_EVIDENCE_CUTOFF, a spec dated >= this joins its `**Outcome:**` line to the scout record it cites, `design_lib.py --reuse` (check 12); blank = never joined
# The SIXTH cutoff, same semantics as the three RULE cutoffs and preset here for the same adopter
# argument the paragraph above states (TOOL-aJoinedCanon-1).
REV_SCOPE_CUTOFF=""     # date; specs dated >= this: every rev-2+ revision-log entry must name a section, scope id or acceptance id (the template-conformance check); blank = never required
# The SEVENTH cutoff, same semantics and preset for the same adopter argument (TOOL-aJoinedCanon-3).
SCOPE_JOIN_CUTOFF=""    # date; specs dated >= this must have every §2 scope item name an AC label or NOT OBSERVED (check 12); blank = never required
# The EIGHTH cutoff, same semantics and preset for the same adopter argument (TOOL-aJoinedCanon-4).
SPEC_FAILURE_MODE_CUTOFF="" # date; specs dated >= this must give every acceptance bullet a `Red when:` clause (check 12); blank = never required
# TOOL-aJoinedCanon-6: two BRANCHES OF CHECK 23, never independent checks — the block they live in
# opens on `[ "$STAGED" = 0 ] && [ -n "$alcut" ]`, so a blank ACCEPTANCE_LEDGER_CUTOFF disarms both
# whatever their own keys say. Preset here for the same adopter argument as their siblings.
LEDGER_LABEL_CUTOFF=""  # date; a ledger answer whose label the spec does not number is a finding (check 23); blank = never required
LEDGER_TOKEN_CUTOFF=""  # date; a ledger answer must share a backticked token with its own criterion (check 23); blank = never required
# The NINTH cutoff, same semantics and preset for the same adopter argument (TOOL-aJoinedCanon-8).
SPEC_EDGES_CUTOFF=""    # date; Tier-2 specs dated >= this must carry a `### Edges` block in §3 (check 12); blank = never required
SPEC_AGREEMENT_CUTOFF="" # date; each build's live specs dated >= this are cross-read on the interface, scope and tier axes, `design_lib.py --agreement` (check 12); blank = never read
TIER2_PATHS=""          # space-separated paths a Tier-1 spec may not write, read by the tier axis (check 12); blank = the kit.toml classes alone
# TOOL-aJoinedCanon-9. The §5 row set is DECLARED, and there is exactly ONE literal copy of it — the
# conf. This preset is `set -u` safety and NOT a default: a blank value with the cutoff armed is a
# REFUSAL below, because an armed rule with no row set grades nothing and would pass silently.
READINESS_ROWS=""
READINESS_ROWS_CUTOFF="" # date; Tier-2 specs dated >= this must carry every declared §5 row (check 12); blank = never required
# The TENTH cutoff, same semantics and preset for the same adopter argument (TOOL-aJoinedCanon-11).
BASE_RESOLVE_CUTOFF=""  # date; a LIVE spec dated >= this must have its `base` sha resolve to a real commit (check 12); blank = never required
# The ELEVENTH cutoff, same semantics and preset for the same adopter argument (TOOL-aRoutedQuill-1).
SPEC_TIER1_CUTOFF=""    # date; Tier-1 specs dated >= this must carry the eight micro-spec sections by title (check 12); blank = never required
SPEC_TAGS_CUTOFF=""     # date; specs dated >= this name each section by tag, `## [section.<seg>] <Title>`, and take the TAGGED canon (check 12); blank = the numbered canon always
# Check 6 caps an index file BY CLASS, and the split is between PROSE and ROWS (see check 6 for the
# reasoning, which is a recorded decision). These are the DEFAULTS; a project overrides any of them
# in .memory-tree.conf, because the value that suits one corpus is not the value that suits another
# and an adopter should not have to fork a kit script they re-pull on every release. A LINE cap of 0
# means no independent line cap for that class. Validated below: awk compares a bad -v binding
# silently, so an unvalidated typo here is a gate that reds everything or nothing with no message.
INDEX_CAP_BYTES=20480         ; INDEX_CAP_LINES=250
# THE GUIDE PAIR WAS RAISED ON 2026-09-22, by eight fifths, by TOOL-dGatedProse-3 on two owner
# rulings: TOOL-dLoggedFlight-33 (2026-09-20: raise the cap rather than split or trim the carrier)
# and the pair itself (2026-09-21: 98304 and 1200, re-ruled the same day over a first-ratified
# 81920 and 1000). The trigger was a MERGE-INDUCED overflow of the largest guide, the unattended
# protocol: two parents each legal alone, their union over the byte cap and carried as a
# curation-debt row until this raise drained it. BOTH GUIDE_CAP_BYTES AND GUIDE_CAP_LINES MOVED,
# by that one scalar, so the 81.92 B/line allowance is unchanged. A byte-only raise would have
# lasted about 17 days: that guide stood 46 lines under the retired line cap, which reds first.
# Measured refill since its last intervention on 2026-09-01: 509.9 B/day and 2.67 lines/day, so
# the raise buys 33365 B, about 65 days, and 496 lines, about 186 days; bytes stay the binding axis.
GUIDE_CAP_BYTES=98304         ; GUIDE_CAP_LINES=1200
BUILD_README_CAP_BYTES=25600  ; BUILD_README_CAP_LINES=0
# A codebase-map dossier is its own class (TOOL-aRelaxedShard-1). It is kept TIGHTER than the index
# class on purpose: check 6 is the only size gate a dossier has, and its remedy is a SPLIT rather
# than a rotation, so inheriting a relaxed index cap would loosen the one class that cannot rotate.
# Only reached where a codebase map is adopted; the selector is guarded on a non-empty MAP_SUB.
DOSSIER_CAP_BYTES=20480       ; DOSSIER_CAP_LINES=0
# Check 7's ENTRY budget, per class, on the same footing (TOOL-aDeclaredBound-1). Characters, not
# bytes: `length()` decides this verdict and whether it counts characters or bytes is a property of
# the awk build and the ambient locale, which check 7 deliberately does not pin.
ENTRY_CAP_CHARS=300           ; BUILD_README_ENTRY_CAP_CHARS=350
SPEC_FORK_RECORD_CUTOFF="" # date; specs dated >= this join each resolved F-item to its `fork` record file, never FORK_RECORD_CUTOFF's span record, and each build's feature designs to its specs, `design_lib.py --decompose` (check 12); blank = never joined

# ---- THE VALUES A PROJECT OWNS — TOOL-dRetiredFork-15, TOOL-aRepatriatedFork-10 -----------------
# Each was a literal in a check below, which is why adopter nc carries four carve-outs against this
# one file. BLANK MEANS GOV'S CURRENT BEHAVIOUR for every one, so an adopter who never edits
# .memory-tree.conf sees a byte-identical run.
#
# SOME OF THESE NARROW WHAT IS GRADED and are therefore validated below rather than merely read.
# RECORD_SERVES_CUTOFF and RECORD_UNDATED_ARTIFACTS are population filters: a bad value does not
# red, it silently grades NOTHING and reports green. A regex matching the empty string admits every
# folder name; a cutoff dated in the future excludes every record. That is the difference between a
# declared key and a hole with a name.
BUILD_SLUG_RE=""              # RETIRED as an input (TOOL-dTotalRecall-5 S6): a non-blank value refuses, naming the policy keys
PROJECT_REGISTRY_EXTRA=""     # whitespace-separated extra filenames legal under <M>/project/
RECORD_SERVES_CUTOFF=""       # blank = grade every record; else ISO date, records BEFORE it are exempt
ENTRY_CAP_UNIT=""             # blank = today's locale-decided counting; or `chars` / `bytes`
RECORD_UNDATED_ARTIFACTS=""   # blank / `grade` = grade every record; `exempt` = check 21 skips an
                              # undated non-markdown file under build/, prompts/ or reviews/, and
                              # prints how many it skipped. TOOL-aRepatriatedFork-10.
ROTATION_MODE=""              # blank = UNDECLARED; or `cut` / `snapshot`. PRESET for `set -u`: the
                              # observability loop below reads it unguarded, so a conf predating the
                              # key would abort the engine rather than run it.
BACKLOG_MODE=""               # blank = `shards` (gov's current behaviour); or `shards` / `builds`.
                              # WHERE an ask lives, and therefore which file each of checks 4, 6, 7,
                              # 8, 10, 13, 15, 20 and 24 grades. PRESET for `set -u` for the reason
                              # above. Blank resolves to `shards` rather than being UNDECLARED —
                              # unlike ROTATION_MODE, which grades nothing until it is declared,
                              # every check below must pick a layout for every tree, so there is no
                              # third answer to resolve forward to.
[ -f "$ROOT/.memory-tree.conf" ] && . "$ROOT/.memory-tree.conf"
: "${SPEC10_CUTOFF:=$_SPEC10_SHIPPED}"   # see the declaration above: blank resolves forward, never off
# The caps are validated HERE, once, before anything reads them — ahead of the print modes below, so
# the sibling classifier that asks this script for the index set gets a non-zero exit it turns into
# its own named refusal rather than a set derived under a conf this script would not accept. This is
# an ABORT, not a check failure: a gate that cannot read its own thresholds has not found a hygiene
# regression, it has failed to run. Same channel and status as the no-python abort below.
_capbad=""
for _k in INDEX_CAP_BYTES INDEX_CAP_LINES GUIDE_CAP_BYTES GUIDE_CAP_LINES BUILD_README_CAP_BYTES BUILD_README_CAP_LINES DOSSIER_CAP_BYTES DOSSIER_CAP_LINES ENTRY_CAP_CHARS BUILD_README_ENTRY_CAP_CHARS; do
  eval "_v=\${$_k-}"
  case "$_v" in
    *[!0-9]*|"") _capbad="$_capbad $_k='$_v' (not a whole number)"; continue ;;
  esac
  # ARITHMETIC, not a literal match. `case ... in 0)` accepted "00" and "020", which awk's `+0` belt
  # then coerced to zero — the exact silent-green this guard exists to stop, one leading zero away.
  # A zero LINE cap means "no independent line cap" and is legal. A zero BYTE or CHAR cap is not:
  # it reds every file in its class, which reads as a misconfiguration and never as an intent.
  case "$_k" in
    *_BYTES) [ "$_v" -eq 0 ] && _capbad="$_capbad $_k='$_v' (a zero byte cap reds every file in its class)" ;;
    *_CHARS) [ "$_v" -eq 0 ] && _capbad="$_capbad $_k='$_v' (a zero entry budget reds every line in its class)" ;;
  esac
done
[ -n "$_capbad" ] && { echo "HYGIENE — cannot run: size cap(s) declared in .memory-tree.conf are unusable:$_capbad"; exit 2; }

# ---- AC0: THE TWO NARROWING KEYS ARE VALIDATED, and an invalid value ABORTS ----------------------
# Blank and INVALID are different answers and must not collapse into one. Blank is "use gov's
# behaviour"; invalid is "this configuration cannot be graded", and a checker that treats the second
# as the first reports green over a population it silently emptied.
_cfgbad=""
# BUILD_SLUG_RE IS RETIRED AS AN INPUT (TOOL-dTotalRecall-5 S6, §8 F3): check 4's pattern is derived from
# the policy keys by the slug grammar, so the slug grammar has one carrier, and a set conf value is a
# second one. It refuses by name rather than being read or ignored.
if [ -n "$BUILD_SLUG_RE" ]; then
  _cfgbad="$_cfgbad BUILD_SLUG_RE='$BUILD_SLUG_RE' (retired: the slug grammar is the policy keys builds.slug-words, builds.slug-style and builds.slug-date in .governance/policy.toml; move the value there and delete this key)"
fi
if [ -n "$RECORD_SERVES_CUTOFF" ]; then
  case "$RECORD_SERVES_CUTOFF" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;;
    *) _cfgbad="$_cfgbad RECORD_SERVES_CUTOFF='$RECORD_SERVES_CUTOFF' (not an ISO YYYY-MM-DD date)" ;;
  esac
  # A FUTURE CUTOFF EXEMPTS EVERY RECORD. It is the same silent-green shape as the empty regex, from
  # the population side rather than the predicate side.
  _today=$(date +%Y-%m-%d)
  if [ "$RECORD_SERVES_CUTOFF" ">" "$_today" ]; then
    _cfgbad="$_cfgbad RECORD_SERVES_CUTOFF='$RECORD_SERVES_CUTOFF' (dated after today, $_today: every record would be exempt)"
  fi
fi
# Whether a value is one real calendar date written YYYY-MM-DD, tested with no spawn, since no python is resolved yet
# (TOOL-dIndexedDesign-4 S5). Only the key below asks: 2026-13-01 has the digit shape and sorts past every spec of the year.
check_calendar_date() { # <value> -> 0 on a real date
  [[ $1 =~ ^([0-9]{4})-([0-9]{2})-([0-9]{2})$ ]] || return 1
  local y=$((10#${BASH_REMATCH[1]})) m=$((10#${BASH_REMATCH[2]})) d=$((10#${BASH_REMATCH[3]})) last=31
  case $m in
    4|6|9|11) last=30 ;;
    2) last=28; if [ $((y % 4)) = 0 ] && { [ $((y % 100)) != 0 ] || [ $((y % 400)) = 0 ]; }; then last=29; fi ;;
  esac
  [ "$y" -ge 1 ] && [ "$m" -ge 1 ] && [ "$m" -le 12 ] && [ "$d" -ge 1 ] && [ "$d" -le "$last" ]
}
if [ -n "$SPEC10_PROBE_CUTOFF" ] && ! check_calendar_date "$SPEC10_PROBE_CUTOFF"; then
  _cfgbad="$_cfgbad SPEC10_PROBE_CUTOFF='$SPEC10_PROBE_CUTOFF' (no calendar date written YYYY-MM-DD)"
fi
case "${ENTRY_CAP_UNIT:-}" in
  ""|chars|bytes) ;;
  *) _cfgbad="$_cfgbad ENTRY_CAP_UNIT='$ENTRY_CAP_UNIT' (not one of: chars bytes)" ;;
esac
# RECORD_UNDATED_ARTIFACTS NARROWS check 21's population, so an unknown value must not read as blank:
# `Exempt` is a typo for an exemption and `grade` would silently be what the author did not mean.
case "${RECORD_UNDATED_ARTIFACTS:-}" in
  ""|grade|exempt) ;;
  *) _cfgbad="$_cfgbad RECORD_UNDATED_ARTIFACTS='$RECORD_UNDATED_ARTIFACTS' (not one of: grade exempt)" ;;
esac
# ROTATION_MODE is a CLOSED set, validated the way ENTRY_CAP_UNIT is. Blank is UNDECLARED and passes:
# an adopter conf predating the key must not red on a kit upgrade, and `adopt-memory-tree.sh` never
# back-fills. An unrecognised value is a DIFFERENT answer from a blank one and must not collapse into
# it, which is this block's own rule three keys up -- so `cut ` or `Cut` aborts rather than reading as
# undeclared. NOTE what this does NOT do: nothing here, and nothing anywhere in this engine, asserts
# that a tree actually HONOURS its declared mode. The value is validated and then read by nobody.
# TOOL-cSpliceWarden-1, and the grading check is filed rather than built.
case "${ROTATION_MODE:-}" in
  ""|cut|snapshot) ;;
  *) _cfgbad="$_cfgbad ROTATION_MODE='$ROTATION_MODE' (not one of: cut snapshot)" ;;
esac
# BACKLOG_MODE is the same CLOSED-set shape, with one difference stated where it is decided: blank
# RESOLVES to `shards` rather than staying UNDECLARED. Every check below has to grade some layout, so
# there is no ungraded third state for a blank to mean, and `shards` is what a conf predating the key
# describes. An unrecognised value still ABORTS — `buildz` must not read as `shards`, because a
# migration that half-happened is worse than one that refused (the parser module says the same thing
# on its own side, and the two readers are joined by an arm rather than by this comment).
case "${BACKLOG_MODE:-}" in
  ""|shards|builds) ;;
  *) _cfgbad="$_cfgbad BACKLOG_MODE='$BACKLOG_MODE' (not one of: shards builds)" ;;
esac
[ -n "$_cfgbad" ] && { echo "HYGIENE — cannot run: project key(s) declared in .memory-tree.conf are unusable:$_cfgbad"; exit 2; }
# THE RESOLVED value, derived once. Every check below reads BMODE and never BACKLOG_MODE, so the
# blank-resolves-to-shards rule is written in exactly one place.
BMODE="${BACKLOG_MODE:-}"; [ -n "$BMODE" ] || BMODE=shards

# OBSERVABILITY: a divergent configuration is visible without opening the conf.
# ON STDERR, and that is load-bearing rather than tidy. The PRINT MODES below write one VALUE to
# stdout and siblings compile it: `corpus_ids.py` does `re.compile(ask_shell("--print-append-only-ere",
# root).strip())` and `gotchas.py` the same. With these lines on stdout the compiled pattern was the
# two notices PLUS the ERE, which matches no path at all — MEASURED on this repo 2026-09-13:
# `append_only` matched none of `memory/DECISIONS.md`, `memory/decisions/x.md` or
# `memory/archive/…`, so the append-only exemption had been silently dead for as long as any project
# key was set. A print mode that prepends prose to its value is a delegate answering a question it
# was not asked, and the consumer cannot tell. Found by the Tier-2 review of TOOL-cSpliceWarden.
for _dk in PROJECT_REGISTRY_EXTRA RECORD_SERVES_CUTOFF RECORD_UNDATED_ARTIFACTS ENTRY_CAP_UNIT ROTATION_MODE BACKLOG_MODE; do
  eval "_dv=\${$_dk}"
  [ -n "$_dv" ] && echo "memory-hygiene: project key $_dk='$_dv' (gov's default is blank)" >&2
done
# CONVERGED. This branch (TOOL-aRelaxedShard-1) built the same feature independently and arrived at
# two byte-only keys with blank resolving FORWARD to a shipped default. main's scheme is kept because
# it is strictly more general — both axes of every class — and because its validation caught a trap the
# other did not: `case $v in 0)` accepts "00" and "020", which awk's `+0` then coerces to zero, so the
# check is arithmetic. The other design's concern was that a BLANK key must never silently disable a
# bound; the abort above satisfies that more loudly than a fall-forward would.
M="$MEMORY_ROOT"
HERE=.; [[ $0 == */* ]] && HERE=${0%/*}; HERE="$(cd "$HERE" && pwd)"
# codebase-map kit interop: when its MAP_ROOT is a DIRECT child of this tree (e.g. memory/map),
# carve that subtree into the structure lint + index caps below (prose files only; the map's
# coverage/freshness gates are its own test file, not this script).
MAP_SUB=""
if [ -f "$ROOT/.codebase-map.conf" ]; then
  _cbm_root=$(. "$ROOT/.codebase-map.conf" 2>/dev/null; printf '%s' "${MAP_ROOT:-}" | tr -d '\r')
  _cbm_root="${_cbm_root%/}"   # trailing slash would mis-read a direct child as nested
  case "$_cbm_root" in "$M"/*) _s="${_cbm_root#"$M"/}"; case "$_s" in */*) ;; *) MAP_SUB="$_s";; esac;; esac
fi
STAGED=0; [ "${1:-}" = "--staged" ] && STAGED=1

status=0
FILES=$(git ls-files "$M/")
# FILES_ALL keeps the whole listing; under --staged FILES is narrowed below (TOOL-aTrimmedHook-2).
FILES_ALL=$FILES

# --- PRINT MODES: this script OWNS three sets that a sibling gate needs, and a transcription of
# --- any of them is the drift class the kit exists to remove. Siblings ASK instead of copying.
# --- The dependency runs ONE WAY: these return before check 1, so nothing recurses back here.
# --- The append-only set is check 2's exemption; the index set is check 6's byte-capped population.
APPEND_ONLY_ERE="^$M/(DECISIONS\.md$|decisions/|archive/)"
# A rotated archive: FLAT under archive/, named for the document it ROTATED — `DECISIONS` or a
# DECLARED family — plus a date and an optional same-day disambiguator (two builds rotated to
# 2026-08-17 and the second is the `b` one).
#
# THE TWO HALVES ARE A CONJUNCTION and each carries the other's weight. The date keeps a
# family-named file that is not a rotation out; the stem keeps a dated file that is not a row
# document out. Shipping the date half alone was caught by the cross-reader arm BEFORE it landed:
# the shell selected a `NOTAFAMILY.<date>.md` fixture that the Python side correctly refused, which
# is precisely the drift two copies of one rule produce.
#
# PRINTABLE because `row_grammar.py` enumerates the same set in Python for check 20, and two readers
# of one rule are joined by an arm rather than by a promise. Check 10 adds RESOLUTION on top of this
# — which live index should name the archive — and `row_docs` deliberately does not.
#
# The alternation is DERIVED from FAMILIES, never typed: a family added to the conf must join the id
# grammar and this set together, or a rotated shard of it goes unscanned while its rows still key.
# ARCH|DEPLOY|... for regexes. DEFINED HERE, above the print modes, because they return before the
# body runs and `ROTATED_ARCHIVE_ERE` needs it. It used to sit below them, which is why this build
# first added a SECOND derivation two lines up — two answers to one question, in the build that
# added an arm to catch exactly that. One derivation, and every later consumer inherits its guards.
# EVERY token is validated BEFORE the alternation is built, in the main shell. An `exit` inside the
# `$( )` below would leave only the subshell and the script would carry on with the token silently
# dropped — which is how the first cut of this guard returned rc=0 on `FAMILIES="a:ARCH nocolon"`.
for _p in $FAMILIES; do
  case "$_p" in
    *:?*) ;;
    *) echo "HYGIENE — cannot run: FAMILIES token '$_p' is not <discipline>:<FAMILY> with a non-empty family. Dropping it silently is not an option: this shell and row_grammar.py derive the family set by different expressions, and a malformed token makes them select DIFFERENT archives — a colon-less token is dropped by both, but a token with an empty family is dropped here and kept as an empty alternation branch there."; exit 2 ;;
  esac
done
# Joined in the shell, not through `paste`: the same string, one process fewer (TOOL-aTrimmedHook-2).
FAM_ALT=""; for _fa in $FAMILIES; do FAM_ALT+="${FAM_ALT:+|}${_fa#*:}"; done
# REFUSED, not defaulted, and for the same two reasons `derive_families()` refuses on the Python
# side — one reader that raises and one that shrugs is the divergence this pair is built to avoid.
# An EMPTY alternation renders `(DECISIONS|)`, whose empty branch widens the ERE; a token carrying an
# ERE metacharacter renders e.g. `A+B`, which matches `AAB`. Python `re.escape`s each token, so the
# shell must either escape too or refuse the input — refusing is the smaller and louder of the two,
# because a family token outside this class is a conf defect rather than something to accommodate.
case "$FAM_ALT" in
  "") echo "HYGIENE — cannot run: FAMILIES declares no family, so the rotated-archive predicate would carry an empty alternation and match names it was never meant to"; exit 2 ;;
esac
case "$FAM_ALT" in
  *[!A-Za-z0-9_\|]*) echo "HYGIENE — cannot run: a FAMILIES token carries a character that is an ERE metacharacter ('$FAM_ALT'); the rotated-archive predicate would silently widen. Family tokens are [A-Za-z0-9_]"; exit 2 ;;
esac
ROTATED_ARCHIVE_ERE="^$M/archive/(DECISIONS|$FAM_ALT)\.[0-9]{4}-[0-9]{2}-[0-9]{2}[a-z0-9]*\.md$"
# THE DECLARED HOME of a rotated stem's live index: the decision index at the memory root, a family
# shard under backlog/. ONE path per stem, so check 10 asks the tree whether that path is tracked and
# never searches for a file that merely shares the name (TOOL-dHomedResolver-1).
# `resolve_live_index_home` in row_grammar.py is the Python reader of the same rule, and the
# row-grammar self-test's cross-reader arm compares the two through `--print-live-index-home` below.
# No mode is taken: under `builds` check 10 defers a family archive before it asks, and
# row_grammar.py never selects one.
resolve_live_index_home() {
  if [ "$1" = DECISIONS ]; then printf '%s\n' "$M/DECISIONS.md"; else printf '%s\n' "$M/backlog/$1.md"; fi
}
case "${1:-}" in
  --print-append-only-ere) printf '%s\n' "$APPEND_ONLY_ERE"; exit 0 ;;
  --print-rotated-archive-ere) printf '%s\n' "$ROTATED_ARCHIVE_ERE"; exit 0 ;;
  # THE RESOLVED backlog mode, one word on stdout. Not a set this script owns — the conf owns the
  # key — but the RESOLUTION is this script's, and without a way to ask, "blank reads `shards`" is a
  # claim nothing can check: the observability line above prints only a value that was SET, so a
  # blank and an absent key are both silence. The Python side resolves the same key through the
  # parser module, and the arm that compares the two readers over absent, blank, `shards` and
  # `builds` reads this. An unrecognised value never reaches here: it aborted at exit 2 above.
  --print-backlog-mode) printf '%s\n' "$BMODE"; exit 0 ;;
  # The resolved home of one stem, for the cross-reader arm. A missing stem is a usage error, not an
  # empty answer: an empty line would compare equal to a Python reader that also returned nothing.
  --print-live-index-home)
    [ -n "${2:-}" ] || { echo "HYGIENE — cannot run: --print-live-index-home takes a stem"; exit 2; }
    resolve_live_index_home "$2"; exit 0 ;;
esac
# Membership via associative arrays, NOT `grep -qxF <<<"$LIST"` — the here-string forks a grep per
# call, and these run once per scanned file (minutes on a large adopter tree; a fork is ~50-100ms
# under MSYS/Windows). Exact-key lookup is semantically identical (fixed string, whole line) and
# costs zero processes. (Upstream: adopter ic ARCH-aFencedNamespace-3.)
declare -A LEGACY_SET DEBT_SET
in_legacy() { [ -n "${LEGACY_SET[$1]+x}" ]; }
in_debt()   { [ -n "${DEBT_SET[$1]+x}" ]; }
fail() { if [ "$OFFENDERS" = 1 ]; then add_offender_keys "$1" "$2"; else echo "HYGIENE check $1 FAILED — $2"; fi; status=1; }
# <ids…> -> 0 when the run is unscoped or any id is selected, and then EVERY id is recorded as ran,
# because the block runs whole. Unscoped it is one builtin test. Called once per guarded block and
# never in a loop, and the exit-2 refusal at the end of this file reads `RAN`. TOOL-aSparedSpawn-7.
check_selected() { [ -z "$ONLY" ] && return 0; local _cs
  for _cs in "$@"; do case " $ONLY " in *" $_cs "*) RAN="$RAN $*"; return 0 ;; esac; done; return 1; }
# add_offender_keys <check> <message> — one key per offender line the message LISTS. A message's first
# line is its header and is dropped when a list follows it; a one-line message is its own key. Lines
# ending in a colon are sub-headers, and a `… and N more` line is a count rather than an offender.
# A line opening `HYGIENE advisory ` is NON-GATING and never a key (TOOL-aMendedFleet-23).
add_offender_keys() {
  local _body=$2 _k
  case "$_body" in *$'\n'*) _body=${_body#*$'\n'} ;; esac
  _k=$(printf '%s\n' "$_body" \
    | sed -E 's/\r$//; s/\t/ /g; s/^[[:space:]]+//; s/[[:space:]]+$//; s/([^[:space:]:]):[0-9]+(:[0-9]+)*(:|[[:space:]]|$)/\1\3/g' \
    | awk -v c="check $1" 'NF && $0 !~ /:$/ && $0 !~ /^(…|\.\.\.) *and / && $0 !~ /^HYGIENE advisory / { print c "\t" $0 }')
  [ -z "$_k" ] || OFFENDER_KEYS="$OFFENDER_KEYS$_k"$'\n'
}

# --- THE CURATION-DEBT PARTITION. Checks 6, 7 and 8 used to drop a listed file out of their
# --- population with `in_debt "$f" && continue`, which is why a row whose fault was fixed — or
# --- whose cap was RAISED past it — stayed green forever. `memory/backlog/TOOL.md` was listed on
# --- 2026-08-18 for a byte cap raised past it the same day, and outlived the fault by three weeks.
# --- So the listed files stay IN the population and their findings are partitioned here instead:
# --- the unwaived ones fail exactly as before, the waived ones are RECORDED, and the stale-entry
# --- guard beside the tracked-path one below reds a row that recorded nothing. This is the shape the
# --- testsuite-count waiver's own gate already spells for its registry, one tool root up.
#
# --- IT ASSIGNS TO A GLOBAL AND RETURNS NOTHING. A `$( )` capture or a `|` would run this in a
# --- SUBSHELL and the DEBT_EARNED writes would be discarded at the closing paren, leaving a guard
# --- that reds every listed row. Reading the array from a subshell is fine; only writes are lost.
declare -A DEBT_EARNED
_UNWAIVED=""
derive_waived() { # check-number · findings → sets _UNWAIVED to the failing ones, records the rest
  local _l _p
  _UNWAIVED=""
  [ -n "$2" ] || return 0
  while IFS= read -r _l; do
    [ -n "$_l" ] || continue
    # Every one of the three finding formats leads with the path, closed by a space or a colon.
    # A path holding a space would extract SHORT and match no registry key, which leaves the
    # finding in the failing set — loud, not silent. The safe direction is structural here rather
    # than a property of a corpus that happens to hold no such path.
    _p=${_l%%[ :]*}
    # Recorded at most ONCE per check: a file over the entry budget on five lines earns check 7
    # once, not five times, and the report is a list of checks rather than a tally of findings.
    if in_debt "$_p"; then
      case " ${DEBT_EARNED[$_p]-}" in *" $1 "*) ;; *) DEBT_EARNED["$_p"]="${DEBT_EARNED[$_p]-}$1 " ;; esac
    else _UNWAIVED="$_UNWAIVED$_l"$'\n'; fi
  done <<<"$2"
  _UNWAIVED=${_UNWAIVED%$'\n'}
}

# The resolver, INLINE. This kit is copy-installed as a standalone directory, so `../lib/` does
# not exist in an adopting repo. The block below is byte-identical to resolve-python.sh in gov's lib dir,
# and that dir's resolve-python.test.sh reds if any copy drifts.
# Resolved ONCE for all three delegating checks (9, 13-16, 17-19) — the retired idiom sat at
# three separate sites in this file, which is three chances to fix two of them.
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
_PY=$(resolve_python) || { echo "HYGIENE — no usable python; checks 9 and 13-19 delegate to sibling modules"; exit 2; }
# ---- THE SLUG GRAMMAR (TOOL-dTotalRecall-5 S5, S6) ------------------------------------------------
# Derived ONCE, by this kit's `id_grammar.py` through the resolved python, never re-derived here: the
# two print modes below are the shell and JavaScript readers' export, and `read_slug_ere` the class
# checks 4, 5, 12 and 21 splice. The policy reader refusing is not a module failure: the module applies
# the defaults, exits 0 and writes its `fallback` line on stderr, which SLUG_NOTE keeps and check 4
# prints once beside its first finding, as CAP_NOTE is printed beside the first size breach. A module
# run that exits non-zero refuses the run at exit 2 with its last line, never a fallback pattern.
# The block is the legacy shape, the answer of a kit that cannot reach this one, which carries it inline.
# >>> slug_legacy_sh — canonical copy: check-memory-hygiene.sh in the memory-tree kit (byte-identical; gated)
SLUG_LEGACY_ERE='[a-z][A-Za-z]{2,}'
# <<< slug_legacy_sh
case "${1:-}" in
  --print-slug-re|--print-slug-class) exec "$_PY" "$HERE/id_grammar.py" --print "${1#--print-}" "$ROOT" ;;
esac
SLUG_ERE="" SLUG_NOTE=""
read_slug_ere() {
  [ -n "$SLUG_ERE" ] && return 0
  local _out _rc
  _out=$("$_PY" "$HERE/id_grammar.py" --print slug-class "$ROOT" 2>&1); _rc=$?
  _out=${_out//$'\r'/}
  if [ "$_rc" != 0 ] || [ -z "${_out##*$'\n'}" ]; then
    echo "HYGIENE — cannot run: the slug grammar did not derive, id_grammar.py --print slug-class exited $_rc: ${_out##*$'\n'}"
    exit 2
  fi
  SLUG_ERE=${_out##*$'\n'}
  case "$_out" in *$'\n'*) SLUG_NOTE=${_out%$'\n'*} ;; esac
  return 0
}
# THE TWO GRANDFATHER LISTS, read through the ledger factory this kit carries (TOOL-dWitnessedBar-16 S4):
# `legacy-files.txt` and `curation-debt.txt` are ledger populations keyed by `path`, one row per listed
# file, so no line of either is parsed here. ONE python spawn reads both, and an absent list is an empty
# one. A row the factory refuses is listed as its whole text, a path no tree tracks, so the stale-line
# guard of check 5 or 6 names it rather than reading it as unlisted.
_LD=$("$_PY" -I -c '
import sys
sys.path.insert(0, sys.argv[1])
import legacy_ledger as LL
for tag, path in (("L", sys.argv[2]), ("D", sys.argv[3])):
    try:
        rows, bad = LL.read_rows(path, 1)
    except FileNotFoundError:
        continue
    for entry in bad:
        print("%s\t%s" % (tag, LL.render_malformed(entry).replace("\t", " ")))
    for key in rows:
        print("%s\t%s" % (tag, key[0]))' "$HERE" "$M/project/legacy-files.txt" "$M/project/curation-debt.txt" | tr -d '\r'; exit "${PIPESTATUS[0]}") \
  || { echo "HYGIENE — cannot run: the ledger factory did not read legacy-files.txt and curation-debt.txt"; exit 2; }
LEGACY=""; DEBT=""
while IFS=$'\t' read -r _t _l; do
  case "$_t" in
    L) LEGACY="$LEGACY$_l"$'\n'; LEGACY_SET["$_l"]=1 ;;
    D) DEBT="$DEBT$_l"$'\n'; DEBT_SET["$_l"]=1 ;;
  esac
done <<<"$_LD"
LEGACY=${LEGACY%$'\n'}; DEBT=${DEBT%$'\n'}
# CHECK 21'S ONE POPULATION FILTER (TOOL-aRepatriatedFork-32). A record the grandfather registry lists,
# or one dated before RECORD_SERVES_CUTOFF, is exempt from every branch of check 21, not only the
# missing-Serves one: an adopter declaring the cutoff still redded 55 legacy names in branch 4 and two
# reviews in the id branch. Rows are `  <path> — <detail>`. Defined HERE, above the `--list-unbound`
# print mode, which reads the unbound branch through it (TOOL-dWitnessedBar-17 §8 F6).
#
# The legacy half: the registry reaches this population as it reaches check 5, and costs no
# process per row -- `in_legacy` is an array lookup. TOOL-aRepatriatedFork-10 S2.
#
# The cutoff half, S3 of that unit. A project adopting this kit mid-life has landed records that
# predate the Serves grammar; adopter nc measured 549 of them. A cutoff is one value where a
# grandfather list would be 549 rows. THIS NARROWS A POPULATION, which is why the preset block
# refuses a cutoff dated after today: a future date exempts every record and the check reports
# clean over nothing. Blank grades everything, which is what gov does.
extract_graded_rows() {
  local _r21 _p21
  while IFS= read -r _r21; do
    [ -n "$_r21" ] || continue
    _p21=${_r21#"  "}; _p21=${_p21%% *}
    in_legacy "$_p21" || printf '%s\n' "$_r21"
  done | if [ -n "$RECORD_SERVES_CUTOFF" ]; then
    awk -v cut="$RECORD_SERVES_CUTOFF" '
    # the record date is the basename prefix the naming grammar already pins. A row whose
    # name carries no date is KEPT: unparseable is not the same answer as old, and only one
    # of them is an exemption.
    {
      # LEADING SPACES COME OFF FIRST. The row is `  <path> — <detail>`, so cutting at the
      # first space before trimming the indent leaves an EMPTY path and the filter matches
      # nothing -- the cutoff then silently exempts no record while appearing to work.
      p = $0; sub(/^ +/, "", p); sub(/ .*$/, "", p)
      b = p; sub(/^.*\//, "", b)
      if (b ~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-/) {
        d = substr(b, 1, 10)
        if (d < cut) next
      }
      print
    }'
  else
    cat
  fi
}
# --list-unbound — the `unbound-records` seed's measurement (TOOL-dWitnessedBar-17 §8 F6): one
# `<record> TAB 1` row per unbound record check 21 grades, the bindings parse's U rows through the one
# population filter above. It exits before check 1, as every print mode does, and `corpus_ids.py
# --list-unbound` asks for it, so no seed carries a `bash` head. A parse that did not complete prints
# no row and exits 2, so the seed reads unarmed rather than an empty population.
case "${1:-}" in --list-unbound)
  _lu=$("$_PY" "$HERE/gen_build_index.py" --print-bindings 2>&1); _lurc=$?
  if [ "$_lurc" -ne 0 ] || ! printf '%s\n' "$_lu" | grep -q $'^N\t'; then
    echo "memory-hygiene: --list-unbound: gen_build_index.py --print-bindings exited $_lurc without its N row" >&2; exit 2
  fi
  printf '%s\n' "$_lu" | tr -d '\r' | sed -n 's/^U\t\(.*\)$/  \1 — unbound/p' | extract_graded_rows \
    | sed 's/^  \(.*\) — unbound$/\1\t1/'
  exit 0 ;;
esac
# TOOL-aWitnessedCrash-1: the crash witness. Bash 5.3 runs on past some runtime errors under
# `set -u` (an unset map's `${#X[@]}` fails its command and the script continues), so the exit
# status cannot see a check that stopped part-way. This engine's stderr is kept and replayed at
# exit, and the tail reds on any line in bash's runtime-error shape.
_CRASH_LOG=$(mktemp) || { echo "HYGIENE — cannot run: mktemp failed, and the crash witness keeps this engine's stderr in a file"; exit 2; }
exec 4>&2 2>"$_CRASH_LOG"
trap 'exec 2>&4; cat "$_CRASH_LOG" >&2; rm -f "$_CRASH_LOG"' EXIT

# ---- THE SWITCH OVER CHECKS 6 AND 7 (TOOL-dGroundRules-9) ------------------------------------------
# Each of the ten caps below is a row of the policy kit's cap census. ONE python start asks all ten,
# handing in each value this engine holds: `legacy:` where .memory-tree.conf sets the key, `default:`
# where the declaration above stands. The answers REPLACE the ten values, so a `budgets.<cap>` in
# .governance/policy.toml takes the conf's place (one held in both refuses), and each cap's MODE
# decides whether a breach is check 6 or 7 or a `BUDGET WARN` line. The kit is found through this
# kit's own inlined resolver, backlog.py's. No kit, or any refusal, leaves every value as declared and
# every mode `refuse`, as before, and the reason prints once, at the first breach. The curation-debt
# partition is unchanged: it runs over both modes' findings before they are split.
# The answer is split ONCE, with builtins, into CAP_MODE, CAP_RULE and CAP_VALUE, and the conf is
# read once for the ten `legacy:` tests: a substitution per cap cost 50 forks a run (TOOL-dGroundRules-85).
CAP_KEYS="guide-bytes:GUIDE_CAP_BYTES guide-lines:GUIDE_CAP_LINES index-bytes:INDEX_CAP_BYTES index-lines:INDEX_CAP_LINES readme-bytes:BUILD_README_CAP_BYTES readme-lines:BUILD_README_CAP_LINES dossier-bytes:DOSSIER_CAP_BYTES dossier-lines:DOSSIER_CAP_LINES entry-chars:ENTRY_CAP_CHARS readme-entry-chars:BUILD_README_ENTRY_CAP_CHARS"
CAP_NOTE="" CAP_READ=0
declare -A CAP_MODE=() CAP_RULE=() CAP_VALUE=()
read_cap_modes() {
  [ "$CAP_READ" = 1 ] && return 0
  CAP_READ=1
  local _reqs=() _p _how _out _v _l _c _r _set=" " _ifs
  if [ -f "$ROOT/.memory-tree.conf" ]; then
    while IFS= read -r _l || [ -n "$_l" ]; do
      [[ $_l =~ ^[[:space:]]*(export[[:space:]]+)?([A-Za-z_][A-Za-z0-9_]*)= ]] && _set+="${BASH_REMATCH[2]} "
    done < "$ROOT/.memory-tree.conf"
  fi
  for _p in $CAP_KEYS; do
    _how=default
    case "$_set" in *" ${_p#*:} "*) _how=legacy ;; esac
    eval "_reqs+=(\"\${_p%%:*}=\$_how:\${${_p#*:}}\")"
  done
  if _out=$("$_PY" -B -c '
import sys
sys.path.insert(0, sys.argv[1])
import backlog
try:
    kit = backlog.resolve_kit_dir("policy", "budgets.py", sys.argv[1])
except LookupError as e:
    sys.exit(str(e))
sys.path.insert(0, str(kit))
import budgets
sys.exit(budgets.main(["resolve", "--explain", *sys.argv[2:]]))' "$HERE" "${_reqs[@]}" 2>&1); then
    _ifs=$IFS; IFS=$'\n'; set -f
    for _l in $_out; do
      case "$_l" in
        'budgets: '*' · '*) _c=${_l#budgets: }; _r=${_c#* · }; CAP_RULE[${_c%% · *}]=${_r%% · *} ;;
        *$'\t'*)
          _c=${_l%%$'\t'*}; _r=${_l#*$'\t'}; _v=${_r%%$'\t'*}; _r=${_r#*$'\t'}; CAP_MODE[$_c]=${_r%%$'\t'*}; CAP_VALUE[$_c]=$_v ;;
      esac
    done
    set +f; IFS=$_ifs
    for _p in $CAP_KEYS; do
      _v=${CAP_VALUE[${_p%%:*}]-}
      case "$_v" in ''|*[!0-9]*) ;; *) eval "${_p#*:}=\$_v" ;; esac
    done
  else
    CAP_NOTE="HYGIENE — no policy kit answered the size caps, so a breach refuses as before: $(printf '%s\n' "$_out" | grep -v '^budgets: ' | head -n 1)"
  fi
}
# check_cap_findings <check> <findings> — each finding carries `\t<mode>\t<cap>\t<measured>\t<unit>\t<value>`
# after its text: a `warn` one prints as its BUDGET WARN line, and _CAP_REFUSED keeps the rest, each
# naming the rule that refused it where the policy kit answered.
check_cap_findings() {
  local _l _t _mode _cap _n _u _v _r
  _CAP_REFUSED=""
  [ -n "$2" ] || return 0
  while IFS= read -r _l; do
    [ -n "$_l" ] || continue
    IFS=$'\t' read -r _t _mode _cap _n _u _v <<<"$_l"
    _r=${CAP_RULE[$_cap]-}
    if [ "$_mode" = warn ]; then
      printf 'BUDGET WARN — %s · %s · %s %s over %s · %s · check %s\n' "$_cap" "${_t%%[ :]*}" "$_n" "$_u" "$_v" "$_r" "$1"
      # The runner's marker on the next line (TOOL-dWitnessedBar-29 S2), so a passing bar shows it.
      _t=${_t%%[ :]*}; printf 'gate-warn\tsize\t%s\t%s · %s %s over %s\n' "${_t//[$'\t\r\n']/ }" "$_cap" "$_n" "$_u" "$_v"
    else
      _CAP_REFUSED="$_CAP_REFUSED$_t${_r:+ · $_r}"$'\n'
    fi
  done <<<"$2"
  _CAP_REFUSED=${_CAP_REFUSED%$'\n'}
  [ -z "$_CAP_REFUSED" ] || [ -z "$CAP_NOTE" ] || { echo "$CAP_NOTE"; CAP_NOTE=""; }
}
FAMILY_of() { local p; for p in $FAMILIES; do case "$p" in "$1:"*) echo "${p#*:}"; return;; esac; done; }
DISC_ALT=""; for _da in $DISCIPLINES; do DISC_ALT+="${DISC_ALT:+|}$_da"; done                   # the streams enum, for check 12
# THE recording-name tail, in ONE place. A multi-unit build names its sub-specs
# `<date>-spec-<slug>-<seq>-u6-indexed-join.md`, and both check 5's name grammar and check 12's
# selector have to admit that suffix. They were two hand-copied EREs for one grammar and they had
# already diverged — check 12 carried the tail, check 5 did not — so widening check 5's SELECTOR
# without this would have redded 14 conforming files. Interpolated by both; never retyped.
REC_TAIL='(-[a-z0-9][a-z0-9-]*)?'

# A selector that matches NOTHING prints nothing, and nothing is what a passing check prints. The
# 1.5 flatten changed the segment count of several path selectors at once, so each one asserts its
# population is non-empty — but ONLY when the tree demonstrably holds files of that kind. A freshly
# scaffolded repo with no builds yet is a legitimate empty, not a disarmed gate, and a guard that
# cannot tell those apart makes `adopt --scaffold` produce a red tree.
#
# So the guard compares TWO granularities: the PRECONDITION asks "does a file of this kind exist
# anywhere under the memory root?" and the POPULATION asks "does one exist at the exact path this
# check expects?". Equal-and-zero is a young tree. Precondition non-zero with an empty population is
# a mis-segmented selector — the only shape that silently disarms a check — and that is what reds.
# `--staged` is exempt throughout: an empty staged set is the normal case.
POP_MISSING=""
pop_guard() { # check-number · label · population-count · precondition-count
  [ "$STAGED" = 1 ] || [ "$SCOPED" = 1 ] && return 0
  [ "${3:-0}" -gt 0 ] && return 0
  [ "${4:-0}" -gt 0 ] || return 0
  POP_MISSING="${POP_MISSING}    check $1: $2 (but $4 file(s) of that kind exist elsewhere under $M/ — the selector is mis-segmented)"$'\n'
}
# Preconditions, deliberately un-segmented: they ask what KIND of file exists, never where.
# UNDER --staged NONE OF THESE IS READ: pop_guard returns before its fourth argument, so they stay 0
# and no process runs for them (TOOL-aTrimmedHook-2). Every pop_guard call below is skipped there too,
# so its own argument substitutions never start.
PRE_ANYBUILD=0; PRE_RECORD=0; PRE_SPEC=0; PRE_STATUSY=0; PRE_BINDABLE=0; PRE_INDEXY=0; PRE_REGISTRY=0
[ "$STAGED" = 1 ] || PRE_ANYBUILD=$(printf '%s\n' "$FILES" | grep -cE "/builds/" || true)
[ "$STAGED" = 1 ] || PRE_RECORD=$(printf '%s\n' "$FILES" | grep -cE "/builds/.+/.+\.md$" || true)
[ "$STAGED" = 1 ] || PRE_SPEC=$(printf '%s\n' "$FILES" | grep -cE "/[0-9]{4}-[0-9]{2}-[0-9]{2}-spec-[^/]*\.md$" || true)
[ "$STAGED" = 1 ] || PRE_STATUSY=$(printf '%s\n' "$FILES" | grep -cE "(/BACKLOG\.md$|^$M/backlog/)" || true)
# Check 21's precondition. Deliberately NOT anchored to `$M/builds/<slug>/`: a precondition that
# restates its check's own population can never differ from it, so pop_guard would be unreachable
# and the vacuity guard decoration. Un-anchored, a record left at a pre-flatten path counts here and
# not there — which is exactly the mis-segmentation the guard exists to name. Extension-agnostic,
# because one record in the corpus is a shell script.
[ "$STAGED" = 1 ] || PRE_BINDABLE=$(printf '%s\n' "$FILES" | grep -cE "/(build|prompts|reviews)/" || true)
# Check 6's precondition, and until TOOL-dRetiredFork-1 it had NONE — which is why arming that check
# needed a scope item of its own rather than a one-line paste. `pop_guard` returns silently unless
# its FOURTH argument is greater than zero, so an arming with no precondition is decoration.
#
# UN-SEGMENTED, like every sibling above: it asks what KIND of index-class file exists anywhere under
# `$M/`, never where. A precondition that restated check 6's own `INDEX_SET` selector could never
# differ from it, `pop_guard` would be unreachable, and the guard would be the very
# could-not-fail shape it exists to catch — the same reasoning `PRE_BINDABLE` records one comment up.
#
# The KINDS are `index_set`'s members by name: the three memory roots, a ledger / backlog / guides /
# map-features member at any depth, a build's README, STATUS or RETIRED run record, and FOUNDATION.
# The retired form ALONE, tracking the membership split above — a live run-state file is in no
# check's population now, so counting it here would float the floor on a kind nothing grades and
# make `pop_guard` fire at a selector that is behaving exactly as designed.
[ "$STAGED" = 1 ] || PRE_INDEXY=$(printf '%s\n' "$FILES" | grep -cE "/(LIVE|DECISIONS|FOUNDATION|STATUS|README)\.md$|/(ledger|backlog|guides|features)/[^/]+\.md$|/RUN\.[A-Z]+\.[0-9a-f]{8}\.md$" || true)
# CR-stripped + marker-matched fences: only the marker that OPENED a fence closes it (a ~~~ line
# inside a ``` fence is content, not a toggle), and \r is dropped so CRLF worktrees (autocrlf
# smudge read by WSL/Linux bash) compare equal to LF sources.
_unfenced() { awk '
  { sub(/\r$/, "") }
  /^[[:space:]]*(```|~~~)/ {
    m = ($0 ~ /^[[:space:]]*```/) ? "```" : "~~~"
    if (f == "") { f = m; next }
    if (m == f) { f = ""; next }
  }
  f == ""' "$1"; }

declare -A STAGED_SET
# THE NARROWED LISTING (TOOL-aTrimmedHook-2). Under --staged the cost of this file is PROCESSES, not
# bytes: a grep over ten lines costs what one over four thousand does. So the staged set is read ONCE,
# with its status, and FILES becomes the staged paths plus every tracked file in their own build
# folders. STAGED_MD is the tracked listing filtered to the staged set, which keeps git's order, the
# order the old `| LC_ALL=C sort` produced. STAGED_NEW holds the paths whose NAME is new to the tree —
# added, copied or renamed — which is all the name-grammar checks can find wrong in a commit. A staged
# DELETION is graded by nothing here, as before (`--diff-filter=ACMR`). FILES_ALL keeps the whole
# listing for check 10, which resolves an archive's live index across the tree.
STAGED_MD=""; STAGED_NEW=""
# TOOL-aTrimmedHook-6. THE CONF rides the same call and stays out of STAGED_MD: it and the grandfather
# list decide which NAMES pass, so a commit staging either is graded over the whole listing, as before
# the narrowing. `-M` keeps a rename an `R` row for an adopter whose diff.renames is off, and a renamed
# SOURCE that a registry lists arms the stale-line guard below, as a staged list does.
_NAMES_WHOLE=""; _RENAMED_LISTED=""
if [ "$STAGED" = 1 ]; then
  declare -A _SBUILD
  while IFS=$'\t' read -r _st _p1 _p2; do
    [ -n "$_st" ] || continue
    _l=${_p2:-$_p1}
    if [ "$_l" = .memory-tree.conf ]; then _NAMES_WHOLE=1; continue; fi
    case "$_st" in R*) [ -z "${LEGACY_SET[$_p1]+x}${DEBT_SET[$_p1]+x}" ] || _RENAMED_LISTED=1 ;; esac
    STAGED_SET["$_l"]=1
    case "$_st" in A*|C*|R*) STAGED_NEW+="$_l"$'\n' ;; esac
    case "$_l" in "$M"/builds/*/*) _b=${_l#"$M"/builds/}; _SBUILD["${_b%%/*}"]=1 ;; esac
  done <<<"$(git diff --cached --name-status --diff-filter=ACMR -M -- "$M/**" .memory-tree.conf)"
  [ -z "${STAGED_SET[$M/project/legacy-files.txt]+x}" ] || _NAMES_WHOLE=1
  FILES=""
  while IFS= read -r _l; do
    [ -n "$_l" ] || continue
    if [ -n "${STAGED_SET[$_l]+x}" ]; then STAGED_MD+="$_l"$'\n'; FILES+="$_l"$'\n'; continue; fi
    case "$_l" in "$M"/builds/*/*) _b=${_l#"$M"/builds/}; [ -n "${_SBUILD[${_b%%/*}]+x}" ] && FILES+="$_l"$'\n' ;; esac
  done <<<"$FILES_ALL"
  FILES=${FILES%$'\n'}; STAGED_MD=${STAGED_MD%$'\n'}; STAGED_NEW=${STAGED_NEW%$'\n'}
  if [ -n "$_NAMES_WHOLE" ]; then
    FILES=$FILES_ALL
    echo "memory-hygiene: --staged grades the whole tree on this commit — it stages the grandfather list or the conf, which decide which names pass"
  else
    echo "memory-hygiene: --staged grades the staged files and their own build folders, not the whole tree; the push-boundary run grades the whole tree"
  fi
fi
# THE SCOPED SELECTION (TOOL-aTrimmedWait-2): `--spec <path>` or `--build <slug>` beside `--only` fills
# STAGED_SET from its argument instead of the index, and FILES becomes that build's spec folder,
# tracked then untracked, since the spec a writer has not committed is the one it asks about. STAGED
# stays 0, so the `base` resolve arm runs as on the full run; that arm is why this is not `--staged`.
# Check 12's block refuses a path its own selector does not select and an empty graded selection.
if [ "$SCOPED" = 1 ]; then
  [ -n "$SPEC_FORMAT_CUTOFF" ] || { echo "HYGIENE — cannot run: --$SCOPE_KIND grades check 12's selection, and SPEC_FORMAT_CUTOFF is blank, so check 12 grades no spec"; exit 2; }
  if [ "$SCOPE_KIND" = spec ]; then
    case "/$SCOPE_ARG/" in */../*) echo "HYGIENE — cannot run: --spec '$SCOPE_ARG' carries a '..' segment; name the spec by its path from the repository root"; exit 2 ;; esac
    [ -f "$SCOPE_ARG" ] || { echo "HYGIENE — cannot run: --spec '$SCOPE_ARG' names no file"; exit 2; }
    _sb=${SCOPE_ARG#"$M"/builds/}; _sb=${_sb%%/*}
  else
    [[ $SCOPE_ARG =~ ^[A-Za-z][A-Za-z0-9-]*$ ]] || { echo "HYGIENE — cannot run: --build '$SCOPE_ARG' is no build slug: a letter, then letters, digits or dashes"; exit 2; }
    _sb=$SCOPE_ARG
  fi
  FILES=$(git ls-files -- "$M/builds/$_sb/spec/"; git ls-files --others --exclude-standard -- "$M/builds/$_sb/spec/" 2>/dev/null)
  if [ "$SCOPE_KIND" = spec ]; then
    STAGED_SET["$SCOPE_ARG"]=1
  else
    while IFS= read -r _l; do [ -z "$_l" ] || STAGED_SET["$_l"]=1; done < <(printf '%s\n' "$FILES")
  fi
fi
in_scope() { [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && return 0; [ -n "${STAGED_SET[$1]+x}" ]; }   # zero-fork (see LEGACY_SET)

# CHECKS 1, 3, 4 AND 5 GRADE PATH NAMES (TOOL-aTrimmedHook-2). A commit makes one wrong by staging a NEW
# name, or by staging what decides which names pass: the grandfather list or the conf, which grade the
# whole listing instead (TOOL-aTrimmedHook-6). Otherwise they are skipped under --staged, and say so.
NAMES_GRADED=1
if [ "$STAGED" = 1 ] && [ -z "$STAGED_NEW" ] && [ -z "$_NAMES_WHOLE" ]; then
  NAMES_GRADED=0
  echo "memory-hygiene: checks 1, 3, 4 and 5 grade path names, and this commit stages no new name; the push-boundary run grades them"
fi

if check_selected 1; then
# 1 — prompt placement: prompt-kind files only under builds/*/prompts/ or archive/.
if [ "$NAMES_GRADED" = 1 ]; then
c1=$(printf '%s\n' "$FILES" \
  | grep -E '(\.prompt\.md|\.build-prompt\.md|-prompt\.md|/[0-9]{4}-[0-9]{2}-[0-9]{2}-prompt-[A-Za-z0-9-]+-[0-9]+\.md)$' \
  | grep -vE '/(builds/[^/]+/prompts/|archive/)' || true)
[ -n "$c1" ] && fail 1 "prompt-kind files outside builds/*/prompts/ or archive/:
$c1"
fi

fi

if check_selected 2; then
# 2 — link integrity (exempt DECISIONS.md / decisions/ / archive/ and legacy-listed recording files).
# LIVE.md and the ledger shards are NOT exempt: their rows link to build READMEs, and a link that
# stops resolving is precisely the drift the generated index exists to prevent.
# Under --staged the same filter is applied to STAGED_MD in the shell: the selection the two greps
# produced, with no process (TOOL-aTrimmedHook-2).
if [ "$STAGED" = 1 ]; then
  scan2=""
  while IFS= read -r _l; do
    case "$_l" in *.md) ;; *) continue ;; esac
    case "$_l" in */DECISIONS.md|*/decisions/*|*/archive/*) continue ;; esac
    scan2+="$_l"$'\n'
  done <<<"$STAGED_MD"
  scan2=${scan2%$'\n'}
else
  scan2=$(printf '%s\n' "$FILES" | grep -E '\.md$' | grep -vE '/(DECISIONS\.md$|decisions/|archive/)')
fi
# Drop grandfathered files first (fork-free), then extract every candidate link in ONE awk pass over
# all remaining files — was `_unfenced | grep -oE | sed -E` PER FILE (3 forks × N files; the single
# biggest cost on a large adopter tree — upstream adopter ic ARCH-aFencedNamespace-3). The awk inlines
# _unfenced's exact semantics (CR strip + marker-matched fences, state reset per file) and the
# grep+sed link shape INCLUDING the sed fall-through (an anchor-only `](#x.md)` stays as-is).
scan2f=""
while IFS= read -r f; do
  [ -n "$f" ] || continue
  in_legacy "$f" && continue
  scan2f+="$f"$'\n'
done <<<"$scan2"
broken=$(awk '
  { f = $0; if (f == "") next
    fence = ""
    while ((getline line < f) > 0) {
      sub(/\r$/, "", line)
      if (line ~ /^[[:space:]]*(```|~~~)/) {
        m = (line ~ /^[[:space:]]*```/) ? "```" : "~~~"
        if (fence == "") { fence = m; continue }
        if (m == fence) { fence = ""; continue }
      }
      if (fence != "") continue
      while (match(line, /\]\([^)]+\.md[^)]*\)/)) {
        mm   = substr(line, RSTART, RLENGTH)
        rest = substr(line, RSTART + RLENGTH)
        t = mm
        if (match(t, /^\]\([^)#]+/)) t = substr(t, 3, RLENGTH - 2)
        print f "\t" t
        line = rest
      }
    }
    close(f)
  }' <<<"$scan2f" | while IFS=$'\t' read -r f t; do
    case "$t" in http*|/*) continue;; esac
    d=${f%/*}                   # fork-free dirname — every path here starts "$M/", so it has a /
    [ -f "$d/$t" ] || echo "$f -> $t (MISSING)"
  done)
[ -n "$broken" ] && fail 2 "broken relative .md links:
$broken"

fi

if check_selected 3; then
# 3 — structure lint (depth-2; decisions/ guides/ archive/ contents opaque).
# FLAT (1.5): the root holds the four index files, one append-only DECISIONS.md, and the fixed
# directory set. There is no discipline directory to descend into; `builds/` holds one folder per
# slug and `backlog/` holds one shard per FAMILY.
if [ "$NAMES_GRADED" = 1 ]; then
root1=$(printf '%s\n' "$FILES" | awk -F/ '{ if (NF==2) print "F:"$2; else print "D:"$2 }' | LC_ALL=C sort -u)
bad3=$(printf '%s\n' "$root1" | grep . | while IFS= read -r e; do case "$e" in
  F:README.md|F:HYGIENE.md|F:TEMPLATE-SPEC.md|F:DECISIONS.md|F:LIVE.md) ;;
  D:project|D:builds|D:backlog|D:decisions|D:guides|D:archive|D:ledger|D:gotchas|D:views) ;;
  D:*) d="${e#D:}"; [ "$d" = "$MAP_SUB" ] || echo "$M/$d";;
  *) echo "$M/${e#*:}";; esac; done)
# backlog/ holds ONLY <FAMILY>.md, one shard per declared family — a stray name there is a backlog
# nobody's status-vocabulary check will ever read.
b3b=$(printf '%s\n' "$FILES" | grep -E "^$M/backlog/" | awk -F/ -v m="$M" -v fam="$FAM_ALT" '
  { if (NF != 3) { print m "/backlog/" $3 " (nested)"; next }
    if ($3 !~ "^(" fam ")\\.md$") print m "/backlog/" $3 }' | LC_ALL=C sort -u)
# builds/ holds ONLY directories.
b3c=$(printf '%s\n' "$FILES" | grep -E "^$M/builds/" | awk -F/ -v m="$M" '
  NF == 3 { print m "/builds/" $3 " (file at the builds root — a build is a FOLDER)" }' | LC_ALL=C sort -u)
bad3=$(printf '%s\n%s\n%s\n' "$bad3" "$b3b" "$b3c")
# project/ holds the gate's OWN waiver registries and nothing else (aMendedLedger U3). The session
# machinery it used to also hold — MEMORY.md, IN-FLIGHT.md, in-flight/, journal/, project/README.md —
# is retired, and the `F:*.md` catch-all goes with it: a directory defined as six named files cannot
# also admit any `.md` anyone drops in. Nothing scaffolds those names any more either, so an
# admitted-but-never-written entry would be a third answer to a question this list is closing.
p1=$(printf '%s\n' "$FILES" | grep "^$M/project/" | awk -F/ '{ if (NF==3) print "F:"$3; else print "D:"$3 }' | LC_ALL=C sort -u)
# The precondition is deliberately UN-SEGMENTED (see pop_guard): `project/` is drained of session
# machinery, not emptied — the registries stay — so the population is non-zero on a real tree and 0
# only when the path expression is mis-segmented, which is the one shape that silently disarms this
# sub-lint. A tree with no `.txt` anywhere is a young tree and stays silent.
[ "$STAGED" = 1 ] || PRE_REGISTRY=$(printf '%s\n' "$FILES" | grep -cE '\.txt$')
[ "$STAGED" = 1 ] || pop_guard 3 "no registry under $M/project/" \
  "$(printf '%s\n' "$FILES" | grep -cE "^$M/project/[^/]+\.txt$")" "$PRE_REGISTRY"
bp=$(printf '%s\n' "$p1" | grep . | while IFS= read -r e; do case "$e" in
  F:legacy-files.txt|F:curation-debt.txt) ;;
  F:id-orphan-waiver.txt|F:corpus-path-unresolved.txt|F:unarmed-branches.txt) ;;
  F:method-carriers.txt|F:testsuite-count-waivers.txt) ;;
  F:trace-waiver.txt) ;;
  # TOOL-dFramedEntrypoint-3 - the build-README contract registry. Same shape as
  # method-carriers.txt above: a declared population asserted in both directions by a script
  # other than this one.
  F:spec-token-waivers.txt|F:readme-contract.txt) ;;
  F:stale-header-waiver.txt) ;;
  # TOOL-dDerivedDocket-9 — check 26's pinned transition registry. APPEND-ONLY: a transition in
  # history is permanent, so its row is too, and an unlisted transition is COUNTED rather than
  # refused, because a merge cannot list its own sha.
  F:transition-audit.txt) ;;
  # THE gate-lint REGISTRY, named here because a KIT SHIPS IT. Its kit.toml resolves the seed to
  # `{memory_root}/project/substitution-fed-loops.txt` at EVERY target, so every adopter receives a
  # file this check refused — measured at two, where it blocked the whole update at the pre-commit
  # hook. Gov's own tree passed only because gov had put the name in its LOCAL
  # `PROJECT_REGISTRY_EXTRA`, which is the escape for a registry a PROJECT adds; using it for a
  # kit-shipped one hides the defect at the one repo positioned to notice it.
  F:substitution-fed-loops.txt) ;;
  # The same class: the unattended kit's pass-order checker reads this registry at its DEFAULT path
  # under <M>/project/, so an adopter of that kit owns the file whether or not it lists it in
  # PROJECT_REGISTRY_EXTRA. TOOL-aRepatriatedFork-10 S4.
  F:pass-order-waiver.txt) ;;
  # The same class: the playbook kit's positional check reads its list at this DEFAULT path under
  # <M>/project/ and reds it absent, so the kit's write mode writes it empty at every target
  # (PLAY-dOrderedCharter-72).
  F:positional-refs.txt) ;;
  # The same class again: the roles kit's catalogue checker reads the owner's stand-in waivers at
  # this DEFAULT path under <M>/project/ (TOOL-aOrientedCast-19 S5).
  F:role-stand-in-waiver.txt) ;;
  # The same class: the roles kit ships this one too. Its catalogue checker's R16 reads the work-order
  # legacy population at this DEFAULT path under <M>/project/, and its adopter seeds it there once,
  # absent-only, at every target (TOOL-dBoundRoles-17 S6).
  F:work-order-legacy.txt) ;;
  # The same class: this kit's two record censuses read their keep rows at this DEFAULT path, at every
  # adopter that keeps a hit in its build folders (TOOL-dTotalRecall-70 S12, TOOL-bQuiltedLantern-3).
  F:census-kept-paths.txt) ;;
  # The same class: the drift-audit kit's populations, its pins and its baselines, which its
  # `[[upgrade]]` steps write at this DEFAULT path at every adopter (TOOL-dWitnessedBar-16 S14).
  F:drift-pins.txt|F:drift-baselines.txt) ;;
  # The same class: this kit's `conf-scalar-pins` ledger, which its adopter seeds at this path at
  # `--scaffold` and at every update's `--seed-pins` (TOOL-dWitnessedBar-46 S4), and the landed commits its
  # routed-commits leg files, which `regen.py --write` writes at every adopter (TOOL-aLapsedWaiver-3 S6).
  F:conf-scalar-pins.txt|F:routed-debt.txt) ;;
  # The same class: the memory-tree and codebase-map kits' keyed pin populations and the date
  # cutoffs, which their adopter seeds at these paths (TOOL-dWitnessedBar-17 S7). The two unseeded
  # homes, `live-rows.txt` and `severity-unlabelled.txt`, are never written while their seed is
  # empty, so the unit giving either a seed adds its name here. The annotations legacy and the long comment
  # blocks are this kit's too, seeded through its `[[ledger]]` tables (TOOL-dLinkedLibrary-11 S5).
  F:row-duplicates.txt|F:unbound-records.txt|F:dossier-decisions-empty.txt|F:date-cutoffs.txt|F:annotation-resolve-legacy.txt|F:untouched-long-blocks.txt) ;;
  # The same class: the gate-lint kit's portability ledgers, which its `[[ledger]]` tables register and its
  # seed writes at these paths at every adopter (TOOL-dWitnessedBar-24 S13), named here and not in a
  # project's PROJECT_REGISTRY_EXTRA, the rule TOOL-dWitnessedBar-17 S7 follows (TOOL-dWitnessedBar-51 S13).
  F:encoding-stdout-sites.txt|F:encoding-js-sites.txt|F:path-literal-sites.txt|F:quoting-sites.txt) ;;
  F:shell-role.txt) ;;
  # The same class: the playbook-render kit's code purposes, its slots and its pending population, which
  # its `code_enrich.py` writes at these paths at every adopter carrying it (TOOL-dLinkedLibrary-15 S6).
  F:code-purposes.tsv|F:code-purpose-pending.txt) ;;
  # S2 — PROJECT_REGISTRY_EXTRA. A project may ADD registries under <M>/project/ without
  # forking this whitelist, which is what adopter nc carved this file out to do.
  #
  # PLACED LAST ON PURPOSE. The first cut put this case ABOVE the named ones, where `F:*`
  # matched every one of them and accepted it — check 3 stopped grading anything under
  # project/ and still reported clean. A widening case has to sit where it can only widen.
  #
  # A NON-MATCH FALLS THROUGH TO THE SAME REFUSAL the catch-all gives, spelled here rather
  # than reached by omission: a case that ends in `;;` accepts, and accepting is the one
  # thing this branch must not do by accident.
  F:*)
    # THE CASE SUBJECT IS `$e`. `bp` is the variable this whole substitution is being ASSIGNED
    # to, so it is unset in here -- and under `set -u` reading it killed the subshell, which
    # emptied check 3 output entirely and reported a clean tree. Measured twice: this key
    # disabled check 3 in two different ways before it widened it in the intended one.
    _pok=0
    for _px in $PROJECT_REGISTRY_EXTRA; do
      if [ "$e" = "F:$_px" ]; then _pok=1; break; fi
    done
    if [ "$_pok" != 1 ]; then echo "$M/project/${e#*:}"; fi
    ;;
  *) echo "$M/project/${e#*:}";; esac; done)
bm=""
if [ -n "$MAP_SUB" ]; then
  m1=$(printf '%s\n' "$FILES" | grep "^$M/$MAP_SUB/" | awk -F/ '{ if (NF==3) print "F:"$3; else print "D:"$3 }' | LC_ALL=C sort -u)
  bm=$(printf '%s\n' "$m1" | grep . | while IFS= read -r e; do case "$e" in
    F:README.md|F:FOUNDATION.md|F:baseline.txt|F:affordance-exempt.txt|D:features|D:generated|D:conventions) ;;
    *) echo "$M/$MAP_SUB/${e#*:}";; esac; done)
fi
bad3=$(printf '%s\n%s\n%s\n' "$bad3" "$bp" "$bm" | grep . || true)
[ -n "$bad3" ] && fail 3 "unexpected entries (structure):
$bad3"
fi

fi

if check_selected 4; then
# 4 — build-folder naming + internal shape.
# FLAT (1.5): ONE population, `<M>/builds/<slug>/`. The date prefix and the FAMILY prefix are gone
# with the discipline directory — a folder is named for its slug and nothing else, so there is no
# FAMILY↔discipline pairing left to assert here. A recording filename MAY carry a FAMILY qualifier
# (`<date>-<kind>-<FAMILY>-<slug>-<seq>.md`), which is how one slug shared by two families survives
# the merge into a single folder; the alternation is the CLOSED one from FAMILIES, never `[A-Z]+`.
#
# A RETIRED run-state file (2.18) joins it as a GRAMMAR rather than a literal — `RUN.<PHASE>.<8 hex>.md`,
# where the hex is the retired record's own blob hash. A build gets more than one unattended run by
# ROTATING the finished record to that name, so the family is unbounded and cannot be whitelisted by
# equality the way the three below are. It alone carries check 6's caps and check 7's prose
# exemption: an archived record is the same document frozen, and a frozen size is a finished fact.
#
# RUN.md (2.3) is the THIRD whitelisted root file: the run-state file an unattended run writes, which
# needs a name a resuming session can compute without knowing when the run started. A dated recording
# under build/ is legal today and has no stable resume target, which is why the name is fixed here
# rather than left to the recording grammar. This reservation — `RUN.md` at a build root is the
# run-state file or it is a check-4 finding — is what lets index_set() exempt the LIVE record BY
# CLASS rather than by filename (TOOL-cMendedVintage-13). It is therefore in NO size check, and it
# deliberately does not join check 8 either, whose seven-token status vocabulary cannot express the
# run phases — the unattended leg owns validating those.
if [ "$NAMES_GRADED" = 1 ]; then
BUILD_N=$(printf '%s\n' "$FILES" | awk -F/ -v m="$M" '$0 ~ "^" m "/builds/" && NF > 3 { print $3 }' | LC_ALL=C sort -u | grep -c .)
[ "$STAGED" = 1 ] || pop_guard 4 "no build folder under $M/builds/" "$BUILD_N" "$PRE_ANYBUILD"
# S4 — CHECK 4 CONSULTS THE GRANDFATHER REGISTRY, which check 5 has read at its `in_legacy`
# line all along. A build root listed in legacy-files.txt was grandfathered by one check and
# graded by the other, so a project with a pre-governance folder name had to carve out this
# whole file to keep its own bar green. One registry, both checks — and it needs no new key.
#
# Passed as ONE binding and split in BEGIN rather than filtered by a shell loop: check 4 runs
# over every tracked file under builds/, and a per-file `in_legacy` call would trade one awk
# for thousands of subshells.
read_slug_ere
bad4=$(printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/" \
  | LC_ALL=C awk -F/ -v m="$M" -v famalt="$FAM_ALT" -v slugre="^($SLUG_ERE)$" -v slug="$SLUG_ERE" -v legacy="$LEGACY" -v bmode="$BMODE" '
      BEGIN {
        n_m = split(m, _seg, "/"); fidx = n_m + 2    # <m>/builds/<folder>
        # The slug pattern is BUILD_SLUG_RE of the slug grammar (TOOL-dTotalRecall-5 S6), the union of
        # every grammar a build was minted under, derived by the module and never blank.
        vre = slugre
        _nleg = split(legacy, _lg, "\\n")
        for (_i = 1; _i <= _nleg; _i++) if (_lg[_i] != "") LEG[_lg[_i]] = 1
        rre = "^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-(prompt|spec|build|review)-((" famalt ")-)?(" slug ")-[0-9]+\\.md$"
        # An ARCHIVED run-state file (2.18). A GRAMMAR, because the whitelist above it is string
        # equality and a family of names cannot be spelled that way. SHAPE, not vocabulary: a phase
        # token and a content hash. `RUN\\..*\\.md` would admit `RUN.notes.md` and `RUN.md.bak` at
        # every build root forever with no waiver registry and no ratchet;
        # `RUN\\.(LANDED|ABORTED)\\.` would hard-code the unattended kit`s PHASES_TERMINAL into this
        # engine. The unattended leg owns the vocabulary — it reds on an archived record whose phase
        # is not terminal — and this gate owns the folder grammar.
        arre = "^RUN\\.[A-Z]+\\.[0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]\\.md$"
      }
      function flush(   n,i,j,k,keys,tmp,type,name) {
        if (folder=="") return
        if (folder !~ vre) {
          if (!((m "/builds/" folder) in LEG))
            print m "/builds/" folder " (bad folder name — expected the slug alone, no date and no FAMILY prefix)"
          folder=""; delete ent; return }
        n=0; for (k in ent) keys[++n]=k
        for (i=2;i<=n;i++){ tmp=keys[i]; j=i-1; while(j>=1 && keys[j]>tmp){keys[j+1]=keys[j];j--} keys[j+1]=tmp }
        for (i=1;i<=n;i++){ k=keys[i]; type=substr(k,1,1); name=substr(k,3)
          if (k=="F:README.md"||k=="F:RUN.md"||k=="D:prompts"||k=="D:spec"||k=="D:build"||k=="D:reviews") continue
          # A build`s own BACKLOG.md, admitted ONLY under the `builds` layout. Conditional and not
          # unconditional: under `shards` an ask lives in the family shard, so a BACKLOG.md at a
          # build root is a stray file and naming it is this check`s job. A folder holding nothing
          # ELSE is legal here too — a build whose only content is a filed ask is a FILING HOME, and
          # nothing in this loop demands a README.
          if (bmode=="builds" && k=="F:BACKLOG.md") continue
          if (type=="F" && name ~ arre) continue
          # The ENTRY consults the registry exactly as the folder branch above does: a grandfathered
          # build-root FILE (a pre-governance status file, say) used to red here while its folder-name
          # twin passed. TOOL-aRepatriatedFork-10 S1.
          if ((m "/builds/" folder "/" name) in LEG) continue
          if (type=="F"){ if (name !~ rre) print m "/builds/" folder "/" name }
          else print m "/builds/" folder "/" name }
        folder=""; delete ent
      }
      { if ($fidx!=folder){ flush(); folder=$fidx }
        if (NF==fidx+1) ent["F:" $(fidx+1)]=1; else ent["D:" $(fidx+1)]=1 }
      END { flush() }')
bad4=$(printf '%s\n' "$bad4" | grep . || true)
[ -n "$bad4" ] && fail 4 "build-folder naming/shape:
$bad4"
[ -n "$bad4" ] && [ -n "$SLUG_NOTE" ] && { echo "$SLUG_NOTE"; SLUG_NOTE=""; }
fi


fi

if check_selected 5; then
# 5 — recording-file naming (grandfather: legacy-files.txt).
# The optional `-<FAMILY>-` qualifier is the CLOSED alternation from FAMILIES. A generic `[A-Z]+`
# would admit a family that does not exist and make the rejection arm vacuous.
# ANY DEPTH under the four subfolders. A file one level deeper used to be governed by nothing: check
# 5 saw only direct children, and check 12's population is files that already match the dated name,
# so a free-named nested file was outside both by construction.
if [ "$NAMES_GRADED" = 1 ]; then
c5_sel=$(printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/(prompts|spec|build|reviews)/(.+/)?[^/]+\.md$" || true)
[ "$STAGED" = 1 ] || pop_guard 5 "no recording file under $M/builds/*/{prompts,spec,build,reviews}/" \
  "$(printf '%s\n' "$c5_sel" | grep -c . || true)" "$PRE_RECORD"
read_slug_ere
bad5=$(printf '%s\n' "$c5_sel" | grep . | while IFS= read -r f; do
  in_legacy "$f" && continue
  # Fork-free basename + SUBFOLDER extraction (was basename + awk + grep = 3 forks per recording file).
  # The kind comes from the subfolder — the first segment after the build slug — NOT from the file's
  # immediate parent: `spec/units/x.md` is a spec, and `units` is not a kind.
  base=${f##*/}; rest=${f#"$M"/builds/}; rest=${rest#*/}; sub=${rest%%/*}
  case "$sub" in prompts) kind=prompt;; spec) kind=spec;; build) kind=build;; reviews) kind=review;; esac
  [[ $base =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}-$kind-(($FAM_ALT)-)?($SLUG_ERE)-[0-9]+$REC_TAIL\.md$ ]] || echo "$f"
done)
# The DEPTH is not the problem, and the message says so on a CONTINUATION line — the first line is
# this branch's check-arms signature and its arm sits exactly at the armed floor with no slack.
[ -n "$bad5" ] && fail 5 "recording-file names not matching YYYY-MM-DD-<kind>[-<FAMILY>]-<slug>-<seq>.md (and not grandfathered):
  (nesting is fine — a sub-folder under spec/ groups a multi-unit build; the NAME is what is wrong)
$bad5"
fi

fi

# index set for checks 6/7
index_set() {
  { echo "$M/README.md"; echo "$M/LIVE.md"; echo "$M/DECISIONS.md"
    printf '%s
' "$FILES" | grep -E "^$M/ledger/[^/]+\.md$"
    if [ -n "$MAP_SUB" ]; then
      echo "$M/$MAP_SUB/README.md"; echo "$M/$MAP_SUB/FOUNDATION.md"
      printf '%s\n' "$FILES" | grep -E "^$M/$MAP_SUB/features/[^/]+\.md$"   # dossiers: size caps, entry-budget exempt
    fi
    # WHERE THE ASKS ARE. Under `shards` the family shard is the authored row document and carries
    # the index cap. Under `builds` the file at that path is a GENERATED family view — re-rendered,
    # never reconciled — so capping it would put a hard ceiling on the number of live asks a family
    # may hold, which is the option owner ruling D3 refused; the per-build `BACKLOG.md` takes its
    # place in the population. The views do not leave the engine: check 7 still grades their entry
    # width, through VIEW_SET below.
    if [ "$BMODE" = builds ]; then
      printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/BACKLOG\.md$"
    else
      printf '%s\n' "$FILES" | grep -E "^$M/backlog/[^/]+\.md$"
    fi
    printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/STATUS\.md$"
    # A BUILD README is ROWS, not prose — TOOL-aWidenedGuide-1 split the cap by CLASS on exactly that
    # distinction, and after the generated surface landed this file is four rendered regions plus one
    # bounded authored block. It carries its OWN tier below (BUILD_README_CAP_*, plus check 7's
    # chars) rather than the row-document tier, which was measured against a corpus in which these
    # files were not members at all. The numbers live at the top of this file, declared once.
    printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/README\.md$"
    # A RETIRED run-state record (2.18) ONLY — the LIVE one is exempt BY CLASS (TOOL-cMendedVintage-13).
    # A live record is APPEND-ONLY BY CONSTRUCTION: the driver writes a row per dispatch, brief,
    # park, rescope and phase and the protocol removes none, so a long enough run always reds. The
    # comment here used to claim the protocol spills the oldest parked entries into the build's own
    # build/ folder before the cap is reached. It does not, and no verb in the driver does — the
    # first 36-unit run went over with nothing able to bring it back. The remedy this check names is
    # unreachable too: rotation retires a record only once it is TERMINAL, and the driver reads the
    # live one on every verb, so a cap on it is a bound with no compliant state.
    #
    # THE CLASS IS THE NAME, and the name is a RESERVED SLOT rather than a spelling: check 4
    # whitelists exactly `README.md` and `RUN.md` at a build root and reds every other free name
    # there, so no document but the run-state file can hold it. That reservation is what makes this
    # a class test and not a filename test. Retirement is a RENAME, so the two forms partition the
    # class exactly, and the frozen half keeps the cap: nothing appends to it, its size is a
    # finished fact, and the split below is the only thing that still bounds this family at all.
    printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/RUN\.[A-Z]+\.[0-9a-f]{8}\.md$"
    # A GUIDE is mandatory reading — the charter points a session at it — so it carries the same
    # byte/line cap as an index. Check 16 says the same thing from the other side: a charter-cited
    # file under no cap is a read budget nobody watches. Entry-budget exempt: a guide is prose.
    printf '%s\n' "$FILES" | grep -E "^$M/guides/[^/]+\.md$"
  } | while IFS= read -r f; do [ -f "$f" ] && echo "$f"; done
}
# UNDER --staged checks 6 and 7 read only the staged members of these sets, so when no staged path is
# of an index KIND the selection is empty and neither set is built (TOOL-aTrimmedHook-2). The kinds are
# index_set's own, widened rather than narrowed: a near miss only costs the build. A LIVE `RUN.md` is
# not one of them, exactly as index_set exempts it by class; a RETIRED `RUN.<PHASE>.<hex>.md` is.
_IDX_STAGED=1
if [ "$STAGED" = 1 ]; then
  _IDX_STAGED=0
  while IFS= read -r _l; do
    case "$_l" in
      "$M"/README.md|"$M"/LIVE.md|"$M"/DECISIONS.md|"$M"/ledger/*|"$M"/backlog/*|"$M"/guides/*|"$M"/builds/*/BACKLOG.md|"$M"/builds/*/README.md|"$M"/builds/*/RUN.[A-Z]*.md) _IDX_STAGED=1; break ;;
    esac
    if [ -n "$MAP_SUB" ]; then case "$_l" in "$M/$MAP_SUB"/*) _IDX_STAGED=1; break ;; esac; fi
  done <<<"$STAGED_MD"
fi
INDEX_SET=""
[ "$_IDX_STAGED" = 1 ] && INDEX_SET=$(index_set)   # compute ONCE; checks 6 and 7 both read it (was recomputed per check)
# THE FAMILY VIEWS, and they exist only under `builds`. Check 7's population used to be DERIVED from
# check 6's by subtracting the exemptions; under `builds` the two sets differ by these files, so the
# derivation becomes check 6's set PLUS this one, minus the exemptions. One expression per mode and
# no second spelling of the base selector — the `ex7` rule recorded below.
VIEW_SET=""
[ "$_IDX_STAGED" = 1 ] && [ "$BMODE" = builds ] && VIEW_SET=$(printf '%s\n' "$FILES" | grep -E "^$M/backlog/[^/]+\.md$" \
  | while IFS= read -r f; do [ -f "$f" ] && echo "$f"; done)
case "${1:-}" in --print-index-set) printf '%s\n' "$INDEX_SET"; exit 0 ;; esac   # see the PRINT MODES note above
# THE HAND-DOWN SNAPSHOT, taken HERE and not at the launch: checks 6 onward also call `fail`, so the
# launch site's `status` no longer answers "did checks 1 to 5 fail". When an unscoped, unstaged run's
# checks 1 to 5 recorded none, the print mode would answer exactly this INDEX_SET, so check 16 is
# handed it on stdin instead of re-running this prologue; otherwise corpus_ids asks as before and its
# "answered with findings" refusal still fires (TOOL-aHastenedSweep-3).
_IXH=""; [ "$STAGED" = 0 ] && [ -z "$ONLY" ] && [ "$status" = 0 ] && _IXH=1   # TOOL-aHastenedSweep-3

if check_selected 6 7 8; then
# 6 — index size caps (grandfather: curation-debt.txt).
# Batched wc: one `wc -c` + one `wc -l` over the whole selected set (was 2 forks PER index file).
# Findings emit in index_set order (the -l stream's arg order); multi-file wc `total` lines are
# skipped by name; `+0` coerces the counts.
# An empty set selects nothing, so the pipeline starts only on input (TOOL-aTrimmedHook-2).
sel6=""
[ -z "$INDEX_SET" ] || sel6=$(printf '%s\n' "$INDEX_SET" | while IFS= read -r f; do in_scope "$f" || continue; printf '%s\n' "$f"; done)
bad6=""
if [ -n "$sel6" ]; then
  cbytes=$(printf '%s\n' "$sel6" | xargs -r wc -c)
  clines=$(printf '%s\n' "$sel6" | xargs -r wc -l)
  # PER-CLASS CAPS. FOUR classes, and the numbers are DECLARED at the top of this file and overridable
  # per project — the value that suits one corpus is not the value that suits another.
  #
  # A guide is prose the charter points a session at and reads end to end; for it a line limit is a
  # PROXY for the byte cap beside it. There is no SECOND, SUMMED budget over the read path any more —
  # TOOL-dSpentCeiling-1 retired it, having measured that these per-class caps were always the real
  # bound and the sum was a second one over an already-bounded population. Every other class is a row set, and for a row set
  # the line count was never the bound that bound: at check 7's declared entry budget a 250-line row
  # document may hold 75,000 B, so the byte figure decided every real case and the line figure needed
  # rows averaging under 82 B. Measured over this corpus's backlog rows: 253.7 B.
  #
  # A LINE CAP OF 0 MEANS NO INDEPENDENT LINE CAP for the class. That is how a project retires the line
  # axis for its row documents, and this repo has: `TOOL-aRelaxedShard-1` sets `INDEX_CAP_LINES=0` in
  # `.memory-tree.conf` after the owner ratified it, reversing the refusal `TOOL-aWidenedGuide-1`
  # recorded. It was a DECISION and not a tidy-up: measured over the 29-member index class, 22 sat below
  # the 81.92 B/line break-even and were line-bound FIRST, every codebase-map dossier among them. Which
  # is why a dossier is its own class here rather than inheriting a relaxed index cap — check 6 is the
  # only size gate it has, and its remedy is a SPLIT rather than a rotation.
  #
  # The shipped ratio between the classes is stated as an allowance, not an arithmetic identity: a
  # project that moves one key and not another changes it.
  #
  # A BUILD README IS PRICED BY ITS AUTHORED BYTES (TOOL-aMendedFleet-84): its `wc -c` figure less
  # every line from a `<!-- gen:build-index -->`, `<!-- gen:build-coverage -->`,
  # `<!-- gen:build-order -->` or `<!-- gen:build-edges -->` marker through its matching close,
  # markers and newlines included, and less the front matter's one `ids:` line. Those bytes are
  # rendered from the specs at about 308 per unit, so pricing them made the cap a bound on the roster
  # rather than on what anyone wrote; the coverage pair joined at TOOL-dTrueNorth-3. A
  # nested pair (`gen:build-units` inside the index region) is counted once; a marker is column-0
  # equality after one trailing CR, the generator's own reading. A README whose pairs do not balance
  # prints -1 here and is priced WHOLE, which fails safe. NOT CHECKED HERE: that a region's bytes
  # really are generated. Check 9 re-renders the four registered regions and byte-compares them, so
  # prose cannot hide inside one; a pair under any other name is priced as authored. LC_ALL=C makes
  # `length` count bytes on every node.
  gen6=$(printf '%s\n' "$sel6" | while IFS= read -r f; do case "$f" in "$M"/builds/*/README.md) printf '%s\n' "$f" ;; esac; done \
    | LC_ALL=C xargs -r awk '
    function flush() { if (f != "") { v = (bad || d != 0) ? -1 : s; print v, f } }
    FNR==1 { flush(); f=FILENAME; d=0; s=0; fm=0; bad=0 }
    { x=$0; sub(/\r$/, "", x) }
    FNR==1 && x=="---" { fm=1; next }
    fm==1 && x=="---" { fm=2; next }
    fm==1 && x ~ /^ids:/ { s += length($0)+1; next }
    x=="<!-- gen:build-index -->" || x=="<!-- gen:build-coverage -->" || x=="<!-- gen:build-order -->" || x=="<!-- gen:build-edges -->" { d++ }
    d>0 { s += length($0)+1 }
    x=="<!-- /gen:build-index -->" || x=="<!-- /gen:build-coverage -->" || x=="<!-- /gen:build-order -->" || x=="<!-- /gen:build-edges -->" { d--; if (d<0) bad=1 }
    END { flush() }')
  # The switch's answers (TOOL-dGroundRules-9): the ten values, and one mode per class and axis.
  read_cap_modes
  bad6=$(awk -v gp="$M/guides/" -v bp="$M/builds/"           -v icb="$INDEX_CAP_BYTES" -v icl="$INDEX_CAP_LINES"           -v gcb="$GUIDE_CAP_BYTES" -v gcl="$GUIDE_CAP_LINES"           -v rcb="$BUILD_README_CAP_BYTES" -v rcl="$BUILD_README_CAP_LINES"           -v dcb="$DOSSIER_CAP_BYTES" -v dcl="$DOSSIER_CAP_LINES"           -v dp="${MAP_SUB:+$M/$MAP_SUB/features/}" \
    -v modes="index-bytes=${CAP_MODE[index-bytes]:-refuse} index-lines=${CAP_MODE[index-lines]:-refuse} guide-bytes=${CAP_MODE[guide-bytes]:-refuse} guide-lines=${CAP_MODE[guide-lines]:-refuse} readme-bytes=${CAP_MODE[readme-bytes]:-refuse} readme-lines=${CAP_MODE[readme-lines]:-refuse} dossier-bytes=${CAP_MODE[dossier-bytes]:-refuse} dossier-lines=${CAP_MODE[dossier-lines]:-refuse}" '
    BEGIN { nm = split(modes, mm, " "); for (j = 1; j <= nm; j++) { split(mm[j], kv, "="); mode[kv[1]] = kv[2] } }
    # THREE streams, told apart by a file counter: `FNR==NR` names only the first. Each is a printf
    # of a captured string, so none is ever zero lines and the counter cannot skip one.
    FNR==1 { fi++ }
    fi==1 { if ($NF!="total") b[$NF]=$1; next }
    fi==3 { if (NF) g[$NF]=$1; next }
    $NF=="total" { next }
    { l[$NF]=$1; ord[++n]=$NF }
    END { for(i=1;i<=n;i++){ f=ord[i]
            # +0 on every binding: awk compares an unset or non-numeric -v as a STRING, which reds
            # nothing at all. The validation at conf load is what makes these numbers; this is belt.
            cb = icb+0; cl = icl+0; rd = 0; cls = "index"
            if (index(f, gp) == 1) { cb = gcb+0; cl = gcl+0; cls = "guide" }
            # A build README: its own tier, and a 0 line cap means NO independent line cap. The line
            # count is whatever fits the byte budget at the per-line width, so there is no third
            # number to drift against the other two.
            if (index(f, bp) == 1 && f ~ /\/README\.md$/) { cb = rcb+0; cl = rcl+0; rd = 1; cls = "readme" }
            # A codebase-map dossier, GUARDED on a non-empty prefix. `dp` is empty when no map is
            # adopted, and `index(f, "")` is 1 for EVERY string — an unguarded test would hand the
            # dossier bound to the whole tree and silently undo the index cap. The `ex7` selector in
            # check 7 adds its map alternatives under `[ -n "$MAP_SUB" ]` for the same reason.
            if (dp != "" && index(f, dp) == 1) { cb = dcb+0; cl = dcl+0; rd = 0; cls = "dossier" }
            # rd 1: authored price; rd 2: a README whose region pairs do not balance, priced whole.
            sz = b[f]+0
            if (rd && (f in g)) { if (g[f]+0 < 0) rd = 2; else sz = b[f] - g[f] }
            else rd = 0
            # A policy-layer 0 is unchecked (budgets `check_cap`); the conf layer refuses a 0 at load.
            ob = cb>0 && sz>cb; ol = cl>0 && l[f]+0>cl
            if (ob || ol) {
              if (rd == 1 && cl>0) msg = sprintf("%s (%dB authored %dL > %dB/%dL; generated regions not priced in bytes)", f, sz, l[f]+0, cb, cl)
              else if (rd == 1)    msg = sprintf("%s (%dB authored > %dB; generated regions not priced; no line cap for this class)", f, sz, cb)
              else if (rd == 2)    msg = sprintf("%s (%dB > %dB; generated region markers unbalanced, so priced whole; no line cap for this class)", f, sz, cb)
              else if (cl>0) msg = sprintf("%s (%dB %dL > %dB/%dL)", f, sz, l[f]+0, cb, cl)
              else      msg = sprintf("%s (%dB > %dB; no line cap for this class)", f, sz, cb)
              # THE SWITCH: refused when a breached axis refuses, else warned; the cap it names is
              # the refusing axis, or the first breached one.
              if (ob && mode[cls "-bytes"] == "refuse") { m = "refuse"; c = cls "-bytes"; v = sz; u = "bytes"; cap = cb }
              else if (ol && mode[cls "-lines"] == "refuse") { m = "refuse"; c = cls "-lines"; v = l[f]+0; u = "lines"; cap = cl }
              else if (ob) { m = "warn"; c = cls "-bytes"; v = sz; u = "bytes"; cap = cb }
              else { m = "warn"; c = cls "-lines"; v = l[f]+0; u = "lines"; cap = cl }
              printf "%s\t%s\t%s\t%d\t%s\t%d\n", msg, m, c, v, u, cap } } }
  ' <(printf '%s\n' "$cbytes") <(printf '%s\n' "$clines") <(printf '%s\n' "$gen6"))
fi
derive_waived 6 "$bad6"; check_cap_findings 6 "$_UNWAIVED"; bad6="$_CAP_REFUSED"
# TWO BRANCHES, because the two classes have DIFFERENT remedies and a message is the only thing a
# reader acts on. The remedy below is "rotate"; a per-build BACKLOG.md must never rotate, because an
# ask is filed exactly once in its own build's folder and a rotation would move it somewhere the
# family view cannot link to. Extending the message with a second clause was rejected: it changes
# this branch's signature and still tells a BACKLOG.md author to do the one thing the layout forbids.
bad6b=""
if [ "$BMODE" = builds ] && [ -n "$bad6" ]; then
  bad6b=$(printf '%s\n' "$bad6" | grep -E "^$M/builds/[^/]+/BACKLOG\.md " || true)
  bad6=$(printf '%s\n' "$bad6" | grep -vE "^$M/builds/[^/]+/BACKLOG\.md " || true)
fi
[ -n "$bad6" ] && fail 6 "index files over cap (rotate to archive/<INDEX>.<YYYY-MM-DD>.md; a codebase-map dossier over cap is SPLIT into two dossiers instead — never rotate FOUNDATION.md, the map gate requires it):
$bad6"
[ -n "$bad6b" ] && fail 6 "a build's BACKLOG.md over cap — move detail into a build/ recording; never rotate:
$bad6b"
# TOOL-dRetiredFork-1, absorbed from adopter nc `nc carve-out 5/20`. Eight sibling checks already
# carry this; check 6 reported a clean zero over an empty population instead of refusing.
[ "$STAGED" = 1 ] || pop_guard 6 "no index file under $M/ (guides, ledger, backlog, build READMEs, map dossiers)" \
  "$(printf '%s\n' "$sel6" | grep -c . || true)" "$PRE_INDEXY"

fi

if check_selected 6 7 8; then
# 7 — entry budget, ENTRY_CAP_CHARS per class (grandfather: curation-debt.txt; exempt guides/*.md — a guide is prose,
#     not index rows — a RETIRED builds/*/RUN.<PHASE>.<blob8>.md, whose standing-mandate block is
#     quoted prose reproduced verbatim and must not be reflowed to fit an index budget (the LIVE
#     record is not in INDEX_SET at all, so it never reaches this check) — and, when the codebase-map kit is
#     adopted under this tree, its dossiers/FOUNDATION (detail files).
# ONE base plus an APPEND, never a second full spelling (aMendedLedger U3). The MAP_SUB branch used to
# rebuild the whole expression, which silently dropped the guides/ alternative on any repo carrying a
# .codebase-map.conf — every guide entered this check's population and nothing said so. Two spellings
# of one expression is the two-answers-to-one-question class, and this is how it fired.
ex7='/guides/[^/]+\.md$|/builds/[^/]+/RUN\.[A-Z]+\.[0-9a-f]{8}\.md$'
[ -n "$MAP_SUB" ] && ex7="$ex7|/$MAP_SUB/FOUNDATION\.md\$|/$MAP_SUB/features/[^/]+\.md\$"
# A build's BACKLOG.md is EXEMPT under `builds`, appended the same way: the ask IS the record, its
# text is free prose on one line, and an entry budget would force a record into a 300-character
# summary it was designed to outgrow. The generated family views are NOT exempt — their rows are
# short by construction and the budget is what keeps them so.
[ "$BMODE" = builds ] && ex7="$ex7|/builds/[^/]+/BACKLOG\.md\$"
# ONE awk over the whole selected set (was `_unfenced | awk` = 2 forks per file; measured 7.86s here,
# TOOL-aBatchedLintel-1). `uln` counts the UNFENCED stream, which is what the old `FNR` counted — the
# piped `_unfenced` output WAS the record source, so the reported line number was never the file line
# number and must not become one.
#
# NO `LC_ALL=` prefix and no `xargs` wrapper that sets one, deliberately. `length()` decides this
# verdict and its character-versus-byte meaning is a property of the awk build and the ambient
# locale; pinning it would silently re-decide the cap on any adopter whose awk counts characters
# today. Check 8 at the batched `LC_ALL=C xargs -r awk` seventeen lines below is NOT the pattern to
# copy here — it sorts, it does not measure.
_sel7src="$INDEX_SET"
[ -n "$VIEW_SET" ] && _sel7src="$INDEX_SET
$VIEW_SET"
sel7=""
[ -z "$_sel7src" ] || sel7=$(printf '%s\n' "$_sel7src" | grep -vE "$ex7" | while IFS= read -r f; do
  in_scope "$f" || continue; printf '%s\n' "$f"
done)
bad7=""
if [ -n "$sel7" ]; then
  # S5 — ENTRY_CAP_UNIT. gov deliberately sets NO locale here, and its own comment says why:
  # pinning one "would silently re-decide the cap on any adopter whose awk counts characters
  # today". A DECLARED key with a blank default re-decides nothing, which is the difference.
  # `bytes` forces C; `chars` asks for UTF-8 and gets whatever the platform supports, which is
  # stated rather than promised; blank leaves the locale exactly as it is today.
  _c7env=""
  case "${ENTRY_CAP_UNIT:-}" in
    bytes) _c7env="LC_ALL=C" ;;
    chars) _c7env="LC_ALL=C.UTF-8" ;;
  esac
  read_cap_modes   # the switch's answers (TOOL-dGroundRules-9), once per run, as check 6 reads them
  bad7=$(env $_c7env awk -v bp="$M/builds/" -v ecc="$ENTRY_CAP_CHARS" -v becc="$BUILD_README_ENTRY_CAP_CHARS" \
    -v em="${CAP_MODE[entry-chars]:-refuse}" -v bem="${CAP_MODE[readme-entry-chars]:-refuse}" '
    { f = $0; if (f == "") next
      # PER-CLASS WIDTH, both declared. A build README is four rendered regions plus one authored
      # block, and its widest authored lines were MEASURED between 300 and 331 — that measurement is
      # why the class has its own tier, and it stays true whatever an adopter declares.
      # +0 on both: awk compares an unset or non-numeric -v as a STRING, which reds nothing at all.
      cap = ecc+0; c = "entry-chars"; m = em
      if (index(f, bp) == 1 && f ~ /\/README\.md$/) { cap = becc+0; c = "readme-entry-chars"; m = bem }
      fence = ""; uln = 0; fm = 0; nl = 0
      while ((getline line < f) > 0) {
        sub(/\r$/, "", line)
        nl++
        # THE FRONT-MATTER BLOCK IS NOT MEASURED. It is machine-written, not read prose: `--write`
        # rewrites `ids:` from the derived roster, and that one line is 479 characters in the largest
        # build. It cannot be wrapped — parse_front_matter refuses an indented continuation and
        # check-unattended.sh check 13 parses the same block — so measuring it would cap a value no
        # author controls and no renderer may reflow. This is scoping WITHIN a file, which is what
        # the fence handling below already does. Measured at 20f7f2a40 (2026-08-17): no index-set
        # member opened with front matter when this was written, so it changed no verdict then.
        if (nl == 1 && line == "---") { fm = 1; continue }
        if (fm) { if (line == "---") fm = 0; continue }
        if (line ~ /^[[:space:]]*(```|~~~)/) {
          mk = (line ~ /^[[:space:]]*```/) ? "```" : "~~~"
          if (fence == "") { fence = mk; continue }
          if (mk == fence) { fence = ""; continue }
        }
        if (fence != "") continue
        uln++
        # The suffix of the switch (TOOL-dGroundRules-9): the mode of the class, its cap, the measure.
        # A policy-layer 0 is unchecked (budgets `check_cap`); the conf layer refuses a 0 at load.
        if (cap > 0 && length(line) > cap && line !~ /^#/ && line !~ /^[[:space:]]*\|[-: |]+\|[[:space:]]*$/)
          print f ":" uln " (" length(line) " chars > " cap ")\t" m "\t" c "\t" length(line) "\tchars\t" cap
      }
      close(f)
    }' <<<"$sel7")
fi
derive_waived 7 "$bad7"; check_cap_findings 7 "$_UNWAIVED"; bad7="$_CAP_REFUSED"
[ -n "$bad7" ] && fail 7 "index entry lines over their declared cap:
$bad7"

fi

if check_selected 6 7 8; then
# 8 — status vocabulary on the backlog shards (grandfather: curation-debt.txt).
#     STATUS.md was RETIRED by TOOL-aRuledFrontispiece-7: one existed across the whole corpus, it
#     contradicted its own build README, nothing ever wrote one, and no decision record created
#     the slot. The population is the shards alone, which is non-empty, so the guard below still
#     measures something rather than passing by finding nothing.
# One awk over the whole filtered file set (was _unfenced + grep -n PER file and a 3-fork
# printf|grep -oE|wc -l PER row). nmatch() reproduces `grep -oE '…\b' | wc -l` EXACTLY: the
# `^[[:space:]]*-` slot can only anchor once (caret pattern on the first match, no-caret thereafter),
# and the trailing `\b` is checked ZERO-WIDTH (next char is end/non-word) so it never consumes a
# following delimiter. uln counts the UNFENCED stream (== the old grep -n numbering). The two `·` in
# the patterns are the LITERAL middot byte. Validated per-row against grep over the upstream adopter ic
# tree's 589 real rows — 0 mismatches (PERF-eThriftyBellows-1).
# THE LAYOUT DECIDES WHETHER THIS CHECK EXISTS. Under `builds` an ask carries no status token at
# all: its status is FOLDED from disposition rows and spec header verbs, and check 9 grades that
# fold by re-rendering the views. Grading a vocabulary nobody writes would be a check with no
# reachable failure, so this one RETIRES rather than emptying — and it says so on every run, in
# place of the graded-row line, because a check that prints nothing is indistinguishable from a
# check that found nothing. Its population guard is inside the branch for the same reason it
# would otherwise fire: the guard`s precondition already counts BACKLOG.md files, so under
# `builds` it would see a non-empty precondition over an empty population and red.
if [ "$BMODE" = builds ]; then
  # Empty, not unset: the curation-debt report below reads it under `set -u` in either mode.
  files8=""
  [ "$STAGED" = 1 ] || printf 'memory-hygiene: check 8: backlog layout builds — graded by check 9\n'
else
  pop8=$( { printf '%s\n' "$FILES" | grep -E "^$M/backlog/[^/]+\.md$"; printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/STATUS\.md$"; } | grep -c . || true)
  [ "$STAGED" = 1 ] || pop_guard 8 "no backlog shard under $M/backlog/" "$pop8" "$PRE_STATUSY"
  files8=$( { printf '%s\n' "$FILES" | grep -E "^$M/backlog/[^/]+\.md$"; printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/STATUS\.md$"; } | while IFS= read -r f; do
    [ -f "$f" ] || continue; in_scope "$f" || continue; printf '%s\n' "$f"; done)
  bad8=""; rows8=0; shards8=0
  if [ -n "$files8" ]; then
    out8=$(printf '%s\n' "$files8" | LC_ALL=C xargs -r awk '
      function nmatch(s,   c,first,nc,ok) { c=0; first=1
        while (length(s)>0) {
          if (first) ok=match(s,/([·|]|^[[:space:]]*-)[[:space:]]*(OPEN|SPECCED|INPROGRESS|BLOCKED|DEFERRED|CLOSED|WONTDO)/)
          else       ok=match(s,/[·|][[:space:]]*(OPEN|SPECCED|INPROGRESS|BLOCKED|DEFERRED|CLOSED|WONTDO)/)
          if (!ok) break
          nc=substr(s,RSTART+RLENGTH,1)
          if (nc=="" || nc !~ /[A-Za-z0-9_]/) { c++; s=substr(s,RSTART+RLENGTH); first=0 }
          else { s=substr(s,RSTART+1); first=0 }
        } return c }
      FNR==1 { uln=0; fence=""; shards++ }
      { line=$0; sub(/\r$/,"",line)
        if (line ~ /^[[:space:]]*(```|~~~)/) { m=(line ~ /^[[:space:]]*```/)?"```":"~~~"
          if (fence=="") { fence=m; next }
          if (m==fence) { fence=""; next } }
        if (fence!="") next
        uln++
        if (line ~ /^[[:space:]]*[|-].*[A-Z]+-[A-Za-z0-9]*-?[0-9]/) { rows++
          if (nmatch(line)!=1) print FILENAME ":" uln }
      }
      # The GRADED-ROW population, on a sentinel line stripped below. `pop_guard` counts shard FILES,
      # which is why a waiver over 438 of 499 rows read as a green check and printed no number at all.
      # Emitted here rather than counted in a second pass: a second predicate over the same question
      # is the class this engine keeps being bitten by. `#` cannot open a finding, which always
      # leads with a path, and the two counts are SUMMED below because a long file list makes `xargs`
      # invoke awk more than once and each invocation runs its own END.
      END { printf "#rows %d %d\n", rows+0, shards+0 }')
    rows8=$(printf '%s\n' "$out8" | awk '/^#rows /{r+=$2} END{printf "%d", r+0}')
    shards8=$(printf '%s\n' "$out8" | awk '/^#rows /{s+=$3} END{printf "%d", s+0}')
    bad8=$(printf '%s\n' "$out8" | grep -v '^#rows ' || true)
  fi
  derive_waived 8 "$bad8"; bad8="$_UNWAIVED"
  [ -n "$bad8" ] && fail 8 "backlog rows without exactly one status token (OPEN SPECCED INPROGRESS BLOCKED DEFERRED CLOSED WONTDO):
$bad8"
  [ "$STAGED" = 1 ] || printf 'memory-hygiene: check 8 graded %s backlog row(s) across %s shard(s)\n' "$rows8" "$shards8"
fi

fi

if check_selected 9; then
# 9 — build-index drift (delegates to the sibling generator). The retired directory listing carried
# PATHS, which git already prints better; this carries STATUS, which git does not — and the status is
# DERIVED from each build's front matter plus its specs' status headers, so nothing is authored here
# and nothing rots.
#
# UNDER --staged THE GENERATOR DECIDES WHETHER TO RENDER (TOOL-aTrimmedHook-1). `--check --staged` asks
# whether anything the index stages can move the render — a structural path, an added or deleted
# file, or a file whose cited ids change, because the roster reads ids out of EVERY memory file's
# prose — and prints one SKIPPED line when nothing can. That line is printed here: a skip announces
# itself. A render owed is the full `--check`, so its verdict and this fail branch are unchanged.
#
# ON A FULL RUN THIS ONE PROCESS ALSO PRINTS CHECKS 29 AND 30'S VERDICTS (TOOL-dTrueNorth-27 S4).
# `--with-verdicts`, with `--staged` off and no `--only`, runs their two verbs in the generator ahead of
# `--check` and prints each verb's lines under a `build-index: verdict <n> exit <rc>` line, then
# `build-index: verdicts end`. The capture splits there by parameter expansion: `_v9` keeps the
# sections for checks 29 and 30, and this check's message and its SKIPPED scan read only what follows
# the marker. A capture with no marker, a traceback in this path, leaves `_v9end` 0, and both checks
# then read the whole capture as their unreadable branch. Any other run calls each verb on its own.
_v9=""; _v9on=0; _v9end=0
if [ "$STAGED" = 0 ] || [ -n "$STAGED_MD" ]; then
  _c9=(--check); [ "$STAGED" = 1 ] && _c9+=(--staged)
  [ "$STAGED" = 0 ] && [ -z "$ONLY" ] && { _c9+=(--with-verdicts); _v9on=1; }
  if ! drift=$("$_PY" "$HERE/gen_build_index.py" "${_c9[@]}" 2>&1); then _c9rc=1; else _c9rc=0; fi
  if [ "$_v9on" = 1 ]; then
    _v9=$drift
    if [[ $drift == *"build-index: verdicts end"* ]]; then
      _v9end=1; _v9=${drift%%build-index: verdicts end*}
      drift=${drift#*build-index: verdicts end}; drift=${drift#$'\r'}; drift=${drift#$'\n'}
    fi
  fi
  if [ "$_c9rc" = 1 ]; then fail 9 "generated build index differs from a fresh render:
$drift"
  else
    # Per LINE (TOOL-aTrimmedHook-6): a warning printed first on the merged stream must not hide the skip.
    while IFS= read -r _c9l; do
      case "$_c9l" in "build-index: render SKIPPED"*) printf 'memory-hygiene: check 9: %s\n' "${_c9l#build-index: }"; break ;; esac
    done <<<"$drift"
  fi
fi

fi

if check_selected 22; then
# 22 — THE REVIEW VERDICT VOCABULARY. A review record has to say what it concluded, in a token
# something can read, and until this check existed it did not have to say anything at all.
#
# MEASURED over the tracked corpus when this landed: 111 review records, 66 carrying a `## Verdict:`
# line and 45 carrying none, across 17 DISTINCT values — of which only `BLOCKED` and
# `CLEAN WITH FIXES` are in the closed set, and `CLEAN`, the one token the build method names as the
# review loop's only exit, occurs ZERO times. The rest are free prose: "FIX THE BLOCKER BEFORE
# LANDING", "SHIP WITH FIXES", "CHANGES REQUESTED". So the vocabulary the method states in prose was
# written consistently by nobody and read by nothing.
#
# WHY THIS IS ITS OWN CHECK NUMBER. Check 5 is a recording-FILENAME grammar and check 21 asks which
# spec a record is evidence ABOUT; hanging a verdict assertion off either would make a structural
# check read as a semantic one to everybody who did not write it. A new CHECK is the cheap option
# here — the leg's name carries no count and `<prefix>/gate-legs.json` does not move — so the honest
# home costs an arms floor and an entry in the hygiene doc.
#
# FORWARD-ONLY, by a dated cutoff set strictly ahead of every committed record. 45 records carry no
# verdict at all and rewriting a landed review is against this tree's own rule, so the cutoff carries
# the corpus rather than a retrofit. Same instrument, and the same reason, as check 12's fork mark.
if [ -n "$REVIEW_VERDICT_CUTOFF" ]; then
  c22_sel=$(printf '%s
' "$FILES" | grep -E "^$M/builds/[^/]+/reviews/" || true)
  [ "$STAGED" = 1 ] || pop_guard 22 "no review record under $M/builds/*/reviews/" \
    "$(printf '%s
' "$c22_sel" | grep -c . || true)" "$PRE_BINDABLE"
  bad22=$(printf '%s
' "$c22_sel" | awk -v cut="$REVIEW_VERDICT_CUTOFF" '
    $0 == "" { next }
    {
      f = $0
      fbase = f; sub(/^.*\//, "", fbase)
      fdate = ""
      if (match(fbase, /[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]/)) fdate = substr(fbase, RSTART, RLENGTH)
      if (fdate == "" || fdate < cut) next
      nv = 0; bad = ""
      while ((getline line < f) > 0) {
        sub(/\r$/, "", line)
        if (line ~ /^## Verdict:/) {
          nv++
          v = line; sub(/^## Verdict:[[:space:]]*/, "", v)
          gsub(/[[:space:]]+$/, "", v)
          # The CLOSED set, and nothing outside it. A trailing tally is not a member: the whole point
          # is a token a machine can compare, and "BLOCKED - 2 blockers, 2 highs" is prose wearing a
          # token as a prefix. Counts belong in the body, where 17 spellings do no harm.
          if (v != "CLEAN" && v != "CLEAN WITH FIXES" && v != "BLOCKED") bad = v
        }
      }
      close(f)
      if (nv == 0) print "  " f " (no `## Verdict:` line, so the record states no conclusion anything can read)"
      else if (nv > 1) print "  " f " (" nv " `## Verdict:` lines, so which one is the record\047s conclusion is a guess)"
      else if (bad != "") print "  " f " (verdict outside the closed set CLEAN / CLEAN WITH FIXES / BLOCKED: " bad ")"
    }')
  [ -n "$bad22" ] && fail 22 "review records at/after REVIEW_VERDICT_CUTOFF whose verdict line is missing, duplicated, or outside the closed set:
$bad22"
fi

fi

if check_selected 21; then
# 21 — every record names the spec it is evidence about. Delegates the
# PARSE to the sibling generator, which already reads every record's bytes; the shell owns the four
# fail branches, because `check-arms.py` discovers its population from tracked shell and cannot see a
# Python raise. ONE invocation of the read-only mode, split here into four branch populations.
# Read only under STAGED=0, the one condition its consumer runs in (TOOL-aTrimmedHook-2).
c21_sel=""
[ "$STAGED" = 1 ] || c21_sel=$(printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/(build|prompts|reviews)/" || true)
[ "$STAGED" = 1 ] || pop_guard 21 "no record under $M/builds/*/{build,prompts,reviews}/" \
  "$(printf '%s\n' "$c21_sel" | grep -c . || true)" "$PRE_BINDABLE"
if [ "$STAGED" = 0 ] && printf '%s\n' "$c21_sel" | grep -q .; then
  # THE PARSE'S EXIT STATUS AND ITS N ROW ARE PART OF ITS ANSWER (TOOL-dMuffledSentinel-1). This
  # call read `2>/dev/null || true`, so a generator that could not answer handed every branch below
  # an empty string, and an empty string is exactly what a clean corpus prints. Measured on an
  # adopter whose forked generator never gained the mode: exit 2, and for the life of that fork the
  # four population branches could not fire on any record. Every other delegate in this file already
  # fails on its status (checks 9, 13-16, 17-19 and 20); this was the one that did not.
  # The N row is the LIVENESS half. `--print-bindings` prints it on every run, so a zero exit without
  # it is a mode that did nothing -- an unknown flag another generator reads as its default -- and it
  # is refused the same way. stderr joins the capture because the branches below select their rows
  # by a leading kind letter and a tab, so a stray line cannot become a finding.
  b21=$("$_PY" "$HERE/gen_build_index.py" --print-bindings 2>&1); _b21rc=$?
  n21=$(printf '%s\n' "$b21" | sed -n 's/^N\t\([0-9]*\)$/\1/p' | head -1)
  if [ "$_b21rc" -ne 0 ] || [ -z "$n21" ]; then
    fail 21 "the bindings parse did not complete, so no record was graded and every branch below would read as a clean corpus — gen_build_index.py --print-bindings exited $_b21rc, ending:
$(printf '%s\n' "$b21" | tail -n 5 | sed 's/^/  /')"
    b21=""
  fi
  # ONE POPULATION FILTER FOR EVERY BRANCH: `extract_graded_rows`, defined above the print modes
  # because `--list-unbound` reads the unbound branch through it (TOOL-dWitnessedBar-17 §8 F6).
  miss21=$(printf '%s\n' "$b21" | sed -n 's/^A\t\([^\t]*\)\t\(.*\)$/  \1 — \2/p' | extract_graded_rows)
  # RECORD_UNDATED_ARTIFACTS=exempt — a JSON result or an HTML report cannot carry a Serves line at
  # any date, so a DATE is not what decides it (the owner ruled this independent of the cutoff). The
  # class is STRUCTURAL: no leading ISO date AND no .md suffix. A suffix list was rejected because an
  # adopter's artifacts span suffixes nobody would think to list. It NARROWS a population, so the
  # count prints on every run, zero included, and blank or `grade` never reaches this branch.
  # TOOL-aRepatriatedFork-10 S3.
  if [ "${RECORD_UNDATED_ARTIFACTS:-}" = exempt ]; then
    _k21=$(printf '%s\n' "$miss21" | awk '
      {
        p = $0; sub(/^ +/, "", p); sub(/ .*$/, "", p)
        b = p; sub(/^.*\//, "", b)
        if (b !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-/ && b !~ /\.md$/) next
        print
      }' | grep . || true)
    _u21=$(( $(printf '%s\n' "$miss21" | grep -c .) - $(printf '%s\n' "$_k21" | grep -c .) ))
    miss21=$_k21
    echo "memory-hygiene: check 21: $_u21 undated non-markdown artifact(s) not graded (RECORD_UNDATED_ARTIFACTS=exempt)" >&2
  fi
  [ -n "$miss21" ] && fail 21 "records under build/, prompts/ or reviews/ whose head carries no conformant Serves line:
$miss21"
  bad21=$(printf '%s\n' "$b21" | sed -n 's/^B\t\([^\t]*\)\t\(.*\)$/  \1 — \2/p' | extract_graded_rows)
  [ -n "$bad21" ] && fail 21 "Serves or Commissions lines naming an id that no spec in this tree defines:
$bad21"
  # THE AUDIT-PIN ARM (TOOL-dTrueNorth-5 S4). The generator holds the predicate and prints a P row per
  # id of a spec-audit record dated on or after SPEC_AUDIT_PIN_CUTOFF that carries no `@rev-N` pin or
  # pins a revision its spec's header has not reached; the shell fails on the rows, because
  # `check-arms.py` finds its arms in tracked shell. The rows pass through `extract_graded_rows`, the
  # ONE population filter, so a record the legacy registry lists or RECORD_SERVES_CUTOFF exempts is
  # exempt here too. The Q row is the arm's LIVENESS half and names what it graded on every run: a
  # parse printing N and no Q is a generator without the arm, refused as the U-row test below is.
  # The row is `Q<TAB><graded><TAB><cutoff, or off><TAB><exempt>`, read by its `^Q\t` prefix and cut
  # at its tabs (TOOL-dTrueNorth-14 S3): the exempt field counts the graded records an older review
  # harness wrote, which print no P row, or is `-` where the workflows kit did not resolve. Its CR
  # comes off first: a Windows python ends every row but the last, N, in CRLF, and a field cut from
  # the middle of a line would carry it there, and `off` would never equal `off<CR>`.
  if [ -n "$b21" ]; then
    q21=$(printf '%s\n' "$b21" | sed -n '/^Q\t/{s/\r$//;p;}' | head -1)
    IFS=$'\t' read -r _q21 qn21 qc21 qe21 _q21rest <<<"$q21"
    if [ -z "$qn21" ]; then
      fail 21 "the bindings parse printed N $n21 and no Q row, so a generator without the audit-pin arm leaves every spec-audit record's @rev-N pin ungraded"
    elif [ "$qc21" = off ]; then
      echo "memory-hygiene: check 21: the audit-pin arm is off (SPEC_AUDIT_PIN_CUTOFF blank)" >&2
    else
      echo "memory-hygiene: check 21: the audit-pin arm graded $qn21 spec-audit record(s) from SPEC_AUDIT_PIN_CUTOFF=$qc21, $qe21 written by a harness before renderAuditBinding" >&2
    fi
  fi
  apin21=$(printf '%s\n' "$b21" | sed -n 's/^P\t\([^\t]*\)\t\(.*\)$/  \1 — \2/p' | extract_graded_rows)
  [ -n "$apin21" ] && fail 21 "spec-audit records at or after SPEC_AUDIT_PIN_CUTOFF whose Serves line leaves an id unpinned or pins it past its spec's header revision:
$apin21"
  # The unbound escape, a KEYED population (TOOL-dWitnessedBar-17 S1). `none` is a deliberate
  # declaration and WHICH records carry it is the thing a reader is entitled to see bounded, so each
  # graded U row is a key of `unbound-records.txt`: a record with no row reds, and a row no graded
  # record matches reds as stale, so a bound record and a new unbound one never net to zero. An absent
  # home is the empty population, the strictest one. `n21` was read above, where its absence is the
  # parse's liveness test; the population filter's exempt records are no keys (TOOL-aRepatriatedFork-32).
  u21=$(printf '%s\n' "$b21" | sed -n 's/^U\t\(.*\)$/  \1 — unbound/p')
  g21=$(printf '%s\n' "$u21" | extract_graded_rows | tr -d '\r' | sed -n 's/^  \(.*\) — unbound$/\1/p')
  # A generator predating the U row prints N and no U, which would make the population unreachable.
  if [ -n "$b21" ] && [ "$(printf '%s\n' "$u21" | grep -c . || true)" != "${n21:-0}" ]; then
    fail 21 "the bindings parse printed N ${n21:-0} but $(printf '%s\n' "$u21" | grep -c . || true) U row(s) — a generator without the U row leaves the unbound-records population ungraded"
  fi
  # THE MEASUREMENT PRINTS ON EVERY RUN, naming graded, total and exempt, because the population holds
  # the graded records and a reader shown only `N` would key the exempt ones too.
  _gn21=$(printf '%s\n' "$g21" | grep -c . || true)
  [ -n "$b21" ] && echo "memory-hygiene: check 21: the unbound population grades ${_gn21:-0} of N ${n21:-0} unbound record(s), $(( ${n21:-0} - ${_gn21:-0} )) exempt by RECORD_SERVES_CUTOFF or legacy-files.txt, against $M/project/unbound-records.txt" >&2
  if [ -n "$b21" ]; then
    # The compare is the ledger factory's, read through this kit's copy: one `<finding> TAB <path>`
    # line per key `compare_counts` names, or `malformed TAB <text>` for a row the factory refuses.
    _uc21=$(printf '%s\n' "$g21" | "$_PY" -I -c '
import sys
sys.path.insert(0, sys.argv[1])
import legacy_ledger as LL
try:
    rows, bad = LL.read_rows(sys.argv[2], 1)
except FileNotFoundError:
    rows, bad = {}, []
for entry in bad:
    print("malformed\t%s" % LL.render_malformed(entry).replace("\t", " "))
measured = {(p,): 1 for p in sys.stdin.read().split("\n") if p.strip()}
for name, key, _have, _want in LL.compare_counts(measured, {k: r[0] for k, r in rows.items()}, "shrink-only"):
    print("%s\t%s" % (name, key[0]))' "$HERE" "$M/project/unbound-records.txt" 2>&1) \
      || fail 21 "the ledger factory did not read $M/project/unbound-records.txt, so no unbound record was graded:
$(printf '%s\n' "$_uc21" | tail -n 3 | sed 's/^/  /')"
    _uc21=${_uc21//$'\r'/}
    new21=$(printf '%s\n' "$_uc21" | sed -n 's/^undeclared site\t\(.*\)$/  \1/p')
    [ -n "$new21" ] && fail 21 "records carrying the unbound Serves form with no row in $M/project/unbound-records.txt — bind them, or widen the population through a widen record:
$new21"
    stale21=$(printf '%s\n' "$_uc21" | sed -n 's/^unmeasured row\t\(.*\)$/  \1/p')
    [ -n "$stale21" ] && fail 21 "rows of $M/project/unbound-records.txt that no graded unbound record matches — stale rows; the population is shrink-only, so delete each to lock the binding in:
$stale21"
    bad21u=$(printf '%s\n' "$_uc21" | sed -n 's/^\(malformed\|count rose\|count fell\)\t\(.*\)$/  \1: \2/p')
    [ -n "$bad21u" ] && fail 21 "rows of $M/project/unbound-records.txt the ledger factory refuses or whose count is not 1:
$bad21u"
  fi
  # Branch 4 — the filename PROJECTS the header. Its input is the S row, because a conformant record
  # is not a finding and nothing else in the mode's output describes one. The projection is a WHOLE
  # id: family, slug and ordinal. A bound record whose name carries no family qualifier fails here,
  # since two thirds of an id is not a projection of it.
  # ONE awk over the S rows, replacing a `sed` plus a shell loop that spawned a command
  # substitution and a `grep -oE` for `claimed`, then a subshell with `tr` and `grep -qxF` for the
  # membership test - four to six processes on every record. Measured at 338.9 s of a 1398 s run
  # while `--print-bindings`, the parse this check delegates, was 1.416 s of it: the cost was the
  # LOOP, not the read. The three message lines are byte-identical to the retired ones and a
  # conformant record still contributes none. TOOL-aThawedCorpus-1.
  #
  # `FAM_ALT` arrives by `-v`, as check 12's driver does it, rather than being interpolated into
  # the program text: a shell-expanded alternation inside an awk program is the class this corpus
  # records as `heredoc-escape-reaches-the-regex`.
  read_slug_ere
  proj21=$(printf '%s\n' "$b21" | awk -F'\t' -v famalt="$FAM_ALT" -v slug="$SLUG_ERE" '
    $1 != "S" || NF < 4 { next }        # the retired `sed` required all four fields; so does this
    {
      p = $2; ids = $4
      base = p; sub(/^.*\//, "", base); sub(/\.[^.]*$/, "", base)
      if (base !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-/) {
        print "  " p " — the name carries no date, so no id can be read from it"; next
      }
      rest = substr(base, 12)           # past the date prefix the test above proved is there
      sub(/^[^-]*-/, "", rest)          # drop the kind, exactly as `${stem#*-}` did  # census: kept slug-grammar not a unit id: the awk comment naming the stem expansion
      claimed = ""
      if (match(rest, "^(" famalt ")-(" slug ")-[0-9]+")) claimed = substr(rest, RSTART, RLENGTH)
      if (claimed == "") {
        print "  " p " — bound, but the name carries no family-qualified id"; next
      }
      n = split(ids, a, " ")
      for (i = 1; i <= n; i++) if (a[i] == claimed) next
      print "  " p " — the name claims " claimed
    }' | extract_graded_rows)
  [ -n "$proj21" ] && fail 21 "record filenames whose family, slug and ordinal name an id their own Serves line does not list:
$proj21"
fi

fi

if check_selected 10; then
# 10 — rotation note (always; cheap). FLAT (1.5): one archive directory at the memory root.
#
# WHAT THIS CHECKS: that a rotated archive is ANNOUNCED by the index it was cut from. WHAT IT DOES
# NOT: anything about the archive's CONTENTS. It does not read a row, a status or an id, so it is no
# evidence that an archive holds what the declared ROTATION_MODE says it should — nothing in this
# engine asserts that. A structural check reads as a semantic one to everybody who did not write it.
#
# THE LIVE INDEX IS RESOLVED AT THE STEM'S DECLARED HOME — `$M/DECISIONS.md` for DECISIONS,
# `$M/backlog/<FAMILY>.md` for a family — through `resolve_live_index_home`, and the check asks the
# TRACKED set whether that one path is in it. History, because both earlier rules were defects:
#   * Until TOOL-cSpliceWarden-2 the index was `$M/<stem>.md`, a fixed path no backlog shard occupies.
#     TOOL-cTracedPromise-6 and TOOL-aBoundedVerdict-9 filed it from two angles: the `[ -f ]` guard
#     never found a shard and `continue` then exempted it in silence. MEASURED 2026-09-12 on this
#     repo: of four rotated archives the shipped check graded exactly ONE.
#   * TOOL-cSpliceWarden-2 then resolved by BASENAME anywhere under $M/ outside archive/. That reached
#     the shards, and it also reached every file that merely SHARED a stem's name. Adopter ic found it
#     on 2026-10-09: two build-folder ledgers named DECISIONS.md made the stem resolve to three live
#     indexes, the finding blamed the rotation for a collision it did not cause, and core renamed the
#     ledgers to land (TOOL-dHomedResolver-1). The declared home keeps the shards and drops the search.
#
# TWO MORE, unfiled until TOOL-cSpliceWarden-2, and the second was found only by running the
# candidate over the real tree before wiring it:
#   * the name may carry a same-day DISAMBIGUATOR after the date — two builds rotated to 2026-08-17
#     and the second carried a `b` after the date — and the old `<date>\.md$` anchor did not enumerate it.
#   * the note is read from the index PREAMBLE, never a fixed `head -3`. This repo's own shard carries
#     its rotation notes on lines 4 and 5, so widening the path resolution WITHOUT widening the window
#     manufactures two false reds against notes that are plainly there.
#     THE WINDOW IS A UNION, and it is deliberately not "the leading run of heading, blank and
#     blockquote lines". That was the first cut and it was NARROWER than the `head -3` it replaced:
#     an index whose line 2 is plain prose and whose note is on line 3 was accepted before and refused
#     after — a widening that reds a tree which had been green. The window is everything before the
#     first ROW, and never fewer than three lines. Strictly wider than both predecessors, so nothing
#     that passed can start failing, and still bounded by the first row, so it cannot swallow one and
#     cannot be outgrown by a third rotation.
#
# A home that is NOT TRACKED is a named finding and never a `continue`: a skipped archive prints
# exactly what a referenced one prints, which is how this check went inert. SEVERAL is no longer a
# case — a declared home is one path — so there is no branch for it to sit in. The membership test
# is a FIXED-STRING whole-line compare (`grep -qxF`) rather than a regex, because the home is a path
# and a `+` or `*` in a stem would silently widen a `grep -E` predicate.
#
# The enumeration here and `ROTATED`/`row_docs` in row_grammar.py are two readers of ONE rule, and
# so are the two `resolve_live_index_home` functions. Both pairs are joined by the cross-reader arm
# in the row-grammar self-test, not by this comment.
# UNDER --staged CHECK 10 RUNS ONLY WHEN A ROTATED ARCHIVE OR A LIVE INDEX IT RESOLVES TO IS STAGED,
# and then over the WHOLE listing: it asks whether each archive's declared live index is tracked, which
# a narrowed listing would miss (TOOL-aTrimmedHook-2). Otherwise it is HELD, and says so.
_C10=1; _F10=$FILES_ALL
if [ "$STAGED" = 1 ]; then
  _C10=0
  while IFS= read -r _l; do
    [ -n "$_l" ] || continue
    if [[ $_l =~ $ROTATED_ARCHIVE_ERE ]]; then _C10=1; break; fi
    _b=${_l##*/}
    case "|DECISIONS|$FAM_ALT|" in *"|${_b%.md}|"*) [ "${_b%.md}.md" = "$_b" ] && { _C10=1; break; } ;; esac
  done <<<"$STAGED_MD"
  [ "$_C10" = 1 ] || echo "memory-hygiene: check 10 HELD under --staged — no rotated archive and no live index it resolves to is staged; the push-boundary run grades every archive"
fi
bad10=""
[ "$_C10" = 1 ] && bad10=$(printf '%s\n' "$_F10" | grep -E "$ROTATED_ARCHIVE_ERE" | while IFS= read -r a; do
    base=${a##*/}; stem=${base%%.*}
    # UNDER `builds` A FAMILY-STEM ARCHIVE IS NOT THIS CHECK'S. The file at $M/backlog/<FAMILY>.md is
    # then a GENERATED view, which could never reference an archive from a preamble it does not
    # author — so asking it to is a finding whose only remedy is to hand-edit a file the next render
    # overwrites. Check 9's archive guard owns that archive, and reporting it here too would be two
    # answers to one question. Counted rather than skipped: the count line below is what keeps the
    # deferral visible, because a silent `continue` here is exactly how this check went inert once.
    # `!= DECISIONS` IS the family test: this loop's population is $ROTATED_ARCHIVE_ERE, whose stem
    # alternation is exactly `DECISIONS|$FAM_ALT`, so re-deriving the family list here would be a
    # second spelling of a set two lines of this file already agree on.
    if [ "$BMODE" = builds ] && [ "$stem" != DECISIONS ]; then printf '#left\n'; continue; fi
    idx=$(resolve_live_index_home "$stem")
    if ! printf '%s\n' "$_F10" | grep -qxF -- "$idx"; then
      echo "$a (stem '$stem' declares its live index at $idx, which is not tracked)"
      continue
    fi
    awk 'NR <= 3 { print; next } /^[[:space:]]*[-*][[:space:]]/ { exit } { print }' "$idx" |
      grep -qF "$base" || echo "$a (not referenced in the preamble of $idx)"
  done)
left10=0
if [ -n "$bad10" ]; then
  left10=$(printf '%s\n' "$bad10" | grep -cx '#left' || true)
  bad10=$(printf '%s\n' "$bad10" | grep -vx '#left' || true)
  bad10=$(printf '%s\n' "$bad10" | grep . || true)
fi
[ -n "$bad10" ] && fail 10 "rotated archives not referenced from their live index preamble:
$bad10"
# THE DEFERRAL, SAID OUT LOUD. Printed on every `builds` run, zero included: a count of nothing is
# the answer when a tree has not rotated a family yet, and staying silent then would make the line
# evidence of a rotation rather than evidence that this check ran.
if [ "$BMODE" = builds ] && [ "$STAGED" = 0 ]; then
  printf "memory-hygiene: check 10: %s family archive(s) left to check 9's archive guard (backlog layout builds)\\n" "$left10"
fi

fi

if check_selected 24; then
# 24 — the declared ROTATION_MODE is HONOURED. Delegated to row_grammar.py for the reason 13-20 are:
# the assertion is a corpus walk over ROW DOCUMENTS, and this file must not spell a second row
# grammar. The first cut of this check did exactly that and five of six evasions passed silently —
# a bold-wrapped id among them, which `memory/DECISIONS.md` carries fifteen of. TOOL-cSpliceWarden-6.
# The capture is printed on a GREEN run too, as blocks 20, 27 and 28 print theirs: the module's
# UNDECLARED and `snapshot` announcements arrive at exit 0, and a block that swallowed them turned
# each back into a skip that looks like a pass (TOOL-aGraftedHelix-47, F4). The marker below is the
# text the module prints on its `cut` refusal, which the suite's check 24 engine arm asserts, so
# check-arms.py reads this delegated site as armed.
if [ "$STAGED" = 0 ]; then
  if rotm=$("$_PY" "$HERE/row_grammar.py" --check-rotation 2>&1); then
    [ -z "$rotm" ] || printf '%s\n' "$rotm"
  else
    # arm-signature: and this tree does not honour it
    printf '%s\n' "$rotm"; status=1
    [ "$OFFENDERS" = 0 ] || add_offender_keys 24 $'\n'"$rotm"
  fi
fi

fi

if check_selected 26; then
# 26 — the TRANSITION-MERGE audit. Delegated to transition_audit.py for the reason 24 is: the
# assertion is a walk over the commit GRAPH keyed by the anchor grammar, and this file must not
# spell a second row grammar or a second ancestry rule.
#
# NUMBERED 25 UNTIL THE SECOND MERGE WITH MAIN (e2e840d0). Both lineages minted a check 25 within a
# day of each other: this one (TOOL-dDerivedDocket-9, 2026-09-21) and main's reader inventory
# (TOOL-dGatedProse-1, 2026-09-22, the `fail 25` below). Main's landed first and keeps the number;
# this one moved to the next free id. The collision was FUNCTIONAL, not cosmetic: remote CI's
# liveness grep for this audit's line prefix was satisfied by the reader inventory's own
# `check 25 did not grade` line, and `--offenders` keyed both checks under one label.
#
# THE SHELL'S OWN READING OF THE MODE IS PASSED IN. `BMODE` is resolved above, from the conf this
# script sources; the module reads the mode a SECOND way, from each commit's own conf BLOB. A guard
# sharing a variable with the thing it guards is not a guard, and two readers are — so when this
# file says `builds` and the module's walk finds no builds-mode commit anywhere in the history, that
# disagreement is a DEAD PROBE rather than a clean zero. Without the flag the module announces on
# its own liveness line that the cross-check was not run.
#
# HELD UNDER --staged: the population is the commit GRAPH, which no staged path list narrows. The
# commit-time carrier for a merge is `.githooks/commit-msg`, which calls the module directly.
if [ "$STAGED" = 0 ]; then
  if [ "$BMODE" = builds ]; then
    tam=$("$_PY" "$HERE/transition_audit.py" --expect-builds 2>&1); _tarc=$?
  else
    tam=$("$_PY" "$HERE/transition_audit.py" 2>&1); _tarc=$?
  fi
  [ -n "$tam" ] && printf '%s\n' "$tam"
  [ "$_tarc" -ne 0 ] && status=1
  [ "$_tarc" -eq 0 ] || [ "$OFFENDERS" = 0 ] || add_offender_keys 26 $'\n'"$tam"
fi

fi

if check_selected 29; then
# 29 — A CHAIN BUILD'S SPEC IS NOT INPROGRESS WHILE ITS BUILD'S COVERAGE IS RED (TOOL-dTrueNorth-3).
# INPROGRESS is past the build's Design exit, so an uncarried clause, an unnamed owned node or a stale
# pin there is a design the build is already coding against. Delegated to the generator's
# `--check-coverage`, as 24 and 26 delegate theirs: the coverage is the carries join's, read through
# the one function the `build-coverage` region renders from, so this file spells no second reading of
# it and the region and the refusal cannot disagree. The verb exits 1 naming each refused spec and each
# finding's arm and reference, and 2 on a coverage it could not read; both fail here, because a
# coverage nobody could read is no clearance. With SPEC_CARRIES_CUTOFF blank or `design.coverage` `off`
# it prints one line, and under `warn` one per finding; each is printed here, and it exits 0.
#
# UNDER --staged THE VERB DECIDES (TOOL-dTrueNorth-16 S21): `--staged` is passed through, and the
# verb's trigger is the render's — any staged path the build index reads by `check_index_input`, a
# staged view row and a staged spec alike, or the carries checker beside the kit — so this file tests
# no path itself and a second spelling of the trigger cannot drift from the render's. Any other
# commit holds it, and the verb's held line is printed here. The full run at the push boundary grades
# it whatever is staged.
#
# ON A FULL RUN THE VERDICT IS CHECK 9'S SECTION (TOOL-dTrueNorth-27 S4): check 9's process printed
# this verb's lines under `build-index: verdict 29 exit <rc>`, so `_c29` and `cov29` are read from that
# section, and a capture holding no end marker is exit 2 and the whole capture. The lines print by
# parameter expansion, one per pass, never through a loop fed by a here-string.
_c29a=(--check-coverage); [ "$STAGED" = 1 ] && _c29a+=(--staged)
if [ "${_v9on:-0}" = 1 ]; then
  _c29=2; cov29=$_v9
  if [ "$_v9end" = 1 ] && [[ $_v9 == *"build-index: verdict 29 exit "*"build-index: verdict 30 exit "* ]]; then
    cov29=${_v9#*build-index: verdict 29 exit }; _c29=${cov29%%[!0-9]*}
    cov29=${cov29#*$'\n'}; cov29=${cov29%build-index: verdict 30 exit *}; cov29=${cov29%$'\n'}; cov29=${cov29%$'\r'}
  fi
else
  cov29=$("$_PY" "$HERE/gen_build_index.py" "${_c29a[@]}" 2>&1); _c29=$?
fi
case "$_c29" in
  0) _r29=$cov29$'\n'
     while [ -n "$_r29" ]; do
       _c29l=${_r29%%$'\n'*}; _r29=${_r29#*$'\n'}
       [ -z "$_c29l" ] || printf 'memory-hygiene: check 29: %s\n' "${_c29l#build-index: }"
     done ;;
  1) fail 29 "a chain build's spec is INPROGRESS while its build's coverage is red:
$cov29" ;;
  *) fail 29 "the coverage could not be read, so no chain build's INPROGRESS spec was graded:
$cov29" ;;
esac

fi

if check_selected 30; then
# 30 — THE AS-BUILT VIEW'S VERDICTS (TOOL-dTrueNorth-16 S17). The view's byte drift is check 9's, under
# `--write`, its one remedy; a finding `--write` cannot cure — a record departing from a clause with no
# row, two unordered amends of one clause, a pipe in an `**After:**`, a pinned hash the clause does not
# carry, a moved `Baseline:` line, a view no `merge=ours` attribute guards (TOOL-dTrueNorth-26 S16) —
# is this check's, so check 9's message and the runner's regeneration
# check read only what `--write` cures. Delegated to the generator's `--check-asbuilt`, as 29 delegates
# `--check-coverage`: the view is `asbuilt_view.py`'s, read through the host `--write` renders it with,
# so this file spells no second reading of it. The verb exits 1 naming each finding, and 2 when the key
# rule refuses or the pin cannot be read; both fail here, because a view nobody could render is no
# clearance. With every DESIGN_* key blank it prints one off line, which is printed here, and exits 0.
# Under --staged `--staged` is passed through, and the verb decides, on the render's trigger as check
# 29's verb does (TOOL-dTrueNorth-20 S20): it runs when a staged path is a build-index input by
# `check_index_input`, this kit's own code included, or is DESIGN_RECORD or DESIGN_VIEW outside that
# set, and otherwise prints its held line, which is printed here.
#
# On a full run the verdict is check 9's section, read as check 29 reads its own (TOOL-dTrueNorth-27 S4).
_c30a=(--check-asbuilt); [ "$STAGED" = 1 ] && _c30a+=(--staged)
if [ "${_v9on:-0}" = 1 ]; then
  _c30=2; ab30=$_v9
  if [ "$_v9end" = 1 ] && [[ $_v9 == *"build-index: verdict 30 exit "* ]]; then
    ab30=${_v9#*build-index: verdict 30 exit }; _c30=${ab30%%[!0-9]*}
    ab30=${ab30#*$'\n'}; ab30=${ab30%$'\n'}; ab30=${ab30%$'\r'}
  fi
else
  ab30=$("$_PY" "$HERE/gen_build_index.py" "${_c30a[@]}" 2>&1); _c30=$?
fi
case "$_c30" in
  0) _r30=$ab30$'\n'
     while [ -n "$_r30" ]; do
       _c30l=${_r30%%$'\n'*}; _r30=${_r30#*$'\n'}
       [ -z "$_c30l" ] || printf 'memory-hygiene: check 30: %s\n' "${_c30l#build-index: }"
     done ;;
  1) fail 30 "the as-built view's deviation records and its design record disagree, which --write cannot cure:
$ab30" ;;
  *) fail 30 "the as-built view could not be rendered, so none of its verdicts was read:
$ab30" ;;
esac

fi

if check_selected 31; then
# 31 — THE RED-FIX JOIN (TOOL-aNimbleMend-9 S5). An inline red fix has no spec, so its one account is the
# red-fix record written after it. Delegated to the record factory's `join red-fix`, as 30 delegates
# `--check-asbuilt`, so the `Red-fix:` trailer is spelled in the kit's Python alone: every commit
# reachable from HEAD carrying the trailer is joined to its tracked record both ways, findings J1 to J6
# of `build_records.py#check_red_fix_join`. The verb exits 1 naming each finding and 2 when git or the
# tracked population cannot be read; both fail here, because a join nobody could read is no clearance.
# Its last line on exit 0 is a summary of what it read, printed here, which is this check's liveness. A
# fix at HEAD with no record is printed as owed and passes, since its record is the next commit.
# Under --staged `--staged` is passed through and the verb grades HEAD alone: a HEAD carrying the trailer
# with no record in the index fails, so the commit after a fix is its record's, and a HEAD carrying no
# trailer prints the verb's held line. NOT CHECKED: that the record is the fix's direct child on a full
# run, that its Rerun or Red line is true, or that the leg was red.
_c31a=(join red-fix); [ "$STAGED" = 1 ] && _c31a+=(--staged)
rf31=$("$_PY" "$HERE/build_records.py" "${_c31a[@]}" 2>&1); _c31=$?
rf31=${rf31//$'\r'/}
case "$_c31" in
  0) _r31=$rf31$'\n'
     while [ -n "$_r31" ]; do
       _c31l=${_r31%%$'\n'*}; _r31=${_r31#*$'\n'}
       [ -z "$_c31l" ] || printf 'memory-hygiene: check 31: %s\n' "${_c31l#build-records: }"
     done ;;
  1) fail 31 "a Red-fix: commit and its red-fix record disagree; write the record with build_records.py new red-fix:
$rf31" ;;
  *) fail 31 "the red-fix join could not be read, so no Red-fix: commit was joined to its record:
$rf31" ;;
esac

fi

if check_selected 32; then
# 32 — A SEAMS RECORD CONFORMS TO THE SCOUT'S RETURN (TOOL-dIndexedDesign-13 S8). Delegated to the
# generator's `--reuse-scouts --check` over every build, as 31 delegates its join: the grammar, the two
# caps and what a MUST is are `tree_lib.py#check_reuse_scout`'s alone. The verb exits 1 naming each
# finding by record and line, and 2 when a record names no index sha this repository holds or the
# listing cannot be read; both fail here. Its last line counts the records graded and the `research`
# ones passed over, printed here on every green run, so an empty population reads as one. Under --staged
# it grades the staged records alone. NOT CHECKED: a `research`-bound scout record.
_c32a=(--reuse-scouts --check); [ "$STAGED" = 1 ] && _c32a+=(--staged)
rs32=$("$_PY" "$HERE/gen_build_index.py" "${_c32a[@]}" 2>&1); _c32=$?
rs32=${rs32//$'\r'/}
case "$_c32" in
  0) _r32=$rs32$'\n'
     while [ -n "$_r32" ]; do
       _c32l=${_r32%%$'\n'*}; _r32=${_r32#*$'\n'}
       [ -z "$_c32l" ] || printf 'memory-hygiene: check 32: %s\n' "${_c32l#build-index: }"
     done ;;
  1) fail 32 "a seams record does not conform to the scout's return; correct the lines named, or have the scout return again:
$rs32" ;;
  *) fail 32 "a seams record could not be graded, so none is cleared:
$rs32" ;;
esac

fi

if check_selected 11; then
# 11 — old-tree tombstone (only if TOMBSTONE_ROOTS is configured; never grandfathered).
for old in $TOMBSTONE_ROOTS; do
  if git ls-files "$old/" | grep -q .; then
    fail 11 "migrated-from tree '$old/' resurrected — $M/ is the only sanctioned memory root:
$(git ls-files "$old/" | head)"
  fi
done

fi

if check_selected 12 25; then
# 12 — spec format ($M/TEMPLATE-SPEC.md; runs only when SPEC_FORMAT_CUTOFF is set in the conf).
# Status header (first 5 unfenced lines) for every spec incl. nested spec/<sub>/ files. Tier-2 adds:
# the canonical nine ## sections (exact, in order) · no empty section bodies (write "N/A — <why>") ·
# header rev logged in §9 · terminal Status (CLOSED/WONTDO) needs a resolved §8. Both tiers: no
# skeleton placeholders; WONTDO needs a successor/reason in the header tail. Tier-1 skips the
# section canon ("ceremony is conditional"); from SPEC_TIER1_CUTOFF it takes the micro-spec profile
# instead (TOOL-aRoutedQuill-1): eight required sections FOUND BY TITLE, in canonical order, none
# empty, numbering free, Production-readiness checklist and Reuse audit optional. Pre-cutoff specs are grandfathered by FILENAME date;
# legacy-named files never match the glob. NOTE (shared idiom with checks 6/7/8): reads WORKTREE
# content in --staged mode, not the staged blob — CI's full run is the tree-wide truth.
# FORK_ITEM_CUTOFF (TOOL-dDerivedDocket-31) grades §8 PER F-ITEM from its date and makes a Tier-2 §8
# F-item shaped. What it does NOT check: a fork written as a plain bullet inside another F-item's
# span belongs to that span, so the shape grades a DECLARED fork and cannot find an undeclared one.
# TOOL-aJoinedCanon-9: an armed READINESS_ROWS_CUTOFF with NO declared row set grades nothing and
# reports the same zero a clean tree does. There is one literal row set and it is the conf, so a
# blank here is a misconfiguration rather than a default to fall back on.
if [ -n "$READINESS_ROWS_CUTOFF" ] && [ -z "$READINESS_ROWS" ]; then
  echo "HYGIENE REFUSING — READINESS_ROWS_CUTOFF is $READINESS_ROWS_CUTOFF but READINESS_ROWS is empty, so the §5 row arm would grade no row and report the same zero as a conforming tree."
  status=1
  [ "$OFFENDERS" = 0 ] || add_offender_keys 12 "READINESS_ROWS is empty while READINESS_ROWS_CUTOFF is set"
fi
if [ -n "$SPEC_FORMAT_CUTOFF" ]; then
SPEC_CANON='## 1. Goal
## 2. Scope (IN)
## 3. Non-goals (OUT)
## 4. Design
## 5. Production-readiness checklist
## 6. Acceptance criteria
## 7. Gates
## 8. Open questions
## 9. Revision log'
# §10 is date-gated exactly as the section canon itself is: a spec dated before SPEC10_CUTOFF keeps
# the nine-section shape, so adopting reuse-audit never retroactively reds a landed spec. The evidence
# it asks for is a reuse scout's record, written from the codebase-map kit's house index; this is the
# check that makes anyone record it.
# The DECLARATION moved up beside its three sibling cutoffs (TOOL-aDeclaredBound-2). It used to sit
# here as `${SPEC10_CUTOFF:-<date>}`, which read the ENVIRONMENT after the conf had been sourced —
# two channels for one value, and the only cutoff of the four with an env form. That form is
# RETIRED: a conf declaration always won anyway, and an env override that outranks a committed
# declaration leaves no diff behind.
SPEC_CANON10="$SPEC_CANON
## 10. Reuse audit"
# TOOL-dIndexedDesign-9 S3 - THE TAGGED CANON, for specs dated at/after SPEC_TAGS_CUTOFF: each canon line's
# title under its tag, from the one table `design_lib.py --section-table` prints, read once per run and only
# when the key is set. A key that is no date, a failed read and a title the table lacks each REFUSE the run
# naming the key, never a silent fall back to the numbered canon. Every section SITE below reads both
# heading forms whatever the key says; the canon alone turns on the date.
SPEC_CANON_T=""; SPEC_CANON10_T=""
if [ -n "$SPEC_TAGS_CUTOFF" ]; then
  _tag_why=""
  case "$SPEC_TAGS_CUTOFF" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9])
      if _tag_tbl=$("$_PY" -B "$HERE/design_lib.py" --section-table 2>&1); then
        read_tagged_canon() { # a numbered canon -> the same titles tagged, or 1 where the table lacks one
          printf '%s\n' "$1" | awk -v tbl="${_tag_tbl//$'\r'/}" '
            BEGIN { n = split(tbl, row, "\n"); for (i = 1; i <= n; i++) { p = index(row[i], " "); if (p) tag[substr(row[i], p + 1)] = substr(row[i], 1, p - 1) } }
            { sub(/^## [0-9]+[.] /, ""); if (!($0 in tag)) exit 1; print "## [" tag[$0] "] " $0 }'
        }
        SPEC_CANON_T=$(read_tagged_canon "$SPEC_CANON") && SPEC_CANON10_T=$(read_tagged_canon "$SPEC_CANON10") \
          || _tag_why="design_lib.py --section-table names no tag for a canon title"
      else _tag_why="design_lib.py --section-table failed: ${_tag_tbl//$'\n'/ }"; fi ;;
    *) _tag_why="it is no ISO date" ;;
  esac
  [ -z "$_tag_why" ] || { echo "HYGIENE — cannot run: SPEC_TAGS_CUTOFF is $SPEC_TAGS_CUTOFF and check 12 has no tagged canon: $_tag_why"; exit 2; }
fi
# ONE awk over the whole population, replacing ~13 forks PER SPEC (measured 42.88s of an 81.77s run
# here; upstream adopter ic measured the same shape at 257.8s of 311s over 356 specs —
# TOOL-aBatchedLintel-1 ports PERF-aSlothfulCapstan-1). The driver is a tagged path stream built in
# the SHELL rather than an `ARGIND` switch: ARGIND is gawk-only, and upstream had a byte cap silently
# not exist under mawk because of it. `M` = tracked and in scope but absent from the worktree,
# `P` = analyse. `[ -f ]` stays a bash builtin so the absent-file finding keeps its position in the
# stream. The canon rides in on `-v canon=`: this kit has ONE nine-line canon and one equality, so it
# needs no canon records in the driver and therefore has no TAB-truncation hazard to guard against.
read_slug_ere
c12_all=$(printf '%s\n' "$FILES" | grep -E "^$M/builds/[^/]+/spec/(.+/)?[0-9]{4}-[0-9]{2}-[0-9]{2}-spec-(($FAM_ALT)-)?($SLUG_ERE)-[0-9]+$REC_TAIL\.md$" || true)
[ "$STAGED" = 1 ] || pop_guard 12 "no spec file under $M/builds/*/spec/" "$(printf '%s\n' "$c12_all" | grep -c . || true)" "$PRE_SPEC"
# TOOL-dPavedRoad-4: `J` = a sibling read for its EDGES only, so the joins see both ends of a pair.
# The build set is the staged SPECS' folders, never FILES, which is the whole listing when the conf
# is staged. Empty in full mode, where every spec is `P`. The set is taken from the same piped stream
# the tagging loop reads, so it costs neither a here-string nor a fork.
c12_sel=$(printf '%s\n' "$c12_all" | grep . | {
mapfile -t _c12l
declare -A _C12B=()
if { [ "$STAGED" = 1 ] || [ "$SCOPED" = 1 ]; } && [ -n "$SPEC_EDGES_CUTOFF" ]; then
  for _cf in ${_c12l[@]+"${_c12l[@]}"}; do
    [ -n "${STAGED_SET[$_cf]+x}" ] || continue
    _b=${_cf#"$M"/builds/}; _C12B["${_b%%/*}"]=1
  done
fi
for f in ${_c12l[@]+"${_c12l[@]}"}; do
  base=${f##*/}; d=${base:0:10}      # spawn-free date extract — this loop sees every spec file
  [ "$d" \< "$SPEC_FORMAT_CUTOFF" ] && continue
  if in_scope "$f"; then             # no-op in full mode; decides the GRADED selection under --staged
    if [ -f "$f" ]; then printf 'P\t%s\n' "$f"; else printf 'M\t%s\n' "$f"; fi
  else
    _b=${f#"$M"/builds/}
    [ -n "${_C12B[${_b%%/*}]+x}" ] && [ -f "$f" ] && printf 'J\t%s\n' "$f"
  fi
done
})
# The scoped run's refusals that need check 12's own selector (TOOL-aTrimmedWait-2): a path it does
# not select, a build it selects nothing of, and a selection the cutoff left with no spec to grade,
# which would print what a clean spec prints.
if [ "$SCOPED" = 1 ]; then
  if [ "$SCOPE_KIND" = spec ]; then
    case $'\n'"$c12_all"$'\n' in *$'\n'"$SCOPE_ARG"$'\n'*) ;; *) echo "HYGIENE — cannot run: --spec '$SCOPE_ARG' names no spec check 12 selects: a dated spec file under $M/builds/<slug>/spec/"; exit 2 ;; esac
  else
    [ -n "$c12_all" ] || { echo "HYGIENE — cannot run: --build '$SCOPE_ARG' holds no spec check 12 selects under $M/builds/$SCOPE_ARG/spec/"; exit 2; }
  fi
  case $'\n'"$c12_sel" in *$'\n'P$'\t'*) ;; *) echo "HYGIENE — cannot run: --$SCOPE_KIND '$SCOPE_ARG' leaves check 12 no spec to grade: every one is dated before SPEC_FORMAT_CUTOFF $SPEC_FORMAT_CUTOFF or absent from the worktree"; exit 2 ;; esac
fi
# TOOL-dBoundRoles-11 S2 - THE PRINCIPLE REGISTRY the fork record's `admitted-by` tag is graded against,
# read as TEXT from the playbook kit's `principles.toml`, found through the kit resolver this engine's
# sibling module carries, since a kit imports no sibling kit. Read only when a graded spec reaches
# FORK_RECORD_CUTOFF, so a corpus the cutoff does not reach spawns nothing. Where no registry resolves,
# an adopter without the playbook kit, the grade checks the tag's SHAPE alone and says so on one line,
# never green silence. The tags ride into the awk space-delimited, so a membership test is one index().
PRINCIPLE_TAGS=""
if [ -n "$FORK_RECORD_CUTOFF" ] && [ -n "$c12_sel" ]; then
  _fr_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$FORK_RECORD_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  if [ "${_fr_n:-0}" -gt 0 ]; then
    if _fr_tags=$("$_PY" -B -c '
import re, sys
sys.path.insert(0, sys.argv[1])
import backlog
try:
    kit = backlog.resolve_kit_dir("playbook", "principles.toml", sys.argv[1])
except LookupError as e:
    sys.exit(str(e))
tags = re.findall(r"(?m)^tag = \"(principle\.[^\"]+)\"", (kit / "principles.toml").read_text(encoding="utf-8"))
if not tags:
    sys.exit("%s holds no principle tag" % (kit / "principles.toml").as_posix())
print(" ".join(tags))' "$HERE" 2>&1); then
      PRINCIPLE_TAGS=" ${_fr_tags%$'\r'} "
    else
      echo "memory-hygiene: note — the §8 fork records' admitted-by tags are graded by SHAPE alone, principle.<seg>, because no principle registry was read: ${_fr_tags//$'\n'/ }"
    fi
  fi
fi
# TOOL-dLinkedLibrary-3 S2 - THE LOOKUP'S CUTOFF, DERIVED and never typed: the committer date of the
# commit whose diff took `<prefix>/codebase-map/reuse_lookup.py` out of the graded tree. A Tier-2 spec dated on
# or after it no longer buys the section 10 probe half with the retired lookup's name, and buys it with
# a reuse scout record's citation instead. DEPL-dBlankedReceipt-5: the cutoff is read from
# the tree being committed - the index under --staged, else HEAD's tree - and from the history of both
# its parents, HEAD and, while a merge is in progress, MERGE_HEAD, so a merge commit is graded as the
# tree it creates. With the file in that tree there is no cutoff yet. With it absent and no deletion in either parent's history,
# a parent whose tree still holds it makes this commit the one taking it out, so no cutoff stands yet, and
# with no parent holding it every spec is past it. A shallow clone cannot see the deletion, so the
# derivation is skipped with one announce line and the arm grades as before, as the base arm below does.
# WHAT IT DOES NOT CHECK: a run that is not staged reads HEAD's tree even mid-merge, and `git log -1` over
# two tips dates a lookup taken out on both sides by the later commit.
c12_lcut=""; c12_lside=""; c12_ltree=""
c12_tips=HEAD; git rev-parse -q --verify MERGE_HEAD >/dev/null 2>&1 && c12_tips='HEAD MERGE_HEAD'
if [ -n "$SPEC10_EVIDENCE_CUTOFF" ] && [ -n "$c12_sel" ]; then
  if [ "$STAGED" = 1 ]; then c12_ltree=$(git ls-files 2>/dev/null)
  else c12_ltree=$(git ls-tree -r --name-only HEAD 2>/dev/null); fi
fi
if [ -n "$SPEC10_EVIDENCE_CUTOFF" ] && [ -n "$c12_sel" ] \
   && ! grep -q '/reuse_lookup\.py$' <<<"$c12_ltree"; then
  if [ "$(git rev-parse --is-shallow-repository 2>/dev/null)" = true ]; then
    echo "memory-hygiene: the §10 lookup cutoff is SKIPPED — this is a shallow repository, whose cut history cannot show the commit that deleted the codebase map's reuse_lookup.py, so §10 probe results are graded as before it." >&2
  else
    # shellcheck disable=SC2086  # c12_tips is one or two fixed words
    c12_lrow=$(git log -1 --diff-filter=D --format='%H %cs' $c12_tips -- '*/reuse_lookup.py' 2>/dev/null || true)
    c12_ldel=${c12_lrow%% *}; c12_lcut=${c12_lrow#* }
    if [ -z "$c12_lrow" ]; then
      c12_lcut=0000-00-00
      for c12_t in $c12_tips; do
        git ls-tree -r --name-only "$c12_t" 2>/dev/null | grep -q '/reuse_lookup\.py$' && c12_lcut=""
      done
    fi
    # A spec ADDED by a commit the deletion is no ancestor of was written where the lookup still served:
    # a branch cut before the deletion and merged after it, so a date alone cannot place it. Its lookup
    # citation still buys the probe half; MERGE_HEAD counts while a merge is being committed, on both sides.
    # shellcheck disable=SC2086  # c12_tips is one or two fixed words
    [ -z "$c12_ldel" ] || c12_lside=$(comm -23 \
      <(git log --format= --name-only --diff-filter=A $c12_tips "^$c12_ldel" -- "$M/builds/*/spec/*" 2>/dev/null | sort -u) \
      <(git log --format= --name-only --diff-filter=A --ancestry-path "^$c12_ldel" $c12_tips -- "$M/builds/*/spec/*" 2>/dev/null | sort -u) \
      | tr '\n' ' ')
  fi
fi
bad12_raw=""
if [ -n "$c12_sel" ]; then
# Every array below is read only up to its own counter (n, ng, q), so entries left from a previous
# file are unreachable and no `delete array` is needed — which also keeps this off a construct whose
# portability would have to be argued rather than read. Interval expressions are spelled out
# character by character for the same reason: on a build that does not honour `{8}` the header regex
# would demand those literal bytes and never match, redding every post-cutoff spec.
bad12_raw=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v canon="$SPEC_CANON" -v canon10="$SPEC_CANON10" -v tagcut="$SPEC_TAGS_CUTOFF" -v canont="$SPEC_CANON_T" -v canon10t="$SPEC_CANON10_T" -v cut10="$SPEC10_CUTOFF" -v mroot="$M" -v discalt="$DISC_ALT" -v scut="$STREAMS_CUTOFF" -v wcut="$SPEC_WITNESS_CUTOFF" -v fcut="$FORK_MARK_CUTOFF" -v icut="$FORK_ITEM_CUTOFF" -v frcut="$FORK_RECORD_CUTOFF" -v preg="$PRINCIPLE_TAGS" -v ecut="$SPEC10_EVIDENCE_CUTOFF" -v pcut="$SPEC10_PROBE_CUTOFF" -v lcut="$c12_lcut" -v lside=" $c12_lside" -v revscopecut="$REV_SCOPE_CUTOFF" -v jcut="$SCOPE_JOIN_CUTOFF" -v fmcut="$SPEC_FAILURE_MODE_CUTOFF" -v edgecut="$SPEC_EDGES_CUTOFF" -v rrows="$READINESS_ROWS" -v bcut="$BASE_RESOLVE_CUTOFF" -v rcut="$READINESS_ROWS_CUTOFF" -v t1cut="$SPEC_TIER1_CUTOFF" -v stg="$STAGED" -v slug="$SLUG_ERE" '
  # ---- The §8 grammar, ONCE for this program (TOOL-dDerivedDocket-31): the documented mark, the
  # ---- F-item opener, and a span resolved by its own mark. Removing code spans and double-quoted
  # ---- spans only DELETES text, so a stray delimiter pairing with a later one can hide a real mark,
  # ---- a false red naming its F-item, and can never forge one. The planning verb spells the same
  # ---- three in its own kit; the marker-contract table is what proves the two agree.
  function check_mark(s) { return (s ~ /RESOLVED \((owner|agent), [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9](, delegated)?\)/) }
  function check_fitem_open(s) { return (s ~ /^- \*\*(FACT-QUESTION[^A-Za-z0-9]+)?F[0-9]+(\*\*| )/ || s ~ /^### (FACT-QUESTION[^A-Za-z0-9]+)?F[0-9]+([^A-Za-z0-9]|$)/) }
  function check_span_mark(s) { gsub(/`[^`]*`/, "", s); gsub(/"[^"]*"/, "", s); gsub(/[[:space:]]+/, " ", s); return check_mark(s) }
  # ---- TOOL-dBoundRoles-11 S1 S2 - THE FORK RECORD, the tail an F-item an `agent` mark resolves carries:
  # ---- `options: <o1> > <o2> · pick: <oN> · admitted-by: <tag>`, read from the span as `check_span_mark`
  # ---- reads it, so a record quoted as an example records nothing. The LAST `options: ` before the first
  # ---- ` · pick: ` opens it, so prose naming options earlier in the span cannot. `ok<TAB>tag` is a record
  # ---- that holds; else `none`, `out<TAB>pick`, `first<TAB>pick<TAB>first option` or `tag<TAB>tag`, the
  # ---- tag graded by SHAPE here and against the registry by the caller. The planning verb spells the
  # ---- same two functions; the marker-contract table is what proves the two agree.
  function check_agent_mark(s) { gsub(/`[^`]*`/, "", s); gsub(/"[^"]*"/, "", s); gsub(/[[:space:]]+/, " ", s); return (s ~ /RESOLVED \(agent, [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9](, delegated)?\)/) }
  function check_fork_record(s,    p, k, o, pre, opts, rest, pick, tag, n, i, hit, opt) {
    gsub(/`[^`]*`/, "", s); gsub(/"[^"]*"/, "", s); gsub(/[[:space:]]+/, " ", s)
    p = index(s, " · pick: "); if (p == 0) return "none"
    pre = substr(s, 1, p - 1); o = 0
    while ((k = index(substr(pre, o + 1), "options: ")) > 0) o += k
    if (o == 0) return "none"
    opts = substr(pre, o + length("options: ")); rest = substr(s, p + length(" · pick: "))
    k = index(rest, " · admitted-by: "); if (k == 0) return "none"
    pick = substr(rest, 1, k - 1); tag = substr(rest, k + length(" · admitted-by: ")); sub(/ .*/, "", tag)
    if (index(opts, " · ") || index(pick, " > ") || pick == "" || tag == "") return "none"
    n = split(opts, opt, / > /)
    for (i = 1; i <= n; i++) if (opt[i] == "") return "none"
    hit = 0; for (i = 1; i <= n; i++) if (opt[i] == pick) hit = 1
    if (!hit) return "out\t" pick
    if (opt[1] != pick) return "first\t" pick "\t" opt[1]
    if (tag !~ /^principle\.[a-z0-9][a-z0-9-]*$/) return "tag\t" tag
    return "ok\t" tag
  }
  # ---- TOOL-dGatedProse-1, CHECK 25: the TRIGGER, as two functions, because the arm calls it once
  # ---- per item and the word test once per stem. Both read the tables the arm builds ONCE from its
  # ---- literals, so the verb list and the kind nouns have one spelling in this file.
  # ---- A stem or a past form matches at a WORD BOUNDARY on both sides of the folded copy. As a bare
  # ---- substring a past form matches inside a camel-case slug, which the fold has lowercased.
  function test_bounded_word(s, w,    q, p, b, a) {
    q = 0
    while ((p = index(substr(s, q + 1), w)) > 0) {
      p += q
      b = (p > 1) ? substr(s, p - 1, 1) : ""
      a = substr(s, p + length(w), 1)
      if (b !~ /[a-z0-9_]/ && a !~ /[a-z0-9_]/) return 1
      q = p
    }
    return 0
  }
  # ---- An item triggers when a verb from the closed list governs it AND one of its backticked tokens
  # ---- has an identifier shape, or, with no such token, a backticked bare word sits beside one of
  # ---- the declared kind nouns. The verb and noun tests read a COPY folded through tolower() with
  # ---- every run of spaces and tabs squeezed to one, so a capitalised verb matches and a phrase the
  # ---- accumulator joined across a wrapped line still meets its other half. The fold is POSIX
  # ---- tolower() and never gawk IGNORECASE, which mawk reads as an ordinary unset variable, leaving
  # ---- the arm case-sensitive there and saying nothing. The SHAPES read each token AS WRITTEN,
  # ---- because shape 4 is a case transition a fold would erase: an underscore, a slash, a dotted
  # ---- word tail, a lowercase letter then an uppercase one, two dashes then a letter. A markdown
  # ---- path is a dotted tail like any other. Never an identifier: a token carrying a space, a
  # ---- family-slug-seq id, a token of dashes and digits. A :<line> citation tail is stripped first.
  function test_retirement(t,    lc, i, v, rest, tok, bare) {
    lc = tolower(t); gsub(/[ \t]+/, " ", lc)
    v = 0
    for (i = 1; i <= rd_ns && !v; i++) if (index(lc, rd_s[i]) > 0) v = 1
    for (i = 1; i <= rd_nw && !v; i++) if (test_bounded_word(lc, rd_w[i])) v = 1
    if (!v) return 0
    bare = 0; rest = t
    while (match(rest, /`[^`]+`/)) {
      tok = substr(rest, RSTART + 1, RLENGTH - 2); rest = substr(rest, RSTART + RLENGTH)
      if (tok ~ /^[A-Za-z]+$/) bare = 1
      if (tok ~ /[ \t]/) continue
      sub(/:[0-9]+(-[0-9]+)?$/, "", tok)
      if (tok ~ ("^[A-Z]+-(" slug ")-[0-9]+$") || tok ~ /^[-0-9]+$/) continue
      if (index(tok, "_") > 0 || index(tok, "/") > 0 || tok ~ /[.][A-Za-z0-9_]+$/ \
          || tok ~ /[a-z][A-Z]/ || tok ~ /--[A-Za-z]/) return 1
    }
    if (!bare) return 0
    for (i = 1; i <= rd_nk; i++) if (index(lc, rd_k[i]) > 0) return 1
    return 0
  }
  function check_meet_payload(tok,    k, p, m) {
    # The twin of design_lib.py`s check_overlap_payload (TOOL-dIndexedDesign-38 S21): 1 where a payload acknowledges.
    if (tok !~ /[\/.]/) return 1
    if (tok ~ /^(GATE_|[{][{]|[$~<"\047])/ || tok ~ /[ *?]/) return 0
    if (tok !~ /\//) return (tok != "." && tok != "..")
    m = split(tok, p, "/"); if (tok ~ /\/$/) { while (m > 0 && p[m] == "") m--; if (m < 2) return 0 }
    for (k = 1; k <= m; k++) if (p[k] == "" || p[k] == "." || p[k] == "..") return 0
    return 1
  }
  # ---- TOOL-dPavedRoad-4: the edge extraction as ONE function, so a `J` sibling read under
  # ---- --staged leaves the same E and U records a `P` spec does, its last field 0 rather than 1.
  # ---- It reads the globals the pass holds (f, body, n, hdr, fdate) and leaves its counters global,
  # ---- so the `P` call site prints the shape findings from them. Returns 1 when the arm is live.
  function extract_edges(mark,    i, L) {
    if (!(edgecut != "" && fdate != "" && fdate >= edgecut)) return 0
    # Four values, all read from what this pass already holds. Nothing re-reads a file.
    eg_slug = f; sub(/\/spec\/.*$/, "", eg_slug); sub(/^.*\//, "", eg_slug)
    eg_uid = ""
    for (i = 1; i <= n; i++) if (body[i] ~ /^# [A-Z][A-Za-z0-9-]* /) {
      eg_uid = body[i]; sub(/^# /, "", eg_uid); sub(/ .*$/, "", eg_uid); break
    }
    # A header carrying something order-shaped that does not conform reads as UNORDERED here, and
    # that is safe rather than silent: gen_build_index.py REFUSES such a value and hygiene check 9
    # runs it, so the tree cannot carry one past the bar.
    eg_ord = ""; eg_p = index(hdr, "· order ")
    if (eg_p > 0) {
      eg_ord = substr(hdr, eg_p + length("· order "))
      sub(/[^0-9].*$/, "", eg_ord)
    }
    eg_in3 = 0; eg_ined = 0; eg_has = 0; eg_n = 0; eg_bad = ""; eg_nb = 0; eg_none = 0
    for (i = 1; i <= n; i++) {
      L = body[i]
      if (L ~ /^## /) { eg_in3 = (L ~ /^## ([0-9]+[.] Non-goals|\[section[.]non-goals\] Non-goals \(OUT\)[ \t]*$)/); eg_ined = 0; continue }
      if (!eg_in3) continue
      if (L ~ /^### /) { eg_ined = (L ~ /^### Edges[ 	]*$/); if (eg_ined) eg_has = 1; continue }
      if (!eg_ined) continue
      if (L ~ /^[ 	]*$/) continue
      if (L ~ /^none[.]?[ 	]*$/) { eg_none = 1; continue }
      if (L !~ /^(-|\*)[ 	]/) continue
      eg_n++
      # The three verbs, and nothing else. A bullet whose head is none of them is a finding rather than
      # a silent skip: a mis-spelled verb is exactly how a declared edge stops being declared.
      if (L ~ /^(-|\*)[ 	]*\*\*overlaps\*\*([ 	]|$)/) {
        # An acknowledgement (TOOL-dIndexedDesign-2 S2) names a unit of another build or a path, which no join
        # here can mirror, so it leaves no record: its shape and a non-empty backticked payload are all it owes.
        if (mark && L !~ /\*\*overlaps\*\*[ 	]+`[^`]*[^` 	][^`]*`/)
          print f " (§3 `### Edges` bullet **overlaps** with no backticked payload: name the other unit id, or the shared path)"
        else if (mark) {
          eg_t = L; sub(/^[^`]*`/, "", eg_t); sub(/`.*$/, "", eg_t)
          if (!check_meet_payload(eg_t))
            print f " (§3 `### Edges` bullet **overlaps** names `" eg_t "`, no path of two segments or a root file and no unit id, so it acknowledges nothing)"
        }
        continue
      }
      if (L !~ /^(-|\*)[ 	]*\*\*(consumes-from|hands-off)\*\*[ 	]/) {
        eg_nb++; eg_h = L; sub(/^(-|\*)[ 	]*/, "", eg_h); sub(/[ 	].*$/, "", eg_h)
        eg_bad = (eg_nb == 1) ? eg_h : eg_bad ", " eg_h
        continue
      }
      eg_v = L; sub(/^(-|\*)[ 	]*\*\*/, "", eg_v); sub(/\*\*.*$/, "", eg_v)
      eg_t = L; sub(/^[^*]*\*\*[^*]*\*\*[ 	]*/, "", eg_t)
      if (eg_t ~ /^`/) { sub(/^`/, "", eg_t); sub(/`.*$/, "", eg_t) }
      else { sub(/[^A-Za-z0-9_-].*$/, "", eg_t) }
      # ONE sentinel byte for all three join classes, with the class name as the first tab field.
      # \001 is the canon-diff excerpt request and \002 is claimed by a sibling; three bytes would
      # be three routes to write and nothing to buy.
      # The bullet PROSE rides along, backtick-joined, so the external-payload arm can ask whether
      # a bullet that says `external` names a sibling in its own words. Two of the four criteria in
      # the measured case never spelled the verb they rested on, which is why that is a real shape.
      eg_pr = ""; eg_rest = L
      while (match(eg_rest, /`[^`]+`/)) {
        eg_pr = eg_pr substr(eg_rest, RSTART + 1, RLENGTH - 2) "`"
        eg_rest = substr(eg_rest, RSTART + RLENGTH)
      }
      print "\003\tE\t" eg_slug "\t" eg_uid "\t" eg_ord "\t" eg_v "\t" eg_t "\t" f "\t" eg_pr "\t" mark
    }
    # The pass REGISTERS this spec, so the joins below can tell "the sibling refused the edge" from
    # "the sibling was never graded" — a Tier-1 spec is `next`-ed above and a grandfathered one
    # never reaches here, and both are legitimate absences rather than disagreements.
    print "\003\tU\t" eg_slug "\t" eg_uid "\t" eg_ord "\t\t\t" f "\t" mark
    return 1
  }
  $1 == "M" { print $2 " (tracked but missing from worktree)"; next }
  $1 != "P" && $1 != "J" { next }
  {
    f = $2
    # ---- the _unfenced fence machine, verbatim: CR strip, marker-matched fences ----
    n = 0; fence = ""
    while ((getline line < f) > 0) {
      sub(/\r$/, "", line)
      if (line ~ /^[[:space:]]*(```|~~~)/) {
        mk = (line ~ /^[[:space:]]*```/) ? "```" : "~~~"
        if (fence == "") { fence = mk; continue }
        if (mk == fence) { fence = ""; continue }
      }
      if (fence != "") continue
      body[++n] = line
    }
    close(f)
    # `body=$(_unfenced "$f")` held this text, and command substitution DROPS trailing newlines, so
    # the old body ended at its last non-empty line. That is load-bearing: the §8 extraction below
    # reproduces `sed "1d;$d"`, whose two deletes act on the CONCATENATED range output, and a body
    # that keeps its trailing blanks moves which line the last delete removes — inventing a finding
    # on a terminal spec whose §8 is the last section.
    while (n > 0 && body[n] == "") n--
    # ---- hdr: head -5 | grep -E "^\*\*Status:\*\* " | head -1, over the UNFENCED body ----
    hdr = ""; lim = (n < 5) ? n : 5
    for (i = 1; i <= lim; i++) if (body[i] ~ /^\*\*Status:\*\* /) { hdr = body[i]; break }
    if (hdr !~ /^\*\*Status:\*\* (OPEN|SPECCED|INPROGRESS|BLOCKED|DEFERRED|CLOSED|WONTDO) · rev-[0-9]+ · [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] · node [a-z] · Tier-[12] · base [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]/) {
      if ($1 == "J") next   # a sibling read for its edges only: the full run grades its shape
      print f " (missing/invalid **Status:** header in lines 1-5)"
      next      # header unparseable — the per-field assertions below have no anchor
    }
    # ---- the FILENAME date, computed once. Not the first date in the PATH: a build folder used to
    # ---- be date-named itself, and matching the whole path grandfathered by the wrong date. Both
    # ---- the streams ratchet and the section canon read this, and BOTH tiers need the streams one,
    # ---- so it is computed above the Tier-1 exit rather than inside the Tier-2 block.
    fbase = f; sub(/^.*\//, "", fbase)
    fdate = ""
    if (match(fbase, /[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]/)) fdate = substr(fbase, RSTART, RLENGTH)
    # ---- TOOL-dPavedRoad-4: a `J` sibling leaves its E and U records, marked 0, and nothing else.
    if ($1 == "J") { if (hdr !~ /Tier-1/) extract_edges(0); next }
    # ---- `<fill:` is the slot opener `gen_build_index.py --new-spec` writes (TOOL-aMendedFleet-20).
    for (i = 1; i <= n; i++) if (body[i] ~ /<FAMILY-slug-seq>|YYYY-MM-DD|<fill:/) { print f " (unfilled skeleton placeholder)"; break }
    if (hdr ~ /^\*\*Status:\*\* WONTDO/ && hdr !~ /base [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]* · ./)
      print f " (WONTDO needs a successor id or reason pointer in the header tail)"
    # ---- streams: the discipline is a SIGNAL, not a directory (1.5). Validated whenever present, on
    # ---- either tier; REQUIRED once the filename date reaches STREAMS_CUTOFF. `streams ` is matched
    # ---- as 8 ASCII bytes rather than by offsetting past the middot separator, whose length in
    # ---- characters-versus-bytes is a property of the awk build and the ambient locale.
    strv = ""
    if (match(hdr, /streams [A-Za-z0-9]+(\+[A-Za-z0-9]+)*/)) strv = substr(hdr, RSTART + 8, RLENGTH - 8)
    if (strv == "") {
      if (scut != "" && fdate != "" && fdate >= scut)
        print f " (filename date " fdate " is on/after STREAMS_CUTOFF " scut " but the header carries no `· streams <value>` segment; legal values: " discalt ")"
    } else {
      nsb = 0; sbad = ""
      ns = split(strv, sv, "+")
      for (si = 1; si <= ns; si++) if (sv[si] !~ "^(" discalt ")$") { nsb++; sbad = (nsb == 1) ? sv[si] : sbad ", " sv[si] }
      if (nsb > 0) print f " (streams value(s) outside the enum: " sbad "; legal values: " discalt ")"
    }
    # ---- acceptance witnesses: once the filename date reaches SPEC_WITNESS_CUTOFF, every
    # ---- acceptance bullet must name something in backticks. BOTH tiers, like the streams ratchet
    # ---- above and unlike the section canon below: a Tier-1 spec is exempt from the canon, not
    # ---- from meaning what it writes. Measured, the widened selector below makes Tier-1 a real
    # ---- population of 55 bullets; a bold-requiring one saw 18 and matched zero in every Tier-1
    # ---- spec in the tree, which would have made the both-tiers claim decorative.
    # ---- SHAPE ONLY: this asserts a bullet NAMES something, never that the named thing exists or
    # ---- that the build satisfied it. memory/TEMPLATE-SPEC.md says so where an author reads it.
    # ---- TOOL-aJoinedCanon-4 HOISTED this loop out of the witness guard, and the hoist is the whole
    # ---- reason the failure-mode arm below has ONE gate rather than two. Written the obvious way
    # ---- its population would be the INTERSECTION of SPEC_WITNESS_CUTOFF and
    # ---- SPEC_FAILURE_MODE_CUTOFF, silently — and worst in the tree that cannot see it, because
    # ---- .memory-tree.conf.example ships the witness key BLANK, so an adopter arming only the new
    # ---- key would receive an arm that never runs while its own key reads as armed.
    # ---- Two liveness booleans, computed once from the same fdate. The loop runs when EITHER is
    # ---- live and is skipped otherwise, so a tree with both keys blank pays what it pays today.
    # ---- At each bullet close the SAME acc string answers two independent questions into two
    # ---- independent lists, each under the predicate of its own arm alone. The union guard is COST,
    # ---- never population: no verdict of either arm can depend on the other key.
    wlive = (wcut != "" && fdate != "" && fdate >= wcut)
    fmlive = (fmcut != "" && fdate != "" && fdate >= fmcut)
    # ---- TOOL-dGatedProse-1: a THIRD liveness boolean, for check 25, and the one that is not a date.
    # ---- It is the base-resolve arm negative test further down, verbatim, so a status word outside the
    # ---- vocabulary is graded rather than dropped. Each LIVE spec leaves an L record, which is what the
    # ---- zero-population notice counts.
    rilive = (hdr !~ /^\*\*Status:\*\* (CLOSED|WONTDO)/)
    if (rilive) print "\004\tL\t" f
    if (wlive || fmlive) {
      inac = 0; lab = ""; acc = ""; wbad = ""; nwb = 0; fmbad = ""; nfm = 0
      for (i = 1; i <= n; i++) {
        L = body[i]
        if (L ~ /^## /) {
          if (inac && lab != "") {
            if (wlive && acc !~ /`[^`]+`/) { nwb++; wbad = (nwb == 1) ? lab : wbad ", " lab }
            if (fmlive && index(tolower(acc), "red when:") == 0) { nfm++; fmbad = (nfm == 1) ? lab : fmbad ", " lab }
          }
          inac = (L ~ /^## ([0-9]+[.]|\[section[.]acceptance\]) Acceptance criteria[ 	]*$/); lab = ""; acc = ""; continue
        }
        if (!inac) continue
        # After the label, ANY non-alphanumeric byte or end of line. Spelling the separators as an
        # alternation is how a multibyte em-dash reached this file as mojibake once: those bytes
        # cross the writing tool, the shell and the awk regex parser, and only the last of the
        # three has an opinion about encoding. A negated class needs no such opinion, and it takes
        # all three real label forms in the corpus at once.
        # The list marker is now REQUIRED unless the label sits at column 0. Without that, a
        # hard-wrapped continuation opening with a cross-reference -- a line beginning
        # AC1-AC3 all red -- was read as a new head: it closed the real bullet early and
        # invented a phantom one, so a spec whose every criterion carried a witness could red
        # naming a label the file does not contain.
        if (L ~ /^([ 	]*(-|\*)[ 	]*)?(\*\*)?AC[0-9]+[a-z]?(\*\*)?([^A-Za-z0-9]|$)/) {
          if (lab != "") {
            if (wlive && acc !~ /`[^`]+`/) { nwb++; wbad = (nwb == 1) ? lab : wbad ", " lab }
            if (fmlive && index(tolower(acc), "red when:") == 0) { nfm++; fmbad = (nfm == 1) ? lab : fmbad ", " lab }
          }
          lab = L; sub(/^[ 	]*(-|\*)?[ 	]*(\*\*)?/, "", lab); sub(/[^A-Za-z0-9].*$/, "", lab)
          acc = L; continue
        }
        if (lab != "") acc = acc " " L
      }
      if (inac && lab != "") {
        if (wlive && acc !~ /`[^`]+`/) { nwb++; wbad = (nwb == 1) ? lab : wbad ", " lab }
        if (fmlive && index(tolower(acc), "red when:") == 0) { nfm++; fmbad = (nfm == 1) ? lab : fmbad ", " lab }
      }
      if (nwb > 0)
        print f " (acceptance bullets naming no backticked witness, required at/after SPEC_WITNESS_CUTOFF): " wcut " -- " wbad
      # ---- TOOL-aJoinedCanon-4: every criterion names the BREAK that would turn it red. One marker,
      # ---- one spelling, matched case-insensitively as a substring over the accumulated bullet, so
      # ---- the clause may sit on a continuation line and there is no regex dialect surface at all.
      # ---- No N/A and no second form, which is the ruling the acceptance ledger itself makes, one level up: a
      # ---- third form is how an evidence field becomes a checkbox exercise. A criterion whose break
      # ---- is merely its own negation costs one clause to write, and the author discovering that
      # ---- the negation is all there is IS the finding.
      if (nfm > 0)
        print f " (acceptance bullets naming no failure mode, required at/after SPEC_FAILURE_MODE_CUTOFF " fmcut "): " fmbad
    }
    # ---- TOOL-aJoinedCanon-3: a §2 scope item names the criterion that OBSERVES it, spelled AC
    # ---- followed by digits, or carries the marker NOT OBSERVED and a reason. ONE escape spelling,
    # ---- deliberately not widened: a false red names its own remedy, a false pass is silent.
    # ---- OUTSIDE the witness guard that closes on the brace above, at the same nesting level, and
    # ---- reading jcut and no other key. Nested inside it this arm would grade the INTERSECTION of
    # ---- two cutoffs, dead for any adopter arming this key while the witness key sits blank --
    # ---- which is what the shipped example ships -- and dead invisibly, because this key would read
    # ---- as armed. AC11 is the local witness; the corpus cannot show it, since both keys hold dates
    # ---- every graded spec clears.
    # ---- BOTH headings by TEXT, never by ordinal, and silent unless both are present. That is a
    # ---- defect this corpus already paid for: two closed Tier-1 specs number their criteria under
    # ---- §5 and carry Gates at §6, so an ordinal population reds a spec that is legal under the
    # ---- format. The regexes are the sibling witness arm above, one phrase changed.
    # ---- An ITEM is a column-0 bullet plus every following line to the next column-0 bullet, the
    # ---- next `## ` or the next `### `, so an item may enumerate its criteria as SUB-bullets and
    # ---- still be graded as one. Fenced lines never arrive: body[] is built by the fence machine.
    # ---- TOOL-dGatedProse-1 HOISTED the accumulator out of this arm. It runs under a guard that is
    # ---- the UNION of its two consumers, this arm by jcut and check 25 by liveness, and each consumer
    # ---- then applies its OWN condition to the shared items. This arm keeps its composite condition
    # ---- byte for byte, both headings included, so no check-12 verdict moves; check 25 does not
    # ---- inherit the Acceptance heading, which has nothing to do with whether a spec answered for
    # ---- what it retires. A third consumer adds its own disjunct to the guard AND ships a fixture
    # ---- arming only its own population, or it reads as live and runs dead.
    if ((jcut != "" && fdate != "" && fdate >= jcut) || rilive) {
      sj_hasS = 0; sj_hasA = 0
      for (i = 1; i <= n; i++) {
        if (body[i] ~ /^## ([0-9]+[.]|\[section[.]scope\]) Scope \(IN\)[ 	]*$/) sj_hasS = 1
        else if (body[i] ~ /^## ([0-9]+[.]|\[section[.]acceptance\]) Acceptance criteria[ 	]*$/) sj_hasA = 1
      }
      sj_ni = 0
      if (sj_hasS) {
        sj_in = 0; sj_open = 0
        for (i = 1; i <= n; i++) {
          L = body[i]
          if (L ~ /^## /) { sj_in = (L ~ /^## ([0-9]+[.]|\[section[.]scope\]) Scope \(IN\)[ 	]*$/); sj_open = 0; continue }
          if (!sj_in) continue
          if (L ~ /^### /) { sj_open = 0; continue }
          if (L ~ /^(-|\*)[ 	]/) {
            sj_ni++; sj_txt[sj_ni] = L; sj_open = 1
            sj_l = L; sub(/^(-|\*)[ 	]*(\*\*)?/, "", sj_l)
            if (sj_l ~ /^S[0-9]/) { sub(/[^A-Za-z0-9].*$/, "", sj_l); sj_lbl[sj_ni] = sj_l }
            else sj_lbl[sj_ni] = "item " sj_ni
          } else if (sj_open && sj_ni > 0) sj_txt[sj_ni] = sj_txt[sj_ni] " " L
        }
      }
      if (jcut != "" && fdate != "" && fdate >= jcut && sj_hasS && sj_hasA) {
        sj_bad = ""; sj_nb = 0
        for (i = 1; i <= sj_ni; i++) {
          if (sj_txt[i] ~ /(^|[^A-Za-z0-9])AC[0-9]/) continue
          if (index(sj_txt[i], "NOT OBSERVED") > 0) continue
          sj_nb++; sj_bad = (sj_nb == 1) ? sj_lbl[i] : sj_bad ", " sj_lbl[i]
        }
        if (sj_nb > 0)
          print f " (scope items naming neither an acceptance criterion nor NOT OBSERVED, required at/after SCOPE_JOIN_CUTOFF " jcut "): " sj_bad
      }
      # ---- TOOL-dGatedProse-1 -- CHECK 25, a retirement answers for its readers. A §2 item the
      # ---- trigger fires on carries **Readers:**, then by name:, then by value:, on its opening line
      # ---- or any line beneath it. The TRIGGER decides where a clause is REQUIRED and the MARKER
      # ---- decides where one is GRADED, so a voluntary clause with a broken half reds too. The
      # ---- population is check 12 selection filtered LIVE, with NO cutoff key of its own: a blank
      # ---- SPEC_FORMAT_CUTOFF disarms it with the rest of check 12, which the engine announces
      # ---- outside that block.
      # ---- SHAPE AND RESOLUTION, NEVER COMPLETENESS. The by-value half is graded by PRESENCE, a
      # ---- backticked token or NO VALUE READERS and a reason. The by-name half is graded by
      # ---- RESOLUTION, and this arm resolves nothing: it emits each backticked name as a T record
      # ---- and the post-pass resolves the batch. Neither half is graded for completeness, because a
      # ---- reader the author never typed cannot be seen from here, and TOOL-dLoggedFlight-22 at rev-3
      # ---- is the control: it missed three readers and every name it did list resolves. Both escapes
      # ---- are taken on trust. The markers and the escapes are EXACT bytes: a case slip there is a
      # ---- false red whose message prints the answer, where a slip in the trigger is a silent pass.
      if (rilive && sj_hasS) {
        # ONE literal per table, and the kind nouns sit immediately beside the verb list: a verb table
        # and a noun table in two carriers can disagree, and no refusal can make them agree.
        if (!rd_init) {
          rd_ns = split("retires|is replaced by|are replaced by|removes|deletes|drops|no longer exists|no longer carries|no longer reads|stops being|ceases|goes away|leaves the layouts|leaves the set|leaves the vocabulary", rd_s, "|")
          rd_nw = split("retire|delete|remove|drop|retired|replaced|removed|deleted|dropped", rd_w, "|")
          rd_nk = split("row kind|vocabulary member|status value|enum value|status token|phase name", rd_k, "|")
          rd_init = 1
        }
        rd_nc = 0; rd_bnc = ""; rd_nn = 0; rd_bnn = ""; rd_nv = 0; rd_bnv = ""; rd_na = 0; rd_bna = ""
        for (i = 1; i <= sj_ni; i++) {
          rd_t = sj_txt[i]; rd_l = sj_lbl[i]
          rd_p = index(rd_t, "**Readers:**")
          if (rd_p == 0) {
            if (test_retirement(rd_t)) { rd_nc++; rd_bnc = (rd_nc == 1) ? rd_l : rd_bnc ", " rd_l }
            continue
          }
          rd_c = substr(rd_t, rd_p + length("**Readers:**"))
          rd_q = index(rd_c, "by name:")
          if (rd_q == 0) {
            rd_nn++; rd_bnn = (rd_nn == 1) ? rd_l : rd_bnn ", " rd_l
            if (index(rd_c, "by value:") == 0) { rd_nv++; rd_bnv = (rd_nv == 1) ? rd_l : rd_bnv ", " rd_l }
            continue
          }
          rd_c = substr(rd_c, rd_q + length("by name:"))
          rd_r = index(rd_c, "by value:")
          if (rd_r == 0) { rd_nv++; rd_bnv = (rd_nv == 1) ? rd_l : rd_bnv ", " rd_l; continue }
          rd_hn = substr(rd_c, 1, rd_r - 1); rd_hv = substr(rd_c, rd_r + length("by value:"))
          # An escape needs a REASON, at least one non-space byte after it, so the bare escape with
          # nothing after it is an unanswered half and not its answer.
          rd_e = index(rd_hv, "NO VALUE READERS")
          if (rd_hv !~ /`[^`]+`/ && !(rd_e > 0 && substr(rd_hv, rd_e + length("NO VALUE READERS")) ~ /[^ \t]/)) {
            rd_na++; rd_bna = (rd_na == 1) ? rd_l : rd_bna ", " rd_l
          }
          rd_e = index(rd_hn, "READER NOT IN TREE")
          rd_esc = (rd_e > 0 && substr(rd_hn, rd_e + length("READER NOT IN TREE")) ~ /[^ \t]/) ? 1 : 0
          # Each by-name token is normalised twice and no further: a :<line> citation tail and a
          # trailing () are stripped. A token either strip EMPTIES is prose and is set aside HERE,
          # before the pattern file, because an empty pattern does not reliably match nothing.
          while (match(rd_hn, /`[^`]+`/)) {
            rd_k1 = substr(rd_hn, RSTART + 1, RLENGTH - 2); rd_hn = substr(rd_hn, RSTART + RLENGTH)
            sub(/:[0-9]+(-[0-9]+)?$/, "", rd_k1); sub(/\(\)$/, "", rd_k1); gsub(/\t/, " ", rd_k1)
            if (rd_k1 != "") print "\004\tT\t" f "\t" rd_l "\t" rd_esc "\t" rd_k1
          }
        }
        if (rd_nc > 0)
          print "\004\tS\t" f " (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): " rd_bnc
        if (rd_nn > 0)
          print "\004\tS\t" f " (§2 items whose **Readers:** clause carries no by name: half; write by name: and the readers that spell the name, or READER NOT IN TREE and a reason): " rd_bnn
        if (rd_nv > 0)
          print "\004\tS\t" f " (§2 items whose **Readers:** clause carries no by value: half after its by name:; write by value: and the readers of the value, or NO VALUE READERS and a reason): " rd_bnv
        if (rd_na > 0)
          print "\004\tS\t" f " (§2 items whose **Readers:** by value: half names no backticked reader and carries no NO VALUE READERS followed by a reason): " rd_bna
      }
      for (i = 1; i <= sj_ni; i++) { delete sj_txt[i]; delete sj_lbl[i] }
    }
    # ---- TOOL-cSettledDocket-3: these two run for EVERY TIER, so they sit ABOVE the Tier-1 cut.
    # ---- TEMPLATE-SPEC calls the fork rule machine-checked; it was checked on Tier-2 alone because
    # ---- `next` is a PREFIX cut and both assertions sat behind it. Moving the cut cannot fix that:
    # ---- the two blocks that must STAY Tier-2-only (the section canon, the empty-body test) sit
    # ---- between the cut and these, so no placement runs these two while skipping those. Hoisted.
    # ---- header rev vs the §9 high-water. The range CLOSES on the next `## ` heading. Without that
    # ---- close it ran to the end of the body, so any rev-N below §9 -- in §10, or in later prose --
    # ---- raised the high-water and a header rev counted as logged whenever a larger number appeared
    # ---- anywhere further down. Reproduced at 99 against a true 1.
    # ---- A VERDICT change, measured before it landed: closing the range can only produce MORE
    # ---- findings, and over the real corpus it changes 0 of 22 in-scope specs. Nobody paid, so the
    # ---- two fixtures in the self-test are the only evidence this works -- one per sub-path, since
    # ---- the branch fires both when §9 logs a SMALLER rev and when it logs NONE.
    # ---- (No apostrophe below this line: the whole awk program is one single-quoted shell string.)
    k = "· rev-"; p = index(hdr, k); hrev = ""
    if (p > 0) { t = substr(hdr, p + length(k)); sp = index(t, " "); hrev = (sp > 0) ? substr(t, 1, sp - 1) : t }
    in9 = 0; seen = 0; mx = 0
    for (i = 1; i <= n; i++) {
      L = body[i]
      if (L ~ /^## ([0-9]+[.] Revision log|\[section[.]revision-log\] Revision log[ \t]*$)/) in9 = 1
      else if (in9 && L ~ /^## /) in9 = 0
      if (in9) while (match(L, /rev-[0-9]+/)) {
        v = substr(L, RSTART + 4, RLENGTH - 4) + 0
        if (!seen || v > mx) mx = v
        seen = 1; L = substr(L, RSTART + RLENGTH)
      }
    }
    if (!seen || hrev + 0 > mx) print f " (header rev-" hrev " not logged in the §9 Revision log)"
    # ---- TOOL-aJoinedCanon-11: the `base` sha resolves to a real commit. ABOVE the Tier-1 cut, in
    # ---- the every-tier band, because `base` is a status-header field BOTH tiers carry. The section
    # ---- canon sentinel sits below that cut and this arm deliberately does not copy the
    # ---- placement: `next` is a PREFIX cut, so below it every Tier-1 spec would go unresolved while
    # ---- this key still read as armed, and four of the eleven units in this build are Tier-1.
    # ---- TERMINAL specs are excluded. A landed record is frozen and this repo does not rewrite one
    # ---- to clear a hit, so the population is the specs a build can still change.
    # ---- The arm RESOLVES NOTHING here: it emits a sentinel and the post-pass batches every sha
    # ---- through ONE `git cat-file --batch-check`. A fork per spec is the shape this batched awk
    # ---- was built to delete.
    if (bcut != "" && fdate != "" && fdate >= bcut && hdr !~ /^\*\*Status:\*\* (CLOSED|WONTDO)/) {
      bp = index(hdr, "· base "); bsha = ""
      if (bp > 0) { bsha = substr(hdr, bp + length("· base ")); sub(/[^0-9a-fA-F].*$/, "", bsha) }
      if (bsha != "" && stg == 0) print "	" f "	" bsha
    }
    # ---- TOOL-aJoinedCanon-1: a §9 entry names WHAT it moved. Sits here, at the same nesting depth
    # ---- as the high-water walk above and so OUTSIDE every other guard, with revscopecut as its ONLY
    # ---- date guard. Nesting it inside a sibling cutoff block would make its real population an
    # ---- intersection of two keys while its own key still read as armed -- the class this build
    # ---- exists to close, and the shape of both of its own audit blockers. Being above the
    # ---- `hdr ~ /Tier-1/ next` cut makes it a both-tiers arm for free, as the two walks above are.
    # ---- PER ENTRY, not per line: this corpus wraps §9 at its house width and puts the detail in the
    # ---- wrap, so a line-oriented predicate marks about 30% of lines and reds half the specs that
    # ---- already do the right thing. Folding continuations halves that. rev-1 is EXEMPT: a first
    # ---- draft moved the whole document, so a scope list on it names everything and says nothing.
    # ---- The section-sign half is index()+substr() rather than a regex because the byte is multibyte
    # ---- and length() returns 2 on a byte-oriented awk and 1 on gawk in a UTF-8 locale; substr counts
    # ---- in whatever unit length just returned, so the pair is consistent in either interpreter.
    # ---- The words half lowers the entry and needs the word section, whitespace, then a digit, so a
    # ---- capitalised word and a wrap between the two count and the plural alone does not.
    # ---- (No apostrophe below this line: the whole awk program is one single-quoted shell string.)
    if (revscopecut != "" && fdate != "" && fdate >= revscopecut) {
      rs_in9 = 0; rs_ne = 0
      for (i = 1; i <= n; i++) {
        L = body[i]
        if (L ~ /^## ([0-9]+[.] Revision log|\[section[.]revision-log\] Revision log[ \t]*$)/) { rs_in9 = 1; continue }
        if (rs_in9 && L ~ /^## /) rs_in9 = 0
        if (!rs_in9) continue
        # The optional list marker is what stops an INDENTED continuation opening a phantom entry --
        # the same defect the acceptance-witness selector above records against its own label.
        if (L ~ /^([ 	]*(-|\*)[ 	]*)?(\*\*)?rev-[0-9]+/) {
          rs_ne++; rs_txt[rs_ne] = L
          rs_v = L; sub(/^[ 	]*(-|\*)?[ 	]*(\*\*)?rev-/, "", rs_v); sub(/[^0-9].*$/, "", rs_v)
          rs_num[rs_ne] = rs_v + 0
        } else if (rs_ne > 0 && L !~ /^[ 	]*$/) rs_txt[rs_ne] = rs_txt[rs_ne] " " L
      }
      rs_bad = ""; rs_nb = 0
      for (i = 1; i <= rs_ne; i++) {
        if (rs_num[i] < 2) continue
        rs_E = rs_txt[i]; rs_p = index(rs_E, "§")
        rs_has = (rs_p > 0 && substr(rs_E, rs_p + length("§"), 1) ~ /[0-9]/) || (rs_E ~ /(^|[^A-Za-z0-9])(S|AC)[0-9]/) || (tolower(rs_E) ~ /(^|[^a-z0-9])section[[:space:]]+[0-9]/)
        if (!rs_has) { rs_nb++; rs_bad = (rs_nb == 1) ? "rev-" rs_num[i] : rs_bad ", rev-" rs_num[i] }
      }
      if (rs_nb > 0)
        print f " (revision entries naming no section, scope id or acceptance id, required at/after REV_SCOPE_CUTOFF " revscopecut "): " rs_bad
      for (i = 1; i <= rs_ne; i++) { delete rs_txt[i]; delete rs_num[i] }
    }
    # ---- terminal status needs a resolved §8. Reproduces `sed -n "/A/,/B/p" | sed "1d;$d"`: the
    # ---- range RESTARTS on a later opener, runs to EOF when §9 never follows, and yields nothing
    # ---- when shorter than three lines because both deletes land inside it.
    if (hdr ~ /^\*\*Status:\*\* CLOSED/ || hdr ~ /^\*\*Status:\*\* WONTDO/) {
      q = 0; inr = 0
      for (i = 1; i <= n; i++) {
        L = body[i]
        if (!inr) { if (L ~ /^## ([0-9]+[.] Open questions|\[section[.]open-questions\] Open questions[ \t]*$)/) { inr = 1; rng[++q] = L } }
        else { rng[++q] = L; if (L ~ /^## ([0-9]+\.|\[section[.][a-z-]+\]) /) inr = 0 }
      }
      # TEMPLATE-SPEC promises TWO ways for a terminal spec to satisfy §8: it reads `none`, OR every
      # question is marked RESOLVED in place. Only the first was ever implemented, so the documented
      # second option was unreachable and a fully-resolved spec could not go CLOSED — a rule the doc
      # states and the gate does not enforce is the same false-claim class this catalogue exists for.
      q8 = ""; items = 0; resolved = 0
      for (i = 2; i <= q - 1; i++) {
        if (rng[i] ~ /^[[:space:]]*$/) continue
        if (q8 == "") { q8 = rng[i]; gsub(/^[[:space:]]+|[[:space:]]+$/, "", q8); q8 = tolower(q8) }  # TRIMMED AND LOWERCASED, matching the sibling reader byte for byte: it lowercases
        # its own opening line, so testing the RAW line here made `None`, `NONE` and a lowercase
        # `n/a` a none-form to one reader and not to the other - and the planning verb then routed
        # a run at READY on a spec this gate reds.
        # An ITEM is a list bullet OR a `###` sub-head; prose between items is commentary and is not
        # graded. TEMPLATE-SPEC sanctions both forms in as many words — "One fork per bullet or ###
        # sub-head" — and only the bullet was ever counted, so a spec that used sub-heads scored zero
        # items, could never satisfy `items == resolved`, and could never go terminal no matter how
        # thoroughly its forks were answered. That is the same false-claim class as the note directly
        # above, one level down: the doc offered two shapes and the gate implemented one.
        if (rng[i] ~ /^[[:space:]]*[-*][[:space:]]/ || rng[i] ~ /^###[[:space:]]/) {
          items++
          if (rng[i] ~ /RESOLVED/) resolved++
        }
      }
      # ---- THE TIGHTENED READER, gated by FORK_MARK_CUTOFF. Two defects in the loose form above,
      # ---- both live when this was written. First, `rng[i] ~ /RESOLVED/` grades only the line an
      # ---- item OPENS with, and in this corpus the mark almost never sits there — measured over the
      # ---- tracked specs, 246 of 339 items carry a conforming mark and nearly all of them carry it on
      # ---- a continuation line — so `items == resolved` was reachable mainly through the first-line
      # ---- escape beside it. Second, ANY first line starting `none` ended the question, so an
      # ---- unresolved bullet below a none form was invisible; and any prose containing the word
      # ---- resolved the section, including a sentence saying a fork was NOT resolved.
      # ---- So the walk is per ITEM, an item being its opening line PLUS its continuation lines, and
      # ---- the mark is the DOCUMENTED shape: the word, then a parenthesised attribution whose first
      # ---- field is the resolver class, whose second is a date, and whose optional third is the
      # ---- delegation qualifier. The regex is a `/.../` LITERAL rather than a -v string on purpose:
      # ---- awk processes escapes in a -v assignment, which turned `\(` into a group and made the
      # ---- sibling reader match nothing at all when it was written that way first.
      # ONE STRING for the mark, so a WRAPPED mark still matches — twelve tracked specs wrap one,
      # which is the house style of this corpus at its line width, and a line-by-line match called every
      # one of them unresolved.
      #
      # AND NOT A PER-ITEM WALK, which is the harder half and was measured wrong before it was
      # measured right. A per-item walk has to tell a FORK bullet from an OPTION bullet, and this
      # corpus does not distinguish them: of 287 section-8 bullets, 69 carry descriptive labels, and
      # among those are both resolved forks and genuinely OPEN ones. So a label-shape discriminator
      # UNDER-counts and lets a real open fork pass, which is worse than the over-counting it would
      # replace — and the over-counting was not theoretical either: a per-item walk called a RESOLVED
      # fork unresolved on a live tracked spec whose three option bullets each demanded a mark.
      #
      # What is graded is therefore what can be: a section with items and NO conforming mark
      # anywhere. An unresolved fork below a none line that looks honest is NOT detectable here and
      # is parked rather than implied away.
      bblob = ""; bitems = 0
      for (i = 2; i <= q - 1; i++) {
        L = rng[i]
        if (L ~ /^[[:space:]]*$/) continue
        bblob = bblob " " L
        if (L ~ /^[[:space:]]*[-*][[:space:]]/ || L ~ /^###[[:space:]]/) bitems++
      }
      # WHITESPACE SQUEEZED FIRST. Marks wrap INSIDE the parenthesis in this corpus - `RESOLVED
      # (owner,` then a 2-space-indented continuation - so a raw join yields three spaces where the
      # grammar wants one, and all fourteen wrapped marks still missed. The sibling reader trims
      # every line as it reads, which is why it did not need this; squeezing here makes the two
      # provably agree instead of agreeing by coincidence.
      gsub(/[[:space:]]+/, " ", bblob)
      bmark = check_mark(bblob)
      if (q == 0)
        print f " (terminal Status and no Open questions section found — silence and a resolved fork are the same byte without this)"
      # ---- TOOL-dDerivedDocket-31: THE PER-ITEM READING, forward-only behind FORK_ITEM_CUTOFF, and it
      # ---- supersedes the section-wide one above for every spec it reaches. The regular shape is what
      # ---- the withdrawn walk lacked: an F-item OPENS on a column-0 `- **F<n>` bullet or a `### F<n>`
      # ---- sub-head, the FACT-QUESTION prefix admitted before the id, and its SPAN runs to the next
      # ---- F-item, so option bullets belong to their fork and never demand a mark of their own. Each
      # ---- span is matched as ONE squeezed string, so a wrapped mark still counts, and code spans and
      # ---- double-quoted spans are removed first, so a mark QUOTED as an example resolves nothing.
      # ---- On a Tier-1 spec the shape is graded HERE, because the shape arm below the Tier-1 cut is
      # ---- Tier-2 only and the planning verb grades both tiers the same way.
      # ---- NOT SEEN: a fork written as a plain bullet INSIDE another F-item span is part of that span.
      else if (icut != "" && fdate != "" && fdate >= icut) {
        fi_n = 0; fi_plain = 0; fi_nb = 0; fi_bad = ""
        for (i = 2; i <= q - 1; i++) {
          L = rng[i]
          if (L ~ /^[[:space:]]*$/) continue
          if (check_fitem_open(L)) {
            fi_n++; fi_sp[fi_n] = L; fi_id[fi_n] = "F-item " fi_n
            if (match(L, /F[0-9]+/)) fi_id[fi_n] = substr(L, RSTART, RLENGTH)
            continue
          }
          if (fi_n == 0) { if (L ~ /^[-*][[:space:]]/ || L ~ /^###[[:space:]]/) fi_plain++ }
          else fi_sp[fi_n] = fi_sp[fi_n] " " L
        }
        if (fi_n == 0 && bitems == 0) {
          if (q8 !~ /^none/ && q8 !~ /^n\/a/)
            print f " (terminal Status and a §8 carrying neither an item nor a none form, at/after FORK_ITEM_CUTOFF " icut "; a hollow section and a resolved one are the same byte)"
        } else {
          if ((fi_n == 0 || fi_plain > 0) && hdr ~ /Tier-1/)
            print f " (terminal Status and a §8 whose forks are not all F-items, at/after FORK_ITEM_CUTOFF " icut "; a bullet or sub-head outside every F-item span is graded by nothing)"
          for (k = 1; k <= fi_n; k++)
            if (!check_span_mark(fi_sp[k])) { fi_nb++; fi_bad = (fi_nb == 1) ? fi_id[k] : fi_bad ", " fi_id[k] }
          if (fi_nb > 0)
            print f " (terminal Status, §8 F-items carrying no conforming resolution mark in their own span, at/after FORK_ITEM_CUTOFF " icut "): " fi_bad
          # ---- TOOL-dBoundRoles-11 S2: THE FORK RECORD, from FORK_RECORD_CUTOFF, over each span an
          # ---- `agent` mark resolves. An `owner` mark is never graded: the pick of the owner is theirs.
          if (frcut != "" && fdate >= frcut) {
            for (k = 1; k <= fi_n; k++) {
              if (!check_agent_mark(fi_sp[k])) continue
              fr = check_fork_record(fi_sp[k]); split(fr, frf, "\t")
              if (fr == "none")
                print f " (terminal Status, §8 " fi_id[k] " carries an agent mark and no fork record, at/after FORK_RECORD_CUTOFF " frcut ": the span owes options: <o1> > <o2> · pick: <o1> · admitted-by: principle.<tag>)"
              else if (frf[1] == "out")
                print f " (terminal Status, §8 " fi_id[k] " fork record, at/after FORK_RECORD_CUTOFF " frcut "): pick " frf[2] " is not an admitted option"
              else if (frf[1] == "first")
                print f " (terminal Status, §8 " fi_id[k] " fork record, at/after FORK_RECORD_CUTOFF " frcut "): pick " frf[2] " is not the first of its ranking " frf[3]
              else if (frf[1] == "tag")
                print f " (terminal Status, §8 " fi_id[k] " fork record, at/after FORK_RECORD_CUTOFF " frcut "): admitted-by " frf[2] " is not a principle.<seg> tag"
              else if (preg != "" && index(preg, " " frf[2] " ") == 0)
                print f " (terminal Status, §8 " fi_id[k] " fork record, at/after FORK_RECORD_CUTOFF " frcut "): admitted-by " frf[2] " is no tag the principle registry holds"
            }
          }
        }
      }
      else if (fcut != "" && fdate != "" && fdate >= fcut) {
        # ---- A §8 with NO items and NO none form REFUSES, which the owner ratified: it is the only
        # ---- genuinely undecided population, it is reached through the empty-first-line branch, and
        # ---- an empty population passing is the shape this repo refuses by name everywhere else.
        if (bitems == 0) {
          if (q8 !~ /^none/ && q8 !~ /^n\/a/)
            print f " (terminal Status and a §8 carrying neither an item nor a none form, at/after FORK_MARK_CUTOFF " fcut "; a hollow section and a resolved one are the same byte)"
        # SAME RULE AS THE SIBLING READER: with items present, only a MARK resolves the section. The
        # opening line used to vote here too, and `/^none/` matches "none of the forks below are
        # resolved" - a denial - once the line is lowercased.
        } else if (!bmark)
          print f " (terminal Status, §8 carries items and no conforming resolution mark anywhere, at/after FORK_MARK_CUTOFF " fcut ")"
      }
      else if (q8 != "" && q8 !~ /^none/ && q8 !~ /^n\/a/ && !(items > 0 && items == resolved))
        print f " (terminal Status with unresolved §8 Open questions)"
    }

    # ---- TOOL-aRoutedQuill-1: THE TIER-1 MICRO-SPEC CANON, graded by heading TEXT, never by number.
    # ---- Above the Tier-1 cut, since this arm is the only one here that grades Tier-1 alone, and
    # ---- guarded by t1cut alone so its population is never an intersection with a sibling key. It
    # ---- reads one file and joins nothing, so it runs under --staged as the other shape arms do.
    # ---- The titles come from canon10 with each line stripped of its numbered prefix, so they keep
    # ---- one spelling in this file; Production-readiness checklist and Reuse audit are optional.
    # ---- Four classes: a heading not shaped as a numbered title, or naming no canonical title, is
    # ---- NOT CANONICAL; a canonical title whose canon index does not strictly rise is OUT OF ORDER,
    # ---- which catches a duplicate too; a required title never seen is MISSING; a section with no
    # ---- non-blank line before the next heading is EMPTY, the empty-body walk test below.
    # ---- What it does NOT check: what a section SAYS. A hollow one passes, as on Tier-2.
    taglive = (tagcut != "" && fdate != "" && fdate >= tagcut)
    # ---- At/after SPEC_TAGS_CUTOFF the tagged canon stands in for the numbered one: a heading is
    # ---- canonical by its tag AND its title, and a numbered one is NOT CANONICAL (TOOL-dIndexedDesign-9 S3).
    if (t1cut != "" && fdate != "" && fdate >= t1cut && hdr ~ /Tier-1/) {
      t1n = split(taglive ? canon10t : canon10, t1ln, "\n")
      for (i = 1; i <= t1n; i++) { t1t = t1ln[i]; sub(/^## ([0-9]+[.]|\[section[.][a-z-]+\]) /, "", t1t); t1title[i] = t1t; t1seen[i] = 0 }
      t1nc = ""; t1oo = ""; t1em = ""; t1mi = ""; t1last = 0; t1s = ""; t1cnt = 0
      for (i = 1; i <= n + 1; i++) {
        L = (i <= n) ? body[i] : "## "
        if (L !~ /^## /) { if (t1s != "" && L ~ /[^ \t]/) t1cnt++; continue }
        if (t1s != "" && t1cnt == 0) t1em = t1em (t1em == "" ? "" : ", ") t1s
        if (i > n) break
        t1s = L; sub(/^## ([0-9]+[.]|\[section[.][a-z-]+\]) /, "", t1s); sub(/[ \t]+$/, "", t1s); t1cnt = 0
        t1k = 0; t1w = L; sub(/[ \t]+$/, "", t1w)
        if (taglive ? L ~ /^## \[/ : L ~ /^## [0-9]+[.] /) for (j = 1; j <= t1n; j++) if (t1title[j] == t1s && (!taglive || t1ln[j] == t1w)) { t1k = j; break }
        if (!t1k) { t1s = L; t1nc = t1nc (t1nc == "" ? "" : ", ") L; continue }
        if (t1k <= t1last) t1oo = t1oo (t1oo == "" ? "" : ", ") t1s
        else t1last = t1k
        t1seen[t1k] = 1
      }
      for (j = 1; j <= t1n; j++)
        if (!t1seen[j] && t1title[j] != "Production-readiness checklist" && t1title[j] != "Reuse audit")
          t1mi = t1mi (t1mi == "" ? "" : ", ") t1title[j]
      t1msg = ""
      if (t1mi != "") t1msg = "missing: " t1mi
      if (t1oo != "") t1msg = t1msg (t1msg == "" ? "" : "; ") "out of order: " t1oo
      if (t1em != "") t1msg = t1msg (t1msg == "" ? "" : "; ") "empty: " t1em
      if (t1nc != "") t1msg = t1msg (t1msg == "" ? "" : "; ") "not canonical: " t1nc
      if (t1msg != "")
        print f " (Tier-1 micro-spec sections, required at/after SPEC_TIER1_CUTOFF " t1cut "; found by heading text, " (taglive ? "each named by tag at/after SPEC_TAGS_CUTOFF " tagcut : "numbering free") "): " t1msg
    }

    if (hdr ~ /Tier-1/) next
    # ---- TOOL-dDerivedDocket-31 S4: THE F-ITEM SHAPE, on a Tier-2 spec at ANY status, because a live
    # ---- spec that never opens an F-item would otherwise escape per-item grading until the day it
    # ---- closes. It reads one file and is no join, so it runs under --staged like the other shape
    # ---- arms. A none form is a section carrying no item, and it passes; items with no F-item, or a
    # ---- column-0 bullet or sub-head before the first F-item, is the finding. Guarded by its own
    # ---- icut test and nested in nothing else. The planning verb prints FORKED for the same bytes.
    if (icut != "" && fdate != "" && fdate >= icut) {
      sh_in = 0; sh_fi = 0; sh_plain = 0; sh_items = 0
      for (i = 1; i <= n; i++) {
        L = body[i]
        if (L ~ /^## /) { sh_in = (L ~ /^## ([0-9]+[.] Open questions|\[section[.]open-questions\] Open questions[ \t]*$)/); continue }
        if (!sh_in || L ~ /^[[:space:]]*$/) continue
        if (check_fitem_open(L)) { sh_fi++; continue }
        if (L ~ /^[[:space:]]*[-*][[:space:]]/ || L ~ /^###[[:space:]]/) sh_items++
        if (sh_fi == 0 && (L ~ /^[-*][[:space:]]/ || L ~ /^###[[:space:]]/)) sh_plain++
      }
      if (sh_fi == 0 && sh_items > 0)
        print f " (§8 is not F-item shaped, required of a Tier-2 spec at/after FORK_ITEM_CUTOFF " icut ": it carries items and no F-item, so no fork in it can be graded)"
      else if (sh_plain > 0)
        print f " (§8 is not F-item shaped, required of a Tier-2 spec at/after FORK_ITEM_CUTOFF " icut ": a bullet or sub-head sits before the first F-item, outside every F-item span)"
    }
    # ---- TOOL-aJoinedCanon-8: SIBLING EDGES. A `### Edges` sub-head inside §3, one bullet per edge
    # ---- or the single word `none`. 94% of specs sit in multi-spec builds and the ONE cross-unit field the format has
    # ---- is the optional `order`, which expresses SEQUENCE and never an EDGE — so
    # ---- a criterion resting on something the unit does not build had nowhere to say so. The
    # ---- measured case: one spec whose AC1, AC2, AC3 and AC5 all rested on a verb the owner cut
    # ---- from its scope. Four criteria died in place and nothing had asked what they rested on.
    # ---- Two of the four never spell the verb, which is why the join is DECLARED and not grepped.
    # ---- BELOW the Tier-1 cut because this is a Tier-2 obligation, and OUTSIDE every cutoff guard
    # ---- on the path: it carries its own edgecut liveness test and inherits no neighbour.
    # ---- The marker bytes are ASCII on purpose: a multibyte dash crosses the writing tool, the
    # ---- shell and the awk regex parser, and only the last has an opinion about encoding.
    if (extract_edges(1)) {
      if (!eg_has)
        print f " (§3 carries no `### Edges` block, required at/after SPEC_EDGES_CUTOFF " edgecut "; write `none` when there are no edges)"
      else if (eg_n == 0 && !eg_none)
        print f " (§3 `### Edges` is empty; write `none` when there are no edges, so an absent declaration and a declared absence are different bytes)"
      if (eg_nb > 0)
        print f " (§3 `### Edges` bullets whose head is neither **consumes-from** nor **hands-off** nor **overlaps**): " eg_bad
    }
    # ---- TOOL-aJoinedCanon-9: every DECLARED §5 row appears in the body. The row set is a
    # ---- `|`-separated conf declaration rather than ten literals in the skeleton, so a project that
    # ---- ships no user interface drops `a11y` and `i18n` by editing one string. The arm sits at the
    # ---- SAME NESTING LEVEL as the §10 evidence arm and OUTSIDE its ecut guard, so its population is
    # ---- its own key and never an intersection of two. Matching is a plain substring over the §5
    # ---- body: the labels carry `/` and spaces, and a regex over author-supplied conf values is the
    # ---- interpolated-into-a-regex class this tree has already paid for once.
    if (rcut != "" && fdate != "" && fdate >= rcut) {
      rr_in5 = 0; rr_body = ""
      for (i = 1; i <= n; i++) {
        L = body[i]
        if (L ~ /^## /) { rr_in5 = (L ~ /^## ([0-9]+[.]|\[section[.]readiness\]) Production-readiness checklist[ 	]*$/); continue }
        if (rr_in5) rr_body = rr_body "\n" L
      }
      if (rr_in5 || rr_body != "") {
        rr_nm = split(rrows, rr_a, "|")
        rr_miss = ""; rr_nb = 0
        for (i = 1; i <= rr_nm; i++) {
          if (rr_a[i] == "") continue
          if (index(rr_body, rr_a[i]) == 0) { rr_nb++; rr_miss = (rr_nb == 1) ? rr_a[i] : rr_miss ", " rr_a[i] }
        }
        if (rr_nb > 0)
          print f " (§5 is missing declared READINESS_ROWS, required at/after READINESS_ROWS_CUTOFF " rcut "): " rr_miss
      }
    }
    # ---- Tier-2 body assertions ----
    ng = 0; got = ""
    for (i = 1; i <= n; i++) if (body[i] ~ /^## /) { got = (++ng == 1) ? body[i] : got "\n" body[i] }
    # pick the canon by FILENAME date (computed above), mirroring how the whole check is grandfathered
    want10 = (fdate != "" && fdate >= cut10)
    want = taglive ? (want10 ? canon10t : canont) : (want10 ? canon10 : canon)
    wantn = want10 ? "ten" : "nine"
    if (got != want) {
      print f " (## sections differ from the canonical " wantn " of " mroot "/TEMPLATE-SPEC.md" (taglive ? ", each named by tag at/after SPEC_TAGS_CUTOFF " tagcut : "") "):"
      print "\001\t" f      # the excerpt is a real diff — rebuilt by the post-pass below
    }
    # ---- empty section bodies. The old test was `NF > 0` on a split record; the line is read into a
    # ---- variable here, so NF does not exist and /[^ \t]/ stands in. The two agree on every
    # ---- plain-text line; they part only on an invalid multibyte byte under gawk in a UTF-8 locale.
    ne = 0; emp = ""; s = ""; cnt = 0
    for (i = 1; i <= n; i++) {
      L = body[i]
      if (L ~ /^## /) {
        if (s != "" && cnt == 0) { ne++; emp = (ne == 1) ? "    " s : emp "\n    " s }
        s = L; cnt = 0; continue
      }
      if (s != "" && L ~ /[^ \t]/) cnt++
    }
    if (s != "" && cnt == 0) { ne++; emp = (ne == 1) ? "    " s : emp "\n    " s }
    if (ne > 0) print f " (section with an empty body — write N/A — <why>):" "\n" emp

    # ---- §10 EVIDENCE (TOOL-aProvenReuse-1). The empty-body test above already refuses a HOLLOW
    # ---- §10; this refuses a §10 that says nothing about the audit it claims to record. What it
    # ---- does NOT check: whether either arm is TRUE. A citation naming the wrong seam, or terms
    # ---- nobody passed to the CLI, satisfies both arms — no substring test can reach that, and the
    # ---- liveness half lives in the unattended kit as the `reuse-probed` DoD item, which reads the
    # ---- recall query log. This arm asserts that the two facts BUILD-METHOD M5 demands are on the
    # ---- page, and its whole value is that M7 regrounding step 5 (re-run the recall probe with the
    # ---- terms recorded in §10) stops resolving to nothing. Measured before wiring: 188 of the 264
    # ---- Tier-2 specs in this corpus fail it, so it was armed AHEAD of every dated spec on every
    # ---- live branch rather than at the landing date.
    # ----
    # ---- FOUR CONJUNCTS, each load-bearing. `want10` is the canon this check ALREADY chose, tagged or
    # ---- numbered, by filename date, so the evidence arm can never grade a spec the section canon did not; it
    # ---- does not stand in for the cutoff. `ecut != ""` is blank-means-off — an empty string
    # ---- compares earlier than every date, so `fdate >= ""` holds for every spec and omitting this
    # ---- test would arm the rule over the whole corpus. `fdate != ""` matches the sibling cutoffs.
    # ---- This takes STREAMS_CUTOFF semantics, NOT the SPEC10_CUTOFF forward resolution.
    # ----
    # ---- index() over a tolower()ed body, never a regex: the header of this file records that
    # ---- interval expressions are spelled out character by character because a build that does not
    # ---- honour {8} would demand those literal bytes. A substring test has no dialect surface.
    # ----
    # ---- THE TERMS ARM ACCEPTS TWO SPELLINGS AND WAS DELIBERATELY NOT WIDENED. Measured over this
    # ---- corpus: of the Tier-2 post-cutoff specs that fail it, 15 do record their terms in looser
    # ---- prose - "was run with terms", "with the terms", "the terms naming ...". Widening to a bare
    # ---- `terms` would admit all 15 and also a sentence like "build-complete terms 3-5", which is a
    # ---- false PASS on a spec that recorded nothing. A false red names its own remedy and the spec
    # ---- template states both accepted spellings; a false pass is silent. All 15 are grandfathered.
    if (want10 && ecut != "" && fdate != "" && fdate >= ecut) {
      # ---- TWO BLOBS, and the second one is why. A terms list is 8-14 words of this corpus jargon
      # ---- and those words routinely include `reuse-first` or `reuse_lookup`, so scanning ONE blob
      # ---- let a terms line alone satisfy BOTH arms and the probe half could not fail. All three
      # ---- specs of the build that added this arm did exactly that.
      # ----
      # ---- `s10p` is the section TRUNCATED AT THE FIRST TERMS MARKER, so the probe fact must be
      # ---- recorded BEFORE the terms. A per-LINE cut was the first attempt and it leaked: a terms
      # ---- list that WRAPS puts its tail on a line carrying no marker, so the whole continuation
      # ---- was scanned and a probe token there bought the probe half. Reproduced, and every spec in
      # ---- that same build wraps its terms.
      # ----
      # ---- MEASURED BEFORE WIRING, which is what makes the order defensible rather than arbitrary:
      # ---- over the 264 Tier-2 post-SPEC10 specs here, 132 record the probe token before the terms
      # ---- marker and 5 record it only after. The template states the order, the failure message
      # ---- names the missing fact, and all 5 are grandfathered by the cutoff.
      s10 = ""; in10 = 0
      for (i = 1; i <= n; i++) {
        if (body[i] ~ /^## /) { in10 = (body[i] ~ /^## ([0-9]+[.] Reuse audit|\[section[.]reuse-audit\] Reuse audit[ \t]*$)/); continue }
        if (in10) s10 = s10 " " tolower(body[i])
      }
      cutT = index(s10, "recall terms"); cutF = index(s10, "--terms")
      if (cutF > 0 && (cutT == 0 || cutF < cutT)) cutT = cutF
      s10p = (cutT > 0 ? substr(s10, 1, cutT - 1) : s10)
      hasT = (index(s10, "recall terms") > 0 || index(s10, "--terms") > 0)
      # ---- PAST THE LOOKUP CUTOFF (TOOL-dLinkedLibrary-3 S2) the name of the retired lookup buys
      # ---- nothing, and a citation of a reuse scout record buys the probe half in its place.
      pastL = (lcut != "" && fdate >= lcut && index(lside, " " f " ") == 0)
      hasP = ((pastL ? index(s10p, "-reuse-scout") > 0 \
                     : (index(s10p, "reuse_lookup") > 0 || index(s10p, "reuse-lookup") > 0)) \
              || index(s10p, "no existing seam") > 0 || index(s10p, "no seam fits") > 0 \
              || index(s10p, "reuse-first") > 0)
      # ---- Past SPEC10_PROBE_CUTOFF the outcome line answers the probe half, joined to its record by
      # ---- `design_lib.py --reuse` below this pass, and the terms half stands (TOOL-dIndexedDesign-4 S5).
      if (pcut != "" && fdate >= pcut) hasP = 1
      miss = ""
      if (!hasT) miss = "the recall terms used"
      if (!hasP) miss = (miss == "" ? "" : miss " AND ") \
        (pastL ? "the probe result (a reuse scout record citation, `<date>-build-<id>-reuse-scout-<x>.md`, an explicit \"no existing seam fits\", or a named reuse-first waiver; the name of the lookup stopped counting at its deletion, " lcut ")" \
               : "the probe result (a reuse_lookup citation, an explicit \"no existing seam fits\", or a named reuse-first waiver)")
      # ---- THE ORDER IS IN THE MESSAGE when the probe half is the missing one, because that is the
      # ---- likeliest cause and it is not guessable from a list of accepted spellings: the probe
      # ---- blob stops at the first terms marker, so a citation written BELOW the terms line is not
      # ---- seen and the author is looking at a §10 that appears to hold both facts.
      if (miss != "") print f " (§10 Reuse audit does not record " miss "; required at/after SPEC10_EVIDENCE_CUTOFF " ecut ")" \
        (hasP ? "" : " — note the probe result must be recorded BEFORE the recall terms; the probe half is scanned over the section truncated at the first terms marker")
    }
  }')
fi
# The section-canon excerpt keeps a REAL `diff`: reproducing its normal-format output inside awk
# would need a longest-common-subsequence implementation, and the mismatch path fires zero times on a
# clean tree. awk emits a sentinel record and the excerpt is rebuilt here by the ORIGINAL commands
# over the ORIGINAL inputs, so the bytes cannot drift from a second implementation. The `case` guard
# means a clean run never enters the loop.
case "$bad12_raw" in
  *$'\001'*)
    bad12=$(printf '%s\n' "$bad12_raw" | while IFS= read -r _ln; do
      case "$_ln" in
        $'\001'*)
          _f=${_ln#$'\001'$'\t'}
          _g=$(_unfenced "$_f" | grep -E '^## ' || true)
          # Diff the canon AWK CHOSE, by the same basename-date rule. Diffing the nine-canon
          # when awk wanted ten printed a BLANK excerpt for the primary new failure mode — a
          # diagnostic that cannot describe its own finding.
          _b=${_f##*/}
          _d=$(printf %s "$_b" | grep -oE "[0-9]{4}-[0-9]{2}-[0-9]{2}" | head -1)
          if [ -n "$_d" ] && ! [ "$_d" \< "$SPEC10_CUTOFF" ]; then _want=$SPEC_CANON10; _want_t=$SPEC_CANON10_T; else _want=$SPEC_CANON; _want_t=$SPEC_CANON_T; fi
          if [ -n "$SPEC_TAGS_CUTOFF" ] && [ -n "$_d" ] && ! [ "$_d" \< "$SPEC_TAGS_CUTOFF" ]; then _want=$_want_t; fi
          diff <(printf '%s\n' "$_want") <(printf '%s\n' "$_g") | head -6 | sed 's/^/    /' ;;
        *) printf '%s\n' "$_ln" ;;
      esac
    done) ;;
  *) bad12=$bad12_raw ;;
esac
# ---- TOOL-aJoinedCanon-8: the three EDGE JOINS, routed out of the \003 sentinel records the pass
# ---- above emits. Under --staged they read each staged spec's WHOLE build (TOOL-dPavedRoad-4): its
# ---- siblings ride in as `J` records, so the unstaged end of a correct pair is read rather than
# ---- reported missing, which was the red on honest work that once held these joins. The last field
# ---- of each E and U record says whether its spec is staged, and a finding is reported when the
# ---- commit can have caused it: a reciprocity or order finding when either end of its edge is staged,
# ---- a payload finding when its own file is. The shape arm grades only the staged specs, because a
# ---- truncated corpus cannot change its answer about the one file it reads.
# ---- TOOL-aJoinedCanon-11: resolve every emitted `base` sha in ONE batch. A `git cat-file -e` per
# ---- spec would be one fork per live spec forever, which is the shape this batched awk exists to
# ---- delete. `^{commit}` is the peel that stops an eight-hex prefix naming a tree or a blob from
# ---- passing, and an ambiguous abbreviation answers on its own line rather than on stderr.
# Each split below starts a process only when it has input: empty in, empty out (TOOL-aTrimmedHook-2).
base12=""; [ -z "$bad12_raw" ] || base12=$(printf '%s\n' "$bad12_raw" | grep $'^\002\t' || true)
[ -z "$bad12" ] || bad12=$(printf '%s\n' "$bad12" | grep -v $'^\002\t' || true)
if [ -n "$base12" ]; then
  # THE PROBE THAT CANNOT MOVE. In a shallow clone every commit outside the fetch depth answers
  # `missing`, so this arm would either red honestly-written specs or, written to ignore `missing`,
  # pass on a clone where it can never fail. Announced on STDERR and skipped, rather than either.
  if [ "$(git rev-parse --is-shallow-repository 2>/dev/null)" = true ]; then
    echo "memory-hygiene: the §base resolve arm is SKIPPED — this is a shallow repository, where every commit outside the fetch depth answers 'missing' and the arm could only red honest specs or pass on a tree it cannot grade." >&2
  else
    _bres=$(printf '%s\n' "$base12" | awk -F'\t' '{ print $3 }' | sort -u | sed 's/$/^{commit}/' \
      | git cat-file --batch-check='%(objectname) %(objecttype)' 2>/dev/null || true)
    _bbad=$(printf '%s\n' "$_bres" | awk '$2 != "commit" { s = $1; sub(/\^\{commit\}$/, "", s); print s }')
    if [ -n "$_bbad" ]; then
      basebad=$(printf '%s\n' "$base12" | awk -F'\t' -v bad="$(printf '%s\n' "$_bbad" | tr '\n' ' ')" '
        BEGIN { n = split(bad, a, " "); for (i = 1; i <= n; i++) if (a[i] != "") m[a[i]] = 1 }
        ($3 in m) { print $2 " (status header `base " $3 "` resolves to no commit in this object database, required at/after BASE_RESOLVE_CUTOFF)" }')
      [ -z "$basebad" ] || bad12=$(printf '%s\n%s' "$bad12" "$basebad")
    fi
  fi
fi
edge12=""; [ -z "$bad12_raw" ] || edge12=$(printf '%s\n' "$bad12_raw" | grep $'^\003\t' || true)
[ -z "$bad12" ] || bad12=$(printf '%s\n' "$bad12" | grep -v $'^\003\t' || true)
# ---- TOOL-dGatedProse-1: CHECK 25 rides the same pass under its own tag, \004, split out here so no
# ---- check-25 record reaches check 12. \001 is the canon-diff excerpt request, \002 the base-sha
# ---- sentinel and \003 the edge records; \004 is the first tag that feeds a different check NUMBER.
rd25=""; [ -z "$bad12_raw" ] || rd25=$(printf '%s\n' "$bad12_raw" | grep $'^\004\t' || true)
[ -z "$bad12" ] || bad12=$(printf '%s\n' "$bad12" | grep -v $'^\004\t' || true)
if [ "$STAGED" = 1 ] && [ -n "$SPEC_EDGES_CUTOFF" ]; then
  echo "memory-hygiene: the §3 edge JOINS grade each staged spec against its own build's specs as they stand in the worktree, and report an edge when either end of it is staged; the push-boundary run grades every edge"
fi
if [ -n "$edge12" ]; then
  edgebad=$(printf '%s\n' "$edge12" | awk -F'\t' -v stg="$((STAGED | SCOPED))" '
    $2 == "U" { pop[$3 SUBSEP $4] = 1; ord[$3 SUBSEP $4] = $5; file[$3 SUBSEP $4] = $8; staged[$3 SUBSEP $4] = $9; next }
    $2 == "E" { k = ++ne; eslug[k] = $3; euid[k] = $4; eord[k] = $5; everb[k] = $6; etgt[k] = $7; efile[k] = $8
                eprose[k] = $9; estaged[k] = $10
                seen[$3 SUBSEP $4 SUBSEP $6 SUBSEP $7] = 1 }
    END {
      for (k = 1; k <= ne; k++) {
        s = eslug[k]; u = euid[k]; v = everb[k]; t = etgt[k]
        # TOOL-dPavedRoad-4: under --staged a payload finding needs the declaring file staged, and
        # an edge finding either end of the edge. Full mode skips the test: every spec is graded.
        own = (stg != 1 || estaged[k] == 1); either = (own || staged[s SUBSEP t] == 1)
        # EXTERNAL payload: legal, and the only check is that it is not a SIBLING wearing the wrong
        # payload. An id in this build reached by `external` is a declared edge nobody can join, and
        # both joins below would skip it silently — which is the shape this arm exists to refuse.
        if (t == "external") {
          np = split(eprose[k], pr, "`")
          for (pi = 1; pi <= np; pi++) {
            if (pr[pi] == "" || pr[pi] == u) continue
            if (own && ((s SUBSEP pr[pi]) in pop))
              print "\003X\t" efile[k] " (§3 **" v "** external, and its prose names the sibling `" pr[pi] "` in this build; use **" v "** `" pr[pi] "` so the edge can be joined)"
          }
          continue
        }
        if (t == "") { if (own) print "\003E\t" efile[k] " (§3 `### Edges` bullet with no payload: name a sibling unit id in backticks, or the bare word `external`)"; continue }
        # ABSENCE IS NOT DISAGREEMENT. A target outside the registered population is a Tier-1
        # sibling or a grandfathered spec, and both are legitimate. Silent, and declared as such.
        if (!((s SUBSEP t) in pop) || !either) continue
        mirror = (v == "hands-off") ? "consumes-from" : "hands-off"
        if (!((s SUBSEP t SUBSEP mirror SUBSEP u) in seen))
          print "\003R\t" efile[k] " (§3 declares **" v "** `" t "` and that unit declares no matching **" mirror "** `" u "` back)"
        if (eord[k] != "" && ord[s SUBSEP t] != "") {
          if (v == "consumes-from" && ord[s SUBSEP t] + 0 > eord[k] + 0)
            print "\003O\t" efile[k] " (§3 **consumes-from** `" t "`, whose `order` " ord[s SUBSEP t] " is AFTER this unit at " eord[k] ")"
          if (v == "hands-off" && ord[s SUBSEP t] + 0 < eord[k] + 0)
            print "\003O\t" efile[k] " (§3 **hands-off** `" t "`, whose `order` " ord[s SUBSEP t] " is BEFORE this unit at " eord[k] ")"
        }
      }
    }')
  _er=$(printf '%s\n' "$edgebad" | grep $'^\003R\t' | sed $'s/^\003R\t//' || true)
  _eo=$(printf '%s\n' "$edgebad" | grep $'^\003O\t' | sed $'s/^\003O\t//' || true)
  _ee=$(printf '%s\n' "$edgebad" | grep $'^\003E\t' | sed $'s/^\003E\t//' || true)
  _ex=$(printf '%s\n' "$edgebad" | grep $'^\003X\t' | sed $'s/^\003X\t//' || true)
  [ -z "$_ex" ] || fail 12 "a §3 edge declares an external payload while its own prose names a sibling in this build, so a joinable edge was written as an unjoinable one:
$_ex"
  [ -z "$_er" ] || fail 12 "a §3 edge names a sibling that declares no matching edge back, so one author read the handoff and the other never saw it:
$_er"
  [ -z "$_eo" ] || fail 12 "a §3 edge runs against the build order its own status headers declare:
$_eo"
  [ -z "$_ee" ] || fail 12 "a §3 edge bullet carries no payload, so it names no sibling and declares nothing:
$_ee"
fi
# TOOL-dIndexedDesign-6 S7 - the interface, scope and tier axes, one call that grades whole builds, so a staged or a
# scoped run holds it. Its last line on a finding is its population, which is no offender.
if [ -n "$SPEC_AGREEMENT_CUTOFF" ]; then
  if [ "$STAGED" = 1 ] || [ "$SCOPED" = 1 ]; then
    echo "memory-hygiene: the spec agreement axes, interface, scope and tier, are HELD on this run — they grade whole builds, and the push-boundary run grades them"
  elif _ag_out=$("$_PY" -B "$HERE/design_lib.py" --agreement 2>&1); then
    case "$_ag_out" in *"agreement graded 0 spec(s)"*) echo "memory-hygiene: the spec agreement axes graded NO spec — SPEC_AGREEMENT_CUTOFF is $SPEC_AGREEMENT_CUTOFF and no live tracked spec is dated on or after it. That is the intended state at adoption; their coverage is the self-test fixtures, not this corpus." ;; esac
  else
    fail 12 "specs of one build disagree on an interface or a scope, or a spec's tier is below its change's class (SPEC_AGREEMENT_CUTOFF $SPEC_AGREEMENT_CUTOFF):
${_ag_out%$'\n'design-lib: agreement graded *}"
  fi
fi
# TOOL-dIndexedDesign-8 S10 - a build's feature designs joined to its specs, and each resolved fork to its fork record as
# `design.forks` admits, held as the axes above are and for their reason.
if [ -n "$SPEC_FORK_RECORD_CUTOFF" ]; then
  if [ "$STAGED" = 1 ] || [ "$SCOPED" = 1 ]; then
    echo "memory-hygiene: the decompose joins, feature designs and fork records, are HELD on this run — they grade whole builds, and the push-boundary run grades them"
  elif _dc_out=$("$_PY" -B "$HERE/design_lib.py" --decompose 2>&1); then
    case "$_dc_out" in *" resolved fork(s) of 0 spec(s) dated"*) echo "memory-hygiene: the fork-record join graded NO spec — SPEC_FORK_RECORD_CUTOFF is $SPEC_FORK_RECORD_CUTOFF and every tracked spec predates it. That is the intended state at adoption; its coverage is the self-test fixtures, not this corpus." ;; esac
  else
    fail 12 "a build's feature designs, its fork records and its specs disagree, or one of them cannot be read (SPEC_FORK_RECORD_CUTOFF $SPEC_FORK_RECORD_CUTOFF):
${_dc_out%$'\n'design-lib: decompose graded *}"
  fi
fi
# TOOL-dIndexedDesign-4 S5 - the section 10 probe join, one call over the specs the evidence arm grades and the key
# reaches, their paths on standard input because a selection grows past a command line. Its findings, or the refusal
# that graded nothing, join this check's own; its last line is its population, which is no offender.
if [ -n "$SPEC10_PROBE_CUTOFF" ]; then
  _rj_sel=""; _rj_out="design-lib: reuse graded 0 spec(s)"
  [ -z "$SPEC10_EVIDENCE_CUTOFF" ] || _rj_sel=$(awk -F'\t' -v p="$SPEC10_PROBE_CUTOFF" -v e="$SPEC10_EVIDENCE_CUTOFF" -v c="$SPEC10_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); d = substr(b, 1, 10); if (d >= p && d >= e && d >= c) print $2 }' <<<"$c12_sel")
  if [ -n "$_rj_sel" ] && ! _rj_out=$("$_PY" -B "$HERE/design_lib.py" --reuse "$SPEC10_PROBE_CUTOFF" - 2>&1 <<<"$_rj_sel"); then
    bad12="${bad12:+$bad12$'\n'}${_rj_out%$'\n'design-lib: reuse graded *}"
  fi
  if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [[ $_rj_out == *"reuse graded 0 spec(s)"* ]]; then
    echo "memory-hygiene: the §10 probe join graded NO spec — SPEC10_PROBE_CUTOFF is $SPEC10_PROBE_CUTOFF, SPEC10_EVIDENCE_CUTOFF, whose arm it sits in, is '$SPEC10_EVIDENCE_CUTOFF', and no tracked Tier-2 spec is dated on or after both. That is the intended state at adoption; the join's coverage is its self-test fixtures, not this corpus."
  fi
fi
[ -n "$bad12" ] && fail 12 "spec files dated >= $SPEC_FORMAT_CUTOFF not conforming to $M/TEMPLATE-SPEC.md:
$bad12"
# ---- CHECK 25, the post-pass (TOOL-dGatedProse-1). The arm resolved nothing. It left S records, the
# ---- finished shape findings; T records, one per by-name token; and L records, one per LIVE spec.
# ---- RESOLUTION is ONE batched `git grep -I -l -F -f` over a pattern FILE, never a command line and
# ---- never a regex, so a token carrying a shell metacharacter or a leading dash is data. It narrows
# ---- the tree to candidate files, and one awk pass attributes each token. The same grep printing
# ---- LINES was measured at 138 s against 0.6 s for this one, on a leg that runs on every bar, so the
# ---- shape is the protection here and the leg ceiling is not.
# ---- A token resolves by CONTENT where a READER spells it AS A WHOLE WORD: at each end of the token
# ---- that is a letter, digit or underscore, the byte beside it in the reader must be none of those.
# ---- A token carrying a hyphen counts the hyphen among them at both ends, so a kebab-case name or a
# ---- flag does not resolve inside a longer kebab-case sibling either (closing review, round 2, F2).
# ---- As a bare substring a deleted helper resolved inside its surviving longer sibling, and a short
# ---- name after the call-suffix strip resolved inside almost any word (closing review, round 1, R2).
# ---- An end that is punctuation, a path's slash or a dot, is already its own boundary. The grep below
# ---- stays a substring SUPERSET, and the word test runs only on the files it returns.
# ---- A reader is a tracked file whose text
# ---- something consumes: every tracked file outside the memory root, plus guides/, map/ and the
# ---- three rendered carriers HYGIENE.md, TEMPLATE-SPEC.md and README.md inside it. Every other file
# ---- under the root is a RECORD, which quotes a name and so resolves nothing by content: a corpus
# ---- that admitted records let one review record make four names resolve that nothing reads. It is
# ---- an ALLOWLIST, so a record class nobody named fails toward a red. The reader rule FILTERS the
# ---- path list and is never a pathspec: an exclusion pathspec with a wildcard in it was measured
# ---- excluding nothing.
# ---- A token resolves by IDENTITY when it equals a tracked path or the part of one after a `/`, over
# ---- the WHOLE tracked set, records included, because a path proves the file exists wherever it is.
# ---- NOT BOUGHT: a reader can spell a name that is not live, a comment recording what left the tree
# ---- for one. Resolution shows a name is SPELLED where something reads, never that it is live.
# ---- An empty batch runs no grep at all: an empty pattern file lists every file on one git and dies
# ---- on another, so nothing here rests on it matching nothing.
bad25=""; [ -z "$rd25" ] || bad25=$(printf '%s\n' "$rd25" | sed -n $'s/^\004\tS\t//p')
_rdn=""
_rdtok=""; [ -z "$rd25" ] || _rdtok=$(printf '%s\n' "$rd25" | grep $'^\004\tT\t' || true)
if [ -n "$_rdtok" ]; then
  _rdpat=$(mktemp) || { echo "HYGIENE — cannot run: mktemp failed, and check 25 resolves its by-name tokens from a pattern file"; exit 2; }
  printf '%s\n' "$_rdtok" | cut -f6- | LC_ALL=C sort -u > "$_rdpat"
  _rdhit=$(git -c core.quotePath=false grep -I -l -F -f "$_rdpat" 2>/dev/null || true)
  rm -f "$_rdpat"
  _rdres=$( { printf '%s\n' "$_rdtok"
              git -c core.quotePath=false ls-files | awk '{ print "P\t" $0 }'
              printf '%s\n' "$_rdhit" | awk 'NF { print "C\t" $0 }'; } | awk -F'\t' -v m="$M" '
    function test_whole_token(s, w,    q, p, wc, hb, ha, b, a) {
      wc = (index(w, "-") > 0) ? "[-A-Za-z0-9_]" : "[A-Za-z0-9_]"
      hb = (substr(w, 1, 1) ~ wc); ha = (substr(w, length(w), 1) ~ wc)
      q = 0
      while ((p = index(substr(s, q + 1), w)) > 0) {
        p += q
        b = (p > 1) ? substr(s, p - 1, 1) : ""
        a = substr(s, p + length(w), 1)
        if ((!hb || b !~ wc) && (!ha || a !~ wc)) return 1
        q = p
      }
      return 0
    }
    $1 == "\004" { nt++; tf[nt] = $3; tl[nt] = $4; te[nt] = $5; tt[nt] = $6; next }
    $1 == "P" { idn[$2] = 1; p = $2; while ((j = index(p, "/")) > 0) { p = substr(p, j + 1); idn[p] = 1 }; next }
    $1 == "C" {
      p = $2
      if (index(p, m "/") != 1 || index(p, m "/guides/") == 1 || index(p, m "/map/") == 1 \
          || p == m "/HYGIENE.md" || p == m "/TEMPLATE-SPEC.md" || p == m "/README.md") rdr[++nr] = p
      next
    }
    END {
      for (k = 1; k <= nt; k++) if (!(tt[k] in idn) && !(tt[k] in pw)) { pw[tt[k]] = 1; pl[++np] = tt[k] }
      left = np
      for (c = 1; c <= nr && left > 0; c++) {
        while (left > 0 && (getline ln < rdr[c]) > 0)
          # index() first: test_whole_token returns 0 whenever index() does, so this skips only the line copy (TOOL-aHastenedSweep-1)
          for (i = 1; i <= np; i++) if (!(pl[i] in got) && index(ln, pl[i]) && test_whole_token(ln, pl[i])) { got[pl[i]] = 1; left-- }
        close(rdr[c])
      }
      for (k = 1; k <= nt; k++) {
        if ((tt[k] in idn) || (tt[k] in got)) continue
        rk = (te[k] == 1) ? "N" : "U"
        print rk "\t" tf[k] "\t" tl[k] "\t" tt[k]
      }
      print "D"
    }')
  # The pass prints D as its LAST line. Without it the pass did not complete, and its empty output
  # would read as every token resolving: a delegate that never ran graded as a clean population. It
  # reds through the one fail-25 branch instead, which needs no second arm to be seen.
  printf '%s\n' "$_rdres" | grep -qx 'D' \
    || bad25=$(printf '%s\n%s\n' "$bad25" "check 25's by-name resolution pass did not complete, so no by-name token was graded and a clean result here would mean nothing" | grep . || true)
  _rdu=$(printf '%s\n' "$_rdres" | awk -F'\t' '$1 == "U" { print $2 " (§2 item " $3 ": by name: lists `" $4 "`, which no reader spells and no tracked path is or ends with; name a reader that spells it, or write READER NOT IN TREE and a reason on that half)" }')
  _rdn=$(printf '%s\n' "$_rdres" | awk -F'\t' '$1 == "N" { print "memory-hygiene: check 25 did not grade `" $4 "` — READER NOT IN TREE covers it, on " $2 " " $3 }')
  [ -z "$_rdu" ] || bad25=$(printf '%s\n%s\n' "$bad25" "$_rdu" | grep . || true)
fi
[ -n "$bad25" ] && fail 25 "§2 scope items of LIVE specs that retire a named thing, and every **Readers:** clause, must answer by name: with names a reader spells and by value: with a reader or NO VALUE READERS and a reason:
$bad25"
[ -z "$_rdn" ] || printf '%s\n' "$_rdn"
# ---- THE §10 EVIDENCE ARM ANNOUNCES A ZERO POPULATION. At adoption its cutoff is set strictly
# ---- ahead of every dated spec on every branch, so it grades NOTHING and stays silent — which is
# ---- byte-identical to an arm that is broken, mis-scoped, or reading an empty selection. A skip
# ---- that looks like a pass is indistinguishable from coverage, so it says so. Counted by DATE
# ---- alone, which OVER-counts (the arm reaches Tier-2 only), and that is the safe direction: a
# ---- date-count of zero proves a Tier-2 count of zero, while a non-zero date-count only means the
# ---- notice stays quiet, which is the state where the corpus itself is the evidence.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$SPEC10_EVIDENCE_CUTOFF" ]; then
  _ev_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$SPEC10_EVIDENCE_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_ev_n:-0}" -gt 0 ] || echo "memory-hygiene: the §10 reuse-evidence arm graded NO spec — SPEC10_EVIDENCE_CUTOFF is $SPEC10_EVIDENCE_CUTOFF and every tracked spec predates it. That is the intended state at adoption; the arm's coverage is its self-test fixtures, not this corpus."
fi
# Same notice, same footing, for the §9 rev-scope arm (TOOL-aJoinedCanon-1). An arm that grades no
# spec prints a silent green otherwise, which is indistinguishable from one that graded the corpus
# and found nothing.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$REV_SCOPE_CUTOFF" ]; then
  _rs_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$REV_SCOPE_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_rs_n:-0}" -gt 0 ] || echo "memory-hygiene: the §9 rev-scope arm graded NO spec — REV_SCOPE_CUTOFF is $REV_SCOPE_CUTOFF and every tracked spec predates it. That is the intended state at adoption; the arm's coverage is its self-test fixtures, not this corpus."
fi
# Same notice, same footing, for the §2 scope-join arm (TOOL-aJoinedCanon-3).
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$SCOPE_JOIN_CUTOFF" ]; then
  _sj_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$SCOPE_JOIN_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_sj_n:-0}" -gt 0 ] || echo "memory-hygiene: the §2 scope-join arm graded NO spec — SCOPE_JOIN_CUTOFF is $SCOPE_JOIN_CUTOFF and every tracked spec predates it. That is the intended state at adoption; the arm's coverage is its self-test fixtures, not this corpus."
fi
# Same notice, same footing, for the §6 failure-mode arm (TOOL-aJoinedCanon-4).
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$SPEC_FAILURE_MODE_CUTOFF" ]; then
  _fm_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$SPEC_FAILURE_MODE_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_fm_n:-0}" -gt 0 ] || echo "memory-hygiene: the §6 failure-mode arm graded NO spec — SPEC_FAILURE_MODE_CUTOFF is $SPEC_FAILURE_MODE_CUTOFF and every tracked spec predates it. That is the intended state at adoption; the arm's coverage is its self-test fixtures, not this corpus."
fi
# Same notice, same footing, for the §3 edge arms (TOOL-aJoinedCanon-8). Load-bearing here rather
# than a nicety: under the ratified cutoff the whole LIVE CORPUS is the grandfather case, so a green
# with a graded population of zero and a green with a graded population of hundreds are the same
# byte, and this line is the only thing that tells them apart.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$SPEC_EDGES_CUTOFF" ]; then
  _eg_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$SPEC_EDGES_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_eg_n:-0}" -gt 0 ] || echo "memory-hygiene: the §3 edge arms graded NO spec — SPEC_EDGES_CUTOFF is $SPEC_EDGES_CUTOFF and every tracked spec predates it. That is the intended state at adoption; their coverage is the self-test fixtures, not this corpus."
fi
# Same notice, same footing, for the §8 F-item arms (TOOL-dDerivedDocket-31): the terminal per-item
# reading and the Tier-2 shape. Its declared value sits past every tracked spec date at adoption.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$FORK_ITEM_CUTOFF" ]; then
  _fi_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$FORK_ITEM_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_fi_n:-0}" -gt 0 ] || echo "memory-hygiene: the §8 F-item arms graded NO spec — FORK_ITEM_CUTOFF is $FORK_ITEM_CUTOFF and every tracked spec predates it. That is the intended state at adoption; their coverage is the self-test fixtures and the marker-contract table, not this corpus."
fi
# Same notice, same footing, for the §8 fork-record arm (TOOL-dBoundRoles-11), counted by the
# `_fr_n` the registry read above already took over the same selection.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$FORK_RECORD_CUTOFF" ]; then
  [ "${_fr_n:-0}" -gt 0 ] || echo "memory-hygiene: the §8 fork-record arm graded NO spec — FORK_RECORD_CUTOFF is $FORK_RECORD_CUTOFF and every tracked spec predates it. That is the intended state at adoption; its coverage is the self-test fixtures and the marker-contract table, not this corpus."
fi
# Same notice, same footing, for the Tier-1 micro-spec arm (TOOL-aRoutedQuill-1). Counted by date
# alone, so Tier-2 specs inflate it: the safe direction, since it can only stay silent too OFTEN.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ] && [ -n "$SPEC_TIER1_CUTOFF" ]; then
  _t1_n=$(printf '%s\n' "$c12_sel" | awk -F'\t' -v e="$SPEC_TIER1_CUTOFF" \
    '$1 == "P" { b = $2; sub(/.*\//, "", b); if (substr(b, 1, 10) >= e) c++ } END { print c + 0 }')
  [ "${_t1_n:-0}" -gt 0 ] || echo "memory-hygiene: the Tier-1 micro-spec arm graded NO spec — SPEC_TIER1_CUTOFF is $SPEC_TIER1_CUTOFF and every tracked spec predates it. That is the intended state at adoption; the arm's coverage is its self-test fixtures, not this corpus."
fi
# Same notice, same footing, for check 25 (TOOL-dGatedProse-1), keyed on the LIVE count rather than on
# a cutoff: its population empties by specs CLOSING, which nobody configures and so nobody watches.
# It answers the ARMED-and-empty state only; the disarmed state is the notice below this block.
if [ "$STAGED" = 0 ] && [ "$SCOPED" = 0 ]; then
  _rd_n=$(printf '%s\n' "$rd25" | grep -c $'^\004\tL\t' || true)
  [ "${_rd_n:-0}" -gt 0 ] || echo "memory-hygiene: the §2 reader-inventory arm, check 25, graded NO spec — no spec in check 12's selection is LIVE by its test, a status header that is not CLOSED|WONTDO. That is a skip that looks like a pass; the arm's coverage is then its self-test fixtures, not this corpus."
fi
fi
# TOOL-dGatedProse-1: a blank SPEC_FORMAT_CUTOFF skips the whole block above, and check 25 grades check
# 12's selection, so it disarms check 25 as well, whatever that check's own liveness test says. Said
# here, OUTSIDE the block, because inside it the notice would be skipped by the very key it reports;
# and never with the failure prefix, so an assertion reading failures only is unmoved by it.
if [ "$STAGED" = 0 ] && [ -z "$SPEC_FORMAT_CUTOFF" ]; then
  echo "memory-hygiene: check 25, the §2 reader-inventory arm, is DISARMED — SPEC_FORMAT_CUTOFF is blank, and check 25 grades check 12's selection, so it graded nothing. Declare SPEC_FORMAT_CUTOFF in .memory-tree.conf to arm it."
fi

fi

_onepy=""   # 1 once the 13-16 block ran 17-19 in the same interpreter (TOOL-aHastenedSweep-4)
if check_selected 13 14 15 16; then
# 13-15 (waived) + 16 (structural) — id + path corpus classification (delegates to the sibling classifier). ONE grammar and ONE
# walk: this script owns the append-only and index sets and PRINTS them on demand; the classifier
# owns the id grammar it imports from the recall kit. Neither transcribes the other. Every waiver the
# classifier reads is keyed per corpus, and checks 13-15 are armed by the presence of id-orphan-waiver.txt / corpus-path-unresolved.txt; check 16 is STRUCTURAL and behind none.
# When this script's own checks 1 to 5 ran clean it hands --print-index-set's answer down on stdin
# under GOV_INDEX_SET_STDIN=1 instead (TOOL-aHastenedSweep-3).
if [ "$STAGED" = 0 ]; then
  # PRINT WHATEVER IT SAID, then decide the status from the exit code. The classifier has a
  # NON-GATING channel — check 16's not-asked, grace and retired-key notices all print at exit 0
  # — and the old form captured stdout and threw it away unless the run was already red. Every
  # one of those notices was computed and discarded, so the retirement had no notification
  # channel at all and the grace was invisible for its whole life: a skip that looks like a pass.
  # The prefix is written on EVERY run, so an inherited GOV_INDEX_SET_STDIN=1 is blanked whenever the
  # run is not eligible; a here-string is no pipeline, so _idsrc stays the interpreter's own code.
  if [ -z "$ONLY" ]; then
    # ONE INTERPRETER FOR 13-16 AND 17-19 on an unscoped run, over one memoized walk
    # (TOOL-aHastenedSweep-4). gotchas.py --check-with-ids prints `<block>\x1d<rc>\n` per verb,
    # corpus_ids first; the split is parameter expansion only, each block losing its trailing newlines
    # one at a time as `$( )` stripped them (a CR before each too, where Cygwin's and MSYS's do), so
    # both blocks print, red and key exactly as two launches did. A frame that does not split reds
    # LOUDLY under 13-16 with the whole capture, never as a silent second launch.
    _both=$(GOV_INDEX_SET_STDIN=$_IXH "$_PY" "$HERE/gotchas.py" --check-with-ids 2>&1 <<<"${_IXH:+$INDEX_SET}") && {
      ids=${_both%%$'\x1d'*}; got=${_both#*$'\x1d'}
      _idsrc=${got%%$'\n'*}; _idsrc=${_idsrc%$'\r'}; got=${got#*$'\n'}
      _gotrc=${got#*$'\x1d'}; _gotrc=${_gotrc%$'\r'}; got=${got%%$'\x1d'*}
      while [[ $ids == *$'\n' ]]; do ids=${ids%$'\n'}; case $OSTYPE in cygwin*|msys*) ids=${ids%$'\r'} ;; esac; done
      while [[ $got == *$'\n' ]]; do got=${got%$'\n'}; case $OSTYPE in cygwin*|msys*) got=${got%$'\r'} ;; esac; done
      [[ $_both == *$'\x1d'*$'\x1d'* && $_idsrc =~ ^[0-9]+$ && $_gotrc =~ ^[0-9]+$ ]]
    } && _onepy=1
    [ "$_onepy" = 1 ] || { ids=$_both; _idsrc=1; got=""; _gotrc=1; _onepy=1; }
  else
    ids=$(GOV_INDEX_SET_STDIN=$_IXH "$_PY" "$HERE/corpus_ids.py" --check 2>&1 <<<"${_IXH:+$INDEX_SET}"); _idsrc=$?
  fi
  [ -n "$ids" ] && printf '%s
' "$ids"
  # The suite's check 13 claimant arm drives this exit through the engine (TOOL-aGraftedHelix-47).
  # arm-signature: is claimed by
  [ "$_idsrc" -ne 0 ] && status=1
  [ "$_idsrc" -eq 0 ] || [ "$OFFENDERS" = 0 ] || add_offender_keys 13-16 $'\n'"$ids"
fi

fi

if check_selected 17 18 19; then
# 17-19 — the bug-class catalogue (delegates to the sibling module). The catalogue's INDEX is
# generated, every class record declares a gate or says it has none, and a record whose anchors reach
# only the append-only tree is reachable on paper and dead in practice.
# PRINT WHATEVER IT SAID, then decide from the exit code, as the corpus_ids block above does. Two
# lines print at exit 0 and a gate that swallowed them would turn each back into a silent skip: check
# 19's dead-anchor advisory (TOOL-aMendedFleet-23), and an invariant guard or decision the module
# could not resolve, ANNOUNCED inside its green output (TOOL-aGraftedHelix-3 S7), as check 20's is.
if [ "$STAGED" = 0 ]; then
  [ "$_onepy" = 1 ] || { got=$("$_PY" "$HERE/gotchas.py" --check 2>&1); _gotrc=$?; }
  [ -n "$got" ] && printf '%s
' "$got"
  [ "$_gotrc" -ne 0 ] && status=1
  [ "$_gotrc" -eq 0 ] || [ "$OFFENDERS" = 0 ] || add_offender_keys 17-19 $'\n'"$got"
fi

fi

if check_selected 20; then
# 20 — the row documents' grammar, and id collisions INSIDE one file. Delegated for the same reason
# 13-19 are: the assertion is a corpus walk with a pin, which is a Python job, and check-arms.py's
# population is `*.sh` only, so the branches are armed by the module's own selftest.
# The capture is printed on a GREEN run too (TOOL-aRepatriatedFork-9): an undeclared backlog-row pin
# is announced as a NOT MEASURED line inside the module's green output, and a gate that swallowed
# that output would turn the announcement back into the silent skip it exists to replace.
if [ "$STAGED" = 0 ]; then
  if rowg=$("$_PY" "$HERE/row_grammar.py" --check 2>&1); then
    [ -z "$rowg" ] || printf '%s
' "$rowg"
  else
    printf '%s
' "$rowg"; status=1
    [ "$OFFENDERS" = 0 ] || add_offender_keys 20 $'\n'"$rowg"
  fi
fi

fi

if check_selected 27; then
# 27 — a decision row or gotcha ADDED since the mainline merge-base that ranks as a near match of an
# older record must name it, or carry a relation token. Delegated to row_grammar.py, the row
# grammar's owner, for the reason 20 and 24 are (TOOL-cSpliceWarden-6), and ranked with the
# index builder of this kit's id_grammar.py (TOOL-aGraftedHelix-9). Full runs only: it reads a commit
# range, which a staged selection has no use for. The capture is printed on a GREEN run too, because
# its summary line, or its NOT ARMED line, is the only evidence the check graded anything.
if [ "$STAGED" = 0 ]; then
  if relm=$("$_PY" "$HERE/row_grammar.py" --check-relations 2>&1); then
    [ -z "$relm" ] || printf '%s\n' "$relm"
  else
    # arm-signature: near-matches
    printf '%s\n' "$relm"; status=1
    [ "$OFFENDERS" = 0 ] || add_offender_keys 27 $'\n'"$relm"
  fi
fi

fi

if check_selected 28; then
# 28 — a decision row or gotcha whose NORMALIZED text a record of another identity holds, one of the
# holders added since the mainline merge-base: check 27's exact half (TOOL-aGraftedHelix-6).
# Delegated to row_grammar.py for the reason 27 is, and full runs only for the same reason. The
# capture is printed on a GREEN run too: its summary line is the only evidence anything was graded.
if [ "$STAGED" = 0 ]; then
  if contm=$("$_PY" "$HERE/row_grammar.py" --check-content 2>&1); then
    [ -z "$contm" ] || printf '%s\n' "$contm"
  else
    # arm-signature: records hold one content key
    printf '%s\n' "$contm"; status=1
    [ "$OFFENDERS" = 0 ] || add_offender_keys 28 $'\n'"$contm"
  fi
fi

fi

# grandfather stale-line guards (a listed path that no longer exists fails).
# One `git ls-files` + set lookups, NOT `git ls-files --error-unmatch` per path — git is a heavyweight
# fork, so a long grandfather list was one spawn per line (~80s at adopter ic's 522 lines). Entries are
# literal paths, never globs, so exact membership in the tracked set is equivalent.
# UNDER --staged IT RUNS ONLY WHEN ONE OF ITS TWO LISTS IS STAGED, OR A STAGED RENAME'S SOURCE IS LISTED
# (TOOL-aTrimmedHook-2, -6): a commit doing neither can make a listed path stale only by DELETING it, and
# --staged grades no deletion. The whole-repo listing it builds reads beyond the memory tree.
_C5L=1
if [ "$STAGED" = 1 ] && [ -z "$_RENAMED_LISTED" ] && [ -z "${STAGED_SET[$M/project/legacy-files.txt]+x}${STAGED_SET[$M/project/curation-debt.txt]+x}" ]; then
  _C5L=0
  [ -z "$LEGACY$DEBT" ] || echo "memory-hygiene: the legacy/debt stale-line guard is HELD under --staged — neither list file is staged; the push-boundary run grades both"
fi
if [ "$_C5L" = 1 ] && [ -n "$LEGACY$DEBT" ]; then
  declare -A TRACKED_SET
  while IFS= read -r _l; do [ -n "$_l" ] && TRACKED_SET["$_l"]=1; done < <(git ls-files)
  if check_selected 5; then
    badL=$(printf '%s\n' "$LEGACY" | grep . | while IFS= read -r p; do [ -n "${TRACKED_SET[$p]+x}" ] || echo "$p"; done)
    [ -n "$badL" ] && fail 5 "legacy-files.txt lists paths that no longer exist (stale-line guard):
$badL"
  fi
  if check_selected 6 7 8; then
    badD=$(printf '%s\n' "$DEBT" | grep . | while IFS= read -r p; do [ -n "${TRACKED_SET[$p]+x}" ] || echo "$p"; done)
    [ -n "$badD" ] && fail 6 "curation-debt.txt lists paths that no longer exist (stale-line guard):
$badD"
  fi
fi

if check_selected 6 7 8; then
# curation-debt STALE-ENTRY guard, and the per-row report. Its sibling above grades whether a listed
# path still EXISTS; this one grades whether it still HIDES anything, which is the question the
# registry is actually about. Populated by `derive_waived` during checks 6, 7 and 8.
#
# HELD UNDER --staged: there the selection is the staged set, so a listed file nobody staged records
# nothing and would read as stale. The same reason `pop_guard` holds.
#
# The REPORT is not a second verdict. A row silences all three checks whatever it earns, so a waiver
# wider than its fault is real debt — but failing it needs a per-line or per-check waiver grammar
# this registry does not have, and would red two rows on the day this lands, one of them the subject
# of an open owner call. Naming the width costs a line and pre-empts nobody.
if [ "$STAGED" = 0 ] && [ -n "$DEBT" ]; then
  # TWO absences, and NEITHER is this guard's question. A path git no longer tracks is the SIBLING
  # guard's finding. A path still in the INDEX but gone from the WORKTREE is in no check's population
  # either — `index_set` and `files8` both end on `[ -f "$f" ]` — so it records nothing by being
  # absent rather than by being compliant, and printing "delete the row" at it would drain a waiver
  # that is still load-bearing the moment the file comes back. `TRACKED_SET` is in scope because a
  # non-empty `$DEBT` is one of the two things that fills it.
  staleD=$(printf '%s\n' "$DEBT" | grep . | while IFS= read -r p; do
    [ -n "${TRACKED_SET[$p]+x}" ] || continue
    [ -f "$p" ] || continue
    [ -n "${DEBT_EARNED[$p]+x}" ] || printf '%s\n' "$p"; done)
  [ -n "$staleD" ] && fail 6 "curation-debt.txt lists paths that now pass checks 6, 7 and 8 unwaived, so the row hides nothing and the registry has stopped shrinking — delete the row rather than re-justifying it:
$staleD"
  # The denominator is DERIVED, never the literal `6 7 8`. A build README is structurally outside
  # check 8's population and a retired RUN record outside check 7's, so a constant denominator
  # reports a row whose waiver is exactly as wide as its fault as though it were two checks
  # over-wide — which is the opposite of what this report is for. The three selections are still in
  # scope. A LIVE RUN.md is outside all three since TOOL-cMendedVintage-13, so a row naming one can
  # never earn anything and the stale-entry guard above reds it — which is the intended effect:
  # a class exemption and a debt row for the same file are two answers to one question.
  printf '%s\n' "$DEBT" | grep . | while IFS= read -r p; do
    [ -n "${DEBT_EARNED[$p]+x}" ] || continue
    _appl=""
    grep -qxF "$p" <<<"$sel6"   && _appl="${_appl}6 "
    grep -qxF "$p" <<<"$sel7"   && _appl="${_appl}7 "
    grep -qxF "$p" <<<"$files8" && _appl="${_appl}8 "
    printf 'memory-hygiene: curation-debt.txt — %s earns check(s) %sof the %sit is waived from\n' \
      "$p" "${DEBT_EARNED[$p]}" "$_appl"
  done
else
  # A skip that looks like a pass is indistinguishable from coverage, and this one is silent in the
  # leg a pre-commit hook runs. Its two siblings in this same run announce their holds; so does this.
  [ "$STAGED" = 1 ] && printf 'memory-hygiene: the curation-debt stale-ENTRY guard and its per-row report are HELD under --staged — the selection is the staged set, so a listed file nobody staged would record nothing and read as stale\n'
fi

fi

if check_selected 23; then
# ---- 23: every acceptance criterion of a CLOSED Tier-2 unit is EVIDENCED or AMENDED.
# ---- NUMBERED 22 IN THIS COMMENT UNTIL 2026-08-27, AND IT WAS NEVER 22. Every fail arm below
# ---- says 23 and so does the pop_guard; 22 is the review-verdict vocabulary at `:610`, and
# ---- HYGIENE.md item 22 says so too. A spec trusted this header and graded the wrong check.
# ---- TOOL-dUnstalledConvoy-12. Specs number their criteria and nothing joined a built unit back to
# ---- those numbers: `build-complete` reads terminal STATUS only, and the closing-review item says
# ---- outright that it measures a review EXISTS and never what it concluded. This is the join.
# ----
# ---- WHAT IT DOES NOT CHECK, and the header says so because a structural check reads as a semantic
# ---- one to everybody who did not write it: that an observation token names anything real, that the
# ---- observation was actually made, or that an amendment was justified. It reads SHAPE and
# ---- COVERAGE. Its inputs are both authored by whoever built the unit, so a green row here is not
# ---- evidence the unit was built correctly — only that it says which criterion each claim answers.
# ----
# ---- THE HEADING IS LOCATED BY TEXT, never by number, and by the SAME regex the acceptance-witness
# ---- rule above uses. Tier-1 has a light profile in which the section canon is not enforced, so a
# ---- Tier-1 spec's section 6 may be Gates — two closed ones in this corpus are — and a check reading
# ---- section 6 by NUMBER would red a spec that is legal under the format it enforces.
alcut="${ACCEPTANCE_LEDGER_CUTOFF:-}"
# TOOL-aGroundedOrientation-3 AND TOOL-aPrimedKeepalive-6 — TWO BUILDS FIXED THIS INDEPENDENTLY on
# ---- 2026-08-27 and the merge kept both halves, because each carried something the other did not.
# ----
# ---- THE GUARD, which is the shared half: the `--staged` guard its four structural siblings carry
# ---- (`:674`, `:1058`, `:1073`, `:1083`) and this one never got. Without it the pre-commit leg walks
# ---- all specs and all records on every commit regardless of what is staged, which is 94% of that
# ---- leg's wall clock: measured 2026-08-27 node `a`, 963 s as shipped against 54 s guarded,
# ---- uncontended, same staged set. No coverage moves — `.githooks/pre-push` runs the full bar at the
# ---- push boundary, where STAGED=0 and this block runs exactly as before. The class is the one this
# ---- file's own `:111-112` already documents fixing elsewhere: a fork is ~50-100 ms under
# ---- MSYS/Windows, and this block spawns thousands.
# ----
# ---- IT ANNOUNCES ITSELF. A skip that prints nothing is indistinguishable from a check that found
# ---- nothing, which is this repo's named class; the line below is what keeps a held check visible.
# ----
# ---- CHECK 22 IS NOT HELD AND IS NOT THIS BLOCK. It walks every tracked review record on every
# ---- commit with no staged filter, and it stays that way deliberately: the whole `--staged` leg
# ---- measures ~10 s on this corpus once this block is held, so a second scope buys nothing. Worth
# ---- saying because the header comment above this block read `22:` until 2026-08-27 and a spec
# ---- trusted it, graded the wrong check, and shipped the error into a runtime line.
# ----
# ---- MAKE THAT THREE BUILDS, INDEPENDENTLY, AND THE THIRD IS WHY THIS COMMENT SAYS SO.
# ---- `TOOL-aThawedCorpus-5` derived the same guard on a branch that never landed, and its
# ---- merge kept THIS half because the branch's spelling skipped SILENTLY — no announce
# ---- line — which is the class the paragraph above exists to refuse. `TOOL-aThawedCorpus-2`
# ---- was retired to keep `memory hygiene` guardless in <prefix>/gate-legs.json, which is what
# ---- makes the push-boundary compensating control above actually hold on BOTH pre-push arms.
# ----
# ---- NARROWED, NO LONGER HELD (TOOL-dPavedRoad-4). Under `--staged` both listings keep only the
# ---- build folders a staged path sits in (`_SBUILD`), and the units graded are those whose spec is
# ---- staged or whose id a staged log record's `**Evidences:**` line names, each against every
# ---- record in its own build folder, as the full run grades it. A unit the commit names nowhere stays
# ---- silent, and a record in another build evidencing a graded unit is read only by the full run.
# ---- The announce line counts the graded units, so an empty selection reads 0 rather than a pass.
# ---- The listing is git's OWN in full mode, so the filter costs that run no subshell and no fork.
read_al_listing() {   # <pathspec>... -> the tracked paths, kept to the staged build folders under --staged
  if [ "$STAGED" = 1 ]; then
    git ls-files "$@" 2>/dev/null | awk -v pre="$M/builds/" -v keep=" ${!_SBUILD[*]} " \
      '{ r = substr($0, length(pre) + 1); sub(/\/.*$/, "", r); if (index(keep, " " r " ") > 0) print }'
  else git ls-files "$@" 2>/dev/null; fi
}
if [ -n "$alcut" ]; then
  # The ledger, flattened ONCE to `<unit> <label> <form>` triples across every tracked record. A
  # record may carry several `**Evidences:**` blocks; a block ends at the next one or at a heading.
  #
  # ONE awk over a path STREAM, not one awk per record. This loop and the per-spec prologue below
  # were measured together at 962.0 s of a 1398 s full run, 68.8%, and the cost was process
  # creation rather than reading: `TOOL-aMeteredTurnstile-6` puts `bash -c true` between 22.5 ms and
  # 581 ms on this fleet. A STREAM and not awk OPERANDS, because awk handed a path it cannot open
  # aborts the entire pass, where the retired per-file loop skipped that path and continued — and
  # `git ls-files` enumerates the INDEX, so a tracked-but-absent path is a real input. An empty
  # operand list would also make awk read stdin; an empty stream is a no-op. TOOL-aThawedCorpus-4.
  alledger=$(read_al_listing "$M/builds/*/build/*.md" "$M/builds/*/reviews/*.md" | awk '
    { f = $0; if (f == "") next
      j = 0; u = ""; pu = ""; plab = ""; pform = ""; ptok = ""   # per-RECORD reset
      while ((getline line < f) > 0) {    # from a fresh process per file, and losing it would
        sub(/\r$/, "", line)              # a CRLF worktree on Linux delivers the CR into awk
        $0 = line                         # attribute one record'"'"'s criteria to the next
        if ($0 ~ /^\*\*Serves:\*\*/) j = ($0 ~ /\*\*Serves:\*\* *(log|journal) /)  # census: kept alias-compare both tokens: the pattern reads log and its alias as one kind
        if ($0 ~ /^\*\*Evidences:\*\* /) { if (pu != "") { print pu " " plab " " pform "	" ptok; pu = "" }
          u = (j ? $2 : ""); continue }
        if ($0 ~ /^#/) { if (pu != "") { print pu " " plab " " pform "	" ptok; pu = "" }
          u = ""; continue }
        # TOOL-dWitnessedBar-7 S8: a seen-red line is no answer, so it CLOSES the open one and its
        # tokens join no criterion; the block stays open for the answers after it.
        if ($0 ~ /^- seen-red/) { if (pu != "") { print pu " " plab " " pform "	" ptok; pu = "" }
          continue }
        if (u != "" && $0 ~ /^- *(\*\*)?AC[0-9]+/) {
          if (pu != "") { print pu " " plab " " pform "	" ptok; pu = "" }
          lab = $2; gsub(/\*/, "", lab); sub(/[^A-Za-z0-9].*$/, "", lab)
          form = ($0 ~ /`[^`]+`/) ? "obs" : (($0 ~ /amended rev-[0-9]+/) ? "amd" : "bad")
          pu = u; plab = lab; pform = form; ptok = altoks($0)
          continue
        }
        # TOOL-aJoinedCanon-6: the TOKEN list is BULLET-scoped where form is FIRST-LINE-scoped, and
        # the asymmetry is deliberate rather than an oversight. Widening form would reclassify every
        # landed answer whose backtick sits in the wrap, which is a verdict change no criterion here
        # asks for; widening the token list is what lets an answer be joined to its criterion at all,
        # because this corpus wraps and puts the naming half in the wrap.
        if (pu != "" && $0 !~ /^[ 	]*$/) ptok = ptok altoks($0)
      }
      if (pu != "") { print pu " " plab " " pform "	" ptok; pu = "" }
      close(f)
    }
    # Backticked tokens, backtick-JOINED. The extractor is `[^`]+` so a captured token cannot itself
    # contain a backtick, which is what makes the separator safe without an escape.
    function altoks(s,   r, t) {
      r = ""
      while (match(s, /`[^`]+`/)) {
        t = substr(s, RSTART + 1, RLENGTH - 2)
        r = r t "`"
        s = substr(s, RSTART + RLENGTH)
      }
      return r
    }')
  alpop=0; algap=""; albad=""; alnolab=""
  alspecs=$(read_al_listing "$M/builds/*/spec/*.md" || true)
  # The LISTING, guarded, not the post-cutoff population: a tree whose closed Tier-2 specs all
  # predate the cutoff is a real empty and says so below, but a listing that comes back empty
  # while spec files exist is a broken selector, and it reds. That distinction is the whole
  # difference between an announced skip and a check that is dark and looks identical to green.
  [ "$STAGED" = 1 ] || pop_guard 23 "no spec file selected under $M/builds/*/spec/" "$(printf '%s
' "$alspecs" | grep -c . || true)" "$PRE_SPEC"
  # THE PROLOGUE, in ONE awk over the same kind of stream. Every filter the retired per-spec loop
  # applied, IN ITS ORDER, and then the labels — which that loop paid a separate awk and a sort for.
  # The filters: filename date at or after the cutoff; a `**Status:**` line in the first six RAW
  # lines (raw, NOT unfenced — check 23 deliberately differs from check 12 here, and unfencing would
  # move the verdict); CLOSED; Tier-2; an acceptance-criteria heading anywhere; an H1 id; and finally
  # the declared grandfather set. `seq` numbers specs in stream order so the sort below can restore
  # per-spec label order without losing which spec a label came from.
  #
  # A DECLARED, NARROW EXEMPTION, listed by unit id and never by pattern. The cutoff is a DATE and
  # a date boundary falls mid-day: a unit that closed before this grammar existed can share its
  # cutoff date with one that closed after. Back-filling another build's ledger is not this build's
  # to do — a build's own folder owns its own prose — so the exemption is declared, auditable and
  # shrink-only, with its reason beside it in the conf.
  #
  # TOOL-dPavedRoad-4: under --staged the units a commit NAMES — a staged spec's path, in `sfiles`,
  # or an id a staged record's `**Evidences:**` line carries, in `only` — and no other.
  _alonly=""; _alsfiles=""
  if [ "$STAGED" = 1 ]; then
    while IFS= read -r _l; do
      case "$_l" in "$M"/builds/*/spec/*.md) _alsfiles+="$_l " ;; esac
    done <<<"$STAGED_MD"
    [ -z "$STAGED_MD" ] || _alonly=$(printf '%s\n' "$STAGED_MD" | awk -v pre="$M/builds/" '
      index($0, pre) == 1 && substr($0, length(pre) + 1) ~ /^[^\/]+\/(build|reviews)\/.*\.md$/ {
        f = $0
        while ((getline line < f) > 0) {
          sub(/\r$/, "", line)
          if (line ~ /^\*\*Evidences:\*\* / && split(line, w, " ") >= 2) ids = ids " " w[2]
        }
        close(f)
      }
      END { print ids }')
  fi
  alsel=$(printf '%s\n' "$alspecs" | grep . | awk -v cut="$alcut" \
      -v lcut="$LEDGER_LABEL_CUTOFF" -v tcut="$LEDGER_TOKEN_CUTOFF" \
      -v grand=" ${ACCEPTANCE_LEDGER_GRANDFATHER:-} " \
      -v stg="$STAGED" -v sfiles=" $_alsfiles" -v only="$_alonly " '
    { f = $0; seq++
      base = f; sub(/^.*\//, "", base)
      if (base !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-/) next
      if (substr(base, 1, 10) < cut) next        # the retired `sort -C` on two ISO dates, inlined
      hdr = ""; nl = 0; hasac = 0; uid = ""; inac = 0; nlab = 0; fence = ""
      while ((getline line < f) > 0) {
        sub(/\r$/, "", line)
        nl++
        if (nl <= 6 && hdr == "" && line ~ /^\*\*Status:\*\*/) hdr = line
        if (uid == "" && line ~ /^# [A-Z][A-Za-z0-9-]* /) {
          uid = line; sub(/^# /, "", uid); sub(/ .*$/, "", uid)
        }
        # a heading inside a fence is none (TOOL-dIndexedDesign-9 S4), as in the check-12 machine above
        if (line ~ /^[ \t]*(```|~~~)/) { mk = (line ~ /^[ \t]*```/) ? "```" : "~~~"; if (fence == "") fence = mk; else if (mk == fence) fence = "" }
        if (fence == "" && line ~ /^## /) {
          inac = (line ~ /^## ([0-9]+[.]|\[section[.]acceptance\]) Acceptance criteria[ \t]*$/)
          if (inac) hasac = 1
          continue
        }
        if (!inac) continue
        if (line ~ /^([ \t]*(-|\*)[ \t]*)?(\*\*)?AC[0-9]+[a-z]?(\*\*)?([^A-Za-z0-9]|$)/) {
          lab = line
          sub(/^[ \t]*(-|\*)?[ \t]*(\*\*)?/, "", lab); sub(/[^A-Za-z0-9].*$/, "", lab)
          labs[++nlab] = lab
          labx[nlab] = line
        } else if (nlab > 0 && line !~ /^[ \t]*$/) { t = line; sub(/^[ \t]+/, "", t); labx[nlab] = labx[nlab] " " t }
      }
      close(f)
      if (hdr !~ / CLOSED /) next
      if (hdr !~ /Tier-2/) next
      if (!hasac) next
      if (uid == "") next
      if (stg == 1 && index(sfiles, " " f " ") == 0 && index(only, " " uid " ") == 0) next
      if (index(grand, " " uid " ") > 0) next    # grandfathered leaves the COUNT too, as it did
      # TOOL-aJoinedCanon-6: the two ERA flags ride the U row rather than the filename date, so the
      # date comparison stays in awk beside the one alcut already does and bash reads booleans.
      labera = (lcut != "" && substr(base, 1, 10) >= lcut) ? 1 : 0
      tokera = (tcut != "" && substr(base, 1, 10) >= tcut) ? 1 : 0
      print "U\t" seq "\t" uid "\t" labera "\t" tokera
      for (i = 1; i <= nlab; i++) print "L\t" seq "\t" uid "\t" labs[i] "\t" altoks(labx[i])   # S16: a bullet joined, a wrapped span one token
    }
    # PLAY-dOrderedCharter-77 S16: read over a JOINED bullet, so a span is closed as Markdown closes it, by
    # a run of as many backticks as opened it; an unclosed run is literal text. Per line, a double-backtick
    # span paired wrong and the line end reset the error; joined, it would shift every later pair. A
    # backtick inside a span becomes a space, so the backtick stays a safe separator.
    function altoks(s,   r, t, n, rest, k) {
      r = ""
      while (match(s, /`+/)) {
        n = RLENGTH; rest = substr(s, RSTART + n); s = rest; t = ""; k = 0
        while (match(rest, /`+/)) {
          if (RLENGTH == n) { k = 1; t = t substr(rest, 1, RSTART - 1); break }
          t = t substr(rest, 1, RSTART + RLENGTH - 1); rest = substr(rest, RSTART + RLENGTH)
        }
        if (!k) continue
        s = substr(rest, RSTART + n)
        gsub(/`/, " ", t)
        if (t != "") r = r t "`"
      }
      return r
    }')
  # The ledger as a MAP, built once. FIRST-WINS, because the retired lookup was `grep -m1` and a
  # bash associative array is last-wins; getting that backwards would silently reclassify a unit
  # whose ledger carries two lines for one criterion.
  declare -A ALFORM=() ALTOK=()
  while IFS= read -r _al; do
    [ -n "$_al" ] || continue
    # TOOL-aJoinedCanon-6: the row is now `<unit> <label> <form>` TAB `<tokens>`. Split on the
    # TAB first and then split the triple exactly as before, so the FIRST-WINS map semantics
    # documented above are unchanged and a record with two lines for one criterion keeps the first.
    IFS="	" read -r _altriple _altok <<<"$_al"
    _alk="${_altriple% *}"
    [ -n "${ALFORM[$_alk]+x}" ] || { ALFORM["$_alk"]="${_altriple##* }"; ALTOK["$_alk"]="$_altok"; }
  done <<<"$alledger"
  alU=$(printf '%s\n' "$alsel" | grep "^U	" || true)
  # TOOL-aJoinedCanon-6: the two era flags, read BEFORE the label walk because arm B consults them
  # inside it. A U row now carries `<seq> <uid> <labera> <tokera>`; an older stream carrying neither
  # reads as 0 and both arms stay silent, which is what blank-means-off has to mean here too.
  declare -A ALLABERA=() ALTOKERA=()
  while IFS="	" read -r _et _eseq _euid _elab _etok; do
    [ -n "$_euid" ] || continue
    ALLABERA["$_euid"]="${_elab:-0}"; ALTOKERA["$_euid"]="${_etok:-0}"
  done <<<"$alU"
  alpop=$(printf '%s\n' "$alU" | grep -c . || true)
  # Labels sorted per spec, deduplicated, in ONE sort rather than one per spec. `-k2,2n` is the
  # stream order the retired outer loop walked and `-k4,4` is the `sort -u` it applied inside it,
  # so the three failure strings below are built in exactly the order they were before. No LC_ALL,
  # matching the retired `sort -u`, which took the ambient collation.
  declare -A ALHASLAB=() ALSPECLAB=()
  altokbad=""
  while IFS="	" read -r _lt _lseq _luid _llab _ltok; do
    [ -n "$_llab" ] || continue
    ALHASLAB["$_lseq"]=1
    _alk="$_luid $_llab"
    ALSPECLAB["$_alk"]=1
    if [ -z "${ALFORM[$_alk]+x}" ]; then algap="$algap $_luid/$_llab"
    elif [ "${ALFORM[$_alk]}" = bad ]; then albad="$albad $_luid/$_llab"
    fi
    # ---- TOOL-aJoinedCanon-6 ARM B: the ledger answer is joined to its own criterion by CONTENT,
    # ---- not by label alone. Today a label match is the whole join, so an answer can name a
    # ---- different file, command or arm from the criterion it claims to answer and nothing sees it
    # ---- — provably wrong on a CLOSED, green unit. A pair passes when either token CONTAINS the
    # ---- other after case folding, which is loose on purpose: a criterion naming a path and an
    # ---- answer naming that path plus a flag must agree, and only a shared-nothing pair is a
    # ---- finding. An EMPTY list on either side makes this silent for that criterion: an empty spec
    # ---- side is check 12's acceptance-witness arm, and an empty ledger side is the `albad` branch
    # ---- above. Neither is this arm's to re-report, and reporting them here would double-count.
    if [ "${ALTOKERA[$_luid]:-0}" = 1 ] && [ -n "${ALFORM[$_alk]+x}" ] \
       && [ -n "$_ltok" ] && [ -n "${ALTOK[$_alk]:-}" ]; then
      _lhit=0; _lsave=$IFS; IFS='`'
      for _lsa in $_ltok; do
        [ -n "$_lsa" ] || continue
        for _lla in ${ALTOK[$_alk]}; do
          [ -n "$_lla" ] || continue
          if [[ ${_lsa,,} == *"${_lla,,}"* || ${_lla,,} == *"${_lsa,,}"* ]]; then _lhit=1; break 2; fi
        done
      done
      IFS=$_lsave
      [ "$_lhit" = 1 ] || altokbad="$altokbad $_luid/$_llab"
    fi
  done <<<"$(printf '%s\n' "$alsel" | grep "^L	" | sort -u -t"	" -k2,2n -k4,4)"
  # ---- TOOL-aJoinedCanon-6 ARM A: a ledger answer whose label the spec does not number. The
  # ---- existing arms walk the SPEC side and ask what the ledger is missing; nothing walked the
  # ---- LEDGER side, so an answer labelled AC9 on a unit whose §6 stops at AC7 is invisible — it
  # ---- satisfies nothing, blocks nothing, and reads as coverage. Bash associative-array key order
  # ---- is unspecified, so the offenders are SORTED before the string is built; the sibling arms get
  # ---- byte-stable output from a sorted input stream and this one has to earn it explicitly.
  alorph=""
  if [ "${#ALFORM[@]}" -gt 0 ]; then
    alorph=$(for _ok in "${!ALFORM[@]}"; do
        _ou="${_ok% *}"
        [ "${ALLABERA[$_ou]:-0}" = 1 ] || continue
        [ -n "${ALSPECLAB[$_ok]+x}" ] && continue
        printf '%s/%s\n' "$_ou" "${_ok#* }"
      done | sort | while IFS= read -r _or; do printf ' %s' "$_or"; done)
  fi
  # A CLOSED Tier-2 spec with the heading and no labels cannot be evidenced, and "every criterion
  # is evidenced" is vacuously TRUE over none of them. That vacuity is the whole reason this arm
  # exists rather than being an oversight the check tolerates.
  while IFS="	" read -r _ut _useq _uuid; do
    [ -n "$_uuid" ] || continue
    [ -n "${ALHASLAB[$_useq]+x}" ] || alnolab="$alnolab $_uuid"
  done <<<"$alU"
  [ -z "$algap" ] || fail 23 "a CLOSED unit numbers an acceptance criterion that no log record evidences, so nothing says which observation answered it and conformance is unreadable:$algap"
  [ -z "$albad" ] || fail 23 "an acceptance-ledger line is in neither legal form, and there is no third: OBSERVED carries a backticked token, AMENDED names the revision, and anything else is a checkbox:$albad"
  [ -z "$alnolab" ] || fail 23 "a CLOSED Tier-2 spec carries an acceptance-criteria section that numbers no criterion, so every claim about its coverage is vacuously true:$alnolab"
  [ -z "$alorph" ] || fail 23 "a log record evidences a criterion label its own spec does not number, so the answer satisfies nothing and reads as coverage:$alorph"
  [ -z "$altokbad" ] || fail 23 "a ledger answer shares no backticked token with the criterion it claims to answer, so the two are joined by label alone and may describe different things:$altokbad"
  if [ "$STAGED" = 1 ]; then
    printf 'memory-hygiene: check 23 graded %s unit(s) that a staged spec or log record names, against the records of their own build folders; the push-boundary run grades every closed unit\n' "$alpop"
  else
  [ "$alpop" -gt 0 ] || printf 'memory-hygiene: check 23 measured NO unit — every closed Tier-2 spec predates ACCEPTANCE_LEDGER_CUTOFF, so a green verdict here is coverage of nothing\n'
  # TOOL-aJoinedCanon-6: each new arm announces its OWN empty population. Both cutoffs ship ahead of
  # the fleet, so on the landing commit each grades nothing, and a skip that looks like a pass is
  # indistinguishable from coverage. Counted over the same U rows the arms read, by era flag.
  if [ -n "$LEDGER_LABEL_CUTOFF" ]; then
    _lgn=0; for _lk in "${!ALLABERA[@]}"; do [ "${ALLABERA[$_lk]}" = 1 ] && _lgn=$((_lgn+1)); done
    [ "$_lgn" -gt 0 ] || printf 'memory-hygiene: the ledger-LABEL arm graded NO unit — LEDGER_LABEL_CUTOFF is %s and every closed Tier-2 spec predates it. Its coverage is its self-test fixtures, not this corpus.\n' "$LEDGER_LABEL_CUTOFF"
  fi
  if [ -n "$LEDGER_TOKEN_CUTOFF" ]; then
    _tgn=0; for _tk in "${!ALTOKERA[@]}"; do [ "${ALTOKERA[$_tk]}" = 1 ] && _tgn=$((_tgn+1)); done
    [ "$_tgn" -gt 0 ] || printf 'memory-hygiene: the ledger-TOKEN arm graded NO unit — LEDGER_TOKEN_CUTOFF is %s and every closed Tier-2 spec predates it. Its coverage is its self-test fixtures, not this corpus.\n' "$LEDGER_TOKEN_CUTOFF"
  fi
  fi   # the three zero-population notices above are full-mode only (TOOL-dPavedRoad-4)
fi

fi

# --- empty-population report (see pop_guard). Reported ONCE, after every check has run, so the
# --- message names every disarmed selector instead of the first one. A tree that genuinely has no
# --- builds yet is a real case: scaffold it, or set MEMORY_ROOT to the tree that has one.
if [ -n "$POP_MISSING" ]; then
  echo "HYGIENE FAILED — a check selected an EMPTY population. An empty selection prints nothing,"
  echo "HYGIENE which is exactly what a passing check prints, so the gate would be green over an"
  echo "HYGIENE unlinted tree. Either the tree is unscaffolded or a path selector is mis-segmented."
  printf '%s' "$POP_MISSING"
  status=1
  [ "$OFFENDERS" = 0 ] || add_offender_keys population $'\n'"$POP_MISSING"
fi

# --- the crash witness's verdict (TOOL-aWitnessedCrash-1), over the stderr kept since the resolver.
# A builtin read loop, not a grep: the verdict block forks nothing on a clean run (the fork ceiling).
_crash=; _crash_re='^.+: line [0-9]+: '
while IFS= read -r _cl || [ -n "$_cl" ]; do
  _cl=${_cl%$'\r'}  # MSYS grep printed a CRLF line without its CR; so does this loop
  if [[ $_cl =~ $_crash_re ]]; then _crash+=${_crash:+$'\n'}$_cl; fi
done <"$_CRASH_LOG"
if [ -n "$_crash" ]; then
  echo "HYGIENE FAILED — bash reported a runtime error on this engine's stderr, so a check may have stopped part-way and its silence is not a pass:"
  printf '%s\n' "$_crash"
  status=1
  [ "$OFFENDERS" = 0 ] || add_offender_keys crash $'\n'"$(printf '%s\n' "$_crash" | sed -E 's#^(.*/)?([^/]*): line [0-9]+: #\2: #')"
fi

# THE KEYS, numbered where one repeats, on the fd `--offenders` kept for them. Nothing else reaches it.
if [ "$OFFENDERS" = 1 ]; then
  printf '%s' "$OFFENDER_KEYS" | awk 'NF { n[$0]++; print (n[$0] > 1 ? $0 "#" n[$0] : $0) }' >&3
fi
# THE LIVENESS LINE (TOOL-aSparedSpawn-7 S6), the third exit-0 channel the header names: what the
# scoped run graded, sorted. A requested id no guard recorded exits 2, since its verdict would be silence.
if [ -n "$ONLY" ]; then
  _ran_sorted=$(printf '%s\n' $RAN | sort -un | tr '\n' ' '); _ran_sorted=${_ran_sorted% }
  # TOOL-aTrimmedWait-2: a scoped run names its scope and the count of specs it graded, `P` lines.
  if [ "$SCOPED" = 1 ]; then
    _c12_t=$'\n'$c12_sel; _c12_u=${_c12_t//$'\n'P$'\t'/}; _c12_p=$(( (${#_c12_t} - ${#_c12_u}) / 3 ))
    echo "HYGIENE --only $ONLY_SEL ran checks ${_ran_sorted:-none} over $_c12_p spec(s) of $SCOPE_ARG"
  else
    echo "HYGIENE --only $ONLY_SEL ran checks ${_ran_sorted:-none}"
  fi
  for _o in $ONLY; do
    case " $RAN " in
      *" $_o "*) ;;
      *) echo "HYGIENE --only: check $_o was requested and no guard for it ran, so its verdict would be silence"; exit 2 ;;
    esac
  done
fi
exit "$status"
