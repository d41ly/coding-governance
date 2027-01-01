export const meta = {
  name: 'unattended-build',
  version: '1.13', // gov:kit unattended-build@1.13 — engine identity (the .template.js is the source; the .js beside it is RENDERED by check-protocol-parity.test.sh --render)
  description:
    'Runs a build SPEC -> AUDIT -> DISPOSAL as ordered stages of ONE program, then hands the caller an ordered roster and stops. Stage order is a property of control flow rather than of an agent recollection across a context that compacts, and the roster is unreachable unless the audit verdict is terminal. The SPEC stage ends in ONE commit of the specs its writers authored, so the audit pins them at HEAD in the same call. AUDIT is opt-in: with no `specAudit` arg the stage announces itself OFF by declaration and the roster follows SPEC completion.',
  phases: [
    { title: 'Spec', detail: 'author the missing spec of every DUE unit, one whose parents are built or being built, in the declared order, no code; then ONE agent commits the authored specs' },
    { title: 'Audit', detail: 'delegate to tier2-review.js as a spec-audit, passing `context` (the build README and run mandate), `specs` (the spec format and every sibling spec), `checklist` (a caller\'s, else the resolver\'s gotchas.py --for-paths output, merged with the spec commit\'s checklist items, its by-design block left out; that checklist reads its invariants at the pinned `base` when one is passed, else at the spec commit\'s parent, which is the block the audit-OFF hand-out carries) and `scratch`, plus `priorFindings` and a per-subject `prevBlob` on a fold re-invoke; record the round, after the disposal at zero blockers so the disposition field is what was promoted, and under a declared `disposal` after it at every exit so the row counts what the disposal did. Only when `specAudit` is declared: absent, the stage logs OFF by declaration and delegates nothing' },
    { title: 'Disposal', detail: 'dispose every confirmed and unverified finding over the whole spec set, by nature under `disposal: by-nature` and by severity under `promote-all` or with no `disposal`, join each finding to a unit and a rev under either declared value, then hand out the roster, withheld on a clean round until its spec-audit record exists' },
  ],
}

// ---------------------------------------------------------------------------------------------
// WHAT THIS BUYS AND WHAT IT CANNOT BUY, first, because the second half is the one a reader will
// otherwise assume away.
//
// IT BUYS STAGE ORDER. The SPEC stage's await completes before the AUDIT stage begins, and the
// ROSTER HAND-OUT is unreachable except through both AND through a terminal audit verdict. That is
// JS control flow, not a rule anybody remembers, and it is the whole mechanism: a unit cannot be
// dispatched before it is specced inside a harnessed run. It is the defect the owner's prompt reports — "build can run
// BEFORE they are specced with spec written postfactum" — and the one this file closes.
// THE AUDIT STAGE IS OPT-IN (TOOL-aBlindedTrial-3). It runs only when `args.specAudit` carries the
// `spec-audit: <date>` override the driver's preflight read off the build README; absent, the stage
// logs OFF by declaration, awaits nothing, and the hand-out follows SPEC. The owner's ruling of
// 2026-09-20 is "forbidden unless overridden", so a default that audited when nobody asked would be
// the behaviour being retired — and a runtime with no filesystem cannot read the README itself, so
// the fact arrives as an argument like `runStateExists` does.
//
// IT CANNOT BUY ENFORCEMENT. A Workflow script has NO FILESYSTEM. Every observation it makes is a
// claim its own agent returned, so nothing here can verify that a spec exists, that a gate passed, or
// that a commit happened. The refusal that makes the order real lives in the driver, where the tree
// is readable — and it refuses LESS than this sentence used to claim. `--dispatch` refuses a unit no
// tracked spec defines (MISSING) and one whose spec grades THIN, both unconditionally; it grades
// ORDER only where THIS unit AND the sibling ahead of it BOTH carry an `order` verb, so the order arm
// is CONDITIONAL and a sibling carrying none stops blocking. The `pass-order history` leg refuses a
// CLOSED unit whose build commit predates a conforming spec for it. A stage in this file claiming to
// VERIFY the tree would be the could-not-fail shape this repo names.
//
// ---------------------------------------------------------------------------------------------
// ATTENDED MODE — WHAT IT BUYS AND WHAT IT LOSES (TOOL-aStagedLane-2)
//
// A CLOSED PAIR, DEFAULTING TO `unattended`, so every existing caller is unchanged and none has
// to be migrated. Making `attended` the default would silently weaken all of them.
//
// WHAT ATTENDED MODE BUYS: the STAGE ORDER, which is JS control flow and does not touch the
// driver at all. That is the property this harness exists to provide, and it is the whole of what
// survives without a run-state file.
//
// WHAT IT LOSES — five things, and they are NOT all refusals, which is why they are listed apart:
//   1. the `--review` ROUND RECORD. Nothing records that an audit round happened; the review
//      artifact under the build's reviews folder is the only trace, and nothing here refuses a run
//      that never files one.
//   2. `--dispatch`'s SPEC-STATE AND ORDER REFUSAL — the tree-reading checks that a unit is neither
//      MISSING nor THIN, plus an order check that fires only where this unit and the sibling ahead
//      of it BOTH carry an `order` verb. What replaces it is weaker BY CONSTRUCTION: an agent's
//      claim about a state the caller resolved, not a refusal the driver made against the tree.
//   3. `--dispatch`'s WRITE-SET RECORD. No declaration of what a pass will write exists.
//   4. `--brief`'s record of what each pass was handed.
//   5. `--rescope`'s amendment row.
//
// AND M4's DISPOSAL CLAUSE IS REACHABLE HERE SINCE TOOL-aProbedUnit-7. The DISPOSAL STAGE below
// runs on the CONFIRMED COUNT and not on the verdict, so attended mode — whose verdict is computed
// from the blocker count and reaches the hand-out only at zero blockers, the CONVERGED one — still
// reaches the stage whenever highs, mediums or lows stand confirmed. What it loses there is the
// `--rescope` row: a promotion in this mode is a README roster row and a spec, with no amendment
// record behind it. TOOL-dFoldedAudit-3 leaves that predicate alone: `disposal: by-nature` folds a
// LOCAL finding and promotes one that needs a new mechanism, and `promote-all` or no `disposal` keeps
// the severity rule, all three on the same count.
//
// THE S7 WARNING DEPENDS ON THE CALLER AND NOT ON DETECTION. A workflow script has no filesystem,
// so this file cannot see whether a run-state file exists; `runStateExists` is a fact the caller
// supplies, and a caller that supplies nothing gets NO WARNING. That is a real hole and it is
// named here rather than left for a reader to assume away.
// IT DOES NOT COVER orientation, preflight, the owner turn, closing, landing or the keepalive. Those
// are main-loop acts by construction: the scheduling store is in-memory and session-scoped, and
// `--close` and `--landed` run after this returns.
//
// AT MOST TWO UNITS BUILD AT ONCE, AND THE `start:` LINE OF `--plan <slug> --paths` NAMES THEM
// (TOOL-aCountedHours-39). It reads two declared facts, no shared declared file and no consumes-from
// edge either way; a shared `order` value does not decide it. `TOOL-cBriefedPilot-21` ratified
// `parallelism route: none` because two passes could not commit without racing one index. They no
// longer do: each commits on a branch of its own, in a worktree of its own, and the main loop merges
// them one at a time. This program still starts no builder: the caller makes one call for each unit,
// told how by the hand-out's `dispatch.startGroup`, which attended mode, with no run-state file, lacks.
//
// ---------------------------------------------------------------------------------------------
// TWO SHAPES HERE ARE FORCED RATHER THAN CHOSEN, and both come from one denial.
// The agent limit hook (retired into the review kit's fan-out gate) refused an `agent()` inside ANY loop body when this file was written,
// with a closed whitelist naming no marker for the case. `TOOL-dFoldedVerdict-4` has since added
// `gov:sequential-agents(<K>)`, so a bounded sequential loop over a proven-bounded identifier is now
// admissible and these are no longer the only shapes. Both are KEPT because both remain correct:
// stage order is structural either way, and a convergence loop's iteration count is data-dependent,
// so it has no bounded receiver to name and the marker cannot reach it. The shapes it admitted were
// a bounded
// PARALLEL fan — which the ratified verdict above forbade for passes that commit — and a SINGLE call. Measured by running
// the hook's own predicate over two earlier drafts of this file; it denied every loop site, calling
// a strictly sequential `await agent(...)` "a loop-built thunk array". The conflict is PARKED for
// the owner rather than worked around, because restructuring a call into a helper the loop invokes
// would be textually indistinguishable from the evasion the rule names.
//
//   1. THE DISPOSAL STAGE IS ONE AGENT over the whole spec set, rather than one per blocker — and
//      since TOOL-aHoistedPass-6 it is the ONLY stage the one-agent shape applies to. The BUILD
//      stage that held the ordered unit list is GONE: the units are handed back to the caller as an
//      ordered roster, and the caller makes one main-loop `Workflow` call per unit, which is a call
//      the fan-out hook actually sees. Per-unit order rests on `--dispatch`'s refusal, which reads
//      the tree — stronger than a JS loop where it fires, and CONDITIONAL on both this unit and the
//      sibling ahead of it carrying an `order` verb.
//      THE SPEC STAGE IS A BOUNDED PARALLEL FAN at TOOL-aStagedLane-3, of writers over groups of
//      slices. That does not contradict the ratified `parallelism route:
//      none` above: the verdict failed on E4, two passes COMMITTING without racing one index, and
//      the spec writers author and never commit — one commit stage commits once after they return,
//      or the caller does when it pinned `subjects` (TOOL-aGraftedHelix-15) or passed `commitSpecs: false`.
//      Leaving this claim unscoped would have left the file's own header describing a shape it no
//      longer has, which is the drift class this repository gates for.
//
//   2. THE CONVERGENCE LOOP LIVES IN THE CALLER, and this file holds the GATE. A convergence loop's
//      iteration count is data-dependent by definition, so unlike case 1 there is no bounded unroll.
//      What had to be structural still is: a `CONVERGING` verdict RETURNS an EMPTY roster, so no
//      caller error can build on a spec set the review is still working through. The owner's
//      2026-09-01 ruling survives in the half that matters — the verdict decides, and NO round cap
//      exists anywhere in this file.

// ---------------------------------------------------------------------------------------------
// THE SPEC COMMIT (TOOL-aGraftedHelix-15). The writers author and never commit, and the AUDIT
// resolver pins each spec at `HEAD`, so every first call on a build with a MISSING spec and a
// declared audit threw `no spec subjects could be pinned`, and a re-invoke under `resumeFromRunId`
// replayed the resolver's cached empty answer: `wf_7b67cf1d-995`, the second throw in 20 ms. ONE
// agent now commits the authored specs after the fan has returned, when it is the only writer left,
// and the program writes each committed path back onto its unit.
// WHAT IT BUYS: one call from SPEC through AUDIT on a build whose specs it authors, and a roster
// whose authored units carry their committed `specPath`.
// WHAT IT CANNOT BUY: proof the commit happened. `sha` is its agent's claim; the cross-check is the
// resolver's separate read at `HEAD` on the audit route, and `--dispatch`'s MISSING refusal off it.
// It does not commit a disposal fold or a promoted spec, which stay the caller's to commit. It does
// not run beside caller `subjects`, which say the caller committed. It does not make a refusal
// resume-safe: a resume replays every agent call whose prompt is unchanged, so each refusal that
// asks for a commit names the re-invoke that is (`resumeRemedy`). A caller committing in the same
// worktree while this call is outstanding meets git's index lock, which the stage reports as
// `committed: false`.

// --- cap-6 fan-out, INLINED FROM THE SIBLING REVIEW HARNESS (TOOL-aStagedLane-3 S2) ----------
// NOT A REUSE — A COPY, and the difference cost this spec two review rounds. `boundedParallel` was
// never in this file: it lives at that harness's line 17 and the copies elsewhere are in the two
// drift-audit workflows. Workflow scripts cannot import, so a second marked copy is the only shape
// available, and `tier2-review.js` REMAINS THE OWNER of the cap literal — this one carries the same
// value and names that file so the two are one figure with a stated source rather than two
// declarations drifting apart.
//
// The marker on the slice line below is what the fan-out gate `check-verifier-fanout.js` reads to admit the raw primitive. Do not
// spell that token anywhere else in this file, including in prose: the hook scans line by line and
// treats any line carrying it as a marked one, so a comment ABOUT the marker is read as a marker
// claiming a bound over nothing, and denies the whole file. Learned here. Grammar:
// the hooks kit's own README.
async function boundedParallel(thunks, cap = 6) {
  const out = []
  for (let i = 0; i < thunks.length; i += cap)
    out.push(...(await parallel(thunks.slice(i, i + cap)))) // gov:bounded-fanout
  return out
}
function chunk(a, n) {
  const out = []
  for (let i = 0; i < a.length; i += n) out.push(a.slice(i, i + n))
  return out
}

// --- TOOL-dWellOiledMachine-969 — every text this script hands an agent, as `PROMPTS` ------------------------
// One `harness.unattended-build.<name>` section of the playbook kit's harness-prompt template per text and per
// fragment a text composes, its fixed lines the units of <prefix>/workflows/instructions.toml scoped to it, and
// rendered here by `render_playbook.py --render-scope messages` (TOOL-dWellOiledMachine-21 S4, S6), by the
// migration rule of TOOL-dWellOiledMachine-968. Edit a unit or a section, then re-render: never edit the region.
// A helper below chooses a section and fills its slots; it holds no prompt prose (spec 968 R6). A value carried
// inside a line renders once more on its own line at its section's end (R3), a line over a unit's cap is cut at
// a sentence, `; ` or `, ` boundary (R4), and a fixed line no value or definition types carries one code span
// around one of its words (R4, F3). `GROUND` and a typed stage's stamp open each text on lines of their own.
/* gov:harness-prompts */
const PROMPTS = {
  "harness.unattended-build.batch-all": {
    "text": "PROMOTE every MEDIUM and every LOW too, each into a unit of its own (`review.findings all-own`), never batched: each unit's spec names its finding by report id in its §1. Add each such unit by the same",
    "slots": []
  },
  "harness.unattended-build.batch-all-nature": {
    "text": "PROMOTE every NEW MECHANISM MEDIUM and LOW too, each into a unit of its own (`review.findings all-own`), never batched: each unit's spec names its finding by report id in its §1. Add each such unit by the same",
    "slots": []
  },
  "harness.unattended-build.batch-blocker": {
    "text": "PROMOTE every HIGH, MEDIUM and LOW too, BATCHED (`review.findings blocker-own`): all of them go into ONE unit whose spec names every finding by report id in its §1 and gives each its own §2 item. Use TWO units only when the minors split into two disjoint write sets by BUILD-METHOD M6's clauses, so the halves build concurrently — never one unit per minor. Add each batch unit by the same",
    "slots": []
  },
  "harness.unattended-build.batch-blocker-nature": {
    "text": "PROMOTE every NEW MECHANISM HIGH, MEDIUM and LOW too, BATCHED (`review.findings blocker-own`): all of them go into ONE unit whose spec names every finding by report id in its §1 and gives each its own §2 item. Use TWO units only when the minors split into two disjoint write sets by BUILD-METHOD M6's clauses, so the halves build concurrently — never one unit per minor. Add each batch unit by the same",
    "slots": []
  },
  "harness.unattended-build.batch-high": {
    "text": "PROMOTE every MEDIUM and every LOW too, BATCHED: all of them go into ONE unit whose spec names every finding by report id in its §1 and gives each its own §2 item. Use TWO units only when the minors split into two disjoint write sets by BUILD-METHOD M6's clauses, so the halves build concurrently — never one unit per minor. Add each batch unit by the same",
    "slots": []
  },
  "harness.unattended-build.batch-high-nature": {
    "text": "PROMOTE every NEW MECHANISM MEDIUM and LOW too, BATCHED: all of them go into ONE unit whose spec names every finding by report id in its §1 and gives each its own §2 item. Use TWO units only when the minors split into two disjoint write sets by BUILD-METHOD M6's clauses, so the halves build concurrently — never one unit per minor. Add each batch unit by the same",
    "slots": []
  },
  "harness.unattended-build.closes-line": {
    "text": "  {id}: `this` unit closes {asks}\n{id}\n{asks}",
    "slots": [
      "id",
      "asks"
    ]
  },
  "harness.unattended-build.commit": {
    "text": "{ground}\n`COMMIT` the specs this build's SPEC writers just authored, in ONE commit: {authored}. Every writer has returned, so you are the only writer. Do not edit any spec. In {repo}, in this order:\n1. Find each id's spec: the file under `{spec-folder}` whose H1 line opens `# <id> —`, which is the key `gen_build_index.py` reads the id from; its basename ends `-spec-<id>.md`, and the status header carries no id. Return them as `specs`, one `{id, path}` per id, repo-relative and forward-slashed. Then run `{driver} --check-specs {slug} {ids}` in {repo}; when it exits non-zero, run nothing further and return `committed: false` with its stdout in `why`.\n2. Run the block below in {repo} exactly as written, except that every `<spec paths>` becomes those paths, space-separated, and `<attribution trailer>` becomes the attribution trailer the charter mandates. It is the only copy of this stage's git sequence: add no step to it. Run it as ONE Bash invocation: its record of the tree is a shell variable, and your Bash tool keeps no shell state between calls, so a block split across calls loses the record and refuses.\n`Its` lines, in order: record the tree before anything is staged, every untracked file listed singly, and every path that record lists other than those specs is FOREIGN, and is never staged by this stage; refuse, with nothing staged or rendered, when that record is missing;\n`refuse`, with nothing staged or rendered, when an input of the build-index generator carries a change the index does not hold, the inputs being the memory root the specs sit under, the memory-tree conf and the generator's own directory, because the generator reads tracked bytes off the disk and would render views the commit does not hold; stage the specs, because the generator renders over tracked specs only; render the generated views without writing bytecode caches; stage the specs AGAIN, because the render rewrote their records region after they were staged;\nrefuse when the record is missing there, naming the cleanup the staged specs and rendered views leave owed; stage each path the render changed whose PATH the record does not list, listed the same way and compared by path alone, which are the generator's outputs; commit ONCE on the checked-out branch, naming only the specs and the paths that loop staged, so an entry already staged before the block stays staged and out of the commit, the message closing on one trailer block of `Pass: none` and the attribution trailer; and list the specs' own status, which must be empty.\nNever `git add -A` or `git add -u`, never --no-verify, never amend, never push or merge.\n```sh\nset -e\nrec=$(git status --porcelain --untracked-files=all)\nif [ -z \"${rec+x}\" ]; then echo \"refused, nothing staged or rendered: the record of step 1, rec, is unset, so this block was split across Bash calls; run it as ONE invocation\" >&2; exit 1; fi\nroot=$(set -- <spec paths>; printf '%s' \"${1%%/builds/*}\")\nchanged=$(git diff --name-only -- \"$root\" .memory-tree.conf tools/memory-tree)\ndirty=''\nfor f in $changed; do case \" <spec paths> \" in *\" $f \"*) ;; *) dirty=\"$dirty $f\" ;; esac; done\nif [ -n \"$(git ls-files --others -- .memory-tree.conf)\" ]; then dirty=\"$dirty .memory-tree.conf\"; fi\nif [ -n \"$dirty\" ]; then echo \"refused, nothing staged or rendered: an input of the build-index generator carries a change the index does not hold:$dirty\" >&2; exit 1; fi\ngit add -- <spec paths>\npython -B tools/memory-tree/gen_build_index.py --write\ngit add -- <spec paths>\nif [ -z \"${rec+x}\" ]; then echo \"refused before the commit: the record of step 1, rec, is unset, so this block was split across Bash calls; the specs are staged and the views rendered, so restore every unstaged path under the memory root other than <spec paths>, then run git reset -q -- <spec paths>, then run the block again as ONE invocation\" >&2; exit 1; fi\ndelta=()\nwhile IFS= read -r line; do\n  if printf '%s\\n' \"$rec\" | cut -c4- | grep -xF -- \"${line#???}\" >/dev/null; then :; else git add -- \"${line#???}\"; delta+=(\"${line#???}\"); fi\ndone < <(git status --porcelain --untracked-files=all)\ngit commit --only -q -m 'spec({slug}): {ids}' -m 'Committed by the spec commit stage of the build harness.' --trailer 'Pass: none' --trailer '<attribution trailer>' -- <spec paths> \"${delta[@]}\"\ngit status --porcelain -- <spec paths>\n```\n3. A step that exits non-zero stops the block: return `committed: false` with that step's output in `why`. That is how a refusal from the input check, a hook, the generator or git reaches this program. Do not edit a spec to clear it, and do not retry around it.\n4. When the block's last line prints anything, a spec is left dirty after the commit: return `committed: false` and quote those porcelain lines in `why`.\n5. Return `sha` as the full 40-hex `git rev-parse HEAD`.\n6. Run `{checklist}` over the commit just made and return its stdout VERBATIM as `checklist`, whatever its exit status; an empty selection returns an empty string.\n{authored}\n{repo}\n{spec-folder}\n{driver}\n{slug}\n{ids}\n{checklist}",
    "slots": [
      "ground",
      "authored",
      "repo",
      "spec-folder",
      "driver",
      "slug",
      "ids",
      "checklist"
    ]
  },
  "harness.unattended-build.dispose-ask-nature-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares.\nAn UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; FILE each one you do not refute as an ask in `{build-folder}BACKLOG.md`, one `- <ID> · filed <date> · <text>` line naming `{report-stem}` and the finding's evidence, and never promote or fold it (`review.unverified ask`). Return their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity.\nA finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix. FOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id.\nPROMOTE every NEW MECHANISM finding: add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{build-folder}\n{report-stem}\n{batch}\n{left-shift}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "build-folder",
      "report-stem",
      "batch",
      "left-shift",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-ask-nature-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares.\nAn UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; FILE each one you do not refute as an ask in `{build-folder}BACKLOG.md`, one `- <ID> · filed <date> · <text>` line naming `{report-stem}` and the finding's evidence, and never promote or fold it (`review.unverified ask`). Return their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity.\nA finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix. FOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id.\nPROMOTE every NEW MECHANISM finding: run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{build-folder}\n{slug}\n{report-stem}\n{driver}\n{batch}\n{left-shift}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "build-folder",
      "slug",
      "report-stem",
      "driver",
      "batch",
      "left-shift",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-ask-sev-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares.\nAn UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; FILE each one you do not refute as an ask in `{build-folder}BACKLOG.md`, one `- <ID> · filed <date> · <text>` line naming `{report-stem}` and the finding's evidence, and never promote or fold it (`review.unverified ask`). Return their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`.\nBUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{build-folder}\n{report-stem}\n{promote}\n{batch}\n{left-shift}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "build-folder",
      "report-stem",
      "promote",
      "batch",
      "left-shift",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispose-ask-sev-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares.\nAn UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; FILE each one you do not refute as an ask in `{build-folder}BACKLOG.md`, one `- <ID> · filed <date> · <text>` line naming `{report-stem}` and the finding's evidence, and never promote or fold it (`review.unverified ask`). Return their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`.\nBUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{build-folder}\n{slug}\n{report-stem}\n{promote}\n{driver}\n{batch}\n{left-shift}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "build-folder",
      "slug",
      "report-stem",
      "promote",
      "driver",
      "batch",
      "left-shift",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispose-block-nature-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and take it at the severity you adjudicate. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity.\nA finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix. FOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id.\nPROMOTE every NEW MECHANISM finding: add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{report-stem}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "report-stem",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-block-nature-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and take it at the severity you adjudicate. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity.\nA finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix. FOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id.\nPROMOTE every NEW MECHANISM finding: run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{report-stem}\n{driver}\n{slug}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "report-stem",
      "driver",
      "slug",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-block-sev-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and take it at the severity you adjudicate.\nBUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{promote}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "promote",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispose-block-sev-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and take it at the severity you adjudicate.\nBUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{promote}\n{driver}\n{slug}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "promote",
      "driver",
      "slug",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispose-record-nature-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; LIST each one you do not refute in `summary` and file nothing, and never promote or fold it (`review.unverified record`).\nReturn their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity. A finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix.\nFOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id. PROMOTE every NEW MECHANISM finding: add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{report-stem}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "report-stem",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-record-nature-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach NEW MECHANISM {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; LIST each one you do not refute in `summary` and file nothing, and never promote or fold it (`review.unverified record`).\nReturn their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes a spec audit BY NATURE, independent of severity. A finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path that no unit's Scope names; every other finding is LOCAL: a wording or citation, a missing witness, an edge mirror, a criterion's reach, any small fix.\nFOLD every LOCAL finding, a BLOCKER included, into the spec or specs it touches: bump each spec's rev and add a section 9 line naming `{report-stem}` and the finding id.\nPROMOTE every NEW MECHANISM finding: run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. WHERE A PROMOTED UNIT CORRECTS TEXT IN A SIBLING SPEC, REWRITE THE SIBLING'S TEXT ITSELF: bump that spec's rev and add a section 9 line naming the repair unit and `{report-stem}`.\nDo not state in the repair spec that the sibling's text stands overridden. Only an UNBUILT sibling: a spec at CLOSED or WONTDO stays frozen, a finding whose fix would change one is never folded there, and it is PROMOTED to a new unit built on top, its `dispositions` entry reading `new-mechanism`. Return every spec so edited in `siblingEdits` as {unit, rev}, and `siblingEdits: []` when you edited none. Every section 9 line this stage writes names `{report-stem}`.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.\nReturn in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry.\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{report-stem}\n{driver}\n{slug}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "report-stem",
      "driver",
      "slug",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why"
    ]
  },
  "harness.unattended-build.dispose-record-sev-readme": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; LIST each one you do not refute in `summary` and file nothing, and never promote or fold it (`review.unverified record`).\nReturn their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} add its row to the build README's authored Units table, because the recording verbs are unavailable with no run-state file, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} README roster row a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{promote}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "promote",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispose-record-sev-rescope": {
    "text": "{ground}\nBEFORE ANY UNIT IS DISPATCHED, DISPOSE of every CONFIRMED and every UNVERIFIED finding in `{report}` — the audit exited {verdict} with {confirmed} confirmed, {blockers} at BLOCKER and {highs} at HIGH, and {unverified} unverified. Open the report and take each confirmed finding at the severity the report gives it. Every count above is of RAW findings by report id and never of the items a report may merge them into, so a finding merged into an item takes that item's severity and still counts once, by its own id.\nEach {own} id is its own unit even where the report merged several ids into one item, because the unit floor, the driver's owed count and check 2 all count raw ids: ids sharing an item each take a unit, and each unit's spec names its id and the item it shares. An UNVERIFIED finding came back with no usable skeptic verdict and is OUTSTANDING, not cleared — read the code yourself and refute it where you find no defect; LIST each one you do not refute in `summary` and file nothing, and never promote or fold it (`review.unverified record`).\nReturn their count as `routed`, each id counted once across `promoted`, `folded`, `refuted`, `routed` and `standing`. BUILD-METHOD M4 disposes BY SEVERITY and admits no third route. {promote} run `{driver} --rescope {slug} --act add --item <id> --reason <text>`, the reason being the report id and severity of the finding it closes, then author its spec at its tier with a mechanism that CLOSES the finding — the change to the design and the artifact that proves it — so the next invocation of this harness audits it as a spec, under `auditIds`, before it is built like any other.\nGIVE THAT SPEC AN `order` VERB THAT PLACES IT IMMEDIATELY AFTER THE UNIT IT REPAIRS: one above that unit's own order, so the defect is closed at the next step rather than after the whole roster. Units sharing an order are candidates for one parallel group and do not block each other, so a tie with whatever already sits at that number is the intended shape and NOTHING DOWNSTREAM IS RENUMBERED. A promotion that repairs no unit in particular takes an order ABOVE EVERY unit in this build — the honest append-past-the-end default, and the only case in which a promotion may land there.\nNever guess a position for one. {batch} `--rescope --act add` a promoted blocker takes, its reason naming every report id it closes. A finding is not an ask, so it is named in scope and never through the `closes` verb, which joins a spec to a `BACKLOG.md` ask. In `placements`, `repairs` names the one unit every minor in the batch lands on, or `none` when they land on several. Nothing is folded: return `folded` as 0.\nRUN `python tools/workflows/review_dispose.py classes --builds memory/builds --record {report} --left-shift {left-shift}`, which counts the report's `class:` dispositions against every prior review record (`review.left-shift {left-shift}`), and FILE each `review-dispose: gate` line it prints as an ask in `{build-folder}BACKLOG.md` naming the slug, the records and `item.review.dispose`{owner-item}; it exits 2 only where it cannot read this report, which you name in `summary`.\nEVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS, in the same pass: a **consumes-from** `X` in one spec is a **hands-off** back in X's own §3, amended there as a rev-N bump with its section 9 line. {edge-why}You may REFUTE an UNVERIFIED finding — never a CONFIRMED one — where your own reading finds no defect, with a one-line reason per refuted finding in `summary`, and count it in `refuted`. Never parked, never waived, never retired, never re-reviewed.\nReturn `promoted`, `folded` and `refuted` as counts of FINDINGS by report id, each id counted exactly once across the three and `standing`; name every promoted unit id in `promotedIds` and in `summary`; and NAME in `standing` every finding you did NOT dispose. Return in `edges` EVERY §3 edge bullet you wrote or amended, one entry per BULLET as `{from, verb, to}`, `verb` spelled exactly `consumes-from` or `hands-off` and both ends a unit id — the mirror is its own entry, so a correctly paired edge appears there twice.\nReturn in `placements` one `{unit, repairs, order}` per promoted unit: `repairs` names the unit that promotion repairs, or the bare string `none`, and `order` is the integer you wrote into its status header. Both fields are REQUIRED, and `edges: []` is a declared absence rather than a missing key.{dispositions}\n{report}\n{verdict}\n{confirmed}\n{blockers}\n{highs}\n{unverified}\n{own}\n{promote}\n{driver}\n{slug}\n{batch}\n{left-shift}\n{build-folder}\n{owner-item}\n{edge-why}\n{dispositions}",
    "slots": [
      "ground",
      "report",
      "verdict",
      "confirmed",
      "blockers",
      "highs",
      "unverified",
      "own",
      "promote",
      "driver",
      "slug",
      "batch",
      "left-shift",
      "build-folder",
      "owner-item",
      "edge-why",
      "dispositions"
    ]
  },
  "harness.unattended-build.dispositions-promote": {
    "text": " Return in `dispositions` one entry per finding per spec as {id, severity, nature, specs, unit, rev}: `id` the integer raw id, `nature` exactly `local` or `new-mechanism`, `specs` the unit ids on the finding's `**Specs:**` line, or where none is printed the non-empty unit ids the fix would change, `unit` the spec folded into or the unit promoted to, and `rev` that spec's rev now. A refuted finding has no entry. Every entry's `nature` is `new-mechanism`, because nothing folds under this rule.",
    "slots": []
  },
  "harness.unattended-build.edge-why": {
    "text": "A bullet written at one end only reds the hygiene gate's §3 edge join and leaves the other author having never read the handoff, which is the whole reason that join exists. ",
    "slots": []
  },
  "harness.unattended-build.ground": {
    "text": "You are one stage of a harnessed {mode} build in the repository at {repo}. Read `memory/guides/BUILD-METHOD.md` WHOLE before acting; it is the procedure you are bound by. No stage of this program runs the merge bar or a self-test suite, and neither does any agent it spawns: a role agent runs no gate beyond what its role allows, and a hook refuses the rest. A unit verifies with a fixture or a probe of its own code. The bar runs once at the main loop after the last unit is terminal; a new arm is observed RED by a direct check, and a slow suite runs only on the owner's typed opt-in.\nThe build is `{slug}` and its record is `{build-folder}`. Every temporary file, backup, probe or log this run makes goes under {scratch}, spelled absolute; never $TMPDIR, $TMP, $TEMP, /tmp, a bare mktemp, or any OTHER path outside the repository.\nThe ONE exception is a git clone or a fixture repository, which needs a SHORT path on Windows because that scratchpad path is long enough that a clone under it fails with Filename too long: it goes under %TEMP%/<short-name>, never inside the worktree and never at a drive root. {mode-line} No gate, suite or bar runs inside a unit pass: the merge bar runs ONCE, at the close, so a spec's `[section.gates]` section lists what the close runs and declares each new arm on a `New arm:` line, and a pass verifies with a fixture or a probe of the code it changed.\n{mode}\n{repo}\n{slug}\n{build-folder}\n{scratch}\n{mode-line}",
    "slots": [
      "mode",
      "repo",
      "slug",
      "build-folder",
      "scratch",
      "mode-line"
    ]
  },
  "harness.unattended-build.ground-attended": {
    "text": "`ATTENDED`",
    "slots": []
  },
  "harness.unattended-build.ground-owner": {
    "text": "`There` is an OWNER in the loop: this run holds no mandate, and the driver's recording verbs are unavailable because there is no run-state file to record against.",
    "slots": []
  },
  "harness.unattended-build.ground-silent": {
    "text": "`Speak` only in your return value: nobody reads a transcript under a mandate.",
    "slots": []
  },
  "harness.unattended-build.ground-unattended": {
    "text": "`unattended`",
    "slots": []
  },
  "harness.unattended-build.own-all": {
    "text": "`BLOCKER`, HIGH, MEDIUM or LOW",
    "slots": []
  },
  "harness.unattended-build.own-blocker": {
    "text": "`BLOCKER`",
    "slots": []
  },
  "harness.unattended-build.own-high": {
    "text": "`BLOCKER` or HIGH",
    "slots": []
  },
  "harness.unattended-build.owner-item": {
    "text": ", `each` an owner item",
    "slots": []
  },
  "harness.unattended-build.promote-blocker": {
    "text": "`PROMOTE` every BLOCKER:",
    "slots": []
  },
  "harness.unattended-build.promote-high": {
    "text": "`PROMOTE` every BLOCKER and every HIGH:",
    "slots": []
  },
  "harness.unattended-build.record": {
    "text": "{ground}\n`Record` AUDIT round {round} with the driver and return its convergence token.\n\nRun exactly:\n  {command}\n\n{token}\n{round}\n{command}",
    "slots": [
      "ground",
      "token",
      "round",
      "command"
    ]
  },
  "harness.unattended-build.record-token": {
    "text": "Return the CONVERGENCE token it prints — one of CONVERGING, CONVERGED, NON-CONVERGENT, CEILING, BOUNDED — verbatim, and the command's exit code. Do not infer the token from the blocker count: it is a property of the SEQUENCE of rounds, which only the driver can see. If the command REFUSES saying the subject already carries a terminal review round, return terminalSubject: true with its stderr and no token — do not retry under another subject. If the command fails for any other reason, return its stderr rather than a token.",
    "slots": []
  },
  "harness.unattended-build.record-token-held": {
    "text": "Return the CONVERGENCE token it prints — one of CONVERGING, CONVERGED, NON-CONVERGENT, CEILING, BOUNDED — verbatim, and the command's exit code. Do not infer the token from the blocker count: it is a property of the SEQUENCE of rounds, which only the driver can see. If the command REFUSES naming --disposition, --highs or --minors, this round is a terminal exit and the disposal records it afterwards: do NOT retry. Return terminalExit: true and exitState, the state word of the refusal's `exits <state>` clause, with no token.\nIf the command REFUSES saying the subject already carries a terminal review round, return terminalSubject: true with its stderr and no token — do not retry under another subject. If the command fails for any other reason, return its stderr rather than a token.",
    "slots": []
  },
  "harness.unattended-build.record-token-retry": {
    "text": "`Return` the CONVERGENCE token it prints — one of CONVERGING, CONVERGED, NON-CONVERGENT, CEILING, BOUNDED — verbatim, and the command's exit code. Do not infer the token from the blocker count: it is a property of the SEQUENCE of rounds, which only the driver can see. If the command REFUSES naming --disposition, --highs or --minors, this round is a terminal exit: run the SAME command once more with{counts} --disposition promote appended, and return THAT run's token and exit code.\nIf the command REFUSES saying the subject already carries a terminal review round, return terminalSubject: true with its stderr and no token — do not retry under another subject. If the command fails for any other reason, return its stderr rather than a token.\n{counts}",
    "slots": [
      "counts"
    ]
  },
  "harness.unattended-build.role-stamp": {
    "text": "`This` stage runs as the {role} agent type: your role is your system prompt, and this message is your task.\n{role}",
    "slots": [
      "role"
    ]
  },
  "harness.unattended-build.roster-oab": {
    "text": "  `order` {order} | {id} | spec (to be authored under {build-folder}spec/) | brief {brief}\n{order}\n{id}\n{build-folder}\n{brief}",
    "slots": [
      "order",
      "id",
      "build-folder",
      "brief"
    ]
  },
  "harness.unattended-build.roster-oaw": {
    "text": "  `order` {order} | {id} | spec (to be authored under {build-folder}spec/) | brief (to be written under {brief-root})\n{order}\n{id}\n{build-folder}\n{brief-root}",
    "slots": [
      "order",
      "id",
      "build-folder",
      "brief-root"
    ]
  },
  "harness.unattended-build.roster-opb": {
    "text": "  `order` {order} | {id} | spec {spec} | brief {brief}\n{order}\n{id}\n{spec}\n{brief}",
    "slots": [
      "order",
      "id",
      "spec",
      "brief"
    ]
  },
  "harness.unattended-build.roster-opw": {
    "text": "  `order` {order} | {id} | spec {spec} | brief (to be written under {brief-root})\n{order}\n{id}\n{spec}\n{brief-root}",
    "slots": [
      "order",
      "id",
      "spec",
      "brief-root"
    ]
  },
  "harness.unattended-build.roster-uab": {
    "text": "  `unordered` | {id} | spec (to be authored under {build-folder}spec/) | brief {brief}\n{id}\n{build-folder}\n{brief}",
    "slots": [
      "id",
      "build-folder",
      "brief"
    ]
  },
  "harness.unattended-build.roster-uaw": {
    "text": "  `unordered` | {id} | spec (to be authored under {build-folder}spec/) | brief (to be written under {brief-root})\n{id}\n{build-folder}\n{brief-root}",
    "slots": [
      "id",
      "build-folder",
      "brief-root"
    ]
  },
  "harness.unattended-build.roster-upb": {
    "text": "  `unordered` | {id} | spec {spec} | brief {brief}\n{id}\n{spec}\n{brief}",
    "slots": [
      "id",
      "spec",
      "brief"
    ]
  },
  "harness.unattended-build.roster-upw": {
    "text": "  `unordered` | {id} | spec {spec} | brief (to be written under {brief-root})\n{id}\n{spec}\n{brief-root}",
    "slots": [
      "id",
      "spec",
      "brief-root"
    ]
  },
  "harness.unattended-build.spec-briefs": {
    "text": "`Read` the brief for each unit that names one, and no other brief:\n{briefs}",
    "slots": [
      "briefs"
    ]
  },
  "harness.unattended-build.spec-closes": {
    "text": "The asks each unit below answers. Write that unit's list into ITS spec header as the `closes` verb, and into no other unit's:\n{closes}",
    "slots": [
      "closes"
    ]
  },
  "harness.unattended-build.spec-criteria": {
    "text": "Every acceptance criterion names an observation a pass can make without a gate, with its command — a probe of the unit's own code, a fixture, a grep over a rendered file — never the merge bar, a GATE_*= prefix, a *.test.sh suite or a `--selftest` run: a role agent runs no gate, so a criterion naming one stalls for hours. A new suite arm goes on a `New arm:` line in `[section.gates]`, its RED observed by a direct check; a slow suite runs only on the owner's typed opt-in. DO NOT WRITE PRODUCT CODE in this stage.\nIt authors designs and nothing else — a unit built here would be the exact defect this harness exists to remove. ",
    "slots": []
  },
  "harness.unattended-build.spec-each": {
    "text": "For each: if a conforming spec already carries that id, leave it alone and count it in alreadyPresent. Otherwise author it{template}, and give its status header the `order` verb this roster names. {criteria}AUTHOR ONLY — DO NOT COMMIT, and do not run the build-index generator. You are one of several writers running at once: one committer commits once after all of you return and regenerates the index once: this program's commit stage, or the caller when it pinned `subjects` or passed `commitSpecs: false`.\nA writer that commits contends with its siblings on one git index, which is the experiment this repository has NOT run. Before you return, run `{driver} --check-specs {slug} {ids}` in {repo}. It prints each refusal `--dispatch` would make from your specs, in its own words; fix every one naming a unit of yours, and name any other in your summary. NAME every unit you could not spec, in `refused`, with the reason in your summary. Name every unit in `authored`, `alreadyPresent` and `refused` by its unit id, exactly as this roster spells it, never by a path.\n{template}\n{criteria}\n{driver}\n{slug}\n{ids}\n{repo}",
    "slots": [
      "template",
      "criteria",
      "driver",
      "slug",
      "ids",
      "repo"
    ]
  },
  "harness.unattended-build.spec-template": {
    "text": " against `memory/TEMPLATE-SPEC.md` at the tier the kickoff engine assigns, satisfy its `[section.reuse-audit]` obligation with a real probe rather than a claim",
    "slots": []
  },
  "harness.unattended-build.spec-write": {
    "text": "{ground}\n`SPEC` every unit below, IN THIS ORDER. This is YOUR GROUP and it is all you are responsible for; other writers hold the rest of this build concurrently.\n{roster}\n{rest}",
    "slots": [
      "ground",
      "roster",
      "rest"
    ]
  },
  "harness.unattended-build.subjects": {
    "text": "{ground}\n`Resolve` the blob of every spec in this build so an audit can be pinned at immutable bytes.\n{roster}\n{rest}",
    "slots": [
      "ground",
      "roster",
      "rest"
    ]
  },
  "harness.unattended-build.subjects-rest": {
    "text": "For each unit above that HAS a spec path, run `git rev-parse HEAD:<specPath>` and `git hash-object <specPath>` in {repo} and return both as the full 40-character object names — `blob` and `tree` respectively, one entry per spec. Also read the first `**Status:**` line of `git show HEAD:<specPath>` and return the integer N of its `rev-N` field as `rev`. Return ONLY units whose spec exists and whose blob resolves; an unspecced unit is omitted rather than given an invented hash. Paths are repo-relative and forward-slashed.\nA spec path that EXISTS in the working tree and does NOT resolve at HEAD goes in `notAtHead` as `{path}`, and never in `subjects`: it is a spec nothing has committed, so no blob can pin it.\n\nThen the bug-class checklist: read each resolved spec's `### Files touched (estimate)` section, the sub-head spelled with or without ` (estimate)`, collect its backticked paths, union them, and run `{checklist} <paths>` in {repo} with a 120-second timeout. Return its stdout verbatim as `checklist` and the paths as `checklistPaths`. Return NO `checklist` and a `checklistError` naming why instead when no path was declared, the command exits non-zero (name the code), it times out, or its stdout carries no line starting `- ` (write `no bug class selected`).\n{repo}\n{checklist}",
    "slots": [
      "repo",
      "checklist"
    ]
  }
}
// >>> fillSlots
function renderSlots(text, declared, slots) {
  const miss = declared.find((n) => slots == null || slots[n] === undefined || slots[n] === null)
  if (miss !== undefined) throw new Error(`slot ${miss} has no value`)
  return text.replace(/\{\{[^{}]*\}\}|\{([a-z-]+)\}/g, (span, name) => (name && declared.includes(name) ? String(slots[name]) : span))
}
// <<< fillSlots
function renderHarnessPrompt(key, slots) {
  const m = PROMPTS[key]
  if (!m) throw new Error(`harness prompt ${key}: no such key in PROMPTS`)
  try {
    return renderSlots(m.text, m.slots, slots)
  } catch (e) {
    throw new Error(`harness prompt ${key}: ${e.message}`)
  }
}
/* /gov:harness-prompts */

