**Serves:** research TOOL-aProvenMerge-1
**Caused-by:** TOOL-aProvenMerge-1

# Instruments of the merge-credit concept test

`<scratch>` is any directory outside the repository. Each script writes only there and in a temporary directory of its own.

## The prototype's two functions

`fn.sh`, cut from the prototype lander. `fn2.sh` is the same text with `--source=0e9701f27e`, which is today's rules.

```bash
check_merge_content() {  # sha · memory-root · advertised tip -> 1 when a merge carries what is not this build's
  local parents out paths gen one lf=$'\n'
  parents=$(git rev-parse "$1^@" 2>/dev/null) || return 1
  set -- "$1" "$2" "$3" $parents   # $4 the first parent, $5 the second
  [ "$#" -gt 4 ] || return 0
  [ "$#" = 5 ] || return 1
  out=$(git rev-list --no-merges "$5" --not "$4" "$3" 2>/dev/null) || return 1
  for one in $out; do [ "$(resolve_commit_build "$one" "$2" "$3")" = "$SLUG" ] || return 1; done
  out=$(git -c core.quotePath=false merge-tree --write-tree --name-only --no-messages "$4" "$5" 2>/dev/null)
  [ "$?" -le 1 ] || return 1
  paths=$(git -c core.quotePath=false diff --no-renames --name-only "${out%%$lf*}" "$1" -- 2>/dev/null) || return 1
  [ -n "$paths" ] || return 0
  gen=$(printf '%s\n' "$paths" | git -c core.quotePath=false check-attr --source="$3" --stdin merge 2>/dev/null | sed -n 's/: merge: ours$//p')
  while IFS= read -r one; do
    case "$one" in "$2/builds/$SLUG/"* | "$2/map/generated/"*) continue ;; esac
    case "$lf$gen$lf" in *"$lf$one$lf"*) continue ;; esac
    case "$one" in '"'* | "$2/builds/"*/*) return 1 ;; esac
    case "$lf${out#*$lf}$lf" in *"$lf$one$lf"*) ;; *) return 1 ;; esac
  done <<< "$paths"
}
resolve_commit_build() {  # sha · memory-root · advertised tip -> a build slug, or `unknown`
  local subj claim folders one clean
  load_slug_class || return 2
  subj=$(git log -1 --format=%s "$1" 2>/dev/null || true)
  claim=$(printf '%s\n' "$subj" | sed -nE \
    -e "s/^[a-z][a-z-]*\\([A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+\\):.*/\\1/p" -e 't' \
    -e 's/^[a-z][a-z-]*\(([A-Za-z0-9_.-]+)\):.*/\1/p' -e 't' \
    -e "s/^[A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+:.*/\\1/p" -e 't' \
    -e "s/^merge: [A-Z][A-Z]+-($SLUG_CLASS)-[0-9]+( .*)?\$/\\1/p" | head -n 1)
  folders=$(git show --pretty=format: --name-only "$1" 2>/dev/null \
    | awk -v p="$2/builds/" 'index($0,p)==1 { r=substr($0,length(p)+1); i=index(r,"/"); if (i>1) print substr(r,1,i-1) }' \
    | sort -u)
  if [ -n "$folders" ]; then
    for one in $folders; do
      [ "$one" = "$SLUG" ] || { printf '%s\n' "$one"; return 0; }
    done
    # Every folder is this build's, and a head claim naming another build still contradicts them.
    claim=${claim:-$SLUG}
  fi
  if [ -n "$claim" ]; then
    [ "$claim" != "$SLUG" ] || check_merge_content "$1" "$2" "$3" || claim=unknown
    printf '%s\n' "$claim"
    return 0
  fi
  set -- "$1" "$2" "$3" $(git rev-parse "$1^@" 2>/dev/null)   # $4 the first parent, $5 the second
  if [ "$#" = 5 ] && [ -n "$(git rev-list -n 1 "$4" --not "$3" 2>/dev/null)" ] \
    && git merge-base --is-ancestor "$5" "$3" 2>/dev/null \
    && clean=$(git merge-tree --write-tree "$4" "$5" 2>/dev/null) \
    && [ "${clean%%$'\n'*}" = "$(git rev-parse "$1^{tree}" 2>/dev/null)" ]; then
    resolve_commit_build "$4" "$2" "$3"
    return
  fi
  printf 'unknown\n'
}
```

## repro.sh `<lander>`

