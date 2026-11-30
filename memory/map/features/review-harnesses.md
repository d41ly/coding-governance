# review-harnesses — the workflow scripts, and the trust accounting they do or do not carry

```toml
feature = "review-harnesses"
title = "Workflow review harnesses — one pipeline, three implementations, one hardened"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = [
  "workflow script syntax",
  "review-join ban (no ref-keyed join)",
  "review-join self-test",
  "spec-audit opt-in pack self-test",
  "review-replay selftest",
  "tier2-review self-test",
  "unattended-build self-test",
]
kits = []
git-hooks = []
harness-hooks = ["PreToolUse tools/workflows/spec-audit-optin.js"]
workflow-scripts = [
  "check-review-join.js",
  "check-workflow-syntax.js",
  "drift-audit-code.js",
  "drift-audit-code.template.js",
  "drift-audit-state.js",
  "drift-audit-state.template.js",
  "orient-counterfactual.js",
  "script-views.js",
  "spec-audit-optin.js",
  "tier2-review.js",
  "tier2-review.template.js",
  "unattended-build.template.js",
]
skill-engines = []
rendered-skills = []
gotcha-classes = ["degradation-known-but-unreported.md", "node-check-is-not-a-syntax-gate.md", "observed-by-claim-no-arm-discharges.md", "test-oracle-read-from-a-historical-sha.md",
  "portability-sweep.md", "topology-sweep.md", "adopter-migration-sweep.md", "read-allowlist-admits-a-writing-option.md",
  "record-omits-a-figure-its-spec-names.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/workflows/*",
]
```

## Constraints & why

- Its `[[regenerate]]` render row is staged, stage 1, with a row-level `check`, the parity script's compare mode, since `[check]` declares none (TOOL-aPrimedIndex-1).
**A workflow script has no filesystem and cannot import.** Everything it branches on arrives through
`args`, which is delivered as a STRING even when the caller hands it JSON. The consequence that
surprises every new author is that a lens catalogue cannot be read from a declaration file by the
harness itself, and that a shared helper module is not available — `boundedParallel` and `chunk` are
inlined byte-alike into all three harnesses on purpose. The governance template instructs that
duplication explicitly rather than treating it as debt, so the charter's factory-at-instance-two rule
does not apply to these files.

**The fan-out is bounded in the committed file, since TOOL-dFairHearing-16.** The review kit's
`check-verifier-fanout.js`, run by the merge bar over every harness, denies an `agent(` fanned over a
receiver it cannot prove bounded, or a bound it cannot resolve to an integer at or below the hook's
constant; `check-review-join.js` holds the ref-keyed join ban, and the `spec-audit-optin.js` pack, a
PreToolUse hook on `Workflow` calls, the spec-audit opt-in. All three read the review kit's `tools/workflows/script-views.js` or the hooks kit's `tools/hooks/scratch-guard.js`'s
exports. Two authoring traps live here: the batching assignment must be ONE line ending in its
marker comment, and a trailing semicolon on a bound constant declaration defeats the binder.

**A sidechain agent holds no `Agent` tool**, so a harness cannot delegate a review kind to a child
that runs its own lenses. That capability is absent rather than policed, which is why the fan-out
decision has to be made in the orchestrator.

**`tier2-review.js` survives a dead fan (`TOOL-dDerivedDocket-29`).** Under `workerType: 'none'`
every lens and skeptic batch writes its result under `<git-common-dir>/review-lenses/<key>/` before
it returns, and `path` is required on all three agent schemas. A judge writes its file ONLY under
`none`: the absent default, Plan, holds no Write tool, so a deferred return under it carries
`durable: false` and a re-run dispatches every judge again (`TOOL-aMendedFleet-111`). A judge
spawned under a role from the harness's `roles` argument is a named type too, so it writes no file
and the run is not durable (`TOOL-aOrientedCast-5`). The build
harness's spec audit passes `none` for that reason. The key is the kind, the round, the pinned subject (the
RESOLVED base and head for a diff review) and a print of `context`, `byDesign` and `priorFindings`.
One probe agent reads the directory first, because the script has no filesystem, and a file is
reused only when its own `key` field matches; a verify file also needs its batch's claim print. Any
null agent makes the return `exit: 'deferred-platform'` with the `pending` labels and no blocker
count, and the build harness returns that deferral instead of throwing. The drift-audit siblings
keep the all-or-nothing fan. Nothing prunes old key directories.

