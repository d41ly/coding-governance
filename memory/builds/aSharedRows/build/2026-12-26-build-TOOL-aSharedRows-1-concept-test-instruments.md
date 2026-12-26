**Serves:** research TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

# Instruments of the shared-rows concept test

`<repo>` is the primary tree and `<scratch>` a directory outside it. Each script opens the live index to read and writes
only under `<scratch>`.

## What the index holds, and how many versions are live

`measure_index.py`

```python
"""Read-only: how many extractor versions are live across worktrees, and what the index holds per version."""
import collections, pathlib, sqlite3, sys, time
R = pathlib.Path("<repo>")
sys.path.insert(0, str(R / "tools/playbook"))
import tag_index as ti

t = time.time()
heads = ti.read_worktree_heads(R)
live, digests, keys, skipped = ti.read_live_versions(R, "tools/playbook")
print(f"worktrees {len(heads)}, skipped {len(skipped)}, live digests {len(digests)}, live pairs {len(live)}, "
      f"conf keys {len(keys)}, derive took {time.time() - t:.1f}s")
per = collections.Counter(e for e, _ in live)
print("live versions per extractor, top:", per.most_common(12))

db = ti.derive_index_path(R)
print(f"db {db.stat().st_size / 1e6:.0f} MB")
con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True, timeout=120)
ps = con.execute("PRAGMA page_size").fetchone()[0]
print("pages", con.execute("PRAGMA page_count").fetchone()[0], "free", con.execute("PRAGMA freelist_count").fetchone()[0], "size", ps)
print("trees built", con.execute("SELECT count(*), count(DISTINCT versions), count(DISTINCT tree) FROM tree_built").fetchone())
for tb in ("blob_row", "path_row", "blob_parsed", "tree_path", "dirty_path"):
    print(tb, con.execute(f"SELECT count(*) FROM {tb}").fetchone()[0])
stored = collections.Counter()
rows = {}
for tb in ("blob_row", "path_row"):
    for e, v, n in con.execute(f"SELECT extractor, version, count(*) FROM {tb} GROUP BY 1,2"):
        rows[(e, v)] = rows.get((e, v), 0) + n
dead = {k: n for k, n in rows.items() if k not in live}
print(f"stored pairs {len(rows)}, dead pairs {len(dead)}, rows live {sum(rows.values()) - sum(dead.values())}, dead {sum(dead.values())}")
print("heaviest extractors:", collections.Counter({}) + sum((collections.Counter({e: n}) for (e, _), n in rows.items()), collections.Counter()).__class__(
    {}) or "")
heavy = collections.Counter()
for (e, _), n in rows.items():
    heavy[e] += n
for e, n in heavy.most_common(10):
    print(f"  {n:>9} {e}  stored versions {len([1 for k in rows if k[0] == e])}  live {per[e]}")
try:
    for name, b in con.execute("SELECT name, sum(pgsize) FROM dbstat GROUP BY name ORDER BY 2 DESC LIMIT 14"):
        print(f"  {b / 1e6:8.0f} MB {name}")
except sqlite3.Error as exc:
    print("dbstat:", exc)
```

## Whether two versions give different rows for one blob

`compare_versions.py`

