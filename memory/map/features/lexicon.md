# lexicon — a declared naming vocabulary, gated

```toml
feature = "lexicon"
title = "Naming predicates over a per-repo DECLARATION — a closed verb table, a banned-suffix list and a set-valued case-convention classifier — plus a self-containment refusal, portable into a repo whose language set is unknown"
status = "shipped"
streams = ["tooling", "playbook"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = [
  "lexicon naming predicates",
  "lexicon selftest",
  "lexicon wiring",
  "playbook placeholder catalogue",
  "placeholder-catalogue self-test",
]
kits = ["lexicon"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = ["lexicon"]
gotcha-classes = ["armed-but-unreachable-rule.md", "naming-leg-grades-what-python-named.md",
  "line-keyed-registry-reds-on-a-file-that-grew.md"]
guides = []
backlog-shards = []
lexicon-verbs = [
  "add",
  "arm",
  "cmd",
  "build",
  "check",
  "derive",
  "extract",
  "init",
  "load",
  "main",
  "measure",
  "parse",
  "print",
  "read",
  "remove",
  "render",
  "resolve",
  "run",
  "scan",
  "seed",
  "set",
  "test",
  "write",
]
[paths]
globs = [
  "tools/lexicon/*",
  "tools/check-placeholders.sh",
  "tools/check-placeholders.test.sh",
  "tools/govkit/entries/check-placeholders.kit.toml",
]
symbols = [
  "tools/lexicon/extract_code.py::read_defs_at",
  "tools/lexicon/extract_code.py::extract_text",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-lexicon.md

## Reuse affordance

seam: lexicon.subtokens — reuse to split an identifier into lowercase word pieces across camelCase,
snake_case, kebab, path and digit boundaries, keeping acronym runs intact; extend by calling
`leading_verb` when the FIRST token is the question, and note that an identifier with no word
characters returns `""` and must be treated as ungradeable rather than as a violation. Do NOT reach
for it to answer a CASE question — it lowercases, so `BuildIndex` and `build_index` are one string
after it; `classify` in the same module is the sibling for that, returning the SET of case forms an
affix-stripped core satisfies rather than a single label.
seam: lexicon.text-keyed-waivers — reuse the shape whenever a waiver registry must survive edits to
the file it waives: key each row on the MATCHED TEXT, red when a row's text is absent from the
current findings, and never on `<path>:<line>`, which unpins on any edit above the waived line.
seam: check-placeholders.subject-split — reuse whenever a predicate is true of a RENDER but false of
the SOURCE that generates it: put the source-side question on the bar and give the render-side
question an explicit target-pair argument exercised only by fixtures, so neither mode can be pointed
at the population it would be wrong about.