// --- inputs (via Workflow `args`) --------------------------------------------------------------
// { repo: "/abs/path/to/worktree",                 // REQUIRED
//   slug: "<build slug>",                           // REQUIRED
//   scratch: "<absolute session scratchpad>",       // REQUIRED — the path the caller's OWN system prompt names
//   base: "<immutable sha>",                        // REQUIRED beside `specAudit`, 7-40 lowercase hex: the run's
//                                                   //   pinned base, the review anchor; the spec audit's
//                                                   //   checklist reads invariants at it
//   units: [{ id, order, specPath, briefPath,      // ORDERED by the caller, from --plan
//            specBriefPath,                        //   optional: the per-unit SPEC brief
//            closes,                               //   optional: [<ask id>], the asks this unit answers
//            planState,                            //   REQUIRED in attended mode, from --plan, and under
//                                                  //   `disposal: by-nature` on every unit a disposal return
//                                                  //   names: an absent state would read as unbuilt, so the
//                                                  //   frozen join refuses it rather than defaulting
//            rev }],                               //   optional: the header rev `--plan --paths` prints in
//                                                  //   its fifth field, which a fold into a unit no audit
//                                                  //   read compares against. Absent reads as 1
//   mode: "unattended" | "attended",              // DEFAULTS to "unattended"
//   runStateExists: <bool>,                         // caller-supplied; this script cannot detect it
//   specAudit: "<YYYY-MM-DD>",                      // the README front-matter `spec-audit:` override the
//                                                   //   driver's preflight pinned; ABSENT = the audit is
//                                                   //   OFF by declaration and the roster follows SPEC
//   coverageSemantic: "every-exit" | "with-spec-audit" | "off", // optional: `design.coverage.semantic` as the
//                                                   //   driver's preflight prints it. Beside `specAudit`, any
//                                                   //   value but `off` runs the audit with the coverage stage;
//                                                   //   `every-exit` with no `specAudit` runs one coverage-only
//                                                   //   review before the hand-out. ABSENT reads `off`, logged
//   disposal: "by-nature" | "promote-all",          // optional: the `spec-disposal:` line of `--plan --paths`,
//                                                   //   which this runtime cannot read. ABSENT = a run
//                                                   //   preflighted before SPEC_FOLD_CUTOFF: today's prompt,
//                                                   //   today's row and no `dispositions`. Not audit-shaped:
//                                                   //   with the audit off the stage never reads it
//   specTarget: "blockers" | "highs" | "all",       // optional: the `spec-target=` word `review_bounds.py show`
//                                                   //   prints, which this runtime cannot read. ABSENT reads
//                                                   //   `blockers`, today's prompts but for the round flags
//   briefDir: "memory/builds/<slug>/prompts",
//   reviewDir: "memory/builds/<slug>/reviews",
//   round: <integer>,                               // which audit round this invocation is
//   subjects: [{ path, blob, id, rev }],            // optional, beside `specAudit`: the caller's pinned
//                                                   //   set, which skips the resolver; `id` is the unit
//                                                   //   whose spec is at `path`, `rev` the integer N of the
//                                                   //   rev-N its status header carries at `blob`
//   auditIds: [<unit id>],                          // AFTER A DISPOSAL: the `promotedIds` the previous
//                                                   //   hand-out returned, or under a declared `disposal`
//                                                   //   the ids `--chain-verdict` names, which may hold a
//                                                   //   unit a round folded as well as one it promoted;
//                                                   //   the audit is scoped to them
//   subjectRound: <integer>                         // ON A FOLD RE-INVOKE: the round the current subject
//                                                   //   set was first audited at, copied from the CONVERGING
//                                                   //   return; keeps the driver's sequence on ONE subject
//   prevSubjects: [{ path, blob }],                 // ON A FOLD RE-INVOKE (callee round > 1): the pinned set
//                                                   //   the CONVERGING return handed back; each matching
//                                                   //   subject carries its blob to the callee as `prevBlob`
//   priorFindings: [{ ... }],                       // ON A FOLD RE-INVOKE: the CONVERGING return's
//                                                   //   `priorFindings`, the previous round's confirmed set
//   checklist: "<the checker's stdout>",            // optional: the spec audit's checklist, winning over
//                                                   //   the resolver's `--for-paths` run; used only when
//                                                   //   it carries a `- ` item, and announced otherwise
//   commitSpecs: <bool>,                            // optional (TOOL-aLighterUnit-3): `false` leaves the
//                                                   //   authored specs to the caller, whose records commit
//                                                   //   carries them. Refused beside `specAudit`, which
//                                                   //   reads them at HEAD. ABSENT = this program commits
//   inFlight: [<unit id>],                          // optional (TOOL-aLighterUnit-2): the units being built,
//                                                   //   which hold no later unit back. ABSENT = none
//   deferred: [<unit id>],                          // optional (TOOL-aLighterUnit-4): the units whose status
//                                                   //   `--plan` prints DEFERRED, left out of the parents a
//                                                   //   unit takes from `order`. ABSENT = none
//   roles: { <stage key>: "<agent type>" }          // optional (TOOL-aOrientedCast-4): the catalogue's
//                                                   //   harness arguments. Keys: specWriter, committer,
//                                                   //   disposal (spawned here as that type), builder
//                                                   //   (forwarded in dispatch.args), specFinder, skeptic,
//                                                   //   synthesis (forwarded to the audit's review call).
//                                                   //   A named stage leaves out the craft its role carries;
//                                                   //   an absent key keeps today's prompt byte for byte
//                                                   //   and is logged as untyped. `{}` equals absent.
//   efforts: { <stage key>: "<level>" }             // optional (TOOL-aOrientedCast-10): each stage's
//                                                   //   reasoning effort, the keys of `roles`, values of
//                                                   //   lower-case letters, as `handoff.py stage-efforts
//                                                   //   <workflow>` prints them. specWriter, committer and
//                                                   //   disposal spawn at it; builder is forwarded in
//                                                   //   dispatch.args; the three review keys go to the
//                                                   //   audit's review call. An absent key runs at the
//                                                   //   agent type's own level, else the session's.
//   retries: <integer 0..4>,                        // optional (TOOL-dBoundRoles-5 S6): how often the
//                                                   //   subject resolver, returning nothing, is spawned
//                                                   //   again, as `policy.py get roles.retries` prints it;
//                                                   //   forwarded to the audit's review call and never
//                                                   //   to a unit. ABSENT reads 0 and logs that it did
//   optIn: { "<opt-in lens>": "<default lens>" },   // optional (TOOL-dFairHearing-3): forwarded unchanged
//                                                   //   to the audit's review call, never checked here:
//                                                   //   the review harness's boundary is the one check.
//                                                   //   `review_pin.py` prints it. Absent, no key is sent
//   preset: "unit-spec" | "design-audit",           // optional: forwarded the same way, unchecked; the
//                                                   //   review harness picks its lens literal by it
//   lensNotes: { "<literal name>": { "<lens key>": "<note>" } } // optional (TOOL-dFairHearing-9): the
//                                                   //   per-preset or flat lens notes, forwarded the same
//                                                   //   way, unchecked; the review harness reads its run
//                                                   //   literal's entry. Absent, no key is sent
//   twin: "<review.twin value>",                    // optional (TOOL-dFairHearing-43): forwarded the same
//   unclassed: "<review.unclassed value>",          //   way, unchecked, each of the four: the review
//   fixJudge: "<the review harness's fixJudge>",    //   harness's boundary refuses what it does not take.
//   walk: { "runs": 2, "run": 1, "seed": "<seed>" } //   `review_pin.py` prints all but fixJudge. Absent, no key is sent
//   trigger: "owed" | "opt-in" | "recommendation" | "placement", // optional (TOOL-dDeclaredLoop-20): the cause
//                                                   //   `--trigger` printed, forwarded to the audit's review call
//                                                   //   as `unclassed` is, unchecked here. Absent, no key is sent
//   reviewPolicy: { findings, unverified, leftShift, blocks } // optional (TOOL-dDeclaredLoop-20): the object
//                                                   //   `--trigger` prints, each key refused by name outside
//                                                   //   its set. ABSENT reads the four defaults, `blocks` `yes`,
//                                                   //   and logs that it did
// }
// TOOL-aEvidencedLens-5 - the two fold args are REFUSED at a callee round of 1 (a fresh generation has
// no previous round) and refused by name when malformed, before any agent spawns.
//
// THE REVIEW SUBJECT IS KEYED PER SPEC-SET GENERATION (closing review round 1, cluster B). It was the
// literal `<slug>-spec-set`, so a unit the DISPOSAL stage promoted had no audit route: the subject
// was terminal after its one round, `verb_review` refused a second, and the promoted spec was built
// unaudited. The key is `<slug>-spec-set-r<N>` where N is the round the generation was FIRST audited
// at — `subjectRound` when the caller carries it, this invocation's round otherwise. Keying on the
// invocation round ALONE would reset the driver's sequence on every fold under a spec bound above 1,
// so BOUNDED and NON-CONVERGENT could never fire and the loop had no end; the CONVERGING return
// carries `subjectRound` back so the caller copies it rather than derives it.
//
// `units` ARRIVES PRE-ORDERED and that is load-bearing. The caller runs `--plan`, which takes its set
// and order from the generated units region, so the harness and the driver cannot disagree about what
// "next" means. This runtime has no filesystem and could not derive it even if it wanted to.
//
// ARGS MUST BE A STRUCTURED OBJECT, and the Workflow tool delivers it as a STRING even when the
// caller hands it JSON, so this parses first and validates second. Ported deliberately from
// `tier2-review.js`, which added the guard after that harness twice reviewed a DIFFERENT repository
// than the one it was briefed on; `TOOL-dTieredTribunal-4` records that the two drift-audit siblings
// still lack it. The first cut of that guard tested `typeof a !== 'object'` and refused every
// legitimate caller, which is why the PASSING case is armed here too.
let cfg = args
if (typeof cfg === 'string') {
  try {
    cfg = JSON.parse(cfg)
  } catch (e) {
    throw new Error(
      'unattended-build: args must be JSON carrying an explicit `repo` and `slug`; could not parse ' +
        'the string given (' + e.message + '). Refusing to default the build root to the process ' +
        'cwd — that is how a sibling harness reviewed the wrong repository twice.',
    )
  }
}
if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || !cfg.repo) {
  throw new Error(
    'unattended-build: args must carry an explicit `repo`. Got ' +
      (Array.isArray(cfg) ? 'array' : typeof cfg) +
      '. Refusing to default the build root to the process cwd.',
  )
}
if (!cfg.slug) {
  throw new Error(
    'unattended-build: args must carry an explicit `slug`. Every driver verb below is slug-addressed, ' +
      'and a harness that guessed one would record a run against a build nobody asked about.',
  )
}
// TOOL-aProbedUnit-4 — the session scratchpad is in the CALLER's system prompt and nowhere a
// workflow script can read, so it arrives as an argument and is refused by SHAPE: absolute means
// `/` or a drive letter and a separator, which is the only test a runtime with no filesystem can
// make. Folded to forward slashes ONCE, here, because the value crosses into a bash-quoted prompt
// and a hand-out JSON object and a backslash survives neither reliably; every carrier below reads
// the folded const.
if (typeof cfg.scratch !== 'string' || !/^(\/|[A-Za-z]:[\\/])/.test(cfg.scratch)) {
  throw new Error(
    'unattended-build: args must carry an explicit `scratch`, an ABSOLUTE path to the session ' +
      'scratchpad — the one the caller\'s own system prompt names. Got ' + JSON.stringify(cfg.scratch) +
      '. Refusing to default it: a defaulted scratch root is the floating temp dir this argument exists to end.',
  )
}
// TOOL-aEvidencedLens-5 S4 - the callee's two extra refusals, applied HERE so a scratch `tier2-review.js`
// would refuse dies at this prelude and not after the spec stage and the resolver have spent their work:
// a control character, and a value equal to or under `repo` after the same fold (slashes, case, trailing
// slash, an MSYS `/<letter>/` to `<letter>:/`) that harness applies. TOOL-aEvidencedLens-21 S1 copies its
// other two, so both scripts keep one answer: a relative `repo` and a `..` segment in either value are
// refused, because the comparison is textual. An 8.3 short name or a link aliasing `repo` is not seen.
if (!/^(\/|[A-Za-z]:[\\/])/.test(String(cfg.repo)) || /(^|[\\/])\.\.([\\/]|$)/.test(cfg.scratch + '\n' + String(cfg.repo))) {
  throw new Error(
    'unattended-build: `repo` must be ABSOLUTE and neither `repo` nor `scratch` may carry a .. segment. Got `repo` ' +
      JSON.stringify(cfg.repo) + ' beside `scratch` ' + JSON.stringify(cfg.scratch) + '; the review harness refuses ' +
      'both on a spec audit, because its under-`repo` test is textual, so this refuses before any stage spends work.',
  )
}
const scratchFold = cfg.scratch.replace(/\\/g, '/').toLowerCase().replace(/\/+$/, '').replace(/^\/([a-z])(?=\/|$)/, '$1:')
const repoFold = String(cfg.repo).replace(/\\/g, '/').toLowerCase().replace(/\/+$/, '').replace(/^\/([a-z])(?=\/|$)/, '$1:')
if (/[\x00-\x1f]/.test(cfg.scratch) || scratchFold === repoFold || scratchFold.indexOf(repoFold + '/') === 0) {
  throw new Error(
    'unattended-build: `scratch` must carry no control character and must not be equal to or under `repo`. Got ' +
      JSON.stringify(cfg.scratch) + ' beside `repo` ' + JSON.stringify(cfg.repo) + '; the review harness refuses ' +
      'both, so this refuses before any stage spends work.',
  )
}
const scratch = cfg.scratch.replace(/\\/g, '/')
const a = cfg
const repo = a.repo
const slug = a.slug
const base = a.base || ''
// TOOL-dWellOiledMachine-969 - the build's record folder, composed here once and handed to each section that names
// it as the `build-folder` slot, so no instruction unit spells the record path (writing practice, rationale apart).
const buildFolder = 'memory/builds/' + slug + '/'
const briefDir = a.briefDir || buildFolder + 'prompts'
const reviewDir = a.reviewDir || buildFolder + 'reviews'
const units = Array.isArray(a.units) ? a.units : []
if (!units.length) {
  throw new Error(
    'unattended-build: args carries no `units`. The caller derives them from `--plan <slug> --paths`, ' +
      'which takes its set and ORDER from the generated units region and emits each unit\'s spec ' +
      'path beside it; a harness with an empty set would report a clean run over nothing, which is ' +
      'the vacuous-selector shape this repo refuses.',
  )
}
// PRESENT-BUT-WRONG-TYPED REFUSES BY NAME (closing review round 2, cluster G), like `mode`, `scratch`
// and `units` below. These three used to fold to their defaults: a string `subjectRound` — the `"2"` an
// agent copying a log line produces — became the invocation round, which keys a FRESH subject on every
// fold and resets the driver's sequence, so under a spec bound above 1 BOUNDED and NON-CONVERGENT could
// never fire; a string `auditIds` became the whole set, re-auditing the subject a terminal round closed.
// `specAudit` joins the table (TOOL-aBlindedTrial-3): a truthy non-string — `true`, `1`, the
// `"later"` a README typo produces — must refuse rather than switch the audit ON, and a string that is
// not a date is the same class; the driver refuses the same shape at preflight. `disposal` joins it
// (TOOL-dFoldedAudit-3 S1): the value selects a rule, so one outside the pair refuses, never defaults.
const TYPED = [
  ['round', Number.isInteger(a.round) && a.round > 0, 'a positive integer'],
  ['subjectRound', Number.isInteger(a.subjectRound) && a.subjectRound > 0, 'a positive integer'],
  ['auditIds', Array.isArray(a.auditIds), 'an array of unit ids'],
  ['specAudit', typeof a.specAudit === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(a.specAudit), 'a YYYY-MM-DD date string'],
  ['disposal', a.disposal === 'by-nature' || a.disposal === 'promote-all', 'one of by-nature, promote-all'],
  ['specTarget', ['blockers', 'highs', 'all'].indexOf(a.specTarget) !== -1, 'one of blockers, highs, all'],
  ['commitSpecs', typeof a.commitSpecs === 'boolean', 'true or false'],
  ['coverageSemantic', ['every-exit', 'with-spec-audit', 'off'].indexOf(a.coverageSemantic) !== -1, 'one of every-exit, with-spec-audit, off'],
]
for (const t of TYPED) {
  if (a[t[0]] !== undefined && !t[1]) {
    throw new Error(
      'unattended-build: `' + t[0] + '` must be ' + t[2] + ' when present, got ' + JSON.stringify(a[t[0]]) +
        '. Refusing rather than defaulting: a defaulted value puts the subject key and the audit scope to ' +
        'work on a value nobody supplied.',
    )
  }
}
// TOOL-dDerivedDocket-20 S8 — A UNIT'S `closes` LIST, when present, is an array of ask ids and nothing
// else. It is the ONE carrier of which asks a unit groups (the build method's M2), so a string, an
// empty entry or a non-array is refused by name rather than coerced: a coerced list attributes asks
// to a unit nobody pointed at them.
for (const u of units) {
  if (u.closes === undefined) continue
  const ok = Array.isArray(u.closes) && u.closes.length > 0 &&
    u.closes.every(function (id) { return typeof id === 'string' && /^\S+$/.test(id) })
  if (!ok) {
    throw new Error(
      'unattended-build: unit ' + u.id + ' carries a `closes` that is not a non-empty array of ask ids, ' +
        'got ' + JSON.stringify(u.closes) + '. Refusing rather than coercing: this list is the only ' +
        'record of which asks the unit answers, and a coerced one attributes them to the wrong unit.',
    )
  }
}
const roundNo = a.round === undefined ? 1 : a.round
const subjectRound = a.subjectRound === undefined ? roundNo : a.subjectRound
const subject = slug + '-spec-set-r' + subjectRound
const auditIds = a.auditIds === undefined ? [] : a.auditIds
const inFlight = a.inFlight === undefined ? [] : a.inFlight // graded beside `deriveLaterUnits`
const deferred = a.deferred === undefined ? [] : a.deferred // graded there too
// TOOL-dFoldedAudit-3 S1 - THREE STATES, and absent is today's path byte for byte, because a run
// preflighted before SPEC_FOLD_CUTOFF finishes under the old rule and a caller that predates this arg
// composes none. That default fails loud the right way round: a post-cutoff run that forgets the arg
// writes the old row, and `--review` refuses it before any spec is wrong. `by-nature` folds what needs
// no new mechanism. `promote-all` keeps today's rule and refuses a fold, and both declared values write
// the counted row and return `dispositions`.
const disposalDeclared = a.disposal !== undefined
// TOOL-dDeclaredLoop-32 S7 - THE SPEC TARGET, the count a spec subject's loop converges at when it reads zero:
// `blockers`, `highs` (plus the round's highs) or `all` (every confirmed finding). Absent reads `blockers`.
const specTarget = a.specTarget === undefined ? 'blockers' : a.specTarget
const byNature = a.disposal === 'by-nature'
// TOOL-dDeclaredLoop-20 S4 S5 S6 S7 - THE REVIEW POLICY, the object the driver's `--trigger` prints: `findings`, the
// promotion count `deriveUnitBounds` reads; `unverified`, an unverified finding's route at the DISPOSAL stage;
// `leftShift`, which class earns a gate; and `blocks`, `review.blocks` folded with the trigger's cause, whether the
// roster waits for the review. Each key is refused by name outside its set; absent, the four defaults are read and
// the run logs that it did.
const REVIEW_POLICY = {
  findings: ['blocker-high-own', 'all-own', 'blocker-own'],
  unverified: ['ask', 'block', 'record'],
  leftShift: ['second-occurrence', 'every-class', 'owner-selects'],
  blocks: ['yes', 'no'],
}
const reviewPolicy = a.reviewPolicy !== undefined ? a.reviewPolicy
  : { findings: 'blocker-high-own', unverified: 'ask', leftShift: 'second-occurrence', blocks: 'yes' }
if (!reviewPolicy || typeof reviewPolicy !== 'object' || Array.isArray(reviewPolicy)) {
  throw new Error('unattended-build: `reviewPolicy` must be the object `--trigger` prints, {findings, unverified, ' +
    'leftShift, blocks}. Got ' + JSON.stringify(a.reviewPolicy) + '.')
}
for (const k of Object.keys(REVIEW_POLICY)) {
  if (REVIEW_POLICY[k].indexOf(reviewPolicy[k]) === -1) {
    throw new Error('unattended-build: `reviewPolicy.' + k + '` must be one of ' + REVIEW_POLICY[k].join(' | ') +
      '. Got ' + JSON.stringify(reviewPolicy[k]) + '. Copy the object `--trigger` printed rather than composing one.')
  }
}
// THE AUDIT IS OPT-IN, and absent means OFF (TOOL-aBlindedTrial-3, F1 resolved). Every audit-shaped
// argument beside no declaration is an IMPOSSIBLE PAIRING, refused by name like the others below: a
// caller-pinned subject set, a post-disposal scope and a fold re-invoke each presuppose a round that,
// with the audit off, never ran — so the shape is a re-invoke of an audit that did not happen, and a
// runtime that cannot read the README cannot tell which half the caller meant. `round > 1` is the
// fourth such argument (closing review of units 2–5, F6): the only paths that tell a caller to pass
// it are audit re-invokes, so beside no declaration it names a round that never happened.
const specAudit = a.specAudit !== undefined
const auditShaped = ['subjects', 'auditIds', 'subjectRound', 'prevSubjects', 'priorFindings'].filter(function (k) { return a[k] !== undefined })
if (a.round !== undefined && a.round > 1) auditShaped.push('round')
if (!specAudit && auditShaped.length) {
  throw new Error(
    'unattended-build: `' + auditShaped.join('` and `') + '` is present beside no `specAudit`. Those ' +
      'arguments exist only for an audit round, and with the audit OFF by declaration none ran, so ' +
      'this is a re-invoke of an audit that never happened. Drop them, or pass the build README\'s ' +
      '`spec-audit: <date>` value as `specAudit` — the driver\'s preflight line names which the build declared.',
  )
}
// TOOL-aGraftedHelix-36 S3 - A DECLARED AUDIT CARRIES ITS BASE, refused here before any agent spawns.
// The audit reads its by-design block at the run's pinned base, and with none it read the working tree,
// where an invariant this build added stands as by design on its own audit; a warning in a log nobody
// reads was the only trace. The audit-OFF route keeps running with no `base` (unit 35's warning).
if (specAudit && !/^[0-9a-f]{7,40}$/.test(base)) {
  throw new Error('unattended-build: `specAudit` is declared beside no pinned `base` (got ' +
    JSON.stringify(a.base) + '). The audit reads its by-design block at that base, and read at none ' +
    'an invariant this build added stands as by design on its own audit. Pass the run-state file\'s ' +
    '`base` fact under a mandate, else the sha the build branched from.')
}
// TOOL-aLighterUnit-3 S3 - THE AUDIT READS EACH SPEC AT `HEAD`, so an audited build keeps this program's commit.
if (specAudit && a.commitSpecs === false) {
  throw new Error('unattended-build: `commitSpecs: false` is present beside `specAudit`. The audit reads each spec ' +
    'at `HEAD`, so under a declared audit this program commits the specs itself. Drop `commitSpecs`.')
}
if (subjectRound > roundNo) {
  throw new Error(
    'unattended-build: `subjectRound` ' + subjectRound + ' is above `round` ' + roundNo + '. A subject ' +
      'set cannot have been first audited at a round that has not happened; copy the value the ' +
      'CONVERGING return handed back rather than composing one.',
  )
}
// TOOL-aEvidencedLens-5 S5/S6 - the fold inputs, refused by name before any agent spawns.
const calleeRound = roundNo - subjectRound + 1
const FOLD_ARGS = [
  ['prevSubjects', Array.isArray(a.prevSubjects) && a.prevSubjects.every(function (s) {
    return !!s && typeof s === 'object' && typeof s.path === 'string' && !!s.path && /^[0-9a-f]{7,40}$/.test(String(s.blob))
  }), 'an array of {path, blob} with a 7 to 40 hex blob'],
  ['priorFindings', Array.isArray(a.priorFindings) && a.priorFindings.every(function (f) {
    return !!f && typeof f === 'object' && !Array.isArray(f)
  }), 'an array of finding objects'],
]
for (const t of FOLD_ARGS) {
  if (a[t[0]] === undefined) continue
  if (!t[1]) {
    throw new Error('unattended-build: `' + t[0] + '` must be ' + t[2] + ', got ' + JSON.stringify(a[t[0]]) +
      '. Copy the value the CONVERGING return handed back rather than composing one.')
  }
  if (calleeRound === 1) {
    throw new Error('unattended-build: `' + t[0] + '` is present at callee round 1, a fresh generation with no ' +
      'previous round to carry it from. Drop it; it belongs only on a fold re-invoke (round above subjectRound).')
  }
}
const strayAudit = auditIds.filter(function (id) {
  return !units.some(function (u) { return u.id === id })
})
if (strayAudit.length) {
  throw new Error(
    'unattended-build: `auditIds` names ' + strayAudit.join(', ') + ', which `units` does not carry. ' +
      'The audit is scoped to those ids, so a promoted unit missing from the roster would be ' +
      'silently dropped from the one audit it is owed; re-read `--plan <slug> --paths` and pass ' +
      'every unit.',
  )
}
// `auditIds` OR `subjects`, NEVER BOTH (closing review round 2, cluster C). A caller-supplied subject
// set skips the resolver, and the resolver is the ONLY place the scoping applies: with both present
// the audit ran over the caller's set under the fresh key, logged `scoped to`, and rostered the
// promoted unit with its spec never audited. A runtime with no filesystem cannot intersect the two —
// it cannot read which spec a unit has — so it refuses the pair rather than guessing.
if (auditIds.length && Array.isArray(a.subjects)) {
  throw new Error(
    'unattended-build: pass `auditIds` OR `subjects`, never both — a supplied subject set cannot be ' +
      'scoped to the promoted units by a runtime that cannot read their specs. Drop `subjects` and ' +
      'the resolver stage pins ' + auditIds.join(', ') + ' itself.',
  )
}

