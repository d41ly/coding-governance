# Your asks in a tracker

The asks of your repository, what someone found and nobody has done yet, live in the `BACKLOG.md` files of your builds. If you also
watch a tracker service, you can have the kits copy every ask to one file on your machine, for a tool of yours to read.

It is a copy, and it goes one way. Nothing comes back from a tracker: an issue closed there closes no ask here. No service is asked
and none is named. What sends the file on, if anything does, is yours.

**It is off unless you turn it on.**

## Turn it on

Set the key in `.governance/policy.toml`, and land it. The kits read the value on your default branch, not the one in your working
tree.

```toml
[integrations]
tracker = "mirror-out"
```

| `integrations.tracker` | What happens |
|---|---|
| `none`, the default | nothing is copied |
| `mirror-out` | every ask of HEAD is copied to the file, once a day |

The copy is made where [`kits.host`](reference/policy.md#kitshost) says. With `session-start`, the default, that is in the background
as a session starts. One machine does it each day for everybody who shares the remote, so **the file is fresh only in the clone that
did it**. Where you need the file on a machine of your own, or need it now, make the copy yourself:

<!-- run: no — it reads the policy and the asks of a repository that has the kits installed -->
```bash
python tools/integrations/tracker_mirror.py sync
```

```text
tracker mirror — mirror-out · 3 ask(s) at 9ad1b844c0eb7ae5b6580309b6f175689594a3db
```

Under `none` it prints `tracker mirror — none, nothing mirrored` and writes nothing.

`mirror-out` needs the `integrations` kit. Without it the kits' commands refuse to set the value, or set `none` in its place and say
so, as `policy-file.on-missing-expansion` decides. Written into the file by hand there, it does nothing.

## Read the file

It is `tracker-mirror/asks.json` in your clone's git directory. That is outside the tree, so no commit holds it and no push sends it.
Ask where it is, and whether it is current:

<!-- run: no — it reads a repository that has the kits installed -->
```bash
python tools/integrations/tracker_mirror.py probe
```

```text
tracker mirror — target spool · C:/work/app/.git/tracker-mirror/asks.json · made at HEAD, 9ad1b844c0eb7ae5b6580309b6f175689594a3db
```

<!-- usage: script:tools/integrations/tracker_mirror.py#sync b903c2a6 -->
<!-- usage: script:tools/integrations/tracker_mirror.py#probe ed159c96 -->

`sha` is the commit the asks were read at, and `asks` holds one row for each ask, closed ones too, in the order of their ids:

```json
{
 "sha": "9ad1b844c0eb7ae5b6580309b6f175689594a3db",
 "asks": [
  {"id": "TOOL-aBuild-2", "home": "aBuild", "status": "OPEN", "sev": "HIGH", "filed": "2026-12-02",
   "summary": "the export drops the last row", "pointer": ""}
 ]
}
```

- **Read `sha` before you call the list current.** All worktrees of a clone share the one file, and the last copy made wins, whichever
  commit it was at. It is always one whole copy.
- `summary` is the start of the ask's text. The whole text is in the `BACKLOG.md` of the build that `home` names.
- An ask you have not committed is not in the file.
- One commit always gives the same bytes, so you can compare two copies to see what changed.

**The summaries are what people wrote.** The file stays on your machine. Before you send it to a service, decide who may read it there.

## When there is no copy

The last copy stays as it was, and the exit is not 0:

| It says | What it means, and what to do |
|---|---|
| `dead probe · gen_build_index.py exited 1, …` | the asks could not be read. the memory-tree kit's `gen_build_index.py --asks` says why |
| `dead probe · gen_build_index.py read no ask, and the commit holds a BACKLOG.md` | an empty list was read where asks are kept. It is not copied, since a reader would take it for "nothing is open" |
| `dead probe · the asks are kept in the shards layout, …` | your repository keeps its asks in the older layout, `BACKLOG_MODE` in `.memory-tree.conf`. Only the `builds` layout is copied |
| `not written · …` | the file could not be replaced, for instance because a program holds it open. Close it and run `sync` again |
| `refused · …` | the value of the key, or the adapter's row, is not one the kits know |

**Turn it off** by setting `none`. The last file stays where it is, and you may delete it.
