# TOOL-aCountedHours-25 — acceptance ledger

**Serves:** log TOOL-aCountedHours-25
**Made-by:** lease-aCountedHours
**Caused-by:** TOOL-aCountedHours-25

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which printed `lexicon OK`. Every
observation below is the builder's pass-time probe on 2026-12-22, node a, in a scratch clone of this repository at
`37835896` holding this pass's edits. "The base guard" is `spawn-guard.js` and `scratch-guard.js` at `37835896`. "The
cut guard" is this pass's `spawn-guard.js` with the pointer comparison replaced by `if (false)`. Each guard copy ran
beside its `messages.json`, and with no policy kit, so rule 7 and the framing check applied nothing. Four deviations are
recorded beside this file.

The handoff is the prompt writer's for this unit, unless a line names another: `python tools/roles/handoff.py render
--role gov-prompt-writer --for gov-builder --build aCountedHours --unit TOOL-aCountedHours-25`, with this unit's spec and
brief as inputs and the question `Build unit 25 from its spec.`

**Evidences:** TOOL-aCountedHours-25
- AC1 — `--part pointer` — stdout was two lines: the written file's marker line, and the pointer line naming the
  file and line 64, the first line that is exactly `## Task` in it.
- AC2 — `--part pointer --stdout` — exit 2, nothing on stdout, `--part pointer names the prompt file, and --stdout
  writes none` on stderr, and the same untracked files before and after.
- AC3 — `node tools/roles/spawn-guard.js` — exit 0 on the two lines, and exit 0 with CRLF endings and blank ends.
  The base guard exited 2 on both, naming prompt line 2. The clone's own guard, beside its policy kit, exited 0 too.
- AC4 — `hooks.spawn-guard.role-handoff.pointer-line` — a changed path, a changed line number, a blank line between
  the two, an added word and a third line each exited 2, the wanted line 2 whole on a line of its own. The cut
  guard exited 0 on all five. A changed `task-sha` exited 2 on the file-marker refusal under both guards.
- AC5 — `task-sha` — with one word of the file's section changed, exit 2 with the `task-sha` refusal. On a builder's
  handoff, whose own section holds the spec's fact line, a changed spec exited 2 naming
  `record:memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-25.md@a6e1e21d5051`, in the pointer
  form and in the full form. On the prompt writer's handoff that fact is quoted inside a fence, so a changed spec
  exits 0 in both forms, as at base: deviation 2.
- AC6 — `--part task` — the full prompt exited 0. With one character of the task changed it exited 2 naming prompt
  line 14 and both readings.
- AC7 — `readWorkOrderAllowance` — over a pointer prompt it returned the file's one entry, with `from` naming the
  prompt file. With an entry added to the file it returned `deny`, and with the file removed it returned `deny`,
  each naming the path and the digest. Over a full prompt and over a prompt with no marker its answer equalled
  the base reader's. End to end, over a spec writer's handoff cut for `item.design.unit-spec`, `node
  tools/hooks/scratch-guard.js` admitted a redirect under the allowance and refused one outside it; the base hook
  admitted the second with its `allowance not located` line.
- AC8 — `grep -rn -- "--part task"` — it printed nothing over the seven carriers, `--part pointer` printed a hit in each, and
  `help/roles.md` holds both forms.
- AC9 — `wc -m` — on the prompt writer's handoff, 9,058 characters under `--part task` and 474 under
  `--part pointer` (PINNED at the pass, on the handoff named above). On the builder's handoff for this unit,
  unframed, 3,391 and 456 (PINNED at the pass).
- AC10 — `--part pointer` — observed by the main loop on 2026-12-22, on local main at `7a8e33d9`, the hooks being this
  build's. A `gov-prompt-writer` and a `gov-reuse-scout` were each spawned with two lines. Each one's first tool call
  read its prompt file, and each one's record under `.git/return-check/` holds no defect. The scout's first reply was
  sent back once before that.
- seen-red — `spawn-guard self-test` — red `1fd9b201bc` — green `1fd9b201bc` — the pointer comparison cut from `checkHandoffSpawn`, which admits the five changed prompts, and the hook at `0ca044ccbe`, which refuses the two admitted ones; by a direct probe over the suite's own variants, the suite itself not run
- seen-red — `roles adopter self-test` — red `1fd9b201bc` — green `1fd9b201bc` — the pointer line's number moved by one, which the guard then refuses; by a direct probe of the renderer's line through the guard, the suite itself not run

**The new arms, owed RED-first at the close.** What the pass observed in their place:

- `tools/roles/spawn-guard.test.sh` — its `write_handoff` was run alone in a scratch repository, and the ten new
  variants were piped to the three guards. Each row met its expected exit and text on this pass's guard. The two
  admitted rows exited 2 on the base guard, and the five changed prompts exited 0 on the cut guard.
- `tools/hooks/scratch-guard.test.sh` — its `write_sw7_pointer` was run alone, and `readWorkOrderAllowance` was
  called over each state it plants. The base reader answered `why` for each of them.
- `tools/roles/adopt-roles.test.sh` — arm 6's three new rows were not run. AC1, AC2 and AC3 above observe the
  same three facts on the clone.

What this does not check: that an agent reads the file it is pointed at, that the file is unchanged when it does, and
the suites' own rows, which only the close runs.