// TOOL-aStagedLane-2 — the mode argument. What each mode buys and loses is in this file's
// HEADER, above, because that is where a reader looking for the honesty statement goes.
const MODES = ['unattended', 'attended']
const mode = a.mode === undefined ? 'unattended' : a.mode
if (MODES.indexOf(mode) === -1) {
  throw new Error(
    'unattended-build: `mode` must be one of ' + MODES.join(', ') + ', got ' + JSON.stringify(a.mode) +
      '. Refusing rather than defaulting: the mode selects which refusals run, so a typo that fell\n' +
      'back to a default would hand the caller fewer checks than they asked for.',
  )
}
const attended = mode === 'attended'
// TOOL-aOrientedCast-4 S1 - `roles`, refused by name before any agent spawns, in the order the spec's
// table states. The shape is COPIED from the review harness's `workerType` test, because workflow
// scripts cannot import; the protocol-parity leg's agent-type shape arm holds every copy to that one.
// `none` is the review harness's reserved untyped literal, so an untyped stage is spelled here by
// leaving its key out, never by naming it.
const AGENT_TYPE_SHAPE = /^[A-Za-z][A-Za-z0-9_-]{0,63}$/ // owner: tier2-review.template.js `workerType`
const ROLE_KEYS = ['specWriter', 'committer', 'disposal', 'builder', 'specFinder', 'skeptic', 'synthesis']
const roles = a.roles === undefined ? {} : a.roles
if (!roles || typeof roles !== 'object' || Array.isArray(roles)) {
  throw new Error(
    'unattended-build: `roles` must be a plain object mapping a stage key to an agent type, got ' +
      (Array.isArray(roles) ? 'array' : roles === null ? 'null' : typeof roles) + '.',
  )
}
for (const k of Object.keys(roles)) {
  if (ROLE_KEYS.indexOf(k) === -1) {
    throw new Error(
      'unattended-build: `roles` carries the key `' + k + '`, which is no stage of this harness; the keys are ' +
        ROLE_KEYS.join(', ') + '. Refusing rather than ignoring it: a misspelt stage would spawn untyped with nobody told.',
    )
  }
  if (typeof roles[k] !== 'string' || !AGENT_TYPE_SHAPE.test(roles[k])) {
    throw new Error(
      'unattended-build: `roles.' + k + '` must be an agent type name matching ^[A-Za-z][A-Za-z0-9_-]{0,63}$. Got ' +
        JSON.stringify(roles[k]) + '.',
    )
  }
  if (roles[k] === 'none') {
    throw new Error(
      'unattended-build: `roles.' + k + '` is `none`, the review harness\'s reserved untyped literal. An untyped ' +
        'stage is spelled by leaving its key out of `roles`, as the review harness\'s own `roles` refusal says.',
    )
  }
}
// TOOL-aOrientedCast-27 S9 - the run's identity, its first log line and the first key of every return:
// the tool titles the run with `meta.name` alone, so this is where the owner reads what it is doing.
const identity = renderAgentLabel(mode + ' round ' + roundNo, specAudit ? 'spec, audit, disposal, hand-out' : 'spec, hand-out')
log(identity)
if (a.reviewPolicy === undefined) {
  log('reviewPolicy: absent, so the four defaults are read — findings blocker-high-own, unverified ask, ' +
    'leftShift second-occurrence, blocks yes')
}
// S4 - one line per stage key, typed, forwarded or untyped, so a fallback is never a silent one.
for (const k of ROLE_KEYS) {
  const reviewKey = k === 'specFinder' || k === 'skeptic' || k === 'synthesis'
  log('roles: ' + k + ' ' + (roles[k]
    ? (k === 'builder' ? 'is forwarded to each unit in dispatch.args as the ' + roles[k] + ' agent type'
      : reviewKey ? 'is forwarded to the audit\'s review call as the ' + roles[k] + ' agent type'
      : 'spawns as the ' + roles[k] + ' agent type, its role prose left to the role')
    : (k === 'builder' ? 'is untyped: no role was passed, so each unit\'s builder spawns untyped with its role prose inline'
      : reviewKey ? 'is untyped: no role was passed, so the review harness keeps its own fallback for that stage'
      : 'is untyped: no role was passed, so this stage spawns untyped with its role prose inline')))
}
// S3 - the one sentence a typed stage's prompt gains, right after its grounding text.
// TOOL-dWellOiledMachine-969 - the `role-stamp` section on a line of its own after the ground text, or nothing untyped.
const ROLE_STAMP = function (role) {
  return role ? '\n' + renderHarnessPrompt('harness.unattended-build.role-stamp', { role: role }) : ''
}
// S13 - the audit's three review keys, forwarded into the review harness's `roles`; null when none was given.
let auditRoles = null
for (const k of ['skeptic', 'specFinder', 'synthesis']) {
  if (roles[k]) { auditRoles = auditRoles || {}; auditRoles[k] = roles[k] }
}
// TOOL-aOrientedCast-10 S7 - `efforts`, the reasoning effort each stage spawns at, keyed as `roles`
// is and independent of it: an untyped stage still takes its level. Refused before any agent spawns.
// The level vocabulary is the roles library's, which the caller read it from; this file grades the
// shape only. specWriter, committer and disposal spawn here at their level; the audit's three review
// keys are forwarded as the review call's `efforts`, and `builder` in `dispatch.args`.
const EFFORT_SHAPE = /^[a-z]+$/
const efforts = a.efforts === undefined ? {} : a.efforts
if (!efforts || typeof efforts !== 'object' || Array.isArray(efforts)) {
  throw new Error(
    'unattended-build: `efforts` must be a plain object mapping a stage key to an effort level, got ' +
      (Array.isArray(efforts) ? 'array' : efforts === null ? 'null' : typeof efforts) + '.',
  )
}
for (const k of Object.keys(efforts)) {
  if (ROLE_KEYS.indexOf(k) === -1) {
    throw new Error(
      'unattended-build: `efforts` carries the key `' + k + '`, which is no stage of this harness; the keys are ' +
        ROLE_KEYS.join(', ') + '. Refusing rather than ignoring it: a misspelt stage would run at the wrong level with nobody told.',
    )
  }
  if (typeof efforts[k] !== 'string' || !EFFORT_SHAPE.test(efforts[k])) {
    throw new Error(
      'unattended-build: `efforts` key ' + k + ' must be an effort level matching ' + EFFORT_SHAPE.source +
        ' (leave the key out to run at the agent type\'s own level). Got ' + JSON.stringify(efforts[k]) + '.',
    )
  }
}
for (const k of ROLE_KEYS)
  log(efforts[k] ? 'effort ' + k + ': ' + efforts[k] + ' — efforts.' + k
    : 'effort ' + k + ': the agent type\'s own, else the session\'s — no efforts.' + k)
let auditEfforts = null
for (const k of ['skeptic', 'specFinder', 'synthesis']) {
  if (efforts[k]) { auditEfforts = auditEfforts || {}; auditEfforts[k] = efforts[k] }
}
// The options of a stage spawned HERE: its label, phase and schema, its role's type when one is named
// and its effort when one is named, so a stage neither names is today's call byte for byte.
function renderStageOpts(key, base) {
  return Object.assign(base, roles[key] ? { agentType: roles[key] } : {}, efforts[key] ? { effort: efforts[key] } : {})
}
// TOOL-dBoundRoles-5 S6 - `retries`, how often the subject resolver, whose `agent()` returns null or
// undefined, is spawned again, the policy key `roles.retries` the caller reads. Refused before any agent
// unless an integer from 0 to `ATTEMPTS.length - 1`, so a string is never coerced; absent, it is 0 and
// logged. Forwarded to the audit's review call where the caller passed it. TOOL-dBoundRoles-90 - and not
// to the unit harness, whose one spawn writes: the spec commit, the round record, the disposal and the
// builder are each spawned once, since one that returned nothing may already have written.
const ATTEMPTS = [0, 1, 2, 3, 4]
const retries = a.retries === undefined ? 0 : a.retries
if (typeof retries !== 'number' || !Number.isInteger(retries) || retries < 0 || retries > ATTEMPTS.length - 1) {
  throw new Error(
    'unattended-build: `retries` must be an integer from 0 to ' + (ATTEMPTS.length - 1) + ', how often a ' +
      'stage returning nothing is spawned again, as `policy.py get roles.retries` prints it. Got ' +
      JSON.stringify(a.retries) + '. Omit the key and a stage returning nothing is not spawned again.',
  )
}
log(a.retries === undefined
  ? 'retries: 0 — no retries was passed, so a subject resolver returning nothing is not spawned again'
  : 'retries: ' + retries + ' — the subject resolver, the one stage re-run here, is spawned again up to ' + retries + ' time(s) while it returns nothing')
// TOOL-dWellOiledMachine-8 S5 - THE SHARED DEFERRAL BLOCK, byte for byte the runtime kit's canonical copy,
// held by the `gov_returns_js` row of `PARITY_ROWS`, the resolve-python self-test's. `returns` IS OPTIONAL: the `{label: return}` map a fresh
// relaunch hands back, asked before every spawn below, so a stage whose agent returned before its session
// died is not spawned again. Absent, every spawn, log and return is unchanged.
// >>> gov_returns_js — canonical copy: returns-block.js in the runtime kit (byte-identical; gated)
// The one deferral shape a harness returns when an agent came back with nothing, and the return a fresh
// relaunch hands back under `args.returns`, keyed by the agent's label, so only the sites with none spawn.
// TOOL-dWellOiledMachine-74 - THE KEY IS THE LABEL AND THE INPUT: every spawn passes `renderKeptLabel(label,
// print)` as its label, the print being `deriveInputPrint` of the prompt and options it spawns with, so a
// return kept for one input is never handed to a spawn of the same label whose input moved.
function renderDeferral(key, pending, durable) {
  return { exit: 'deferred-platform', key: key, pending: pending, durable: durable }
}
function readKeptReturn(a, label, inputPrint) {
  const kept = a && a.returns && typeof a.returns === 'object' && !Array.isArray(a.returns) ? a.returns : null
  const site = renderKeptLabel(label, inputPrint)
  return kept && Object.prototype.hasOwnProperty.call(kept, site) ? kept[site] : undefined
}
function renderKeptLabel(label, inputPrint) {
  // TOOL-dWellOiledMachine-90 S17: the print is a segment before the stage, so the stage stays the last one.
  const s = String(label).split(' · ')
  return s.slice(0, -1).concat('#' + inputPrint, s.slice(-1)).join(' · ')
}
// The 8-hex print of one spawn's input: its prompt and every option but the label the print joins.
function deriveInputPrint(prompt, opts) {
  const rest = Object.assign({}, opts)
  delete rest.label
  return deriveFnv1a(renderCanonical([prompt, rest]))
}
// FNV-1a over UTF-16 code units, with `Math.imul` because the script runtime refuses the clock and
// randomness and nothing else.
function deriveFnv1a(text) {
  let h = 0x811c9dc5
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i)
    h = Math.imul(h, 0x01000193)
  }
  return (h >>> 0).toString(16).padStart(8, '0')
}
// Canonical JSON: object keys sorted at every depth, so two callers handing the same values in a
// different key order get one fingerprint.
function renderCanonical(v) {
  if (Array.isArray(v)) return '[' + v.map(renderCanonical).join(',') + ']'
  if (v && typeof v === 'object')
    return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + renderCanonical(v[k])).join(',') + '}'
  return v === undefined ? 'null' : JSON.stringify(v)
}
// <<< gov_returns_js
// THE ONE MARKED LOOP OF THIS FILE, and it is for a stage that READS: the subject resolver's spawn, run
// once and re-run while it returns nothing. TOOL-dBoundRoles-90 - a stage whose effect may already have
// landed when it returned nothing, the spec commit, the round record and the disposal, calls `agent()`
// itself and meets its own stop; the suite's declared set reds a stage newly wrapped here. A stage inside
// a fan, the spec writers' groups, keeps its direct `agent()` call too: a helper called from a fan would
// hide that fan's `agent()` from the fan-out rule. WHAT THE RULE DOES NOT CHECK: this helper's call
// sites, so each stage that calls it spawns up to `ATTEMPTS.length` agents, a total read off the stages
// and not off the marker.
async function runWithRetries(prompt, opts) {
  // TOOL-dWellOiledMachine-74 S2/S3 - the stage's input joins its label, so a kept return answers only this input.
  const print = deriveInputPrint(prompt, opts)
  const keptReturn = readKeptReturn(a, opts && opts.label, print)
  if (keptReturn !== undefined) {
    log('kept return handed back under ' + opts.label + ' — not dispatched')
    return keptReturn
  }
  const keyed = Object.assign({}, opts, { label: renderKeptLabel(opts && opts.label, print) })
  let r = null
  for (const n of ATTEMPTS) { // gov:sequential-agents(5)
    if (n > retries) break
    r = await agent(prompt, keyed)
    if (r !== null && r !== undefined) break
    if (n < retries) log('re-run ' + (n + 1) + ' of ' + retries + ': ' + ((opts && opts.label) || 'a stage') + ' returned nothing')
  }
  return r
}
// TOOL-aOrientedCast-27 S3 - every agent's label, `<slug> · <scope> · <stage>`. The review harness
// holds its own copy, because a workflow script imports nothing; the suites' stage split reds a drift.
function renderAgentLabel(scope, stage) {
  return [slug, scope, stage].filter(Boolean).join(' · ')
}
// S7 - warn and continue, which is the owner's ruling AGAINST this file's own recommendation to
// refuse. A run under a mandate does not get to opt out of the mandate's enforcement by passing an
// argument, but the owner ruled that saying so loudly beats refusing.
if (attended && a.runStateExists === true) {
  log(
    'WARNING: attended mode was requested for `' + slug + '`, and the caller reports a run-state ' +
      'file EXISTS for it. Continuing, but these are skipped: the --review round record, ' +
      "--dispatch's order refusal and write-set record, --brief's record, and --rescope's " +
      'amendment row. If this run is under a mandate, it is now weaker than the mandate requires.',
  )
}

const DRIVER = 'bash tools/unattended/unattended.sh'
// TOOL-aNimbleMend-7 - THE PASS LEGS TRAVEL IN `dispatch.args`, always: a shipped kit file names nothing outside
// itself by literal, so the child cannot spell them and the rendered parent does. The runner asks `pass.fast-legs`
// itself, so no caller can switch it off by forgetting an arg. It carries NO base (TOOL-aNimbleMend-15):
// a pass can make more than one commit, so the child appends the commit its builder started from.
const PASS_LEGS = 'bash tools/run-gates/pass-legs.sh'
// TOOL-aGraftedHelix-15 S5 - ONE REMEDY CLOSES EVERY REFUSAL THAT ASKS FOR A COMMIT, computed once so
// the sites cannot drift into two answers. The remedy used to name the same arguments again, and
// under `resumeFromRunId` that is the replay: the Workflow runtime returns cached results for the
// longest unchanged prefix of agent calls, so the stage that refused answers the same way however
// the tree has moved since. A FRESH call re-runs the writers, which count each committed spec
// `alreadyPresent`, so no commit stage runs and nothing fills `specPath`: the rebuilt `units` is
// what carries the paths, and the resolver then reads `HEAD` live. `subjects` is offered only where
// it is legal, beside a declared audit and never beside `auditIds`.
const resumeRemedy =
  ' Once the specs are committed, rebuild `units` from `' + DRIVER + ' --plan ' + slug + ' --paths`, so ' +
  'every unit carries its committed `specPath`, then ' +
  (!specAudit
    ? 're-invoke fresh, WITHOUT `resumeFromRunId`.'
    : auditIds.length
      ? 're-invoke fresh, WITHOUT `resumeFromRunId`; `subjects` cannot stand beside `auditIds`, so pinning ' +
        'them is no route on this call.'
      : 're-invoke fresh, WITHOUT `resumeFromRunId`, or resume with `subjects` pinned as {path, blob, id, rev} from ' +
        '`git ls-tree HEAD -- <spec path>` and the rev-N of that spec\'s status header.') +
  ' A resume replays every agent call whose prompt is unchanged, so its cached answer returns this same ' +
  'refusal however the tree has moved since.'
// TOOL-aEvidencedLens-5 S3 - the spec audit's checklist. A spec precedes its code, so there is no diff:
// the resolver runs this over the paths the subjects' `Files touched (estimate)` sections declare.
const AUDIT_CHECKLIST = 'python tools/memory-tree/gotchas.py --for-paths'
// TOOL-aGraftedHelix-29 S9 - the checker reads the audit's by-design block AT THE RUN'S PINNED BASE, so
// an invariant this build added or edited is an item on its own audit and never an exemption. Only a
// `base` of the shape `badSubject` tests is forwarded; beside a declared audit any other value is
// refused above (TOOL-aGraftedHelix-36 S3), so the audit always reads at one.
// TOOL-aGraftedHelix-35 - the audit's block is the RESOLVER'S alone: the spec commit's checklist joins
// it for its items, and `renderChecklistUnion` leaves that checklist's by-design block out. The spec
// commit's own checker reads at this same base too, through `SPEC_COMMIT_CHECKLIST` below, because the
// audit-OFF hand-out carries that checklist whole as `specCommit.checklist`.
const auditBase = /^[0-9a-f]{7,40}$/.test(base) ? base : ''
// TOOL-aGraftedHelix-35 S3 - THE SPEC COMMIT'S CHECKLIST, ONE constant read by the commit stage's step 6,
// the union's label and the `checklist from` line. With `auditBase` set it is the resolver's verb pinned
// at that base over the paths the spec commit wrote, so an invariant an earlier pass of this build added
// is an item, never by design; with none it is the spec commit's own `--for-diff` (TOOL-dFurnishedOrders-4 F1),
// a review of what the writers committed and no pass's checklist, whose block is read at that commit's
// parent, inside the build, and the audit-OFF route warns where `specCommit` is stored. `--no-renames`
// lists a renamed path's source too. The command substitution splits on whitespace, so a path carrying
// a space is split, which the commit block's own `for f in $changed` loop already assumes away.
const SPEC_COMMIT_CHECKLIST = auditBase
  ? AUDIT_CHECKLIST + ' --base ' + auditBase + ' $(git diff --no-renames --name-only HEAD~1..HEAD)'
  : 'python tools/memory-tree/gotchas.py --for-diff HEAD~1..HEAD'
const allUnits = units.slice().sort(function (x, y) {
  const ox = Number.isInteger(x.order) ? x.order : 1e9
  const oy = Number.isInteger(y.order) ? y.order : 1e9
  if (ox !== oy) return ox - oy
  return String(x.id) < String(y.id) ? -1 : 1
})
// TOOL-aLighterUnit-2 - A SPEC IS WRITTEN WHEN ITS UNIT IS DUE, so it never rests on code that changes under
// it. A unit is started when its `planState` opens with DONE or its id stands in `inFlight`; a unit with a
// spec, or a started one, is never held; any other is due once each of its parents is started. Its parents
// are its own `parents` list, an empty one included, else every unit of a lower integer `order`, else none.
// TOOL-aLighterUnit-4 - `setAside`, the caller's `deferred`, is left out of the parents taken from `order`, as the
// driver's order gate skips a deferred sibling. A `parents` list naming one still holds its unit back.
// One `{ id, order, waitsFor }` per held unit, `waitsFor` naming the parents not started yet.
// WHAT IT CANNOT SEE: a caller that leaves `inFlight` or `deferred` out holds a unit longer than needed, never too short.
function deriveLaterUnits(list, started, setAside) {
  const checkWaiting = function (id) { return started.indexOf(id) === -1 }
  return list
    .filter(function (u) { return !u.specPath && checkWaiting(u.id) })
    .map(function (u) {
      const parents = u.parents !== undefined ? u.parents : list
        .filter(function (p) { return Number.isInteger(p.order) && Number.isInteger(u.order) && p.order < u.order })
        .map(function (p) { return p.id })
        .filter(function (id) { return setAside.indexOf(id) === -1 })
      return { id: u.id, order: u.order, waitsFor: parents.filter(checkWaiting) }
    })
    .filter(function (l) { return l.waitsFor.length })
}
// The three arguments, refused by name before any agent: a list of ids, and of ids this roster holds.
for (const [what, ids] of [['`inFlight`', inFlight], ['`deferred`', deferred]].concat(allUnits
  .filter(function (u) { return u.parents !== undefined })
  .map(function (u) { return ['the `parents` of ' + u.id, u.parents] }))) {
  if (!Array.isArray(ids) || !ids.every(function (id) { return typeof id === 'string' && /^\S+$/.test(id) })) {
    throw new Error('unattended-build: ' + what + ' must be an array of unit ids, got ' + JSON.stringify(ids) + '.')
  }
  const strays = ids.filter(function (id) { return !allUnits.some(function (u) { return u.id === id }) })
  if (strays.length) {
    throw new Error('unattended-build: ' + what + ' names ' + strays.join(', ') + ', which `units` does not carry. ' +
      'Re-read `--plan <slug> --paths` and pass every unit.')
  }
}
const laterUnits = deriveLaterUnits(allUnits, inFlight.concat(allUnits
  .filter(function (u) { return typeof u.planState === 'string' && checkPlanDone(u.planState) })
  .map(function (u) { return u.id })), deferred)
const laterIds = laterUnits.map(function (l) { return l.id })
const laterText = laterUnits.map(function (l) { return l.id + ' waits for ' + l.waitsFor.join(', ') }).join('; ')
// A CYCLE OF PARENTS NEVER BECOMES DUE. Units are dropped until every one left waits on another one left; a
// roster on which no unit is due always leaves some, since only a cycle can produce it.
let stuck = laterUnits
for (let size = -1; size !== stuck.length;) {
  size = stuck.length
  const left = stuck.map(function (l) { return l.id })
  stuck = stuck.filter(function (l) { return l.waitsFor.some(function (id) { return left.indexOf(id) !== -1 }) })
}
if (stuck.length) {
  throw new Error('unattended-build: ' + stuck.map(function (l) { return l.id }).join(', ') + ' can never be due, ' +
    'because their parents form a cycle (' + laterText + '). Correct the `parents` of those units.')
}
const heldAudit = auditIds.filter(function (id) { return laterIds.indexOf(id) !== -1 })
if (heldAudit.length) {
  throw new Error('unattended-build: `auditIds` names ' + heldAudit.join(', ') + ', held back with no spec to audit (' +
    laterText + '). Pass it once its spec is written.')
}
if (laterUnits.length) log('later: ' + laterUnits.length + ' unit(s) held back with no spec yet — ' + laterText)
// EVERY STAGE BELOW READS `ordered`, the roster without the held units. The check of a disposal's placement
// alone reads `allUnits`, because a repair must not be placed on a held unit's order.
const ordered = allUnits.filter(function (u) { return laterIds.indexOf(u.id) === -1 })
// An audited build's call owes a round of its own: `round` 1 again would re-audit a subject already ended, over
// every unit of the roster.
const laterAction = !laterUnits.length ? '' :
  ' Then, each time a unit is dispatched or becomes terminal and nothing is being built in the run\'s own tree, read `' +
  DRIVER + ' --plan ' + slug + ' --paths` again and call this harness fresh with `inFlight` and `deferred`, so the ' +
  'units of `later` that are due get their specs.' + (!specAudit ? '' :
    ' That call passes as `round` the next round no call of this build has used, as `auditIds` the units of ' +
    '`later` that are due and get their specs in it, and no `subjectRound` and no `subjects`.')
// A TOP-LEVEL FUNCTION, and not only for tidiness: the codebase map's `kit-js` layer RAISES on a JS
// file yielding no top-level definition rather than indexing less of it, which is how that layer
// once went 30-to-3 unseen. Named with `render` from the declared lexicon table; `produce` and
// `format` are not in it.
// TOOL-dWellOiledMachine-969 - each unit's line is one of the eight `roster-*` sections, one per combination of
// its three value-holding branches (spec 968 R9): ordered or not, spec path or to be authored, brief or to be written.
function renderRoster(list, folder, briefRoot) {
  return list
    .map(function (u) {
      const ordered = Number.isInteger(u.order)
      const slots = { id: u.id }
      if (ordered) slots.order = u.order
      if (u.specPath) slots.spec = u.specPath
      else slots['build-folder'] = folder
      if (u.briefPath) slots.brief = u.briefPath
      else slots['brief-root'] = briefRoot
      if (ordered) {
        if (u.specPath) return u.briefPath ? renderHarnessPrompt('harness.unattended-build.roster-opb', slots)
          : renderHarnessPrompt('harness.unattended-build.roster-opw', slots)
        return u.briefPath ? renderHarnessPrompt('harness.unattended-build.roster-oab', slots)
          : renderHarnessPrompt('harness.unattended-build.roster-oaw', slots)
      }
      if (u.specPath) return u.briefPath ? renderHarnessPrompt('harness.unattended-build.roster-upb', slots)
        : renderHarnessPrompt('harness.unattended-build.roster-upw', slots)
      return u.briefPath ? renderHarnessPrompt('harness.unattended-build.roster-uab', slots)
        : renderHarnessPrompt('harness.unattended-build.roster-uaw', slots)
    })
    .join('\n')
}
// TOOL-dDerivedDocket-20 S8 — the asks each unit of a group answers, one line per unit that carries a
// `closes` list and none for a unit that does not, so a group with no such unit is handed exactly the
// prompt it was handed before. Per unit and never per group: a writer holding two units must not
// write one unit's asks into the other's header.
function renderCloses(list) {
  return list
    .filter(function (u) { return Array.isArray(u.closes) && u.closes.length })
    .map(function (u) { return renderHarnessPrompt('harness.unattended-build.closes-line', { id: u.id, asks: u.closes.join(' ') }) })
    .join('\n')
}
// TOOL-aGraftedHelix-15 S10 - TWO CHECKER OUTPUTS BECOME ONE, never an append. The review harness reads
// ONE by-design block per checklist string (the first head it finds) and folds every later line that
// does not open `- ` into the item above it, so a second output appended whole would hand the lenses
// its invariants as bug classes and glue its header lines onto the first output's last item. This
// writes the header lines of both first, the label between them, then both item sets, an item whose
// first line is already listed dropped with its continuation, then ONE by-design head counting the
// union of both blocks' entries. The head is COPIED from `tier2-review.js`'s `BY_DESIGN_HEAD`, because
// workflow scripts cannot import, and it is emitted from ONE declaration, `BY_DESIGN_FORMAT`, never a
// literal in the return (TOOL-aGraftedHelix-32 S3). `check_by_design_parity.py` evaluates both lines
// against the head the catalogue renders and reds on any other spelling it finds, so every copy is
// one figure with a stated source and a gate.
// A block whose own head disagrees with its entries carries that difference into the merged head as
// `gap`, so the review harness's head-count refusal still fires on a truncated block.
// TOOL-aGraftedHelix-35 S1/S2 - THE MERGED BLOCK IS THE FIRST INPUT'S ALONE. The second input is the
// spec commit's checklist, whose block is read at that commit's parent when no `base` is pinned, inside
// the build, so a ruling an earlier pass added could exempt the specs being audited. Its head, its
// entries and its `INVARIANTS_READ_PREFIX` header line are left out whatever command produced it, so the
// merged checklist states one read point; its class and NEW/CHANGED items still merge. Then a kept entry
// whose invariant name is a whitespace-separated token on the first line of any item, from either input,
// is omitted, so a ruling one input itemises as moved never stands as by design beside it. The head
// counts the entries that remain plus `gap`.
// WHAT IT DOES NOT CHECK: that either input is the checker's stdout. A checker header reworded away from
// `INVARIANTS_READ_PREFIX` passes into the merged preamble, though no entry rides with it, because the
// block is cut by the parity-gated `BY_DESIGN_HEAD`. An entry not of the `- <name> — ` shape is never
// matched by name, so it is kept.
const BY_DESIGN_HEAD = /^# by design — (\d+) invariant\(s\) this selection touches$/
const BY_DESIGN_FORMAT = '# by design — {n} invariant(s) this selection touches'
const INVARIANTS_READ_PREFIX = '# invariants are read '
function renderChecklistUnion(first, label, second) {
  const head = [], items = [], design = []
  let gap = 0
  const texts = [first, '# ' + label, second]
  for (let t = 0; t < texts.length; t++) {
    const theirs = t === texts.length - 1
    let inDesign = false, cur = -1
    for (const raw of String(texts[t]).replace(/\r\n/g, '\n').split('\n')) {
      const line = raw.replace(/\s+$/, '')
      if (!line) continue
      const m = BY_DESIGN_HEAD.exec(line)
      if (m) { inDesign = true; if (!theirs) gap += Number(m[1]); continue }
      if (inDesign && line.indexOf('- ') === 0) {
        if (!theirs) { gap--; if (design.indexOf(line) === -1) design.push(line) }
        continue
      }
      inDesign = false
      if (line.indexOf('- ') === 0) {
        cur = items.some(function (i) { return i.split('\n')[0] === line }) ? -2 : items.push(line) - 1
      } else if (cur === -1) {
        if (!(theirs && line.indexOf(INVARIANTS_READ_PREFIX) === 0)) head.push(line)
      } else if (cur >= 0) items[cur] += '\n' + line
    }
  }
  const named = {}
  for (const i of items) for (const tok of i.split('\n')[0].split(/\s+/)) named[tok] = true
  const kept = design.filter(function (e) {
    const m = /^- (\S+) — /.exec(e)
    return !(m && named[m[1]] === true)
  })
  return head.concat(items, [BY_DESIGN_FORMAT.replace('{n}', String(kept.length + gap))], kept).join('\n')
}

// --- the stage return schemas -----------------------------------------------------------------
// EVERY stage agent returns a schema-validated object, so a stage that cannot answer REFUSES rather
// than defaulting. Two properties are deliberate.
//
// A REFUSED/UNBUILT LIST IS ITS OWN REQUIRED FIELD, never an absence. `degradation-known-but-
// unreported` is the class where a pipeline computes how badly its own run degraded and then does
// not say so, and an empty `authored` list with no `refused` list is indistinguishable from a clean
// run over nothing.
//
// AUDIT's `verdict` is REQUIRED for one specific reason: an absent verdict would otherwise read as
// "nothing blocking", which is the one absence that would let this harness build on an unreviewed
// spec set.
//
// TOOL-aGraftedHelix-33 S6 - the three lists take ONE item schema whose enum is the roster's ids,
// derived from `units` and never typed, so the platform bounces a path or a typo back to its writer.
const SPEC_ENTRY = { type: 'string', enum: units.map(function (u) { return u.id }) }
const SPEC_SCHEMA = {
  type: 'object',
  required: ['authored', 'alreadyPresent', 'refused', 'summary'],
  additionalProperties: true,
  properties: {
    authored: { type: 'array', items: SPEC_ENTRY },
    alreadyPresent: { type: 'array', items: SPEC_ENTRY },
    refused: { type: 'array', items: SPEC_ENTRY },
    summary: { type: 'string' },
  },
}
// The resolver stage's return. `blob` is a pattern rather than a bare string because an agent that
// cannot resolve one is likelier to answer with a plausible-looking placeholder than to omit the
// entry, and a subject pinned at an invented blob audits nothing while looking pinned.
// The recorder agent's return. `token` is the DRIVER's word, not the agent's opinion, which is why
// the prompt says verbatim and the enum is re-checked on this side regardless. `terminalSubject` is
// the ONE refusal that comes back as its own outcome rather than as stderr: the driver refusing a
// round on a subject that already exited means the harness re-keyed nothing, and the throw must say
// that, not "the round was not recorded" (closing review round 1, cluster B). `terminalExit` and
// `exitState` are the HELD EXIT (TOOL-dFoldedAudit-3 S6): under a declared `disposal` a refusal naming
// an exit writes no row, so the agent reports the state word and the record waits for the stage. Like
// `token`, `exitState` is re-checked on this side, and it carries no enum here for the same reason.
const REVIEW_RECORD_SCHEMA = {
  type: 'object',
  properties: {
    token: { type: 'string' },
    exitCode: { type: 'integer' },
    stderr: { type: 'string' },
    terminalSubject: { type: 'boolean' },
    terminalExit: { type: 'boolean' },
    exitState: { type: 'string' },
  },
  // `token` is no longer REQUIRED by the schema, because the terminal-subject refusal has none to
  // return; the check on this side refuses a missing token by name, so nothing is weaker.
}

const SUBJECTS_SCHEMA = {
  type: 'object',
  properties: {
    subjects: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          path: { type: 'string' },
          // BOTH FULL 40-HEX OBJECT NAMES (TOOL-aWokenSentinel-15). `blob` is `git rev-parse
          // HEAD:<path>`, `tree` is `git hash-object <path>`, and the pre-flight below compares them
          // by string equality, so an abbreviated side would read as dirty with a remedy that is
          // false for a clean tree. The supplied-subject contract stays `{7,40}` at `badSubject`.
          blob: { type: 'string', pattern: '^[0-9a-f]{40}$' },
          tree: { type: 'string', pattern: '^[0-9a-f]{40}$' },
          // TOOL-dTrueNorth-5 S2 - the N of the `rev-N` in the spec's status header at `blob`, the pin
          // the spec-audit record's binding line carries. The id is the roster's, never the agent's.
          rev: { type: 'integer', minimum: 1 },
        },
        required: ['path', 'blob', 'tree', 'rev'],
      },
    },
    // TOOL-aEvidencedLens-5 S3 - OPTIONAL: the `--for-paths` stdout and the paths it ran over, or why
    // none was produced. Never required, so a resolver that cannot produce one still pins the subjects.
    checklist: { type: 'string' },
    checklistPaths: { type: 'array', items: { type: 'string' } },
    checklistError: { type: 'string' },
    // TOOL-aGraftedHelix-15 S4 - OPTIONAL for the same reason: each spec that exists in the working
    // tree and has no blob at `HEAD`. An entry refuses the call, naming the paths; never an empty set.
    notAtHead: {
      type: 'array',
      items: { type: 'object', properties: { path: { type: 'string' } }, required: ['path'] },
    },
  },
  required: ['subjects'],
}
// TOOL-aGraftedHelix-15 S1 - the commit stage's return, COPIED from `UNIT_SCHEMA` in the unit child,
// because workflow scripts cannot import. `sha` carries no pattern there either: the script checks it,
// so a bad value refuses by name instead of failing validation into a null. `checklist` is optional,
// so a double that omits it still validates, and an empty string is carried as no checklist.
const SPEC_COMMIT_SCHEMA = {
  type: 'object',
  required: ['committed', 'sha', 'why', 'specs', 'summary'],
  additionalProperties: true,
  properties: {
    committed: { type: 'boolean' },
    sha: { type: 'string' },
    why: { type: 'string' },
    specs: {
      type: 'array',
      items: { type: 'object', required: ['id', 'path'], properties: { id: { type: 'string' }, path: { type: 'string' } } },
    },
    summary: { type: 'string' },
    checklist: { type: 'string' },
  },
}

