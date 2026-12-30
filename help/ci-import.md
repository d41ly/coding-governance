# Your CI jobs as gate legs

If your repository already runs its tests in GitHub Actions, you can have a job of yours count in the merge bar. The bar gets a leg
that asks GitHub what the job concluded. It never runs the job's steps on your machine.

Nothing is imported unless you say so. You rule on each job, and a job that releases, publishes or pushes is refused whatever you
ruled.

**Today the last step holds.** The kits do not yet let a repository add a leg of its own to the overlay. Until they do, `import`
prints `held: kind.gate-leg registers no schema`, writes nothing and exits 2. The steps before it work now, and `plan` shows you
what you will get.

## The order

1. **Take the census.** [`adopt census`](adopt.md#1-adopt-census) lists your repository's practices, each CI job among them, and says
   which jobs it refuses. It runs nothing in them.
2. **Rule on each job.** [`adopt practices`](adopt.md#2-adopt-practices) writes your ruling. Only `import` makes a job a leg. Under
   any other ruling the job stays as it is, in your CI.
3. **See the plan:**

   <!-- run: no — it reads the census of a repository that has the kits installed -->
   ```bash
   python tools/integrations/ci_import.py plan
   ```

   ```text
   ci-import: plan · .github/workflows/test.yml#unit-tests · import
   ci-import: plan · .github/workflows/test.yml#lint · skipped · not a test job
   ci-import: plan · .github/workflows/release.yml#ship · skipped · unruled
   ci-import: plan · 3 ci-job census records · 1 to import
   ```

4. **Store the token.** The leg reads GitHub with a token that may only read Actions. Give a fine-grained token the permission
   "Actions: read" on this one repository. Keep it under the name `ci-read`,
   [where `runtime.secret-home` says](runtime.md#grants-and-secrets-runtimesecret-scan-and-runtimesecret-home). If the repository is
   public you need none: add `--secret anonymous` below.
5. **Import the job:**

   <!-- run: no — it writes into a repository that has the kits installed -->
   ```bash
   python tools/integrations/ci_import.py import unit-tests
   ```

   Commit the files it names together. One is `.governance/ci-imports.toml`, which holds a row for each imported job. The other is
   your overlay, which holds the leg `leg.adopter.ci-unit-tests`.

<!-- usage: script:tools/integrations/ci_import.py#plan 6484c337 -->
<!-- usage: script:tools/integrations/ci_import.py#import 0dc1b001 -->

`--secret` takes the name of a secret and never the secret. A token given there is refused, and it is not printed.

## Why a job is skipped

`plan` reads each job as it stands at HEAD, so a job that was fine at the census can be refused now.

| It says | What it means, and what to do |
|---|---|
| `refused: <why>` | the job does something that the census refuses: it names a command that releases or pushes, grants a write permission, reads a secret, or states no `permissions:`. Move the tests into a job of their own that does none of it |
| `refused: <why>, at its census` | the census saw that, and the job no longer does it. Take the census again |
| `refused: HEAD holds no such job` | the job was renamed or deleted, or its id is not one word. Take the census again |
| `unruled`, or `ruled <ruling>` | you have not ruled on the job, or you ruled something other than `import` |
| `host not registered` | the job is of GitLab or Azure. Only GitHub Actions can be read |
| `not a test job` | no command of its steps is a test runner the kits know, such as `pytest`, `npm test` or `go test`. A runner started through another command, as in `make test`, does not count, and neither does a job that calls a reusable workflow |
| `its name is an expression` | its `name:` holds `${{ }}`, or is written in a way the kits do not read, such as over several lines. Its runs cannot be found by name. Give it a fixed name on one line |
| `the job <id> may show the same name` | GitHub reports a job by the name it shows, and that other job of the file could show this one's. Its result could then be taken for yours |

For the last one, give the other job a name with a fixed part of its own. `${{ matrix.suite }}` can be any name, so it stops the
import of every job in the file, and `suite ${{ matrix.suite }}` does not. A job with a matrix shows its name with a bracket behind
it, as in `test (3.12)`, so no other job may be called `test (docs only)` beside it.

## What the leg says

The bar runs the leg for each imported job. You can run it too:

<!-- run: no — it asks GitHub about an imported job -->
```bash
python tools/integrations/ci_import.py leg unit-tests
```

```text
ci-import: leg · unit-tests · GREEN · 1a2b3c4d5e6f, 2 behind · run 4242
```

<!-- usage: script:tools/integrations/ci_import.py#leg 6085f31d -->

It looks for a run of the workflow at HEAD, then at the commits before it on your branch, 32 in all, and takes the first one that
says something about the job. The line names that commit and how far behind HEAD it is.

It goes past a commit only where the job was left out there: the run has ended, and it skipped the job or its file held no such job.
A run that has not ended, or that failed before the job, stops the search.

| State | Means | The leg |
|---|---|---|
| `GREEN` | the job succeeded there. A matrix is green where each of its jobs is, but for the ones that were skipped | passes |
| `RED` | it failed, timed out, was cancelled, or ended in any other way than a success, `neutral` among them. Or the run ended badly and the job never started: the workflow file is broken, the run was cancelled, or a job it names under `needs:` failed | fails |
| `NONE` | no run was found in those commits, or the run has not ended. That holds even where the job itself is done already | fails |
| `DEAD PROBE` | nothing certain could be read. The line says why, and the table below what to do | fails |

| A `DEAD PROBE` that says | What to do |
|---|---|
| `answered HTTP <code>`, `did not answer`, or `the secret <name> does not resolve` | GitHub is out of reach, or the token is missing or not accepted. See step 4 above |
| `the job <id> of <file> may show the same name` | rename that other job, as [above](#why-a-job-is-skipped) |
| `run <id> lists no <job>, and the file at <commit> holds it` | the run has ended and names no such job, so the kits do not know the name it shows. Give the job a fixed `name:` on one line |
| `declares <n> workflow_runs and <m> were read` | GitHub holds more runs than it listed, so a red one may be missing. Run the leg again |
| `is not a github.com repository` | your git remote points somewhere else, or its address holds a user name, a token or a password |
| `cannot choose a remote` | you have several remotes. Name the one to read: `export GOV_REMOTE=<remote>` |

**Keep a token out of the remote's address.** The leg does not read through an address such as `https://<token>@github.com/...`, and
it does not print one. Take the token out with `git remote set-url <remote> https://github.com/<owner>/<repo>.git`, and let git's
credential helper hold it.

**Before you import a job**, know what that costs you:

- **Your bar now needs GitHub.** While GitHub or your connection is down, the bar is red.
- **The verdict is of an earlier commit.** The commit you are about to land has no run yet. A job that breaks on it is seen by the
  next bar. A job that is red on your default branch stops every landing until a green run is there.
- **A later run counts too.** A scheduled run at HEAD that fails before the job starts makes the leg red. Run it again on GitHub.
- **Landing twice in a row has to wait.** Until the run of your last push has ended the leg reads `NONE`.
- Only a run started by a push, a schedule, a merge queue or by hand counts. A pull request's run judges another commit, so a job
  that runs on pull requests alone reads `NONE`.

## What the check holds together

The leg `ci import registration` runs on every bar. It is green while nothing is imported. After an import it is red as soon as one
of these no longer holds:

- your ruling on the job is still `import`, and the plan would still import it;
- its row names a secret by name, and says what it may read;
- each row has its leg, and each such leg has its row.

<!-- run: no — it reads the imports of a repository that has the kits installed -->
```bash
python tools/integrations/ci_import.py check
```

```text
ci-import: check · red · unit-tests · .github/workflows/test.yml#unit-tests may no longer be imported: refused: git push
ci-import: check · 1 imported job(s) of .governance/ci-imports.toml · 1 leg(s) of .governance/instructions.toml · 1 finding(s)
```

<!-- usage: script:tools/integrations/ci_import.py#check 60813d04 -->

**To take a job out**, delete its row and its leg and commit both. The check is red while only one of the two is gone.

**What nothing here checks.** The name of a test runner in a step does not prove that the step tests anything. And the scan of what
you push, which looks for the secrets of the kits' own adapters, does not look for the token of an imported job.
