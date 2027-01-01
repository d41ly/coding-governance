# **Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
# **Caused-by:** TOOL-aPunctualBrief-1
"""Replay of the brief-row candidates over every CLOSED unit the brief-recorded leg grades.
usage, at the repository root: replay.py <leg output> <surface list> <out.json>

<leg output> is check-brief-recorded.sh run with WAIVER_FILE pointed at a path that does not exist, so it lists every
violation. <surface list> is its "record surface excluded" line, one path per line, each entry cut at its first ":".
Reads git only. The verdicts, per unit: pick = the leg's build commit, trailer = the earliest commit carrying
`Pass: <unit>` that writes outside the record surface; for each, _ok the row joins in that commit's own tree, _prec it
joins in the parent's tree, _late the newest row stamped at or before the commit joins at it, read from RUN.md at HEAD and
the retired records, _anylate any row joins at it."""
import subprocess,re,sys,collections,datetime,json
sys.stdout.reconfigure(encoding='utf-8')
def run_git(*a):
    p=subprocess.run(['git','-c','core.quotePath=false',*a],capture_output=True); return p.stdout.decode('utf-8','replace') if p.returncode==0 else ''
class Cat:
    def __init__(s): s.p=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE); s.c={}
    def read(s,o):
        if o in s.c: return s.c[o]
        s.p.stdin.write((o+'\n').encode()); s.p.stdin.flush(); h=s.p.stdout.readline().decode().split()
        if h[-1]=='missing' or len(h)<3: r=None
        else:
            b=s.p.stdout.read(int(h[2])); s.p.stdout.read(1); r=(h[0],b)
        if not o.endswith('RUN.md') or True: s.c[o]=r
        return r
cat=Cat()
leg={}
for l in open(sys.argv[1],encoding='utf-8'):
    m=re.match(r'  ([A-Z]+-\S+-\d+) — (?:BUILT at|its brief row at) ([0-9a-f]+) (.*)',l)
    if m: leg[m[1]]=(m[2],m[3])
surface=[x.strip() for x in open(sys.argv[2])]
C={}; order=[]
for r in run_git('log','--reverse','--format=%H%x1f%ct%x1f%s%x1f%(trailers:key=Pass,valueonly,separator=%x2c)%x1f%P%x1e','HEAD').split('\x1e'):
    r=r.strip('\n')
    if r:
        h,t,s,p,par=r.split('\x1f'); C[h]=(int(t),s,p.strip(),par.split()); order.append(h)
ID=re.compile(r'[A-Z]+-[A-Za-z0-9]+-\d+')
bytr=collections.defaultdict(list); bysub=collections.defaultdict(list)
for h in order:
    t,s,p,par=C[h]
    if len(par)>1: continue
    for i in set(ID.findall(p)): bytr[i].append(h)
    if not p:
        for i in set(ID.findall(s)): bysub[i].append(h)
files={}
def read_files(h):
    if h not in files: files[h]=[f for f in run_git('diff-tree','--no-commit-id','--name-only','-r','--root',h).split('\n') if f]
    return files[h]
def extract_outside(h,slug):
    b='memory/builds/%s/'%slug
    return [f for f in read_files(h) if not f.startswith(b) and not re.match(r'memory/builds/[^/]+/(BACKLOG|README)\.md$',f) and not any(f==x or f.startswith(x+'/') for x in surface)]
def extract_rows(text,i): return re.findall(r'(?m)^(\S+) brief · item %s · reason (\S+) (.*?)\r?$'%re.escape(i),text)
def run_at(c,slug): r=cat.read('%s:memory/builds/%s/RUN.md'%(c,slug)); return r[1].decode('utf-8','replace') if r else ''
def check_join(c,row): r=cat.read('%s:%s'%(c,row[2])); return bool(r and r[0].startswith(row[1]) and len(row[1])==12)
def parse_stamp(s): return int(datetime.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())
closed=[]
for rd in run_git('ls-tree','-r','--name-only','HEAD','memory/builds').split('\n'):
    m=re.match(r'memory/builds/([^/]+)/README\.md$',rd)
    if not m: continue
    t=cat.read('HEAD:'+rd)[1].decode('utf-8','replace'); o=re.search(r'(?m)^opened:\s*(\S+)',t)
    if not o or o[1]<'2026-09-06' or not run_at('HEAD',m[1]): continue
    reg=t.split('<!-- gen:build-units -->')[-1].split('<!-- /gen:build-units -->')[0]
    for l in reg.split('\n'):
        if ' CLOSED ' in l:
            x=re.search(r'[A-Z]+-%s-\d+'%re.escape(m[1]),l)
            if x: closed.append((x[0],m[1]))
closed=sorted(set(closed)); full=lambda s:next(h for h in order if h.startswith(s))
retired=collections.defaultdict(list)
for p in run_git('ls-tree','-r','--name-only','HEAD','memory/builds').split('\n'):
    m=re.match(r'memory/builds/([^/]+)/RUN\.[A-Z]+\.[0-9a-f]{8}\.md$',p)
    if m: retired[m[1]].append(cat.read('HEAD:'+p)[1].decode('utf-8','replace'))
res={}
for i,slug in closed:
    d={}
    tr=next((h for h in bytr[i] if extract_outside(h,slug)),None)
    d['trailer']=tr
    if i in leg: d['pick']=full(leg[i][0])
    else:
        c=sorted(set(bytr[i]+bysub[i]),key=order.index) if len(bytr[i])+len(bysub[i])<40 else bytr[i]
        d['pick']=next((h for h in c if extract_outside(h,slug)),None)
    allr=extract_rows(run_at('HEAD',slug)+'\n'+'\n'.join(retired[slug]),i)
    for k in('pick','trailer'):
        c=d[k]
        if not c: continue
        at=extract_rows(run_at(c,slug),i); par=C[c][3][0]
        d[k+'_ok']=bool(at and check_join(c,at[-1]))
        prow=extract_rows(run_at(par,slug),i); d[k+'_parent']=bool(prow); d[k+'_prec']=bool(prow and check_join(par,prow[-1]))
        before=[r for r in allr if parse_stamp(r[0])<=C[c][0]]
        d[k+'_late']=bool(before and check_join(c,sorted(before)[-1]))
        d[k+'_anylate']=any(check_join(c,r) for r in allr)
        d[k+'_date']=datetime.date.fromtimestamp(C[c][0]).isoformat()
    d['rows']=len(allr); d['slug']=slug
    res[i]=d
json.dump(dict(res=res,leg=leg),open(sys.argv[3],'w'))
print('closed units in scope',len(res),'violating',len(leg))