// `AUDIT_SCHEMA` LIVED HERE AND IS GONE. It bound the AGENT return that no longer exists, and
// leaving it would be a declaration nothing reads — but its `enum` was load-bearing, so that
// moved to `REVIEW_TOKENS` at the check rather than being lost with the constant. Deleting a
// dead schema and silently dropping its enum is how a check gets weaker while looking tidier.
// THE BUILD STAGE'S RETURN SCHEMA LIVED HERE AND IS GONE TOO (TOOL-aHoistedPass-6), for the same
// reason: it bound an AGENT return this program no longer produces. Unlike the one above, nothing
// of it was load-bearing — the roster is a plain return and the caller's own child validates its
// unit — so there is no enum to rescue. Its identifier is deliberately NOT spelled here: an absence
// grep over it is what proves no `schema:` option still points at a constant that is gone.
//
// The DISPOSAL stage's return follows the rule two paragraphs up: the list of what it did NOT do is
// its own required field, never an absence. An empty `standing` with no key at all is
// indistinguishable from a stage that disposed everything. `promoted` and `folded` are COUNTS OF
// FINDINGS by report id, and the guard below reconciles the three against the confirmed and
// unverified findings together, AND splits them by severity: a return whose numbers do not add up
// is the `{disposed: true, standing: ['b1']}` contradiction with the contradiction moved into two
// integers, and `minimum: 0` refuses a negative one at validation. `promotedIds` names the UNITS
// the promotions became, so the caller can scope the next audit to them (cluster B). `refuted` is
// OPTIONAL and counts UNVERIFIED findings only (closing review round 2, cluster F): the stage stands
// in for the skeptic a dead batch never ran, and a skeptic's one verdict the severity rule cannot
// supply is "not a defect" — without it a false positive had to become a unit, a false rev-N line,
// or a standing item that stalled the run. The guard bounds it by `unverified`.
//
// `edges` AND `placements` ARE THE TWO FIELDS THE STAGE'S OWN WORK IS GRADED THROUGH
// (TOOL-cMendedVintage-19). A §3 edge is a PAIR and never a bullet: one author's **consumes-from**
// is the other's **hands-off**, and the hygiene join exists because writing the second line is what
// forces the second author to read the handoff. The round-1 audit of `cMendedVintage` wrote seven
// consumes-from bullets with no reciprocal and the other ends were added by hand afterwards. So the
// stage REPORTS every edge it wrote, the mirror as its own entry, and a bullet with no mirror in
// that list refuses the hand-out. `placements` carries the other half: one entry per promoted unit
// naming the unit it repairs and the `order` it was given, because a repair appended past the
// roster end leaves the defect it closes standing for the whole build — measured at thirteen units
// on that same round, against the one unit the rule below produces.
//
// WHAT THIS PAIR DOES NOT CHECK, said here rather than discovered later: this runtime has no
// filesystem, so both fields bind what the stage SAYS it wrote and nothing else. An edge written
// into a spec and left out of `edges` is invisible here and is caught at the push boundary by the
// hygiene join, which reads the specs themselves. The value bought here is that the pair is what
// the stage must produce to get a roster at all.
//
// `dispositions` IS THE JOIN FROM A FINDING TO A UNIT AND A REV (TOOL-dFoldedAudit-3 S3): one entry per
// finding per spec, so a fold into two specs is two entries with one `id`, and a refuted finding has
// none. It sits under `properties` and out of `required` because an undeclared run's prompt never
// asks for it, and absence is refused by `deriveDispositionFault`, as `edges === null` is below. It
// binds what the stage SAYS it wrote for the same reason the pair above does: TOOL-dFoldedAudit-6's
// deviation join is what reads a rev move against the tree.
//
// `siblingEdits` IS THE LIST OF SPECS A REPAIR REWROTE (TOOL-dFoldedAudit-4 S2), `{unit, rev}` and no
// more, which is why it stays out of `dispositions`: an entry there needs a finding id and a severity
// this list does not hold. It sits out of `required` for `dispositions`' reason, and only `by-nature`
// asks for it. It binds what the stage SAYS as well: whether a sibling was edited is read from the tree.
//
// TOOL-dDeclaredLoop-20 S4 - THE UNIT BOUNDS BY `review.findings`, pure, so a `node` slice evaluates it alone.
// Over the stage's counts: `blockers` and `highs` (by nature, the new-mechanism ones), `minors` (the confirmed minors
// plus `adjudicated`, by nature the new-mechanism ones), `confirmedMinors`, `adjudicated` and `byNature`. Under the
// default the two expressions are today's; under `all-own` every counted finding is its own unit, both ways; under
// `blocker-own` one unit per blocker plus one batch for the highs and minors, its ceiling two for the batch plus the
// adjudicated findings by severity.
function deriveUnitBounds(findings, c) {
  if (findings === 'all-own') return { floor: c.blockers + c.highs + c.minors, ceiling: c.blockers + c.highs + c.minors }
  if (findings === 'blocker-own') {
    return { floor: c.blockers + (c.highs + c.minors > 0 ? 1 : 0),
      ceiling: c.blockers + (c.highs + c.minors > 0 ? 2 : 0) + (c.byNature ? 0 : c.adjudicated) }
  }
  return { floor: c.blockers + c.highs + (c.minors > 0 ? 1 : 0),
    ceiling: c.blockers + c.highs + (c.byNature ? (c.minors > 0 ? 2 : 0) : c.adjudicated + (c.confirmedMinors > 0 ? 2 : 0)) }
}
// TOOL-dFoldedAudit-15 S17 - ONE SPELLING EACH, read by this schema and by `deriveDispositionFault`.
const SEVERITIES = ['BLOCKER', 'HIGH', 'MEDIUM', 'LOW']
const NATURES = ['local', 'new-mechanism']
const DISPOSAL_SCHEMA = {
  type: 'object',
  required: ['disposed', 'standing', 'promoted', 'folded', 'promotedIds', 'edges', 'placements', 'summary'],
  additionalProperties: true,
  properties: {
    disposed: { type: 'boolean' },
    standing: { type: 'array', items: { type: 'string' } },
    promoted: { type: 'integer', minimum: 0 },
    folded: { type: 'integer', minimum: 0 },
    refuted: { type: 'integer', minimum: 0 },
    routed: { type: 'integer', minimum: 0 },
    promotedIds: { type: 'array', items: { type: 'string' } },
    edges: {
      type: 'array',
      items: {
        type: 'object',
        required: ['from', 'verb', 'to'],
        properties: {
          from: { type: 'string' },
          verb: { type: 'string', enum: ['consumes-from', 'hands-off'] },
          to: { type: 'string' },
        },
      },
    },
    placements: {
      type: 'array',
      items: {
        type: 'object',
        required: ['unit', 'repairs', 'order'],
        properties: {
          unit: { type: 'string' },
          repairs: { type: 'string' },
          order: { type: 'integer', minimum: 1 },
        },
      },
    },
    dispositions: {
      type: 'array',
      items: {
        type: 'object',
        required: ['id', 'severity', 'nature', 'specs', 'unit', 'rev'],
        properties: {
          id: { type: 'integer' },
          severity: { type: 'string', enum: SEVERITIES },
          nature: { type: 'string', enum: NATURES },
          specs: { type: 'array', items: { type: 'string' } },
          unit: { type: 'string' },
          rev: { type: 'integer', minimum: 1 },
        },
      },
    },
    siblingEdits: {
      type: 'array',
      items: {
        type: 'object',
        required: ['unit', 'rev'],
        properties: {
          unit: { type: 'string' },
          rev: { type: 'integer', minimum: 1 },
        },
      },
    },
    summary: { type: 'string' },
  },
}

// S4c - MODE-AWARE, and this is not cosmetic. In this repository a mandate is precisely the
// authority to merge and push with no owner turn, so a preamble telling an attended run's agents
// they hold one is a falsehood this file would otherwise manufacture — and it prefixed EVERY agent
// in both stages.
const GROUND = renderHarnessPrompt('harness.unattended-build.ground', {
  mode: attended ? renderHarnessPrompt('harness.unattended-build.ground-attended', {})
    : renderHarnessPrompt('harness.unattended-build.ground-unattended', {}),
  repo: repo,
  slug: slug,
  'build-folder': buildFolder,
  // TOOL-aProbedUnit-4 — the scratch sentence is in GROUND so it reaches every agent this file spawns and
  // every child it dispatches through `cfg.ground`. OTHER is load-bearing: the scratchpad is itself
  // outside the repository, so without it the last clause forbids the destination the first names.
  // The exception is unit 3's discovery: a clone under a ~170-character scratchpad exceeds MAX_PATH
  // on Windows whatever git's long-path setting says, and the fallback it took was an untracked dir INSIDE
  // the worktree, which a stray `git add -A` commits. TOOL-aProbedUnit-1 — the closing sentence is
  // mode-independent, and it reaches the SPEC writers, who write section 7 and are not children.
  scratch: scratch,
  'mode-line': attended ? renderHarnessPrompt('harness.unattended-build.ground-owner', {})
    : renderHarnessPrompt('harness.unattended-build.ground-silent', {}),
})

// ============================================================== STAGE 1 — SPEC
// TOOL-aStagedLane-3 — A FAN OVER GROUPS OF SLICES, not one agent holding every unit.
//
// WHY IT IS PERMITTED. The parallelism rule requires concurrency where disjointness is PROVEN, in
// three clauses. (1) The write sets are the spec file paths, one per unit, and they do not
// intersect. (2) No writer reads another's output and no spec is a contract input to a sibling.
// (3) No writer touches a shared mutable record — which needs BOTH the generator prohibition in
// each prompt AND the rule that writers AUTHOR and never COMMIT, since every writer is told to
// read BUILD-METHOD whole and M6 puts the specs in a commit. N writers committing
// would contend on one git index, which is the recorded experiment E4 that
// `TOOL-cBriefedPilot-21` ratified `parallelism route: none` on and `TOOL-cBriefedPilot-28`
// records as never actually run. Authoring-only keeps this stage clear of that verdict instead of
// contradicting it unremarked: the ONE commit is the commit stage's below, after the fan has
// returned, when no writer is left to contend with it (TOOL-aGraftedHelix-15). PER-UNIT DISPATCH is the caller's, one
// main-loop `Workflow` call for each unit of the roster this program returns, at most two at once and
// each of two in a worktree of its own, as the `start:` line names them.
//
// SLICES COME FROM THE CALLER, grouped by the declared `order` verb — this runtime has no
// filesystem and cannot derive a grouping. The caller's slice count bounds NOTHING, so the slices
// are re-split into at most `SPEC_WRITERS` groups: that bounds the agent TOTAL, which is the
// second of the two rules the charter insists are not one rule, and it is the receiver shape
// `check-verifier-fanout.js` can prove bounded.
//
// SO A WRITER HOLDS A GROUP, WHICH ABOVE THE CAP IS MORE THAN ONE SLICE. `chunk` splits by SIZE
// `ceil(N/K)`, so the group COUNT is at most K and is often less: at seven slices and a cap of five
// the size is two, giving FOUR groups of 2, 2, 2 and 1. The guarantee is the bound, not the
// equality — and the headline property is that a writer holds ITS OWN group's briefs and nothing
// outside it, never that it holds exactly one slice.
phase('Spec')
const SPEC_WRITERS = 6 // the cap `tier2-review.js` owns; this copy carries the same value
const sliceKeys = []
for (const u of ordered) {
  const k = Number.isInteger(u.order) ? String(u.order) : 'unordered'
  if (sliceKeys.indexOf(k) === -1) sliceKeys.push(k)
}
const slices = sliceKeys.map(function (k) {
  return ordered.filter(function (u) {
    return (Number.isInteger(u.order) ? String(u.order) : 'unordered') === k
  })
})
// gov:fixed-writers — the bounded receiver, judged against the agent limit and not the verify total:
// writers are no verify stage, and this stage runs as wide as the limit the owner sets (TOOL-dGroundRules-18).
// `chunk(x, Math.ceil(x.length / K))` with a resolvable K is the sanctioned spelling; the group COUNT is
// what stands still while the batch grows.
const specGroups = chunk(slices, Math.ceil(slices.length / SPEC_WRITERS)) // gov:fixed-writers
log('spec stage: ' + ordered.length + ' unit(s) in ' + slices.length + ' slice(s) -> ' +
    specGroups.length + ' writer(s), each holding only its own group')
// S7 — a unit with no `specBriefPath` falls back to the shared prompt, and SAYS SO. A silent
// fallback and a deliberate omission are otherwise indistinguishable, and a mistyped key would
// hand back the old behaviour with no signal at all.
for (const u of ordered) {
  if (!u.specBriefPath) log('spec stage: ' + u.id + ' has no specBriefPath — falling back to the shared prompt')
}
const specResults = await boundedParallel(
  specGroups.map(function (grp, gi) {
    return function () {
      const gUnits = [].concat.apply([], grp)
      const gRoster = renderRoster(gUnits, buildFolder, briefDir)
      const briefs = gUnits
        .filter(function (u) { return u.specBriefPath })
        .map(function (u) { return u.id + ' -> ' + u.specBriefPath })
      const closing = renderCloses(gUnits)
      // TOOL-dWellOiledMachine-8 S5 - a return kept under this group's label is its result, and spawns nothing.
      const writerLabel = renderAgentLabel(gUnits.map(function (u) { return u.id }).join(' '), 'spec-write')
      // TOOL-aOrientedCast-4 S2/S3 - typed by `roles.specWriter`, which leaves out the three spans the
      // spec-writer role carries. TOOL-dWellOiledMachine-969 - the text is the `spec-write` section, the briefs,
      // the closes and the closing orders its `rest`, joined on line breaks so a block not taken adds no line.
      const rest = ['']
      if (briefs.length) {
        rest.push(renderHarnessPrompt('harness.unattended-build.spec-briefs', { briefs: '  ' + briefs.join('\n  ') }), '')
      }
      if (closing) rest.push(renderHarnessPrompt('harness.unattended-build.spec-closes', { closes: closing }), '')
      // TOOL-aTrimmedWait-1 S3 - the --check-specs sentence is outside every `roles.specWriter` branch, so a typed
      // writer gets it too.
      rest.push(renderHarnessPrompt('harness.unattended-build.spec-each', {
        template: roles.specWriter ? '' : renderHarnessPrompt('harness.unattended-build.spec-template', {}),
        criteria: roles.specWriter ? '' : renderHarnessPrompt('harness.unattended-build.spec-criteria', {}),
        driver: DRIVER,
        slug: slug,
        ids: gUnits.map(function (u) { return u.id }).join(' '),
        repo: repo,
      }))
      const writerPrompt = renderHarnessPrompt('harness.unattended-build.spec-write', {
        ground: GROUND + ROLE_STAMP(roles.specWriter), roster: gRoster, rest: rest.join('\n') })
      const writerOpts = renderStageOpts('specWriter', {
        label: writerLabel,
        phase: 'Spec',
        schema: SPEC_SCHEMA,
      })
      // TOOL-dWellOiledMachine-74 S2/S3 - a return kept under this group's label AND this input is its result.
      const writerPrint = deriveInputPrint(writerPrompt, writerOpts)
      const keptWriter = readKeptReturn(a, writerLabel, writerPrint)
      if (keptWriter !== undefined) return Promise.resolve(keptWriter)
      return agent(writerPrompt, Object.assign({}, writerOpts, { label: renderKeptLabel(writerLabel, writerPrint) }))
    }
  }),
  SPEC_WRITERS,
)
// THE MERGE, and its refusal. A dead writer returns null and its units are REFUSED rather than
// dropped — `degradation-known-but-unreported` is the class where a stage computes its own losses
// and does not report them.
//
// AND AN ALL-DEAD FAN THROWS. The old guard was `if (!specced) throw` on a falsy return; a merged
// object is always truthy, so without this an entirely dead spec stage would present as a clean
// object with empty arrays and reach AUDIT and the hand-out on whatever specs already existed. That is
// the refusal this file spends six lines justifying, deleted by accident.
//
// TOOL-aGraftedHelix-33 S1, S2 - WHICH UNIT AN `authored` ENTRY DENOTES, whatever its spelling. Run
// `wf_dff1cb65-954`'s writers returned one id and three spec paths, and a merge matching ids alone
// committed one spec of four and handed out three empty `specPath`s with nothing refused.
// `deriveRepoPath` is the ONE fold of a path an agent or the caller spelled, `repoFold` reused for the
// prefix; it keeps case and every `..`, so the third arm can refuse a path that climbs.
const specFolder = buildFolder + 'spec/'
function deriveRepoPath(p) {
  if (typeof p !== 'string') return ''
  let s = p.trim()
  s = s.replace(/\\/g, '/') // the backslash fold
  s = s.replace(/^\/([A-Za-z])(?=\/|$)/, '$1:') // the MSYS drive fold
  if (s.toLowerCase().indexOf(repoFold + '/') === 0) s = s.slice(repoFold.length + 1)
  while (s.indexOf('./') === 0) s = s.slice(2)
  return s
}
// Three arms, the first match winning, and an arm matching two units resolves to none: the id; the
// folded caller `specPath`; a basename under `specFolder` in hygiene check 5's recording grammar written
// in terms of the unit's id - `<date>-spec-[<F>-]<rest>[-<tail>].md`. That grammar is copied into a
// second language here, and the commit stage's H1 agreement below turns its drift into a refusal.
function resolveSpecEntry(entry) {
  const id = typeof entry === 'string' ? entry.trim() : ''
  const byId = units.filter(function (u) { return id && u.id === id })
  if (byId.length) return byId.length === 1 ? byId[0] : null
  const p = deriveRepoPath(entry)
  if (!p) return null
  const byPath = units.filter(function (u) { return deriveRepoPath(u.specPath) === p }) // the second arm
  if (byPath.length) return byPath.length === 1 ? byPath[0] : null
  const m = /^[0-9]{4}-[0-9]{2}-[0-9]{2}-spec-(.+)\.md$/.exec(p.split('/').pop())
  if (!m || p.indexOf(specFolder) !== 0 || p.split('/').indexOf('..') !== -1) return null
  const byName = units.filter(function (u) {
    const uid = String(u.id)
    const dash = uid.indexOf('-')
    if (dash === -1) return false
    return [uid, uid.slice(dash + 1)].some(function (h) { // the family is optional
      return m[1] === h || (m[1].indexOf(h + '-') === 0 && /^[a-z0-9][a-z0-9-]*$/.test(m[1].slice(h.length + 1))) // so is the tail
    })
  })
  return byName.length === 1 ? byName[0] : null
}
const specced = { authored: [], alreadyPresent: [], refused: [], summary: '' }
const pathEntries = []
const unplaced = []
let liveWriters = 0
specResults.forEach(function (r, gi) {
  const gUnits = [].concat.apply([], specGroups[gi] || [])
  if (!r) {
    gUnits.forEach(function (u) { specced.refused.push(u.id) })
    specced.summary += 'group ' + gi + ' returned nothing; '
    return
  }
  liveWriters++
  ;['alreadyPresent', 'refused'].forEach(function (k) {
    if (Array.isArray(r[k])) specced[k] = specced[k].concat(r[k])
  })
  // TOOL-aGraftedHelix-33 S3 - `authored` is RESOLVED here, so every later reader of it reads unit ids:
  // `authoredIds`, the attended exemption `speccedNow` and `speccedCount`. It stays BENEATH the schema's
  // enum: the suite's doubles and a resumed run's replay reach this merge without the platform's
  // validation, the reason `tier2-review.js` gives for re-testing its own enums.
  ;(Array.isArray(r.authored) ? r.authored : []).forEach(function (entry) {
    const u = resolveSpecEntry(entry)
    if (!u) {
      unplaced.push('group ' + gi + ' authored ' + JSON.stringify(entry) + ' (folded ' +
        JSON.stringify(deriveRepoPath(entry)) + '), which names no roster unit by id and no unit\'s spec by path')
      return
    }
    if (u.id !== String(entry).trim()) {
      pathEntries.push({ id: u.id, entry: entry, path: deriveRepoPath(entry) })
      log('spec stage: group ' + gi + ' authored ' + JSON.stringify(entry) + ', resolved by path to ' + u.id)
    }
    if (specced.authored.indexOf(u.id) === -1) specced.authored.push(u.id)
  })
  specced.summary += 'group ' + gi + ': ' + (r.summary || '(no summary)') + '; '
})
if (unplaced.length) {
  throw new Error('unattended-build: ' + unplaced.join('; ') + '. Refusing before the commit stage: a spec ' +
    'no unit owns would be left uncommitted while the run reported it specced.' + resumeRemedy)
}
if (!specResults.length || liveWriters === 0) {
  throw new Error(
    'unattended-build: EVERY spec writer returned nothing (' + specGroups.length + ' group(s)), so ' +
      'no unit is known to have a design. That is a refusal and not an empty pass: continuing ' +
      'hand out a roster over a spec set nothing confirmed exists. A merged return is always ' +
      'truthy, so this is checked on the LIVE WRITER COUNT and not on the object.',
  )
}
if (liveWriters < specGroups.length) {
  log('spec stage: DEGRADED — ' + (specGroups.length - liveWriters) + ' of ' + specGroups.length +
      ' writer(s) returned nothing; their units are in `refused`')
}
const specRefused = Array.isArray(specced.refused) ? specced.refused : []
const speccedCount =
  (Array.isArray(specced.authored) ? specced.authored.length : 0) +
  (Array.isArray(specced.alreadyPresent) ? specced.alreadyPresent.length : 0)
if (specRefused.length) log('spec stage: ' + specRefused.length + ' unit(s) REFUSED — ' + specRefused.join(', '))

// ==================================== TOOL-aGraftedHelix-15 S1 — THE SPEC COMMIT, after the fan
// WHY HERE. The fan has fully returned, so this agent is the only writer, and one committer after a
// barrier keeps the reason `TOOL-aStagedLane-3` gave for author-never-commit: N writers contending on
// one git index. Before it, the AUDIT resolver below read `HEAD` for specs nothing had committed.
// WHEN. `authoredIds` is what the writers authored that `units` carries and `specRefused` does not.
// The stage runs when that is non-empty and the caller pinned no `subjects`, audit declared or not
// (the spec's F2): one rule for who commits. Pinned `subjects` mean the caller committed, and a stage
// there would turn the resume-with-`subjects` remedy into a replay of a cached failure.
// WHAT IT CANNOT VERIFY, said where a reader looks: this runtime has no filesystem, so `committed` and
// `sha` are the agent's claim. The cross-check is the resolver's own read at `HEAD` on the audit
// route, and `--dispatch`'s MISSING refusal off it.
// ONE test, the refused exclusion: the merge settled roster membership and duplicates (TOOL-aGraftedHelix-33 S3).
const authoredIds = specced.authored.filter(function (id) {
  return specRefused.indexOf(id) === -1
})
let specCommit = null
if (!authoredIds.length) {
  log('spec stage: no commit — the writers authored no unit of this roster')
} else if (Array.isArray(a.subjects)) {
  log('spec stage: no commit — the caller pinned `subjects`, so ' + authoredIds.join(', ') + ' is left to the caller to commit')
} else if (a.commitSpecs === false) {
  // TOOL-aLighterUnit-3 S3 - the specs ride the caller's records commit, which `nextAction` orders below.
  log('spec stage: no commit — the caller passed `commitSpecs: false`, so ' + authoredIds.join(', ') + ' is left to the caller to commit')
} else {
  // TOOL-aGraftedHelix-16 — THE GIT SEQUENCE IS ONE FENCED BLOCK, and the prose around it names each
  // line's PURPOSE without spelling a command of it a second time: the block is the one copy an agent
  // runs and the suite's real-git arm extracts and runs, so the two cannot diverge. `set -e` stops it
  // at the first failing step instead of committing past a failed render. THE RE-ADD after the render
  // is the fix: the generator rewrites every tracked spec's records region, so a spec staged before it
  // went into the commit as its pre-render blob and the resolver's `HEAD:` compare refused it. The
  // delta loop compares PATHS (TOOL-aGraftedHelix-21), so an authored spec, which the record holds, is
  // staged by the re-add alone. THE TWO LISTINGS are one command, `--untracked-files=all` both times:
  // plain porcelain collapses a wholly untracked directory to one `?? <dir>/` line the per-file record
  // never holds, and the loop staged another writer's directory whole. Comparing by path keeps a
  // recorded file whose status letters moved during the render (` M` to ` D`) out of the commit. THE
  // RECORD IS A SHELL VARIABLE and the agent's Bash tool keeps none between calls, so the block runs as
  // ONE invocation and tests `${rec+x}` twice, never by emptiness, since a clean tree's record is set
  // and empty: once before its first side effect, and once before the loop, where a refusal names the
  // cleanup the staged specs and rendered views leave owed. THE INPUT CHECK
  // refuses before anything is staged when a generator input carries an unstaged change, because the
  // generator reads tracked bytes off the DISK and would render views the commit does not hold
  // (`TOOL-dMendedRecall-2` rev-3 S3's rule); `-B` keeps its bytecode out of the delta (its rev-2 S2).
  // `<attribution trailer>` is a placeholder because the charter's trailer is the agent's to know.
  // The loop's membership test sits in its own `if`: a no-match `grep` in a command substitution
  // would end the block under `set -e` on a call with no foreign change.
  // TOOL-aGraftedHelix-32 S1 - THE COMMIT NAMES ITS OWN PATHS: the specs and the `delta` the loop staged.
  // A pathless commit took the WHOLE index, so an entry staged before the block, the run's own RUN.md
  // that the driver's verbs leave staged among them, rode a `Pass: none` commit no pass check grades.
  // The loop reads its listing through process substitution, never a pipe, so `delta` outlives it.
  // TOOL-dWellOiledMachine-969 - the block is the fenced run of the `commit` section, so its value lines land after
  // the fence and never inside it (spec 968 R3). TOOL-aTrimmedWait-1 S3 - step 1's --check-specs sits before the
  // block, which stays untouched: the block's real-git suite arm runs it in a fixture holding no driver.
  // TOOL-aOrientedCast-4 S3 - the committer has no role span: only the stamp moves.
  const commitPrompt = renderHarnessPrompt('harness.unattended-build.commit', {
    ground: GROUND + ROLE_STAMP(roles.committer),
    authored: authoredIds.join(', '),
    repo: repo,
    'spec-folder': specFolder,
    driver: DRIVER,
    slug: slug,
    ids: authoredIds.join(' '),
    checklist: SPEC_COMMIT_CHECKLIST,
  })
  const commitOpts = renderStageOpts('committer', { label: renderAgentLabel('specs', 'commit'), phase: 'Spec', schema: SPEC_COMMIT_SCHEMA })
  // TOOL-dWellOiledMachine-8 S5 - a return kept under the committer's label is its result;
  // TOOL-dWellOiledMachine-74 S2/S3 - and under this input's print.
  const commitPrint = deriveInputPrint(commitPrompt, commitOpts)
  const keptCommit = readKeptReturn(a, commitOpts.label, commitPrint)
  const sc = keptCommit !== undefined ? keptCommit : await agent(
    commitPrompt, Object.assign({}, commitOpts, { label: renderKeptLabel(commitOpts.label, commitPrint) }))
  // S3 — FIVE REFUSALS, in the order the spec's table states, each before the resolver can spawn and
  // each ending in the one remedy. Nothing past this line can verify the commit, so a return that
  // does not read as one is refused by name rather than trusted.
  // TOOL-aGraftedHelix-33 S4 - each returned path is FOLDED once, here, so the outside test, the fill
  // and the log all read the one repo-relative spelling `deriveRepoPath` gives.
  const committedSpecs = (sc && Array.isArray(sc.specs) ? sc.specs : []).map(function (s) {
    return s && typeof s === 'object' ? Object.assign({}, s, { path: deriveRepoPath(s.path) }) : s
  })
  // A unit placed by PATH must have committed THAT file: the agent finds an id's spec by its H1, the
  // key `gen_build_index.py` reads, so a basename route the H1 disagrees with refuses and never places
  // a file the H1 does not define.
  const strayed = pathEntries.filter(function (pe) {
    const row = committedSpecs.find(function (s) { return s && s.id === pe.id })
    return authoredIds.indexOf(pe.id) !== -1 && row && row.path !== pe.path
  })
  let refusal = ''
  if (!sc) {
    refusal = 'the spec commit stage returned nothing, so the authored specs (' + authoredIds.join(', ') + ') are on disk and uncommitted'
  } else if (sc.committed !== true) {
    refusal = 'the spec commit stage did not commit: ' + JSON.stringify(sc.why)
  } else if (!/^[0-9a-f]{40}$/.test(String(sc.sha))) {
    refusal = 'the spec commit stage returned `sha` ' + JSON.stringify(sc.sha) + ', which is not a full 40-hex object name'
  } else {
    const unnamed = authoredIds.filter(function (id) {
      return !committedSpecs.some(function (s) { return s && s.id === id })
    })
    const outside = committedSpecs.filter(function (s) {
      return !s || typeof s.path !== 'string' || s.path.indexOf(specFolder) !== 0 || s.path.split('/').indexOf('..') !== -1
    })
    if (unnamed.length) {
      refusal = 'the spec commit stage named no committed spec for ' + unnamed.join(', ')
    } else if (outside.length) {
      refusal = 'the spec commit stage named a path outside `' + specFolder + '`: ' +
        outside.map(function (s) { return (s && s.id) + ' at ' + JSON.stringify(s && s.path) }).join('; ')
    } else if (strayed.length) {
      refusal = strayed.map(function (pe) {
        const row = committedSpecs.find(function (s) { return s && s.id === pe.id })
        return 'a writer named ' + pe.id + ' by ' + JSON.stringify(pe.entry) + ' (folded ' + JSON.stringify(pe.path) +
          '), but the spec whose H1 defines ' + pe.id + ' was committed at ' + JSON.stringify(row.path) + ' in ' + sc.sha
      }).join('; ')
    }
  }
  if (refusal) {
    throw new Error('unattended-build: ' + refusal + '. Refusing before any audit or hand-out reads a spec ' +
      'nothing is known to have committed.' + resumeRemedy)
  }
  specCommit = { sha: sc.sha, checklist: typeof sc.checklist === 'string' && sc.checklist.trim() ? sc.checklist : '' }
  log('spec stage: committed ' + committedSpecs.length + ' spec(s) at ' + sc.sha)
  // TOOL-aGraftedHelix-35 S4 - the audit-OFF hand-out carries this checklist whole, so an unpinned one is
  // said out loud; on the audit route the union leaves its block out and the resolver warns instead.
  if (!specAudit && !auditBase) {
    log('WARNING: the spec commit\'s checklist reads invariants at its parent — no pinned `base` was passed, ' +
      'so an invariant this build added in an earlier pass can stand as by design in `specCommit.checklist`')
  }
  // S2 — THE PATH FILL. `--plan <slug> --paths` prints an empty path for a spec nothing has committed,
  // so a unit the writers just authored arrives with none; the committed path is written onto it here,
  // and `auditUnits` and `buildUnits` both filter `ordered` after this line, so the resolver's roster
  // and the hand-out's read it. A caller path that differs loses, because the committed one is the file
  // history holds, and the log names both.
  // TOOL-aGraftedHelix-33 S5 - the caller's path is folded for the COMPARE only: an absolute spelling
  // of the committed file is rewritten without being called a difference.
  for (const s of committedSpecs) {
    const u = ordered.find(function (x) { return x.id === s.id })
    if (!u || u.specPath === s.path) continue
    const differs = deriveRepoPath(u.specPath) !== s.path
    log('spec stage: ' + u.id + ' specPath ' + (u.specPath
      ? u.specPath + ' -> ' + s.path + (differs ? ' — the caller\'s path differs, and the committed one wins' : '')
      : '-> ' + s.path))
    u.specPath = s.path
  }
}

// ================================================ STAGE 2 — AUDIT, and the gate on its verdict
// ONE ROUND HERE, THE LOOP IN THE CALLER — see the header for why that split is forced.
//
// THE BLOCKER COUNT COMES FROM THE SYNTHESIS RETURN, which is the only site in `tier2-review.js`
// that yields an INTEGER. Its other returns yield `blockers: null` BY DESIGN — null, never 0, so a
// stated absence cannot be read as a clean bill — and `unattended.sh` emits CONVERGED only on a
// count of 0 while refusing a non-integer. Which of those null returns is a clean RESULT and which
// a degraded run is decided below on the callee's own `lensesDead` and `unverified` fields, never
// by reading the null as 0.
phase('Audit')
// THE STAGE IS OPT-IN, AND OFF IS LOUD (TOOL-aBlindedTrial-3). The phase still opens, because a phase
// that silently vanished would be indistinguishable from a harness that forgot it; what it does with
// the audit off is announce that, once, and then every `specAudit &&` guard below keeps the resolver,
// the sub-workflow, the adapter's refusals, the round record and the disposal agent from running. The
// counts they would have produced are stated NULLS on the return, never zeros: nothing was counted.
if (!specAudit) {
  log('audit stage: OFF by declaration — no spec-audit: key on the build README (TOOL-aBlindedTrial-6); ' +
    'the roster is handed out on SPEC completion. No sub-workflow is awaited, no round is recorded, and ' +
    'the verdict below reads NOT-OWED rather than a clean bill nothing earned.')
}
// TOOL-dIndexedDesign-16 S8 - THE COVERAGE READING. A declared audit reads coverage beside its lenses under any value
// but `off`; with none declared, `every-exit` owes one coverage-only review, pinned by the resolver below as an audit
// is. The callee reads carried clauses under preset unit-spec alone, so an audit on another preset runs without it.
const coverageSemantic = a.coverageSemantic === undefined ? 'off' : a.coverageSemantic
if (a.coverageSemantic === undefined)
  log('coverage: off — no `coverageSemantic` was passed, so no coverage reading runs; pass the value the driver\'s preflight prints as design.coverage.semantic')
