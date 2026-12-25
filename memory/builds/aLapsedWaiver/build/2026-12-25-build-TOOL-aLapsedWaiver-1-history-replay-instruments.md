# Instruments: the history replay

**Serves:** research TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-1

The scripts the replay ran, verbatim. Each names a scratch folder of node `a`; point it at a clone of this repository.
`fixes.py` writes the list the other two read.

## `fixes.py`

~~~~python
import subprocess,re,sys,json
R=sys.argv[1]
def g(*a,stdin=None): return subprocess.run(["git","-C",R,*a],input=stdin,capture_output=True).stdout.decode("utf-8","replace")
ROUTED=("tools/","skills/"); FILES={"coding-governance-agents.template.md","WIRE-INTO-PROJECT.md"}
routed=lambda p:p.startswith(ROUTED) or p in FILES
raw=g("log","HEAD","--no-merges","--no-renames","--raw","--numstat","-z","--no-abbrev","--format=%x1e%H%x1f%cI%x1f%s%x1f%(trailers:key=Red-fix,valueonly,separator=%x2c)%x1f")
out=[]
for rec in raw.split("\x1e")[1:]:
    sha,date,subj,rf,rest=rec.split("\x1f",4)
    if not rf.strip(): continue
    toks=iter(rest.split("\0")); files={}
    for t in toks:
        t=t.lstrip("\n")
        if t.startswith(":"):
            p=next(toks,""); files.setdefault(p,{})["st"]=t.split()[-1]
        else:
            m=re.match(r"(\d+|-)\t(\d+|-)\t(.+)$",t,re.S)
            if m: files.setdefault(m[3],{})["n"]=None if m[1]=="-" else (int(m[1]),int(m[2]))
    out.append(dict(sha=sha,date=date,subj=subj,rf=rf.strip(),files=files))
json.dump(out,open(sys.argv[2],"w"))
print(len(out),"red-fix commits")
import collections
rows=[]
for c in out:
    r={p:f for p,f in c["files"].items() if routed(p)}
    n=sum(sum(f["n"]) for f in r.values() if f.get("n")); b=any(f.get("n") is None and "st" in f for f in r.values())
    rows.append((len(r),n,b,c))
print("paths histogram",sorted(collections.Counter(x[0] for x in rows).items()))
v=sorted(x[1] for x in rows); print("lines pct",[v[int(len(v)*q)] if q<1 else v[-1] for q in (.5,.75,.9,.95,1)])
for k in range(1,12):
    print("files<=",k,sum(1 for x in rows if x[0]<=k), "and <=69 lines",sum(1 for x in rows if x[0]<=k and x[1]<=69))
print("over 3 files or 69 lines:")
for a,n,b,c in rows:
    if a>3 or n>69 or b: print(c["sha"][:10],c["date"][:10],a,n,b,c["rf"][:40],"|",c["subj"][:110])
~~~~

## `limits.py`

~~~~python
import sys,json
sys.path.insert(0,sys.argv[1]+"/tools/memory-tree")
import routed_commits as rc
R=sys.argv[1]
fx=json.load(open(sys.argv[2]))
par={}
import subprocess
o=subprocess.run(["git","-C",R,"log","--no-walk=unsorted","--stdin","--format=%H %P"],input="\n".join(c["sha"] for c in fx).encode(),capture_output=True).stdout.decode().split("\n")
for l in o:
    if l: a=l.split(); par[a[0]]=a[1:]
E=["tools/","skills/","coding-governance-agents.template.md","WIRE-INTO-PROJECT.md"]
found=rc.check_red_fix_limits(R,[{"sha":c["sha"],"parents":par[c["sha"]]} for c in fx],E,"memory",[])
print(len(found),"over a limit")
W=subprocess.run(["git","-C",R,"show","HEAD:.memory-tree.conf"],capture_output=True).stdout.decode()
W=[l for l in W.split("\n") if l.startswith("ROUTED_COMMIT_WAIVED")][0].split('"')[1].split()
D={c["sha"]:c for c in fx}
for s,f in found.items():
    print(s[:10],D[s]["date"][:10],"WAIVED" if any(s.startswith(w) for w in W) else "NOT-WAIVED",D[s]["subj"][:70]); [print("     ",x[:260]) for x in f]