**Each stage's reasoning effort arrives in `efforts`, keyed as `roles` is (`TOOL-aOrientedCast-10`).**
A named stage's `agent()` options carry `effort`; an unnamed one carries none and runs at its agent
type's level, else the session's, and every stage's level is logged with its source. The harness
grades the shape only, lower-case letters, because the vocabulary is the roles kit's and a script
cannot import it. The resume probe never takes one, and `efforts` stays out of the review key: effort
moves how hard a judge reasons, not what it was asked. The caller composes it per WORKFLOW with
`handoff.py stage-efforts`, since this harness serves spec review and closing review at two levels.

**Every agent the three declared harnesses spawn is labelled `<slug> · <scope> · <stage>`, and each
run's first log line and leading return key, `identity`, say the same of the run
(`TOOL-aOrientedCast-27`).**

## Shared seams

`tools/workflows/check-review-join.sh` scans every `*.js` under `tools/` with NO marker filter, so a
new harness landing in this directory is graded from its first commit. `check-verifier-fanout.sh`
and `check-workflow-syntax.js` both select their population by the literal `export const meta =`
regex, so a harness spelling that export any other way silently drops out of both. That is a real
selection seam and not a formality.

`check-verifier-fanout.sh` delegates its predicate to `check-verifier-fanout.js` over `tools/workflows/script-views.js` rather than
re-implementing it, which is the shape any second entry point on a hook predicate should copy: one
predicate, two callers.

The three harnesses share a pipeline that is not shared code — primed lenses, batched skeptics
defaulting to refute, one synthesis, joined on an integer the orchestrator assigns.

**The unattended build harness is RENDERED, not shipped.** `unattended-build.template.js` is the
source, and `check-protocol-parity.test.sh --render` writes `unattended-build.js` beside it with the
kit's own directory, the tool root, and the memory-tree kit's directory filled in. Apply writes an
engine file verbatim, so the four install paths the harness spells used to reach an adopter at
another prefix naming files that adopter did not have. The third token is PROBED from the tracked
tree rather than derived from the prefix, because an adopter may install that kit flat. The harness
is claimed by the unattended dossier and its template here, because this kit renders it. Its
suite is `unattended-build.test.sh`, claimed here beside the tier2-review and review-join suites:
it exercises `unattended-build.js` and `unattended-unit.js` with stub hooks in place of the
Workflow runtime, and it is held on the bar like its siblings (`TOOL-aWokenSentinel-21`, enrolled
in this claim, the `PASS` count line and the subject pin by `TOOL-aWokenSentinel-27`).

**The build harness REQUIRES a `scratch` argument, and it is the one path that cannot be rendered.**
The session scratchpad is in the caller's system prompt and nowhere a workflow script can read, and
it changes with every session, so `args` is its only carrier. The parent refuses without it and
refuses one that is not absolute by shape, folds backslashes to `/` once, spells it in `GROUND` —
the preamble every agent it spawns reads — and hands it to every child in `dispatch.args` beside
`repo`, `slug`, `mode`, `driver`, `ground` and `checklist`. `unattended-unit.js` refuses without it
and refuses a `ground` that does not name it, so a hand-composed dispatch cannot hand a child a
different root from the one its grounding sentence tells the agent to use (`TOOL-aProbedUnit-4`).
The drift-audit siblings, and `tier2-review.js` on a diff review, still tell their agents nothing
about temporary files; a spec audit hands its lenses `scratch` (`TOOL-aEvidencedLens-2`).

