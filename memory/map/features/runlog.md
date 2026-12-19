# runlog — one line grammar for run logs, and one reader every consumer parses

```toml
feature = "runlog"
title = "The line grammar the three run-log producers write, the one reader every consumer parses them through, the one redaction table free text passes through, the extractor that turns a session's transcripts into structural events, the run model that joins every source into one account of one run, the closed-schema record that puts that account in a tracked file, the schema leg that grades every committed record's bytes, and the rendered Skill an agent answers the owner's questions about a run through"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dLoggedFlight-1", "TOOL-dLoggedFlight-2", "TOOL-dLoggedFlight-4",
  "TOOL-dLoggedFlight-5", "TOOL-dLoggedFlight-6", "TOOL-dLoggedFlight-8", "TOOL-dLoggedFlight-9",
  "TOOL-dLoggedFlight-10", "TOOL-dLoggedFlight-12", "TOOL-dLoggedFlight-14", "TOOL-dLoggedFlight-16",
  "TOOL-dLoggedFlight-21", "TOOL-dLoggedFlight-24"]

stage = ["step.test"]

[claims]
gate-legs = ["runlog selftest", "pre-push run-log line", "runlog record schema",
  "runlog skill wiring"]
kits = ["runlog"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = ["runlog"]
gotcha-classes = ["nt-against-a-missing-file-is-true.md",
  "trapped-signal-waits-for-the-foreground-child.md", "fixed-sleep-does-not-place-a-signal.md",
  "staged-break-runs-stale-bytecode.md", "withheld-value-recovered-from-a-derived-one.md",
  "join-key-widened-by-a-shared-location.md",
  "retirement-inventory-misses-readers-by-value.md", "docstring-misnames-a-returned-value.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/runlog/**",
  ".githooks/pre-push.runlog.test.sh",
  ".claude/skills/runlog/SKILL.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-runlog.md

## Reuse affordance

seam: `runlog_lib.parse_line` + `read_journal` — reuse for any consumer of a run log; extend via a new
key, which every reader keeps without a code change, or a new `v`, which `GRAMMAR_VERSIONS` admits.

seam: `runlog_lib.render_line` — reuse for any writer that must fit a line under the cap; extend via
the indexed-field convention (`<base>.<n>` drops into `<base>_more`), never a second truncation rule.

seam: `runlog_lib.resolve_memory_root` — reuse for any shipped tool that must address the memory tree
without spelling its root.

seam: `runlog_lib.render_redacted` + `scan_secrets` — reuse for any free text a tool prints or
classifies; extend via one row in `redaction.tsv` and its id in `CLASS_IDS`, never a second redactor.

seam: `extract.extract_session` + `read_records` — reuse for any consumer of a Claude Code session's
transcripts; extend via a new member of `KINDS` or `CLASSES` with a fixture scenario producing it,
which the self-test demands in both directions, never a second transcript reader.

seam: `model.build_run_model` + `derive_run_starts` — reuse for any surface that reports on a run, and
the run starts for anything keyed on one; extend via a new member of `ANOMALY_KINDS`,
`CONFORMANCE_ITEMS` or `LEDGER_SOURCES` with the fixture that produces it, never a second joiner.

seam: `record.render_record` + `RECORD_SCHEMA` — reuse for anything a public tracked file says about a
run, and `parse_record` for reading one back; extend via a declared class, fact template or table in
the schema, which the renderer and the schema leg both read, never a value rendered around it.

seam: `record.check_records` + `RECORD_RULES` — reuse for grading any committed run record, or every
tracked run's start and window, over the index; extend via a new rule id with the staged fixture that
produces it, which the self-test demands in both directions, never a second grader.

seam: `adopt-runlog.sh` `render_skill` + `check_render` — reuse for any Skill whose paths differ per
repository; extend via a token substituted in `render_skill`, declared in the descriptor's
`placeholders`, and checked for in the render by `check_render`, never a literal path.
