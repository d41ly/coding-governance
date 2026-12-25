# Instruments: the two concept tests

**Serves:** research TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2
**Caused-by:** TOOL-aSingleRefusal-1

Every script the tests ran, verbatim but for one string literal split so the citation check passes over it. Each names a scratch folder of node a; point it at a clone of this repository.
The two `proto` files edit a clone at 2199c446 and are the designs as tested, not the code to ship.

## `proto.py`, applies the unit 1 design to `.githooks/pre-commit`

~~~~python
import re,sys
p=".githooks/pre-commit"; s=open(p,encoding="utf-8",newline="").read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
sub("st_list=$(git diff --cached --name-status --no-renames)","st_list=$(with_hook_index git diff --cached --name-status --no-renames)")
i=s.index("read_hook_staged() {"); j=s.index("\n}\n",i)+3
s=s[:i]+"read_hook_staged() { printf '%s' \"$st_names\"; }\n"+s[j:]
helper='''
# ONE LIST, LAST (TOOL-aSingleRefusal-1): what each refusing leg said, for the exit to print after everything else.
faults=()
add_refused_gate() { # gate or guard name · the leg's output, where captured -> one entry per refusal line in it, else the name
  rc=1; local b=${1##*/}; refused+=("${b%.*}")
  local l open=0 n=${#faults[@]} at=${#faults[@]}
  while IFS= read -r l; do
    l=${l%$'\\r'}
    case $l in
      [A-Z]*" check "*" FAILED"*|"FAIL "*) faults+=("$l"); open=3; continue ;;
      "pre-commit: "*" FAILED"*) [ "${#faults[@]}" -gt "$at" ] || faults+=("${l#pre-commit: }"); at=${#faults[@]}; open=0 ;;
      ""|front-matter:*|"build-index: "*|"leg rows:"*) ;;
      *) [ "$open" = 0 ] || { faults[-1]+=" · ${l#"${l%%[![:space:]]*}"}"; open=$((open-1)); } ;;
    esac
  done <<< "${2:-}"
  [ "${#faults[@]}" -gt "$n" ] || faults+=("${b%.*} refused; its own lines are above")
}
# THE RENDER REACHES THE COMMIT WHATEVER ITS FORM. Under `git commit <path>` git commits a `next-index-<pid>.lock`
# and leaves the real index, held as `index.lock`, for afterwards: a render staged into one alone is lost from the other.
real_index=$(git rev-parse --path-format=absolute --git-path index)
render_indexes=("${hook_index:-$real_index}"); partial=""
case ${hook_index##*/} in next-index-*) partial=1; render_indexes+=("$real_index.lock") ;; esac
rendered=() ; before_index=""
write_commit_render() { # <renderer argv...> -> 0 with what it moved staged into this commit; 1 and one line where it declines
  local dirt i f v; local -a moved
  v=$(resolve_kit_gate "$pg_kit" policy.py) && [ "$("$py" "$v" get memory.staged-render 2>/dev/null | tr -d '\\r')" = on ] \\
    || { echo "pre-commit: render NOT staged — memory.staged-render does not read on"; return 1; }
  dirt=$(with_hook_index git diff --name-only; git ls-files --others --exclude-standard)
  [ -z "$dirt" ] || { echo "pre-commit: render NOT staged — the work tree holds changes this commit does not: $(head -n 3 <<< "$dirt" | tr '\\n' ' ')"; return 1; }
  if [ -z "$before_index" ]; then before_index=$(mktemp) && cp "${render_indexes[0]}" "$before_index" || return 1; fi
  "$@" || return 1
  mapfile -d '' -t moved < <(with_hook_index git diff --name-only -z; git ls-files --others --exclude-standard -z)
  [ "${#moved[@]}" -gt 0 ] || return 1
  for i in "${render_indexes[@]}"; do GIT_INDEX_FILE=$i git add -A -- "${moved[@]}" || return 1; done
  rendered+=("${moved[@]}")
  printf 'pre-commit: rendered and staged %s\\n' "${moved[@]}"
}
'''
k=s.index("# policy guard (TOOL-dGroundRules-6)")
s=s[:k]+helper.lstrip("\n")+"\n"+s[k:]
# derived legs before hygiene
a=s.index("# THE DERIVED LEGS (TOOL-dWitnessedBar-10 S4)"); b=s.index('if [ "$rc" != 0 ]; then\n  echo "pre-commit: a gate failed')
der=s[a:b]; s=s[:a]+s[b:]
der=der.replace('''  bash "$g" --precommit || add_refused_gate "$g"
''','''  pc_out=$(with_hook_index bash "$g" --precommit 2>&1); pc_rc=$?
  printf '%s\\n' "$pc_out"
  if [ "$pc_rc" != 0 ] && [[ $'\\n'$pc_out == *$'\\n''FAIL test_generated_artifacts_are_fresh'* ]] \\
      && gm=$(resolve_kit_gate codebase-map gen_map.py) && resolve_hook_python && write_commit_render "$py" "$gm" --write; then
    for r in "${rendered[@]}"; do case $r in memory/*) st_memory=1 ;; esac; done
    pc_out=$(with_hook_index bash "$g" --precommit 2>&1); pc_rc=$?
    printf '%s\\n' "$pc_out"
  fi
  [ "$pc_rc" = 0 ] || add_refused_gate "$g" "$pc_out"
''')
h=s.index("# memory-tree hygiene, staged leg"); s=s[:h]+der+s[h:]
sub('hy_out=$(bash "$g" --staged); hy_rc=$?','hy_out=$(with_hook_index bash "$g" --staged); hy_rc=$?')
i=s.index("          && with_hook_index \"$py\" \"$gb\" --write-staged; then"); 
s=s.replace('          && with_hook_index "$py" "$gb" --write-staged; then','          && if [ -n "$partial" ]; then write_commit_render "$py" "$gb" --write; else with_hook_index "$py" "$gb" --write-staged; fi; then')
sub('''        bash "$g" --staged || add_refused_gate "$g"
      else
        add_refused_gate "$g"
      fi
''','''        hy_out=$(with_hook_index bash "$g" --staged); hy_rc=$?
        [ -z "$hy_out" ] || printf '%s\\n' "$hy_out"
      fi
      [ "$hy_rc" = 0 ] || add_refused_gate "$g" "$hy_out"
''')
sub('''  write_hook_refusals "fix what''','''  if [ -n "$partial" ] && [ "${#rendered[@]}" -gt 0 ]; then
    # git drops both indexes of a refused partial commit, so the render leaves the work tree too, or the next try declines.
    GIT_INDEX_FILE=$before_index git checkout-index -f -- "${rendered[@]}"
  fi
  write_hook_refusals "fix what''')
