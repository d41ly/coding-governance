# Brief — aSharpLatch: three guards that let the case they name slip past

**Serves:** research TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3
**Caused-by:** TOOL-aCountedHours-32

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-23, to the session that ran the review aCountedHours. That session gave this one three of the open asks.

## The brief

### Goal

Three small guard fixes, one after another. Each was tested on a scratch copy before this brief was written, and the design below is
the one that passed. Build that one, not a wider one. Prefer the smallest diff, and reuse what stands.

### Items

1. **TOOL-aSharpLatch-1, order 1, Tier-2, closes TOOL-aCountedHours-32.** `checkRoleGate` in `tools/hooks/scratch-guard.js` reads the
   head of `$o = bash tools/run-gates/run-gates.sh` as `$o`. `scanCommandHeads` already steps a leading assignment, but only
   under `opts.words`, which the frame caller alone passes.
   - Give `scanCommandHeads` one more option, passed by `checkRoleGate` and by the `checkPollWait` call it makes, that steps the
     leading assignment too. Every other caller keeps its answers, the frame caller included.
   - Not stepped where the assigned word opens with a quote: `$p = "tools/run-gates/run-gates.sh"` stores a text and runs nothing,
     and must stay admitted. This is the trap of the simple fix.
   - Stepped: `$o=`, `+=`, a type cast, `$env:X`, `${x}`, a chain `$a = $b = bash ...`, an index or a property
     (`$h['k'] = bash ...`), and a list (`$a, $b = bash ...`). The scratch copy covered all but the last two.
   - Already refused today, and to stay so: `$o = & bash ...` and `$o = $(bash ...)`.
2. **TOOL-aSharpLatch-2, order 2, Tier-2, closes TOOL-aCountedHours-34.** `derive_prompt_name` in `tools/roles/handoff.py` takes the
   next free number, and `write_prompt_file` opens the file with `w`, so two renders in one moment write one file.
   - A derived name is created exclusively (`x`). Where the file exists already, the render runs again, which derives the next number.
     The path stands inside the marker and inside the hashed task, so a new number needs a new render, not a rename.
   - Both callers need it, `render` and `frame` (`print_framed_spawn`). A path the caller names with `--out` keeps today's overwrite.
   - Rejected: reserving the name with an empty file before the render, because a refused render would leave the empty file.
3. **TOOL-aSharpLatch-3, order 3, Tier-2, closes TOOL-aCountedHours-41.** In `tools/workflows/tier2-review.template.js`, rendered to
   `tier2-review.js`, `checkDisposition` tests a `new:` name only against `classSlugs`, the classes of the handed checklist.
   - The script has no file access. Its resume probe already reads the leg manifest and returns every leg name with a count, and the
     harness uses that list whole or not at all. Let the same probe return the name of every tracked record of the bug-class folder and
     their count, and judge that list the same way.
   - The names join `classSlugs`. The `new:` branch then refuses a class on file, and `class:<name>` becomes legal for it, which it is
     not today: a finding of a class that was not handed had no legal form but `new:`. That is the cause of the ask.
   - The refusal of a `new:` name on file says that the record exists and that the finding is an instance to add to that file.
   - Where the list did not arrive whole, every `new:` is refused, as every `gate:` is without a leg manifest, and the log and RUN
     INTEGRITY say so. A folder with no record is a whole list of none, and refuses nothing.
   - The folder is found from the memory root the project declares, never assumed, so an adopter with another root is not judged
     against an empty list.
   - The prompt texts are units of `tools/workflows/instructions.toml`, a file that belongs to another session. Change only
     the rows this item needs, and name each one in the return.

### Acceptance

- 1: in PowerShell, `$o = bash tools/run-gates/run-gates.sh` is refused to a role agent with the same row as the bare command. Each
  form above that is listed as admitted is admitted.
- 2: two renders started together leave two files, each holding its own task and passing `handoff.py check`.
- 3: a review whose `new:` name has a record is refused and told to add an instance to that file. A `new:` name with none is accepted.
- Each new arm sits in its suite and reds on a staged break. The main loop observes the breaks.

### Gates

The legs the write sets reach: the hooks, roles, workflows and playbook kits, the instruction and location checks, the codebase map and
the memory checks. The self-test suites are held for the owner.

### Non-goals

- No change to what any other guard answers for an assignment.
- No other fix of the review's list.
- No merge and no push.

### Limitations

- Other sessions edit other files at the same time: the role agent texts, `tools/workflows/unattended-build.js` and
  `tools/workflows/unattended-unit.js` are not ours.
- No suite runs without the owner's typed opt-in. A direct check of the changed function replaces it.

### Reuse

- 1: the assignment step of `scanCommandHeads`, and its option object.
- 2: `derive_prompt_name` as it stands, and Python's exclusive open.
- 3: the resume probe, its `legs` and `legCount` rule, and `classSlugs`.

## Drawn from the session

Each figure below was measured on 2026-12-23, over the tree at `2199c446a0`.

> Role gate: 796 recorded PowerShell commands replayed, 314 of them holding an assignment, and the scratch copy refused none that the
> old one admitted. The recorded commands hold no refused one, so the planted forms carry the refusal side.
— agent, 2026-12-23

> Prompt names: two threads that derive before either writes leave one file with the old write, and two with the exclusive one.
— agent, 2026-12-23

> Leg names: all 83 recorded review runs of this node whose log states a leg count read the list whole, up to 258 names of 6,891
> characters. The class folder holds 220 entries of 9,258 characters.
— agent, 2026-12-23

## Owner confirmation

Asked: which of the open fixes to start, by the session that ran the review aCountedHours.
Answer: "Start all fixes that can run in parallel, dont wait"
