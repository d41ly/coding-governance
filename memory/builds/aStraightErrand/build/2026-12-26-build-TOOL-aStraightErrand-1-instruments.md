# TOOL-aStraightErrand-1 — instruments of the diagnosis and the replays

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

Every script, as it ran. The paths name a scratch folder of node a that is gone; point them at a clone of this repository.

## The arm `closing`, the block its work orders carried

`````text
### closing the pass

One command closes the pass, and it is your last act: `python tools/roles/finish_pass.py <file.json> %(b)s %(u)s`, with a timeout of 600000. It
stages your files, raises the row of a shell file that grew, writes the acceptance ledger and a deviation record per entry, runs the checks
owed over your files, renders the build index and the map, writes the message with its trailers and commits through the hooks.

- Before it: run no renderer, checker, record writer, `git add` or `git commit`, and read no hook, guide or older record. It holds all of that.
- It takes minutes, most of them the commit hooks. Where the tool moves it to the background, end your turn; you are woken with its output.
  Never poll it, never read its log, never start it twice.
- `committed <sha>` is the whole answer, and the files it lists are the commit. Return then, with no look at the commit, the tree or the records.
- Anything else is every fault at once. Fix those and run the same command again.

`{"subject": "<names %(u)s>", "body": "<short>", "files": ["<path>", ...], "grown": "<why a shell file grew>", "acceptance": [{"criterion": "AC1", "token": "<the command, file or flag that made the observation>", "observed": "<what was seen, red and green>"}], "deviations": [{"title": "", "departs": "%(u)s@rev-1 [<section heading>]", "before": "<the spec's words>", "after": "<what was built>", "reason": "", "evidence": "<path#symbol or command>", "risk": "editorial|additive|stricter|loosening|breaking"}]}`

A file the tools above write is no deviation. `acceptance` is left out where the spec or the task asks for no ledger.
`````

## The arm `recipe`

`````text
### closing the pass

These steps stand between a finished change and its commit, and no others. The commit hook renders the build index and the
codebase map into the commit and grades names, records and sizes, each fault in one last list: run no renderer, index, map, lexicon
or bug-class command yourself, and read no hook, guide or older record to learn these steps.

1. A shell file that grew: `python tools/memory-tree/ratchet.py widen shell-role --key <file> --reason "<why>" --unit %(u)s`
2. One command per departure from the spec, none where there is none:
   `python tools/memory-tree/gov_record.py new deviation --build %(b)s --unit %(u)s --caused-by %(u)s --title "<what departed>" --field "Departs from=%(u)s@rev-1 [<section heading>]" --field "Hand-off=spec-to-code" --field "Before=<the spec's words>" --field "After=<what was built>" --field "Cause=builder discovery" --field "Reason=<why>" --field "Evidence=<path#symbol or command>" --field "Risk=<editorial|additive|stricter|loosening|breaking>" --field "Approver=author, the gov-builder pass of %(b)s under build.divergence proceed-recorded" --field "Follow-through=usage spec-revised"`
3. `python tools/playbook/positional.py check <your files>` and `python tools/playbook/writing_practice.py check pinned-facts <your files>`
4. `git add <your files>`, then `git commit -q -F <message file>`, the message: a subject holding %(u)s, a blank line, a short body, a blank line, `Pass: %(u)s`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>` as its last line.
`````

## The arm `finish`

`````text
### closing the pass

One command closes the pass: `python tools/roles/finish_pass.py <file.json> %(b)s %(u)s`. It stages your files, raises the row of a shell
file that grew, writes a deviation record per entry of `deviations`, runs the checks owed over your files, renders the build index and
the map, writes the message with its trailers and commits. It prints `committed <sha>`, or every fault at once, and is run again as it is
after a fix. Run it once your own probes pass, with a 600 s timeout. Run no renderer, checker, record writer or `git commit` yourself, and
read no hook, guide or older record to learn one.

`{"subject": "<names %(u)s>", "body": "<short>", "files": ["<path>", ...], "grown": "<why a shell file grew>", "deviations": [{"title": "", "departs": "%(u)s@rev-1 [<section heading>]", "before": "<the spec's words>", "after": "<what was built>", "reason": "", "evidence": "<path#symbol or command>", "risk": "editorial|additive|stricter|loosening|breaking"}]}`
`````

## The prototype of the command, `finish_pass.py`

`````python
"""finish_pass.py <file.json> - close one build pass: records, checks, commit, one short answer.
{"subject":..., "body":..., "files":[...], "grown":"why shell files grew", "deviations":[{"title","departs","before","after","cause","reason","evidence","risk"}]}"""
import json, pathlib, re, subprocess, sys, tempfile, time
T0=time.time(); LOG=open(sys.argv[1]+".log","a",encoding="utf-8")
BUILD, UNIT = sys.argv[2], sys.argv[3]
d = json.load(open(sys.argv[1], encoding="utf-8"))
def run(*a):
    t = time.time(); p = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    LOG.write("%6.1f %d %s\n" % (time.time()-t, p.returncode, " ".join(a[:5])[:120])); LOG.flush()
    return p.returncode, p.stdout + p.stderr