const auditCoverage = specAudit && coverageSemantic !== 'off' && (a.preset === undefined || a.preset === 'unit-spec')
if (specAudit && coverageSemantic !== 'off' && !auditCoverage)
  log('WARNING: coverage ' + coverageSemantic + ' — the audit runs preset ' + a.preset + ', whose subjects carry no clause lines, so it reads no coverage')
const coverageOwed = !specAudit && coverageSemantic === 'every-exit' && ordered.some(function (u) {
  return authoredIds.indexOf(u.id) !== -1 || typeof u.planState !== 'string' || !checkPlanDone(u.planState)
})
// A review is pinned at a blob history holds, and under `commitSpecs: false` the caller commits after this returns.
const coverageHeld = coverageOwed && a.commitSpecs === false && authoredIds.length > 0
const coverageReads = coverageOwed && !coverageHeld
if (coverageHeld)
  log('WARNING: coverage every-exit — ' + authoredIds.join(', ') + ' is left to the caller to commit, so no blob pins it and the coverage reading is owed after that commit')
// What the resolver and the pin checks below serve: an audit, or that one coverage-only review.
const reviewsSpecs = specAudit || coverageReads
// ============================ TOOL-dRatifiedSeam-1 S1 — THE SPAWN MOVED TO WHERE THE TOOL IS ====
// WHAT WAS WRONG. This stage used to spawn an AGENT whose prompt said: run the shipped harness as
// a Workflow, with `scriptPath: tools/workflows/tier2-review.js`. That agent is a SIDECHAIN agent,
// and a sidechain holds neither `Workflow` nor `Agent` — the capability is ABSENT, not policed, as
// the review protocol states and as the stage agent proved by searching the deferred registry three
// times, refusing to fabricate a verdict, and writing nothing. It was right on every count. The
// stage could never complete, so BUILD was unreachable through this harness and the
// `passes-harnessed` directive named a route that did not run.
//
// THE FIX IS NOT A BETTER PROMPT. No wording gives an agent a tool it does not hold. But THIS FILE
// is a workflow script, and the script runtime provides `workflow({scriptPath}, args)` for running
// another workflow inline as a sub-step. So the spawn does not need to leave the harness — it needs
// to stop being delegated to something that cannot perform it. Nesting is a DEPTH limit and not a
// ration one caller uses up: a parent may make several sequential nested calls at the same depth.
// The evidence is `wf_9b984206-816`, whose three sequential `await workflow()` calls all returned —
// CARRIED from an earlier pass and NOT re-run here, which is said rather than asserted as measured.
// Under the roster hand-out the point is close to moot, since each unit is dispatched by the caller
// at depth zero; which is exactly why a stale sentence about it would sit unread until it misled
// somebody.
//
// FIRST CALLER IN THE REPO. `grep -rnE '\bworkflow\(' tools/workflows/*.js` returned nothing before
// this line, which is why S4 OBSERVES the route end to end rather than asserting it.
//
// THE SPLIT IS FORCED, NOT CHOSEN, and measuring it is what produced this shape. `tier2-review.js`
// REFUSES a spec-audit whose `subjects` is not a non-empty array of `{path, blob, id, rev}` with a
// 7-40 hex blob per subject. A workflow script has no filesystem and no git, so it cannot resolve a blob;
// an agent can. So the agent does what only an agent can — read the tree and pin each spec at its
// blob — and the SCRIPT does what only the script can, which is hold `Workflow`. The old code gave
// the agent BOTH jobs, and the second one is the one it could not do.
//
// A CALLER-SUPPLIED SET WINS. `--plan` already knows the spec set, so a caller that pinned the
// blobs itself is authoritative and the resolver stage is skipped rather than run for a second
// opinion about the same files.
//
// THE RESOLVER PINS AT A BLOB AND THE LENSES READ THE TREE (TOOL-aWokenSentinel-15). Round 2 of
// this build's own spec audit pinned two specs at `git rev-parse HEAD:<path>` while the working
// tree held uncommitted folds of both, and every lens read the tree: a disposition recorded against
// a pin nobody could open. So the resolver returns each subject's committed `blob` AND its
// working-tree hash from `git hash-object <path>`, and the script REFUSES to dispatch a lens while
// any subject differs between the two, naming every such path with both hashes and the one remedy,
// which is to commit the fold and re-invoke. WHAT THAT DOES NOT PROVE: that the committed blob is
// the text the lenses read is a property of a clean tree AT DISPATCH TIME, and a fold written by a
// concurrent session after the check passes is outside it — a workflow script has no filesystem
// and cannot watch the file between the check and the read. A caller-supplied set never enters
// the branch and carries no `tree`, so the compare cannot read it; `badSubject` below grades both.
let subjects = Array.isArray(a.subjects) ? a.subjects : null
// THE SPEC AUDIT GETS A CHECKLIST (TOOL-aEvidencedLens-5 S3, which TOOL-aGraftedHelix-3 S9 built in
// parallel and merged into this one mechanism). The resolver already runs git per spec, so it also
// runs the bug-class checker over the paths the specs' `### Files touched` sub-heads name, and the
// stage forwards its stdout as the audit's `checklist`: the classes, and the by-design block the review
// harness cuts out of it. The Files-touched paths and never a tool root, because `--for-paths` over a
// whole kit selects most of the catalogue (TOOL-aWeighedCompass-14). A caller's `checklist` wins, as a
// caller's `subjects` does (aGraftedHelix-3 S9), under the same `- ` item rule as the resolver's.
// WHAT THIS DOES NOT CHECK: that the agent ran the command it was told to or returned its stdout
// unaltered; the harness's head-count refusal catches a truncated block.
let checklist = null
let checklistFrom = null
let checklistWhy = 'a caller-pinned `subjects` skipped the resolver, so no resolver ran to produce one'
if (typeof a.checklist === 'string') {
  if (/^- /m.test(a.checklist)) { checklist = a.checklist; checklistFrom = 'the caller\'s checklist argument' }
  else checklistWhy = 'the caller\'s `checklist` carries no line starting `- `, so no bug class selected'
}
// SCOPED AFTER A DISPOSAL. With `auditIds` the resolver sees only the promoted units, so the audit
// reads the specs no spec-audit record names yet and not the whole set a terminal round already
// closed; the subject key above is what lets the driver accept that round at all.
const auditUnits = auditIds.length
  ? ordered.filter(function (u) { return auditIds.indexOf(u.id) !== -1 })
  : ordered
if (reviewsSpecs && !subjects) {
  // LOGGED HERE, where the scoping is APPLIED, and not beside the filter above: the line used to fire
  // on `auditIds.length` alone and asserted a scoping a supplied `subjects` had bypassed. The pair is
  // refused at the args block now, so this branch is the only one `auditIds` can reach.
  if (auditIds.length) log('audit round ' + roundNo + ': scoped to ' + auditIds.length + ' promoted unit(s) — ' + auditIds.join(', ') + ' · subject ' + subject)
  // TOOL-aGraftedHelix-15 S4 — TWO REFUSALS BEFORE THE RESOLVER SPAWNS. An audit set the writers
  // refused whole leaves `liveWriters` above zero, so the all-dead throw never fired and the resolver
  // returned nothing to pin. And a unit with no `specPath` the writers did not refuse was audited by
  // nobody, silently: the resolver's prompt skips a pathless unit. After the fill above such a unit can
  // only be one the writers counted `alreadyPresent` with no path from the caller, which is what a
  // `units` copied from `--plan <slug> --paths` while its spec was MISSING carries, and what a fresh
  // re-invoke after a hand commit meets, since no commit stage then runs and nothing fills the path.
  const unrefusedAudit = auditUnits.filter(function (u) { return specRefused.indexOf(u.id) === -1 })
  if (!unrefusedAudit.length) {
    throw new Error(
      'unattended-build: the SPEC writers refused every audit unit (' + auditUnits.map(function (u) { return u.id }).join(', ') +
        '; ' + specced.summary.trim() + '), so no spec is left to pin at round ' + roundNo + '. Spec them, then ' +
        're-invoke.' + resumeRemedy,
    )
  }
  const pathless = unrefusedAudit.filter(function (u) { return !u.specPath }).map(function (u) { return u.id })
  if (pathless.length) {
    throw new Error(
      'unattended-build: audit unit(s) ' + pathless.join(', ') + ' carry no `specPath`, and the resolver ' +
        'skips a unit with no path, so nobody would audit them. `units` was copied from `' + DRIVER +
        ' --plan ' + slug + ' --paths` while the spec was MISSING, which prints an empty path; re-read it ' +
        'now the spec is committed.' + resumeRemedy,
    )
  }
  const res = await runWithRetries(
    renderHarnessPrompt('harness.unattended-build.subjects', { ground: GROUND, roster: renderRoster(auditUnits, buildFolder, briefDir),
      rest: ['', renderHarnessPrompt('harness.unattended-build.subjects-rest', { repo: repo,
        checklist: AUDIT_CHECKLIST + (auditBase ? ' --base ' + auditBase : '') })].join('\n') }),
    { label: renderAgentLabel('audit round ' + roundNo, 'subjects'), phase: 'Audit', schema: SUBJECTS_SCHEMA },
  )
  subjects = (res && Array.isArray(res.subjects)) ? res.subjects : []
  // S3/S8 - a checklist reaches the callee only when it carries a `- ` item, which is what its
  // `parseChecklist` refuses otherwise; every other outcome is announced, never passed as ''. A
  // caller's usable `checklist` already won above, so the resolver's is read only in its absence.
  if (checklist === null) {
    if (res && typeof res.checklist === 'string' && /^- /m.test(res.checklist)) {
      checklist = res.checklist
      checklistFrom = '--for-paths over ' + (Array.isArray(res.checklistPaths) ? res.checklistPaths.length : 0) + ' path(s)' +
        (auditBase ? ' at base ' + auditBase.slice(0, 12) : '')
      // The one route on which the audit's by-design block is the stdout of the command this stage ran,
      // and a declared audit with no pinned base never reaches it (S3's refusal above).
    } else checklistWhy = res && typeof res.checklist === 'string' && res.checklist.trim()
      ? 'no bug class selected'
      : (res && typeof res.checklistError === 'string' && res.checklistError) || 'the resolver returned neither `checklist` nor `checklistError`'
  }
  // THE PRE-FLIGHT, INSIDE THE BRANCH so a supplied `{path, blob}` set never reads as dirty. The
  // field refusal comes first and is distinct from the dirty verdict: the suite's runner evaluates
  // no schema, so a resolver that omits `tree` or abbreviates a side is refused NAMING THE FIELD,
  // never read as a dirty tree with a remedy that is false for a clean one.
  const badResolved = subjects.findIndex(function (s) {
    return !s || !/^[0-9a-f]{40}$/.test(String(s.blob || '')) || !/^[0-9a-f]{40}$/.test(String(s.tree || ''))
  })
  if (badResolved !== -1) {
    throw new Error(
      'unattended-build: resolved subject ' + badResolved + ' does not carry a 40-hex blob and a 40-hex tree: ' +
        JSON.stringify(subjects[badResolved]) + '. The resolver returns both full object names or the ' +
        'pre-flight cannot compare them.',
    )
  }
  // S4 — A SPEC ON DISK AND NOT AT HEAD REFUSES, a partial set included: auditing the resolved half
  // and rostering the rest unaudited is the gap the clean-round `owed` filter names on its own path.
  // Read as a non-empty array and never defaulted, because an entry read as an empty set is the
  // bare empty-subject refusal this unit exists to replace with a named one.
  const notAtHead = res && Array.isArray(res.notAtHead) ? res.notAtHead : []
  if (notAtHead.length) {
    throw new Error(
      'unattended-build: ' + notAtHead.length + ' spec(s) exist on disk and not at HEAD, so no blob pins them: ' +
        notAtHead.map(function (e) { return e && e.path ? e.path : JSON.stringify(e) }).join(', ') +
        '. Commit them; an audit is pinned at bytes history holds.' + resumeRemedy,
    )
  }
  const dirty = subjects.filter(function (s) { return s.tree !== s.blob })
  if (dirty.length) {
    throw new Error(
      'unattended-build: ' + dirty.length + ' subject(s) differ between HEAD and the working tree, so a lens ' +
        'would read text the pin does not name: ' +
        dirty.map(function (s) { return s.path + ' HEAD ' + s.blob + ' tree ' + s.tree }).join('; ') +
        '. Commit the fold; an audit is pinned at bytes history holds.' + resumeRemedy,
    )
  }
  // TOOL-dTrueNorth-5 S2 - the PIN, refused by name for the reason the fields above are: the suite's
  // runner evaluates no schema, so a resolver that omits `rev` must not read as a pinned subject.
  const unrevved = subjects.findIndex(function (s) { return !Number.isInteger(s.rev) || s.rev < 1 })
  if (unrevved !== -1) {
    throw new Error(
      'unattended-build: resolved subject ' + unrevved + ' does not carry `rev`, the integer N of the rev-N its ' +
        'spec\'s status header carries at HEAD: ' + JSON.stringify(subjects[unrevved]) + '. The spec-audit ' +
        'record pins each spec at that revision, and a revision past the pin reads as unaudited.',
    )
  }
  // TOOL-dTrueNorth-5 S2 - each subject leaves as `{path, blob, id, rev}`, the shape `tier2-review.js`
  // pins its binding line from. The `id` is the ROSTER's, the unit whose `specPath` is the subject's
  // path, never the agent's; a subject no unit's path matches is refused by name, because a pin with
  // no id is a record that binds nothing.
  const unmatched = subjects.filter(function (s) {
    return !ordered.some(function (u) { return u.specPath === s.path })
  }).map(function (s) { return s.path })
  if (unmatched.length) {
    throw new Error(
      'unattended-build: the resolver returned ' + unmatched.length + ' subject(s) whose path no unit\'s ' +
        '`specPath` matches, so no id can pin them: ' + unmatched.join(', ') + '. A pin with no id binds ' +
        'nothing.' + resumeRemedy,
    )
  }
  subjects = subjects.map(function (s) {
    const u = ordered.find(function (x) { return x.specPath === s.path })
    return { path: s.path, blob: s.blob, id: u.id, rev: s.rev }
  })
}
// REFUSED HERE RATHER THAN DOWNSTREAM. `tier2-review.js` would refuse an empty set too, but its
// message is about its own arguments; this one can say which stage failed to produce them, which is
// the difference between a diagnosable refusal and a puzzling one.
if (reviewsSpecs && !subjects.length) {
  throw new Error(
    'unattended-build: no spec subjects could be pinned at round ' + roundNo + '. A spec-audit over ' +
      'an empty subject set would grade nothing and report it as a clean round, which is the exact ' +
      'shape this stage exists to prevent. ' +
      // S4 — THE CAUSE IT CAN NOW STATE. Past the pathless, all-refused and `notAtHead` refusals, a
      // resolver that pinned nothing was handed only unrefused units that carried a path, none of
      // which resolved at HEAD or exists on disk; a caller's empty `subjects` is the one other way here.
      (Array.isArray(a.subjects)
        ? 'The caller passed an empty `subjects`.'
        : 'Every audit unit the writers did not refuse carried a spec path, and none resolved at HEAD or ' +
          'exists on disk, so the paths in `units` are wrong: re-read them from `' + DRIVER + ' --plan ' +
          slug + ' --paths`.') +
      resumeRemedy,
  )
}
const badSubject = !reviewsSpecs ? -1 : subjects.findIndex(function (s) {
  return !s || typeof s.path !== 'string' || !s.path || !/^[0-9a-f]{7,40}$/.test(String(s.blob || ''))
})
if (badSubject !== -1) {
  throw new Error(
    'unattended-build: subject ' + badSubject + ' is not a {path, blob} with a 7-40 hex blob: ' +
      JSON.stringify(subjects[badSubject]) + '. An unpinned subject is an audit of whatever the ' +
      'file happens to say when the lens reads it, which is not a review of anything in particular.',
  )
}
// TOOL-dTrueNorth-5 S2 - the pin fields, under the grammar `tier2-review.js` refuses them by, so a
// caller-supplied set is refused here, naming the field and the stage, before the callee is spawned.
// A unit id; its slug is the slug grammar's class, rendered as `[a-z][A-Za-z]{2,}|[a-z]([A-Z][a-z]+){1,3}` (TOOL-dTotalRecall-5 S5).
const UNIT_ID = /^[A-Z]+-([a-z][A-Za-z]{2,}|[a-z]([A-Z][a-z]+){1,3})-[0-9]+$/
const unpinned = !reviewsSpecs ? null : subjects.reduce(function (hit, s, i) {
  if (hit) return hit
  if (typeof s.id !== 'string' || !UNIT_ID.test(s.id)) return { i: i, field: 'id', got: s.id }
  if (!Number.isInteger(s.rev) || s.rev < 1) return { i: i, field: 'rev', got: s.rev }
  return null
}, null)
if (unpinned) {
  throw new Error(
    'unattended-build: subject ' + unpinned.i + '\'s `' + unpinned.field + '` is not ' +
      (unpinned.field === 'id' ? 'a unit id of the form FAMILY-slug-N' : 'an integer revision of 1 or more') +
      ': got ' + JSON.stringify(unpinned.got) + '. A spec-audit subject is {path, blob, id, rev}, and the ' +
      'record pins `<id>@rev-<rev>` so a revision past it reads as unaudited.',
  )
}

// TOOL-aEvidencedLens-5 - what the audit's lenses are primed with. Each input this stage could not
// produce is ANNOUNCED and left out, never passed empty (S8).
const subjectPaths = reviewsSpecs ? subjects.map(function (s) { return s.path }) : []
// S5 - a fold re-invoke hands each subject the blob the previous round pinned; one already carrying a
// `prevBlob` keeps it.
const prevSubjects = Array.isArray(a.prevSubjects) ? a.prevSubjects : []
if (specAudit) {
  subjects = subjects.map(function (s) {
    if (s.prevBlob !== undefined) return s
    const prev = prevSubjects.find(function (p) { return p.path === s.path })
    return prev ? Object.assign({}, s, { prevBlob: prev.blob }) : s
  })
}
const priorFindings = Array.isArray(a.priorFindings) ? a.priorFindings : null
if (specAudit && calleeRound > 1) {
  const anyPrev = subjects.some(function (s) { return s.prevBlob !== undefined })
  if (!anyPrev && !priorFindings) {
    log('WARNING: a degraded fold review at callee round ' + calleeRound + ': no `prevSubjects` and no `priorFindings`, ' +
      'so nothing names the text the previous round\'s fixes introduced and every subject is reviewed whole')
  } else if (!anyPrev) {
    log('WARNING: fold re-invoke with no `prevSubjects` matching a subject, so the callee runs a whole-file review of each subject')
  } else if (!priorFindings) {
    log('WARNING: fold re-invoke with no `priorFindings`, so the callee runs with no prior findings to check the fixes against')
  }
}
// S1 - the two documents to read first; the mandate directory is `briefDir`, never re-spelled.
const auditContext = 'Build ' + slug + ': read memory/builds/' + slug + '/README.md and the run mandate under ' + briefDir +
  '/ (the file whose name carries run-mandate; under a run with no prompt the README is the mandate) FIRST - ' +
  'they state what the build is for.'
// S2 - the spec format first, then every non-empty sibling spec path not under audit this round, once,
// in roster order. Non-empty BEFORE the subject exclusion: a spec the spec stage just authored carries ''
// wherever the commit stage did not run to fill its path.
const auditSpecs = ['memory/TEMPLATE-SPEC.md']
for (const u of ordered) {
  if (typeof u.specPath === 'string' && u.specPath && subjectPaths.indexOf(u.specPath) === -1 &&
      auditSpecs.indexOf(u.specPath) === -1) auditSpecs.push(u.specPath)
}
// TOOL-aGraftedHelix-15 S10 — THE SPEC COMMIT'S CHECKLIST REACHES THE AUDIT, the review that reads what the
// writers committed. Merged after the caller's or the resolver's, never appended (`renderChecklistUnion` says why),
// and held to the same `- ` item rule: a union with no item is not passed, and the absence says so.
// TOOL-aGraftedHelix-35 - its ITEMS join the audit and its by-design block is left out, so the audit's
// block is the first input's alone; the `checklist from` line says so and names where it was read.
// Off the audit route the hand-out carries it instead, as `specCommit`, block and all.
if (specAudit && specCommit && specCommit.checklist) {
  const commitFrom = 'the spec commit ' + specCommit.sha.slice(0, 12) +
    (auditBase ? '\'s --for-paths at base ' + auditBase.slice(0, 12) : '\'s --for-diff') +
    ' (its by-design block left out)'
  const merged = renderChecklistUnion(checklist || '',
    'the spec commit ' + specCommit.sha + ' — ' + SPEC_COMMIT_CHECKLIST, specCommit.checklist)
  if (/^- /m.test(merged)) {
    checklistFrom = (checklist !== null ? checklistFrom + ', merged with ' : '') + commitFrom
    checklist = merged
  } else checklistWhy += '; ' + commitFrom + ' selected no bug class either'
}
// The checklist line is said ONCE per audited round, either way: a missing checklist is a lens set
// sweeping none of the project's recurring classes, which must never read like one that swept them.
if (specAudit) {
  if (checklist !== null) log('audit round ' + roundNo + ': checklist from ' + checklistFrom)
  else log('WARNING: no `checklist` for the audit: ' + checklistWhy)
}

// `null` WITH THE AUDIT OFF, and null is the right word: the adapter below reads `auRaw` as the callee's
// return, and the callee was never called. Every check it runs is guarded on `specAudit`, so a null
// here is never mistaken for the dead sub-workflow the first guard refuses.
const auRaw = !specAudit ? null : await workflow(
  { scriptPath: 'tools/workflows/tier2-review.js' },
  {
    kind: 'spec-audit',
    repo: repo,
    // THE CALLEE'S ROUND IS THE SUBJECT'S, NOT THE INVOCATION'S (closing review round 2, cluster E).
    // `tier2-review.js` primes every lens as a FOLD review at any round above 1 and labels its report
    // with it, and under the kit default every promoted-spec audit lands at an invocation round of 2
    // or more — over a spec nobody has reviewed. 1 for a fresh generation, N for its Nth fold;
    // `roundNo` stays the harness's own label.
    round: calleeRound,
    reviewDir: reviewDir,
    scratch: scratch,
    subjects: subjects,
    // TOOL-dFoldedAudit-15 S8 - the callee asks for an address only under this, so an undeclared audit
    // keeps today's synthesis. No key when none.
    ...(disposalDeclared ? { disposal: a.disposal } : {}),
    // TOOL-dIndexedDesign-16 S8 - the coverage stage beside the lenses; no key where it is not read.
    ...(auditCoverage ? { coverage: 'with' } : {}),
    // TOOL-aMendedFleet-111 S7 - `none`, so every judge writes its lens or verify file and the
    // deferred `next` below, which promises the re-run reuses them, is true. The callee's absent
    // default is Plan, under which no judge writes one and a re-run dispatches every judge again.
    // With an audit role forwarded below that promise no longer holds, and `next` reads `durable`.
    workerType: 'none',
    // TOOL-aOrientedCast-4 S13 - the audit's review keys, under the review harness's precedence: a
    // stage a role names spawns as that type, and `none` above governs only a judge stage none names.
    ...(auditRoles ? { roles: auditRoles } : {}),
    // TOOL-aOrientedCast-10 S7 - and their levels, as the review call's `efforts`; no key when none.
    ...(auditEfforts ? { efforts: auditEfforts } : {}),
    // TOOL-dBoundRoles-5 S6 - and the re-run count beside them; no key when the caller passed none.
    ...(a.retries !== undefined ? { retries: retries } : {}),
    context: auditContext,
    specs: auditSpecs,
    ...(checklist !== null ? { checklist: checklist } : {}),
    ...(priorFindings ? { priorFindings: priorFindings } : {}),
    // TOOL-dFairHearing-3 S10 - the caller's swap and lens literal, as `review_pin.py` printed them,
    // forwarded unchanged and UNCHECKED: the callee refuses both at its argument boundary, once. No key
    // when the caller passed none, so every existing call keeps its arguments.
    ...(a.optIn !== undefined ? { optIn: a.optIn } : {}),
    ...(a.preset !== undefined ? { preset: a.preset } : {}),
    // TOOL-dFairHearing-9 S5 - the caller's lens notes, forwarded the same way: the callee holds the
    // literal's keys and derives the run's notes, so this harness neither checks nor rewrites them.
    ...(a.lensNotes !== undefined ? { lensNotes: a.lensNotes } : {}),
    // TOOL-dFairHearing-43 S3 - the pin's other keys and `fixJudge`, forwarded the same way, so a pinned key
    // never runs the audit at the callee's default.
    ...(a.twin !== undefined ? { twin: a.twin } : {}),
    ...(a.unclassed !== undefined ? { unclassed: a.unclassed } : {}),
    // TOOL-dDeclaredLoop-20 S3 - the trigger's cause, forwarded the same way: the callee records it as the
    // review-shape line's `trigger=` and refuses a value outside its set.
    ...(a.trigger !== undefined ? { trigger: a.trigger } : {}),
    ...(a.fixJudge !== undefined ? { fixJudge: a.fixJudge } : {}),
    ...(a.walk !== undefined ? { walk: a.walk } : {}),
  },
)

// ===================== THE ADAPTER, REBUILT AGAINST THE CALLEE'S ACTUAL CONTRACT =============
// MY FIRST CUT READ `auRaw.verdict` AND `tier2-review.js` HAS NEVER RETURNED ONE. Its four returns
// yield `{blockers, report, highs, note, precision, confirmed, refuted, …}`; the only `verdict` in
// that file is per-FINDING. So the check below fired on every real invocation and the stage still
// could not complete — the failure had merely moved from an agent that refuses to a script that
// throws. The 28 suite arms were green because the test double returned a `verdict` and a
// `reportPath` I had invented, which is the fixture grading the fixture.
//
// WHO OWNS THE VERDICT VOCABULARY. `CONVERGING|CONVERGED|NON-CONVERGENT|CEILING|BOUNDED` is produced by
// `unattended.sh`'s `review_state()` from the PRIOR round's counts, because convergence is a property of
// the sequence and not of this round. `tier2-review.js` now computes the same rule as its return's
// `roundState` from the `priorCounts` a caller passes, held equal to `review_state()` by the parity arm in
// `tier2-review.test.sh` (TOOL-dFairHearing-17); this harness passes none, so an unattended run's rounds are
// still recorded through the driver, which owns the token here. The old prompt ran the driver's
// `--review` and returned its token; that call was deleted with the agent and nothing replaced it,
// so no round was recorded either and the DoD leg that reads the last round found none.
//
// So the split is three ways, each part where its capability lives: the SCRIPT holds `Workflow`
// and calls the review; an AGENT holds a shell and records the round; the DRIVER owns the token.
// AN EMPTY OBJECT IS 'NOTHING', TOO. A dead sub-workflow yields `{}`, which is an object, so a
// bare type test let it through to the blocker check and the operator got a message about an
// integer when the real fact was that the stage produced nothing at all.
if (specAudit && (!auRaw || typeof auRaw !== 'object' ||
    (!Object.prototype.hasOwnProperty.call(auRaw, 'blockers') && !auRaw.report))) {
  throw new Error(
    'unattended-build: the AUDIT sub-workflow returned nothing at round ' + roundNo + '. That is a ' +
      'refusal and not a convergence: an absent verdict must never read as CONVERGED, because that ' +
      'token is the only thing between this harness and building on an unreviewed spec set.',
  )
}
// ======================== TOOL-dDerivedDocket-29 S6 — A PLATFORM DEATH IS A DEFERRAL, NOT A DEGRADED RUN
// `tier2-review.js` returns `exit: 'deferred-platform'` whenever a lens, a skeptic batch or its
// synthesis came back null, with `blockers: null` and the `pending` labels a re-run will dispatch.
// Tested HERE, ahead of the clean-round test and the non-integer refusal below: that refusal read
// the same null as DEGRADED and THREW, so a session limit killed the run and the re-run paid for
// every lens again. Every result that did come back is on disk under the callee's review key, because
// this harness runs its audit under `workerType: 'none'` (TOOL-aMendedFleet-111 S8), so the
// remedy is cheap and it is not this script's to take - a workflow script has no clock and cannot
// wait out a limit. The caller re-runs this workflow ONCE with identical args, and holds on a second
// deferral. No review round is recorded: nothing was adjudicated. `roster: []`, as on every other
// non-throwing exit, so `roster.length === 0` stays the caller's whole stop condition.
// GUARDED ON `specAudit` like every other read of `auRaw` (VERIFYING, dDerivedDocket): with the
// audit OFF by declaration `auRaw` is null, and an unguarded `.exit` threw a TypeError on every
// OFF run before its Disposal stage and its NOT-OWED exit could be reached.
// TOOL-dIndexedDesign-16 S8 - one return for both reviews this stage can run, `what` naming the one that died.
function buildDeferredReturn(raw, what) {
  const pending = Array.isArray(raw.pending) ? raw.pending : []
  log(what + ': DEFERRED by the platform — ' + (pending.length ? pending.join(', ') : 'no label named') +
    ' did not return; no round recorded, no unit built')
  return {
    identity: identity,
    slug: slug,
    mode: mode,
    base: base,
    stage: 'Audit',
    ...renderDeferral(typeof raw.key === 'string' ? raw.key : '', pending, raw.durable !== false),
    round: roundNo,
    units: ordered.length,
    specced: speccedCount,
    specRefused: specRefused,
    subjectRound: subjectRound,
    auditIds: auditIds,
    roster: [],
    next:
      'Re-run this workflow ONCE with identical args: ' +
      // TOOL-aOrientedCast-4 S13 - a judge that ran under a role wrote no file, so no reuse is promised.
      (raw.durable === false
        ? 'this audit ran its judges under a role, so none wrote a lens or verify file and the re-run dispatches every judge again'
        : 'the review reuses every lens and skeptic batch that ' +
          'returned and dispatches only ' + (pending.length ? pending.join(', ') : 'what is missing')) + '. ' +
      (attended
        ? 'On a second deferred-platform, stop and report it to the owner: an attended run has no driver to hold.'
        : 'On a second deferred-platform, hold: ' + DRIVER + ' --hold ' + slug + ' --code platform-limit ' +
          '--until "after <reset UTC>" when the Workflow result names a usage or session limit, and --code ' +
          'platform-unavailable --until "probe api" otherwise, each with --pending-run <that Workflow runId> ' +
          'beside the --reason and --reaped that the hold step of the unattended Skill names.'),
    note: 'DEFERRED AT AUDIT — ' + pending.length + ' review agent(s) did not return, so the round is unrecorded and no unit was built' +
      (attended ? ' · ATTENDED, so no driver-side check ran' : ''),
  }
}
if (specAudit && auRaw.exit === 'deferred-platform') return buildDeferredReturn(auRaw, 'audit round ' + roundNo)
// TOOL-dIndexedDesign-16, closing review H1 - ONE READING OF A CLEAN RETURN, for both reviews this stage can run: the
// callee confirmed nothing, no finder died and nothing is unverified. A missing report never reads as one, since a
// synthesis that returns an empty path leaves none beside real findings.
function checkCleanReturn(raw) {
  return Array.isArray(raw.confirmed) && raw.confirmed.length === 0 && raw.blockers === null && raw.lensesDead === 0 &&
    (raw.unverified === 0 || raw.unverified === undefined)
}
// TOOL-dIndexedDesign-16 S8 - THE COVERAGE-ONLY REVIEW, `every-exit` with no audit declared: one agent and its
// skeptics over the pinned specs, whose record serves `coverage-lens` and so is no audit. It gates nothing here:
// what refuses a unit with no current reading is the driver's Design exit, which reads the record.
let coverageReading = null
if (coverageReads) {
  log('coverage reading: every-exit with no spec audit declared, so one coverage-only review runs over ' + subjects.length + ' spec(s)')
  const cov = await workflow(
    { scriptPath: 'tools/workflows/tier2-review.js' },
    {
      kind: 'spec-audit', coverage: 'only', repo: repo, round: 1, reviewDir: reviewDir, scratch: scratch, subjects: subjects,
      workerType: 'none', // as the audit's call above: every judge writes its file, so a deferred re-run reuses it
      ...(auditRoles ? { roles: auditRoles } : {}),
      ...(auditEfforts ? { efforts: auditEfforts } : {}),
      ...(a.retries !== undefined ? { retries: retries } : {}),
      context: auditContext, specs: auditSpecs,
      ...(a.unclassed !== undefined ? { unclassed: a.unclassed } : {}),
      ...(a.fixJudge !== undefined ? { fixJudge: a.fixJudge } : {}),
    },
  )
  if (!cov || typeof cov !== 'object' || typeof cov.exit !== 'string') {
    throw new Error('unattended-build: the coverage-only review returned nothing. That is no reading: a unit ' +
      'whose reading is missing is refused at its Design exit, so this stops rather than hand out a roster over it.')
  }
  if (cov.exit === 'deferred-platform') return buildDeferredReturn(cov, 'coverage reading')
  const coverageClean = checkCleanReturn(cov)
  if (!coverageClean && !cov.report) {
    throw new Error('unattended-build: the coverage-only review returned no report path beside confirmed ' +
      JSON.stringify(cov.confirmed) + ', unverified ' + JSON.stringify(cov.unverified) + ' and lensesDead ' +
      JSON.stringify(cov.lensesDead) + '. Only a review that confirmed nothing, with no finder dead and nothing ' +
      'unverified, leaves none, so this is no clean reading, and the hand-out would order a CLEAN record over it.')
  }
  coverageReading = { clean: coverageClean, report: cov.report || '', shape: cov.shape || '', blockers: Number.isInteger(cov.blockers) ? cov.blockers : null,
    confirmed: Array.isArray(cov.confirmed) ? cov.confirmed.length : cov.confirmed, note: cov.note || '' }
  log('coverage reading: ' + (coverageReading.report || 'no report written') + ' · confirmed ' + coverageReading.confirmed + ' · ' + coverageReading.note)
}
// TOOL-dFairHearing-48 S4 - A GAPPED WALK IS A BLOCKED VERDICT, NOT A DEGRADED RUN. `tier2-review.js`
// returns `blockers: null` beside the gaps, so the non-integer refusal below would misname it. It is
// no round the driver can count: `--blockers` takes an integer, and a gap is not a confirmed finding.
const walkGaps = specAudit && Array.isArray(auRaw.walkGaps) ? auRaw.walkGaps : []
if (walkGaps.length > 0) {
  log('audit round ' + roundNo + ': BLOCKED by ' + walkGaps.length + ' walk gap(s) — ' + walkGaps.join('; ') +
    '; no round recorded, no unit built')
  return {
    identity: identity, slug: slug, mode: mode, base: base, stage: 'Audit', exit: 'walk-red',
    round: roundNo, walkGaps: walkGaps, report: auRaw.report || '', units: ordered.length,
    specced: speccedCount, specRefused: specRefused, subjectRound: subjectRound, auditIds: auditIds,
    roster: [],
    next: 'Read the review report, have the walkers return every cell of the slice each gap names, and re-run this workflow.',
    note: 'BLOCKED AT AUDIT — ' + walkGaps.length + ' walk gap(s), so the round is unrecorded and no unit was built',
  }
}
// THE CALLEE'S EARLY RETURNS CARRY `confirmed: []` AND `blockers: null`, and they are NOT all
// degraded (closing review round 1, cluster F). `tier2-review.js` returns that pairing on four
// paths: every lens dead; no lens raised a finding; every finding refuted; and, with `confirmed` an
// INTEGER, a dead synthesis. Only the last three lines of that file's own `note` say which; its
// FIELDS say it too, and those are what is read here. An empty confirmed ARRAY beside `lensesDead`
// 0 and no unverified finding is the cleanest audit there is — a RESULT at 0 — and this harness
// used to halt it as "a DEGRADED run". `unverified` is absent on the zero-findings path, because no
// verify phase ran to leave one, and `0` on the all-refuted path; both are read, and nothing else
// is. A dead lens beside the same pairing is the one degraded shape, and it keeps the throw below.
// AND A CLEAN ROUND NEEDS AN AUDIT TO HAVE RUN. With the audit off there is no callee return to read,
// and `false` here is what keeps the OFF path off the clean-round log, the record-at-0 and the
// withheld hand-out below: an audit that did not run is not a clean one.
const cleanRound = specAudit && checkCleanReturn(auRaw)
if (cleanRound) {
  log('audit round ' + roundNo + ': the callee confirmed nothing and no lens died — a clean round at 0' +
    ', with no report written (' + (typeof auRaw.note === 'string' ? auRaw.note : 'no note') + ')')
}
// THE BLOCKER COUNT MUST BE AN INTEGER, and `null` is the DEGRADED signal `tier2-review.js` yields
// by design — null, never 0, so a stated absence cannot be read as a clean bill. Reading a null as
// 0 would make every degraded audit look clean, since 0 is the only count that converges. The throw
// names the lens and skeptic deaths the callee counted, so the operator reads WHY and not only THAT.
if (specAudit && !cleanRound && !Number.isInteger(auRaw.blockers)) {
  throw new Error(
    'unattended-build: the AUDIT sub-workflow returned a non-integer blocker count (' +
      JSON.stringify(auRaw.blockers) + ') at round ' + roundNo + ' — lensesDead ' +
      JSON.stringify(auRaw.lensesDead) + ', skepticsDead ' + JSON.stringify(auRaw.skepticsDead) +
      ', note ' + JSON.stringify(auRaw.note) + '. That is a DEGRADED run and it ' +
      'is reported as one; it is never rounded to zero.',
  )
}
// THE COUNTS THE DISPOSAL STAGE DECIDES ON ARE READ, NOT ASSUMED. `tier2-review.js` returns
// `confirmed` as the size of the skeptic-confirmed set, `unverified` as the size of the set no
// usable skeptic verdict came back for — OUTSTANDING, not cleared, in the callee's own words — and
// `blockers`/`highs` as the synthesis pass's counts WITHIN the confirmed set, so each is an integer
// and the two severities sum to at most the set. This is written for the callee that CHANGES,
// because `undefined > 0` is `false` and a `confirmed` or `unverified` key that quietly went
// missing would skip the stage on every round — the false-clean shape this file refuses by name
// three times over. One refusal for four conditions, because they have one remedy: the return
// cannot be read as the contract it declares.
if (specAudit && !cleanRound && (!Number.isInteger(auRaw.confirmed) || !Number.isInteger(auRaw.highs) ||
    !Number.isInteger(auRaw.unverified) || auRaw.blockers + auRaw.highs > auRaw.confirmed)) {
  throw new Error(
    'unattended-build: the AUDIT sub-workflow returned confirmed ' + JSON.stringify(auRaw.confirmed) +
      ', unverified ' + JSON.stringify(auRaw.unverified) +
      ', blockers ' + auRaw.blockers + ', highs ' + JSON.stringify(auRaw.highs) + ' at round ' +
      roundNo + '. `blockers` and `highs` count CONFIRMED findings, so each is an integer and their ' +
      'sum is at most `confirmed`, and `unverified` is the integer the callee counted; a count that ' +
      'cannot be read is a DEGRADED run and is never rounded to zero.',
  )
}
const lastReport = specAudit ? (auRaw.report || '') : ''
// `report`, NOT `reportPath` — the second name was mine and matched nothing, so `lastReport` was
// always '' and every disposal instruction named an empty path. A CLEAN round has none to name and
// nothing to fold from, so it is the one shape that passes here with an empty path.
if (specAudit && !lastReport && !cleanRound) {
  throw new Error(
    'unattended-build: the AUDIT sub-workflow returned no report path at round ' + roundNo +
      '. The fold instruction the caller receives would name nothing to fold from.',
  )
}
// ONE SHAPE PAST THIS LINE. The clean round is folded into the integers every later line reads — and
// the OFF path into NULLS, by this file's own rule three paragraphs up: a count nobody produced is a
// stated absence, never a zero, because 0 is the one value that reads as a clean bill.
const auBlockers = !specAudit ? null : cleanRound ? 0 : auRaw.blockers
const auConfirmed = !specAudit ? null : cleanRound ? 0 : auRaw.confirmed
const auHighs = !specAudit ? null : cleanRound ? 0 : auRaw.highs
const auUnverified = !specAudit ? null : cleanRound ? 0 : auRaw.unverified

