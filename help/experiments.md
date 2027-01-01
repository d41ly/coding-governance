# Research and experiments

**What it is.** One harness, `tools/workflows/experiment.js`, answers a design question in one of two ways:

- **Research mode** sends one question to one `gov-researcher` agent and returns the text of a research record.
- **Experiment mode** runs an experiment you declared and committed before the run: one or more variants of a
  prompt, over a fixed set of cases, scored by a program or by a blind judge.

The harness writes nothing. It returns text and data, and the session that called it writes and commits them.
Both modes run as a `Workflow` call, which the spawn guard admits only at the version of the harness that is on
the default branch.

## Ask one question

```
Workflow { scriptPath: 'tools/workflows/experiment.js',
           args: { mode: 'research', slug: '<build>', unit: '<unit id>',
                   question: '<the question>', brief: '<what the answer must respect>',
                   roles, efforts } }
```

`roles` and `efforts` are what the two commands under "Run it" print, for the workflow `research`. `ids` may name
more units the record serves, and `repo` the repository's path.

Write the returned `record` to `memory/builds/<build>/build/<date>-build-<unit id>-research.md` and commit it. It
opens with its `**Serves:**` and `**Caused-by:**` lines and the line `kind: research-return`, which is how the
research view finds it. Where a candidate can only be decided by an experiment, the return names the entry to run.

## Declare an experiment

An experiment is a workflow entry of kind `experiment`. Your own is a `[[workflow]]` row in
`.governance/instructions.toml`, as [role agents](roles.md) describes, with one stage, `subject`, and this table:

```toml
[workflow.experiment]
cases = "memory/builds/<build>/build/<date>-build-<unit id>-cases.json"
variants = ["house-index"]
fan = 4
scorer = "scouted-seam"
reruns = { "house-index.medium" = 1 }
```

- `cases` is a tracked JSON list. At least one case is a control, `"control": true`, unless every case is held out.
- `variants` names the prompts under test. `reruns` says how many times each runs at each effort level.
- `fan` is how many agents run at once, at most your agent limit. Give every experiment the `fan` the runtime kit's
  `experiment` row states for `subject`, 4, or `shape.py --check-rows` names the difference.
- `scorer` names an instance of `replay_scorer.py`. Where no program can score the answers, name `judge` instead, a
  tracked label-key file, and give the entry a second stage, `judge`.

### The variants file

Beside the cases file sits `<cases file's name without .json>-variants.md`, the experiment's pre-registration:

- one `## <variant>` section per variant, the prompt that variant gives;
- `## Returns`, the one shape every variant answers in, always a JSON object;
- `## Losing`, the outcome that loses, written before the run so it cannot be fitted to the result.

In a build folder it is a record too, so it opens with its `**Serves:**` and `**Caused-by:**` lines.

## Run it

Commit the entry, the cases file and the variants file first. Then print the arguments:

<!-- run: no — it reads an experiment entry and committed cases a scratch adopter lacks -->
```bash
python tools/roles/handoff.py experiment-args reuse-bench
python tools/roles/handoff.py harness-args experiment
python tools/roles/handoff.py stage-efforts reuse-bench
python tools/workflows/replay_scorer.py --blind scouted-seam memory/builds/aScoutedSeam/build/2026-10-11-build-TOOL-aScoutedSeam-1-3-cases.json --trees <trees>
```

<!-- usage: script:tools/roles/handoff.py#experiment-args 3b510d7a -->
<!-- usage: script:tools/roles/handoff.py#harness-args 7986365a -->
<!-- usage: script:tools/roles/handoff.py#stage-efforts a9140051 -->
<!-- usage: script:tools/workflows/replay_scorer.py 4f8011a8 -->

They print, in order, `table`, `roles`, `efforts` and `cases`. Hand them to one call:

```
Workflow { scriptPath: 'tools/workflows/experiment.js',
           args: { mode: 'experiment', slug: '<build>', unit: '<unit id>', table, cases, roles, efforts,
                   resultsPath: 'memory/builds/<build>/build/<date>-build-<unit id>-results.json' } }
```