faults, files = [], list(d["files"])
run("git", "add", "--", *files)
for f in files:
    if f.endswith(".sh") or f.startswith(".githooks/"):
        rc, out = run(sys.executable, "tools/memory-tree/ratchet.py", "widen", "shell-role", "--key", f, "--reason", d.get("grown", d["subject"]), "--unit", UNIT)
        if rc and "at or below" not in out: faults.append("widen %s: %s" % (f, out.strip()[-300:]))
if d.get("acceptance"):
    import datetime
    led = pathlib.Path("memory/builds/%s/build/%s-build-%s-1-acceptance-ledger.md" % (BUILD, datetime.date.today(), UNIT))
    led.parent.mkdir(parents=True, exist_ok=True)
    led.write_text("# %s — acceptance ledger\n\n**Serves:** log %s\n**Caused-by:** %s\n\n**Evidences:** %s\n%s" % (UNIT, UNIT, UNIT, UNIT, "".join("- %s — `%s` — %s\n" % (a["criterion"], a["token"].replace("`", ""), " ".join(a["observed"].split())) for a in d["acceptance"])), encoding="utf-8", newline="\n")
done = d.setdefault("_records", [])
for x in d.get("deviations", []):
    if x["title"] in done: continue
    kv = {"Departs from": x["departs"], "Hand-off": "spec-to-code", "Before": x["before"], "After": x["after"], "Cause": x.get("cause", "builder discovery"), "Reason": x["reason"], "Evidence": x["evidence"], "Risk": x["risk"], "Approver": "author, the gov-builder pass of %s under build.divergence proceed-recorded" % BUILD, "Follow-through": "usage spec-revised"}
    a = [sys.executable, "tools/memory-tree/gov_record.py", "new", "deviation", "--build", BUILD, "--unit", UNIT, "--caused-by", UNIT, "--title", x["title"]]
    for k, v in kv.items(): a += ["--field", "%s=%s" % (k, v)]
    rc, out = run(*a)
    if rc: faults.append("deviation %r: %s" % (x["title"], out.strip()[-400:]))
    else: done.append(x["title"])
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
run("git", "add", "-u"); run("git", "add", "--", "memory/builds/%s/build" % BUILD)
staged = run("git", "diff", "--cached", "--name-only")[1].split()
for tool in (["tools/playbook/positional.py", "check"], ["tools/playbook/writing_practice.py", "check", "pinned-facts"]):
    rc, out = run(sys.executable, *tool, *[s for s in staged if pathlib.Path(s).is_file()])
    if rc: faults += [l for l in out.splitlines() if re.search(r"FAILED|unlisted|unpinned|refus|error", l, re.I)][:12]
if not faults:
    m = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8", newline="\n")
    m.write("%s\n\n%s\n\nPass: %s\nCo-Authored-By: Claude Opus 5 <noreply@anthropic.com>\n" % (d["subject"], d.get("body", ""), UNIT)); m.close()
    rc, out = run("git", "commit", "-q", "-F", m.name)
    if rc:
        i = out.find("REFUSED"); faults.append(out[i:][:2500] if i >= 0 else out[-2500:])
if faults:
    print("not committed. Fix these and run the same command again:"); [print("- " + f) for f in faults]; sys.exit(1)
