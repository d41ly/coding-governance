# run-gates — the merge bar as a deployable kit

```toml
feature = "run-gates"
title = "The gate runner, its harnesses, and the adopter that keeps a target's verdict reader honest"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aPacedTurnstile-1", "TOOL-aPacedTurnstile-2", "TOOL-aPacedTurnstile-4", "TOOL-aPacedTurnstile-5", "TOOL-aPacedTurnstile-6", "TOOL-aPacedTurnstile-3", "TOOL-aPacedTurnstile-7", "TOOL-aPacedTurnstile-16", "TOOL-dLoggedFlight-3"]

stage = ["step.test"]

[claims]
gate-legs = ["run-gates gov canary", "run-gates adopter e2e", "run-gates wiring",
  "profile-bar selftest",
  "every held leg is budgeted, every budget row resolves", "run-selftests self-test",
  "selftest harness self-test", "extract-arms self-test",
  "leg ceilings clear their evidenced maximum", "run-gates run-log line",
  "receipt sync (installed files match the receipt)", "pre-push bar self-test",
  "held-halves selftest", "measure-legs selftest",
  "python reads (a name never bound, an import outside its guard)",
  "gate-leg conformance", "leg-factory selftest", "product-test contract (tests.product)",
  "slow suites carry the opt-in block"]
kits = ["run-gates"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["bounded-through-a-pipe-is-unbounded.md", "a-runner-knob-owes-a-push-class.md",
  "hookspath-resolves-into-another-checkout.md",
  "ab-arm-never-did-the-work.md",
  "empty-field-collapses-unless-it-is-last.md",
  "suite-invalidated-by-a-commit-under-it.md",
  "fixture-removes-the-path-under-test.md",
  "format-derived-from-arity.md",
  "worktree-crlf-outside-the-gated-population.md",
  "a-new-leg-trips-a-growing-set-of-meta-gates.md",
  "signal-trap-runs-the-exit-handler-twice.md",
  "async-job-starts-with-sigint-ignored.md",
  "decision-re-derived-by-a-second-process.md",
  "canary-waits-on-a-rendezvous-not-a-clock.md", "sweep-issues-no-cost-verdict.md",
  "changed-mode-selection-ignores-doc-reads.md",
  "fail-count-reads-a-pattern-the-row-never-prints.md",
  "hand-typed-count-of-an-enumerated-population.md", "inherited-env-retargets-a-check.md"]
guides = ["MERGE-BAR.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  ".githooks/pre_push_bar_selftest.py",
  "tools/run-gates/run-gates.sh",
  "tools/run-gates/run-selftests.sh",
  "tools/run-gates/lib-attribute.sh",
  "tools/run-gates/run-selftests.test.sh",
  "tools/run-gates/selftest-budgets.txt",
  "tools/run-gates/derive-ceilings.py",
  "tools/run-gates/ceiling-evidence.txt",
  "tools/run-gates/ceiling-margin.txt",
  "tools/lib/lib-selftest.sh",
  "tools/lib/lib-selftest.test.sh",
  "tools/lib/extract-arms.sh",
  "tools/lib/extract-arms.test.sh",
  "tools/run-gates/adopt-run-gates.sh",
  "tools/run-gates/kit.toml",
  "tools/run-gates/profile_bar.py",
  "tools/run-gates/profile_bar.test.sh",
  "tools/run-gates/bar-wall-evidence.txt",
  "tools/run-gates/precommit.py",
  "tools/run-gates/product_tests.py",
  "tools/run-gates/gate-profiles.txt",
  "tools/run-gates/gate-fingerprint.sh",
  "tools/run-gates/run-gates.runlog.test.sh",
  "tools/run-gates/run-held-wsl.sh",
  "tools/run-gates/held_halves.py",
  "tools/run-gates/windows-only-legs.txt",
  "tools/run-gates/measure_legs.py",
  "tools/run-gates/fixtures/measure-legs/*",
  "tools/run-gates/post-merge.sh",
  "tools/run-gates/owed_rows.py",
  "tools/run-gates/py_reads.py",
  "tools/run-gates/pass_shell.py",
  "tools/run-gates/attr_cache.py",
]
```

## Constraints & why

