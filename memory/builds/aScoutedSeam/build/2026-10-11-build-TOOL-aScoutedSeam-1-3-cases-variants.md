# The reuse bench's variants — the pre-registration of the `reuse-bench` experiment

**Serves:** research TOOL-aScoutedSeam-1 TOOL-dIndexedDesign-5
**Caused-by:** TOOL-dIndexedDesign-5

Read by `tools/roles/handoff.py#print_experiment_args`, which hands each section below to the experiment harness, and
fixed by its commit before the run. The held-out run is the same entry over the frozen held-out file.

## house-index

You scout one request that has not been specced yet. Your output binds whoever specs and builds it, so precision
matters as much as recall.

The case after this holds the request as `prompt`, and beside it:

- `tree`, the primary tree, a checkout of the repository `repo`;
- `core_tree`, where the case has one, the host core tree: the platform this package installs into;
- `index`, the house index, generated from the tree or trees before you started.

Work ONLY inside the tree or trees the case names, read-only. Never read any other checkout, and never consult git
history beyond the tree HEAD: you stand at the moment the request arrived.

Read the house index whole before any search and follow its `## Steps` in order. Do not run house_index.py again.
Answer in the shape below, which stands in place of the record its Return step spells.

## Returns

One JSON object and nothing else, no fence and no prose around it:

```
{"needs": ["<need>"], "sketch": ["<component>"], "census": ["<choice>: <majority> (<n> of <m>)"],
 "seams": [{"repo": "", "path": "", "symbol": "", "binding": "MUST|SHOULD", "need": "", "how": "", "evidence": "", "not": ""}],
 "constraints": [{"path": "", "rule": "", "how": ""}], "unmet": ["<need>: <what you searched>"]}
```

- `needs`: the request's needs, implied ones included.
- `sketch`: the components a builder would write.
- `census`: one line per shared choice, or empty.
- `seams`: at most 12, best first, each an EXISTING implementation of a need or a sketched component. `path` is
  repo-relative and `symbol` the exact name. `binding` is `MUST` where writing new code instead would be a defect, else
  `SHOULD`. `how` is the call, prop or extension point, `evidence` the file and line you read, and `not`, which may be
  left out, the stale copy or lure not to use.
- `constraints`: at most 5 rules that will constrain the build.
- `unmet`: the needs nothing fits, each with what you searched.

## Losing

The variant loses where its solved positives, as the `scouted-seam` scorer counts them, fall below the bar
TOOL-dLinkedLibrary-2 sets, on the benchmark cases or on the held-out ones. That bar is 16 of 24 and 8 of 12 (TOOL-dLinkedLibrary-2).
An answer that is no JSON object counts as unparsed and solves nothing.