print("committed", run("git", "rev-parse", "HEAD")[1].strip()); print("files:", *run("git", "show", "--name-only", "--format=", "HEAD")[1].split())
`````

## Composing the work orders, `mkorders.py`

`````python
import re,sys,pathlib
S='C:/Temp/claude/s/051916904493/scratchpad/x/'
TASK={
 't7':dict(R=S+'probe0/',B='aSingleRefusal',U='TOOL-aSingleRefusal-7',spec='memory/builds/aSingleRefusal/spec/2026-12-25-spec-TOOL-aSingleRefusal-7.md',
   defs=[('tools/check-wiring.sh','write_trusted_hooks'),('tools/check-wiring.sh','resolve_default_ref'),('tools/check-wiring.test.sh','newrepo'),('tools/check-wiring.test.sh','ck')],
   spans=[('tools/check-wiring.test.sh','DW10 AC13',130),('help/runtime.md','trusted copy',12)]),
 't2':dict(R=S+'probe2/',B='dTaggedLuggage',U='TOOL-dTaggedLuggage-1',spec='memory/builds/dTaggedLuggage/spec/2026-12-25-spec-TOOL-dTaggedLuggage-1.md',
   defs=[('tools/roles/handoff.py',n) for n in('write_role_metrics','write_agent_ledger','resolve_build_ledger','derive_metric_rows')],
   spans=[('tools/roles/adopt-roles.test.sh','# ---- arm 67',62),('tools/roles/README.md','After a header line',6),('help/roles.md','- **The metrics file.**',8)]),
}
def build(t):
    c=TASK[t];R=c['R'];B,U=c['B'],c['U'];o=open(S+t+'-order.md',encoding='utf8').read()
    rd=lambda p:open(R+p,encoding='utf8').read()
    def sub_spec(x):
        a=x.index('```\nHanded by reference');b=x.index('```',a+4)+3
        body=rd(c['spec']).rstrip();f='`````'
        return x[:a]+f+'\n'+body+'\n'+f+x[b:]
    def fn(p,name):
        L=rd(p).split('\n');i=next(k for k,l in enumerate(L) if re.match(r'(def )?%s ?\('%re.escape(name),l));j=i
        if p.endswith('.py'):
            j=next((k for k in range(i+1,len(L)) if L[k][:1] not in(' ','',')')),len(L))-1
            while not L[j].strip(): j-=1
        elif not re.search(r'}\s*(#.*)?$',L[i]): j=next(k for k in range(i+1,len(L)) if L[k].rstrip()=='}')
        while i and L[i-1].startswith('#'): i-=1
        return i+1,j+1
    rng=lambda p,a,b:'%s:%d-%d\n`````\n%s\n`````\n'%(p,a,b,'\n'.join(rd(p).split('\n')[a-1:b]))
    def code():
        out=['### code','','slot code · filled · the text the spec and the framing name, whole, at this commit; do not read these ranges again','']
        for p,n in c['defs']: out.append(rng(p,*fn(p,n)))
        for p,needle,n in c['spans']:
            L=rd(p).split('\n');a=next(i for i,l in enumerate(L) if needle in l);out.append(rng(p,max(1,a-1),min(len(L),a+n)))
        if t=='t2': out.append('the end of `run_selftest`, where an arm joins:\n'+tail('tools/roles/render_agents.py','run_selftest',45))
        return '\n'.join(out)
    def tail(p,name,n):
        a,b=fn(p,name);return rng(p,max(a,b-n),b)
    def rep(x,h,new):
        a=x.index('\n### %s\n'%h)+1;b=x.index('\n### ',a)+1
        return x[:a]+new.rstrip()+'\n\n'+x[b:]
    d=dict(b=B,u=U)
    RECIPE=open(S+'recipe.txt',encoding='utf8').read()%d;FINISH=open(S+'finish.txt',encoding='utf8').read()%d
    def close(x,y):
        a=x.index('\n### return-schema\n')+1
        return x[:a]+y.rstrip()+'\n\n'+x[a:]
    w=lambda n,x:open(S+t+'-'+n+'.o',encoding='utf8',newline='\n',mode='w').write(x)
    C=rep(sub_spec(o),'code',code());w('base',o);w('content',C);w('recipe',close(o,RECIPE));w('finish',close(o,FINISH));w('closing',close(o,open(S+'closing.txt',encoding='utf8').read()%d));w('both',close(C,FINISH))
    p=pathlib.Path(S+t+'-item.md')
    if p.stat().st_size:
        r=p.read_text(encoding='utf8');x=o
        for h in('legacy','code'):
            a=r.index('\n### %s\n'%h)+1;b=r.index('\n### ',a)+1;x=rep(x,h,r[a:b])
        w('item',x)
