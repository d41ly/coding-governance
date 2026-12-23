# Instruments: the four concept tests

**Serves:** none — the concept tests that precede units 36 to 39; each spec cites them, and the ask they are named for has no spec
**Caused-by:** TOOL-aCountedHours-36

Every script the four tests ran, verbatim, so a figure in the record beside this one can be produced again.
The paths inside them name a scratch folder of node a that is gone; point them at a clone of this repository.

## Test 1, no wait for the quick checks

### `t1.sh`

````bash
cd C:/Temp/claude/s/090782440212/scratchpad/ct
git -C disp update-ref refs/remotes/origin/main dcfa927097; git -C remote.git update-ref refs/heads/main dcfa927097
export GOV_REMOTE=origin GOV_DEFAULT_BRANCH=main GATE_REGEN_CHECK=0
sum() { awk -F'\t' '$1=="leg"{print $2"\t"$3}' "$(git -C $1 rev-parse --absolute-git-dir)/gate-pass-legs.txt"; }
meta() { awk -F'\t' '$1=="verdict"||$1=="wall_s"||$1=="head"||$1=="shell"{printf "%s=%s ",$1,substr($2,1,10)}' "$(git -C $1 rev-parse --absolute-git-dir)/gate-pass-legs.txt"; }
C="d00e7eaf1a a519988ca0 d308cf4c21 31d63b904f"; set -- $C
i=0
for pair in "d308cf4c21 31d63b904f" "31d63b904f 1fd9b201bc"; do
 set -- $pair; i=$((i+1)); X=$1; Y=$2
 # quiet: the unit's checks, nothing else moving in its tree
 git -C disp worktree add -q --detach ../r2q$i $X; ( cd r2q$i && bash tools/run-gates/pass-legs.sh --base $X^ ) >r2q$i.log 2>&1; echo "pair$i quiet rc=$? $(meta r2q$i)"; sum r2q$i | sort > r2q$i.legs
 # A: a snapshot copy of the finished unit is checked while the run's own tree goes on to the next unit
 s=$EPOCHREALTIME; git -C disp worktree add -q --detach ../r2a$i $X; e=$EPOCHREALTIME; echo "pair$i copy made in $(awk "BEGIN{print $e-$s}")s"
 git -C disp worktree add -q --detach ../r2run$i $X
 ( cd r2a$i && bash tools/run-gates/pass-legs.sh --base $X^ ) >r2a$i.log 2>&1 & p=$!
 ( cd r2run$i; for f in $(git diff --name-only $X $Y); do git checkout -q $Y -- "$f" 2>/dev/null || git rm -q --cached "$f"; sleep 2; done; git -c user.name=t -c user.email=t@t commit -qm "next unit"; bash tools/run-gates/pass-legs.sh --base $X ) >r2run$i.log 2>&1; r2=$?
 wait $p; echo "pair$i A finished-unit rc=$? $(meta r2a$i)"; sum r2a$i | sort > a$i.legs; echo "pair$i A next-unit rc=$r2 $(meta r2run$i)"; sum r2run$i | sort > run$i.legs
 cmp -s r2q$i.legs a$i.legs && echo "pair$i verdicts SAME" || { echo "pair$i verdicts DIFFER"; diff r2q$i.legs a$i.legs; }
done
# control: the next unit writes in the tree being checked
git -C disp worktree add -q --detach ../ctl d308cf4c21
( cd ctl && bash tools/run-gates/pass-legs.sh --base d308cf4c21^ ) >ctl.log 2>&1 & p=$!
( cd ctl; sleep 15; for f in $(git diff --name-only d308cf4c21 31d63b904f); do git checkout -q 31d63b904f -- "$f"; sleep 3; done )
wait $p; echo "control same tree rc=$? $(meta ctl)"; sum ctl | sort > ctl.legs; diff r2q1.legs ctl.legs
# planted failure: a function whose name the lexicon refuses, map left stale
git -C disp worktree add -q --detach ../bad d308cf4c21
( cd bad; printf '\n\ndef frobnicate_order(x):\n    return x\n' >> tools/roles/handoff.py; git -c user.name=t -c user.email=t@t commit -qam "planted failure" )
B=$(git -C bad rev-parse HEAD); git -C disp worktree add -q --detach ../main $B
( cd bad && bash tools/run-gates/pass-legs.sh --base $B^ ) >bad.log 2>&1; echo "planted rc=$? $(meta bad)"; sum bad | grep -v "ok$"
````

### `red.js`

````js
const {execSync}=require('child_process');const fs=require('fs'),path=require('path')
const R='C:/Temp/claude/s/090782440212/scratchpad/ct/'
const g=require('C:/projects/coding-governance/.claude/worktrees/focused-bell-ce5720/tools/hooks/scratch-guard.js')
const gd=t=>execSync('git rev-parse --absolute-git-dir',{cwd:R+t,encoding:'utf8'}).trim()
console.log('seen in the checked copy  ',g.readOpenReds(gd('bad'),R+'bad'))
console.log('seen in the run tree      ',g.readOpenReds(gd('main'),R+'main'))
const rows=fs.readFileSync(path.join(gd('bad'),'gate-ledger.tsv'),'utf8').split('\n').filter(l=>/^(fail|timeout)$/.test(l.split('\t')[2]))
fs.writeFileSync(path.join(gd('main'),'gate-ledger.tsv'),rows.join('\n')+'\n')
console.log('after copying the red rows',g.readOpenReds(gd('main'),R+'main'))
execSync('git -c user.name=t -c user.email=t@t commit -q --allow-empty -m "the next unit lands meanwhile"',{cwd:R+'main'})
console.log('after a later commit      ',g.readOpenReds(gd('main'),R+'main'))
````

### `t4/sim1.py`

