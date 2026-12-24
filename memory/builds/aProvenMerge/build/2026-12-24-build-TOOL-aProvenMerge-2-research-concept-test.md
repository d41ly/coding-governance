**Serves:** research TOOL-aProvenMerge-2
**Caused-by:** TOOL-aProvenMerge-2

# Concept test and design — the folder read lists every folder a commit touches

kind: research-return

Node `a`, 2026-12-24. The lander before the change is the one at ba7db1a011.

## 1. The cause

`resolve_commit_build` reads a commit's build folders from `git show --pretty=format: --name-only`. Two of git's defaults hide a folder:

- git follows renames, so a moved file is listed only at its new place;
- git quotes a name with a non-ASCII byte, so the line starts with `"` and the match on `memory/builds/` fails.

## 2. The change

One line, tried in scratch:

```bash
  folders=$(git show --no-renames --pretty=format: --name-only -z "$1" 2>/dev/null | tr '\0' '\n' \
```

`-z` turns every quoting off, a name with a double quote or a tab included. `core.quotePath=false` alone would still quote those.

## 3. The commits, in a scratch repository with a scratch remote

Each row is one commit in local `main` and its own carry line. "Renames only" is the lander with `--no-renames` and no `-z`.

| Commit | Before | Renames only | The change |
|---|---|---|---|
| `records(tFix):`, moves a file of `zOther` into the folder of `tFix` | tFix, exit 0 | zOther FOREIGN, exit 1 | zOther FOREIGN, exit 1 |
| the same with the subject `records: moves it` | tFix, exit 0 | zOther FOREIGN, exit 1 | zOther FOREIGN, exit 1 |
| `records(tFix):`, edits `é.md` in the folder of `zOther` | tFix, exit 0 | tFix, exit 0 | zOther FOREIGN, exit 1 |
| `records(tFix):`, moves `é.md` out of the folder of `zOther` | tFix, exit 0 | tFix, exit 0 | zOther FOREIGN, exit 1 |
| `records(tFix):`, moves a file inside the folder of `tFix` | tFix, exit 0 | tFix, exit 0 | tFix, exit 0 |

The 15 merges of unit 1's `repro.sh` and the two merges of its review's item H1 keep their answers with the change.

## 4. Real history

Over the 14470 commits on local main that are no merge (PINNED, 2026-12-24), `--no-renames` changes the folder set of none, and no path
under a build folder is quoted. The probe can see a move: 7 moves out of a build folder are in that history, in commits 987920377b and 4752f83dc9,
and each of those commits also changed another file in the folder it moved from. So the change would have refused nothing more.
