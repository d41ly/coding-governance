**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aSharedRows-1

kind: research-return

# The two rules measured over the node's live worktrees

Read-only, on node `a`, 2026-12-27, from the worktree of this build at 7a43f14791. The right answer for a worktree came from
a child process that ran that worktree's own kit. The live index was never opened. The scripts are in the sibling record
`-1-live-worktrees-instruments.md`.

## Is the answer right

| Rule | Worktrees | Wrong |
|---|---|---|
| today's: the reader's memory-tree, absolute order (PINNED, 2026-12-27) | 23 | 18, for all 30 extractors of each |
| memory-tree from the registry's own directory, absolute order (PINNED, 2026-12-27) | 25 | 0 |

So item 1 of the brief mends every worktree the node has today, and the order matters only where two kits share no tree.

## What the reading costs

The whole map of all 25 worktrees, in one process, the cache emptied before each run. The machine was busy: other
sessions were rebuilding the index, so read the ratios and not the seconds.

| memory-tree | Order | `scan_static_names` cached on text and path, as today | cached on text alone |
|---|---|---|---|
| the reader's (PINNED, 2026-12-27) | absolute | 70.9 s | 16.7 s |
| the registry's (PINNED, 2026-12-27) | absolute | 132.2 s | 34.3 s |
| the registry's (PINNED, 2026-12-27) | position in `dirs`, then name | 242.6 s | 37.7 s |

Item 1 alone makes the reading dearer, since each worktree's memory-tree is now parsed for itself. Most worktrees hold equal
bytes, so a cache keyed on the text alone takes that back and more. The path is in the key only to name a file that does
not parse. That name must still reach the refusal.

The 242.6 s against 132.2 s is noise of the busy machine: the order sorts some tens of paths. (PINNED, 2026-12-27)

What this does not show: the time on a quiet machine, and a worktree whose memory-tree is at another place than this one's.
