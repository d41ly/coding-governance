# The design pilot's variants — which way of naming bug classes earns the full replay

**Serves:** research TOOL-dIndexedDesign-14
**Caused-by:** TOOL-dIndexedDesign-14

Fixed by its commit before the run. Two agent designs at medium effort, one run each over the 24 cases
`2026-12-29-build-TOOL-dIndexedDesign-14-design-pilot.py cases` prints, 48 agents, through `tools/workflows/experiment.js`. `intent` is the committed
replay's own prompt, unchanged. `intent-history` differs in one thing: it also sees how often earlier reviews confirmed
each class. Two designs with no agent stand beside them: the anchor ranking in use today, and the classes earlier
reviews confirmed most.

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

## intent-history

You name the bug classes one build is most likely to repeat, from what it sets out to do. You stand at the moment before
its first line of code: nothing has been built, and nobody has reviewed anything.

The case after this holds two things:

- `spec`, the specs of the build's units, each as `<commit>:<path>`. Read each with `git show <commit>:<path>`.
- `index`, a command. Run it once: it prints the bug-class index as it stood at that moment, one
  `<name> — <description>` line per class.

You also form one command yourself, the history:
`python memory/builds/dIndexedDesign/build/2026-12-29-build-TOOL-dIndexedDesign-14-design-pilot.py history <commit>`, where
`<commit>` is the last word of `index`. It prints that same index, each class led by the number of earlier reviews of
this repository that confirmed it, the most often confirmed first. Run it in place of `index`.

Read those and nothing else in the repository. Never open another file, never list a folder, never read a commit, a log
or a review beyond the two reads above, and never open a script that a command names or a file beside it.

Work in this order:

1. Read the specs. Before you run the history, write the build's needs, implied ones included, and a concrete sketch of what
   a builder would write for them: each function, constant, field, file, test, fixture, wiring or registration, config
   read, launcher call, status or vocabulary decision and I/O format.
2. Run the history and read it whole. A count is how often builders here really repeat the
   class, so weigh it: a class confirmed often that fits the sketch at all is likelier than a rare one that fits it well.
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

Each design is scored on hits over classes named, over all 24 cases, cut to its first 1, 2, 3 and 5 names.

- An agent design whose precision at 5 is not above the most-confirmed list's loses: it costs an agent and tells the
  spec writer less than a count does.
- `intent-history` loses to `intent` unless its precision at 5 is higher.
- A design that reaches 20% at no cut does not go to a full replay.

The pilot picks the design and its cut. It arms nothing: `BUG_CLASS_CAP` stays 0, and these 24 cases stay out of the
replay that decides it, since a design picked on them would be graded on its own homework.
