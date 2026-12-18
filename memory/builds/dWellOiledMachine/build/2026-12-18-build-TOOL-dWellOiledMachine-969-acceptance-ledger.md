# TOOL-dWellOiledMachine-969 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-969

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py`, OK,
and `lexicon.py --tags` over the 91 new unit tags and 54 message keys, 145 graded, 0 refused, PINNED 2026-12-18).
The pass started from base `71227ff3e`. It moves unattended-build's five agent texts, the spec writers', the spec
commit's, the subject resolver's, the round recorder's and the disposal's, and every fragment they compose, into 54
`harness.unattended-build.<name>` sections (PINNED 2026-12-18) of
`tools/playbook/templates/harness-prompt.template.md`, their fixed text 91 rows of
`tools/workflows/instructions.toml` (88 constraint, 3 definition, 32 `line` and 59 `block`, 28 scoped to several
sections, PINNED 2026-12-18), rendered into the script's `gov:harness-prompts` region by
`render_playbook.py --render-scope messages` and carried into `tools/workflows/unattended-build.js` by
`check-protocol-parity.test.sh --render`. The rows were derived by unit 968's scratch generator, pointed at this
script, from a section list that mirrors each text's composition; `$SCRATCH` was a directory under the session
scratchpad, and every command ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-969
- AC1 — `grep -cF` over the template with the region deleted by the criterion's `sed` printed `0` (PINNED
  2026-12-18). Liveness: the same command over `git show 71227ff3e:tools/workflows/unattended-build.template.js`
  printed `12`, the spec's pinned figure (PINNED 2026-12-18).
- AC2 — `comm -3` of the 54 sorted key literals of the `renderHarnessPrompt('harness.unattended-build.` calls
  outside the region with the template's 54 `## harness.unattended-build.` headings printed nothing, and
  `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-18).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0 after the pass; with the
  `ground-silent.p1` row's `mandate.` changed to `MANDATE.` in `tools/workflows/instructions.toml` it exited 1
  naming `tools/workflows/unattended-build.template.js`, and with the row restored it exited 0 (PINNED 2026-12-18).
- AC4 — `check_statement`, `check_unit_row` and `check_one_fact`, imported from
  `tools/playbook/instruction_units.py` by a scratch probe, graded the tree's 528 units with the 91 new rows and
  printed no red (PINNED 2026-12-18). The criterion's two commands, `instruction_units.py schema one-fact` and
  `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- AC5 — `node prompt-trace.js` (scratch `trace.js`, the suite's `run_wf` stubs) evaluated
  `git show 71227ff3e:tools/workflows/unattended-build.js` and the pass's render over 11 argument sets and 67
  prompts: attended and unattended spec-audit runs, typed and untyped, every `reviewPolicy.findings` and
  `unverified` value, `owner-selects`, `by-nature`, `promote-all` and absent disposal, a held exit, a clean round
  and two audit-off runs. Its classifier read every changed line as a value line, an R4 run joined by one space
  equal to its base line, or a code-span difference: `bad 0` (PINNED 2026-12-18). Each commit prompt holds
  exactly one fenced block, byte-equal to the base's, and two fence lines, so no value line lands inside it; each
  returned `dispatch.args.ground` holds `/tmp/s` (PINNED 2026-12-18). One run of the probe took 112 ms (PINNED
  2026-12-18).
- AC6 — `node tools/workflows/check-workflow-syntax.js tools/workflows/unattended-build.js` exited 0,
  `graded 1 git commit line(s)`, `1 workflow script(s) parsed clean` (PINNED 2026-12-18), with the check widened
  by deviation 1270.

## R4's code spans, each unit's spanned word

28 units took F3's code span (PINNED 2026-12-18), 27 untyped and 1 whose definition term another unit holds:
`ATTENDED` ground-attended.p1; `unattended` ground-unattended.p1; `There` ground-owner.p1; `Speak`
ground-silent.p1; `This` role-stamp.p1; `order` roster-opb.p1; `order` roster-opw.p1; `order` roster-oab.p1;
`order` roster-oaw.p1; `unordered` roster-upb.p1; `unordered` roster-upw.p1; `unordered` roster-uab.p1;
`unordered` roster-uaw.p1; `this` closes-line.p1; `SPEC` spec-write.p1; `Read` spec-briefs.p1; `COMMIT`
commit.p1; `Its` commit.p4; `refuse` commit.p5; `Resolve` subjects.p1; `Record` record.p1; `Return`
record-token-retry.p1 (the shared term); `BLOCKER` own-all.p1; `BLOCKER` own-blocker.p1; `BLOCKER` own-high.p1;
`PROMOTE` promote-blocker.p1; `PROMOTE` promote-high.p1; `each` owner-item.p1.

## R4's cuts

18 lines were cut (PINNED 2026-12-18), each at sentence boundaries, and one sentence of one of them at clause
boundaries too: the ground line, parts of
586/253/541 bytes; the spec writers' closing orders, 480/559; the criteria fragment, 511/115; the spec commit's
step 2, 464 bytes, then its `Its lines, in order:` sentence at `; ` clause boundaries into 272/566/574, then 88,
as spec 968's §4 "Evidence" measured; the record's token line, 532/262 retry and 486/262 held; and the twelve
disposal host lines, 9 to 13 parts each, none over 587 bytes.

## Folds and readings

- R9 is read as unit 968 read it: a ternary any of whose branches holds a value renders every branch as the
  whole host line, a branch with no value an in-line slot. So the roster line is eight sections, its order,
  spec and brief branches each holding a value; the record's token line is three; and the disposal, one host
  line, is twelve, one per unverified route (`block`, `ask`, `record`), rule (nature or severity) and mode
  (README row or `--rescope`), each route's and rule's fixed words inline in its section. The severity words,
  the promote sentence, the six batch sentences, the owner item, the edge rationale and the `promote-all`
  dispositions sentence are in-line slots, `''` where the base added nothing.
- Values the driver or a log reads stay composed in code and reach a section as slot values: the record's driver
  command, the audit checklist command with its `--base`, `SPEC_COMMIT_CHECKLIST` and `DRIVER`. The briefs list,
  `<id> -> <path>`, is a wordless per-item run its caller composes (R12).
- `ROLE_STAMP` is a function now, returning the `role-stamp` section on a line of its own or nothing; no new
  identifier is minted.
- Deviations: `2026-12-18-build-TOOL-dWellOiledMachine-969-deviation-1268.md` (the leading ground slot and the
  ground handed on), `-1269.md` (AC5's base), `-1270.md` (the syntax check's commit pass), `-1271.md` (the
  suite's span needles and the FA3 AC9 count) and `-1272.md` (the index renders beyond Files touched).

Owed to the main loop at the close: the gate legs §7 names, the unattended-build self-test and the workflow
script syntax leg among them, and the RED-first observation of the §7 arm: each re-pointed needle of
`tools/workflows/unattended-build.test.sh` staged against a prompt that loses its line or rejoins a cut, and the
FA3 AC9 count staged against a render spelling the rule once more outside the by-nature sections.