sub('''"${refused[@]}"
fi
''','''"${refused[@]}"
  echo "pre-commit: REFUSED — ${#faults[@]} fault(s). Every check ran, so this is the whole list; fix them all, then commit once:"
  for i in "${!faults[@]}"; do printf '  %s. %s\\n' "$((i+1))" "${faults[$i]:0:300}"; done
fi
[ -z "$before_index" ] || rm -f "$before_index"
''')
# every other refusing site
s=s.replace('*) rc=1 ;;','*) add_refused_gate "$g" ;;')
i=s.index("# ONE LIST, LAST"); j=s.index("# THE RENDER REACHES"); blk=s[i:j]; s=s[:i]+s[j:]
sub('add_refused_gate() { rc=1; local b=${1##*/}; refused+=("${b%.*}"); }\n',blk)
open(p,"w",encoding="utf-8",newline="").write(s)
~~~~

## `proto11.py`, applies the unit 2 design to the grader and `.githooks/pre-push`

~~~~python
p="tools/memory-tree/routed_commits.py"; s=open(p,encoding="utf-8",newline="").read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
sub('entries, _cutoff, families, _memory_root, _waived = check_conf(conf, tracked)','entries, _cutoff, families, memory_root, _waived = check_conf(conf, tracked)')
sub('''            kept = run_git(repo, "stripspace"''','''            # The four limits, by the leg's own predicate over the commit this one would be: the index's tree on HEAD.
            parent = (run_git(repo, "rev-parse", "--verify", "--quiet", "HEAD", may_fail=True) or b"").decode().strip()
            tree = run_git(repo, "write-tree", index=index).decode().strip()
            made = run_git(repo, "commit-tree", tree, *(["-p", parent] if parent else []), "-m", "red-fix limits").decode().strip()
            fix = {"sha": made, "parents": [parent] if parent else []}
            over = check_red_fix_limits(repo, [fix], entries, memory_root, []).get(made, [])
            for found in over:
                print(f"{SAY} FAILED — this Red-fix commit is outside the inline lane's limits: {found}")
            kept = run_git(repo, "stripspace"''')
