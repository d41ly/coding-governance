# Brief — aNamedWedge: gate the awk -v listing class, and name the wedged pid

**Serves:** research TOOL-aNamedWedge-1 TOOL-aNamedWedge-2
**Caused-by:** TOOL-aNamedWedge-1

## The prompt

> Two gaps in the coding-governance kits, found when one wedged process blocked a build's landing on node a for about 18 hours. 1. Gate the `awk -v` size class. [...] Run a predicate over the real tree for `-v` assignments whose value comes from a whole-repo listing (`git ls-files`, `git log`, `find`) or an unbounded variable. Turn it into a gate-lint leg, or a bug-class checklist entry if no gate fits. See it red on a planted case, and name what it does not check. 2. Detect a wedged process. [...] Add a bounded per-pid `/proc` probe, or extend `owner.py`'s `read_msys_identities`, so a blind sweep names the wedged pid. Also bound the census's `ps -ef` in `tools/run-gates/run-gates.sh` `measure_foreign`. That's ask TOOL-dLinkedLibrary-131: read through a file, not a pipe, because a killed `ps` keeps the pipe open. [...] Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`.

## The brief

### Goal
Close the two kit gaps the node-a wedge of 2026-12-15 exposed: a shell-hygiene class refuses an awk `-v` value bound from a whole-repo listing, and a blind Git Bash identity read names the msys pid it hung on while run-gates' census reads `ps -ef` bounded through a file.

### Items
1. TOOL-aNamedWedge-1: a BANNED class inside the existing `--spawn-idioms` mode of `tools/gate-lint/sh_hygiene.py` (not a new leg: `memory/gotchas/a-new-leg-trips-a-growing-set-of-meta-gates.md`), refusing on the product population an awk `-v NAME=` whose value is `$VAR`/`${VAR}` bound in the same file by `VAR=$(…)` running a whole-repo listing (`git ls-files|log|ls-tree|grep|rev-list|diff`, `find`), or an inline `-v NAME="$(…)"` running one; a substitution reduced to a scalar (`grep -c`, `wc -l|-c`, `head -1`/`-n 1`, `-1`, `--max-count`) is no site. Port `03db9e950`'s hunk of `tools/check-dead-paths.sh` (the list on a process-substitution file) to main, byte-identical, so the ban lands green and dLinkedLibrary's merge stays clean.
2. TOOL-aNamedWedge-2: `owner.py`'s `MSYS_BODY` prints `r␟pid␟winpid␟ppid␟sid` before the `status` read; `run_shell` keeps a timed-out read's partial stdout; `read_msys_identities` on a timeout takes the in-flight row's pid, runs a bounded per-pid probe of that pid's `status` and `environ`, and raises a refusal naming it (wedged when the probe also times out, a slow host when it answers). The read stays blind. `run-gates.sh`'s `measure_foreign` writes `timeout -k 1s <bound> ps -ef` to a file under the run's scratch where `CEILINGS_LIVE=1`, reads the file, and records `unknown` on any non-zero exit.

### Acceptance
1. `sh_hygiene.py --selftest` holds a planted `x=$(git ls-files)` + `awk -v t="$x"` that reds, its `grep -c` twin and a comment spelling that do not; the live spawn-idiom leg reds on `tools/check-dead-paths.sh@c532a99a:150` with the port reverted and is green with it.
2. A `selftest.py` test whose `BASH_ENV` rc hangs the Nth row's `mapfile` sees a refusal naming that row's msys pid, as wedged when the probe hangs too and as not wedged when it answers; seen red against the unchanged `owner.py`. The `run-gates.evidence.test.sh` AC3 loop gains a sleeping `ps` stub whose legs read `unknown` with the run ended inside its bound; an extracted `measure_foreign` hangs unchanged and returns `unknown` changed.

### Gates
The full bar, `bash tools/run-gates/run-gates.sh`, through `tools/push-main.sh`; the held suites `process-monitor census selftest`, `shell-hygiene selftest` and `run-gates.evidence.test.sh` are OWED without the owner's `slow suites:`.

### Non-goals
TOOL-dLinkedLibrary-129 (a stopped bar leaves its tree alive) and -130 (gates-green routes a wedged host's timeouts as OWN); killing or reaping a wedged process; skipping a wedged pid to un-blind the read; any new gate leg; landing dLinkedLibrary.

### Limitations
A build that edits `run-gates.sh` reads every red OWN under attribution (manifest dated correction 2026-11-08). The held self-test suites run only on the owner's typed opt-in. Never kill a process the run's ledger does not hold. Node a: give git forward-slash paths.

### Reuse
The `--spawn-idioms` banned-class seam (`SPAWN_CLASSES`/`SPAWN_BANNED`/`SPAWN_REMEDY`, product-only grading) and its selftest; `owner.py`'s `run_shell` job bound, `extract_msys_rows` and the `BASH_ENV` rc seam the existing `selftest.py` MSYS tests use; `CEILINGS_LIVE` and the `timeout -k` precedent at the reap call in `run-gates.sh`. Recall (`query.py`) crashed at import (`instruction_units.py` dataclass, `sys.modules` None), so no records were returned.

## Drawn from the session

> on the PRODUCT population (no `*.test.sh`, no `memory/`) the predicate leaves exactly one site, `tools/check-dead-paths.sh@c532a99a:150`; 464 awk-line `-v …=$` sites in 51 tracked shell files; the other hits are `tools/unattended/pass-tree.test.sh@fb7f8de7:149` (a pathspec-narrowed fixture), `tools/run-gates/run-gates.test.sh@f010fc0e:3139` (one line) and `tools/unattended/unattended.sh@2995a89a:3317` (a `grep -c` scalar)
— agent, 2026-12-16 kickoff survey at BASE cbfe5ed8

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