**`review_replay.py` scores a review for RECALL against a past round** (`TOOL-aSightedSkeptic-9`):
`--known` reads a past diff-review record's confirmed findings, one per RAW finding from its finding
appendix, else one per adjudicated item from its legacy item table, and prints which unit it read;
`--candidate` reads the appendix of a report the harness wrote, and both are refused
unless they reproduce their own stated confirmed count. `--corpus` lists the replayable records with
ONE `git cat-file` for the whole walk. Its `--selftest` is the held leg `review-replay selftest`,
declared in this kit's `kit.toml` because the tool ships, unlike the `*.test.sh` suites beside it.

**`check_by_design_parity.py` holds the by-design head across two kits** (`TOOL-aGraftedHelix-28`).
The memory-tree kit's `gotchas.py` prints the head through `render_by_design`, and every template in
the checker's `EVALUATED_TEMPLATES` spells it: `tier2-review.template.js` and
`unattended-build.template.js` each find it with `BY_DESIGN_HEAD`, and the build harness emits its
merged head from `BY_DESIGN_FORMAT`; a rewording in one makes a harness log `none supplied`, which
reads as "no invariant touched". The checker calls the renderer, runs each pattern in `node` and
renders the format at the same counts, so it compares behaviour, never text. Its population is
DERIVED (`TOOL-aGraftedHelix-32`): it scans its own directory and the memory-tree kit for the head's
fixed tail and reds on a spelling outside the evaluated set. It rides `check-protocol-parity.test.sh`
in check mode over the memory-tree directory that leg already resolves, so no new leg exists and the
sibling kit stays a derived path. Its `--selftest` runs from the build-harness suite, not the bar.
`check-workflow-syntax.js` also bans a `git commit` line with no ` -- ` pathspec in any workflow
script, since a pathless commit takes every entry already staged (`TOOL-aGraftedHelix-32`). The pass
grades a commit anywhere on a code line, `git -C` included, skips comments and `git commit-tree`,
prints how many lines it graded, and reds a zero beside the build harness render as a dead probe; the
build harness refuses a declared `specAudit` beside no pinned `base` (`TOOL-aGraftedHelix-36`).

## Gaps

- **The pipeline is still implemented three times, and since `aSightedSkeptic` the three no longer
  carry the same accounting.** `tier2-review.js` alone has the skeptic's `uncertain` verdict, its
  `fixVerdict`/`fixNote` judgement of each proposed fix, the skeptic's binding severity grade with
  `regraded`, the dispatch-keyed lens on every finding, and the findings `ledger`,
  `confirmedFindings` and rendered `appendix`; the drift-audit siblings have none of them. What
  follows is the accounting all three DO share. `TOOL-dTieredTribunal-3` ported it: both drift-audit
  siblings gained the dead-lens count, the
  dead-skeptic count, the spurious and duplicate and conflict counters, the synthesis-death log, and
  two guarded early returns — one for an all-dead lens fan and one for an empty configured set, which
  are different states and had been collapsible into a `0 === 0` misread. `lensesRun` is the
  SURVIVING count in both, an integer, where `drift-audit-state.js` had returned the configured slug
  list and `drift-audit-code.js` had returned nothing. A disagreeing repeat verdict now DEMOTES its
  finding to unverified instead of keeping whichever arrived first. What remains true is the shape:
  three files, one pipeline, no shared module, because workflow scripts cannot import. A future
  divergence has nothing structural stopping it — only the provenance comments each ported guard now
  carries, naming the unit that originally earned it.
- **`tier2-review.js` takes a review KIND now, and the other two do not.** `TOOL-dTieredTribunal-11`
  gave it a closed two-value `kind` defaulting to `diff-review`, and six things dispatch on it: the
  acquire sentence, the lens catalogue, the context default, the anchor predicate, the finding
  schema's address field, and the record's kind token. A spec audit's anchor is a pinned BLOB per
  subject rather than a commit range, and the lens verifies it with `git hash-object` because the
  orchestrator holds no filesystem — which is what makes that anchor a check that can fail. What
  remains a gap is the other two harnesses, which still know only their own subject, and the fact
  that a kind is a parameter rather than a profile: adding a third would mean a third branch at each
  of the six sites, and the enforcement hook admits no registry that would collapse them.