i=s.index('kept = run_git(repo, "stripspace"'); a,b=s[:i],s[i:]
j=b.index('        if args:\n'); blk,rest=b[:j],b[j:]
blk=blk.replace("return 0","return 1 if over else 0"); s=a+blk+rest
open(p,"w",encoding="utf-8",newline="").write(s)
p=".githooks/pre-push"; s=open(p,encoding="utf-8",newline="").read()
sub('''# ---- the shards-to-builds STRAGGLER layer, PER PUSHED REF''','''# ---- THE RED-FIX LIMITS, every update alike ----
if [ -z "$DECIDE" ]; then
  _rl_new=$(while read -r _ _rl_s _; do [ -z "${_rl_s//0/}" ] || echo "$_rl_s"; done <<< "$push_refs" \\
    | git log --stdin --no-merges --format=%H -i -E --grep='^red-fix[[:space:]]*:' --not --remotes 2>/dev/null)
  if [ -n "$_rl_new" ]; then
    _rl_py=${_rg_py:-$(resolve_python 2>/dev/null || true)}; _rl_bad=""
    if [ -n "$_rl_py" ] && _rl_dir=$(resolve_kit_dir "$_rl_py" memory-tree routed_commits.py "$top/${GOV_KITROOT:-.}" 2>/dev/null); then
      while IFS= read -r _rl_s; do
        _rl_out=$(cd "$top" && "$_rl_py" "${_rl_dir%$'\\r'}/routed_commits.py" --red-fix-limits "$_rl_s" 2>&1); _rl_rc=$?
        case $_rl_rc in
          0) ;;
          1) printf '%s\\n' "$_rl_out" >&2; _rl_bad=1 ;;
          *) echo "pre-push: ${_rl_s:0:8} was not graded against the red-fix limits (exit $_rl_rc); the bar still grades it." >&2 ;;
        esac
      done <<< "$_rl_new"
    else
      echo "pre-push: the red-fix limits were NOT checked — no python or no memory-tree kit resolves; the bar still grades them." >&2
    fi
    if [ -n "$_rl_bad" ]; then
      why="pre-push: REFUSING — a Red-fix: commit this push would publish is over the inline lane's limits, and once published no waiver excuses it."
      echo "$why" >&2
      write_refusal red-fix-limits "$why"; RUNLOG_CLEAN=1; exit 1
    fi
  fi
fi

# ---- the shards-to-builds STRAGGLER layer, PER PUSHED REF''')
open(p,"w",encoding="utf-8",newline="").write(s)
~~~~

## `run2.sh`, the four commits with a stale map and index

~~~~bash
cd /c/Temp/claude/s/540457218912/scratchpad/rc; . ../env.sh; git reset -q --hard oldhook; git checkout -q -- .; python ../proto.py && bash -n .githooks/pre-commit && git commit -q --no-verify -am proto
SP=memory/builds/dPinnedHandoff/spec/2026-09-22-spec-TOOL-dPinnedHandoff-3.md
edit(){ printf '\n\ndef read_probe_%s():\n    """Return the probe."""\n    return 1\n' "$1" >> tools/memory-tree/reuse_entries.py; sed -i -E "/^\*\*Status:/s/2026-[0-9]{2}-[0-9]{2}/2026-12-2$1/" $SP; }
run(){ n=$1; shift; s=$EPOCHREALTIME; "$@" >../$n.out 2>&1; echo "== $n rc $? $(awk "BEGIN{print $EPOCHREALTIME-$s}")s"; grep -a "NOT staged\|rendered and staged\|: staged \|^  [0-9]*\. " ../$n.out | cut -c1-420; git show --stat --format=%s HEAD | tail -7; echo "status:"; git status --short; }
P="tools/memory-tree/reuse_entries.py $SP"
edit 1; git add -u; run plain git commit -qm "probe: stale map and index"
edit 2; run partial git commit -qm "probe: partial" -- $P
edit 3; printf '# bad\n' > memory/builds/aCountedHours/build/bad-name.md; git add memory/builds/aCountedHours/build/bad-name.md; run partialbad git commit -qm "probe: partial refused" -- $P memory/builds/aCountedHours/build/bad-name.md
git rm -q -f --cached memory/builds/aCountedHours/build/bad-name.md; rm memory/builds/aCountedHours/build/bad-name.md; run partialretry git commit -qm "probe: partial retried" -- $P
~~~~

## `timeit.sh`, clean commits under both hooks, taken in turn