```bash
#!/usr/bin/env bash
# usage: repro.sh <lander> ; each line: case · expected · the merge's own carry line · exit
set -u
lander=$1
t=$(mktemp -d) || exit 1; trap 'rm -rf "$t"' EXIT
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t GOV_LANDING_TICKET_WAIT=0
git init -q --bare -b main "$t/r.git"; git init -q -b main "$t/w"; cd "$t/w" || exit 1
git config core.autocrlf false; git remote add origin "$t/r.git"
B=memory/builds/zOther; A=memory/builds/tFix
put(){ mkdir -p "$(dirname "$1")"; echo "$2" > "$1"; git add "$1"; }
put seed s; put gen.txt g; put .gitattributes 'gen.txt merge=ours'; put $A/N.md n; git commit -qm "TOOL-tFix-1: landed"; X=$(git rev-parse HEAD)
put $B/B.md v1; put z.txt v1; git commit -qm "TOOL-zOther-1: v1"; V1=$(git rev-parse HEAD)
put $B/B.md v2; put z.txt v2; git commit -qm "TOOL-zOther-1: v2"; R=$(git rev-parse HEAD)
git push -q origin main 2>/dev/null; git fetch -q
S=$(git commit-tree -p "$X" -m "TOOL-zOther-2: unlanded" "$X^{tree}")
own(){ git checkout -q main; git reset -q --hard "$1"; put own.txt "$RANDOM"; git commit -qm "TOOL-tFix-2: own"; }
M="merge: TOOL-tFix-2 the default branch"
run(){ # name expected
  local m; m=$(git rev-parse main); git checkout -q -B feat "$R"; git merge -q --no-ff -m "bring main" main >/dev/null 2>&1
  out=$(bash "$lander" --carry --slug tFix 2>&1); rc=$?
  l=$(printf '%s\n' "$out" | grep -F "carry ${m:0:8} " || echo "NO LINE: $out"); 
  got=OWN; case "$l" in *FOREIGN*) got=FOREIGN;; NO*) got=NONE;; esac
  [ $got = "$2" ] && v=ok || v=GAP
  echo "$v · $1 · want $2 · $l · exit $rc"; git checkout -q main; }
own $V1; git merge -q --no-ff -m "$M" $R; run "own clean merge of the default branch" OWN
own $V1; git merge -q --no-ff -m "$M" $R; git checkout -q HEAD^1 -- z.txt; git commit -q --amend --no-edit; run "puts another build's landed file back" FOREIGN
own $V1; git merge -q --no-ff -s ours -m "$M" $R; run "-s ours, named" FOREIGN
own $V1; git merge -q --no-ff --no-commit $R >/dev/null 2>&1; put other.txt "zOther's work"; git commit -qm "$M"; run "adds content no parent holds" FOREIGN
own $V1; git merge -q --no-ff --no-commit $R >/dev/null 2>&1; git checkout -q HEAD -- $B; put $A/N.md n2; git commit -qm "records"; run "own folder answers, another's folder put back" FOREIGN
own $V1; git merge -q --no-ff -m "$M" $S; run "merges another build's unlanded commit" FOREIGN
own $V1; o=$(git rev-parse HEAD); git reset -q --hard $R; git merge -q --no-ff -m "merge: TOOL-tFix-2 the unit" $o; run "own unit merged into local main, clean" OWN
# option 3: what a merge that names its build may differ in
ed(){ own $V1; [ -z "${1:-}" ] || { put "$1" mine; git commit -qm "TOOL-tFix-2: edits $1"; }; git merge -q --no-ff --no-commit $R >/dev/null 2>&1; }
ed; put $A/N.md n3; git commit -qm "$M"; run "3a edits its own build's folder" OWN
ed; put gen.txt g2; git commit -qm "$M"; run "3b re-renders a generated file" OWN
ed z.txt; put z.txt "v2 and mine"; git commit -qm "$M"; run "3c a conflict in a shared file resolved by hand" OWN
ed z.txt; put z.txt "v2 and mine"; put own2.txt x; git commit -qm "$M"; run "3d 3c, and a file that did not conflict" FOREIGN
ed $B/B.md; put $B/B.md "v2 and mine"; git commit -qm "$M"; run "3e a conflict in another build's folder resolved by hand" FOREIGN
ed z.txt; put z.txt mine; git commit -qm "$M"; run "3f LIMIT a shared conflict resolved by dropping the landed side" OWN
ed; put gen.txt "nonsense"; git commit -qm "$M"; run "3g LIMIT a bad edit in a generated file" OWN
own $V1; git merge -q --no-ff -m "$M" $R $S >/dev/null 2>&1; run "3h an octopus with that unlanded commit" FOREIGN
```

## measure.py `<tip> <out.json>`

Writes the merges, `m.json`, that the replay reads.