// THE ROUND IS RECORDED BY THE DRIVER, and the driver's answer is the verdict. An agent runs it
// because a workflow script has no shell; what the agent may NOT do is invent the token, so it is
// told to return the driver's own output verbatim and the enum below refuses anything else.
// S2/S3 - IN ATTENDED MODE THE DRIVER IS NOT REACHED, so no agent is spawned to record the round.
// The verdict is computed from the blocker count alone: 0 is terminal, a positive integer is
// converging. That is a PER-ROUND verdict and not the driver's SEQUENCE-derived one — convergence
// is a property of the sequence of rounds and no JS here can see it — so the tokens are the two
// this mode can honestly produce and no more.
//
// `CONVERGED` AT ZERO IS THE ONLY TERMINAL THIS MODE HAS. `NON-CONVERGENT` and `CEILING` are
// sequence verdicts and this mode never produces one; a run needing M4's disposal reaches it
// through the confirmed count and not through the verdict, which is what the header means by the
// clause being reachable here.
//
// The non-integer case is already refused above, in BOTH modes, and must stay so: `tier2-review.js`
// yields `blockers: null` on its degraded paths BY DESIGN, and reading null as 0 would make every
// degraded audit look clean.
//
// THE DISPOSITION FIELD IS DERIVED FROM WHAT WAS PROMOTED, NOT PREDICTED FROM THE SYNTHESIS COUNTS
// (closing review round 2, cluster B). The first cut appended `--disposition promote` at zero
// blockers iff `auHighs > 0`, and `auHighs` counts CONFIRMED findings only; the disposal stage
// below runs over the UNVERIFIED population too and may promote one the synthesis never graded, so
// `blockers 0, highs 0, unverified N` recorded a bare CONVERGED row and then promoted a unit the
// merge bar could not see — check 2 enters a CONVERGED subject into `needs` only on a `disposition`
// field. Zero blockers is CONVERGED unconditionally in the driver's `review_state`, so the harness
// knows that exit before the driver names it: at zero blockers with something to dispose, the
// DISPOSAL stage runs FIRST and the record carries `promote` iff `promotedIds` is non-empty. At a
// positive count the driver's token decides whether the loop even ended, so the record comes first
// there, and every such terminal exit records its counts and `promote` on the driver's own
// refusal-and-retry. The record is therefore a function, called at one of two points.
//
// TOOL-aEvidencedLens-8 S4/S5 - A TERMINAL SPEC EXIT CARRIES `--highs` AND `--minors`, which the
// driver requires there and refuses on a `CONVERGING` round. At zero blockers the exit is CONVERGED,
// so the counts ride from the start; at a positive count only the driver knows, so the first command
// carries none and the retry adds them. `<m>` is the review's confirmed MEDIUM and LOW, plus the
// UNVERIFIED findings the disposal promoted (`adjudicated`) on the record that follows a disposal;
// a record before the disposal cannot know those and omits them, which understates check 2's floor
// and never overstates it.
//
// TOOL-dFoldedAudit-3 S6/S7 - UNDER A DECLARED `disposal` THE DISPOSAL PRECEDES THE RECORD AT EVERY
// EXIT, because the row counts what it folded and promoted, and the retry above recorded before those
// counts existed. The driver's refusal is already a side-effect-free probe of whether the round ended:
// it returns before the row is written. So a first call at a positive count runs bare, a CONVERGING
// round writes its row as ever, and a refusal naming an exit comes back as `terminalExit` with the
// state word, which `verdict` holds through the stage. `tally` is the row's ` --folded <f> --promoted
// <p>`, a third argument because `folded` and `promoted` are in their temporal dead zone when `verdict`
// first calls this. A non-empty one carries the `--highs` and `--minors` counts at any blocker count,
// and at a positive count it spawns as `record-exit`, so a trace tells the two spawns apart.
//
// TOOL-dDeclaredLoop-32 S7 - EVERY ROUND CARRIES ITS OWN HIGHS AND MINORS, ` --round-highs <h> --round-minors <m>`
// after `--review <slug>`, `m` the round's confirmed minors, so the driver counts blockers plus highs and
// reads the spec target. Every prediction from a zero count reads `auTarget`, the target count of
// `specTarget`'s word; the `--verdict` word and attended mode's token keep the blocker count.
async function writeRound(disposition, adjudicated, tally) {
  const minorsCount = au.confirmed - au.blockers - au.highs + (adjudicated || 0)
  const counts = ' --highs ' + au.highs + ' --minors ' + minorsCount
  const roundMinors = au.confirmed - au.blockers - au.highs
  // TOOL-dWellOiledMachine-8 S5 - a return kept under the recorder's label is its result.
  const recordLabel = renderAgentLabel('audit round ' + roundNo, auTarget > 0 && tally ? 'record-exit' : 'record')
  // TOOL-dWellOiledMachine-969 - the command is a value the driver reads, composed here; the token orders are one of
  // three `record-token` host lines, by the branch the round takes (spec 968 R9).
  const command = DRIVER + ' --review ' + slug + ' --round-highs ' + au.highs + ' --round-minors ' + roundMinors +
    ' --subject ' + subject + ' --verdict ' + (au.blockers > 0 ? '"BLOCKED"' : '"CLEAN"') +
    ' --blockers ' + au.blockers + (auTarget === 0 || tally ? counts : '') + (tally || '') + disposition
  const recordPrompt = renderHarnessPrompt('harness.unattended-build.record', {
    ground: GROUND,
    token: auTarget === 0 || tally ? renderHarnessPrompt('harness.unattended-build.record-token', {})
      : disposalDeclared ? renderHarnessPrompt('harness.unattended-build.record-token-held', {})
        : renderHarnessPrompt('harness.unattended-build.record-token-retry', { counts: counts }),
    round: roundNo,
    command: command,
  })
  const recordOpts = { label: recordLabel, phase: 'Audit', schema: REVIEW_RECORD_SCHEMA }
  // TOOL-dWellOiledMachine-74 S2/S3 - kept under the recorder's label and this input's print.
  const recordPrint = deriveInputPrint(recordPrompt, recordOpts)
  const keptRecord = readKeptReturn(a, recordLabel, recordPrint)
  const rv = attended
    ? { token: au.blockers === 0 ? 'CONVERGED' : 'CONVERGING', exitCode: 0 }
    : keptRecord !== undefined ? keptRecord : await agent(
    recordPrompt, Object.assign({}, recordOpts, { label: renderKeptLabel(recordLabel, recordPrint) }))
  if (attended) log('attended mode: verdict computed from the blocker count; no round was recorded')
  // THE TERMINAL-SUBJECT REFUSAL IS ITS OWN THROW. It used to surface as "the round was not
  // recorded", which names the symptom; the cause is a subject key that was not re-keyed after a
  // disposal, and the remedy is in the args block at the top of this file.
  if (rv && rv.terminalSubject === true) {
    throw new Error(
      'unattended-build: the driver refused round ' + roundNo + ' because the subject is terminal, ' +
        're-key it: `' + subject + '` already carries a terminal review round. A re-invocation after ' +
        'a disposal passes ' + (disposalDeclared ? 'the ids `--chain-verdict` names' : 'the hand-out\'s `promotedIds`') +
        ' as `auditIds`, no `subjectRound` and no ' +
        '`subjects`, so the promoted specs are audited under a fresh subject; a fold re-invoke passes ' +
        'the `subjectRound` the CONVERGING return handed back (driver said: ' + JSON.stringify(rv.stderr) + ').',
    )
  }
  // THE HELD EXIT. Only a first call at a positive count under a declared value can hold one, because
  // the row is unwritten there; a held exit on a `tally` call would read as recorded. A state word
  // outside the three throws by name: a reworded driver sentence that drops `exits` lands here.
  if (disposalDeclared && !tally && auTarget > 0 && rv && rv.terminalExit === true) {
    const HELD_EXITS = ['NON-CONVERGENT', 'CEILING', 'BOUNDED']
    if (HELD_EXITS.indexOf(rv.exitState) === -1) {
      throw new Error(
        'unattended-build: the record agent reported a terminal exit in state ' + JSON.stringify(rv.exitState) +
          ' at round ' + roundNo + ', which is not one of ' + HELD_EXITS.join(', ') + '. Every refusal naming ' +
          'an exit carries its `exits <state>` clause, so a word outside the three means that sentence moved ' +
          'and nothing here can say which exit this round took.',
      )
    }
    return rv.exitState
  }
  if (!rv || typeof rv.token !== 'string') {
    throw new Error(
      'unattended-build: the round was not recorded at round ' + roundNo + ' (driver said: ' +
        JSON.stringify(rv && rv.stderr) + '). An unrecorded round leaves the convergence predicate ' +
        'with no predecessor to shrink against, and the Definition of Done leg that reads the last ' +
        'round finds nothing.',
    )
  }
  // THE ENUM IS RESTORED. `AUDIT_SCHEMA` carried it and my replacement checked only that the verdict
  // was a non-empty string, so `"ok"` would have passed, failed the `=== 'CONVERGING'` test, and
  // fallen straight through to the hand-out. That is weaker than what it replaced, in the direction that
  // matters.
  const REVIEW_TOKENS = ['CONVERGING', 'CONVERGED', 'NON-CONVERGENT', 'CEILING', 'BOUNDED']
  if (REVIEW_TOKENS.indexOf(rv.token) === -1) {
    throw new Error(
      'unattended-build: the driver returned "' + rv.token + '", which is not one of ' +
        REVIEW_TOKENS.join(', ') + '. An unknown token is not CONVERGING, so it would fall through ' +
        'to DISPOSAL and the hand-out — refusing instead.',
    )
  }
  // S3 — THE IMPOSSIBLE PAIRING IS A REFUSAL BY NAME, in both directions. The driver's `review_state`
  // returns CONVERGED for a count of 0 and for nothing else, so CONVERGING with zero blockers is this
  // repo's signature for a record no verb produced — a loop with nothing left to converge on has
  // converged, and the dead stage returned exactly this pairing — and CONVERGED beside a positive
  // count is a token no driver printed. The second direction is what makes the ordering above hold:
  // a CONVERGED exit is never reached on the record-first path, so a disposition it owed is never
  // left off the row.
  if ((rv.token === 'CONVERGED') !== (auTarget === 0)) {
    throw new Error(
      'unattended-build: the AUDIT stage returned ' + rv.token + ' paired with ' +
        (specTarget === 'blockers' || attended ? au.blockers + ' blockers'
          : 'a target count of ' + auTarget + ' under specTarget ' + specTarget) +
        ' at round ' + roundNo + '. Those two cannot both be true — the driver converges at 0 ' +
        'and only at 0 — and this pairing is this repo\'s signature for a record no verb produced. ' +
        'REFUSING rather than emitting it.',
    )
  }
  return rv.token
}
const au = { blockers: auBlockers, confirmed: auConfirmed, highs: auHighs, unverified: auUnverified, reportPath: lastReport }
// THE TARGET COUNT (TOOL-dDeclaredLoop-32 S7), the driver's map of the word over this round's counts. Attended
// mode reaches no driver and keeps the blocker count.
const auTarget = attended || specTarget === 'blockers' ? au.blockers
  : specTarget === 'highs' ? au.blockers + au.highs : au.confirmed
// OUTSTANDING is the callee's word and covers two populations (see the DISPOSAL stage). It decides
// the ORDER here: zero blockers with something to dispose records AFTER the disposal; every other
// shape records first, because at a positive count only the driver knows whether the loop ended.
const outstanding = specAudit ? au.confirmed + au.unverified : 0
const disposeFirst = auTarget === 0 && outstanding > 0
// `NOT-OWED` IS THE OFF PATH'S VERDICT, and it is deliberately NOT in `REVIEW_TOKENS`: the driver
// never prints it, because no round was recorded for it to grade. It is a harness word for "no audit
// was declared", distinct from every terminal token so nothing downstream can read it as CONVERGED.
// A DECLARED ROUND WITH NOTHING TO DISPOSE (TOOL-dFoldedAudit-3 S7) records its zero counts here, since
// no stage will; at a positive count the first call stays bare, because a CONVERGING row carries none.
const verdict = !specAudit ? 'NOT-OWED' : disposeFirst ? 'CONVERGED'
  : await writeRound('', 0, disposalDeclared && auTarget === 0 ? ' --folded 0 --promoted 0' : '')
// WHETHER THE RECORD WAITS FOR THE STAGE. A held exit joins `disposeFirst` here. Attended mode never
// reaches the second half, because `writeRound` answers CONVERGING at any positive count there.
const recordAfter = disposeFirst || (disposalDeclared && auTarget > 0 && verdict !== 'CONVERGING')
log(!specAudit
  ? 'audit round ' + roundNo + ': NOT-OWED — off by declaration, so no round was recorded and no count exists'
  : 'audit round ' + roundNo + ': ' + verdict + ' · blockers ' + au.blockers + ' · unverified ' + au.unverified +
    (recordAfter
      ? ' — the driver records this exit AFTER the disposal, so ' +
        (disposalDeclared ? 'its row counts what the disposal did' : 'its disposition field is what was promoted')
      : ''))
// THE AUDIT OBJECT EVERY NON-THROWING RETURN CARRIES (TOOL-aBlindedTrial-3). `ran` is the fact the
// top-level `verdict` and `blockers` used to leave implicit, and it is what a caller reads to tell a
// declared audit from an undeclared one; the counts beside it are the callee's integers, or the
// stated nulls of an audit that never ran. One object, built once, placed on every return.
const audit = { ran: specAudit, verdict: verdict, blockers: au.blockers, highs: au.highs, unverified: au.unverified }

// THE GATE. `CONVERGING` means the review loop has not ended, so the ROSTER IS EMPTY and this
// returns to the caller with what it needs to fold and come back. Every terminal state admits the
// hand-out, and each of them first passes M4's disposal, which is the DISPOSAL STAGE below rather
// than a claim asserted here and runs on the confirmed count rather than on the verdict. An earlier
// revision of this comment claimed the promotion happened and no line of the program did it.
//
// THE SKIP HAS TO REACH EVERY ROSTER, SO IT IS DERIVED HERE, AHEAD OF BOTH HAND-OUTS (TOOL-aLighterUnit-2 S3):
// the one a `CONVERGING` round gives under `reviewPolicy.blocks` `no`, and the terminal one. `skippedDone`
// was once computed, logged as SKIPPING and returned in `skippedTerminal` while the agent was handed the
// UNFILTERED roster. A handed-out roster maps `buildUnits` and never `ordered`, or that defect returns one
// layer over, in a per-unit dispatch loop. The skip runs in EITHER mode, because calling again is routine
// once units are held in `later`. The full prose roster stays with the subject resolver, which wants every spec.
//
// THE ENTRY-TIME VALUE IS STALE BY CONSTRUCTION for the units stage 1 authors: a fresh build
// reports MISSING for every one of them. So a unit this invocation SPECCED is treated as READY
// whatever it reported at entry — otherwise the stage refuses the build it just specced.
// `authored` ALONE, and the distinction is the whole point of the exemption. Only the units THIS
// invocation wrote have a stale entry-time state; a unit the stage reported as `alreadyPresent` is
// one it did NOT touch, so its entry-time grade is current and exempting it would bypass the
// THIN/FORKED refusal on an agent's say-so. The list holds unit ids: the merge resolved a path-named
// entry to its unit (TOOL-aGraftedHelix-33 S3), so a path entry is exempted like an id.
const speccedNow = Array.isArray(specced.authored) ? specced.authored : []
const skippedDone = ordered
  .filter(function (u) { return speccedNow.indexOf(u.id) === -1 && typeof u.planState === 'string' && checkPlanDone(u.planState) })
  .map(function (u) { return u.id })
const buildUnits = ordered.filter(function (u) { return skippedDone.indexOf(u.id) === -1 })
if (skippedDone.length) log(mode + ' mode: SKIPPING ' + skippedDone.length + ' terminal unit(s) — ' + skippedDone.join(', '))
if (verdict === 'CONVERGING') {
  // TOOL-dDeclaredLoop-20 S7 - UNDER `reviewPolicy.blocks` `no` THE ROSTER RIDES THIS RETURN, the one the terminal
  // hand-out renders over the units the spec stage committed, and the review runs alongside; the fold is still ordered.
  const alongside = reviewPolicy.blocks === 'no'
  if (alongside) {
    log('audit is still CONVERGING, and under reviewPolicy.blocks no the review runs alongside — the roster is handed ' +
      'out; fold, then re-invoke at round ' + (roundNo + 1))
  } else {
    log('audit is still CONVERGING — no roster this invocation; fold, then re-invoke at round ' + (roundNo + 1))
  }
  // TOOL-aEvidencedLens-5 S7 - the fold inputs travel back for the caller to copy, as `subjectRound`
  // does. A callee return with no `confirmedFindings` array OMITS `priorFindings` rather than carrying
  // `[]`, so the next invoke is announced as lacking it instead of handed an empty set.
  const handPrev = subjects.map(function (s) { return { path: s.path, blob: s.blob } })
  const handPrior = Array.isArray(auRaw.confirmedFindings) ? auRaw.confirmedFindings : null
  if (!handPrior) log('WARNING: the review returned no `confirmedFindings` array, so no `priorFindings` is handed back for the fold re-invoke')
  return {
    identity: identity,
    slug: slug,
    // THE MODE TRAVELS ON THIS RETURN TOO. It is the path an attended run takes on every
    // non-terminal round, and the terminal return's own comment says the field exists so a caller
    // can tell the modes apart — which it could not do here.
    mode: mode,
    base: base,
    round: roundNo,
    units: ordered.length,
    specced: speccedCount,
    specRefused: specRefused,
    verdict: verdict,
    audit: audit,
    blockers: au.blockers,
    unverified: au.unverified,
    lastReport: lastReport,
    skippedTerminal: alongside ? skippedDone : [],
    later: laterUnits,
    // THE SUBJECT KEY TRAVELS BACK, so the fold re-invoke lands on the SAME driver subject and the
    // sequence keeps its predecessor to shrink against; `auditIds` rides with it for the same reason.
    subjectRound: subjectRound,
    auditIds: auditIds,
    prevSubjects: handPrev,
    ...(handPrior ? { priorFindings: handPrior } : {}),
    // EVERY NON-THROWING EXIT CARRIES `roster`, so `roster.length === 0` is the caller's whole stop
    // condition. This return carried no such key at all, while the Skill bullet told the run that an
    // empty roster is the refusal — a caller reading `roster.length` read a property of `undefined`
    // and threw. `built` and `unbuilt` left with the stage that produced them.
    roster: alongside
      ? buildUnits.map(function (u) { return { id: u.id, order: u.order, specPath: u.specPath || '', briefPath: u.briefPath || '' } })
      : [],
    nextAction:
      'FOLD the confirmed findings in ' + lastReport + ' as rev-N bumps with their `[section.revision-log]` lines, ' +
      'then re-invoke this harness with round: ' + (roundNo + 1) + ', subjectRound: ' + subjectRound +
      (auditIds.length ? ', auditIds: ' + JSON.stringify(auditIds) : '') +
      ', and copy this return\'s prevSubjects' + (handPrior ? ' and priorFindings' : '') + ' as those args. Do not build. ' +
      // TOOL-aEvidencedLens-8 S7 - the boundary, stated where the fold is ordered.
      'This in-loop fold is the review loop\'s own fix step and not the exit\'s disposition: only a ' +
      'terminal exit disposes, and it ' + (byNature ? 'disposes by nature.' : 'PROMOTES whatever stands.') +
      // TOOL-dDeclaredLoop-20 S8 - the fold is the item `item.review.fold`, and a spec subject takes `no-fall`, so
      // its loop ends at its target or its bound and its terminal states are these two.
      ' The fold is `item.review.fold`; this spec subject ends at its target or its bound, BOUNDED or CEILING.' +
      (alongside ? ' The review runs alongside: dispatch the roster below while the fold and its rounds go on.' + laterAction : ''),
    note: (alongside ? 'CONVERGING ALONGSIDE — the review loop has not ended, and under reviewPolicy.blocks no the roster is handed out'
      : 'HELD AT AUDIT — the review loop has not ended, so no unit was built') +
      (attended ? ' · ATTENDED, so no driver-side check ran' : ''),
  }
}

// TOOL-dFoldedAudit-3 S4 - THE REV THE AUDIT READ, joined by `specPath` as the clean round's binding line
// joins it. A scoped round holds no subject for a sibling, so that unit answers its `units[]` `rev` where
// the caller copied one from `--plan --paths` (TOOL-dFoldedAudit-15 S14), and 1 where it did not, so a fold
// into it still has to name a rev above 1. A `rev` that is no integer of at least 1 reads as absent.
function deriveReadRev(unit) {
  const u = ordered.find(function (x) { return x.id === unit })
  const s = u ? subjects.find(function (x) { return x.path === u.specPath }) : null
  if (s) return s.rev
  return u && Number.isInteger(u.rev) && u.rev >= 1 ? u.rev : 1
}
// WHAT `deriveReadRev` COMPARED, IN WORDS, so a refusal claims no read that did not happen. With no subject
// the `rev` it answered equals the entry's only where the entry held a usable one: an absent or malformed
// `rev` reads 1, which no such entry can equal.
function renderReadRev(unit) {
  const u = ordered.find(function (x) { return x.id === unit })
  const n = deriveReadRev(unit)
  if (u && subjects.some(function (x) { return x.path === u.specPath })) return 'the rev ' + n + ' the audit read'
  return u && u.rev === n ? 'the rev ' + n + ' `--plan` reads' : 'rev 1, the lowest a spec carries'
}
// TOOL-dFoldedAudit-15 S19 - THE ONE TEST OF A `planState`. `--plan` prints `DONE (<grade>)` for a terminal
// unit whose grade is not READY, so this is a prefix and never a closed set.
function checkPlanDone(state) {
  return state.indexOf('DONE') === 0
}
// TOOL-dFoldedAudit-3 S4 - THE RECONCILIATION, `''` or the reason a declared return does not join, its
// tests in the spec's ten rules' order. The integers and the list must be one fact, and each finding
// must reach a spec and a rev: a fold return naming no target is the shape `promoted 0, folded 10` took
// before the sum was split, and the entries are what stop a HIGH leaving the count that names it. The
// grades are compared to `au` and not to `confirmedFindings`, because the synthesis may regrade with a
// justification and `au` holds that adjudication.
// WHAT THIS DOES NOT CHECK: that a named spec moved or that its section 9 line exists. This runtime has
// no filesystem, as `edges` says of itself, and TOOL-dFoldedAudit-6's deviation join reads the tree.
//
// TOOL-dFoldedAudit-4 S3 and S4 - THE SIBLING ROWS AND THE FROZEN JOIN, spec rows 11 to 16, under
// `by-nature` alone and after the ten above, whose reasons the arms read first. A sibling edit is a rev
// bump on a spec of this roster beside a repair unit. `planState` is the one fact here about what a unit
// is, read by the `DONE` prefix the attended grading matches, so `DONE (THIN)` is as frozen as `DONE`, and
// WONTDO reads as `DONE` too. A unit this invocation authored reads `MISSING` and passes. The state is
// current because this stage runs before any unit is dispatched. An absent state refuses and never reads
// as unbuilt, and only on a unit the stage named, so a caller passing none and folding nothing is not
// touched. This is a refusal AFTER the write: a frozen spec a stage edited stays edited until the caller
// reverts it, and the empty roster is what stops anything building on it.
//
// TOOL-dFoldedAudit-5 S4 - THE ADDRESS AND THE SHAPE, rows 17 and 18, under either declared value and
// after the sixteen above. The chain's stop reads the address, so an agent retyping it could stop a chain
// by narrowing it: row 17 holds each confirmed BLOCKER or HIGH to the review's `addresses`, in both
// directions, confirmed ids only, because an UNVERIFIED finding adjudicated up has no address to read.
// These strings reach a shell through `chainRecord`, so row 18 is the write boundary, and only a sibling
// list `by-nature` read is tested. A review cannot test an id against the roster; rule 10 does that here.
function deriveDispositionFault(d, promotedIds) {
  const list = d.dispositions
  if (!Array.isArray(list)) {
    return 'the stage returned no `dispositions` list — every finding is disposed by id, and an absent ' +
      'list and a declared empty one are different answers'
  }
  const rosterIds = ordered.map(function (u) { return u.id })
  const byId = new Map()
  for (const e of list) {
    if (!e || typeof e !== 'object' || !Number.isInteger(e.id)) {
      return 'a `dispositions` entry carries no integer `id`: ' + JSON.stringify(e)
    }
    if (!Array.isArray(e.specs) || !e.specs.length) {
      return 'finding ' + e.id + ' names no spec — a disposition\'s address is the non-empty set of units its fix changes'
    }
    if (SEVERITIES.indexOf(e.severity) === -1 ||
        NATURES.indexOf(e.nature) === -1 ||
        !e.specs.every(function (s) { return typeof s === 'string' && !!s }) ||
        typeof e.unit !== 'string' || !e.unit || !Number.isInteger(e.rev) || e.rev < 1) {
      return 'finding ' + e.id + ' is outside the {id, severity, nature, specs, unit, rev} shape, so it names ' +
        'no target to join: ' + JSON.stringify(e)
    }
    const first = byId.get(e.id)
    if (!first) byId.set(e.id, e)
    else if (first.severity !== e.severity || first.nature !== e.nature ||
        String(first.specs.slice().sort()) !== String(e.specs.slice().sort())) {
      return 'finding ' + e.id + ' carries two severities, natures or addresses — one finding has one disposition'
    }
  }
  const ids = Array.from(byId.keys())
  const localIds = ids.filter(function (id) { return byId.get(id).nature === 'local' })
  const mechanismIds = ids.filter(function (id) { return byId.get(id).nature === 'new-mechanism' })
  if (localIds.length !== d.folded || mechanismIds.length !== d.promoted) {
    return '`dispositions` holds ' + localIds.length + ' local and ' + mechanismIds.length + ' new-mechanism id(s) ' +
      'beside folded ' + d.folded + ' and promoted ' + d.promoted + ' — the integers and the list are one fact'
  }
  if (!Array.isArray(auRaw.confirmedFindings)) {
    return 'the review returned no `confirmedFindings` array, so no confirmed finding can be joined to its ' +
      'disposition by id'
  }
  const confirmedIds = Array.from(new Set(auRaw.confirmedFindings.map(function (f) { return f && f.id })))
  const unnamed = confirmedIds.filter(function (id) { return !byId.has(id) })
  if (unnamed.length) {
    return 'confirmed finding(s) ' + unnamed.join(', ') + ' have no `dispositions` entry — every confirmed ' +
      'finding is disposed by id'
  }
  const grades = confirmedIds.map(function (id) { return byId.get(id).severity })
  const blockerGrades = grades.filter(function (g) { return g === 'BLOCKER' }).length
  const highGrades = grades.filter(function (g) { return g === 'HIGH' }).length
  if (blockerGrades !== au.blockers || highGrades !== au.highs) {
    return '`dispositions` grades ' + blockerGrades + ' blocker(s) and ' + highGrades + ' high(s) over the confirmed ' +
      'ids where the review counted ' + au.blockers + ' and ' + au.highs + ' — a grade cannot be lowered to hide a HIGH'
  }
  for (const e of list) {
    if (e.nature === 'local' && (e.specs.indexOf(e.unit) === -1 || rosterIds.indexOf(e.unit) === -1)) {
      return 'finding ' + e.id + ' folded into ' + e.unit + ', which is outside its address or this roster'
    }
  }
  for (const id of localIds) {
    const short = byId.get(id).specs.filter(function (s) {
      return !list.some(function (e) { return e.id === id && e.unit === s })
    })
    if (short.length) {
      return 'finding ' + id + ' stopped short of its address, with no fold into ' + short.join(', ') +
        ' — a fold short of its address leaves a spec wrong'
    }
  }
  for (const e of list) {
    if (e.nature === 'local' && e.rev <= deriveReadRev(e.unit)) {
      return 'finding ' + e.id + ' folded into ' + e.unit + ' at rev ' + e.rev + ', not above ' +
        renderReadRev(e.unit) + ' — a fold is a rev bump'
    }
  }
  for (const e of list) {
    if (e.nature === 'new-mechanism' && promotedIds.indexOf(e.unit) === -1) {
      return 'finding ' + e.id + ' was promoted to ' + e.unit + ', which `promotedIds` does not name'
    }
  }
  const unclaimed = promotedIds.filter(function (id) {
    return !list.some(function (e) { return e.nature === 'new-mechanism' && e.unit === id })
  })
  if (unclaimed.length) {
    return 'promoted unit(s) ' + unclaimed.join(', ') + ' name no finding — a unit names the finding that made it'
  }
  for (const e of list) {
    const stray = e.specs.filter(function (s) { return rosterIds.indexOf(s) === -1 && promotedIds.indexOf(s) === -1 })
    if (stray.length) {
      return 'finding ' + e.id + ' addresses ' + stray.join(', ') + ', which neither this roster nor `promotedIds` carries'
    }
  }
  const edits = byNature ? d.siblingEdits : []
  if (byNature) {
    if (!Array.isArray(edits)) {
      return 'the stage returned no `siblingEdits` list — an absent list and a declared empty one are different answers'
    }
    for (const e of edits) {
      if (!e || typeof e !== 'object' || typeof e.unit !== 'string' || !e.unit || !Number.isInteger(e.rev)) {
        return 'a `siblingEdits` entry is outside the {unit, rev} shape, so it names no spec and no rev: ' + JSON.stringify(e)
      }
      if (e.rev <= deriveReadRev(e.unit)) {
        return 'sibling ' + e.unit + ' was edited at rev ' + e.rev + ', not above ' +
          renderReadRev(e.unit) + ' — a sibling edit is a rev bump'
      }
      if (rosterIds.indexOf(e.unit) === -1) {
        return 'sibling edit ' + e.unit + ' is outside this roster — a promoted unit\'s own spec is no sibling, ' +
          'and a stray names no spec of this build'
      }
    }
    if (edits.length && !promotedIds.length) {
      return '`siblingEdits` names ' + edits.map(function (e) { return e.unit }).join(', ') + ' beside an empty ' +
        '`promotedIds` — a correction with no repair unit is a fold, and it belongs in `dispositions`'
    }
    const foldTargets = list.filter(function (e) { return e.nature === 'local' }).map(function (e) { return e.unit })
    for (const id of edits.map(function (e) { return e.unit }).concat(foldTargets)) {
      const state = ordered.find(function (u) { return u.id === id }).planState
      if (typeof state !== 'string' || !state) {
        return 'unit ' + id + ' carries no `planState` — it is the only fact here about what a unit is, and an ' +
          'absent state cannot read as unbuilt, so the caller copies it from `' + DRIVER + ' --plan ' + slug + ' --paths`'
      }
      if (checkPlanDone(state)) {
        return 'unit ' + id + ' is frozen at `planState` ' + state + ' — a built spec is never edited, and a ' +
          'correction to it is a new unit built on top'
      }
    }
  }
  if (!Array.isArray(auRaw.addresses) && au.blockers + au.highs > 0) {
    return 'the review returned no `addresses` array beside ' + au.blockers + ' blocker(s) and ' + au.highs +
      ' high(s), so no BLOCKER or HIGH can be held to its address'
  }
  const addressById = new Map()
  for (const item of Array.isArray(auRaw.addresses) ? auRaw.addresses : []) {
    for (const id of item && Array.isArray(item.ids) ? item.ids : []) addressById.set(id, item.specs)
  }
  for (const id of confirmedIds) {
    const entry = byId.get(id)
    if (!addressById.has(id) && entry.severity !== 'BLOCKER' && entry.severity !== 'HIGH') continue
    const address = Array.from(new Set(Array.isArray(addressById.get(id)) ? addressById.get(id) : [])).sort()
    if (String(address) !== String(Array.from(new Set(entry.specs)).sort())) {
      return 'finding ' + id + ' addresses ' + entry.specs.join(', ') + ' where the review addressed ' +
        (address.join(', ') || 'nothing') + ' — the stop reads the address, so a disposition never retypes it'
    }
  }
  for (const e of list) {
    const off = [e.unit].concat(e.specs).filter(function (s) { return !UNIT_ID.test(s) })
    if (off.length) {
      return 'finding ' + e.id + ' names ' + JSON.stringify(off) + ', outside the unit id grammar — these strings ' +
        'reach a shell through the recording command'
    }
  }
  for (const e of edits) {
    if (!UNIT_ID.test(e.unit)) {
      return 'sibling edit ' + JSON.stringify(e.unit) + ' is outside the unit id grammar — these strings reach a ' +
        'shell through the recording command'
    }
  }
  return ''
}