- A bar refuses stale outputs first (TOOL-aPrimedIndex-3).
**The run record, and why the completion file is NOT in it.** Every run writes
`<git-dir>/gate-run/<run-id>/` — a header before dispatch, one TSV row and one redacted output copy
per leg, a verdict last — and the verdict's ABSENCE is the crash signal. The `.rc` completion file
deliberately stays in the `mktemp -d` scratch. It is the DISPATCH SUPPRESSOR: the loop skips any leg
that already has one, so a leftover makes the runner skip a leg and print it green. A scratch name
nothing outside the process can predict cannot be planted, while a run directory has a nameable path
and the runner accepts a pinned id through `GATE_RUN_ID`: in the record, a planted `<i>.rc` would
suppress its leg and the run would report the plant's verdict as the leg's own. A pin names ONE run: the runner drops `GATE_RUN_ID` from its
environment once read, because the pre-push hook exports one and every leg would otherwise inherit
it, and a nested runner a leg starts would reuse one directory for every bar (TOOL-dLoggedFlight-4).

**Every bar leaves one run-log line, from the EXIT trap and from nowhere else.** `cleanup` appends one
`ev=once` line to `runlog/gates.log` under the git common dir, every value read back from the run
record so the line cannot disagree with it. A guard makes it once per process: each signal trap runs
`cleanup` and then exits into the EXIT trap, which runs it again, the class
`signal-trap-runs-the-exit-handler-twice`. The line is evidence and never an input, so a failed write
is one stderr line that moves neither the exit code nor stdout, and `GOV_RUNLOG=0` turns it off. Its
suite launches the INT bar through `timeout`, because an `&` job starts with SIGINT ignored and bash
cannot trap it, the class `async-job-starts-with-sigint-ignored`. `TOOL-dLoggedFlight-3`.

**One store, because a second would break its other reader.** `gate-ledger.tsv` is the only timing
store, and its field 2 is the duration the runner's dispatch parser reads. `profile_bar.py` snapshots
the store's mtime around a run and REFUSES when it did not move, so a runner that wrote a second path
instead would make `profile-bar selftest` refuse on every invocation.

**CLEAN means porcelain EMPTY, untracked included.** Of the full-green stamp's five preconditions
this is the one a reader gets wrong: `git diff --quiet` is blind to an untracked file, so a stamp over
a tree with a `??` line records a porcelain component no at-a-rev fingerprint reproduces, forcing the
full bar forever while claiming the record describes a different tree. Safe, permanent, and it reads
as caution.

**The runner owns its scratch, and a moved tree is its own exit.** `WORK` is a named `gate-work.*`
dir under the ambient `TMPDIR` with an `owner` record (pid, common dir, epoch), and every leg's
`TMPDIR` points into it, so a SIGKILLed bar's leak is swept by the next bar once its pid is dead —
only this repository's, and never a dir whose owner it cannot read. `TMPDIR entries <n>` prints the
ambient count once per bar. A relatively started runner re-execs through its absolute path so the
process-monitor fence can attribute it. A bar over a tree that moved exits 3, `TREE MOVED`, unless a
leg failed, which stays RED and names the move. The canary's width arm and the run-log suite's
failed-append arm compare whole outputs, so both keep the count line stable.
`TOOL-dDerivedDocket-25`.

**A fired ceiling is deferred, not failed, and exit 0 needs a written verdict.** `check_ceiling_fired`,
the predicate the red attribution reads CONTENDED by, defers a leg to ONE serial retry after the pool
drains, inside the wall; a pass counts green and `retried`, and a second timeout is HOST (exit 4) when
a spawn then costs more than `GATE_HOST_RATIO` times the clone's `gate-spawn-floor` as read before the
bar measured. The reap is keyed on `timeout`'s PROCESS GROUP, because a descendant outliving the leg
is reparented off every ppid chain and keeps only its group id; a walk rooted at the worker kills the
worker. Retry files sit beside the first attempt's, so the attribution still reads the first. An
empty manifest and an unwritten verdict file are REFUSED, and the pre-push hook reads `verdict GREEN`
after every exit 0. Two whole-output readers filter the timestamped `gate queue: acquired` line.
`TOOL-dDerivedDocket-26`.