````python
# one builder; how much wall does waiting for the quick checks cost, and how much comes back if only dependants wait
import json
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
D=json.load(open(T+'deps.json')); PER=json.load(open('C:/Temp/claude/s/090782440212/scratchpad/work/parallel/per.json'))
MAIN={'W':91.1*60/171,'L':54.7*60/84}
gen=('memory/map/','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/builds/','memory/guides/SESSION-KICKOFF.md','.lexicon.conf')
ov=lambda a,b:a==b or a.startswith(b.rstrip('/')+'/') or b.startswith(a.rstrip('/')+'/')
for b in 'WL':
    U=D[b];P=PER[b];L=sorted([u for u in U if u in P],key=lambda u:U[u]['t'])
    w={u:[p for p in U[u]['first'] if not p.startswith(gen)] for u in L}
    M={}
    def hold(a,c):
        k=(a,c)
        if k not in M: M[k]=a in U[c]['cf'] or c in U[a]['cf'] or any(ov(p,q) for p in w[a] for q in w[c])
        return M[k]
    nxt=sum(not hold(a,c) for a,c in zip(L,L[1:])); print(b,'next unit in line free to start',nxt,'of',len(L)-1)
    for leg in (14.7,3.0,12.0):
        for red in (0,.35):
            def run(wait,pick):
                t=0;ready={};q=L[:];idle=0;n=0
                while q:
                    best=None
                    for i,u in enumerate(q[:(12 if pick else 1)]):
                        if any(hold(v,u) for v in q[:i]): continue
                        r=t if not wait else max(ready.values(),default=0)
                        if not wait: r=max([t]+[ready[v] for v in ready if ready[v]>t and hold(v,u)])
                        if best is None or r<best[0]: best=(r,i)
                        if best[0]<=t: break
                    r,i=best;u=q.pop(i);s=max(t,r);idle+=s-t
                    e=s+MAIN[b]+P[u]['build']+P[u]['spec']+P[u]['disp']*.1
                    n+=1; fail=red and int(n*red)!=int((n-1)*red)
                    ready[u]=e+leg+(10+leg if fail else 0) # a red: ten minutes to fix, and the checks again
                    t=e
                    if fail and not wait: t+=10 # the one builder makes the fix
                return max(t,max(ready.values()))/60,idle/60
            a,_=run(True,False);x,i1=run(False,False);y,i2=run(False,True)
            print('  checks %4.1f min, red share %.2f: waits %.0f h | only dependants wait %.0f h (saves %.1f, left waiting %.1f) | and picks a free unit %.0f h (saves %.1f)'%(leg,red,a,x,a-x,i1,y,a-y))
````

## Test 2, faster dispatch and audit

### `open.sh`

````bash
cd C:/Temp/claude/s/090782440212/scratchpad/ct
while read -r slug n h; do
 d=pt-$slug-$n; [ -d $d ] || git -C disp worktree add -q --detach ../$d $h
 for v in v-status v-now; do
  rm -rf $d/tools/unattended; cp -r $v/tools/unattended $d/tools/unattended
  s=$EPOCHREALTIME; ( cd $d && timeout 900 bash tools/unattended/unattended.sh --audit $slug ) >out.$d.$v 2>err.$d.$v; rc=$?; e=$EPOCHREALTIME
  o=$(grep -c 'elapsed' out.$d.$v)
  echo "$slug rows=$n $v rc=$rc secs=$(awk "BEGIN{print $e-$s}") open=$o"
 done
 sed 's/elapsed.*ago//' out.$d.v-now | cmp -s - <(sed 's/elapsed.*ago//' out.$d.v-status) && echo same || echo DIFFER
done < points2.txt
````

### `pts.py`

````python
import sys,subprocess
sys.path.insert(0,'t4');sys.argv=['x']
from miss import git,builds
out=[]
for B,slug in builds.items():
    c=git('log','--reverse','--no-merges','--format=%H%x09%s%x09%(trailers:key=Pass,valueonly)','--','memory/builds/%s/RUN.md'%slug).split('\n')
    seen=0;L=[]
    for l in c:
        if '\t' not in l: continue
        h,s,p=l.split('\t'); n=git('show',h+':memory/builds/%s/RUN.md'%slug).count(' dispatch · item ')
        if n>seen and (p.strip()=='none'): L.append((n,h))
        seen=max(seen,n)
    print(B,len(L),file=sys.stderr)
    k=14 if B=='W' else 8
    out+=[(slug,)+L[int(i*(len(L)-1)/(k-1))] for i in range(k)]
open('points2.txt','w',newline='\n').write('\n'.join(' '.join(map(str,p)) for p in out)+'\n')
````

### `disp.sh`