The call runs one agent per case for each rerun, so read the count it logs first: cases times the sum of `reruns`.
Write the returned `results` and `manifest` to two JSON files, the first at `resultsPath`, commit both, and score them
with `replay_scorer.py --experiment <manifest>`. It prints how many answers parsed before it prints any figure. An
answer that is not a JSON object counts as unparsed; the harness never asks again.

With a `judge`, no manifest comes back. The harness returns each arm's answers, one judged object per case, and the
label key, which says which arm stood behind each label. The judge sees labels alone, and they rotate from case to case.

### The case trees

`--trees` is for cases that send an agent into a repository as it stood at some commit. Build the folder once per
machine, from clones of the repositories the cases name:

<!-- run: no — it needs clones of the repositories the cases name -->
```bash
python tools/codebase-map/house_index.py --bench <cases> --src-root <clones> --out <trees>
```

<!-- usage: script:tools/codebase-map/house_index.py 994e06b0 -->

Each case then also holds the path of its `tree`, of its house `index` and, where it has one, of its `core_tree`. In
aScoutedSeam's two files a case with a `core_point_sha` names no `core_repo`, so build from a scratch copy that adds
`"core_repo": "incms"` to those cases, and pass the tracked file to `--blind`.

### A held-out run

Pass the frozen held-out file to `--blind` in place of the cases file, and its path as `heldOut` in the call. The table
stays the same, and the scorer checks that the file has not changed since the commit that froze it.

## The bug-class replay

`bug-class-intent` is this repository's own experiment on its reuse scout. It asks whether a scout that has read what a
unit sets out to do names the bug classes that unit will hit better than the paths the unit touches do.

**Its population.** Every closed code review whose findings carry bug classes and that records the range it read, where a
unit it serves had a spec before the build. Each case is read as the repository stood just before that build's first
code: the scout gets the specs, and a command that prints the bug-class index of that moment. It never gets the review,
the classes the review confirmed, or the classes the paths select. A review that confirmed no class is a control. The
script beside the cases file, whose name ends `-replay-corpus.py`, writes the cases and prints how many reviews it left
out and why; its `check` verb derives them again and names each case that differs.

**Its verdict rule.** A scout names at most five classes. A named class is a hit where a confirmed finding of that
review carries it. An answer that names a sixth class, or one the index does not hold, does not parse: the scorer prints
its case as `unparsed` and goes on. A run passes when every case it was sent parsed, it has more hits than the five classes
the paths rank first, a higher precision than theirs, and a precision of at least 20%. The step is armed only when every rerun passes; the last line
`replay_scorer.py --experiment` prints is `verdict bug-class-intent: armed` or `unarmed`.

**Where the verdict is recorded.** The results and the manifest are committed beside the cases file, and the commit that
acts on them quotes the verdict line. Until then, and after a loss, `BUG_CLASS_CAP` in the memory-tree kit's
`tree_lib.py` is 0: a scout's `## Bug classes` section reads `none`, and one that names a class is refused.

**It was not run.** On 2026-12-29 the owner dropped the step after a pilot of 48 agents: naming classes from the specs did
no better than counting the classes earlier reviews confirmed most. So the cap stays 0. The entry and its cases stay, and
what follows is how to run it if the question is asked again.

**Run it in slices.** Its case list is too long to hand to one call. Pass a slice of what `--blind` prints as `cases` in
each call, then join the slices before you score: put every slice's answers for an arm under that arm in one results
file, and add up its `dispatched` counts in one manifest.

## What is refused

Before any agent starts, the harness refuses a case holding any key but `id` and `input`, a `fan` above the agent limit,
a `reruns` key naming a variant the table does not list, and a variant that shares no level with the first one.

`experiment-args` refuses an entry of another kind, a variants file that is absent, uncommitted or changed since its
commit, and one with a section missing, empty or extra. `--blind` refuses an instance that does not say what an agent
may see of a case, a cases file that is uncommitted or changed, a set with no control, a case without a key its instance
requires, and a missing tree.

## What blinding does not cover

`--blind` hands each agent the keys its instance names and withholds every other. For `scouted-seam` those are `prompt`,
`repo`, `sha_before` and, where the case has one, `slug`; a key you add to a cases file stays withheld until the
instance names it. For `bug-class-intent` it is the case's `input` alone, which may hold only `spec` and `index`. An agent with a shell can still read what it was not handed, so blinding binds the prompt and not
the machine.
