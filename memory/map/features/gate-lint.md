# gate-lint — source-hygiene scans over the languages whose failures are SILENT

```toml
feature = "gate-lint"
title = "Three scanners for the failure modes a reader cannot see: PowerShell's decoding traps, a shell loop that blocks forever, and Python text IO that decodes with the locale"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aLeakedHandle-1", "TOOL-cListedCensus-1"]

stage = ["step.test"]

[claims]
gate-legs = [
  "shell hygiene (a loop fed by a command substitution)",
  "shell-hygiene selftest",
  "encoding posture (text IO names its encoding)",
  "shell hygiene (a location probe asked from a moved directory)",
  "shell hygiene (a fork spent on builtin work)",
  "shell hygiene (a fixed-name temp renamed into place)",
  "shell hygiene (a stage committed with no staged-diff test)",
  "spawn budget (forks per hot entrypoint)",
  "encoding posture (an entry point writes stdout as UTF-8)",
  "encoding posture (JavaScript text IO names its encoding)",
  "cleanup posture (a tree removal that swallows its error)",
  "shell hygiene (a backslashed path handed to bash)",
  "shell hygiene (a quoting hazard)",
  "portability (shell lines only shrink)",
  "portability (execution-sensitive files are LF by class)",
  "powershell hygiene selftest",
  "portability (the interpreter floor, run for real)",
  "portability (a bare shell name launched)",
  "portability (a relative path across drives)",
]
kits = ["gate-lint"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["a-gate-that-walks-the-repo-root-reads-other-worktrees.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/gate-lint/*",
  "memory/project/substitution-fed-loops.txt",
  "memory/project/encoding-posture-sites.txt",
  "memory/project/location-probe-waivers.txt",
  "memory/project/spawn-idiom-sites.txt",
  "memory/project/fork-ceilings.txt",
  "memory/project/encoding-stdout-sites.txt",
  "memory/project/encoding-js-sites.txt",
  "memory/project/path-literal-sites.txt",
  "memory/project/quoting-sites.txt",
  "memory/project/shell-role.txt",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-gate-lint.md

## Reuse affordance

seam: `sh_hygiene.scan_file` — reuse for any per-line shell source classifier that must tell a
heredoc, a here-string and a process substitution apart; extend via the `CLASSES` table, which is
what both the report and the gated set are derived from, so a new class is one row and no second
list.

seam: the delimiter-keyed registry pair (`read_registry` + `check_registry`) — reuse for any ratchet
that must land green over a non-compliant population without keying on a line number; extend via the
`DELIMITER` shape test, which is the whole of the malformed-key refusal.