```python
import subprocess as s,re,sys,json,collections
from concurrent.futures import ThreadPoolExecutor
def g(*a,ok=False):
    r=s.run(['git',*a],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return (r.returncode,r.stdout) if ok else r.stdout
TIP=sys.argv[1]
SL=g('grep','-h','-m1','-E','^SLUG_CLASS=','HEAD','--','.memory-tree.conf').strip()
SC='[a-z][A-Za-z]+'
pats=[rf'^[a-z][a-z-]*\([A-Z][A-Z]+-({SC})-[0-9]+\):',r'^[a-z][a-z-]*\(([A-Za-z0-9_.-]+)\):',rf'^[A-Z][A-Z]+-({SC})-[0-9]+:',rf'^merge: [A-Z][A-Z]+-({SC})-[0-9]+( .*)?$']
line=g('rev-list','--first-parent','--reverse',TIP).split()
par={}
for l in g('log','--merges','--format=%H%x09%P%x09%cs%x09%s',TIP).splitlines():
    h,p,d,sub=l.split('\t',3); par[h]=(p.split(),d,sub)
L={}
for a,b in zip([None]+line,line):
    for h in g('rev-list','--merges',b,*(['--not',a] if a else [])).split(): L.setdefault(h,(b,a))
def one(h):
    p,d,sub=par[h]; claim=''
    for q in pats:
        m=re.match(q,sub)
        if m: claim=m[1]; break
    f=sorted({x.split('/')[2] for x in g('show','--pretty=format:','--name-only',h).splitlines() if x.startswith('memory/builds/') and x.count('/')>2})
    if len(f)>1: b=None
    elif f: b=f[0] if claim in('',f[0]) else None
    else: b=claim or None
    land,R=L[h]
    r=dict(h=h,d=d,s=sub,claim=claim,folders=f,build=b,n=len(p),landing=land==h)
    if b is None: return r
    inn=lambda c: R is not None and g('merge-base','--is-ancestor',c,R,ok=True)[0]==0
    r['c2']=not inn(p[0]); r['c3']=len(p)>1 and inn(p[1])
    if len(p)==2:
        rc,o=g('merge-tree','--write-tree','--name-only',*p,ok=True); o=o.splitlines()
        t=g('rev-parse',h+'^{tree}').strip(); r['rc']=rc; r['c4']=rc==0 and o[0]==t
        if not r['c4'] and o: r['diff']=g('diff','--name-only',o[0],t).split('\n')[:-1]
        r['conf']=[x for x in o[1:o.index('')] ] if rc==1 and '' in o else []
    return r
with ThreadPoolExecutor(6) as e: res=list(e.map(one,par))
json.dump(res,open(sys.argv[2],'w'),indent=0)
c=[r for r in res if r['build']]
print('merges',len(res),'credited',len(c))
print(collections.Counter((('landing' if r['landing'] else 'inner'),'c2' if r['c2'] else '-','c3' if r['c3'] else '-','clean' if r.get('c4') else ('conflict' if r.get('rc')==1 else 'edited' if r.get('rc')==0 else 'err'+str(r.get('rc')))) for r in c).most_common())

```

## one.sh `<slug> <merge> <tip> <functions>`

Prints the answer with the parent check, then without it.

```bash
# slug sha tip fnfile
SLUG=$1; load_slug_class(){ SLUG_CLASS="[a-z][A-Za-z]+"; }
. "$4"
a=$(resolve_commit_build "$2" memory "$3")
git(){ if [ "$1" = rev-list ] && [ "$2" = --no-merges ]; then return 0; fi; command git "$@"; }
b=$(resolve_commit_build "$2" memory "$3")
echo "$1 $2 $a $b"
```

## replay.py

```python
import json,subprocess as s,collections
from concurrent.futures import ThreadPoolExecutor
S='<scratch>/'
R=[r for r in json.load(open(S+'m.json')) if r['build']]
g=lambda *a:s.run(['git',*a],capture_output=True,text=True).stdout.split()
TIP='6b65989eba'
line=g('rev-list','--first-parent','--reverse',TIP); L={}
for a,b in zip([None]+line,line):
    for h in g('rev-list','--merges',b,*(['--not',a] if a else [])): L.setdefault(h,a)
import shutil; bash=shutil.which('bash')
def one(r):
    try: o=s.run([r'C:\Program Files\Git\bin\bash.exe',S+'one.sh',r['build'],r['h'],L[r['h']] or '',S+'fn.sh'],capture_output=True,text=True,timeout=900).stdout.split()
    except s.TimeoutExpired: o=['TIMEOUT']*4
    return r,o
with ThreadPoolExecutor(8) as e: out=list(e.map(one,R))
json.dump([(r['h'],r['d'],r['build'],o) for r,o in out],open(S+'replay.json','w'))
for n,f in(('all',''),('since 2026-12-01','2026-12-01')):
    X=[(r,o) for r,o in out if r['d']>=f]
    print(n,len(X),'refused with parent check',sum(o[2:3]!=[r['build']] for r,o in X),'content alone',sum(o[3:4]!=[r['build']] for r,o in X), 'bad runs',sum(len(o)!=4 or 'TIMEOUT' in o for _,o in X))
```