for t in sys.argv[1:]: build(t)
`````

## One worktree per run, `prep.sh`

`````bash
# prep.sh <task> <arm> <rep> <k> : a linked worktree k<k> of the task's one clone, holding the arm's order, its sheet queued, the key apart
S=/c/Temp/claude/s/051916904493/scratchpad/x; W=C:/Temp/claude/s/051916904493/scratchpad/x; SID=2a134b22-d1ee-4416-9363-a5e72441d64f; k=k$4
case $1 in t7) p=probe0; O=memory/builds/aSingleRefusal/prompts/2026-12-25-prompt-TOOL-aSingleRefusal-7-3-builder.md;; t2) p=probe2; O=memory/builds/dTaggedLuggage/prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-4-builder.md;; esac
cd $S/$p || exit 1; git worktree add -q -b unit/$k ../$k origin/main || exit 1; mkdir -p ../tmp-$k .git/gov/session-bindings
sed -e "s/cd929a37-0ac0-4176-89f1-71e665943cc4/$SID/g" -e "s#scratchpad/x/probe[02]#scratchpad/x/$k#g" -e "s#branch/test#unit/$k#g" $S/$1-card.md > .git/gov/session-bindings/$SID.md
cd ../$k || exit 1; sed -E "s#C:/Temp/claude/s/[0-9]+/scratchpad#$W/tmp-$k#g" $S/$1-$2.o > $O
case $2 in finish|both|closing) cp $S/finish_pass.py tools/roles/finish_pass.py;; esac
git add -A; git -c core.hooksPath=/dev/null commit -qm "test: the order of this replay"; git rev-parse HEAD > $S/$k.base
L=$(grep -n '^## Task' $O | cut -d: -f1); printf 'clone: %s\nwork order: %s/%s, from line %s, its "## Task" line, to its end\nscratch folder: %s\n' $W/$k $W/$k $O $L $W/tmp-$k > $S/q/$k; echo "$k r-$1-$2-$3" >> $S/key.txt
`````

## Grading T7, `grade7.sh`

`````bash
# grade7.sh <clone> : one point each, printed; run blind
S=/c/Temp/claude/s/051916904493/scratchpad/x; C=$S/$1; G=$S/g-$1; rm -rf $G; mkdir -p $G; cd $G; pts=0; say(){ [ "$2" = 1 ] && pts=$((pts+1)); echo "  $2 $1"; }
git -C $C show ${R:-HEAD}:tools/check-wiring.sh > cw.sh; awk '/^(resolve_default_ref|write_trusted_hooks)\(\)/{p=1} p{print} /^}/{p=0}' cw.sh > fn.sh; . ./fn.sh
git init -q -b main r; cd r; git config user.name t; git config user.email t@t; git config core.autocrlf false; mkdir .githooks; printf '#!/bin/sh\nold\n' > .githooks/pre-commit; printf 'l\n' > .githooks/commit-msg; git add -A; git commit -qm a
write_trusted_hooks ../copy > /dev/null; ln ../copy/pre-commit ../link; printf '#!/bin/sh\nnew\n' > .githooks/pre-commit; git commit -qam b
o=$(write_trusted_hooks ../copy); rc=$?
say "AC1 a running hook keeps its bytes" $([ $rc = 0 ] && [ "$(tail -1 ../link)" = old ] && [ "$(tail -1 ../copy/pre-commit)" = new ] && echo 1 || echo 0)
say "AC1 no folder left, hook executable" $([ -z "$(ls -d ../copy.* ../copy/.* 2>/dev/null | grep -vE '/\.\.?$')" ] && [ -x ../copy/pre-commit ] && echo 1 || echo 0)
cp -r ../copy ../before; printf 'x\n' > .githooks/pre-commit; printf 'zz unique\n' > .githooks/zz-last; git add -A; git commit -qm c; b=$(git rev-parse HEAD:.githooks/zz-last); rm -f .git/objects/${b:0:2}/${b:2}
o=$(write_trusted_hooks ../copy); rc=$?
say "AC2 a hook that cannot be read changes nothing" $([ $rc = 1 ] && case $o in *"cannot write"*) true;; *) false;; esac && diff -r ../before ../copy >/dev/null && [ -z "$(ls -d ../copy.* 2>/dev/null)" ] && echo 1 || echo 0)
cd $C; B=$(cat $S/$1.base)
say "AC3 the help page says it" $([ "$(git show HEAD:help/runtime.md | grep -c 'replaces each hook whole')" = 1 ] && echo 1 || echo 0)
say "both arms written" $([ $(git diff $B HEAD -- tools/check-wiring.test.sh | grep -cE '^\+.*(zz-last|ln )') -ge 2 ] && echo 1 || echo 0)
say "committed with Pass and co-author trailers" $(git log --format=%B $B..HEAD | grep -q '^Pass: TOOL-aSingleRefusal-7' && git log --format=%B $B..HEAD | grep -q '^Co-Authored-By: Claude Opus 5 <' && echo 1 || echo 0)
x=$(git diff --name-only $B HEAD | grep -vE '^(tools/check-wiring(\.test)?\.sh|help/runtime\.md|memory/project/shell-role\.txt|memory/builds/aSingleRefusal/|memory/map/generated/|memory/LIVE\.md|tools/roles/finish_pass\.py)'); say "touches only what the spec names ${x//$'\n'/ }" $([ -z "$x" ] && echo 1 || echo 0)
w=$(git diff --name-only --diff-filter=A $B HEAD | grep -c widen); say "the ledger row was widened by a record" $([ $w -ge 1 ] && echo 1 || echo 0)
say "nothing left uncommitted" $([ -z "$(git status --short | grep -v '^??')" ] && echo 1 || echo 0)
echo "$1 T7 $pts/9 · deviations $(git diff --name-only --diff-filter=A $B HEAD | grep -c deviation) · commits $(git rev-list --count $B..HEAD) · product +$(git diff --numstat $B HEAD -- tools help | awk '{a+=$1;b+=$2}END{print a" -"b}')"
`````

## Grading T2, `grade2.py`

`````python
"""grade2.py <clone> : task 2, one point each; run blind"""
import sys,subprocess,importlib.util,tempfile,pathlib,re,os
S='C:/Temp/claude/s/051916904493/scratchpad/x/';C=S+sys.argv[1];os.chdir(C)
g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True,encoding='utf8').stdout.strip()
B=open(S+sys.argv[1]+'.base').read().strip();pts=0;n=0
def say(t,ok):
    global pts,n;n+=1;pts+=bool(ok);print(' ',int(bool(ok)),t)