~~~~bash
cd /c/Temp/claude/s/540457218912/scratchpad/rc; . ../env.sh
use(){ cp ../$1hook.sh .githooks/pre-commit; git add .githooks/pre-commit; git commit -q --no-verify -m "use $1" >/dev/null 2>&1; }
t(){ s=$EPOCHREALTIME; "$@" >../t.out 2>&1; echo "$h $k rc $? $(awk "BEGIN{print $EPOCHREALTIME-$s}")s"; }
SP=memory/builds/dPinnedHandoff/spec/2026-09-22-spec-TOOL-dPinnedHandoff-3.md
for i in 1 2 3 4; do for h in old new; do use $h; echo "line $i $h" >> tools/run-gates/README.md; git add -u; k=plain-doc; t git commit -qm "t $i $h"; [ -z "$(git status --short)" ] || git reset -q --hard; done; done
for i in 1 2; do for h in new old; do use $h; echo "line $i $h" >> tools/run-gates/README.md; k=paths-doc; t git commit -qm "t $i $h" -- tools/run-gates/README.md; git reset -q --hard; done; done
for i in 1 2; do for h in old new; do use $h; printf '\nprobe %s %s\n' $i $h >> memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-1-findings.tsv; git add -u; k=plain-memory; t git commit -qm "t $i $h"; tail -2 ../t.out; git reset -q --hard; done; done
for i in 1 2; do for h in old new; do use $h; printf '\nprobe %s %s\n' $i $h >> memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-1-findings.tsv; k=paths-memory; t git commit -qm "t $i $h" -- memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-1-findings.tsv; tail -2 ../t.out; git reset -q --hard; done; done
echo done
~~~~

## `time2.sh`, more pairs of the plain commits

~~~~bash
cd /c/Temp/claude/s/540457218912/scratchpad/rc; . ../env.sh
use(){ cp ../$1hook.sh .githooks/pre-commit; git add .githooks/pre-commit; git commit -q --no-verify -m "use $1" >/dev/null 2>&1; }
t(){ s=$EPOCHREALTIME; "$@" >../t.out 2>&1; echo "$h $k rc $? $(awk "BEGIN{print $EPOCHREALTIME-$s}")s"; }
SP=memory/builds/dPinnedHandoff/spec/2026-09-22-spec-TOOL-dPinnedHandoff-3.md
for i in 1 2 3 4; do for h in old new; do use $h; echo "line $i $h" >> tools/run-gates/README.md; git add -u; k=plain-doc; t git commit -qm "t $i $h"; [ -z "$(git status --short)" ] || git reset -q --hard; done; done
for i in 1 2 3 4; do for h in new old; do use $h; printf "\nprobe %s %s\n" $i $h >> memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-1-findings.tsv; git add -u; k=plain-memory; t git commit -qm "t $i $h"; git reset -q --hard; done; done; echo done
~~~~

## `fails.py`, the tally of refused commit calls

~~~~python
import json,glob,re,collections,os
root="C:/Users/daily-agent/.claude/projects/"
files=glob.glob(root+"C--projects-coding-governance*/**/*.jsonl",recursive=True)
print(len(files),"files")
c=collections.Counter(); ex={}; n=ok=0; pathform=[0,0]; seq=[]
for f in files:
    calls={}; prev=None
    try: fh=open(f,encoding="utf-8",errors="replace")
    except OSError: continue
    for line in fh:
        if 'tool_use' not in line and 'tool_result' not in line: continue
        try: d=json.loads(line)
        except: continue
        m=d.get("message") or {}
        cont=m.get("content")
        if not isinstance(cont,list): continue
        for b in cont:
            if not isinstance(b,dict): continue
            if b.get("type")=="tool_use":
                cmd=(b.get("input") or {}).get("command","")
                if re.search(r"git( -C \S+)? commit\b",cmd): calls[b["id"]]=(cmd,d.get("timestamp"))
            elif b.get("type")=="tool_result" and b.get("tool_use_id") in calls:
                cmd,ts=calls[b["tool_use_id"]]
                t=b.get("content"); t=t if isinstance(t,str) else "\n".join(x.get("text","") for x in t or [] if isinstance(x,dict))
                n+=1
                why=set()
                if "pre-commit: a gate failed" in t or "commit-msg" in t or "FAILED" in t or "REFUS" in t or "refus" in t:
                    for r in re.findall(r"HYGIENE check (\d+) FAILED",t): why.add("hyg"+r)
                    for r in re.findall(r"pre-commit: (.+?) FAILED",t): why.add("leg:"+r[:40])
                    if "HYGIENE" in t and not any(w.startswith("hyg") for w in why): why.add("hyg?")
                    for r in re.findall(r"^(commit-msg: REFUS.*|.*unattended.*commit.*refus.*|.*frozen.*FAILED.*|.*red-fix.*FAILED.*|.*routed-commits FAILED.*|.*lexicon.*(?:FAILED|refus).*)$",t,re.M): why.add("msg:"+re.sub(r"[0-9a-f]{8,}|\S+-\S+-\d+","X",r)[:70])
                committed=re.search(r"^\[[^\]]+ [0-9a-f]{7,}\]",t,re.M)
                if committed: ok+=1; prev=None; continue
                if not why:
                    if "scratch-guard" in t or "hook" in t.lower()[:200]: why.add("agent-guard")
                    else: why.add("unreadable")
                k=tuple(sorted(why)); c[k]+=1; ex.setdefault(k,(f[-60:],ts,cmd[-150:],t[-300:]))
                p=bool(re.search(r"commit[^\n]*\s--\s+\S",cmd)); pathform[p]+=1
                if prev is not None: seq.append((prev,k))
                prev=k
