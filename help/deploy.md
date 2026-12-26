# The landing record

**What it is.** One small record on the remote for each commit that landed on the default branch: which build landed,
which units, whether a merge bar certified it, and what the checks after the landing said. Every machine that can read
the remote can read it. Without it, only the machine that ran the lander knows how a landing ended.

It is on where `.unattended.conf` reads `RUN_CLAIMS="on"`. Anywhere else the command prints
`landing — not written: RUN_CLAIMS is off` and changes nothing.

## Record a landing

Run this after the lander returns, from the clone that landed:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy record <slug> <sha>
```

```text
landing — 1a2b3c4d · recorded · from 9f8e7d6c
```

The last word is the default branch's tip before the landing. Running it again is safe: it prints `already recorded` and
changes nothing. <!-- usage: verb:unattended.sh:--deploy a0dcc59f -->

Another machine may record the landing instead, when it takes over the build. It cannot see whether a bar ran on the
first machine, so it does not guess. The record reads `landed-ungated`, and `pre-push` says
`ungated · no outcome record on this node`.

| Exit | What it means |
|---|---|
| 0 | recorded, recorded already, or `RUN_CLAIMS` is off |
| 1 | the commit is no landing, or the record already there is refused. The line says which |
| 2 | nothing was written, for example because the remote did not answer. Run it again |

The build needs a run-state file with its `units-at-landing` line at the landed commit, which `--close` writes. Without
it the command exits 2, because it cannot say what landed.

## Read a landing

`python tools/loop/deploy_items.py read-landing <sha>` prints one line per field, a tab between name and value.
<!-- usage: script:tools/loop/deploy_items.py#read-landing a8bf245d -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py read-landing <sha>
```

| Field | What it holds |
|---|---|
| `sha`, `builds`, `units` | the landed commit, its build and the build's units |
| `outcome` | `landed-gated`, `landed-ungated` or `nothing-pushed`: see [Read how a landing ended](loop.md) |
| `pre-push` | the id of the bar that certified the push, or `ungated` and why |
| `core` | what the bar on the landed commit said, `pending` until something reads it |
| `patch-key` | the key of the red that a patch should fix, else `-` |
| `closes` | when the build closes, the policy key `build.closes` at the landing |
| `distill`, `review` | what the later deploy steps said, `pending` until they run |
| `carries` | what the landing brought in, `-` until it is worked out |

Three answers are not a record:

- `absent`: nobody recorded this landing. That does not mean that the landing failed.
- `refused`: the record cannot be trusted, and the line says why. Everyone who may push can write one, so a record is
  refused when it names another commit, when its fields are not exactly the ones above, or when the default branch does
  not contain the commit. These two exit 1.
- `dead probe`: the remote did not answer, so nothing is known. This exits 2.

## Check the decision rows

After a landing, one step checks that the build's major decisions reached the decision log. Nothing writes those rows
yet, so there is nothing to check, and the step says so instead of passing:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy distill <slug> <sha>
```

```text
landing — 1a2b3c4d · distill set
distill: unarmed · stand-in dScopedBuild · <sha>
```

`unarmed` is not a pass. It means that nothing was measured at that commit, and it names the build that will bring the
check. The deploy goes on to its next step. Running the command again changes nothing.

`python tools/loop/deploy_items.py check-distill <sha>` reads the field back. While nothing can be checked, any other
value in it is refused with `empty join read green`: the step never ran, or somebody recorded a pass that no check made.
<!-- usage: script:tools/loop/deploy_items.py#check-distill 79e81b7b -->

The exits of `--deploy distill`:

| Exit | What it means |
|---|---|
| 0 | the line is recorded, or `RUN_CLAIMS` is off |
| 1 | there is no record of this landing, or the field read back claims a pass |
| 2 | the landing is another build's, or the remote did not answer. In the second case, run it again |
| 3 | the record is refused, or three writes in a row were lost |

## Fill in a field

The steps after a landing do this for you. By hand:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy field <sha> <key> <text>
```

Only `core`, `patch-key`, `distill`, `review` and `carries` can be set. Two machines may write at once: the one that
loses reads the record again and applies its field on top, up to three times, so no value is lost. Each write is one more
commit on the ref, and `git log refs/gov/remote/landing/<sha>` shows them after a read.

| Exit | What it means |
|---|---|
| 0 | set, or it held that value already |
| 1 | there is no record to change |
| 2 | the field cannot be set, or the remote did not answer |
| 3 | the record is refused, or three writes in a row were lost |

## What it does not check

- `core` and `review` can be written by anyone who may push. Before you act on one, check it at its source.
- A landing you push without a build name leaves no record.
