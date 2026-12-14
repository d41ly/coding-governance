# Replaying a branch to fix one commit's trailer

**What it is.** A pushed trailer cannot be amended, but an unpushed one can be. When a landing is
refused because one commit's trailer is wrong, the unattended kit's `tools/unattended/replay.py`
rewrites the branch from that commit on. It edits that one trailer line and keeps every tree, author
and committer. It then remaps the old commit hashes that later messages and the records cite. It
pushes nothing and commits nothing.

## When a replay is owed

The usual case is the pre-push hook refusing a range. The memory-tree kit's commit grader reads
each commit's `Red-fix:` trailer against the leg manifest. A value that is not a leg's exact name is
refused with ``Red-fix: <value>` names no leg of <manifest> at that commit``. A commit already on
the remote cannot be rewritten, and a commit that is not on it can be. Once the owner agrees that the
branch may be rewritten, the replay is the route. dFreeFlow's landing was one such case.

## The command

Run it from the branch's own work tree, with the tracked tree clean: <!-- usage: script:tools/unattended/replay.py 2b38bc8a -->

<!-- run: no — it needs a branch whose range holds the target commit, which a scratch repository lacks -->
```bash
python tools/unattended/replay.py --plan --base origin/main --commit <sha> \
  --trailer-from '<the line as it stands>' --trailer-to '<the line it becomes>' --body '<one line>'
python tools/unattended/replay.py --base origin/main --commit <sha> \
  --trailer-from '<the line as it stands>' --trailer-to '<the line it becomes>' --body '<one line>' \
  --map <scratch>/map.json
```

- `--base` is the commit the rewrite starts after, normally the remote's tip. `--commit` must lie in
  `<base>..HEAD`.
- `--trailer-from` is the exact line as it stands in the target's trailer block, the last paragraph
  of its message. `--trailer-to` is the line that replaces it.
- `--body`, optional, is one line inserted with a blank line before the trailer block. Use it to keep
  the detail the old trailer carried.
- `--map` is where the `{old: new}` map of every rewritten commit is written, as JSON.
- `--plan` takes the same arguments and refuses the same way. It prints each commit's old and new
  hash, the new head, and the files the remap would change or leave, and it writes nothing.

`python tools/unattended/replay.py --fixture` builds a scratch repository, stages each refusal and one
rewrite, and prints one `ok` line per case.

## What it moves

- **The branch.** The old head is kept at `refs/heads/backup/<branch>-pre-replay`. The branch then
  moves to the new head, and only if it still points at the old one. The index and the work tree
  are untouched, because the new head's tree is the old head's. A rewrite whose tree differs exits 1
  and moves nothing.
- **The commits from the target on.** Each later commit keeps its tree, author, committer and
  message. Its parents are mapped. Each hex token in its message, 7 to 40 characters long, that
  prefixes exactly one rewritten commit becomes the same-length prefix of that commit's new hash.
- **The records.** Every tracked text file under the memory root that `.unattended.conf` names is
  remapped by the same rule. Each changed file is printed as `remapped <path>`.

The last line counts the remapped files and the frozen ones. Review the remapped files, then commit
them yourself, in a `records(...)` commit with `Pass: none`.

## What it leaves

- **The frozen classes.** A file under the memory root that one of `FROZEN_CLASSES` holds keeps its
  text: a spec (`builds/*/spec/**`), a prompt record (`builds/*/prompts/**`) or an acceptance ledger
  (`builds/*/build/*-acceptance-*`). Each such file whose text the rule would change is printed as
  `frozen <class> <path> · <n> stale citation(s)`. Its old hashes stay reachable from the backup
  branch.
- **The remote.** Nothing is pushed. The rewritten branch reaches the remote only through the lander,
  `push-main.sh`. A force push of a rewritten branch is the owner's call.
- **A generated region.** A region that cites a hash is re-rendered by its own generator, not by the
  replay.

## What it refuses

Each refusal exits 2 with one `replay: REFUSED — <why>` line, before any object is written or any ref
moves:

- the tracked tree is dirty, and the line names the first changed path;
- HEAD is detached, or `--commit` is not in `<base>..HEAD`;
- the target's trailer block holds no line equal to `--trailer-from`;
- a commit from the target on is signed, or declares an encoding other than UTF-8, because a rewrite
  can keep neither;
- `refs/heads/backup/<branch>-pre-replay` already exists. Remove it, or keep it and replay later.

## What it does not do

It edits one trailer line per run and never splits a commit. It does not check that the new trailer
is right; the pre-push hook checks that on the next push. It does not commit the remapped files.