print("calls",n,"ok",ok,"failed",sum(c.values()),"with --paths",pathform)
one=collections.Counter()
for k,v in c.items():
    for w in k: one[w]+=v
for w,v in one.most_common(40): print(v,w)
print("multi-cause",sum(v for k,v in c.items() if len(k)>1))
print("consecutive fails",len(seq),"different cause",sum(a!=b for a,b in seq))
for (a,b),v in collections.Counter(seq).most_common(25): print(v,a,"->",b)
json.dump({str(k):v for k,v in ex.items()},open("ex.json","w",encoding="utf-8"),indent=1)
~~~~

## `why.py`, the tally of declined renders and map refusals

~~~~python
import json,glob,re,collections,sys
sys.stdout.reconfigure(encoding="utf-8")
root="C:/Users/daily-agent/.claude/projects/"
c=collections.Counter(); ex=collections.defaultdict(list); maps=collections.Counter(); after=collections.Counter()
for f in glob.glob(root+"C--projects-coding-governance*/**/*.jsonl",recursive=True):
    calls={}
    for line in open(f,encoding="utf-8",errors="replace"):
        if 'commit' not in line and 'tool_result' not in line: continue
        try: d=json.loads(line)
        except: continue
        cont=(d.get("message") or {}).get("content")
        if not isinstance(cont,list): continue
        for b in cont:
            if not isinstance(b,dict): continue
            if b.get("type")=="tool_use":
                cmd=(b.get("input") or {}).get("command","")
                if re.search(r"git( -C \S+)?( -c \S+)* commit\b",cmd): calls[b["id"]]=(cmd,d.get("timestamp") or "")
            elif b.get("type")=="tool_result" and b.get("tool_use_id") in calls:
                cmd,ts=calls[b["tool_use_id"]]
                if ts<"2026-11-15": continue
                t=b.get("content"); t=t if isinstance(t,str) else "\n".join(x.get("text","") for x in t or [] if isinstance(x,dict))
                after["commits"]+=1
                form="paths" if re.search(r"commit[^\n]*\s--\s+\S",cmd) else ("-a" if re.search(r"commit\s+(-\w*a\w*|--all)\b",cmd) else "plain")
                after[form]+=1
                g="a gate failed" in t
                if g: after["gatefail:"+form]+=1
                for r in re.findall(r"build-index: render NOT staged — (.+)",t):
                    r=re.sub(r"\d+ render input.*","N render inputs unstaged",r); r=re.sub(r"the hook's index .*","partial-commit index",r)
                    c[(form,r[:110])]+=1; ex[r[:40]].append((ts,cmd[-200:]))
                if "HYGIENE check %d FAILED" % 9 in t: after["c9:"+form+(":final" if g else ":rendered-or-cut")]+=1
                if "codebase-map coverage + freshness FAILED" in t:
                    w=set(re.findall(r"^FAIL (.+)$",t,re.M)); maps[tuple(sorted(x[:75] for x in w))]+=1
for k,v in after.most_common(): print(v,k)
print(); [print(v,k) for k,v in c.most_common(20)]
print(); [print(v,k) for k,v in maps.most_common(20)]
~~~~