**A leg declares what it reads beyond its inputs, and the declaration is the reuse key.** Each
`reads` class, `history`, `base`, `clock` or `remote`, puts one fact into the key, and a legacy
`impure` reads as `remote` and never reuses. The manifest is the population and the README's reuse
section the rule, never this page. `TOOL-aSparedSpawn-13`.

**One leg here grades the DEPLOYER's work rather than the runner's.** `receipt sync` reads
`.governance/install.json` and reds when an engine row's file is missing or no longer hashes to its
recorded sha256, unless the mismatch is EOL-ONLY: `git hash-object` over the working file
yields the row's `oid` while the raw bytes do not, the
rule `govkit check` applies, so a CRLF copy under an `eol=lf` pin is clean and a real edit still reds
(`TOOL-aLevelledCopy-1`). It lives here because every adopter installs this kit; the reader that already
answers the question needs a gov checkout beside the target, so it never runs on an adopter's bar.
It is the INTEGRITY arm alone, and the README names the fields and rows it does not grade. In THIS repository it always takes its announced-skip path, because there is no receipt here, so
its four built-in fixture arms are the only part of it any gov bar grades. TOOL-cMendedVintage-6.

**The manifest does NOT travel, and the canary that grades it splits in two.** A target's leg list is
emitted from the selected kits' `[[gate_leg]]` blocks; seeding an adopter with gov's leg names is
`memory/gotchas/pin-copied-from-another-corpus.md`. So `run-gates.test.sh` SHIPS and asserts only what
is true in any tree, while `run-gates.gov.test.sh` takes every arm keyed on this repo's corpus and is
withheld from the payload by a `project-owned` rule, as the memory-recall kit's recall-floor split
is. The gov-only file is a leg on gov's bar and an
`[[exempt_leg]]` row in the registry; it is deliberately NOT a `[[gate_leg]]` in `kit.toml`, because a
descriptor row naming a leg a target's manifest cannot carry is exactly what reds the deployer's
selfcheck.

**The gov-only harness REFUSES rather than passing on a foreign corpus.** It asserts a witness leg
name and exits 2 when the manifest is not gov's. Passing quietly elsewhere is the split failing
open: every arm inside would pass by finding nothing.

**Membership is decided by GIT IDENTITY, never by comparing path strings.** The adopter asks git for
the toplevel from inside the kit dir and from inside the target, and compares those two answers.
Under MSYS one directory has two spellings — a `/tmp/...` mount and the `/c/Users/.../Temp/...` it
resolves to — and mount points are not symlinks, so a prefix strip across the two reports a kit
sitting INSIDE the target as being outside it.

**The pool's knobs are DECLARED, and no knob may make the bar check less.** `gate-profiles.txt`
maps detected cores and RAM to a named row; the FIRST row satisfying both thresholds wins and the
last row is a zero-threshold catch-all, so unknown hardware is matched rather than special-cased.
Cores alone are the wrong question: each heavy leg builds its own scratch repo, so a many-core box
with little RAM thrashes at full width. A knob may cost SPEED or convert a hang into a bounded RED,
never turn a leg into a pass or a skip, and the bound holds the clock as well as the verdict
(`bounded-through-a-pipe-is-unbounded`). The runner declares the implemented set
and the shipped canary PINS the same set separately, so a new knob reds until an author edits the pin
and reads the rule. An ABSENT table falls back to the built-in formula and is the documented
rollback; a MALFORMED one refuses, because a silently ignored knob is a knob the operator believes
they set. Matching NOTHING refuses too, a state distinct from absent.

**`--check` is the join nothing else asserts.** A target's `[gate_runner]` declaration names the line
heads the deployer matches to read verdicts; those heads are strings in the runner's own `printf`
calls. When the runner's output moves and the declaration does not, the deployer reports a bar that
ran nothing — silently, because "no lines matched" and "no legs ran" are one observation to a reader.

**A held suite's verdict is ATTRIBUTED, not absolute.** `run-selftests.sh --attribute <R>` runs each
selected suite at the working tree AND at R's copy in a detached worktree, and reports NEW,
INHERITED and FIXED sets of normalised FAIL lines, because a suite can be red at any base for causes
filed elsewhere. Exit 1 is a NEW FAIL, a DEAD PROBE at L or an L-side OVER BUDGET, never an inherited
one; consumers read the `verdict clean` token. SETS, NOT COUNTS: a fix plus a new failure nets to
zero, and a dead side reads everything at L as NEW, failing toward noise. The R-side set is cached
per (R, suite, suite blob at R) after a COMPLETED run, so a miss costs double once per pair.
`TOOL-dDerivedDocket-1`.