```python
"""Read-only: do two extractor versions yield different rows for the same blob? And which files make versions differ?"""
import collections, hashlib, itertools, pathlib, sqlite3, sys, time
R = pathlib.Path("<repo>")
sys.path.insert(0, str(R / "tools/playbook"))
import tag_index as ti
db = ti.derive_index_path(R)
con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True, timeout=300)
print(f"db {db.stat().st_size / 1e6:.0f} MB")
parsed = collections.defaultdict(set)          # (ex, ver) -> blobs read
for b, e, v in con.execute("SELECT blob, extractor, version FROM blob_parsed"):
    parsed[(e, v)].add(b)
print("versions stored per extractor:", collections.Counter(collections.Counter(e for e, _ in parsed).values()))
sig = {}                                       # (ex, ver, blob) -> order-free digest of its rows, and count
n = collections.Counter()
for row in con.execute("SELECT blob, extractor, version, tag, kind, line, end_line, text FROM blob_row"):
    k = (row[1], row[2], row[0])
    h = int.from_bytes(hashlib.blake2b(repr(row[3:]).encode("utf-8", "replace"), digest_size=8).digest(), "big")
    sig[k] = (sig.get(k, 0) + h) & (2**64 - 1); n[k] += 1
con.close()
byex = collections.defaultdict(list)
for e, v in parsed:
    byex[e].append(v)
same = diff = rows_same = 0
bad = collections.Counter(); sample = []
for e, vs in byex.items():
    for a, b in itertools.combinations(sorted(vs), 2):
        for blob in parsed[(e, a)] & parsed[(e, b)]:
            if sig.get((e, a, blob), 0) == sig.get((e, b, blob), 0) and n[(e, a, blob)] == n[(e, b, blob)]:
                same += 1; rows_same += n[(e, a, blob)]
            else:
                diff += 1; bad[e] += 1
                if len(sample) < 6: sample.append((e, a, b, blob[:12], n[(e, a, blob)], n[(e, b, blob)]))
print(f"(extractor, blob) pairs in two versions: identical {same}, different {diff}; rows in identical pairs {rows_same}")
print("different by extractor:", bad.most_common(), sample)

# which closure files differ between live worktrees
tree_lib, _ = ti.load_memory_tree()
import import_walk
mt = str(pathlib.Path(tree_lib.__file__).parent)
heads = ti.read_worktree_heads(R)
main_reg = R / "tools/playbook"
print("closure helper:", [x for x in dir(import_walk) if "closure" in x])
for mod in ("tag_index", "record_extract"):
    variants = collections.defaultdict(set)
    size = 0
    for top, _h in heads:
        d = pathlib.Path(top) / "tools/playbook"
        if not (d / f"{mod}.py").is_file(): continue
        try:
            files = import_walk.derive_module_closure([str(d / f"{mod}.py")], [str(d), mt])
        except Exception as exc:
            print("closure failed", exc); break
        size = len(list(files))
        for f in files:
            p = pathlib.Path(f)
            variants[p.name].add(hashlib.sha256(p.read_bytes()).hexdigest()[:8])
    print(mod, "closure files", size, "| variants:", {k: len(v) for k, v in sorted(variants.items(), key=lambda kv: -len(kv[1]))})
```

## Which closure files differ between the worktrees

`variants.py`

```python
import collections, hashlib, pathlib, sys
R = pathlib.Path("<repo>"); sys.path.insert(0, str(R/"tools/playbook"))
import tag_index as ti
tl,_=ti.load_memory_tree(); import import_walk
mt=str(pathlib.Path(tl.__file__).parent); heads=ti.read_worktree_heads(R)
for mod in ("tag_index","record_extract","instruction_units"):
    var=collections.defaultdict(set); own=set(); vers=set(); size=0
    for top,_h in heads:
        d=pathlib.Path(top)/"tools/playbook"
        if not (d/f"{mod}.py").is_file(): continue
        fs=import_walk.derive_module_closure(str(d/f"{mod}.py"),[str(d),mt]); size=max(size,len(fs))
        for f in fs: var[pathlib.Path(f).name].add(hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()[:8])
        vers.add(import_walk.derive_closure_version([str(d/f"{mod}.py")],[str(d),mt]))
    print(mod,"closure",size,"files · versions",len(vers),"·",{k:len(v) for k,v in sorted(var.items(),key=lambda kv:-len(kv[1]))})
```

## What dropping one version costs, and whether its pages are used again

`probe_gc.py`

```python
"""On a private copy: what does dropping one whole version cost, and are its pages reused without VACUUM?"""
import pathlib, sqlite3, sys, time
R = pathlib.Path("<repo>")
S = pathlib.Path("<scratch>")
sys.path.insert(0, str(R / "tools/playbook"))
import tag_index as ti
copy = S / "index-copy.db"
src = sqlite3.connect(f"file:{ti.derive_index_path(R).as_posix()}?mode=ro", uri=True, timeout=120)
dst = sqlite3.connect(copy, isolation_level=None)
src.backup(dst); src.close()
mb = lambda: round(copy.stat().st_size / 1e6)
free = lambda: dst.execute("PRAGMA freelist_count").fetchone()[0] * 4096 // 10**6
vers = dst.execute("SELECT version, count(*) FROM path_row WHERE extractor=? GROUP BY 1", (ti.CITATIONS,)).fetchall()
print("citation versions stored", vers, "size", mb(), "MB")
cols = {"blob_row": "blob,extractor,version||'x',tag,kind,line,end_line,text",
        "path_row": "path,blob,extractor,version||'x',conf,tag,kind,line", "blob_parsed": "blob,extractor,version||'x'"}
def add():
    t = time.time(); dst.execute("BEGIN IMMEDIATE")
    for tb, c in cols.items():
        dst.execute(f"INSERT INTO {tb} SELECT {c} FROM {tb} WHERE version NOT LIKE '%x'")
    dst.execute("COMMIT"); print(f"  add a version: {time.time() - t:.0f}s, file {mb()} MB, free {free()} MB")
def drop():
    t = time.time(); dst.execute("BEGIN IMMEDIATE")
    for tb in cols:
        dst.execute(f"DELETE FROM {tb} WHERE version LIKE '%x'")
    dst.execute("COMMIT"); print(f"  drop a version: {time.time() - t:.0f}s, file {mb()} MB, free {free()} MB")
for _ in range(2):
    add(); drop()
dst.close(); copy.unlink()
```

