"""Compare three rules for check 5 of the kickoff manifest check over the landed history.

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2
"""
import subprocess,re,sys,time
MF='memory/guides/SESSION-KICKOFF.md'
def run_git(*a):
    p=subprocess.run(['git',*a],capture_output=True); return p.returncode,p.stdout.decode('utf-8','replace')
def read_block(c,path=MF):
    rc,t=run_git('show',f'{c}:{path}'); m=re.search(r'<!-- manifest-audit\n(.*?)-->',t,re.S) if rc==0 else None
    return dict(re.findall(r'^\s*([a-z-]+):\s*(.*?)\s*$',m.group(1),re.M)) if m else {}
MK=re.compile(r'gov:kit ([a-z0-9-]+)@(\d+(?:\.\d+)*)')
def render_masked(s):
    own={}
    for i,n in MK.findall(s): own.setdefault(n,i)
    if not own: return None
    return re.sub(r'(gov:kit [a-z0-9-]+@)?(\d+(?:\.\d+)*)',lambda m:(m.group(1) or '')+('\0'+own[m.group(2)] if m.group(2) in own else m.group(2)),s)
def derive_difference(a,b,w):
    rc,t=run_git('diff-tree','-r','-p','-U0','--no-renames',a,b,'--',*w)
    if not t.strip(): return 'empty'
    old=[];new=[]
    def check_hunk():
        ok=len(old)==len(new) and all(render_masked(x) and render_masked(x)==render_masked(y) for x,y in zip(old,new)); old.clear();new.clear(); return ok
    for l in t.splitlines():
        if l.startswith('@@'):
            if not check_hunk(): return 'content'
        elif re.match(r'(diff --git|index |--- |\+\+\+ )',l): continue
        elif l.startswith('-'): old.append(l[1:])
        elif l.startswith('+'): new.append(l[1:])
        else: return 'content'
    return 'markers' if check_hunk() else 'content'
n=int(sys.argv[1]); step=int(sys.argv[2])
_,o=run_git('log','--first-parent','--format=%H','-n',str(n),'origin/main'); cs=o.split()[::step]
tot={};tv=0
for c in cs:
    b=read_block(c); la=b.get('last-audit',''); m=re.search(r'@\s*([0-9a-f]{40})$',la)
    if not m: tot['noblock']=tot.get('noblock',0)+1; continue
    sha=m.group(1); w=[x.strip() for x in b['watch'].split(';') if x.strip()]
    if run_git('merge-base','--is-ancestor',sha,c)[0]: tot['c3']=tot.get('c3',0)+1; continue
    W=run_git('rev-list','-1',f'{sha}..{c}','--',*w)[1].strip()
    S=''
    if W:
        for k in run_git('log','--format=%H','-G^last-audit:',f'{sha}..{c}')[1].split():
            if read_block(k).get('last-audit')!=read_block(k+'^').get('last-audit') or not read_block(k): S=k;break
    old='green' if not W or (S and run_git('merge-base','--is-ancestor',W,S)[0]==0) else 'red'
    t=time.time(); vs=run_git('log','--topo-order','--ancestry-path','-m','--no-patch','--format=%H','-S'+la,f'{sha}..{c}')[1].split(); tv=max(tv,time.time()-t)
    V=vs[-1] if vs else ''
    d=derive_difference(V,c,w) if V else 'noV'
    cov=bool(W and V and run_git('merge-base','--is-ancestor',W,V)[0]==0)
    gated='green' if not W or cov or d=='markers' else 'red'
    full='green' if d in('empty','markers') else 'red'
    k=(old,'gated:'+gated,'full:'+full); tot[k]=tot.get(k,0)+1
    if not(old==gated==full): print(c[:10],'old',old,'gated',gated,'full',full,'W',W[:10],'S',S[:10],'V',V[:10],d,flush=True)
print(len(cs),tot,'slowest V %.1fs'%tv)