**A red BAR leg is attributed too, and it is REPORT-ONLY.** `GATE_ATTRIBUTE=<R>` re-runs each red
leg alone at R from a detached worktree and prints a `GATE attr` line per red leg — OWN, INHERITED,
MIXED, CONTENDED or DEAD PROBE — plus an `attribution` file in the run record; no exit code moves.
The normaliser and the worktree runner are ONE sourced file, `lib-attribute.sh`, which both runners
load only on the path that attributes, so a runner copied alone still runs every other mode. R's row
supplies BOTH ends' `signature`, so a branch cannot choose its own grader, and a diff touching the
runner, the fingerprint helper, the pre-push hook or that file reads every red OWN (KF3). The
pre-push hook exports the REMOTE sha as R, because a "not mine" claim measured against a base the
world moved past is indistinguishable from one nobody measured. `TOOL-dDerivedDocket-23`.

**An INHERITED leg is aged and owned, and a landable red is stamped apart.** Under `GATE_INHERITED_RED_MAX_AGE=<n>` each INHERITED leg runs once more at R~n and, when not red there, a first-parent bisection names the landing that introduced it; a probe that cannot answer, a no-`signature` leg red there without every non-blank line of L's output included, reads `age unproven`; the three columns go before the reason. The age decides no landing (`TOOL-dUnstuckLanding-16`): under an exported `land` with every red leg INHERITED, at any age and with or without a bound, `gate-inherited-green` records R and `max_age`, empty when none was handed, and never touches `gate-full-green`. The pre-push hook reads the policy at the remote sha, trusts that stamp only at the same R and bound, and lands an inherited-only red on an unmoved tree. `TOOL-dDerivedDocket-24`.

**`--print-profile` carries a backstop's two terms.** `queue` is `TS_MAXWAIT`, derived above the verb's exit so it never reads 0, and `ceiling_max` the manifest's largest positive ceiling by the parse's own predicate: `-` for none, absent for a manifest that will not parse. The unattended driver sizes its bar's backstop from them. `TOOL-dDerivedDocket-27`.

**Only a census-clean reading argues a ceiling.** A `.leg` row's eighth field, `foreign`, is the most foreign gate-work trees the run's `census` saw, or `unknown`; it misses other load and Windows processes no MSYS shell spawned. `derive-ceilings.py` sets the rest aside as `contended` or `uncensused`; `--observed` stays admitted, uncensused. `cleanup` stops the turnstile ticker later censuses counted. `TOOL-aGraftedHelix-5`.

**A dispatch waits out memory pressure, and every wait ends.** `mempause` holds the next leg while used memory is above its row's threshold and a leg runs; the `mempause_sh` block both dispatchers carry releases it `fell`, `drained`, `unread`, `bound` or `wall`, so a pool narrows and never deadlocks. Each episode is a `pauses` row, and `derive-ceilings.py` sets its legs' readings aside as `paused`. `TOOL-aGraftedHelix-7`.

**A leg is HELD by `subject == kit` OR `chunk == selftests`, and the summary names that rule.** It
runs only under `GATE_SELFTESTS=1`; `GATE_FULL` lifts guards, never the hold. An adopter's manifest
carries no `chunk`, so there only `subject = kit` holds, hence `N held: subject kit or chunk
selftests` rather than "every self-test" (`TOOL-aBenchedProbe-2`).

**A doc-only push runs only the legs whose doc reads moved.** `GATE_DOCS_BASE=<rev>` (not under
`GATE_FULL`) skips a leg whose declared `doc_reads` did not move; an undeclared leg falls through to
its guard. The deployer carries a kit leg's `doc_reads` at run-gates 1.25+ and its `ceiling` at 1.2+
(`TOOL-dThriftyLanding-1`, `DEPL-aBenchedProbe-2`).

