# The commit render

**What it is.** A commit that leaves the codebase map or the build index stale is refused, and the usual
remedy is to run the generator's `--write`, stage what it wrote and commit again. With the switch
below on, the pre-commit hook takes that remedy itself: it renders the stale files, stages them into
the same commit and grades the check again. That second grading decides, so the verdict is the one the
manual remedy gets. It works for a plain commit, for `git commit -a` and `-i`, and for a commit given
paths, `git commit -- <path>`.

## Turn it on

`memory.staged-render` in `.governance/policy.toml` turns the render on or off. <!-- usage: policy:memory.staged-render e73726fb -->
Its default is `off`, because a hook that adds paths nobody staged is new behaviour in an adopter.
Set it to `on` to turn it on:

```toml
[memory]
staged-render = "on"
```

The key is read at the landed revision, the default branch as the remote holds it, so a branch
cannot turn its own render on: the hook declines until the line reaches the default branch. Where
no policy kit is installed beside the memory-tree kit, the switch reads off.

## What the hook does

1. It runs the derived legs, the codebase map's among them. When the map's freshness test fails, it
   runs `gen_map.py --write`, stages what moved under `memory/` and runs the derived legs again.
2. It then runs the staged hygiene leg. When that fails with a line opening `HYGIENE check <N> FAILED`,
   N = 9, it renders the build index and grades the leg again. A commit given paths uses the generator's
   `--write`; every other form uses its `--write-staged`.
3. Any other failure refuses, and each file staged prints one line.

Both checks read what the commit holds, whichever form it takes. Given paths, git keeps two indexes,
the one it commits and the one it leaves behind, and the hook stages a render into both.

```text
pre-commit: rendered and staged memory/map/generated/symbols.json
pre-commit: the codebase map was rendered and staged; grading the derived legs again.
```

## When it declines

The commit is refused, nothing rendered is staged, and the reason stands under the stale check's entry
in [the list the refusal ends with](commit-checks.md#how-a-refusal-reads):

```text
  1. HYGIENE check <N> FAILED — generated build index differs from a fresh render: · memory/LIVE.md (stale)
     render NOT staged — the work tree holds changes this commit does not: tools/x.py
```

Every render declines when:

- `memory.staged-render` reads anything but `on`;
- the renderer, the policy reader or a python does not resolve;
- the commit does not write this repository's own index, as when you set `GIT_INDEX_FILE` to another file
  yourself; the reason names the index git handed the hook;
- the renderer fails, which the reason names with its exit code and its last line;
- the render moves nothing, so the refusal is not drift a render cures.

The map's render, and the index's for a commit given paths, also declines when the work tree holds any
change this commit does not, a new file included. The reason names the first three.

The index's render for every other form declines when:

- a render input, a path under the memory root, the conf or the kit, carries an unstaged change, since
  the render would then not be what the commit carries;
- the data-loss guard holds a backlog view, or the as-built view cannot be rendered.

## When a render is taken back

A commit given paths that is refused for any other fault leaves no render behind. Git drops both of its
indexes, so the hook puts each rendered file back as it was and removes a file the render created. A
renderer that fails halfway is undone the same way in every form of the commit. The bytes taken away stay
in git's object store, and one line names each, which `git cat-file -p <id>` prints:

```text
pre-commit: taking the render out of memory/LIVE.md; its bytes are kept as git blob <id>
```

## An unattended close renders its own views

An unattended close, `--close`, does not wait for this hook. It renders the build index itself and stages
what moved, with `memory.staged-render` on or off, so the commit that carries its record carries the views
too. Under `LANDER_MODE="in-place"` the close makes that commit; under `primary` you make it, one commit of
everything the close staged.

A render input with an unstaged change, a missing generator or one that fails stops the render and not the
close, and so does git refusing to stage what was rendered, whose repair is to stage the named paths by hand.
One line says why and gives the repair:

```text
unattended: --close — the generated views were not re-rendered and staged: <why>; until they are, the commit of this record meets a stale index — repair: <repair>
```

The hook still decides: where the views stayed stale, a hook that grades the index refuses the commit until
you make that repair.

## What it does not do

- A commit that the `commit-msg` hook refuses, or whose editor is closed empty, has already left this
  hook. Its rendered files stay in the work tree, and the next try given paths declines and names them.
  `git restore <paths>` clears them.
- A hook ended by a signal puts nothing back, and the remedy is the same.
- After a refused `git commit -a` the rendered files stay changed, and the next `-a` takes them along. A
  file the render created is untracked then, so the next render declines and names it.

The second grading proves the commit is clean as staged. It does not prove the render was needed.