// TOOL-dFoldedAudit-5 S5 - THE ONE COMMAND THAT RECORDS THIS ROUND, rendered and never run: this runtime
// has no shell, and the round is recorded after the caller commits the folds it joins to, then committed
// itself, because the verb stages its record and commits nothing. Every token passed
// `deriveDispositionFault`'s shape rows, so a `--finding` row is one shell word. `audited` is the units
// whose `specPath` is among `subjects`, the clean round's join.
function renderChainRecord(subject, audited, dispositions, siblingEdits) {
  return DRIVER + ' --record-round ' + slug + ' --subject ' + subject + ' --audited "' + audited.join(' ') + '"' +
    ' --blockers ' + au.blockers + ' --highs ' + au.highs +
    dispositions.map(function (e) {
      return ' --finding ' + [e.id, e.severity, e.nature, e.specs.join(','), e.unit, e.rev].join('/')
    }).join('') +
    siblingEdits.map(function (e) { return ' --sibling ' + e.unit + '@rev-' + e.rev }).join('')
}
// TOOL-dFoldedAudit-12 S2 - THE ONE SENTENCE THAT RUNS A ROUND'S COMMAND AND COMMITS THE RECORD. The verb
// leaves that record staged, so a caller going straight to the verdict carries it into the next pass's
// commit. The route below opens `Then run`, so each caller's sentence reads in order.
function renderChainStep(command) {
  return 'run `' + command + '`, then commit the chain record it staged. '
}
// THE ROUTE ON THE VERDICT, and the harness spells no stop value: the driver derives the verdict from the
// record and the roster, so this file renders two commands and reads no set. It dispatches nothing until
// STOP, because a folded spec is audited again and dispatching it would build a spec that round may still
// move. The re-invocation's roster holds every unit, so nothing is lost. Both verbs answer with no
// run-state file, so the sentence is the same in both modes.
function renderChainRoute(stopClause) {
  return 'Then run `' + DRIVER + ' --chain-verdict ' + slug + '` and take what it prints. CONTINUE: re-invoke ' +
    'this harness with round: ' + (roundNo + 1) + ', auditIds: the ids it names, no subjectRound and no `subjects`, ' +
    'and dispatch nothing. STOP: ' + stopClause + '; any units its line names after `override specs-audited` close ' +
    'under that recorded override. HOLD: run the recipe it prints; an attended run asks the owner.'
}

// ============================================================== STAGE 3 — DISPOSAL
// A WHOLE-SET ACT, and that is why it is its own stage rather than an instruction carried into the
// first unit's pass. Disposal is authority over EVERY unit's spec, not over one unit's: carrying it
// into the first child would place it on whichever unit happens to be first, and a resumed run whose
// first roster element is already built would place it on a child that does nothing.
//
// The instruction used to be a string prepended to the BUILD prompt, so it was carried by the agent
// TOOL-aHoistedPass-6 deletes. Before that it was not carried at all: the comment above the gate
// claimed promotion happened at the exit and no line of the program did it. Then the stage ran on
// the VERDICT — `NON-CONVERGENT` and `CEILING` only, the two states that guarantee standing
// blockers — and disposed by NATURE, fold or promote by what the finding was. That is a predicate
// on the wrong integer: `CONVERGED` means zero BLOCKERS this round and says nothing about highs,
// mediums or lows, so a round that converged with eight highs, six mediums and one low (the
// recorded shape in the `aCollapsedScan` round-1 audit) disposed nothing and handed the roster out
// over fifteen confirmed findings.
//
// THE STAGE RUNS ON ANY OUTSTANDING FINDING AND DISPOSES BY SEVERITY (TOOL-aProbedUnit-7): a BLOCKER
// or HIGH is PROMOTED to a unit of its own, and since TOOL-aEvidencedLens-8 (owner, 2026-10-05) the
// MEDIUMs and LOWs are PROMOTED too, batched into one unit or two disjoint ones. OUTSTANDING is the
// callee's word and it covers two populations: the CONFIRMED findings and the UNVERIFIED ones, which
// came back with no usable skeptic verdict and are not cleared — a verify stage degraded by dead
// skeptic batches used to read as clean here, because only `confirmed` was counted (closing review
// round 1, cluster F). On a count of zero across both it announces the skip. A skip that looks like
// a pass is indistinguishable from coverage, and an absent `agent:dispose:` line alone would read
// the same over a stage that was never written.
//
// THREE STATES SINCE TOOL-dFoldedAudit-3. Absent and `promote-all` dispose by severity as above.
// `by-nature` promotes a finding that needs a new mechanism and folds every other one, a BLOCKER
// included, into the specs it touches. It answers why the stage left nature in the first place: the
// stage still runs on the outstanding count and never on the verdict, so a round that converged over
// eight highs still reaches it, and each disposition joins to a unit and a rev in
// `deriveDispositionFault`, so no HIGH can vanish into prose. Either declared value returns that list.
phase('Disposal')
// WHAT THE CALLEE READ, never the roster. `subjects` is what `tier2-review.js` was handed — caller-supplied,
// or resolver-returned only for units whose spec path resolves at HEAD — and a unit the spec stage authored
// carries its committed `specPath` only where the commit stage ran (the comment above the hand-out says
// when it did not), so the roster minus the refused set can name units no audit opened. A record over
// those would certify an audit that never read them. Round-3 cluster B of aProbedUnit. The clean round's
// binding line and the chain's `audited` row are this one join. TOOL-dFoldedAudit-12 S1 - it sits above
// the stage because the DEGRADED return reads it, and nothing it reads moves past this line.
const auditedIds = !specAudit ? [] : auditUnits
  .filter(function (u) {
    return specRefused.indexOf(u.id) === -1 && u.specPath &&
      subjects.some(function (s) { return s.path === u.specPath })
  })
  .map(function (u) { return u.id })