**A full green earned in any worktree serves every push.** A linked worktree's green also lands in a
separate `.shared` slot in the common dir, never over the primary's own stamp; the push boundary reads
it last and validates it with its own predicates. One slot per clone: last writer wins, costing a
saving, never a verdict (`TOOL-dThriftyLanding-2`).

**The remote is asked through the ladder, never spelled.** The runner inlines the gov lib's remote
ladder byte-identically, so no probe reads a literal `origin` (`TOOL-dLadderedRemote-2`).

**The host turnstile has its own dossier,** `run-gates-turnstile.md`: how many bars a host admits,
the docs key, and what two concurrent bars of one repository share. It moved out at this file's cap.

**The held tier can split across hosts, and only the combiner stamps it.** `run-held-wsl.sh` runs the Windows-only held legs natively and the rest in WSL from an ext4 mirror, each half a plain runner over a partition. `held_halves.py --combine` refuses a missing, moved or mismatched half and alone writes `held-green`, which no boundary reads. `TOOL-aSparedSpawn-5`.

## Shared seams

**The inlined `resolve_python` block.** Between the `>>> resolve_python` / `<<< resolve_python`
markers in the runner and in both shipped harnesses, byte-identical to
`tools/lib/resolve-python.sh`. The parity gate derives its copy population by GREPPING for that
opening marker, so pasting the block enrols a new copy with no table row or gate edit.

**The `GATE_LEGS` seam.** Without it the only way to exercise the runner is against the repo, which
re-runs the whole bar recursively and clobbers the live summary mid-run. The runner exports it to
every leg, so a bar over a SUBSET of legs hands the subset to every leg that reads it as its subject:
the gov canary refuses one and the shipped canary grades one. `run-held-wsl.sh` therefore runs each
partition row through its `--leg` shim, which unsets it before `exec`. `TOOL-aSparedSpawn-5`.

**The manifest derivation.** Four lines carried identically by the runner and both harnesses, and the
gov-only canary asserts that identity as SOURCE PARITY rather than by recomputing it, which would be
`two-answers-to-one-question` inside the arm written to prevent it.

**The `[gate_runner_seed]` table in `kit.toml`.** The seed `govkit intake` emits a target's own
`[gate_runner]` declaration from, resolving path tokens ONLY: the runner's `{name}` placeholder passes
through verbatim, because that substitution is the runner's and not the deployer's.

## Reuse affordance

seam: `KITDIR`/`ROOTN`/`KITREL`/`LEGS_FILE` — the four-line prefix derivation; reuse whenever a kit
file must resolve a sibling of its own install dir, and extend by copying the block verbatim so the
gov canary's source-parity arm keeps covering it.
seam: `GATE_LEGS` — reuse whenever a harness must drive the real runner without re-entering the bar;
extend by pointing it at a fixture manifest, never by adding a second seam.
seam: `[gate_runner_seed]` — reuse for any kit that needs a target-side declaration emitted at intake
time; extend by adding keys the deployer resolves, leaving runner-side placeholders untouched.

## Affordances

- **Regenerate every declared output** — `bash tools/run-gates/run-gates.sh --regen`; `--regen-check` writes nothing.
- **Check a target's declaration** — `bash tools/run-gates/adopt-run-gates.sh --check`, which reports
  NOT ADOPTED and exits 0 where no target declares one.

## Gaps

- The shipped canary's selection arms drive a FIXTURE table they write, not `gate-profiles.txt`,
  which an adopter tunes; only the pinned-knob-set arm reads the shipped table. So nothing observes
  a gov threshold drifting from gov's hardware, and a malformed shipped table reds one arm only.

- `adopt-run-gates.sh` has no WRITE path today: the `[gate_runner]` declaration is emitted by
  `govkit intake` from this kit's `[gate_runner_seed]`, because a declaration written at configure
  time cannot reach the same run's leg-emission step. The adopt verb exists for `--check`.
- A refusal between the EXIT trap and the header writes a run-log line with the header's keys empty,
  `wt` among them, so the run model can join it to a run by time and never by worktree.
- The descriptor's declared `[[gate_leg]]` guards and gov's manifest rows for the same leg names are
  joined by NAME only — `govkit selfcheck` never compares the two guards, so they can diverge with
  every gate green. `TOOL-aPacedTurnstile-12`.
