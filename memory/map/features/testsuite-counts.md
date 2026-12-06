# testsuite counts — every self-test on the bar reports how many assertions actually ran

```toml
feature = "testsuite-counts"
title = "Executed assertion counts, in one shape, against a shrink-only floor"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["testsuite counts (every bar self-test prints one)", "testsuite counts self-test"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["arm-literal-strands-on-message-edit.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/check-testsuite-counts.sh",
  "tools/check-testsuite-counts.test.sh",
  "memory/project/testsuite-count-waivers.txt",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-testsuite-counts.md

## Reuse affordance

seam: `check-testsuite-counts.sh`'s derived-population read — reuse for any gate that must grade
every leg the bar actually runs rather than a list someone maintains; extend via the `grep -oE` over
`tools/gate-legs.json` argv strings, which yields repo-relative paths and needs no JSON parser.

seam: the shrink-only registry pair — reuse for any ratchet that must land green over a
non-compliant population; extend via the two refusals this leg pairs, a row that no longer hides
anything and a row naming something outside the population. Either alone lets the list rot.
