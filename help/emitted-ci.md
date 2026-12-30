# The merge bar as a CI job

Your merge bar runs on your own machine before a push. If your repository is on GitHub, the `integrations` kit can also give you
a workflow that runs the same bar on a runner after each push to the default branch. You get it only if you ask for it. GitHub
Actions is the one system it is written for.

The job shows a landing that skipped the bar. It blocks nothing by itself: the push has already landed when it starts. Whether a
red run stops a merge is a setting of your repository.

## Turn it on

1. Add the table to `.governance/deploy.toml`, beside the `[gate_runner]` table you have. If you have none, add one that says
   `kind = "none"` first.

   ```toml
   [gate_runner.ci]
   system = "github-actions"
   ```

2. Render the file from the root of your repository:

   <!-- run: no — it writes into a repository that has the kits installed -->
   ```bash
   python tools/integrations/ci/ci_emit.py render --target .
   ```

   ```text
   ci emit — wrote · .github/workflows/gov-bar.yml
   ```

3. Read the file, commit it and push it.

<!-- usage: script:tools/integrations/ci/ci_emit.py#render b15cedbc -->

An install and an update of the kits run the same command for you. Without the table it prints `ci emit — not declared`, writes
nothing, and the install counts that as done.

## What the job does

It runs on a push to your default branch. There is one job for each platform that
[`platforms.supported`](reference/policy.md#platformssupported) names and the kits have a runner for: `bar-windows-gitbash` on a
Windows runner under Git's bash, and `bar-linux` on Ubuntu. A platform with no runner gets no job, and the render says so. Each job:

1. It checks out the full history and leaves no token in the clone.
2. It points `origin/HEAD` at the branch.
3. It installs Python at the kits' [floor](python-floor.md), as your install receipt records it.
4. It asks the kits' repository how many releases your install is behind and keeps the answer in its clone. Under
   [`currency.on-behind = "red"`](currency.md#what-happens-when-you-are-too-far-behind) the bar grades that answer. This step
   never fails the job and never asks your owner anything.
5. It runs `run-gates.sh` with every leg guard ignored, since a landed commit does not differ from its own base.

It reads no secret, and its token may only read the contents of your repository. Each action it uses is named by the full sha of
a commit, so a tag that somebody moves cannot change what you run.

**Before you rely on it**, know what it does not do:

- A green or a red job stops no release by itself. Set `platforms.verify = "ci"` for that: see
  [the platforms you support](platforms.md).
- The platforms and the floor are the ones of the last render. An update of the kits renders the file again. If you change
  `platforms.supported`, render it yourself once the change has landed.
- It runs the bar where the `run-gates` kit was when the file was rendered. If you move that kit, render the file again.

## Change it, or turn it off

The first line of the file, `# gov:ci-emit`, says that the kits wrote it. While the line is there, the next render replaces what
you edit. So keep a workflow of your own in a file of another name.

A file named `gov-bar.yml` without that first line is yours, and the render refuses to touch it while the table is there. The same
goes for a link or a folder of that name:

```text
ci emit — refused · .github/workflows/gov-bar.yml is there and its first line is not # gov:ci-emit, so it is the project's own and stays as it is
```

Without the table your file is no fault: an install prints `ci-file-not-ours`, leaves the file and succeeds. Give it another name even
so. The install records what the file holds, and an update that finds it changed takes it for a render you edited: it holds the
`integrations` kit back and exits 1.

To turn the job off, take the table out of `.governance/deploy.toml` and delete the file. No command deletes it for you. If you take
out the table alone, the job still runs. The next install fails, and so does the next update that changes the kit, with this line:

```text
ci emit — not declared · gov-bar.yml stale: a render wrote .github/workflows/gov-bar.yml, and no [gate_runner.ci] in .governance/deploy.toml asks for it now. Delete that file if you want no workflow, or put the table back if you want one
```

Do one of the two, commit it, and run the command again.

| The line says | What to do |
|---|---|
| `the default branch is not known here` | run the command it names, or set `GOV_DEFAULT_BRANCH` |
| `.governance/install.json states no install prefix` | install the kits first: the file is their receipt |
| `the merge bar's runner is not in this project`, or `is outside this project` | install the `run-gates` kit in this repository: the job has no bar to run |
| `records no python_floor` | update the kits: the update writes it into the receipt |
| `platforms.supported does not read`, or `is set to a refused value` | correct the key in `.governance/policy.toml` and land it |
| `the workflow would hold no job` | name a platform the kits have a runner for |
| `{{DEFAULT_BRANCH}}` or `{{BAR_RUNNER}}` `would be ...` | the branch, or the path of the bar's runner, holds a character that is more than text in a workflow. Letters, digits, `.`, `_`, `-` and `/` are taken |

A refusal exits 2 and writes nothing.

## How a pin moves

The pins are one file, `action-pins.toml` in the kit. Each row is an action's name, the full sha and the tag that sha has:

```toml
[[action]]
name = "actions/checkout"
sha = "d23441a48e516b6c34aea4fa41551a30e30af803"
tag = "v6.1.0"
```

You get a moved pin with an update of the kits. In gov's own repository, whoever moves one edits the row and each `uses:` line of
`.github/workflows/remote-ci.yml` in the same commit, after `git ls-remote` showed that the tag has that sha. The check then
holds the two together:

<!-- run: no — it runs a kit by its path in a checkout that holds it -->
```bash
python tools/integrations/ci/ci_emit.py check
```

```text
row use — not graded · no --workflow
ci pins — 1 template(s) · 0 workflow(s) · 2 uses: line(s) · 3 row(s) · 0 finding(s)
```

<!-- usage: script:tools/integrations/ci/ci_emit.py#check c7688358 -->

It prints a line for each `uses:` that is not its row and for each `permissions:` value wider than read, and exits 1. A
`--workflow <file>` reads that workflow too, and then a row that no line uses is a finding as well. The leg `emitted ci pins`
runs it on your bar when an update moves these files. It never asks the network whether a tag still has its sha.
