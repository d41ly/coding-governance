# The platforms you support, and what a release says of each

A green bar on your own machine says nothing of the platforms you did not run it on. Two policy keys say which platforms your
repository supports and who runs the bar on each. Then one command, and every [release of the kits](releases.md), says what is known
of each platform. A platform nobody verified reads `unverified`, never green.

## Say what you support

Both keys are in `.governance/policy.toml`, and count once they have landed:

```toml
[platforms]
supported = ["windows-gitbash", "linux"]
verify = "held"
```

[`platforms.supported`](reference/policy.md#platformssupported) names the platforms. The kits know how to reach `windows-gitbash` and
`linux`. You may name `macos` and `pwsh-launch` too, and each reads `unverified · no runner registered` until the kits have a runner
for it.

[`platforms.verify`](reference/policy.md#platformsverify) says who runs each one, and whether a miss stops a release:

| Value | Who runs a platform | A platform that is red or unverified |
|---|---|---|
| `held`, the default | you, on a machine that is one: see [below](#run-a-linux-machines-half) | is reported, and stops nothing |
| `bar` | the leg `platform matrix`, at each bar, on each other platform this machine can reach. For this machine's own platform its own full bar counts | stops a release, and reds the bar |
| `ci` | the job `bar-<platform>` of [the emitted workflow](emitted-ci.md) | stops a release |
| `off` | nobody | is not looked at: each line says `off` |

Know this before you leave the default:

- **`bar`** starts a second whole bar inside yours. On Windows it reaches Linux through WSL, after the setup that
  `run-held-wsl.sh --setup` does once. It runs your last commit, so over uncommitted changes it refuses and the leg is red. The
  platform your bar runs on is read from the verdict its own full bar left in this clone for the commit's tree: a green one reads
  `verified` and a red one `red`. It reads `unverified` where no full bar left one, or where that verdict does not count, for example
  because it reused earlier leg results. So run the full bar on a commit before you release it.
- **`ci`** reads GitHub's public answer for the pushed commit, under the rules of the
  [`remote-ci` verdict](verdict-backends.md). Until you pin the workflow, or set `verdict.remote.trust = "app-only"`, each platform
  reads `unverified` with `no pin`. `python tools/run-gates/remote_verdict.py pin` prints the pin of your last commit. It has a line
  for each workflow file it covers, `gov-bar.yml` and, where you have one, `remote-ci.yml`, and then one line to set in the policy
  file. That one value serves this check and the `remote-ci` verdict. Set it again after a change to either file: until then both
  are held.

## Ask what is known of a commit

<!-- usage: script:tools/run-gates/platform_matrix.py#verify 52ed2c39 -->
<!-- run: no — it reads the policy and the records of a repository that has the kits installed -->
```bash
python tools/run-gates/platform_matrix.py verify --sha HEAD
```

```text
platform — windows-gitbash · verified · held run held-windows-20261229T101500Z-4242 at 1a2b3c4d, 3 commit(s) behind
platform — linux · unverified · no held record at 5e6f7a8b or within 64 commits behind it
```

Each line is a platform, its state and how that is known. A record counts for the commit it was made at and for the 64 commits
of the default branch after it. The line says how far behind it is.

| State | Means |
|---|---|
| `verified` | the newest run was green, with the legs this commit has |
| `red` | the newest run was red |
| `unverified` | nobody ran it, the run ended with no verdict, it ran the legs of another manifest, or the kits have no runner for the platform |
| `off` | the policy says that nobody looks |

It exits 0 under `held` and `off`. Under `bar` and `ci` it exits 1 unless every platform is `verified`. It exits 2 where the policy, a
runner row or the commit does not read, and then nothing is known.

A record is a file in the git directory of the clone that made it. So it says what that clone's machine found, and another machine
does not see it: there the platform reads `unverified`.

## Run a Linux machine's half

The kits' held self-tests are split in two. A few run on Windows alone, and every other runs on Linux. On a Linux machine with the
kits' [Python floor](python-floor.md), from a clone with nothing uncommitted:

<!-- usage: script:tools/run-gates/run-held-wsl.sh 17219ed3 -->
<!-- run: no — it runs the slow self-tests of the kits -->
```bash
bash tools/run-gates/run-held-wsl.sh --native
```

It runs that machine's half in a scratch clone at `HEAD`, prints the runner's own output, and files the verdict for `linux`, a red one
too. It exits as the verdict does: 0 green, 1 red, 2 where the run left none. On a host that no platform names it exits 2 and lists the
ones there are. An agent needs [your opt-in](slow-suites.md) for it, as for every slow suite.

From Windows you need no second machine: `run-held-wsl.sh` with no argument runs both halves, one of them in WSL, and files both.

<!-- usage: script:tools/run-gates/platform_matrix.py#rows c11d6bd1 -->
`python tools/run-gates/platform_matrix.py rows` lists the platforms the kits can reach, with the host each one is and its CI runner.

## What a release records

A cut asks the same question of the commit it is about to tag, and the notes end with the answer:

```text
platforms (2)
- windows-gitbash · verified · held run held-windows-20261229T101500Z-4242 at 1a2b3c4d, 3 commit(s) behind
- linux · unverified · no held record at 5e6f7a8b or within 64 commits behind it
```

Under `bar` and `ci` a cut makes no tag while a platform is not `verified`. See [cut a release](releases.md#cut-a-release).

## The leg

<!-- usage: script:tools/run-gates/platform_matrix.py#bar c90975bd -->
The leg `platform matrix` is `python tools/run-gates/platform_matrix.py bar`. Under every value but `bar` it prints one line,
`platform matrix — skipped`, and passes. In gov's own repository it first runs its planted cases, by `--fixture`.