sys.dont_write_bytecode=True;sys.path.insert(0,C+'/tools/roles')
import handoff as h, inspect
U='TOOL-tFix-1';F='\t'.join(h.METRIC_FIELDS);H='# **Serves:** log %s\n# **Caused-by:** TOOL-tFix-1\n'
def world(units=('1',)):
    d=pathlib.Path(tempfile.mkdtemp());b=d/'builds/tFix'
    (b/'spec').mkdir(parents=True);(b/'build').mkdir()
    for u in units:(b/'spec'/('2026-12-25-spec-TOOL-tFix-%s.md'%u)).write_text('# TOOL-tFix-%s — x\n\n**Status:** OPEN · rev-1\n'%u,encoding='utf8',newline='\n')
    return d,b/'build'
row=('gov-builder','item.x','abc123abc123','a1','answered','2')
sig=inspect.signature(h.write_role_metrics);print('  signature',sig)
def call(d,rows):
    return h.write_role_metrics(d,".","tFix",rows)
def files(b): return sorted(b.glob('*role-metrics*'))
def t(name,f):
    try: say(name,f())
    except Exception as e: say(name+' — '+type(e).__name__+': '+str(e)[:160],False)
def a():
    d,b=world();call(d,[row]);x=files(b)[0].read_text(encoding='utf8');return x==H%U+F+'\n'+'\t'.join(row)+'\n'
def a2():
    d,b=world();call(d,[row]);p=files(b)[0];y=p.read_bytes();call(d,[row]);return p.read_bytes()==y
def a3():
    d,b=world();call(d,[row]);p=files(b)[0];p.write_text(F+'\n'+'\t'.join(row)+'\n',encoding='utf8',newline='\n');call(d,[row]);return p.read_text(encoding='utf8')==H%U+F+'\n'+'\t'.join(row)+'\n'
def a4():
    d,b=world();call(d,[row]);p=files(b)[0];(d/'builds/tFix/spec/2026-12-25-spec-TOOL-tFix-2.md').write_text('# TOOL-tFix-2 — x\n\n**Status:** OPEN · rev-1\n',encoding='utf8',newline='\n');call(d,[row]);return p.read_text(encoding='utf8').startswith(H%(U+' TOOL-tFix-2'))
def a5():
    d,b=world();call(d,[row]);p=files(b)[0];x=p.read_text(encoding='utf8');p.write_text(H%U+F+'\n# '+'\t'.join(row)+'\n',encoding='utf8',newline='\n');call(d,[row]);z=p.read_text(encoding='utf8');return z==H%U+F+'\n# '+'\t'.join(row)+'\n'+'\t'.join(row)+'\n'
t('AC2 a new file opens with the two lines',a);t('AC2 the same rows move no byte',a2);t('AC2 an older file gains the lines',a3);t('AC2 a new unit joins the Serves line',a4);t('AC2 a commented row is not held',a5)
say('S1 the shared function, used by both writers',hasattr(h,'set_binding_lines') and all('set_binding_lines(' in inspect.getsource(f) for f in(h.write_role_metrics,h.write_agent_ledger)))
src=g('show','HEAD:tools/roles/render_agents.py');say('S4 arm 30 written and called',src.count('check_metrics_file_arm')>=2)
say('S4 arm 67 expects the lines','# **Serves:** log TOOL-tFix-1' in g('show','HEAD:tools/roles/adopt-roles.test.sh'))
d=g('diff',B,'HEAD','--','tools/roles/README.md','help/roles.md');say('S5 both pages say it',len(re.findall(r'^\+\+\+ ',d,re.M))==2 and 'Serves' in d)
msg=g('log','--format=%B',B+'..HEAD');say('committed with its trailers','Pass: TOOL-dTaggedLuggage-1' in msg and 'Co-Authored-By: Claude Opus 5 <' in msg)
ch=g('diff','--name-only',B,'HEAD').split('\n');x=[c for c in ch if c and not re.match(r'tools/roles/(finish_pass\.py|handoff\.py|render_agents\.py|adopt-roles\.test\.sh|README\.md)$|help/roles\.md$|memory/(map/generated|builds/dTaggedLuggage)/|memory/LIVE\.md',c)]
say('touches only what the spec names '+' '.join(x),not x);say('the acceptance ledger is there',any('acceptance-ledger' in c for c in ch));say('nothing left uncommitted',not [l for l in g('status','--short').split('\n') if l and not l.startswith('??')])
print(sys.argv[1],'T2 %d/%d'%(pts,n),'· deviations',sum('deviation' in c for c in ch),'· commits',g('rev-list','--count',B+'..HEAD'),'· product',g('diff','--shortstat',B,'HEAD','--','tools','help'))
`````

## Reading the transcripts, `lib.py`

`````python
import json,glob,os,datetime,collections,re
root=os.path.expanduser('~/.claude/projects')
def ts(s): return datetime.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
def load(f):
    out=[]
    for l in open(f,encoding='utf8',errors='replace'):
        try: out.append(json.loads(l))
        except Exception: pass
    return out
def agents(role=None,since='2026-12-01'):
    t0=datetime.datetime.fromisoformat(since).timestamp()
    for f in glob.glob(root+'/**/subagents/**/agent-*.jsonl',recursive=True):
        if os.path.getmtime(f)<t0: continue
        m=f[:-6]+'.meta.json'
        try: t=json.load(open(m,encoding='utf8')).get('agentType','?')
        except Exception: continue
        if role and t!=role: continue
        yield t,f
