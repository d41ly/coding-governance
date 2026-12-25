# Attributing a red bar, and the attribution cache

**What it is.** A red bar names the legs that failed, never whose failure each one is. Attribution
answers that against a base `R`, normally the landing base: for each red leg it says whether the red
was already there at `R` (`INHERITED`), is yours (`OWN`), or both (`MIXED`), or comes from files
your commit does not hold (`ENVIRONMENT`). It changes no exit
code: a red bar stays red. The policy key `verdict.blocks` decides which of those reds blocks a
landing.

Each bar that runs on a clean tree keeps every leg's verdict at its commit. That store is the
attribution cache. An attributed bar reads a red leg's verdict at `R` from the cache before it
re-runs anything there.

## How to attribute a red bar

Set `GATE_ATTRIBUTE` to the base and run the bar as usual: <!-- usage: script:tools/run-gates/run-gates.sh d51671ee -->

<!-- run: no — it runs the whole merge bar, and a scratch repository has no leg to attribute -->
```bash
GATE_ATTRIBUTE=origin/main bash tools/run-gates/run-gates.sh
```

The pre-push hook sets it for you, to the remote's sha for the default branch. Each red leg gets
one line, then a summary:

```text
GATE attr  lexicon naming predicates  INHERITED · offenders 3 · at 1a2b3c4d · from R's cached run 20261214T101500Z-4f2a · passes
GATE attr  docs  OWN · the diff against R touches its comparator: tools/govkit/docs_leg.py · blocks
attributed 2 of 2 red legs against 1a2b3c4d · verdict.blocks own-mixed-contended · 1 blocking · 1 from the cache
```

The same rows are written to the run record's `attribution` file, one row per red leg, with the
reason last.

## How a red is classified

The first rule that matches wins:

1. **OWN, forced**, when the diff against `R` touches the runner, its fingerprint helper,
   `lib-attribute.sh`, `lib-verdict.sh` or the pre-push hook. A run that edited its own grader
   cannot vouch for any verdict, so a build that edits the run-gates kit reads every red OWN.
2. **CONTENDED**, when the leg's own ceiling fired. It is not re-run.
3. **OWN**, when `R` has no row for the leg, its argv differs from `R`'s, or the diff touches its
   comparator: the files beside its script, and the root files the script names. A file
   moved out of the comparator counts too, under the path it had at `R`.
4. **The cache**, for a leg whose row at `R` declares no `signature`. See the next section.
5. **The run at `R`**: the leg runs again, alone, in a scratch worktree of `R`. Red there is
   INHERITED when the two outputs are identical after normalising, or MIXED. Green there goes to
   rule 6.
6. **The control**, for a leg green at `R`: it runs once more at your own commit, on your branch, in
   the same scratch worktree, cleaned. Red there is OWN. Green there is **ENVIRONMENT**: the commit is
   fine, and something in your working folder that it does not hold makes the leg red, such as another
   worktree parked inside the repository or a generated file. It lands wherever an INHERITED red
   lands. With uncommitted changes to tracked files there is no control and the red stays OWN.

## What the cache answers

A bar writes the cache when its tree was clean when it started and did not move while it ran. For
each leg that ran, it keeps the status, the exit code, the run id, the root the bar ran in and the
leg's redacted output. The entries live under `<git common dir>/gate-attr-cache/<sha>/`, so every
worktree of a clone shares them and nothing is pushed.

Each entry is keyed by the leg's manifest row and its entry script's contents. A changed row or a
changed script misses the cache and the leg runs at `R`, as it would without the cache.

An entry is used only while the run record that wrote it is still kept and agrees with it. The bar
keeps only its most recent run records per worktree, as many as `GATE_RUN_KEEP` says, under
`<git dir>/gate-run/`. The entry names its run
and its leg, and holds a digest of the leg's output. The cache checks four things in that run record.
Its header names the same commit, a clean tree and the same root. Its leg row has the same status
and exit code. Its output copy matches the digest. A red entry's own saved output must match it too.
If the run record is gone, or any check fails, the cache misses and the leg runs at `R`. An entry
copied into the store by hand is not enough to make a red read INHERITED.

When the cache holds the leg at `R`:

| At `R` | Verdict | Reason |
|---|---|---|
| green | OWN or ENVIRONMENT, by rule 6's control | `green at R, cached from run <run id> and …` |
| red, no output at `R` | DEAD PROBE | `R's output normalises to nothing while it exits <rc>, cached from run <run id>` |
| red, no output at L | DEAD PROBE | `L's output normalises to nothing while it exits <rc> (KF14)` |
| red, same output | INHERITED | `byte-identical output at L and at R's cached run <run id>` |
| red, other output | MIXED | `the output differs from R's cached run <run id>` |
| timed out, or no entry | none | the leg runs at `R` |

A red entry is compared as the run at `R` compares it. The outputs are compared, not the exit codes,
and "no output" means output that is empty or only whitespace after normalising. A red with nothing
to compare is a DEAD PROBE, never INHERITED, whether the cache answered or the run at `R` did.

A red answered from the cache needs no scratch worktree; a green one needs it for the control. A leg that reads git history or the checkout
can answer differently in a detached worktree than it did on `R`'s branch, so a red cached at `R`
is compared with the verdict `R`'s own bar measured. A leg with no entry is still re-run in the
detached worktree. With `GATE_INHERITED_RED_MAX_AGE` set, an INHERITED verdict from the cache is aged
like any other, so the worktree is made for that probe.

## What it does not do

- It does not name the file behind an ENVIRONMENT red. It shows only that the commit is green without
  it. A leg that fails now and then can pass its one control run and read ENVIRONMENT.
- It does not relax the forced OWN. The cache replaces the run at `R`, never rules 1 to 3.
- It does not answer for a row with a `signature`. Such a leg is always re-run at `R`.
- It does not check that the bar at `R` ran in your environment. A leg whose output differs in a way
  the normaliser does not strip reads MIXED, which is the safe direction.
- It does not fill itself. Until a clean bar has run at a given `R`, attribution against it runs at
  `R`. Entries older than 30 days are removed. An entry whose run record was cleared away misses.
- It does not prove the run record is real. Someone who forges an entry and a matching run record
  can still pass a red as INHERITED. Blocking agent writes to those stores is filed as an ask.
- A failed write prints one `run-gates: attr-cache — <reason>` line and costs only the saving.

The full rules are in [the run-gates kit's README](../tools/run-gates/README.md), under "Whose red
is it" and "The attribution cache".