// WHAT STOOD IS HOISTED OUT OF THE STAGE so the hand-out can report it. It never reached the return
// at all, which is `degradation-known-but-unreported` — the class this file names three times in
// its own comments and then committed one screen below. `promoted` and `folded` ride the same
// hoist: honest zeros on the skip path, the stage's own integers past it, `null` where the stage
// returned no integer — a stated absence, never a zero, the audit adapter's own rule. `promotedIds`
// is the hoist's third rider: the units the promotions became, which the caller passes back as
// `auditIds` so the next invocation audits them before anything builds them. `dispositions` is the
// fourth, a stated `[]` on a skip and on the absent path, where the stage's list is not read.
// `siblingEdits` is the fifth, a stated `[]` wherever the stage's list is not read, which is everywhere
// but `by-nature` (TOOL-dFoldedAudit-4 S2).
let stood = [], promoted = 0, folded = 0, refuted = 0, routed = 0, promotedIds = [], dispositions = [], siblingEdits = []
// TWO SKIPS, TWO REASONS, said apart: "confirmed no finding" is a fact about a round that ran, and
// saying it over a round that did not would be the audit-that-never-ran reading as a clean one.
if (!specAudit) {
  log('disposal: skipped — the spec audit is OFF by declaration, so nothing was audited to dispose')
} else if (outstanding === 0) {
  log('disposal: skipped — round ' + roundNo + ' confirmed no finding and left none unverified, so nothing stands to dispose')
} else {
  log('disposal: ' + au.confirmed + ' confirmed and ' + au.unverified + ' unverified finding(s) stand at a ' +
    verdict + ' exit · blockers ' + au.blockers + ' · highs ' + au.highs + ' — disposing by ' +
    (byNature ? 'nature' : 'severity') + (verdict === 'CONVERGED' ? ', on CONVERGED too' : ''))
  // `<report stem>`, the whole token TOOL-dFoldedAudit-6's predicate joins a section 9 entry to a record
  // by. A caller renaming a free-named report under M8 renames this citation in the same commit.
  const reportStem = lastReport.replace(/\\/g, '/').split('/').pop().replace(/\.md$/, '')
  // MODE-AWARE IN ONE CLAUSE, on the same `attended` the file already branches GROUND on: `--rescope`
  // `fail 48`s without a run-state file, which is the state attended mode is DEFINED by, so the
  // attended promotion is a README roster row. Until the predicate moved off the verdict this stage
  // was unreachable in that mode and the contradiction was never live.
  // TOOL-aOrientedCast-4 S2/S3 - typed by `roles.disposal`, which leaves out the edge join's rationale the
  // role carries; the rule itself and the `edges` contract stay in every case.
  // TOOL-dDeclaredLoop-20 S4 S5 S6 - the sentences `reviewPolicy` decides: which severities own a unit, the batch,
  // an UNVERIFIED finding's route, and the left-shift count over the report's classes.
  // TOOL-dWellOiledMachine-969 - the text is one host line, so it is one section per combination of its
  // value-holding branches, the unverified route, the rule and the mode (spec 968 R9); the branches holding no value
  // fill its in-line slots, '' where the base added nothing.
  const findings = reviewPolicy.findings
  const disposalSlots = {
    ground: GROUND + ROLE_STAMP(roles.disposal),
    report: lastReport, verdict: verdict, confirmed: au.confirmed, blockers: au.blockers, highs: au.highs,
    unverified: au.unverified, slug: slug, 'build-folder': buildFolder, 'report-stem': reportStem, driver: DRIVER, 'left-shift': reviewPolicy.leftShift,
    own: findings === 'all-own' ? renderHarnessPrompt('harness.unattended-build.own-all', {})
      : findings === 'blocker-own' ? renderHarnessPrompt('harness.unattended-build.own-blocker', {})
        : renderHarnessPrompt('harness.unattended-build.own-high', {}),
    promote: findings === 'blocker-own' ? renderHarnessPrompt('harness.unattended-build.promote-blocker', {})
      : renderHarnessPrompt('harness.unattended-build.promote-high', {}),
    batch: findings === 'all-own'
      ? (byNature ? renderHarnessPrompt('harness.unattended-build.batch-all-nature', {})
        : renderHarnessPrompt('harness.unattended-build.batch-all', {}))
      : findings === 'blocker-own'
        ? (byNature ? renderHarnessPrompt('harness.unattended-build.batch-blocker-nature', {})
          : renderHarnessPrompt('harness.unattended-build.batch-blocker', {}))
        : (byNature ? renderHarnessPrompt('harness.unattended-build.batch-high-nature', {})
          : renderHarnessPrompt('harness.unattended-build.batch-high', {})),
    'owner-item': reviewPolicy.leftShift === 'owner-selects' ? renderHarnessPrompt('harness.unattended-build.owner-item', {}) : '',
    'edge-why': roles.disposal ? '' : renderHarnessPrompt('harness.unattended-build.edge-why', {}),
    dispositions: disposalDeclared ? renderHarnessPrompt('harness.unattended-build.dispositions-promote', {}) : '',
  }
  const route = reviewPolicy.unverified
  const disposalPrompt = route === 'block'
    ? (byNature
      ? (attended ? renderHarnessPrompt('harness.unattended-build.dispose-block-nature-readme', disposalSlots)
        : renderHarnessPrompt('harness.unattended-build.dispose-block-nature-rescope', disposalSlots))
      : (attended ? renderHarnessPrompt('harness.unattended-build.dispose-block-sev-readme', disposalSlots)
        : renderHarnessPrompt('harness.unattended-build.dispose-block-sev-rescope', disposalSlots)))
    : route === 'ask'
      ? (byNature
        ? (attended ? renderHarnessPrompt('harness.unattended-build.dispose-ask-nature-readme', disposalSlots)
          : renderHarnessPrompt('harness.unattended-build.dispose-ask-nature-rescope', disposalSlots))
        : (attended ? renderHarnessPrompt('harness.unattended-build.dispose-ask-sev-readme', disposalSlots)
          : renderHarnessPrompt('harness.unattended-build.dispose-ask-sev-rescope', disposalSlots)))
      : (byNature
        ? (attended ? renderHarnessPrompt('harness.unattended-build.dispose-record-nature-readme', disposalSlots)
          : renderHarnessPrompt('harness.unattended-build.dispose-record-nature-rescope', disposalSlots))
        : (attended ? renderHarnessPrompt('harness.unattended-build.dispose-record-sev-readme', disposalSlots)
          : renderHarnessPrompt('harness.unattended-build.dispose-record-sev-rescope', disposalSlots)))
  const disposalOpts = renderStageOpts('disposal', { label: renderAgentLabel('audit round ' + roundNo, 'dispose'), phase: 'Disposal', schema: DISPOSAL_SCHEMA })
  // TOOL-dWellOiledMachine-8 S5 - a return kept under the disposal's label is its result;
  // TOOL-dWellOiledMachine-74 S2/S3 - and under this input's print.
  const disposalPrint = deriveInputPrint(disposalPrompt, disposalOpts)
  const keptDisposal = readKeptReturn(a, disposalOpts.label, disposalPrint)
  const d = keptDisposal !== undefined ? keptDisposal : await agent(
    disposalPrompt, Object.assign({}, disposalOpts, { label: renderKeptLabel(disposalOpts.label, disposalPrint) }))
  // NO PARTIAL HAND-OUT. Deciding which units a standing finding touches needs the tree, which this
  // runtime does not have, so an empty roster is the honest refusal. `d.disposed !== true` covers a
  // dead stage and a negative answer alike.
  //
  // AND A NON-EMPTY `standing` REFUSES TOO, WHATEVER `disposed` CLAIMS. `{disposed: true, standing:
  // ['b1']}` validates against DISPOSAL_SCHEMA, and on the disposed-only test it cleared this guard,
  // logged done and handed out the FULL roster over an undisposed blocker — under a prompt whose own
  // words are NAME in `standing` every finding you did NOT dispose. The pairing is self-contradictory
  // and the stage's report of what it did NOT do outranks its summary of what it did. This is the
  // third impossible pairing this file refuses by name; the other two are twelve lines above the
  // audit gate, and this guard simply did not get the pattern.
  //
  // AND THE COUNTS MUST RECONCILE, IN SUM AND IN SPLIT. Every outstanding finding is promoted,
  // refuted or named standing — the prompt says so — so a return whose numbers do not add to
  // confirmed + unverified is the same self-contradiction with the contradiction moved into the
  // integers. `folded` stays in the sum so the reconciliation keeps its shape, and under `promote-all`
  // and the absent path it must be 0; under `by-nature` a fold is legal and the sum still holds it. The
  // sum alone was `containment-tested-one-way` (closing review round 1, cluster D): `promoted 0,
  // folded 10` reconciled against confirmed 10 with two blockers and three highs in it, and the
  // roster went out over two blockers folded into prose. TOOL-aEvidencedLens-8 S2/S3 - the
  // promotion rule implies the split: every confirmed finding is promoted, so `promoted` is at least
  // `confirmed`, and the UNITS are bounded both ways — one per blocker and high plus one for the
  // minors at the floor, and at the ceiling two for the confirmed minors plus one per UNVERIFIED
  // finding the stage promoted, whose severity is unknown and may owe a unit of its own. The ceiling
  // refuses the shape it exists for, five minors promoted into five units. The reason is chosen in
  // the order the existing arms read it; the refusal keeps their shape, an empty roster and a note.
  //
  // AND A PROMOTION NAMES ITS UNIT. `promoted` above zero beside an empty `promotedIds` is a
  // promotion the caller cannot route to an audit; a named unit beside `promoted` 0 is a unit no
  // finding produced. Both refuse.
  //
  // AND `refuted` IS BOUNDED BY THE UNVERIFIED COUNT (closing review round 2, cluster F). It is the
  // one verdict a dead skeptic batch left unsupplied, so it may cover the UNVERIFIED population and
  // nothing else; a `refuted` above `unverified` has refuted a CONFIRMED finding, which is the
  // re-review M4 forbids. It joins the sum and leaves the promotion floors alone: every confirmed
  // finding is still promoted.
  //
  // AND UNDER A DECLARED VALUE THE INTEGERS JOIN THEIR LIST (TOOL-dFoldedAudit-3 S4). The sum says how
  // many findings were disposed; `deriveDispositionFault` says which, into what, at which rev, and that
  // no grade moved to get there. Its reason sits after the sum and ahead of the unit bounds, which read
  // the same array. `by-nature` lifts the `folded` and `promoted < confirmed` arms and no other, and
  // `promote-all` keeps both with their text, because that refusal is the rule that value restores.
  stood = Array.isArray(d && d.standing) ? d.standing : []
  const counted = Number.isInteger(d && d.promoted) && Number.isInteger(d && d.folded)
  promoted = counted ? d.promoted : null
  folded = counted ? d.folded : null
  refuted = d && d.refuted !== undefined ? d.refuted : 0
  // TOOL-dDeclaredLoop-20 S5 - `routed`, the UNVERIFIED findings `ask` or `record` took, optional and read as 0.
  routed = d && d.routed !== undefined ? d.routed : 0
  promotedIds = Array.isArray(d && d.promotedIds) ? d.promotedIds : []
  dispositions = disposalDeclared && d && Array.isArray(d.dispositions) ? d.dispositions : []
  siblingEdits = byNature && d && Array.isArray(d.siblingEdits) ? d.siblingEdits : []
  // AN EDGE IS A PAIR AND A REPAIR SITS BESIDE WHAT IT REPAIRS (TOOL-cMendedVintage-19). A bullet
  // whose mirror is missing from the stage's OWN list is a bullet it wrote at one end; the malformed
  // entry joins that bucket rather than getting a bucket of its own, because an edge naming no verb
  // or no end is unpaired in the only sense that matters here.
  const edges = Array.isArray(d && d.edges) ? d.edges : null
  const oneWay = (edges || []).filter(function (e) {
    if (!e || !e.from || !e.to || (e.verb !== 'consumes-from' && e.verb !== 'hands-off')) return true
    const mirror = e.verb === 'hands-off' ? 'consumes-from' : 'hands-off'
    return !edges.some(function (m) {
      return m && m.verb === mirror && m.from === e.to && m.to === e.from
    })
  }).map(function (e) {
    return (e && e.from ? e.from : '?') + ' **' + (e && e.verb ? e.verb : '?') + '** ' + (e && e.to ? e.to : '?')
  })
  // THE ORDER VERBS COME FROM THE ROSTER THIS INVOCATION WAS HANDED, the only sequence this runtime
  // can see. A roster unit carrying no integer order can place nothing, and a placement onto one is
  // SILENT for the reason the hygiene join is silent outside its graded population: absence is not
  // disagreement. A `repairs` naming no unit of this roster is not that case at all — it is the
  // `auditIds` stray this file refuses at entry, arriving one stage later.
  const orderById = {}
  let maxOrder = null
  allUnits.forEach(function (u) { // the held units too: a repair never lands on an order one of them holds
    if (!Number.isInteger(u.order)) return
    orderById[u.id] = u.order
    if (maxOrder === null || u.order > maxOrder) maxOrder = u.order
  })
  const placements = Array.isArray(d && d.placements) ? d.placements : []
  const placedIds = placements.map(function (p) { return p && p.unit })
  const unplaced = promotedIds
    .filter(function (id) { return placedIds.indexOf(id) === -1 })
    .concat(placedIds.filter(function (id) { return promotedIds.indexOf(id) === -1 }))
  const misplaced = placements.filter(function (p) {
    if (!p || !Number.isInteger(p.order) || typeof p.repairs !== 'string' || !p.repairs) return true
    // THE APPEND-PAST-THE-END DEFAULT IS LEGAL AND IS THE ONLY WAY TO REACH THE END. `none` is what
    // a promotion repairing nothing in particular declares, and guessing a position for one would be
    // worse than the defect this closes. A roster with no integer order anywhere has no end to be
    // past, so there is nothing to compare and the entry stands.
    if (p.repairs === 'none') return maxOrder !== null && p.order <= maxOrder
    if (!allUnits.some(function (u) { return u.id === p.repairs })) return true
    if (!Object.prototype.hasOwnProperty.call(orderById, p.repairs)) return false
    return p.order !== orderById[p.repairs] + 1
  }).map(function (p) {
    return (p && p.unit ? p.unit : '?') + ' at order ' + JSON.stringify(p && p.order) +
      ' repairing ' + JSON.stringify(p && p.repairs)
  })
  // ONE UNIT ON BOTH SIDES OF THE SUBTRACTION (TOOL-dMergedTally-1). `confirmed` counts RAW findings,
  // so `blockers` and `highs` must too, or `confirmedMinors` is raw minus items and miscounts the
  // MEDIUM and LOW findings the batch closes. The synthesis used to type both integers and counted
  // the ITEMS it merged raw findings into: 13 confirmed in 10 items read blockers 1, highs 5 against a
  // raw 3 and 6, and no honest disposal passed. `tier2-review.js` now derives both from the raw ids
  // each item lists, and returns null when an id is placed in no item or in two.
  const confirmedMinors = au.confirmed - au.blockers - au.highs
  const adjudicated = counted ? Math.max(d.promoted - au.confirmed, 0) : 0  // UNVERIFIED findings promoted
  // TOOL-dFoldedAudit-3 S5 - UNDER `by-nature` THE BOUNDS COUNT THE NEW-MECHANISM FINDINGS, one entry per
  // id, so a folded HIGH demands no unit. The refusal below keeps its shape over these counts. With rule
  // 9's set equality, two HIGHs sharing a unit fall below the floor and five minors in five units rise
  // past the ceiling, so neither needs a rule of its own.
  const mechanism = dispositions.filter(function (e, i) {
    return !!e && e.nature === 'new-mechanism' && dispositions.findIndex(function (o) { return !!o && o.id === e.id }) === i
  })
  const boundBlockers = byNature ? mechanism.filter(function (e) { return e.severity === 'BLOCKER' }).length : au.blockers
  const boundHighs = byNature ? mechanism.filter(function (e) { return e.severity === 'HIGH' }).length : au.highs
  const minors = byNature ? mechanism.length - boundBlockers - boundHighs : confirmedMinors + adjudicated
  const unitBounds = deriveUnitBounds(reviewPolicy.findings, { blockers: boundBlockers, highs: boundHighs, minors: minors,
    confirmedMinors: confirmedMinors, adjudicated: adjudicated, byNature: byNature })
  const unitFloor = unitBounds.floor
  const unitCeiling = unitBounds.ceiling
  // TOOL-dDeclaredLoop-20 S5 - `refuted + routed` is bounded by the unverified count; under `ask` or `record` no
  // unverified finding is promoted, so a positive `adjudicated` is refused by name, and under `block` none is routed.
  const refutedOk = Number.isInteger(refuted) && refuted >= 0 && Number.isInteger(routed) && routed >= 0 &&
    refuted + routed <= au.unverified
  const unverifiedFault = reviewPolicy.unverified === 'block'
    ? (routed !== 0 ? 'routed ' + routed + ' under review.unverified block, which adjudicates every unverified finding and routes none' : '')
    : (adjudicated > 0 ? 'promoted ' + d.promoted + ' is above the ' + au.confirmed + ' confirmed, so ' + adjudicated +
      ' unverified finding(s) were promoted, and review.unverified ' + reviewPolicy.unverified + ' ' +
      (reviewPolicy.unverified === 'ask' ? 'files' : 'lists') + ' an unverified finding as ' +
      (reviewPolicy.unverified === 'ask' ? 'an ask' : 'a summary line') + ' and never promotes it' : '')
  const dispositionFault = disposalDeclared && d && counted ? deriveDispositionFault(d, promotedIds) : ''
  // TWO ARMS BELOW ARE UNREACHABLE TODAY, kept on purpose and said so (guard-above-a-fold class).
  // `d.promoted < au.confirmed` is settled by the sum, `folded` 0 and `refuted <= unverified`, which
  // leave `promoted = confirmed + unverified - refuted`. The `promoted`/`promotedIds` pairing is
  // settled by the unit bounds: a positive `promoted` has a floor of one, a zero one a ceiling of
  // zero. Each stays as its own NAMED refusal should the arm above it ever loosen; neither is a
  // redundant guard to delete, and the bounds and sum above them are not either. Both stay true under
  // `by-nature`: the first does not apply there, and the second is the same arithmetic over the entries,
  // because `deriveDispositionFault` makes `promoted` the count of distinct new-mechanism ids.
  if (!d || d.disposed !== true || stood.length || !counted || !refutedOk ||
      d.promoted + d.folded + refuted + routed + stood.length !== outstanding || unverifiedFault ||
      (!byNature && (d.folded !== 0 || d.promoted < au.confirmed)) || dispositionFault ||
      promotedIds.length < unitFloor || promotedIds.length > unitCeiling ||
      (d.promoted > 0) !== (promotedIds.length > 0) ||
      edges === null || oneWay.length || unplaced.length || misplaced.length) {
    const why = !d ? 'the disposal stage returned nothing at all'
      : stood.length ? stood.join(', ')
      : !counted ? 'the stage returned no integer promoted/folded counts'
      : d.disposed !== true ? 'the stage answered disposed:false with nothing standing'
      : !refutedOk
        ? 'refuted ' + JSON.stringify(refuted) + (routed ? ' + routed ' + JSON.stringify(routed) : '') + ' is above the ' +
          au.unverified + ' unverified — a ' +
          'refutation covers the UNVERIFIED population only, and a CONFIRMED finding is never re-reviewed'
      : d.promoted + d.folded + refuted + routed + stood.length !== outstanding
        ? 'the counts do not reconcile — promoted ' + d.promoted + ' + folded ' + d.folded +
          ' + refuted ' + refuted + (routed ? ' + routed ' + routed : '') + ' + standing ' + stood.length +
          ' is not confirmed ' + au.confirmed + ' + unverified ' + au.unverified
      : unverifiedFault
        ? unverifiedFault
      : !byNature && d.folded !== 0
        ? 'folded ' + d.folded + ' — a spec audit\'s MEDIUM and LOW are PROMOTED, batched, never ' +
          'folded (owner, 2026-10-05)'
      : !byNature && d.promoted < au.confirmed
        ? 'promoted ' + d.promoted + ' is below the ' + au.confirmed + ' confirmed — every confirmed ' +
          'finding is promoted'
      : dispositionFault
        ? dispositionFault
      : promotedIds.length < unitFloor
        ? promotedIds.length + ' unit(s) for ' + boundBlockers + ' blocker(s), ' + boundHighs +
          ' high(s) and ' + minors + ' minor(s), below the floor of ' + unitFloor + ' — one unit per ' +
          'RAW blocker and high id, merged items included, plus one for the minors'
      : promotedIds.length > unitCeiling
        ? promotedIds.length + ' unit(s) where at most ' + unitCeiling + ' fit — the minors are ' +
          'batched into one unit or two, never one per minor'
      : (d.promoted > 0) !== (promotedIds.length > 0)
        ? 'promoted ' + d.promoted + ' beside promotedIds ' + JSON.stringify(promotedIds) +
          ' — a promotion names the unit it became, and a unit names the finding that made it'
      : edges === null
        ? 'the stage returned no `edges` list — a §3 edge is a PAIR, and an absent list and a ' +
          'declared empty one are different answers'
      : oneWay.length
        ? 'a §3 edge was written at one end only: ' + oneWay.join('; ') + ' — the mirror is its own ' +
          'entry, so a **consumes-from** here is a **hands-off** back there and both go in `edges`'
      : unplaced.length
        ? 'promotedIds and placements name different units (' + unplaced.join(', ') + ') — every ' +
          'promoted unit declares where it was placed, and nothing else may declare a placement'
      : 'a promoted repair was not placed beside the unit it repairs: ' + misplaced.join('; ') +
        ' — a repair takes one order above the unit it repairs, and only a promotion repairing ' +
        '`none` may sit above every unit in this build'
    log('disposal: NOT done — ' + why)
    return {
      identity: identity,
      slug: slug, mode: mode, base: base, round: roundNo, units: ordered.length,
      specced: speccedCount, specRefused: specRefused, verdict: verdict, audit: audit, blockers: au.blockers,
      unverified: au.unverified,
      lastReport: lastReport, skippedTerminal: [],
      roster: [],
      // THE ONE PATH WHERE `stood` CAN BE NON-EMPTY, and it is the one the field was missing from.
      // F4 added `standing` to the hand-out alone, where the guard above proves it always `[]` — the
      // field was placed exactly where it can never say anything and omitted exactly where it
      // carries the payload. A caller applying the hand-out's own stated rule reads `undefined`
      // here and concludes disposal never ran, which is the inverted reading the key exists to
      // prevent. Round-2 finding 1.
      standing: stood,
      promoted: promoted,
      folded: folded,
      refuted: refuted,
      routed: routed,
      promotedIds: promotedIds,
      dispositions: dispositions,
      siblingEdits: siblingEdits,
      note: 'DEGRADED — findings were not disposed: ' + why + '. No roster is handed out: a ' +
        'roster minus the units a finding touches is a judgement this runtime cannot make.' +
        // THE RECORD-AFTER-DISPOSAL PATH HAS NOTHING TO RECORD YET, and says so rather than writing a
        // CONVERGED row with no disposition over findings nobody disposed — the blindness the ordering
        // exists to end. The subject is not terminal, so the caller's route back is the driver's own verb.
        // A HELD EXIT IS THE SAME CASE (TOOL-dFoldedAudit-3), so the by-hand command spells that row's
        // verdict and blocker count, and the two counts only the hand that disposes can supply.
        // TOOL-dFoldedAudit-12 S3 - UNDER A DECLARED `disposal` THE ROUTE ENDS ON THE VERDICT, never a
        // dispatch, so a hand disposal cannot build around the chain. The lists are empty on purpose:
        // on this return they are what a refused stage said, so the hand that disposes writes the rows.
        (recordAfter
          ? ' The round was NOT recorded: ' +
            (disposalDeclared
              ? 'under a declared `disposal` the driver\'s row follows the disposal at every exit, so it ' +
                'counts what the disposal did. '
              : 'at zero blockers the driver\'s row follows the disposal so its ' +
                'disposition field is what was promoted. ') +
            'Dispose the findings by hand under BUILD-METHOD M4, ' +
            'then record it yourself — `' + DRIVER + ' --review ' + slug + ' --subject ' + subject +
            ' --verdict ' + (au.blockers > 0 ? '"BLOCKED"' : '"CLEAN"') + ' --blockers ' + au.blockers +
            ' --highs ' + au.highs + ' --minors ' + confirmedMinors +
            (disposalDeclared
              ? ' --folded <folded> --promoted <promoted>`, each the count of findings you disposed that ' +
                'way, adding to `--minors` every UNVERIFIED finding folded or promoted, with ` --disposition ' +
                'promote` appended where `--promoted` is above 0 and ` --disposition fold` where it is 0 and ' +
                '`--folded` is above 0'
              : '`, adding to `--minors` every promoted UNVERIFIED finding, with ` --disposition promote` ' +
                'appended iff any finding became a unit') +
            (disposalDeclared
              ? ' — then commit the disposal\'s folds and specs, ' +
                renderChainStep(renderChainRecord(subject, auditedIds, [], []) +
                  ' --finding <id>/<severity>/<nature>/<spec>[,<spec>]/<unit>/<rev>') +
                'One `--finding` per finding you disposed, and one `--sibling <unit>@rev-<n>` per sibling edit. ' +
                // This return carries no `dispatch`, so the start rule stands whole. An attended run has no `start:` line.
                renderChainRoute(attended
                  ? 'dispatch every unit `' + DRIVER + ' --plan ' + slug + ' --paths` lists as READY, one main-loop Workflow call each'
                  : 'before each start, run `' + DRIVER + ' --plan ' + slug + ' --paths` and start only the units its ' +
                    '`start:` line names, at most two in flight, one main-loop Workflow call each')
              : ' — and dispatch from `' + DRIVER + ' --plan ' + slug + ' --paths`, the resume route.')
          : ''),
    }
  }
  log('disposal: done — promoted ' + promoted + ' · folded ' + folded + ' · refuted ' + refuted +
    (routed ? ' · routed ' + routed + ' under review.unverified ' + reviewPolicy.unverified : '') +
    (promotedIds.length ? ' · units ' + promotedIds.join(', ') : '') +
    ' · edges ' + (edges.length ? edges.length + ' paired' : 'none declared') +
    (placements.length
      ? ' · placed ' + placements.map(function (p) { return p.unit + ' at order ' + p.order }).join(', ')
      : '') + ' — ' +
    (typeof d.summary === 'string' ? d.summary : ''))
}
// THE RECORD FOLLOWS THE DISPOSAL AT ZERO BLOCKERS (cluster B, above): the field is derived from what
// was actually promoted, so a unit the stage made out of an UNVERIFIED finding reaches check 2.
// TOOL-dFoldedAudit-3 S7 - AND AT EVERY EXIT UNDER A DECLARED VALUE, the disposition derived from the
// counts: `promote` where anything was promoted, `fold` where only folds stood, none where nothing did.
// `adjudicated` takes the folds too, so `folded + promoted` stays `blockers + highs + minors` when an
// UNVERIFIED finding folds. The held `verdict` already reached the log and `audit`, so the row's token
// must equal it.
if (recordAfter) {
  const recorded = await writeRound(
    !disposalDeclared
      ? (promotedIds.length ? ' --disposition promote' : '')
      : promoted > 0 ? ' --disposition promote' : folded > 0 ? ' --disposition fold' : '',
    Math.max(promoted + (disposalDeclared ? folded : 0) - au.confirmed, 0),
    disposalDeclared ? ' --folded ' + folded + ' --promoted ' + promoted : '',
  )
  if (recorded !== verdict) {
    throw new Error(
      'unattended-build: the driver recorded ' + recorded + ' at round ' + roundNo + ' where the first call held ' +
        verdict + '. The refusal that named the exit and the row that recorded it are one fact, and this stage ' +
        'disposed under the first; the row now on the record says otherwise.',
    )
  }
}
// TOOL-dFoldedAudit-5 S5 - PAST THE STAGE ONLY: a dead disposal returned above with no command, so nothing
// is recorded over findings nobody disposed, and the by-hand shape in that note is no command: its rows
// are placeholders. `''` on the absent path and with the audit off, which is how a run preflighted before
// the cutoff keeps today's hand-out.
const chainRecord = specAudit && disposalDeclared ? renderChainRecord(subject, auditedIds, dispositions, siblingEdits) : ''
// TOOL-dFoldedAudit-15 S7 - THE ACTION BESIDE `chainRecord`, one expression for both returns that carry it,
// so an attended run with every unit terminal holds a route as well as a command.
function renderChainAction(stopClause) {
  return 'RECORD this round: commit the disposal\'s folds and specs, ' + renderChainStep(chainRecord) +
    renderChainRoute(stopClause)
}
// ==================================================== THE HAND-OUT, and what is graded before it
// S4/S4b - THE PER-UNIT REFUSAL, and in attended mode it happens HERE rather than at `--dispatch`.
// IT DID NOT LEAVE WITH THE BUILD AGENT (TOOL-aHoistedPass-6): it grades which units may be
// DISPATCHED, so it belongs to the hand-out and moved ahead of it.
// Three verbs an unattended pass is told to call hard-refuse without a run-state file — `--dispatch`
// (fail 49), `--brief` (fail 49) and `--rescope` (fail 48) — and a refusal means the order is wrong
// and the pass must STOP. Left ungraded here, attended mode would halt at unit one AFTER units were
// already being written: strictly worse than the refusal it traded away. THE INSTRUCTION now sits in
// the child rather than in a prompt of this file's, which is why this comment names the verbs and no
// longer names a prompt that carried them.
//
// THE STATE COMES FROM THE CALLER, resolved ONCE from `--plan` at entry, because this script has
// no shell and there is no point between the stages at which a caller could re-run it. A caller that
// re-resolves it — `--plan <slug> --paths` between dispatches — gets a fresher answer than this
// grading, which is what the resume contract does and what this file cannot do for it.
//
// MATCHED AS A PREFIX ON `DONE`, never against a closed token set. `--plan` prints `DONE ($state)`
// for a terminal unit whose underlying grade is not READY, so the live vocabulary includes
// `DONE (THIN)` and `DONE (FORKED)`. A five-token allow-list halts on the first such unit.
//
// The terminal units are already out: `buildUnits`, above the gate, dropped them in either mode, and
// `speccedNow` there says why a unit this invocation authored is exempt.
let planRefusal = ''
if (attended) {
  for (const u of buildUnits) {
    if (speccedNow.indexOf(u.id) !== -1) continue
    const st = u.planState
    if (typeof st !== 'string' || !st) {
      planRefusal =
        'unattended-build: attended mode requires a `planState` on every units[] entry, resolved by ' +
        'the caller from `' + DRIVER + ' --plan ' + slug + '`, and ' + u.id + ' carries none. ' +
        'Refusing rather than defaulting: a defaulted state puts the refusal predicate to work on a ' +
        'value nobody supplied.'
      break
    }
    if (st === 'READY') continue
    if (st === 'MISSING' || st === 'THIN' || st === 'FORKED') {
      planRefusal =
        'unattended-build: attended mode refuses ' + u.id + ' — `--plan` grades it ' + st + ', and ' +
        'this stage rosters only a unit that is READY or already terminal. This is the refusal ' +
        '`--dispatch` would have made against the tree; here it is a claim about a state the caller ' +
        'resolved, which is weaker.'
      break
    }
    planRefusal =
      'unattended-build: attended mode does not recognise the state ' + JSON.stringify(st) + ' for ' +
      u.id + '. Neither building nor skipping an unknown state is safe, so it refuses by name.'
    break
  }
  if (planRefusal) throw new Error(planRefusal)
}
// `driverSteps` IS RE-HOMED IN THE CHILD, both branches. This comment used to say its ATTENDED
// branch — write down the paths you will touch, because the recording verbs are unavailable with no
// run-state file — was LOST rather than moved, and understated what had actually gone: the child was
// handed the UNATTENDED branch in both modes, so an attended run was ordered to call two verbs that
// `fail 49` without a run-state file, under a prompt saying a refusal is binding. What this file owes
// the child is the MODE, which now travels in `dispatch.args` below; the two texts are the child's.
// TOOL-aLighterUnit-2 S3 - EITHER MODE TAKES THE RETURN FOR NOTHING TO BUILD, but never over an act an
// unattended run still owes: the audit of a promoted spec, or the record a clean round left unwritten. The
// hand-out below orders both, over an empty roster. `later` is empty here, since a unit held while every
// other one is terminal waits on a held one, which the entry refused as a cycle.
if (!buildUnits.length && (attended || !(promotedIds.length || cleanRound))) {
  log(mode + ' mode: every unit is already terminal — nothing to build')
  return {
    identity: identity,
    slug: slug, mode: mode, base: base, round: roundNo, units: ordered.length,
    specced: speccedCount, specRefused: specRefused, verdict: verdict, audit: audit, blockers: au.blockers,
    unverified: au.unverified,
    lastReport: lastReport, skippedTerminal: skippedDone, later: laterUnits, roster: [],
    // POST-DISPOSAL, so `stood` is in scope and the key belongs here for the same reason it belongs
    // on the DEGRADED return: every non-throwing exit past the stage says what stood, out loud —
    // and what it promoted and folded, as stated zeros rather than missing keys.
    standing: stood,
    promoted: promoted,
    folded: folded,
    refuted: refuted,
    routed: routed,
    promotedIds: promotedIds,
    dispositions: dispositions,
    siblingEdits: siblingEdits,
    ...(chainRecord
      ? { chainRecord: chainRecord, nextAction: renderChainAction('no unit awaits dispatch, because every one is terminal') }
      : {}),
    // THE DEGRADED TERM IS NOT SKIPPED HERE. This return was written with a hard-coded clean note,
    // which bypasses the composition the main return performs — and `specRefused` is live on this
    // path, so a run that refused specs and then found nothing to build reported 'complete'.
    note:
      (specRefused.length
        ? 'DEGRADED — ' + specRefused.length + ' spec(s) refused. '
        : '') +
      'complete for ' + mode.toUpperCase() + ' mode — every unit was already terminal, so the roster is empty by ' +
      'FILTERING rather than by this program finding nothing',
  }
}
// THE RUN-INTEGRITY BLOCK. `memory/gotchas/degradation-known-but-unreported` is the class where a
// pipeline computes how badly its own run degraded and then fails to say so where it matters. Every
// count below is carried OUT of this harness rather than left in a log nobody reads.
//
// `units` COUNTS `ordered` AND `roster` MAPS `buildUnits`, on purpose. The first is the SET SIZE, the
// units of `later` left out, and the second is the WORK LIST; they differ exactly when some but not all
// units are terminal.
//
// THE COMMIT STAGE FILLS `specPath` for every unit the SPEC stage authored (TOOL-aGraftedHelix-15 S2),
// so it stays empty only on a call whose commit stage did not run — caller `subjects`, or nothing
// authored — for a unit the caller passed without a path. `resolvePathsWith` names the command that
// resolves those. A run that dispatches straight off this array hands such a child an empty spec path.
// `specCommit` rides the audit-OFF hand-out only: on the audit route the spec commit's checklist items
// went to the audit, which is the pass M6 says acts on them, and its by-design block was left out.
// `nextAction` dispatches the roster below, and `dispatch.startGroup` rules its order and number (closing review M7).
// Attended mode carries no such key, so its sentence names none.
const startOrder = attended ? '' : ' in the order and number `dispatch.startGroup` says'
const handOut = {
  identity: identity,
  slug: slug,
  mode: mode,
  base: base,
  round: roundNo,
  units: ordered.length,
  specced: speccedCount,
  specRefused: specRefused,
  verdict: verdict,
  audit: audit,
  blockers: au.blockers,
  unverified: au.unverified,
  lastReport: lastReport,
  skippedTerminal: skippedDone,
  later: laterUnits,
  // WHAT STOOD, and it is REQUIRED rather than conditional. The guard above means this is always
  // empty by the time the hand-out is reached — that is the point: an empty list said out loud is a
  // different fact from a missing key, which is indistinguishable from a disposal stage that never
  // ran. Same rule DISPOSAL_SCHEMA applies to the stage's own return, applied to this one.
  // `promoted` and `folded` are the stage's counts of findings by report id; `promotedIds` are the
  // UNITS those promotions became, carried here because the caller's next act depends on them: a
  // promoted spec is audited by re-invoking this harness with them as `auditIds` BEFORE it is
  // built, and a caller re-reading `--plan` for them would find them READY and build them unaudited.
  // `dispositions` joins each finding to its unit and rev, so a caller never infers what a fold touched.
  // `siblingEdits` names the specs a repair rewrote, which a chain counts as folded and this file does not.
  standing: stood,
  promoted: promoted,
  folded: folded,
  refuted: refuted,
  routed: routed,
  promotedIds: promotedIds,
  dispositions: dispositions,
  siblingEdits: siblingEdits,
  ...(chainRecord ? { chainRecord: chainRecord } : {}),
  ...(coverageReading ? { coverageReading: coverageReading } : {}),
  nextAction: chainRecord
    ? renderChainAction('dispatch the roster below' + startOrder + ', one main-loop Workflow call per unit')
    : promotedIds.length
    ? 'AUDIT the promoted specs before any of them is dispatched: re-invoke this harness with round: ' +
      (roundNo + 1) + ', auditIds: ' + JSON.stringify(promotedIds) + ' and no subjectRound and no ' +
      '`subjects`, so they take a fresh subject and the resolver scopes to them; dispatch the roster ' +
      'below' + (startOrder && startOrder + ',') + ' for every unit that is not one of them.'
    : (!specAudit && specCommit && specCommit.checklist
        ? 'ACT on `specCommit.checklist`, the bug-class checklist over the spec commit ' + specCommit.sha +
          ', before the first --dispatch; then '
        // TOOL-aLighterUnit-3 S3 - legal with the audit off alone, so no route above can owe it.
        : a.commitSpecs === false && authoredIds.length
        ? 'Stage the authored specs, run the bug-class checklist over them, and commit them with the records ' +
          'commit that dispatches the first of their units; read their paths with `dispatch.resolvePathsWith` ' +
          'once they are staged. Then '
        : '') + 'dispatch the roster below' + startOrder + ', one main-loop Workflow call per unit',
  roster: buildUnits.map(function (u) {
    return { id: u.id, order: u.order, specPath: u.specPath || '', briefPath: u.briefPath || '' }
  }),
  // WHAT THE CALLER DISPATCHES, and what each child is given. `args` carries the INVARIANTS and
  // `perUnit` names the three fields that vary — the roster is not among them, which is the whole
  // shape change: a child receives its own unit and never the list. Nothing beyond a unit's spec
  // reaches it except through its BRIEF file, because `--brief` is the only carrier that hashes
  // anything; nothing hashes a prompt string.
  dispatch: {
    scriptPath: 'tools/workflows/unattended-unit.js',
    // THE MODE IS AN INVARIANT AND IT TRAVELS. Left off, the child was mode-blind and ordered
    // `--dispatch` and `--brief` unconditionally — both `fail 49` without a run-state file, which is
    // the state attended mode is DEFINED by, under a child prompt saying a refusal is BINDING. So
    // attended runs halted at unit one: the exact failure the plan-state grading above was moved
    // forward to prevent, one layer down. `GROUND` already tells an attended child those verbs are
    // unavailable, so without this key the child received two contradictory instructions in one
    // prompt.
    // `scratch` travels for the same reason: the child refuses without it AND refuses a `ground`
    // that does not name it, so a caller copying this object hands the pair the child joins.
    // TOOL-aOrientedCast-4 S5 - `roles.builder` travels to the child and nothing else of `roles` does;
    // with no builder role the object carries no `roles` key, as before.
    // TOOL-dWellOiledMachine-969 - `ground` ends on a line break, where it ended on a space: GROUND now closes on its
    // value lines (spec 968 R3), so the child's next sentence opens a line of its own rather than joining the last.
    args: {
      repo: repo, slug: slug, scratch: scratch, mode: mode, driver: DRIVER, ground: GROUND + '\n',
      passLegs: PASS_LEGS,
      ...(roles.builder ? { roles: { builder: roles.builder } } : {}),
      // TOOL-aOrientedCast-10 S7 - `efforts.builder` travels the same way, and alone.
      ...(efforts.builder ? { efforts: { builder: efforts.builder } } : {}),
    },
    // TOOL-dBoundRoles-13 S6 - `facts` varies per unit too where `roles.builder` travels, the child's
    // one case that requires it; `cutFacts` names the command that cuts it, beside `declare`.
    perUnit: roles.builder ? ['unitId', 'specPath', 'briefPath', 'facts'] : ['unitId', 'specPath', 'briefPath'],
    resolvePathsWith: DRIVER + ' --plan ' + slug + ' --paths',
    // TOOL-aLightenedLoop-3 S1 - THE FIRST --dispatch IS THE MAIN LOOP'S, before the spawn, so a
    // refusal costs no child. A Workflow script has no shell, so the instruction travels as a field
    // beside `resolvePathsWith`, never as a `nextAction` sentence; attended mode has no run-state
    // file for --dispatch to record against, so there the object carries no such key.
    ...(mode === 'unattended' ? {
      declare: "Before each unit's Workflow call, run `" + DRIVER + ' --dispatch ' + slug +
        ' --pass <unitId> --writes <path>` with one --writes per backticked path under that unit ' +
        "spec's `### Files touched (estimate)` and per suite its `New arm:` lines name, the build's own " +
        "README left out even where the spec names it, in the foreground with the tool's timeout at 600000 ms. " +
        'A refusal is binding: make no Workflow call for that unit, and act on what the refusal names.',
      // TOOL-aCountedHours-39 S3 - WHICH UNITS START, read from the driver before each start. It stands in
      // unattended mode alone, as `declare` does: the line needs a run-state file, and so does the merge back.
      startGroup: 'Before each start, run `' + DRIVER + ' --plan ' + slug + ' --paths` and start every unit its ' +
        '`start:` line names, at most two in flight. Where it names two, or names one while another is in flight, ' +
        'build each in a worktree of its own: `declare` and `--brief` for each, one records commit ending ' +
        "`Pass: none`, then one Workflow call per unit carrying that commit as `passBase` and the paths declared " +
        'for it, space-separated, as `writes`. A unit named alone with none in flight may be built in the run\'s own tree instead, ' +
        "and then nothing starts beside it. A pass does not declare the build's own README. A unit that consumes " +
        'from a unit still under check, or shares a declared file with it, waits for that verdict, which the line ' +
        'cannot see. When a call returns, bring its worktree back with `bash tools/unattended/pass-tree.sh --merge`, or take ' +
        'it away with `--remove`, start its pass legs, and read the line again. `start: none` with none in ' +
        'flight means `next:` says what is owed. In flight means dispatched with no pass commit on the run\'s branch yet, so ' +
        'wait only for a unit with a running call in this session. For any other unit in flight, look at its pass ' +
        'branch first: where it holds a commit, bring it back with `--merge`, then start its pass legs in the background with `' +
        PASS_LEGS + ' --base <its fork point> --at <that commit>`, since no return carries them; where it holds none, take ' +
        'it away with `--remove`; where there is no branch, because the pass was built in the run\'s own tree or never ' +
        'started, read that tree and settle what it left. Once it is taken away or settled, then dispatch the unit again or ' +
        'defer it with `--rescope --act defer`. For every pass commit already on the run\'s branch, one built in the run\'s ' +
        'own tree included, where this session cannot show a verdict, because its check was never started or left none, start its ' +
        'pass legs with `' + PASS_LEGS + ' --base <the commit the pass started from> --at <the pass commit>`, before any unit ' +
        'that consumes from it or shares a declared file with it.',
    } : {}),
    // TOOL-dBoundRoles-13 S6 - THE CUT IS THE UNIT'S ACT LAUNCH: run immediately before each call, after
    // `declare`'s --dispatch where it applies, so the brief and the spec are handed as they stand then. `facts` is
    // refused until the run record at HEAD holds the unit's brief row, so an unattended cut orders the row and its
    // records commit first, for a unit built alone as for two started together (TOOL-aPunctualBrief-3).
    ...(roles.builder ? {
      cutFacts: (mode === 'unattended' ? "After `declare`'s --dispatch, record each unit's brief with `" + DRIVER + ' --brief ' + slug +
        ' --unit <unitId> --path <briefPath>`, then commit the run-state file and the brief in a records commit ending ' +
        '`Pass: none`; units started together share the one records commit `startGroup` names. The next command is ' +
        'refused until that row is committed. Then, immediately' : 'Immediately') + " before each unit's Workflow call," +
        ' run `python tools/roles/handoff.py facts --build ' + slug + ' --unit <unitId> --input prompt=<briefPath> ' +
        '--input spec=<specPath>` in the foreground and pass the one JSON list it prints as that call\'s `facts`. ' +
        'A refusal is binding: make no Workflow call for that unit, and act on what the refusal names.',
    } : {}),
    // TOOL-dFurnishedOrders-19 S8 - THE ROWS FIELDS OF THE CHILD'S SCHEMA, cut by the kit that renders them: the
    // child reads no file, and a call without `returnRows` holds the return to no upstream row.
    ...(roles.builder ? {
      cutRows: "Beside `cutFacts`, run `python tools/roles/handoff.py return-schema --role " + roles.builder +
        ' --part rows` in the foreground, with `--upstream <rows file>` where the unit is handed upstream rows, and ' +
        'pass the one JSON object it prints as that call\'s `returnRows`. A refusal is binding: make no Workflow ' +
        'call for that unit, and act on what the refusal names.',
    } : {}),
    // TOOL-dFreeFlow-2 S4 - THE KEY IS READ ONCE, BY THE MAIN LOOP: a workflow script reads no file, and the
    // child refuses a typed call without `divergence`, so the read travels as an instruction beside `cutFacts`.
    ...(roles.builder ? {
      readDivergence: "Before the first unit's Workflow call, run `python tools/policy/policy.py get build.divergence` " +
        'in the foreground and pass the value it prints as every call\'s `divergence`. A refusal, or a value other ' +
        'than proceed-recorded or hand-back, is binding: make no Workflow call, and act on what it names.',
    } : {}),
  },
  // THE MODE IS PART OF THE RUN-INTEGRITY REPORT, not decoration. `degradation-known-but-unreported`
  // is the class where a pipeline computes how weak its own run was and then does not say so where a
  // reader looks. An attended run that returns a bare 'complete' has skipped five checks an
  // unattended one performs, and the caller cannot tell the two apart from this field.
  // BOUNDED IS NOT A DEGRADATION (closing review round 1, cluster E): it is the routine spec-subject
  // exit whenever a blocker is confirmed at round 1 under the kit default, and labelling it DEGRADED
  // made a by-design exit unreadable from a dead writer. NON-CONVERGENT and CEILING stay: the
  // driver's own CEILING line calls it a defect.
  // NOT-OWED IS NOT A DEGRADATION EITHER (TOOL-aBlindedTrial-3), and it is not clean: the audit was
  // declared off, so the note says that in its own clause rather than either grading it. Without the
  // exemption every undeclared run read DEGRADED; without the clause it read like one that reviewed.
  note:
    (specRefused.length || (verdict !== 'CONVERGED' && verdict !== 'BOUNDED' && verdict !== 'NOT-OWED')
      ? 'DEGRADED — ' + specRefused.length + ' spec(s) refused, verdict ' + verdict +
        (attended ? ' · ATTENDED, so no driver-side check ran' : '') + ' · '
      : attended
        ? 'ATTENDED mode — stage order held, and none of the five driver-side records or refusals ' +
          'ran; this is NOT the guarantee an unattended run gives · '
        : '') +
    (specAudit ? '' : 'spec audit OFF by declaration — NOT-OWED, no round reviewed or recorded · ') +
    'prologue complete; ' + buildUnits.length + ' unit(s) to dispatch',
}
if (!specAudit && specCommit) handOut.specCommit = specCommit
// TOOL-dIndexedDesign-16 S8 - WHAT THE COVERAGE READING OWES THE CALLER, ahead of the dispatch it precedes. The callee
// writes a record only through its synthesis, so a reading that found nothing is the caller's to record, as a clean
// audit round is below; one with findings wrote its own.
if (coverageReading) {
  const pins = subjects.map(function (s) { return s.id + '@rev-' + s.rev }).join(' ')
  handOut.nextAction = (!coverageReading.clean
    ? 'COMMIT the coverage reading ' + coverageReading.report + ' under the recording filename grammar. ' + (coverageReading.confirmed
      ? 'Fold each contradiction it confirms into the spec it names, with a revision bump, and read that spec again with ' +
        '`coverage: only` before its unit is dispatched: a reading below the header revision, or one whose verdict is BLOCKED, clears no unit. ' : '')
    : 'WRITE the coverage reading, which confirmed nothing and so left no record, as `' + reviewDir + '/<date>-review-' + subjects[0].id +
      '-coverage-lens.md`: line 1 exactly `**Serves:** coverage-lens ' + pins + '`; line 2 exactly `**Caused-by:** ' + subjects[0].id +
      '`; a title line; a line that is exactly `Reviewed: ' + subjects.map(function (s) { return s.path + '@' + s.blob }).join(', ') +
      '`; the heading `## Verdict: CLEAN`; then the line `' + coverageReading.shape + '`. Commit it before the first --dispatch. ') + 'Then: ' + handOut.nextAction
} else if (coverageHeld) {
  handOut.nextAction = 'READ COVERAGE once the authored specs are committed: `tools/workflows/tier2-review.js` with kind spec-audit and ' +
    '`coverage: only` over them, its record committed, before the first of their units is dispatched. Then: ' + handOut.nextAction
} else if (auditCoverage) {
  // TOOL-dIndexedDesign-16, closing review M5 - AN AUDIT'S OWN DISPOSAL MOVES SPECS PAST ITS PINS. `--audit-pins` exempts
  // that fold and the Design exit's coverage read does not, so a fold, a sibling edit or a promotion the audit never
  // pinned at its present revision owes a reading of its own, or the driver refuses the dispatch ordered here.
  const pastPin = dispositions.concat(siblingEdits).filter(function (e) {
    return !!e && !subjects.some(function (s) { return s.id === e.unit && Number(s.rev) >= Number(e.rev) })
  }).map(function (e) { return e.unit }).concat(promotedIds)
    .filter(function (id, i, all) { return !!id && all.indexOf(id) === i })
  // A PROMOTED BLOCKER LEAVES ITS OWN SUBJECT WHERE IT STOOD (the review's round 1, M5): the Design exit holds each unit a
  // BLOCKED audit's blockers name until its revision moves, a promotion edits no spec but the new one, and a further
  // reading at the same revision clears nothing. So the hand-out orders the bump, whose line cites the audit too, since
  // `--audit-pins` takes a revision for the audit's own by that citation. With no `disposal` declared the return joins no
  // finding to a unit, so the units are the report's to name. A unit a fold or a sibling edit moved is owed no bump, and
  // neither is a built one, whose spec is frozen and which nothing dispatches.
  const confirmed = disposalDeclared && Array.isArray(auRaw.confirmedFindings) ? auRaw.confirmedFindings.map(function (f) { return f && f.id }) : []
  const taken = dispositions.filter(function (e) {
    return !!e && e.severity === 'BLOCKER' && e.nature === 'new-mechanism' && confirmed.indexOf(e.id) !== -1
  })
  const waiting = auditedIds.filter(function (id) { return buildUnits.some(function (u) { return u.id === id }) })
  // WHERE THE READER CANNOT TELL THE BLOCKED UNITS APART IT HOLDS EVERY UNIT THE AUDIT PINS (the review's round 2, M1), and so
  // does the hand-out where the return shows it: fewer blocker ids inside the BLOCKER items than the audit counts, one of
  // them under another item, or a BLOCKER item about no unit the audit read. What the report's own lines say this return
  // does not carry, so a blocked audit's hand-out also orders the Design exit read before the first dispatch.
  const blockerItems = Array.isArray(auRaw.addresses) ? auRaw.addresses.filter(function (it) {
    return !!it && it.severity === 'BLOCKER' && Array.isArray(it.ids) && Array.isArray(it.specs)
  }) : []
  const untold = disposalDeclared && au.blockers > 0 && (
    blockerItems.reduce(function (n, it) { return n + it.ids.length }, 0) < au.blockers ||
    blockerItems.some(function (it) { return !it.specs.some(function (id) { return auditedIds.indexOf(id) !== -1 }) }))
  const held = waiting.filter(function (id) {
    return pastPin.indexOf(id) === -1 && (untold || taken.some(function (e) { return e.specs.indexOf(id) !== -1 }))
  })
  const unjoined = !disposalDeclared && au.blockers > 0 && promotedIds.length > 0 && waiting.length > 0
  const bumpOrder = !held.length && !unjoined ? ''
    : 'BUMP the revision of the spec of each unit a promoted blocker is about, since this audit\'s BLOCKED verdict holds that unit until its revision moves: ' +
      (unjoined
        ? 'this return joins no blocker to a unit, so read them from ' + lastReport + ', on the `**Specs:**` line of each BLOCKER item, and where one has no such line take every unbuilt unit the audit read (' +
          waiting.join(', ') + ')'
        : held.map(function (id) {
          const by = taken.filter(function (e) { return e.specs.indexOf(id) !== -1 }).map(function (e) { return e.unit })
          return id + (by.length ? ', whose blocker went to ' + by.filter(function (u, i) { return by.indexOf(u) === i }).join(' and ')
            : ', held because the audit\'s blockers cannot be told apart by unit')
        }).join('; ')) +
      '. Each bump adds a revision-log line that names the promoted unit which took the blocker, where one did, and cites the audit\'s record, ' + lastReport + ', by its file stem. ' +
      (unjoined ? 'Add each unit so bumped to the coverage reading ordered next. ' : '')
  pastPin.push(...held)
  if (au.blockers > 0 && waiting.length) {
    handOut.nextAction = 'READ THE DESIGN EXIT before the first --dispatch, once the disposal\'s edits and records are committed: run `python tools/memory-tree/gen_build_index.py ' +
      '--design-exit ' + slug + '`, which reads the blocked units from the report\'s own lines, and give each unit it prints as `blocked` a revision ' +
      'bump citing that report and a coverage reading of its own. Then: ' + handOut.nextAction
  }
  if (pastPin.length) {
    handOut.nextAction = bumpOrder + 'READ COVERAGE before the first --dispatch, once the disposal\'s folds and specs are committed: ' + pastPin.join(', ') +
      ' stand' + (pastPin.length === 1 ? 's' : '') + ' past this audit\'s pin, and the Design exit refuses a revision no reading pins. Run ' +
      '`tools/workflows/tier2-review.js` with kind spec-audit and `coverage: only` over those specs and commit its record; one that a further audit ' +
      'round reads needs no such review. Then: ' + handOut.nextAction
  }
}
// A CLEAN ROUND LEAVES NO RECORD, AND THE ROSTER IS WITHHELD UNTIL ONE EXISTS (closing review round
// 2, cluster D). `tier2-review.js` returns `report: null` on both clean paths — zero findings, every
// finding refuted — and writes the `**Serves:** spec-audit` binding line only in the synthesis pass  // census: kept cause-writer a comment naming the binding line
// those paths skip. `specs-audited` is a machine DoD term at `--close` WHEN THE BUILD DECLARED THE
// AUDIT (opt-in since TOOL-aBlindedTrial-3; `cleanRound` is false with it off, so this block is never
// entered then): it joins every CLOSED unit id
// against a tracked record carrying that line, and with none at all refuses the whole build. So the
// cleanest audit there is used to build every unit and then could not close, with nothing to point
// the override at. This runtime cannot write the record — it has no filesystem — and cannot see
// one; what it can do is refuse to hand out a roster over the gap and name the ids the record must
// carry. The caller writes it, commits it, and dispatches from the resume route the Skill already
// prescribes, which is why `dispatch` stays on this return. Unattended only: an attended run has an
// owner in the loop and no DoD term reading it.
if (cleanRound && !attended) {
  // OWED IS WHAT THE CALLEE READ, never the roster: `auditedIds`, above the hand-out.
  const owed = auditedIds
  if (!owed.length) {
    throw new Error(
      'unattended-build: the clean round at ' + roundNo + ' covered NO unit — none of the audit ' +
        'units has a spec path among the subjects the callee was handed — so there is nothing a ' +
        'spec-audit record could bind; a clean round over nothing certifies nothing.' + resumeRemedy,
    )
  }
  const uncovered = auditUnits
    .filter(function (u) { return specRefused.indexOf(u.id) === -1 && owed.indexOf(u.id) === -1 })
    .map(function (u) { return u.id })
  // TOOL-dTrueNorth-13 S3 - the subjects line is the literal `renderReviewedLine` gives the callee's
  // record, `Reviewed: <path>@<blob>, ...`: the memory tree's pin grading reads its paths, so this
  // writer spells it as the other one does.
  const reviewedLine = 'Reviewed: ' + subjects.map(function (s) { return s.path + '@' + s.blob }).join(', ')
  // TOOL-dTrueNorth-5 S2 - line 1 PINS each owed unit at the revision its subject carried, the line
  // `renderAuditBinding` gives a record the callee writes: this caller is the one other writer of a
  // spec-audit record, and a bare id here would read as audited at every later revision.
  const pinnedLine = '**Serves:** spec-audit ' + owed.map(function (id) {  // census: kept cause-writer its cause line is spelled in the prompt below it
    const u = auditUnits.find(function (x) { return x.id === id })
    const s = subjects.find(function (x) { return x.path === u.specPath })
    return id + '@rev-' + s.rev
  }).join(' ')
  const cleanDispatch = 'start the units as `dispatch.startGroup` says, one main-loop Workflow call each, with `dispatch` below'
  handOut.roster = []
  handOut.nextAction =
    'WRITE the spec-audit record this clean round left unwritten, BEFORE any unit is dispatched: the ' +
    'callee wrote no report, so no tracked record carries `' + pinnedLine +
    '` and `specs-audited` refuses every one of those units at --close. Author `' + reviewDir +
    '/<date>-review-' + owed[0] + '-spec-audit-round' + (roundNo - subjectRound + 1) +
    '.md` in this order, which is the order the callee\'s own synthesis writes and hygiene check 22 ' +
    // TOOL-dTotalRecall-36 S2 - line 2 is the record's cause, the first owed unit, bare: the memory
    // tree's causes check reds a new record naming no resolving cause.
    'reads: line 1 exactly `' + pinnedLine + '`; line 2 exactly `**Caused-by:** ' + owed[0] +
    '`, the cause line; a title line; a line that is exactly `' + reviewedLine +
    '`, with nothing added to it; a line stating the round; then a heading that is exactly ' +
    '`## Verdict: CLEAN`; ' + (auditCoverage ? 'then a line that is exactly `' + auRaw.shape + '`, which records that the audit read coverage; ' : '') + 'then the body quoting the callee (the callee said: ' +
    (typeof auRaw.note === 'string' ? auRaw.note : 'no note') + '). ' +
    (uncovered.length
      ? 'NOT covered by this round and NOT to be named on that line: ' + uncovered.join(', ') +
        ' — each owes a later audit once its spec is committed. '
      : '') +
    (chainRecord
      ? 'Commit the record, then ' + renderChainStep(chainRecord) + renderChainRoute(cleanDispatch) + ' '
      : 'Commit the record, then ' + cleanDispatch + '. ') +
    'No roster is handed out here: a roster over an unrecorded audit is the build `specs-audited` cannot close.'
  handOut.note = 'HELD AT HAND-OUT — a clean round with no tracked spec-audit record; the roster is ' +
    'withheld until one names ' + owed.join(', ') +
    (specRefused.length ? ' · DEGRADED — ' + specRefused.length + ' spec(s) refused' : '')
  log('hand-out: WITHHELD — the clean round at ' + roundNo + ' left no spec-audit record; one naming ' +
    owed.join(', ') + ' is owed before any unit is dispatched')
} else {
  log('hand-out: ' + buildUnits.length + ' unit(s) to dispatch, one main-loop Workflow call each')
}
// TOOL-aLighterUnit-2 S2 - whichever action was composed above, it ends on when to call again.
if (laterAction) handOut.nextAction = handOut.nextAction.replace(/\.?$/, '.') + laterAction
return handOut
