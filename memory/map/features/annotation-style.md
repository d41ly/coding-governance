# annotation style — the rendered convention for a comment that cites a record

```toml
feature = "annotation-style"
title = "Annotation style: what a code comment citing a governance record must carry"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aKeyedAnnotation-1"]

stage = ["none"]

[claims]
gate-legs = ["annotations", "annotations selftest", "annotations-read self-test"]
kits = []
git-hooks = []
harness-hooks = ["PostToolUse tools/hooks/annotations-read.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["started-mark-outlives-a-finished-run.md"]
guides = ["ANNOTATION-STYLE.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/ANNOTATION-STYLE.template.md",
  "memory/guides/ANNOTATION-STYLE.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-annotation-style.md

## Reuse affordance

seam: the `render_doc` line in `tools/memory-tree/adopt-memory-tree.sh` — add a rendered guide by
adding one conditional line, one descriptor stanza, one pair row and two guard rows.
seam: the one-line test — delete the id and read what is left — as the review question for any
comment that cites a record.