- **`blockers` and `highs` are COUNTED from ids, but the severities are still the synthesis's word.**
  `TOOL-dMergedTally-1` stopped the synthesis agent typing the two integers: it returns `items`, each
  a severity and the raw confirmed ids it merged, and the harness counts over raw ids and returns
  null when an id sits in no item or in two. The typed integers had counted ITEMS against a
  `confirmed` that counts raw findings, and the build harness's disposal guard subtracts one from the
  other. What stays a prompt property is that the item list matches the table the same agent wrote
  into the report: nothing re-reads the record.
- **The two enforcement points AGREE now, and the modality gap is closed for one rule.**
  `TOOL-dTieredTribunal-14` lifted the ref-keyed-join ban into the agent limit hook (retired by TOOL-dBoundRoles-25) as its fifth
  rule and made `check-review-join.sh` delegate through `--only=join`, so both entry points share one
  predicate and an inline `script` string on a `Workflow` call is judged by it. What remains true is
  the general shape: every OTHER file-scoped scanner in this directory still covers the committed
  harnesses only, and a rule that lives in a gate rather than in the hook is still blind to the
  modality where the defect happens.
- **NEITHER sibling parses `args`.** Both are `const a = args || {}` with no JSON parse, at
  `drift-audit-state.js:47` and `drift-audit-code.js:48`, so a caller handing either a string falls
  back to the current directory — the wrong-repository defect `tier2-review.js` was hardened against
  and neither sibling was. Deliberately out of scope for the port, and tracked as
  `TOOL-dTieredTribunal-4`.

- **`orient-counterfactual.js` is a MEASUREMENT harness, not a review one, and it is the FIRST
  file here to put the sequential-loop marker on a loop header.** `TOOL-aReplayedCard-5` shipped it: one stage-2
  orientation arm per call, two kickoffs under `for (const i of RUNS)` with `gov:sequential-agents(2)`
  over a marked two-element literal, tokens as `budget.spent()` deltas and wall as the agent's own
  `date` readings, every run under a closed four-value `outcome`, and a single default-type fallback
  spawn OUTSIDE the loop because the hook admits one marked loop per script. It carries no lens, no
  skeptic and no synthesis, so none of the trust accounting above applies to it; what it shares
  with its siblings is the `args` parse-then-refuse guard and the returns-a-record-writes-nothing
  shape. Its agent definition ships beside it as `orient.agent.md`, which the inventory
  does not key — a template the runner copies to `.claude/agents/` by hand is not a workflow script.

## Reuse affordance

seam: tier2-review.js — reuse as the reference implementation of the pipeline and of every trust
counter; extend by copying a guard together with the comment naming the unit that earned it, because
the provenance is the only thing that stops the guard being deleted as noise later.
seam: check-review-join.sh — reuse for a source-level absence assertion over the harness population.
It no longer HOLDS a predicate: it selects the population and delegates to `check-review-join.js`,
so extend it by adding a rule to the hook and a member to that closed set, never by re-implementing
one here. Literal blanking is load-bearing and lives in the hook, because the reference harness
necessarily spells the banned expression while documenting it.
seam: script-views.js — reuse as the single scanner for any fan-out rule that must reach an inline
script; extend by delegating from a file gate rather than re-implementing, the way
check-verifier-fanout.sh already does.
seam: check-protocol-parity.test.sh — reuse as this kit's ONLY renderer, and as the leg that grades
what it rendered; extend by adding a `PAIRS` row and a `rendered` rule in `kit.toml`, never by
writing a second renderer. A template in the kit dir with no row reds, so a new one cannot ship
ungraded. A token only some templates carry is resolved PER PAIR: an unanswered probe skips, by name
and out loud, only the pairs whose template needs it, so a new token cannot cost an install the
pairs that never use it (`TOOL-dPolishedVitrine-1`, round 1 F3).