## The shared layout against the per-version one

`concept_shared_rows.py`

```python
"""Concept test: the index's rows stored once per content, against the per-version layout, on a private copy.

python concept_shared_rows.py <repo> <scratch-dir>
Loses if: a reading version's served rows differ from the per-version layout's, or the whole-view read is
more than twice as slow, or a further version costs more than a tenth of what it costs today.
"""
import hashlib, pathlib, sqlite3, sys, time
R, S = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sys.path.insert(0, str(R / "tools/playbook"))
import tag_index as ti

old, new = S / "old.db", S / "new.db"
for p in (old, new):
    p.unlink(missing_ok=True)
src = sqlite3.connect(f"file:{ti.derive_index_path(R).as_posix()}?mode=ro", uri=True, timeout=600)
con = sqlite3.connect(old, isolation_level=None)
con.execute("PRAGMA journal_mode=OFF"); con.execute("PRAGMA synchronous=OFF")
con.execute(f"ATTACH '{ti.derive_index_path(R).as_posix()}' AS live")
for st in ti.SCHEMA.split(";"):
    if st.strip():
        con.execute(st)
con.execute("BEGIN")
for t in ("tree_path", "blob_row", "path_row", "dirty_path", "tree_built", "blob_parsed"):
    con.execute(f"INSERT INTO main.{t} SELECT * FROM live.{t}")
con.execute("COMMIT"); con.execute("DETACH live"); src.close()
mb = lambda p: p.stat().st_size / 1e6
vers = [v for (v,) in con.execute("SELECT DISTINCT version FROM blob_parsed WHERE extractor=?", (ti.CITATIONS,))]
print(f"per-version layout: {len(vers)} versions of the citations extractor, {mb(old):.0f} MB")

n = sqlite3.connect(new, isolation_level=None)
n.execute("PRAGMA journal_mode=OFF"); n.execute("PRAGMA synchronous=OFF")
n.executescript("""
CREATE TABLE tree_path(tree TEXT, path TEXT, blob TEXT, PRIMARY KEY(tree, path));
CREATE INDEX tree_path_blob ON tree_path(blob);
CREATE TABLE blob_row(rows TEXT, tag TEXT, kind TEXT, line INTEGER, end_line INTEGER, text TEXT);
CREATE INDEX blob_row_key ON blob_row(rows);
CREATE TABLE path_row(named TEXT, path TEXT, blob TEXT, extractor TEXT, tag TEXT, kind TEXT, line INTEGER);
CREATE INDEX path_row_key ON path_row(path, blob);
CREATE INDEX path_row_tag ON path_row(tag);
CREATE INDEX path_row_named ON path_row(named);
CREATE TABLE blob_parsed(blob TEXT, extractor TEXT, version TEXT, rows TEXT, PRIMARY KEY(blob, extractor, version)) WITHOUT ROWID;
CREATE TABLE path_named(extractor TEXT, version TEXT, conf TEXT, path TEXT, blob TEXT, named TEXT,
                        PRIMARY KEY(extractor, version, conf, path, blob)) WITHOUT ROWID;
""")
n.execute(f"ATTACH '{old.as_posix()}' AS o")
h = lambda *a: hashlib.sha256(repr(a).encode("utf-8", "replace")).hexdigest()[:16]
sizes = []
seen_rows, seen_named = set(), set()
for ex_versions in range(max(len([1 for _ in con.execute("SELECT DISTINCT version FROM blob_parsed WHERE extractor=?", (e,))])
                             for (e,) in con.execute("SELECT DISTINCT extractor FROM blob_parsed"))):
    n.execute("BEGIN")
    for (ex,) in con.execute("SELECT DISTINCT extractor FROM blob_parsed").fetchall():
        vs = [v for (v,) in con.execute("SELECT DISTINCT version FROM blob_parsed WHERE extractor=? ORDER BY 1", (ex,))]
        if ex_versions >= len(vs):
            continue
        v = vs[ex_versions]
        got = {b: [] for (b,) in con.execute("SELECT blob FROM blob_parsed WHERE extractor=? AND version=?", (ex, v))}
        for b, *r in con.execute("SELECT blob,tag,kind,line,end_line,text FROM blob_row WHERE extractor=? AND version=?", (ex, v)):
            got[b].append(tuple(r))
        for b, rows in got.items():
            key = h(b, ex, rows)
            n.execute("INSERT INTO blob_parsed VALUES (?,?,?,?)", (b, ex, v, key))
            if key not in seen_rows:
                seen_rows.add(key)
                n.executemany("INSERT INTO blob_row VALUES (?,?,?,?,?,?)", [(key, *r) for r in rows])
        named = {}
        for p, b, c, *r in con.execute("SELECT path,blob,conf,tag,kind,line FROM path_row WHERE extractor=? AND version=?", (ex, v)):
            named.setdefault((c, p, b), []).append(tuple(r))
        for (c, p, b), rows in named.items():
            rows = [r for r in rows if r[1] != "parsed"]
            key = h(p, b, ex, rows)
            n.execute("INSERT INTO path_named VALUES (?,?,?,?,?,?)", (ex, v, c, p, b, key))
            if key not in seen_named:
                seen_named.add(key)
                n.executemany("INSERT INTO path_row VALUES (?,?,?,?,?,?,?)", [(key, p, b, ex, *r) for r in rows])
    n.execute("COMMIT"); sizes.append(mb(new))
n.execute("INSERT INTO tree_path SELECT * FROM o.tree_path")
print("shared layout, MB after each version:", [round(s) for s in sizes], "and with the trees", round(mb(new)))

# the whole-view read, each layout, for each version set a built tree names; answers compared
def served(c, shared, exv, conf, tree):
    c.execute("CREATE TEMP TABLE IF NOT EXISTS vv(extractor TEXT PRIMARY KEY, version TEXT)"); c.execute("DELETE FROM vv")
    c.executemany("INSERT INTO vv VALUES (?,?)", exv.items())
    c.execute("CREATE TEMP TABLE IF NOT EXISTS vp(path TEXT PRIMARY KEY, blob TEXT)"); c.execute("DELETE FROM vp")
    c.execute("INSERT INTO vp SELECT path, blob FROM tree_path WHERE tree=?", (tree,))
    q = ("SELECT p.tag,p.path,p.line,p.kind,p.blob,p.extractor FROM vv w CROSS JOIN path_named m ON m.extractor=w.extractor "
         "AND m.version=w.version AND m.conf=? JOIN vp v ON v.path=m.path AND v.blob=m.blob JOIN path_row p ON p.named=m.named"
         if shared else
         "SELECT p.tag,p.path,p.line,p.kind,p.blob,p.extractor FROM vv w CROSS JOIN path_row p ON p.extractor=w.extractor "
         "AND p.version=w.version JOIN vp v ON p.path=v.path AND p.blob=v.blob WHERE p.conf=? AND p.kind<>'parsed'")
    t = time.time(); rows = sorted(c.execute(q, (conf,)).fetchall(), key=repr); return rows, time.time() - t
confs = [c for (c,) in con.execute("SELECT DISTINCT conf FROM path_row")]
trees = [t for (t,) in con.execute("SELECT DISTINCT tree FROM tree_built")]
per = {}
for (e,) in con.execute("SELECT DISTINCT extractor FROM blob_parsed"):
    per[e] = [v for (v,) in con.execute("SELECT DISTINCT version FROM blob_parsed WHERE extractor=? ORDER BY 1", (e,))]
for i in range(max(map(len, per.values()))):
    exv = {e: v[i] for e, v in per.items() if i < len(v)}
    for tree in trees:
        for conf in confs:
            a, ta = served(con, False, exv, conf, tree)
            if not a:
                continue
            for _ in range(2):  # the second read is warm
                a, ta = served(con, False, exv, conf, tree); b, tb = served(n, True, exv, conf, tree)
            print(f"version set {i} tree {tree[:8]}: {len(a)} rows, equal {a == b}, per-version {ta:.2f}s, shared {tb:.2f}s")
# liveness: the comparison sees a changed row
n.execute("UPDATE path_row SET line=line+1 WHERE rowid=(SELECT min(rowid) FROM path_row)")
print("liveness, one row moved:", any(served(con, False, {e: v[0] for e, v in per.items()}, c, t)[0]
      != served(n, True, {e: v[0] for e, v in per.items()}, c, t)[0] for c in confs for t in trees))
con.close(); n.close()
for p in (old, new):
    p.unlink()
```

