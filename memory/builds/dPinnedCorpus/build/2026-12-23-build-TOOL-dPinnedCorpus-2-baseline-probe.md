# dPinnedCorpus — the baseline probe: why the floor arms read 0.7500, and the revision they pin

**Serves:** research TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2
**Caused-by:** TOOL-dPinnedCorpus-1

## Finding

At BASE e0f261ed `test_recall_floor.py` exits 1, 22/26. Under the arms' single-pair pin
`records:fts5:r@5>=0.81` the audit reads `h=9 R=12`; the arms' literals (0.7500, 0.9091, 0.8182) and
the 0.81 pin are derived from `h=10 R=12`. Question 8 (TOOL-aWrittenMethod-6, "what breaks when a
shell replacement string contains an ampersand") ranks 6th: five later records about the same bug
class outrank its DECISIONS.md home. check-recall.py is unchanged; the input moved.

A second drift sits under it: at 16191ff7 (2026-12-18) h=10 again, but the floor-alone and plumbing
arms fail, because the `memory/views/holds-now.md` library view now carries the DECISIONS.md homes,
so dropping DECISIONS.md no longer removes them.

## h and R by revision (batched `--rev` extraction, then `check-recall.py --audit-fixture` under the single pin)

| rev | date | q8 homes / hit | h R | arms |
|---|---|---|---|---|
| 3d6c1702af | 2026-11-24 | 4 / yes | 10 12 | 26/26 |
| 4fdf1f3a46 | 2026-12-01 | 4 / yes | 10 12 | not run |
| c9e179d518 | 2026-12-06 | 4 / yes | 10 12 | 26/26 |
| cbfe5ed878 | 2026-12-14 | 4 / yes | 10 12 | not run |
| 57c61cf9a2 | 2026-12-16 | 4 / yes | 10 12 | 26/26 |
| 16191ff71d | 2026-12-18 | 5 / yes | 10 12 | 24/26 (floor-alone, plumbing) |
| fe19ac9ed6 | 2026-12-21 | 5 / no | 9 12 | not run |
| e0f261ed08 | 2026-12-23 | 5 / no | 9 12 | 22/26 |

A batched extraction at e0f261ed is byte-identical to the worktree extraction on records, spine,
chunks and anchors (`cmp`), in 19.7 s wall on node d.

## The probes

`rev_extract.py` — extract.py at a rev, every blob through one `git cat-file --batch`:

```python
"""Probe: extract.py at a rev, every blob read through ONE `git cat-file --batch`."""
import sys, subprocess, pathlib
sys.dont_write_bytecode = True
repo, out, rev = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, str(pathlib.Path(repo) / "tools/memory-recall"))
import extract as E
names = E.git(pathlib.Path(repo), "ls-tree", "-r", "--name-only", rev).splitlines()
proc = subprocess.run(["git", "-C", repo, "cat-file", "--batch"], input="".join(f"{rev}:{n}\n" for n in names).encode("utf-8"),
                      capture_output=True, check=True)
buf, i, blobs = proc.stdout, 0, {}
for n in names:
    nl = buf.index(b"\n", i); head = buf[i:nl].split(); i = nl + 1
    if head[-1] == b"missing": continue
    size = int(head[2]); blobs[n] = buf[i:i+size].decode("utf-8", "replace"); i += size + 1
def read(repo_, path, rev_):
    return blobs.get(path, "") if rev_ else E.__dict__["_orig_read"](repo_, path, rev_)
E._orig_read = E.read; E.read = read
sys.argv = ["extract.py", repo, out, "--rev", rev, "--chunk-max", "600"]
raise SystemExit(E.main())
```

`arms_at.py` — the arm suite with its base extraction replaced by a pre-extracted directory:

```python
"""Probe: run test_recall_floor.py with its base extraction replaced by a pre-extracted dir (argv[2])."""
import sys, subprocess, shutil, runpy, pathlib
test, pre = sys.argv[1], sys.argv[2]
real = subprocess.run
def run(argv, *a, **k):
    if len(argv) > 1 and str(argv[1]).endswith("extract.py"):
        out = pathlib.Path(argv[3]); shutil.rmtree(out, ignore_errors=True); shutil.copytree(pre, out)
        return subprocess.CompletedProcess(argv, 0, "", "")
    return real(argv, *a, **k)
subprocess.run = run
sys.argv = [test]
runpy.run_path(test, run_name="__main__")
```
