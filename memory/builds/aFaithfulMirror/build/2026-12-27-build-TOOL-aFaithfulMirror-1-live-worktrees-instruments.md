**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aSharedRows-1

# Instruments of the live-worktrees measurement

Both read the node's worktrees and write nothing. Neither opens the index. Run each from the root of a worktree of this
repository. The first takes that root as its argument, the second none.

## Whose answer is right

`cross.py <root>` compares what `<root>` derives for each worktree with what that one derives for itself.

```python
"""read-only: what each worktree derives for itself against what READER derives for it. Never opens the index."""
import json, pathlib, subprocess, sys, time
reader = pathlib.Path(sys.argv[1])
code = ("import sys,json,pathlib\nr=pathlib.Path(sys.argv[1]);k=pathlib.Path(sys.argv[2])\n"
        "sys.path.insert(0,str(k))\nimport tag_index as ti\nout={}\n"
        "for t in sys.argv[3:]:\n"
        "  p=pathlib.Path(t)/'tools/playbook/namespaces.toml'\n"
        "  try: out[t]=ti.derive_extractor_versions(ti.read_namespaces(p),p.parent)\n"
        "  except Exception as e: out[t]={'error':repr(e)[:200]}\n"
        "print(json.dumps(out))")
def run(kit, tops):
    p = subprocess.run([sys.executable, "-B", "-c", code, str(kit), str(kit/"tools/playbook"), *tops], capture_output=True, text=True, encoding="utf-8")
    return json.loads(p.stdout) if p.stdout else {t: {"error": p.stderr[-300:]} for t in tops}
wl = subprocess.run(["git","-C",str(reader),"worktree","list","--porcelain"],capture_output=True,text=True).stdout
tops=[l[9:] for l in wl.splitlines() if l.startswith("worktree ")]
tops=[t for t in tops if (pathlib.Path(t)/"tools/playbook/namespaces.toml").is_file()]
t0=time.time(); seen=run(reader,tops); print("reader over",len(tops),"worktrees: %.1fs"%(time.time()-t0))
for t in tops:
    own=run(pathlib.Path(t),[t])[t]; s=seen[t]
    bad=[k for k in own if own[k]!=s.get(k)]
    print("%-28s wrong %2d of %2d %s"%(t.rsplit("/",1)[-1],len(bad),len(own),own.get("error","")or s.get("error","")))
```

## The rules and their cost

`proto.py` times the three rules under both cache keys, then grades the second rule against each worktree itself.

```python
"""read-only prototype: item 1 (own memory-tree), item 2 (order by dir position, name), old rule kept for the truth of old-code trees."""
import sys,time,pathlib,hashlib,os,subprocess,json,functools
sys.dont_write_bytecode=True
kit=pathlib.Path("tools/playbook").resolve(); sys.path.insert(0,str(kit))
import tag_index as ti
from policy_value import resolve_kit_dir
tl,_=ti.load_memory_tree(); import import_walk as iw
runmt=pathlib.Path(tl.__file__).parent
orig=iw.scan_static_names.__wrapped__
@functools.lru_cache(maxsize=None)
def bytext(source): return orig(source,"<text>")
def names(cache): iw.scan_static_names = iw_saved if cache=="path" else (lambda s,p: bytext(s))
iw_saved=iw.scan_static_names
def ver(src,dirs,order):
    ps=iw.derive_module_closure(src,dirs)
    if order=="abs": ps=sorted(ps)
    else:
        nd=[os.path.normcase(os.path.normpath(d)) for d in dirs]
        ps=sorted(ps,key=lambda p:(nd.index(os.path.normcase(os.path.dirname(p))),os.path.basename(p)))
    h=hashlib.sha256()
    for p in ps: h.update(open(p,"rb").read())
    return h.hexdigest()[:12]
def versions(top,own,order):
    reg=pathlib.Path(top)/"tools/playbook"; rows=ti.read_namespaces(reg/"namespaces.toml")
    mt=resolve_kit_dir("memory-tree","tree_lib.py",reg) if own else runmt
    out={};by={}
    for n in [ti.CITATIONS]+[r["extractor"] for r in rows]:
        s=ti.resolve_extractor_module(n.partition(":")[0],reg)
        if s not in by: by[s]=ver(str(s),[str(s.parent),str(mt)],order)
        out[n]=by[s]
    return out
tops=[t for t,_h in ti.read_worktree_heads(".") if (pathlib.Path(t)/"tools/playbook/namespaces.toml").is_file()]
print(len(tops),"worktrees")
for cache in ("path","text"):
    for own,order in ((False,"abs"),(True,"abs"),(True,"pos")):
        iw_saved.cache_clear(); bytext.cache_clear(); names(cache)
        t=time.time(); r={x:versions(x,own,order) for x in tops}; print(cache,"own" if own else "running",order,"%.1fs"%(time.time()-t)); 
        if own and order=="abs": mine=r
code="import sys,json,pathlib\nk=pathlib.Path(sys.argv[1])\nsys.path.insert(0,str(k))\nimport tag_index as ti\nprint(json.dumps(ti.derive_extractor_versions(ti.read_namespaces(k/'namespaces.toml'),k)))"
bad=0
for t in tops:
    p=subprocess.run([sys.executable,"-B","-c",code,str(pathlib.Path(t)/"tools/playbook")],capture_output=True,text=True)
    if json.loads(p.stdout or "{}")!=mine[t]: bad+=1; print("WRONG",t,p.stderr[-200:])
print("own memory-tree, absolute order: wrong for",bad,"of",len(tops))
```