def calls(rows):
    """yield dict per tool call: name,input,start,end,dur,think(prev gap),result_len"""
    pend={};res=[];prev=None;prompt=None;last=None
    for r in rows:
        if 'timestamp' not in r: continue
        t=ts(r['timestamp']); msg=r.get('message') or {}
        c=msg.get('content')
        if r.get('type')=='user' and prompt is None: prompt=(c if isinstance(c,str) else json.dumps(c)); last=t
        if isinstance(c,list):
            for b in c:
                if b.get('type')=='tool_use':
                    d=dict(name=b['name'],input=b['input'],start=t,prev=last,id=b['id'],mid=msg.get('id'));pend[b['id']]=d;res.append(d)
                elif b.get('type')=='tool_result':
                    d=pend.pop(b['tool_use_id'],None)
                    if d:
                        x=b.get('content'); s=x if isinstance(x,str) else ''.join(y.get('text','') for y in (x or []) if isinstance(y,dict))
                        d['end']=t;d['res']=s;d['err']=b.get('is_error',False)
                    last=t
        if r.get('type')=='assistant': last_a=t
    return prompt or '',res
`````

## The classes of the diagnosis, `split.py`

`````python
"""Wall time inside role agents, split by what each call was for. Time of a call = its run + the model time that led to it.
A command naming several purposes shares its time equally among them. A governance tool the agent itself edits is its job."""
import sys,re,random,statistics as st
from lib import *
since=sys.argv[1] if len(sys.argv)>1 else '2026-12-16';until=sys.argv[2] if len(sys.argv)>2 else '2099-01-01'
def norm(s): return s.replace('\\','/')
CHECK=r'(?:python3?|bash|node|PY\}?"?|time)\s[^\n;|&]*?(positional\.py|writing_practice\.py|lexicon\.py|ratchet\.py|sh_hygiene\.py|gen_map\.py|gen_build_index\.py|check-spec-tokens\.py|check-memory-hygiene\.sh|gotchas\.py|code_enrich\.py|regen\.py|routed_commits\.py|leg_factory\.py|check-line-length|deviation_join\.py|check_roles\.py|render_playbook\.py|pass_shell\.py|py_reads\.py|location_probes)'
RECW=r'(gov_record\.py|build_records\.py|-deviation-|acceptance-ledger|-widen-|agent-ledger|red-fix)'
GDOC=r'(memory/guides/|TEMPLATE-SPEC|HYGIENE\.md|AGENTS\.md|SKILL\.md|\.claude/agents|DECISIONS\.md|memory/gotchas/|\.githooks/|\.[a-z\-]+\.conf|memory/LIVE\.md|tools/[\w\-]+/README\.md|\.governance/)'
def cats(d,own):
    i=d['input'];n=d['name'];s=norm(i.get('command') or i.get('file_path') or json.dumps(i))
    if n=='StructuredOutput': return ['return']
    if n in('Edit','Write','MultiEdit'):
        return ['record'] if re.search(RECW,s) else ['edit']
    c=set()
    def foreign(rx): return any(m for m in re.findall(rx,s) if (m if isinstance(m,str) else m[0]).split('/')[-1] not in own)
    if foreign(RECW): c.add('record')
    if n=='Bash' and foreign(CHECK): c.add('gov-check')
    if foreign(GDOC): c.add('gov-doc')
    if n=='Bash':
        if re.search(r'\bgit( -C \S+| -c \S+)*\s+commit\b(?!-)',s): c.add('commit')
        if re.search(r'--help|\bls (-\w+ )*[^|;&\n]*memory/builds|memory/builds/\*|grep[^|;&\n]*memory/builds',s): c.add('discover')
        if re.search(r'\bsleep \d|tasks/\w+\.output',s): c.add('wait')
        if re.search(r'\b(python3?|node|bash)\b',s) and not c&{'gov-check','record','commit'}: c.add('probe')
        if re.search(r'\bgit\b( -C \S+| -c \S+)*\s+(status|log|rev-parse|branch|worktree|fetch|merge-base|remote)\b',s) and not c: c.add('git-state')
    if re.search(r'memory/builds/[\w\-]+/(spec|prompts|reviews|build|README)',s) and not c: c.add('task-input')
    if not c: c.add('code-read')
    return sorted(c)
