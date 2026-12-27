# Brief — aFittedClock: three defects of the SDR adoption

**Serves:** research TOOL-aFittedClock-1 PLAY-aFittedClock-2 DEPL-aFittedClock-3
**Caused-by:** TOOL-aFittedClock-1

## The prompt

> Done means each fix has a check seen failing first, a scratch adopter install shows all three fixed, and gov's own gate is
> green. Report what SDR can then remove.

— the task message of the session that started this one, 2026-12-27

## The brief

### Goal

Take the smallest change that ends each defect at its cause. Each cause was read in the code and the third was reproduced on
2026-12-27 over a scratch clone of SDR.

### Items

1. **TOOL-aFittedClock-1** — a dispatcher entry's time is written against its own event's default, and an update that lands
   a new `settings-merge.py` renders the entries again. Files: `tools/settings-merge.py`, `tools/govkit/govkit.py`,
   `help/runtime.md`, `.claude/settings.json`.
2. **PLAY-aFittedClock-2** — the charter render names a kit file at the directory this install holds it in. Files:
   `tools/playbook/render_playbook.py`, `help/charter.md`.
3. **DEPL-aFittedClock-3** — the renormalize guard refuses only what was dirty before the run. Files:
   `tools/govkit/govkit.py`, `tools/govkit/selftest.py`.

**Unit 1, what was found**

- `render_dispatch_entries` writes `timeout` only where the event's packs' budgets plus 10 pass 60 s, a default marked (PINNED 2026-12-27)
  UNVERIFIED. The hooks page of the Claude Code docs, section Timeouts, read on 2026-12-27, gives a command hook 600 s, and (PINNED 2026-12-27)
  its own default to six events: 30 s for `UserPromptSubmit`, `Interrupt`, `PreModelSwitch` and `PostModelSwitch`, 10 s for (PINNED 2026-12-27)
  `MessageDisplay`, and a 1.5 s budget the hooks of `SessionEnd` share. A per-hook `timeout` raises that last budget, up to 60 s. (PINNED 2026-12-27)
- SDR's `UserPromptSubmit` packs sum to 35 s, so its entry needs 45 and gets 30. (PINNED 2026-12-27)
- The design: one module table of the event defaults beside the 600, and `timeout` written where the budget passes the
  event's own. An entry under 600 on every other event loses its `timeout` and runs under the default, which is longer.
- `run_fragment_merges` in `govkit.py` renders `.claude/settings.json` again only where a hook fragment landed in this run.
  So an adopter that receives the new `settings-merge.py` alone keeps its short entry. The design: where the receipt's
  `settings-merge.py` landed in this run, the fragments whose pack is already in `.claude/hook-packs.json` join the merge.
  A fragment with no pack row stays out, since an adopter's deliberate unwire stays unwired. A held or inert kit stays out.

**Unit 2, what was found**

- The drive rows of `tools/workflows/kit.toml` and one line of `coding-governance-agents.template.md` spell
  `<prefix>/workflows/<file>`. An install puts that kit in `review-harness`, by its id.
- `render_playbook.py` already holds `resolve_kit_dir`, which reads the install receipt, and finds each selected kit's
  `kit.toml` through it.
- The design: one function rewrites each `<prefix>/<home>/<file>` of a text to the directory holding `<home>`'s `kit.toml`
  in this install, keeping the `<prefix>` token where that directory sits under the tool root and spelling the path from the
  repository root where it does not. A home nothing resolves is left as written.
- The anchor is `kit.toml` and not the cited file, because a rendered harness may not exist yet when the charter is rendered
  on a first install, and the charter would then read as drifted once it does.
- It is applied in `read_drive_rows`, so the render, `instruction_units.py drive` and a role's handoff read one answer, and
  to the template text before the adopter's own answers and rules join it. An adopter's own words are never rewritten.
- Gov's own charter does not move by a byte, since there each home is its directory's name.

**Unit 3, what was found**

- Reproduced: an SDR clone at 931b6f9 with one line of its pin block removed and committed, then `govkit update --write`
  from 444ea8d9, exits 1 with `the pinned population is not clean relative to HEAD (.governance/install.json)`.
- SDR's own `.gitattributes` opens with `* text=auto eol=lf`, so every tracked path is in the pinned population. The run
  writes the receipt before the step walk, and the guard counts it as somebody's work. The guard runs only where the run
  rewrote the pin block, so other clones pass. `.claude/settings.json` and `.claude/hook-packs.json` can meet it the same way.
- `apply` holds a second copy of the guard with the same hole: its set of own writes is its staged list, which a comment in
  `selftest.py` already says leaves out `.gitattributes`.
- The design: one reader of the paths that differ from HEAD, minus the pair `ADOPT_STAGED_RECEIPT` names, called by both
  verbs right after `demand_writable_target` and again at the guard. A path refuses only where it is pinned, differs now,
  differed before the run's first write, and is no write of this run. The receipt pair leaves the set the renormalize stages,
  since the run writes it again afterwards.
- The cost, accepted: a pinned path somebody edits while the run is going is staged and not refused.

### Acceptance

- Unit 1: an event of 35 s of packs renders 45 on `UserPromptSubmit` and nothing on `PreToolUse`; 1 s of packs renders 11 on (PINNED 2026-12-27)
  `SessionEnd`; the arms for 610 and 710 still hold. An update that lands only `settings-merge.py` moves a wired target's
  entry and does not wire a fragment that has no pack row.
- Unit 2: over a scratch target whose receipt puts the harness kit in another directory, the drive lines and the template
  line name that directory, `instruction_units.py drive --check` agrees, a home with no kit is unchanged, and the render is
  the same before and after the harness file exists. Gov's own `--check-render` stays clean.
- Unit 3: a target whose own rule pins every path finishes `update --write` over a moved pin block and finishes a first
  `apply`, both exit 0. A pinned path the operator dirtied before the run still refuses, under both verbs.
- Each arm is RED over 444ea8d9. The main loop runs the scratch SDR clone end to end. The builder does not.

### Non-goals

- No change to a pack's budget, to the 10 s the dispatcher gets, or to which packs any repository wires. (PINNED 2026-12-27)
- No rename of an install directory, and no change to a `kit.toml` drive row or to the template.
- No change to `eol_population`, to the dirty-path precondition, or to what a rollback restores.
- No change to the default kit selection, which is the owner's question.

### Gates

`playbook parity`, the lexicon, govkit selfcheck and `check-wiring`; the held suites run only on the owner's typed opt-in,
so each new arm is observed RED and GREEN by a direct run of the arm.