````bash
cd C:/Temp/claude/s/090782440212/scratchpad/ct; export GOV_REMOTE=origin
F=memory/builds/dWellOiledMachine
for v in v-status v-now; do
 cd $v; git checkout -q HEAD -- memory; git reset -q
 u=""; u=$(for f in $F/spec/*.md; do i=$(echo $f | grep -oE "TOOL-dWellOiledMachine-[0-9]+"); grep -qE "fix-pass.*$i( |$)" $F/RUN.md || { grep -q "Status:.. CLOSED" $f && grep -q "item [0-9a-f]* $i " $F/RUN.md && echo $i; }; done | tail -1)
 sp=$(ls $F/spec/*-$u.md); sed -i 's/^phase: VERIFYING/phase: RUNNING/' $F/RUN.md; sed -i '0,/\*\*Status:\*\* CLOSED/s//**Status:** INPROGRESS/' $sp
 for i in 1 2; do s=$EPOCHREALTIME; timeout 1500 bash tools/unattended/unattended.sh --dispatch dWellOiledMachine --pass $u --writes tools/runtime/act.py$([ $i = 2 ] && echo " tools/runtime/spike.py") > ../disp.$v.$i 2>&1; rc=$?; e=$EPOCHREALTIME; echo "dispatch $v call$i $u rc=$rc secs=$(awk "BEGIN{print $e-$s}")"; done
 s=$EPOCHREALTIME; bash tools/unattended/unattended.sh --audit dWellOiledMachine > ../audit.$v.open 2>/dev/null; e=$EPOCHREALTIME; echo "audit with an open unit $v secs=$(awk "BEGIN{print $e-$s}")"
 cd ..
done
````

### `prof.py`

````python
import collections,sys
prev=None;c=collections.Counter();n=collections.Counter();first=last=None
stack=collections.Counter()
for l in open('C:/Temp/claude/s/090782440212/scratchpad/ct/audit.trace',encoding='utf8',errors='replace'):
    if not l.startswith('+'): continue
    p=l.lstrip('+').split('|',3)
    if len(p)<4: continue
    try:t=float(p[0])
    except: continue
    first=first or t; last=t
    if prev: c[prev[1:]]+=t-prev[0]; n[prev[1:]]+=1
    prev=(t,p[1],p[2],p[3][:60])
print('span',last-first)
agg=collections.Counter();an=collections.Counter()
for k,v in c.items(): agg[k[:2]]+=v; an[k[:2]]+=n[k]
for k,v in agg.most_common(14): print(round(v,1),an[k],k)
````

### The change under test

````diff
diff --git a/tools/unattended/unattended.sh b/tools/unattended/unattended.sh
index 91fc21a163..a0e06272f7 100644
--- a/tools/unattended/unattended.sh
+++ b/tools/unattended/unattended.sh
@@ -19883,7 +19883,6 @@ read_open_passes() { # run-state file · [current] -> the open keys of units nei
       _i=${_r#* dispatch · item }; _i=${_i%% · reason *}
       _g=${_i%% *}; _u=${_i#* }
       _decl=${_r#* · reason }
-      check_pass_open "$_g" "$_u" "$1" "$_decl" || continue
       _st=""; _sp="${SPEC_PATH[$_u]:-}"; [ -z "$_sp" ] || _st="${SPEC_ST[$_sp]:-}"
       case "$_st" in CLOSED|WONTDO)
         printf 'unattended: %s %s left out as terminal (%s), so its declared paths reserve nothing: %s\n' "$_g" "$_u" "$_st" "$_decl" >&2
@@ -19893,6 +19892,7 @@ read_open_passes() { # run-state file · [current] -> the open keys of units nei
         printf 'unattended: %s %s left out as deferred, so its declared paths reserve nothing until it is dispatched again: %s\n' "$_g" "$_u" "$_decl" >&2
         continue
       fi
+      check_pass_open "$_g" "$_u" "$1" "$_decl" || continue
       printf '%s\n' "$_r"
     done
 }
````

## Test 3: units side by side

### `t4/deps.py`

````python
# ground truth: unit b needs unit a when b's committed CODE uses a name or file that a's commit introduced
import json,re,sys,collections
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4'); sys.argv=['x']
from replay import git,builds,rows,cov,passc,norm,EX
CODE=re.compile(r'\.(py|sh|js|mjs|toml|json|ps1|conf|yml)$'); TOK=re.compile(r'[A-Za-z_][A-Za-z0-9_\-]{5,}')
SKIP=re.compile(r'^(memory/|help/|\.claude/roles\.json|tools/govkit/usage)|generated|package-lock|selftest-budgets|symbols\.json')
import subprocess
R='C:/Temp/claude/s/090782440212/scratchpad/ct/disp'
def added(sha):
    out=git('show','--format=','--no-renames','-U0',sha); f=None; r=collections.defaultdict(list); new=set(); isnew=False
    for l in out.split('\n'):
        if l.startswith('diff --git'): f=l.split(' b/')[-1]; isnew=False
        elif l.startswith('new file'): new.add(f)
        elif l.startswith('+') and not l.startswith('+++') and f and CODE.search(f) and not SKIP.search(f): r[f].append(l[1:])
    return r,new
res={}
if __name__!="__main__": builds={}
for B,slug in builds.items():
    pc=passc(slug); order=[]; first={}
    rw=collections.defaultdict(list)
    for ts,a,un,ps in rows(slug): rw[un].append((norm(ts),a,ps.split()))
    for un,cs in pc.items():
        if un in rw: order.append((cs[0][0],un))
    order.sort(); print(B,len(order))
    defs={} # token -> unit that introduced it
    U={}
    base=git('rev-parse',pc[order[0][1]][0][1]+'^').strip()
    known=set(TOK.findall(git('grep','-hE','[A-Za-z_]{6,}',base,'--','tools','skills','.githooks')))
    print('known tokens',len(known))
    for t,un in order:
        rs=sorted(rw[un]); t0,a0,F=rs[0]
        spec=[p for p in git('ls-tree','--name-only',a0,f'memory/builds/{slug}/spec/').split() if p.endswith(f'-{un}.md')]
        st=git('show',a0+':'+spec[0]) if spec else ''
        m=re.search(r'^###+ Edges\s*$(.*?)(?=^##)',st,re.M|re.S); cf=set()
        if m:
            for bl in re.split(r'\n- ',m.group(1)):
                if 'consumes-from' in bl[:30]: cf|=set(re.findall(r'(TOOL-%s-\d+)'%slug,bl.split('—')[0]))
        o=re.search(r'· order (\d+)',st)
        needs=collections.defaultdict(set); mine=set()
        for _,sha,fs,subj in pc[un]:
            ad,new=added(sha)
            for f,ls in ad.items():
                for l in ls:
                    if l.lstrip().startswith(('#','//','*')): continue
                    l=re.split(r'\s#\s|\s//\s',l)[0]
                    for k in set(TOK.findall(l)):
                        if k in defs and defs[k]!=un: needs[defs[k]].add(k)
                        elif k not in known: mine.add(k)
        # a name is INTRODUCED by a unit when it is a definition, a flag, a key or a new file's stem
        dd=set()
        for _,sha,fs,subj in pc[un]:
            ad,new=added(sha)
            for f,ls in ad.items():
                for l in ls:
                    for k in re.findall(r'(?:def|class|function)\s+([A-Za-z_]\w{5,})|^([a-z_]\w{5,})\(\)\s*\{|^([A-Z_]{6,})\s*=|^\[+([\w.\-]{6,})\]+|^id\s*=\s*"([\w.\-]{6,})"',l):
                        dd|={x for x in k if x}
            dd|={n.split('/')[-1].rsplit('.',1)[0] for n in new if CODE.search(n) and not SKIP.search(n) and len(n.split('/')[-1].rsplit('.',1)[0])>5}
        for k in dd:
            if k not in known and k not in defs: defs[k]=un
        known|=mine-dd
        U[un]=dict(t=t,t0=t0,order=o and int(o[1]),cf=sorted(cf-{un}),first=F,spec=sorted(set(TOK.findall(st)) ),defs=sorted(k for k in dd if defs.get(k)==un),needs={a:sorted(v) for a,v in needs.items()},ids=sorted(set(re.findall(r'TOOL-%s-\d+'%slug,st))-{un}))
    res[B]=U
    print('units needing an earlier unit of this build',sum(bool(u['needs']) for u in U.values()),'pairs',sum(len(u['needs']) for u in U.values()),'declared edges',sum(len(u['cf']) for u in U.values()),'true pairs that are declared',sum(a in u['cf'] for u in U.values() for a in u['needs']))
if __name__=="__main__": json.dump(res,open('C:/Temp/claude/s/090782440212/scratchpad/ct/t4/deps.json','w'))
````

### `t4/sim3.py`

````python
import json,re,collections,heapq
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
D=json.load(open(T+'deps.json')); PER=json.load(open('C:/Temp/claude/s/090782440212/scratchpad/work/parallel/per.json'))
MAIN={'W':91.1*60/171,'L':54.7*60/84}
gen=('memory/map/','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/builds/','memory/guides/SESSION-KICKOFF.md','.lexicon.conf')
ov=lambda a,b:a==b or a.startswith(b.rstrip('/')+'/') or b.startswith(a.rstrip('/')+'/')
for b in 'WL':
    U=D[b]; P=PER[b]; L=[u for u in U if u in P]; pos={u:i for i,u in enumerate(sorted(L,key=lambda u:U[u]['t']))}
    w={u:[p for p in U[u]['first'] if not p.startswith(gen)] for u in L}
    sp={u:set(U[u]['spec']) for u in L}
    shared=lambda a,c:any(ov(p,q) for p in w[a] for q in w[c])
    edge=lambda a,c:a in U[c]['cf'] or c in U[a]['cf']
    names=lambda a,c:bool([k for k in U[a]['defs'] if k in sp[a] and k in sp[c]]) or bool([k for k in U[c]['defs'] if k in sp[a] and k in sp[c]])
    ids=lambda a,c:a in U[c]['ids'] or c in U[a]['ids']
    need=lambda a,c:U[c]['needs'].get(a) or U[a]['needs'].get(c)
    rules={'today: order step too':lambda a,c:edge(a,c) or shared(a,c) or U[a]['order']!=U[c]['order'],
     '1 declared deps + shared files':lambda a,c:edge(a,c) or shared(a,c),
     '2a + names new in either spec':lambda a,c:edge(a,c) or shared(a,c) or names(a,c),
     '2b + spec mentions the other unit id':lambda a,c:edge(a,c) or shared(a,c) or ids(a,c),
     '2c + both':lambda a,c:edge(a,c) or shared(a,c) or ids(a,c) or names(a,c)}
    allp=[(a,c) for i,a in enumerate(L) for c in L[i+1:]]
    tr={p for p in allp if need(*p)}
    print('==',b,'units',len(L),'pairs',len(allp),'truly dependent',len(tr))
    for n,h in rules.items():
        H={p for p in allp if h(*p)}
        # schedule: actual order as priority; a unit starts when nothing running holds it and nothing EARLIER and unfinished holds it
        def hold(a,c): return (a,c) in H or (c,a) in H
        def run(k):
            q=sorted(L,key=pos.get); t=0;srv=0;R=[];done=set();wrong=[];ovl=0
            while q or R:
                go=True
                while go and len(R)<k:
                    go=False
                    for i,u in enumerate(q):
                        if any(hold(u,v) for _,v in R) or any(hold(u,v) for v in q[:i]): continue
                        s=max(t,srv); srv=s+MAIN[b]+P[u]['disp']*(0.1)   # dispatch at a tenth, as repaired
                        for _,v in R:
                            ovl+=1
                            x,y=sorted((u,v),key=pos.get)
                            if U[y]['needs'].get(x): wrong.append((x,y))
                        # a unit started before an unfinished earlier unit it needs is wrong too
                        for v in q[:i]:
                            if U[u]['needs'].get(v): wrong.append((v,u))
                        heapq.heappush(R,(srv+P[u]['build']+P[u]['spec']+P[u]['legs'],u)); q.pop(i); go=True; break
                t,u=heapq.heappop(R)
            return t/60,wrong,ovl
        base=run(1)[0]; r=[run(k) for k in (2,3,5)]
        print('%-38s held %5d · true held %3d/%d ·'%(n,len(H),len(tr&H),len(tr)),' | '.join('%d lanes %.2fx overlaps %d wrong %d (units %d)'%(k,base/x[0],x[2],len(set(x[1])),len({y for _,y in x[1]})) for k,x in zip((2,3,5),r)))
        if n[0] in '12' and n[:2] in('1 ','2c'):
            for x,y in sorted(set(r[1][1]))[:14]: print('     wrong',x.split('-')[-1],'->',y.split('-')[-1],U[y]['needs'][x][:6])
````

### `t4/sim4.py`

````python
import json,re,sys,collections
src=open('C:/Temp/claude/s/090782440212/scratchpad/ct/t4/sim3.py').read()
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
sys.path.insert(0,T); sys.argv=['x']
from replay import git,passc,builds,cov
from deps import CODE,SKIP,added
from miss import builds
D=json.load(open(T+'deps.json')); PER=json.load(open('C:/Temp/claude/s/090782440212/scratchpad/work/parallel/per.json'))
import heapq
MAIN={'W':91.1*60/171,'L':54.7*60/84}
gen=('memory/map/','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/builds/','memory/guides/SESSION-KICKOFF.md','.lexicon.conf','memory/project/code-purpose')
ov=lambda a,b:a==b or a.startswith(b.rstrip('/')+'/') or b.startswith(a.rstrip('/')+'/')
for b,slug in builds.items():
    pc=passc(slug); U=D[b];P=PER[b];L=[u for u in U if u in P]; pos={u:i for i,u in enumerate(sorted(L,key=lambda u:U[u]['t']))}
    w={u:[p for p in U[u]['first'] if not p.startswith(gen)] for u in L}
    real={};chg={};txt={}
    for u in L:
        fs=set();ch=set();tx=set()
        t,sha,f,s=[x for x in pc[u] if x[0]>=U[u]['t0']-60][0] if [x for x in pc[u] if x[0]>=U[u]['t0']-60] else pc[u][0]
        fs={p for p in f if not p.startswith(gen)}
        for l in git('show','--format=','-U0',sha).split('\n'):
            m=re.match(r'^@@ .* @@\s*(?:async )?(?:def |class |function )?([A-Za-z_]\w{5,})\s*\(',l)
            if m: ch.add(m[1])
        ad,_=added(sha)
        for ff,ls in ad.items():
            for l in ls:
                if l.lstrip().startswith(('#','//','*')): continue
                tx|=set(re.findall(r'\b([A-Za-z_]\w{5,})\s*\(',l))|set(re.findall(r'\b([a-z]\w*_\w+)\b',l))
        real[u]=fs;chg[u]=ch;txt[u]=tx
    H=lambda a,c:a in U[c]['cf'] or c in U[a]['cf'] or any(ov(p,q) for p in w[a] for q in w[c])
    M={}
    def hold(a,c):
        k=(a,c) if a<c else (c,a)
        if k not in M: M[k]=H(a,c)
        return M[k]
    common=collections.Counter(x for u in L for x in chg[u])
    for k in (2,3):
        q=sorted(L,key=pos.get);t=0;srv=0;R=[];pairs=[]
        while q or R:
            go=True
            while go and len(R)<k:
                go=False
                for i,u in enumerate(q):
                    if any(hold(u,v) for _,v in R) or any(hold(u,v) for v in q[:i]): continue
                    s=max(t,srv);srv=s+MAIN[b]+P[u]['disp']*.1
                    pairs+=[tuple(sorted((u,v),key=pos.get)) for _,v in R]
                    heapq.heappush(R,(srv+P[u]['build']+P[u]['spec']+P[u]['legs'],u));q.pop(i);go=True;break
            t,u=heapq.heappop(R)
        pairs=list(dict.fromkeys(pairs))
        coll=[(x,y,sorted(real[x]&real[y])) for x,y in pairs if real[x]&real[y]]
        beh=[(x,y,sorted((chg[x]&txt[y])|(chg[y]&txt[x]))) for x,y in pairs if (chg[x]&txt[y])|(chg[y]&txt[x])]
        nm=[(x,y) for x,y in pairs if U[y]['needs'].get(x)]
        print(b,k,'lanes pairs run together',len(pairs),'| new-name dependency',len(nm),'| both commits touched one undeclared file',len(coll),'| one calls a function the other changed (upper bound)',len(beh),'| any',len({p[:2] for p in coll}|{p[:2] for p in beh}|set(nm)))
        if k==2:
            print('  files',collections.Counter(f for *_,fs in coll for f in fs).most_common(16))
            for x,y,f in beh[:14]: print('  behaviour',x.split('-')[-1],y.split('-')[-1],f[:6])
u=D['W']['TOOL-dWellOiledMachine-85']; print('85 needs',u['needs'].keys(), u['needs'].get('TOOL-dWellOiledMachine-992'))
pc=passc('dWellOiledMachine')
for x in ('85','992'):
    for t,sha,f,s in pc['TOOL-dWellOiledMachine-'+x]: print(x,int(t),sha[:9],s[:110])
````

### `t4/sim5.py`

````python
# today's rule as the code has it: a unit waits only for an earlier order step not yet DISPATCHED, never for one that is running
import json,heapq
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
D=json.load(open(T+'deps.json')); PER=json.load(open('C:/Temp/claude/s/090782440212/scratchpad/work/parallel/per.json'))
MAIN={'W':91.1*60/171,'L':54.7*60/84}
gen=('memory/map/','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/builds/','memory/guides/SESSION-KICKOFF.md','.lexicon.conf')
ov=lambda a,b:a==b or a.startswith(b.rstrip('/')+'/') or b.startswith(a.rstrip('/')+'/')
def num(x):
    try: return int(x)
    except (TypeError,ValueError): return None
for b in 'WL':
    U=D[b]; P=PER[b]; L=sorted([u for u in U if u in P],key=lambda u:U[u]['t'])
    w={u:[p for p in U[u]['first'] if not p.startswith(gen)] for u in L}
    H={(a,c) for i,a in enumerate(L) for c in L[i+1:] if a in U[c]['cf'] or c in U[a]['cf'] or any(ov(p,q) for p in w[a] for q in w[c])}
    hold=lambda a,c:(a,c) in H or (c,a) in H
    o={u:num(U[u]['order']) for u in L}
    def run(k,gate):
        q=L[:];t=0;srv=0;R=[];wrong=set();ovl=0;forced=0
        while q or R:
            go=True
            while go and len(R)<k and q:
                go=False
                # a unit that history dispatched past an undispatched lower step was let past it (deferred, or its order changed later)
                late=lambda i,u:o[u] is not None and any(o[v] is not None and o[v]<o[u] for v in q[:i])
                free=[(i,u) for i,u in enumerate(q) if not any(hold(u,v) for _,v in R) and not any(hold(u,v) for v in q[:i])]
                ok=[x for x in free if not gate or not late(*x)]
                if not ok and not R: ok=free; forced+=1
                if not ok: break
                i,u=ok[0]; s=max(t,srv); srv=s+MAIN[b]+P[u]['disp']*.1
                for _,v in R:
                    ovl+=1; x,y=sorted((u,v),key=L.index)
                    if U[y]['needs'].get(x): wrong.add((x,y))
                for v in q[:i]:
                    if U[u]['needs'].get(v): wrong.add((v,u))
                heapq.heappush(R,(srv+P[u]['build']+P[u]['spec']+P[u]['legs'],u)); q.pop(i); go=True
            t,u=heapq.heappop(R)
        return t/60,ovl,len(wrong),forced
    base=run(1,False)[0]
    for n,g in (("today's rule",True),('without the order gate',False)):
        print(b,'%-24s'%n,' | '.join('%d lanes %.2fx %.0f h, pairs together %d, wrong %d, forced %d'%((k,base/r[0])+r) for k in (2,3) for r in [run(k,g)]))
````

### `t4/merge.py`

````python
# would two independent units, each built in its own copy, merge back? cherry-pick the later onto the earlier's parent, then merge the two
import json,sys,subprocess,collections
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4'); sys.argv=['x']
from replay import passc,builds
R='C:/Temp/claude/s/090782440212/scratchpad/ct/disp'
D=json.load(open('C:/Temp/claude/s/090782440212/scratchpad/ct/t4/deps.json'))
gen=('memory/map/','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/builds/','memory/guides/SESSION-KICKOFF.md','.lexicon.conf')
ov=lambda a,b:a==b or a.startswith(b.rstrip('/')+'/') or b.startswith(a.rstrip('/')+'/')
def mt(base,a,b):
    p=subprocess.run(['git','-C',R,'merge-tree','--write-tree','--name-only','--no-messages','--merge-base='+base,a,b],capture_output=True,text=True,encoding='utf8')
    l=p.stdout.split('\n'); return l[0],[x for x in l[1:] if x],p.returncode
def commit(tree,parent):
    return subprocess.run(['git','-C',R,'-c','user.name=t','-c','user.email=t@t','commit-tree',tree,'-p',parent,'-m','x'],capture_output=True,text=True).stdout.strip()
for b,slug in builds.items():
    U=D[b];pc=passc(slug);L=sorted((u for u in U if u in pc),key=lambda u:U[u]['t'])
    w={u:[p for p in U[u]['first'] if not p.startswith(gen)] for u in L}
    H=lambda a,c:a in U[c]['cf'] or c in U[a]['cf'] or any(ov(p,q) for p in w[a] for q in w[c])
    P=[(a,c) for i,a in enumerate(L) for c in L[i+1:i+4] if not H(a,c)]
    n=collections.Counter();files=collections.Counter()
    GEN=('memory/map/generated','memory/LIVE.md','memory/backlog/','memory/ledger','memory/views','memory/guides/SESSION-KICKOFF.md')
    for a,c in P:
        x,y=pc[a][0][1],pc[c][0][1]
        # a file conflicts here when the later unit's change overlaps something committed since the earlier unit's parent
        t,cf,rc=mt(y+'^',x+'^',y); t2,cf2,_=mt(x+'^',x,commit(t,x+'^'))
        touched=set(subprocess.run(['git','-C',R,'show','--format=','--name-only',x],capture_output=True,text=True).stdout.split())
        bad={f for f in set(cf)|set(cf2) if f in touched}   # both units changed it, and the changes overlap
        run={f for f in bad if f.startswith(GEN)}; hand=bad-run
        n['pairs']+=1; n['clean' if not bad else 'only files a command renders again' if not hand else 'a file somebody must merge']+=1
        files.update(hand)
    print(b,dict(n)); print('  ',files.most_common(12))
````

### `t4/readme.py`

````python
# is a unit's change to its build README inside the generated regions alone?
import re,sys,subprocess
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4'); sys.argv=['x']
from replay import passc,builds
R='C:/Temp/claude/s/090782440212/scratchpad/ct/disp'
show=lambda r:subprocess.run(['git','-C',R,'show',r],capture_output=True,text=True,encoding='utf8').stdout
strip=lambda s:re.sub(r'<!-- (gen|roster):([\w-]+) -->.*?<!-- /\1:\2 -->','',s,flags=re.S)
for b,slug in builds.items():
    f='memory/builds/%s/README.md'%slug; g=h=0; ex=[]
    for u,cs in passc(slug).items():
        x=cs[0][1]; a,c=show(x+'^:'+f),show(x+':'+f)
        if a==c: continue
        if strip(a)==strip(c): g+=1
        else: h+=1; ex.append(u)
    print(b,'generated regions alone',g,'hand-written part too',h,ex[:6])
````

## Test 4, missing files

### `t4/miss.py`

````python
import json,re,subprocess,collections,sys
R='C:/Temp/claude/s/090782440212/scratchpad/ct/disp'
SC='C:/Temp/claude/s/090782440212/scratchpad/work/scope/'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True,encoding='utf8',errors='replace').stdout
builds={'W':'dWellOiledMachine','L':'dLinkedLibrary'}
WS=r'files.touched|write set|write-set|outside (?:the|its) (?:set|declared)|undeclared|declared set|missing path|does not declare|not declare|did not declare'
cov=lambda q,p: q.rstrip('/')==p or p.startswith(q.rstrip('/')+'/')
def committed(slug):
    """unit -> list of (iso, sha, [paths]) for commits attributed to the unit (Pass trailer, else subject token)"""
    out=git('log','--no-merges','--name-only','--format=%x01%H%x02%aI%x02%s%x02%(trailers:key=Pass,valueonly,separator=%x20)%x03','--grep',slug)
    d=collections.defaultdict(list)
    for rec in out.split('\x01')[1:]:
        h,_,f=rec.partition('\x03'); sha,iso,subj,tr=h.split('\x02')
        ids=re.findall(r'[A-Za-z0-9-]+',tr) if tr.strip() else re.findall(r'[A-Za-z0-9-]+',subj)
        if 'none' in ids: continue
        fs=[x for x in f.split('\n') if x.strip()]
        for i in set(ids):
            if i.startswith('TOOL-'+slug): d[i].append((iso,sha,fs))
    return d
def rows(slug):
    t=git('log','-1','--format=%H','--','memory/builds/%s/RUN.md'%slug).strip()
    txt=git('show',t+':memory/builds/%s/RUN.md'%slug)+git('show',t+':memory/builds/%s/'%slug)
    for f in git('ls-tree','--name-only',t,'memory/builds/%s/'%slug).split():
        if 'RUN.LANDED' in f: txt+=git('show',t+':'+f)
    return re.findall(r'^(\S+Z) dispatch · item (\S+) (\S+) · reason (.*)$',txt,re.M)
if __name__=='__main__':
    cases=[]
    for B,slug in builds.items():
        com=committed(slug); rw=rows(slug); print(B,'units with commits',len(com),'dispatch rows',len(rw),file=sys.stderr)
        for t,u,m,k,x in json.load(open(SC+f'builders_{B}.json',encoding='utf8')):
            if k[1]!='false': continue
            w=re.search(r'"why": "(.*)',x); w=(w[1] if w else x)
            if not re.search(WS,w[:4000],re.I): continue
            unit=f'TOOL-{slug}-{u}'
            decl=set()
            import datetime as D
            end=(D.datetime.fromisoformat(t)+D.timedelta(minutes=m)).isoformat()
            for ts,a,un,ps in rw:
                if un==unit and ts[:16]<=end[:16]: decl|=set(ps.split())
            later=[c for c in com.get(unit,[])]
            touched=set()
            for iso,sha,fs in later: touched|=set(fs)
            miss=sorted(p for p in touched if not any(cov(q,p) for q in decl))
            cases.append(dict(B=B,t=t,u=unit,mins=m,why=w,decl=sorted(decl),ncommits=len(later),shas=[c[1][:10] for c in later],touched=sorted(touched),miss=miss))
    json.dump(cases,open('C:/Temp/claude/s/090782440212/scratchpad/ct/t4/cases.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    c=collections.Counter()
    for x in cases:
        print(x['B'],x['t'],x['u'].split('-')[-1],round(x['mins']),'decl',len(x['decl']),'commits',x['ncommits'],'miss',len(x['miss']),x['miss'][:9])
        c.update(x['miss'])
    print(c.most_common(50))
````

### `t4/miss2.py`

````python
import json,re,sys,collections,datetime as D
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4')
from miss import *
norm=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
res=[];allu=[]
for B,slug in builds.items():
    com=committed(slug); rw=rows(slug)
    by=collections.defaultdict(list)
    for ts,a,un,ps in rw: by[un].append((norm(ts),a,ps.split()))
    for un,rs in by.items():
        rs.sort(); first=set(rs[0][2]); final=set(p for r in rs for p in r[2])
        t0=rs[0][0]
        touched=set(p for iso,sha,fs in com.get(un,[]) if norm(iso)>=t0-60 for p in fs)
        need=sorted(p for p in final-first if any(cov(p,q) for q in touched) and not any(cov(q,p) for q in first))
        waste=sorted(p for p in final-first if not any(cov(p,q) for q in touched))
        allu.append((B,un,len(rs),len(first),need,waste))
    for t,u,m,k,x in json.load(open(SC+f'builders_{B}.json',encoding='utf8')):
        if k[1]!='false' or m<8: continue
        w=re.search(r'"why": "(.*)',x); w=(w[1] if w else x)
        if not re.search(WS,w[:4000],re.I): continue
        unit=f'TOOL-{slug}-{u}'; end=norm(t+'Z')+m*60+60
        before=set(p for r in by[unit] if r[0]<=end for p in r[2]); after=set(p for r in by[unit] for p in r[2])
        touched=set(p for iso,sha,fs in com.get(unit,[]) if norm(iso)>=norm(t+'Z') for p in fs)
        added=sorted(p for p in after-before if not any(cov(q,p) for q in before))
        used=[p for p in added if any(cov(p,q) for q in touched)]
        named=sorted(set(p for p in re.findall(r'[\w.\-]+(?:/[\w.\-]+)+|AGENTS\.md|\b[\w\-]+\.template\.md',w) if p in touched and not any(cov(q,p) for q in before)))
        res.append(dict(B=B,t=t,u=unit,m=m,before=sorted(before),added=added,used=used,named=named,touched=sorted(touched),why=w))
json.dump(res,open(sys.path[0]+'/handbacks.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump(allu,open(sys.path[0]+'/units.json','w',encoding='utf8'),indent=1)
print(len(res))
for r in res: print(r['B'],r['t'],r['u'].split('-')[-1],round(r['m']),'added',len(r['added']),'used',r['used'],'| named',[p for p in r['named'] if p not in r['used']])
c=collections.Counter(p for r in res for p in set(r['used'])|set(r['named'])); print(c.most_common(40))
print('units redispatched',sum(1 for a in allu if a[2]>1),'of',len(allu),'needed',sum(1 for a in allu if a[4]))
c=collections.Counter(p for a in allu for p in a[4]); print(sum(c.values()),c.most_common(60))
````

### `t4/replay.py`

````python
import json,re,sys,collections,datetime as D
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4')
from miss import git,builds,rows,cov
norm=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
def passc(slug):
    out=git('log','--no-merges','--name-only','--format=%x01%H%x02%aI%x02%s%x02%(trailers:key=Pass,valueonly,separator=%x20)%x03','--grep','^Pass:.*'+slug)
    d=collections.defaultdict(list)
    for rec in out.split('\x01')[1:]:
        h,_,f=rec.partition('\x03'); sha,iso,subj,tr=h.split('\x02')
        for i in set(re.findall(r'[A-Za-z0-9-]+',tr)):
            if i.startswith('TOOL-'+slug): d[i].append((norm(iso),sha,[x for x in f.split('\n') if x.strip()],subj))
    for v in d.values(): v.sort()
    return d
EX=['.claude/agents','.claude/roles.json','.claude/settings.json','.governance/policy.json','memory/LIVE.md','memory/backlog','memory/gotchas/INDEX.md','memory/ledger','memory/map/generated','memory/project/code-purpose-pending.txt','memory/views','tools/gate-legs.json']
watch=None
k=git('show','HEAD:memory/guides/SESSION-KICKOFF.md'); m=re.search(r'^\s*watch:\s*(.*)$',k,re.M); watch=re.findall(r'[\w./\-]+',m[1]) if m else []
print('watch',len(watch),watch[:40])
MAN='memory/guides/SESSION-KICKOFF.md'
def derive(F):
    a=set(EX)
    hit=lambda ps:any(cov(q,p) or cov(p,q) for q in F for p in ps)
    if hit(watch) or any(q.endswith('/kit.toml') for q in F): a.add(MAN)
    if hit(['coding-governance-agents.template.md','AGENTS.md']) or any(q.endswith('instructions.toml') for q in F): a|={'AGENTS.md','.governance/instructions.lock'}
    if hit(['tools/memory-tree/HYGIENE.template.md','tools/memory-tree/record-kinds.toml','tools/loop/loop.toml']): a|={'memory/HYGIENE.md','tools/memory-tree/HYGIENE.template.md'}
    return a
if __name__=='__main__':
    tot=collections.Counter(); left=collections.Counter(); needless=collections.Counter(); out={}
    for B,slug in builds.items():
        pc=passc(slug); by=collections.defaultdict(list)
        for ts,a,un,ps in rows(slug): by[un].append((norm(ts),a,ps.split()))
        print(B,'units dispatched',len(by),'with a Pass commit',sum(1 for u in by if u in pc))
        for un,rs in by.items():
            if un not in pc: continue
            rs.sort(); 
            # the first key's window: rows under the first anchor, first pass commit after it
            t0,a0,F=rs[0]; c=[x for x in pc[un] if x[0]>=t0-60]
            if not c: continue
            t1,sha,fs,subj=c[0]
            rec=f'memory/builds/{slug}/'
            miss=[p for p in fs if not any(cov(q,p) for q in F) and p!=rec+'RUN.md' and not re.search(re.escape(un)+r'-deviation-\d+\.md$',p)]
            gen=[p for p in miss if any(cov(q,p) for q in EX)]
            m2=[p for p in miss if p not in gen]
            A=derive(F); m3=[p for p in m2 if not any(cov(q,p) for q in A)]
            tot['units']+=1; tot['short']+=bool(miss); tot['short after exempt generated']+=bool(m2); tot['short after A']+=bool(m3)
            nd=[q for q in A-set(EX) if not any(cov(q,p) for p in fs)]; needless.update(nd)
            left.update(m3); out[un]=dict(B=B,sha=sha,first=F,rows=len(rs),miss=miss,gen=gen,m2=m2,m3=m3,needless=nd,t0=t0,t1=t1,files=fs)
    print(dict(tot)); print('left after A',left.most_common(45)); print('needless',needless)
    print('m2',collections.Counter(p for v in out.values() for p in v['m2']).most_common(30))
    json.dump(out,open(sys.path[0]+'/replay.json','w'),indent=1)
````

### `t4/replay2.py`

````python
import json,re,sys,collections
sys.path.insert(0,'C:/Temp/claude/s/090782440212/scratchpad/ct/t4')
from replay import *
o=json.load(open(sys.path[0]+'/replay.json'))
def body(sha,p): return git('show','--format=','-U0',sha,'--',p)
def stamp_only(sha,p):
    L=[l for l in body(sha,p).split('\n') if l and l[0] in '+-' and not l.startswith(('+++','---'))]
    return bool(L) and all(re.match(r'^[+-]\s*(last-audit|audit)\s*:',l) for l in L)
def genregion(sha,p):
    def strip(t):
        out=[];g=0
        for l in t.split('\n'):
            if re.match(r'^<!-- gen:[^ ]+ -->$',l): g+=1; continue
            if re.match(r'^<!-- /gen:[^ ]+ -->$',l): g=max(0,g-1); continue
            if not g: out.append(l)
        return out
    a,b=git('show',sha+'^:'+p),git('show',sha+':'+p)
    return bool(a) and strip(a)==strip(b)
RENDER={'AGENTS.md','.governance/instructions.lock','memory/HYGIENE.md','help/tags.md','tools/gate-legs.json','CLAUDE.md','.claude/hook-packs.json'}
S=collections.Counter(); kinds=collections.Counter(); auth=collections.Counter(); hb=json.load(open(sys.path[0]+'/handbacks.json',encoding='utf8'))
hbu={x['u'] for x in hb}
# open siblings: another unit dispatched before this unit's commit whose own first commit is later than this unit's dispatch
def sib(un,v):
    r=[]
    for u2,w in o.items():
        if u2!=un and w['B']==v['B'] and w['t0']<v['t1'] and w['t1']>v['t0']: r.append(u2)
    return r
rows_={}
for un,v in o.items():
    if '/builds/dClosedLoop/build/2026-10-19' : m=[p for p in v['m2'] if 'dClosedLoop-1-as-built' not in p]
    real=[];
    for p in m:
        if genregion(v['sha'],p): kinds['gen region only (already forgiven)']+=1; continue
        if p==MAN and stamp_only(v['sha'],p): k='stamp line only'
        elif p in RENDER: k='whole render of a declared source'
        elif re.search(r'template\.md$',p): k='template'
        else: k='authored'; auth[p]+=1
        kinds[k]+=1; real.append((p,k))
    if not real: S['units whose first set sufficed']+=1; continue
    S['units short']+=1
    A=derive(v['first'])
    la=[p for p,k in real if not any(cov(q,p) for q in A)]
    lb=[p for p,k in real if k not in('stamp line only','whole render of a declared source')]
    sb=sib(un,v); col=[(p,u2) for p,_ in real for u2 in sb if any(cov(q,p) for q in o[u2]['first'])]
    colb=[(p,u2) for p in lb for u2 in sb if any(cov(q,p) for q in o[u2]['first'])]
    S['A fixes']+=not la; S['B (by content) fixes']+=not lb; S['open sibling']+=bool(sb); S['C fixes, any sibling state, no path held']+=not col; S['C fixes, only when no sibling open']+=not sb; S['B then C, held path refused']+=not colb
    if colb: print('held',un,colb)
    rows_[un]=dict(real=real,la=la,lb=lb,sib=sb)
    if un in hbu: S['handed back']+=1; S['handed back: A fixes']+=not la; S['handed back: B fixes']+=not lb; S['handed back: C fixes']+=not col
print(json.dumps(S,indent=1)); print(kinds); print(auth.most_common(40))
# cost of A: reservations that collide between units open together
def pairs(f):
    n=0;t=0
    L=list(o.items())
    for i,(a,v) in enumerate(L):
        for b,w in L[i+1:]:
            if v['B']!=w['B']: continue
            t+=1
            n+=any(cov(p,q) or cov(q,p) for p in f(v) for q in f(w))
    return n,t
gx=lambda F:{p for p in F if not any(cov(q,p) for q in EX) and not p.startswith('memory/builds/')}
print('colliding pairs, declared as is',pairs(lambda v:gx(v['first'])))
print('colliding pairs, with A',pairs(lambda v:gx(set(v['first'])|(derive(v['first'])-set(EX)))))
print('colliding pairs, with A plus dossier/lexicon standing files',pairs(lambda v:gx(set(v['first'])|(derive(v['first'])-set(EX))|({'.lexicon.conf','memory/map/features/runtime.md'} if any(q.startswith('tools/') for q in v['first']) else set()))))
json.dump(rows_,open(sys.path[0]+'/replay2.json','w'),indent=1)
````

## Test 3 again, which paths are compared (2026-12-23)

### `t4/gi.sh`

````bash
. tools/unattended/unattended.sh
load_driver_conf >&2
printf '%s\n' $GENERATED_INDEXES
````

### `t4/sim6.py`

````python
import json,re,subprocess,collections,sys
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
src=open(T+'sim5.py').read()
gi=[l.strip().split(':')[0] for l in open(T+'gi.txt') if l.strip()]
import posixpath
gi=[posixpath.normpath(g) for g in gi]
D=json.load(open(T+'deps.json'))
allp=sorted({p for b in 'WL' for u in D[b] for p in D[b][u]['first']})
out=subprocess.run(['git','check-attr','--stdin','merge'],input='\n'.join(allp),capture_output=True,text=True).stdout
rows={l.rsplit(': merge: ',1)[0] for l in out.splitlines() if l.endswith(': rows')}
cov=lambda p,s:any(p==g or p.startswith(g.rstrip('/')+'/') for g in s)
kick='memory/guides/SESSION-KICKOFF.md'
variants={
 'A replay as reported':None,
 'B spec 39 as written':lambda p:cov(p,gi),
 'C B + row-merged files':lambda p:cov(p,gi) or p in rows,
 'D C + kickoff stamp':lambda p:cov(p,gi) or p in rows or p==kick,
 'E D + .lexicon.conf':lambda p:cov(p,gi) or p in rows or p in(kick,'.lexicon.conf'),
 'F E + build folder':lambda p:cov(p,gi) or p in rows or p in(kick,'.lexicon.conf') or p.startswith('memory/builds/'),
}
for n,f in variants.items():
    print('##',n)
    s=src if f is None else src.replace("if not p.startswith(gen)]","if not EX(p)]")
    exec(s,{'EX':f,'__name__':'x'})
for b in 'WL':
    c=collections.Counter(p for u in D[b] for p in set(D[b][u]['first']) if not cov(p,gi))
    print(b,len(D[b]),c.most_common(25))
````

### `t4/share.py`

````python
# neighbours sharing a written file: how many share only bookkeeping (row-merged registers, the kickoff stamp)?
import json,subprocess,collections,posixpath
T='C:/Temp/claude/s/090782440212/scratchpad/ct/t4/'
gi=[posixpath.normpath(l.strip().split(':')[0]) for l in open(T+'gi.txt') if l.strip()]
D=json.load(open(T+'deps.json')); R=json.load(open(T+'replay.json'))
W={u:subprocess.run(['git','diff-tree','--no-commit-id','--name-only','-r',r['sha']],capture_output=True,text=True).stdout.split() for u,r in R.items()}
allp=sorted({p for v in W.values() for p in v})
out=subprocess.run(['git','check-attr','--stdin','merge'],input='\n'.join(allp),capture_output=True,text=True).stdout
rows={l.rsplit(': merge: ',1)[0] for l in out.splitlines() if l.endswith(': rows')}
cov=lambda p:p.startswith('memory/builds/') or any(p==g or p.startswith(g.rstrip('/')+'/') for g in gi)
kick='memory/guides/SESSION-KICKOFF.md'
for b in 'WL':
    L=[u for u in sorted(D[b],key=lambda u:D[b][u]['t']) if u in W];n=o=r=k=0;c=collections.Counter()
    for a,x in zip(L,L[1:]):
        n+=1; s={p for p in set(W[a])&set(W[x]) if not cov(p)}
        if not s: continue
        o+=1; h=s-rows
        if not h: r+=1
        if not h-{kick}: k+=1; c.update(s)
    print(b,'neighbours',n,'| share a written file',o,'| only row-merged',r,'| only row-merged or the kickoff stamp',k,c.most_common(6), '| units writing shell-role',sum('memory/project/shell-role.txt' in W[u] for u in L),'kickoff',sum(kick in W[u] for u in L))
````