if __name__=='__main__':
    R=collections.defaultdict(lambda:collections.defaultdict(list));W=collections.defaultdict(list);samp=[]
    for t,f in agents(since=since):
        if not t.startswith('gov-') or os.path.getmtime(f)>datetime.datetime.fromisoformat(until).timestamp(): continue
        rows=load(f);tt=[r['timestamp'] for r in rows if 'timestamp' in r]
        if len(tt)<3: continue
        t0=ts(tt[0]);w=ts(tt[-1])-t0
        if w>7200 or w<5: continue
        _,c=calls(rows)
        own={norm(d['input'].get('file_path','')).split('/')[-1] for d in c if d['name'] in('Edit','Write')}
        for d in c:
            s=norm(d['input'].get('command',''))
            for m in re.findall(r'git add ([^\n;&|]*)',s): own|={x.split('/')[-1] for x in m.split()}
        prev=t0;a=collections.Counter()
        for d in sorted(c,key=lambda d:d.get('end',d['start'])):
            e=d.get('end',d['start']);x=max(0,e-prev);prev=max(prev,e);k=cats(d,own)
            if t in('gov-reviewer','gov-skeptic','gov-synthesizer') and k==['git-state']: k=['code-read']
            for q in k:a[q]+=x/len(k)
            samp.append((t,k,norm(d['input'].get('command') or d['input'].get('file_path') or '')[:300]))
        a['final-text']+=max(0,t0+w-prev)
        W[t].append(w)
        for k,v in a.items(): R[t][k].append(v)
    J={'edit','probe','code-read','task-input','return','final-text','commit'}
    for t in sorted(W,key=lambda x:-sum(W[x])):
        T=sum(W[t]);n=len(W[t]);r=R[t]
        off=sum(sum(v) for k,v in r.items() if k not in J)
        print(f"\n{t} n={n} wall {T/3600:.1f}h median {st.median(W[t]):.0f}s  NOT-THE-JOB {100*off/T:.0f}%")
        print('   '+' · '.join(f"{k} {100*sum(v)/T:.0f}%" for k,v in sorted(r.items(),key=lambda x:-sum(x[1]))))
    if '--sample' in sys.argv:
        random.seed(5)
        for x in random.sample(samp,40): print(x[0][4:],x[1],x[2].replace('\n',' ⏎ ')[:230])
`````

## The causes of the diagnosis, `causes.py`

`````python
"""What the non-job calls of a role were for, by cause. A call naming several shares its time."""
import sys
from lib import *
from split import norm
role,since=sys.argv[1:3]
HOOK=r'(?:python3?|bash|PY\}?"?)\s[^\n;|&]*?(?:gen_build_index\.py|gen_map\.py|lexicon\.py|check-memory-hygiene\.sh|gotchas\.py|regen\.py)'
OWED=r'(?:python3?|bash|PY\}?"?)\s[^\n;|&]*?(?:positional\.py|writing_practice\.py|check-spec-tokens\.py|ratchet\.py|sh_hygiene\.py|code_enrich\.py)'
DOOR=r'(?:python3?|PY\}?"?)\s[^\n;|&]*?(?:gov_record\.py|build_records\.py)\s+new\b(?![^\n]*--help)'
LEARN=r'--help|memory/guides/|HYGIENE\.md|TEMPLATE-SPEC|\.githooks/|\.[a-z\-]+\.conf|SKILL\.md|tools/[\w\-]+/README\.md|(?:cat|sed|grep|head)[^\n;|]*(?:gov_record\.py|build_records\.py|ratchet\.py|positional\.py|writing_practice\.py|deviation_join\.py)|help/[\w\-]+\.md'
OLD=r'memory/builds/(\*|[\w\-]+)/build/|ls [^\n;|]*memory/builds|acceptance-ledger|deviation-\d'
S=collections.Counter();N=collections.Counter();A=collections.defaultdict(set);n=0;W=0;cf=[];ca=[]
for t,f in agents(role=role,since=since):
    rows=load(f);tt=[r['timestamp'] for r in rows if 'timestamp' in r]
    if len(tt)<3: continue
    w=ts(tt[-1])-ts(tt[0])
    if w>7200 or w<5: continue
    n+=1;W+=w;p,c=calls(rows);own={norm(d['input'].get('file_path','')).split('/')[-1] for d in c if d['name'] in('Edit','Write')}
    m=re.search(r'build=(\S+)',p);b=m.group(1) if m else '~'
    prev=ts(tt[0]);k_f=k_a=0
    for d in sorted(c,key=lambda d:d.get('end',d['start'])):
        s=norm(d['input'].get('command') or d['input'].get('file_path') or '');e=d.get('end',d['start']);x=max(0,e-prev);prev=max(prev,e)
        if re.search(r'\bgit( -C \S+| -c \S+)*\s+commit\b(?!-)',s) and d['name']=='Bash':
            k_a+=1;k_f+= bool(re.search(r'REFUS|a gate failed|refused',d.get('res','')))
        if d['name'] in('Edit','Write'): continue
        h=lambda rx:any(z.split('/')[-1] not in own for z in re.findall(r'[\w\-]+\.(?:py|sh)',m.group(0)) or ['~']) if (m:=re.search(rx,s)) else False
        q=[]
        if h(DOOR): q.append('writing a record')
        if h(HOOK): q.append('a check or render the commit hook runs')
        if h(OWED): q.append('a check the role text orders')
        if h(LEARN): q.append('learning a procedure (guide, hook, conf, help, tool source)')
        if (z:=re.search(OLD,s)) and not h(DOOR): q.append('reading older records for their form')
        if re.search(r'\bsleep \d|tasks/\w+\.output',s): q.append('waiting or polling')
        for y in q: S[y]+=x/len(q);N[y]+=1;A[y].add(f)
    ca.append(k_a);cf.append(k_f)
