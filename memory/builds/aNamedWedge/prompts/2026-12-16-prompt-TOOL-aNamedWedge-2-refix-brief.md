# Brief — aNamedWedge: TOOL-aNamedWedge-2 second fix pass over the re-review's F2 and the spawn-idiom red

**Serves:** research TOOL-aNamedWedge-2
**Caused-by:** TOOL-aNamedWedge-2

## The prompt

> Also bound the census's `ps -ef` [...] each new check has been seen red.

— the starting session's task, relayed 2026-12-16. The M8 re-review of `be2454bcb..53522fe5c` raised F2 against the
first fix pass (53522fe5c), and a skeptic confirmed it (medium). The main loop's live spawn-idiom leg is red on the
same pass.

## The brief

### Goal

Make the V3 sleep arm able to fail, and bring `run-gates.evidence.test.sh` back under its registered fork count.

### Items

1. F2 · `tools/run-gates/run-gates.evidence.test.sh@53522fe5:1274` and `:1429-1439` — the `ps-sleep` stub writes
   nothing to stdout, so `census.ps` is empty whether or not `tools/run-gates/run-gates.sh@b3c358a1:4938` (`: > "$snap"`) runs on the unknown
   path; the sleep arm passes with :4938 deleted. Have the stub print a `ps -ef` header and one line before it hangs
   (check the AC3 arms that share the stub still hold), then observe the V3 sleep arm red with :4938 removed and
   green on HEAD.
2. Spawn-idiom red · `PYTHONUTF8=1 python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ':!*.test.sh' ':!memory/'`
   exits 1: "tools/run-gates/run-gates.evidence.test.sh: the registry declares 15 site(s) at `cat-file` and the scan
   measures 17". The two sites are in the V3 arm added by 53522fe5c (`kill $(cat "$tmp/ps-sleep.pids" ...)` at :1438,
   and the `$(wc -c < ...)` in its `nope` message). Rewrite them with the class's builtin remedy (`$(<file)`, or no
   substitution at all) so the scan reads at most 15; the registry row is not edited.

### Acceptance

The V3 sleep arm is red with `tools/run-gates/run-gates.sh@b3c358a1:4938` removed and green on HEAD; the AC3 sleep-stub arms still pass; the
spawn-idiom command above exits 0.

### Gates

shell hygiene (a fork spent on builtin work) · run-gates evidence (held, owed) · lexicon naming predicates

### Non-goals

No change to `run-gates.sh`; no registry edit; S2; TOOL-dLinkedLibrary-129 and -130.

### Limitations

The write grant is `tools/run-gates/run-gates.evidence.test.sh`.

### Reuse

The sliced-function V3 arm and the `ps-sleep` stub in place.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
