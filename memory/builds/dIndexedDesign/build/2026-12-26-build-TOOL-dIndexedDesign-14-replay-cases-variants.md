# The bug-class replay's variant — the pre-registration of the `bug-class-intent` experiment

**Serves:** research TOOL-dIndexedDesign-14
**Caused-by:** TOOL-dIndexedDesign-14

Read by `tools/roles/handoff.py#print_experiment_args`, which hands each section below to the experiment harness, and
fixed by its commit before the run. The cases are in the file beside this one, which the replay's corpus instrument writes.

## intent

You name the bug classes one build is most likely to repeat, from what it sets out to do. You stand at the moment before
its first line of code: nothing has been built, and nobody has reviewed anything.

The case after this holds two things:

- `spec`, the specs of the build's units, each as `<commit>:<path>`. Read each with `git show <commit>:<path>`.
- `index`, a command. Run it once: it prints the bug-class index as it stood at that moment, one
  `<name> — <description>` line per class.

Read those and nothing else in the repository. Never open another file, never list a folder, never read a commit, a log
or a review beyond the two reads above, and never open the script that `index` names or a file beside it.

Work in this order:

1. Read the specs. Before you run `index`, write the build's needs, implied ones included, and a concrete sketch of what
   a builder would write for them: each function, constant, field, file, test, fixture, wiring or registration, config
   read, launcher call, status or vocabulary decision and I/O format.
2. Run `index` and read it whole.
3. Name at most five classes whose act those needs and that sketch could repeat. A class is an act a builder performs,
   such as amending a rule, answering one question in two places or writing a check that finds nothing, so match the
   act and never a path or a word the two texts share. Give each its reason: the need or the sketched piece, and how
   building it could repeat the class. Fewer than five is better than a class with a thin reason, and none is an answer.

## Returns

One JSON object and nothing else, no fence and no prose around it:

```
{"needs": ["<need>"], "sketch": ["<piece>"], "classes": [{"name": "<index name>", "why": "<reason>"}]}
```

- `needs`: the build's needs, implied ones included.
- `sketch`: the pieces a builder would write.
- `classes`: at most five, the likeliest first, each `name` spelled exactly as the index prints it. An empty list says
  that none applies.

An answer naming more than five classes, or a class the index does not hold, refuses the whole score.

## Losing

The step loses unless every rerun of `intent` passes three tests over the cases every rerun answered, as the
`bug-class-intent` scorer counts them against the five classes the path anchors rank first (TOOL-dIndexedDesign-14):

- its hits, the named classes a confirmed finding of the case's review carries, exceed the anchors' hits;
- its precision, hits over classes named, exceeds the anchors';
- its precision is at least 20% (TOOL-dIndexedDesign-14).

A loss is an outcome and not a surprise: the step then stays unarmed, no scout is told to name a bug class, and
`BUG_CLASS_CAP` stays 0. An answer that is no JSON object counts as unparsed, and its case leaves every arm's figures.