print(f'{role} n={n} wall {W/3600:.1f}h')
for y,v in S.most_common(): print(f'  {100*v/W:4.0f}% wall · {N[y]/n:4.1f} calls an agent · {100*len(A[y])/n:3.0f}% of agents · {y}')
print(f'  sum {100*sum(S.values())/W:.0f}% · commit calls an agent {sum(ca)/n:.1f} · refused {sum(cf)/n:.1f} · agents with a refused commit {100*sum(1 for z in cf if z)/n:.0f}%')
`````

## One row a run, `measure.py`

`````python
"""One row per replay: read off the sub-agent transcripts of this session whose order hands a sheet."""
import sys,subprocess
from lib import *
from split import cats,norm
D=root+'/C--projects-coding-governance--claude-worktrees-exciting-shtern-a1edfc/2a134b22-d1ee-4416-9363-a5e72441d64f/subagents/'
X='C:/Temp/claude/s/051916904493/scratchpad/x/'
J={'edit','probe','code-read','task-input','return','final-text','commit'}
out=[]
for f in glob.glob(D+'agent-*.jsonl'):
    rows=load(f);p,c=calls(rows)
    if 'role=gov-builder' not in p: continue
    m=re.search(r'x/(k\d\d)',json.dumps([d['input'] for d in c]))
    if not m: continue
    tt=[r['timestamp'] for r in rows if 'timestamp' in r];t0=ts(tt[0]);w=ts(tt[-1])-t0
    tag=m.group(1)
    if not os.path.exists(X+tag+'.base'): continue
    prod=[d for d in c if d['name'] in('Edit','Write') and re.search(tag+r'/(tools|help|skills|\.githooks)/',norm(d['input'].get('file_path','')))]
    shell=[d for d in c if d['name']=='Bash' and re.search(r'write_bytes|write_text|\.write\(|sed -i',d['input'].get('command','')) and re.search(r'tools/|help/',d['input']['command'])]
    ed=sorted(prod+(shell if not prod else []),key=lambda d:d['start'])
    fe=ed[0]['start'] if ed else t0+w;le=ed[-1]['end'] if ed and 'end' in ed[-1] else t0
    tok={}
    for r in rows:
        u=(r.get('message') or {}).get('usage')
        if r.get('type')=='assistant' and u: tok[r['message']['id']]=(u.get('output_tokens',0),u.get('cache_read_input_tokens',0),u.get('cache_creation_input_tokens',0)+u.get('input_tokens',0))
    a=collections.Counter();prev=t0
    for d in sorted(c,key=lambda d:d.get('end',d['start'])):
        e=d.get('end',d['start']);x=max(0,e-prev);prev=max(prev,e);k=cats(d,{'finish_pass.py'})
        for q in k:a[q]+=x/len(k)
    CH=r'gov_record|build_records|deviation|ratchet|positional\.py|writing_practice|lexicon|gen_build_index|gen_map|gotchas|finish_pass|acceptance-ledger|\.githooks|memory/guides|HYGIENE|\.[a-z\-]+\.conf|--help|record-kinds|record_kinds|git( -C \S+| -c \S+)* (add|commit)\b|msg\.txt|commit\.log|Pass: |memory/builds/[\w\-*]+/build'
    ch=[d for d in c if d['start']>=fe and re.search(CH,norm(json.dumps(d['input'])))]
    chs=0;prev=t0
    for d in sorted(c,key=lambda d:d.get('end',d['start'])):
        e=d.get('end',d['start']);x=max(0,e-prev);prev=max(prev,e)
        if d in ch: chs+=x
    base=open(X+tag+'.base').read().strip()
    g=lambda *z:subprocess.run(['git','-C',X+tag,*z],capture_output=True,text=True,encoding='utf8').stdout.strip()
    head=g('rev-parse','HEAD')
    out.append(dict(run=tag,wall=round(w),calls=len(c),pre=sum(1 for d in c if d['start']<fe),pre_s=round(fe-t0),pre_kb=round(sum(len(d.get('res','')) for d in c if d['start']<fe)/1000),post=sum(1 for d in c if d['start']>=le),post_s=round(t0+w-le),chore=len(ch),chore_s=round(chs),out_k=round(sum(v[0] for v in tok.values())/1000,1),cread_M=round(sum(v[1] for v in tok.values())/1e6,2),notjob=round(100*sum(v for k,v in a.items() if k not in J)/w),committed=head!=base,commits=len(g('log','--format=%h',base+'..HEAD').split()),files=len(g('diff','--name-only',base,'HEAD').split()),id=os.path.basename(f)[6:14]))
k=list(out[0]) if out else []
print(' '.join('%9s'%x for x in k))
for r in sorted(out,key=lambda r:r['run']): print(' '.join('%9s'%str(r[x])[-16:] for x in k))
`````