print("waived, red-fix, no limit finding:",[w for w in W if any(s.startswith(w) for s in D) and not any(s.startswith(w) for s in found)])
print("waived, not red-fix:",sum(1 for w in W if not any(s.startswith(w) for s in D)),"of",len(W))
json.dump({s:f for s,f in found.items()},open(sys.argv[3],"w"))
~~~~

## `whole.py`

~~~~python
import sys,time,os
R=sys.argv[1]; sys.path.insert(0,R+"/tools/memory-tree")
import routed_commits as rc
rc.check_deviation_join=lambda *a:([],[])
real=rc.load_conf
def lc(repo):
    c=real(repo); c["ROUTED_COMMIT_WAIVED"]=""; return c
rc.load_conf=lc
env=dict(os.environ); env.pop("GATE_PUSH_BASE",None)
if len(sys.argv)>2: env["GATE_PUSH_BASE"]=sys.argv[2]
os.chdir(R)
for i in range(2):
    t=time.time(); code,lines=rc.check_routed_commits(R,env); print("exit",code,"in %.1fs"%(time.time()-t),"git calls",rc.GIT_SPAWNS[0])
sys.stdout.reconfigure(encoding="utf-8")
print("\n".join(l[:330] for l in lines))
~~~~

## `options.py`

~~~~python
import json,subprocess,re,collections
S="C:/Temp/claude/s/846769826696/scratchpad/"; R=S+"replay"
g=lambda *a:subprocess.run(["git","-C",R,*a],capture_output=True).stdout.decode("utf-8","replace")
fx=json.load(open(S+"fixes.json")); D={c["sha"]:c for c in fx}
E=("tools/","skills/"); F={"coding-governance-agents.template.md","WIRE-INTO-PROJECT.md"}
routed=lambda p:p.startswith(E) or p in F
over=json.load(open(S+"over.json"))
# renders proved fresh by running the declared check in a checkout of that commit
FRESH={"f98add18f7","d6fd2e0922","e5b59e23f1","1dcad425d4","d1df0f2d9e"}
GEN=lambda p:p in("tools/gate-legs.json",".claude/roles.json",".governance/policy.json") or p.startswith(".claude/agents/")
def judge(c,cap,line,gen):
    fs=c["files"]; skip={p for p in fs if gen and GEN(p) and c["sha"][:10] in FRESH}
    r=[p for p in fs if routed(p) and p not in skip]
    n=sum(sum(fs[p]["n"]) for p in r if fs[p].get("n"))
    out=[]
    if len(r)>cap or n>line: out.append(f"L1 {len(r)}/{n}")
    old=over.get(c["sha"],[])
    if any(x.startswith("L2") for x in old) and not all(p in skip for p in re.findall(r"[^ ,]+",[x for x in old if x.startswith("L2")][0].split(": ")[1])): out.append("L2")
    out+= [x[:2] for x in old if x[:2] in("L3","L4")]
    return out
opts={"today (3 files, 69 lines)":(3,69,0),"generated exempt only":(3,69,1),"6 files":(6,69,0),"no file cap":(999,69,0),
 "generated + 6":(6,69,1),"generated + 7":(7,69,1),"generated + no cap":(999,69,1),"generated + no cap, 100 lines":(999,100,1)}
for k,(a,b,c) in opts.items():
    ref={x["sha"][:10]:judge(x,a,b,c) for x in fx}; ref={s:v for s,v in ref.items() if v}
    print(f"{k:32s} refused {len(ref):2d}  ", " ".join(f"{s}({'+'.join(v)})" for s,v in ref.items()))
# landings
TIP="7e22984c132a92291426aa4530e2a19c0f00fdea"; fp=set(g("rev-list","--first-parent",TIP).split())
conf=g("show","HEAD:.memory-tree.conf"); W=[l for l in conf.split("\n") if l.startswith("ROUTED_COMMIT_WAIVED")][0].split('"')[1].split()
by=collections.defaultdict(list)
for w in W:
    s=g("rev-parse",w).strip(); l=s if s in fp else ([x for x in g("rev-list","--topo-order","--ancestry-path",f"{s}..{TIP}").split() if x in fp] or [None])[-1]
    by[g("log","-1","--format=%h %cs %s",l).strip()[:105] if l else "NOT ON origin/main"].append(w[:10])
print(len(by),"landings"); [print(" ",len(v),k,"|"," ".join(v)) for k,v in by.items()]
~~~~
