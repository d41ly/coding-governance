**Serves:** research TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1

# What version each live worktree is given today, and with its own memory-tree directory

kind: research-return

Run on 2026-12-27 on node a, read-only: it opens no index. For each worktree `git worktree list` names that holds a
registry, it derives the version of all 30 extractors three ways: as the kit of `recursing-cerf-107ffb` derives them for
it today, the same with the memory-tree directory `resolve_kit_dir` finds from that worktree's own playbook directory, and
as that worktree's own kit derives them in a process of its own. The third is what the worktree stores, so it is the truth.

Of 21 worktrees, 11 are given a wrong version for every extractor today, 3 of them on index schema 4, the schema
this kit's index holds. With the worktree's own directory no version is wrong in any of the 21. A second run from the
primary tree's kit gave the same counts.

| Worktree | Index schema | Wrong today | Wrong with its own directory | memory-tree files that differ from the running kit's |
|---|---|---|---|---|
| coding-governance | 4 | 0/30 | 0 | 1 |
| aFittedClock | 4 | 0/30 | 0 | 0 |
| aMirrorMend | 4 | 0/30 | 0 | 0 |
| aRoomierLatch | 4 | 0/30 | 0 | 0 |
| aSkippedRung | 4 | 0/30 | 0 | 0 |
| aSparedReceipt | 4 | 0/30 | 0 | 0 |
| determined-pike-ea6147 | 4 | 30/30 | 0 | 2 |
| ecstatic-merkle-4777b5 | 4 | 30/30 | 0 | 8 |
| exciting-shtern-a1edfc | 4 | 30/30 | 0 | 10 |
| focused-bell-ce5720 | 3 | 30/30 | 0 | 6 |
| recursing-cerf-107ffb | 4 | 0/30 | 0 | 0 |
| stale-spec-retest-1c0625 | 3 | 30/30 | 0 | 33 |
| stale-spec-trial-680725 | 3 | 30/30 | 0 | 33 |
| straight-to-task-efa03a | 4 | 0/30 | 0 | 0 |
| vigorous-rosalind-a5fd20 | 3 | 30/30 | 0 | 32 |
| vigorous-vaughan-1e517a | 4 | 0/30 | 0 | 0 |
| wf_aefbc1ad-fbe-1 | 3 | 30/30 | 0 | 33 |
| wom-1009 | 3 | 30/30 | 0 | 41 |
| wom-1010 | 3 | 30/30 | 0 | 41 |
| zealous-poitras-4b542e | 3 | 30/30 | 0 | 6 |
| gate-pass.2946228 | 4 | 0/30 | 0 | 0 |

## The second cause: path order

The table's runs started the kit from a path spelled `C:`, and there every worktree with the running kit's bytes was given
the right version. The closure is hashed in absolute path order, and `git worktree list` paths are spelled `c:` here, so the
running kit's memory-tree path sorts first whatever the worktrees are called. Started from the same path spelled `c:`, the
order is decided by the worktrees' names:

| The running kit, `recursing-cerf-107ffb`, spelled | Versions wrong for `aFittedClock`, whose memory-tree files are identical |
|---|---|
| `C:/projects/...` | 0 of 30 |
| `c:/projects/...` | 30 of 30 |

So a worktree can lose its rows with no memory-tree file changed anywhere. `python order.py <running playbook> <other
playbook>` printed each side, and the truth is the same script with the other playbook given twice.

## The instrument

`measure.py`, run as `python measure.py <a worktree>/tools/playbook`

```python
import sys, pathlib, subprocess, json
kit = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(kit))
import tag_index as ti
root = kit.parent.parent
tl,_ = ti.load_memory_tree(); import import_walk
from policy_value import resolve_kit_dir
tot=0
for top, head in ti.read_worktree_heads(root):
    reg = pathlib.Path(top)/"tools/playbook"
    if not (reg/"namespaces.toml").is_file(): print("no reg", top); continue
    try: rows=[r for r in ti.read_namespaces(reg/"namespaces.toml") if ti.SEG_RE.fullmatch(r["ns"])]
    except Exception as e: print("bad", top, e); continue
    now = ti.derive_extractor_versions(rows, reg)
    mt = str(resolve_kit_dir("memory-tree","tree_lib.py",reg))
    own = {}
    for n in now:
        src = ti.resolve_extractor_module(n.partition(":")[0], reg)
        own[n] = import_walk.derive_closure_version([str(src)],[str(src.parent), mt])
    # the worktree's own kit's answer, in its own process
    p = subprocess.run([sys.executable,"-c","import sys,json,pathlib;sys.path.insert(0,sys.argv[1]);import tag_index as t;k=pathlib.Path(sys.argv[1]);print(t.INDEX_SCHEMA,json.dumps(t.derive_extractor_versions([r for r in t.read_namespaces(k/'namespaces.toml') if t.SEG_RE.fullmatch(r['ns'])],k)))",str(reg)],capture_output=True,text=True,cwd=top)
    if p.returncode: print("own failed", top, p.stderr.strip().splitlines()[-1][:100]); continue
    sch,_,js = p.stdout.partition(" "); real=json.loads(js)
    same_mt = subprocess.run(["diff","-rq","-x","__pycache__",mt,str(tl.__file__).rsplit("\\",1)[0]],capture_output=True,text=True).stdout.count("\n")
    print(f"schema {sch} wrong-now {sum(now[k]!=real.get(k) for k in now)}/{len(now)} wrong-fixed {sum(own[k]!=real.get(k) for k in now)} mt-diff-files {same_mt} {top.rsplit('/',1)[-1]}")
```

`order.py`

```python
import sys,pathlib,json
sys.path.insert(0,sys.argv[1])
import tag_index as ti
d=pathlib.Path(sys.argv[2])
print(json.dumps(ti.derive_extractor_versions([r for r in ti.read_namespaces(d/"namespaces.toml") if ti.SEG_RE.fullmatch(r["ns"])],d)))
```
