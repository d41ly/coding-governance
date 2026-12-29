#!/usr/bin/env bash
# Runnable check for the .githooks/pre-commit BRANCH GUARD (charter [isolate] enforcement).
# Spins a throwaway repo, wires this repo's pre-commit via core.hooksPath, and asserts:
#   1) a commit ON the default branch is allowed
#   2) a commit parked OFF the default branch in the primary tree is refused
#   3) --no-verify overrides the refusal
# The throwaway repo has none of the gate-leg scripts (<prefix>/…, skills/…), so those legs
# self-skip and only the guard is exercised; the arms after the guard's plant stand-ins of their own,
# and the derived legs' arms copy this repository's runner. Run: bash .githooks/pre-commit.test.sh  (exit 0 = pass)
set -u
HOOK="$(cd "$(dirname "$0")" && pwd)/pre-commit"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true.
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=t@example.com
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
pass=0; fail=0
ck() { # name  actual_exit  expected_pass(0)/fail(1)
  local ok; if [ "$3" = 0 ]; then [ "$2" = 0 ] && ok=1 || ok=0; else [ "$2" != 0 ] && ok=1 || ok=0; fi
  if [ "$ok" = 1 ]; then echo "ok   $1 (exit $2)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $2)"; fail=$((fail+1)); fi
}
# TOOL-dEarlyVerdict-10 S7, S8: one judgement of a stand-in's exit through a hook block. 1 must refuse the
# commit with HEAD unmoved, 0 must land it, 2 must land it and print the block's could-not-run line; every
# case must show the stand-in ran, by its needle.
check_exit_arm() { # <name> <stand-in exit> <commit exit> <HEAD before> <HEAD after> <output> <ran needle> <exit-2 line>
  local r=1
  case "$6" in *"$7"*)
    case $2 in
      1) [ "$3" != 0 ] && [ "$4" = "$5" ] && r=0 ;;
      0) [ "$3" = 0 ] && [ "$4" != "$5" ] && r=0 ;;
      2) case "$6" in *"$8"*) [ "$3" = 0 ] && [ "$4" != "$5" ] && r=0 ;; esac ;;
    esac ;;
  esac
  ck "$1" "$r" 0
}

cd "$tmp" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit
git config core.hooksPath hk
export GOV_DEFAULT_BRANCH=main   # throwaway has no origin/HEAD — pin the default explicitly

echo a > a; git add a; git commit -q -m first; ck "commit on default branch allowed" $? 0
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

git checkout -q -b feature/x
echo b > b; git add b; git commit -q -m second 2>/dev/null; ck "commit off default branch refused" $? 1

git commit -q --no-verify -m second; ck "--no-verify overrides the guard" $? 0

# ---- the guard's default branch is the REMOTE LADDER'S (TOOL-dLadderedRemote-2) --------------------
# The only remote is named incms and its HEAD names trunk, so a guard reading a literal remote name
# falls back to main and refuses trunk. With a second remote and no GOV_REMOTE the ladder refuses:
# the guard must announce it, and GOV_DEFAULT_BRANCH must still pin the default (a closing-review
# finding: the pin was dropped on a refusal). An empty GOV_DEFAULT_BRANCH reads as unset.
git checkout -q main
git branch -q trunk
git remote add incms ../incms.git
git update-ref refs/remotes/incms/trunk HEAD; git symbolic-ref refs/remotes/incms/HEAD refs/remotes/incms/trunk
git checkout -q trunk
echo l1 > l1; git add l1
GOV_DEFAULT_BRANCH= git commit -q -m l1 2>/dev/null; ck "the only remote's HEAD names the default (trunk), no pin" $? 0
git remote add origin ../origin.git
echo l2 > l2; git add l2
out=$(GOV_DEFAULT_BRANCH= git commit -q -m l2 2>&1); ck "two remotes and no pin: refused against the main fallback" $? 1
printf '%s\n' "$out" | grep -q 'export GOV_REMOTE=<remote>'; ck "...and the refusal names GOV_REMOTE" $? 0
GOV_DEFAULT_BRANCH=trunk git commit -q -m l2 2>/dev/null; ck "two remotes with GOV_DEFAULT_BRANCH=trunk: the pin holds" $? 0
# TOOL-dLadderedRemote-6: where the pin decides, the refusal is not printed on every commit.
echo l3 > l3; git add l3
out=$(GOV_DEFAULT_BRANCH=trunk git commit -q -m l3 2>&1)
printf '%s\n' "$out" | grep -q 'GOV_REMOTE'; ck "...and with the pin set it prints no GOV_REMOTE line" $? 1
git remote remove origin; git remote remove incms
# A TAG named like the default branch makes `symbolic-ref --short HEAD` read `heads/main`, and a guard
# reading the short form refused a commit ON the default branch (TOOL-dLadderedRemote-6).
git checkout -q main; git tag main
echo t3 > t3; git add t3
git commit -q -m t3 2>/dev/null; ck "a tag named like the default branch does not refuse a commit on it" $? 0
git tag -d main >/dev/null

# ---- a declared landing branch, and a declaration the ladder refuses (TOOL-aNamedLanding-1 AC10) ----
# The remote points at main, whose tracking ref holds the file. Every commit below is made ON main, which
# the fallback names, so only a followed declaration or its refusal can refuse one.
add_declaration() { # <printf format of the content> -> refs/remotes/incms/main holding .governance/landing-branch
  local t; t=$(printf "$1" | git hash-object -w --stdin) && t=$(printf '100644 blob %s\tlanding-branch\n' "$t" | git mktree) \
    && t=$(printf '040000 tree %s\t.governance\n' "$t" | git mktree) && t=$(git commit-tree -m d -p HEAD "$t") \
    && git update-ref refs/remotes/incms/main "$t"
}
git remote add incms ../incms.git
git symbolic-ref refs/remotes/incms/HEAD refs/remotes/incms/main; git update-ref refs/remotes/incms/land HEAD
add_declaration 'land\n'; echo d1 > d1; git add d1
out=$(GOV_DEFAULT_BRANCH= git commit -q -m d1 2>&1); ck "a declared landing branch: a commit on main is refused" $? 1
[[ $out == *"(default: 'land')"* ]]; ck "...naming the declared branch as the default" $? 0
add_declaration 'land\nmain\n'; echo d2 > d2; git add d2
out=$(GOV_DEFAULT_BRANCH= git commit -q -m d1 2>&1); ck "a two-line declaration is refused, never read as main" $? 1
[[ $out == *'.governance/landing-branch at refs/remotes/incms/main does not hold one line'* ]]; ck "...naming the file and the ref" $? 0
GOV_DEFAULT_BRANCH=main git commit -q -m d1 2>/dev/null; ck "...and GOV_DEFAULT_BRANCH still decides over it" $? 0
git remote remove incms

# ---- this repository's sources the stand-ins below copy ------------------------------------------
# The tracked resolver, found by name and never spelled at gov's prefix. The codebase-map leg's arms
# that once followed here retired with the hand-named leg (TOOL-dWitnessedBar-10 S4): the leg is a
# derived row now, its unstaged-artifact check moved into the gate's `--precommit`, and the derived
# arms at the end of this file drive the one call that runs it.
git checkout -q main
repo_src="${HOOK%/*}/.."
resolver=$(cd "$repo_src" && git ls-files -- '*resolve-python.sh' | head -n 1)
[ -n "$resolver" ] || { echo "FAIL no tracked resolve-python.sh in $repo_src — the launcher arms cannot run"; exit 2; }

# ---- the kit-root ladder, TOOL-aRepatriatedFork-24 AC1/AC2 ---------------------------------------
# The hygiene leg at three prefixes gov does not use, each reached by a DIFFERENT rung: `vendor/gov/`
# by GOV_KITROOT in gate-env.sh, `scripts/` by an install receipt, the root by the probe. The stand-in
# gate says where it ran from, so an arm can tell "ran from there" from "ran from somewhere". The kit
# and its file are joined at run time, as the hook's own ladder joins them, so no fixture spells a
# kit path. The leg is reached only when memory/ is staged, so every fixture stages a memory file.
mt=memory-tree; hy=check-memory-hygiene.sh
run_prefix_commit() { # <prefix, "" for the root> <rung: env|receipt|root|none> <hook> -> the commit's output
  local pfx=$1 rung=$2 hook=$3 d="$tmp/pfx-$2" kd
  rm -rf "$d"; mkdir -p "$d"
  ( cd "$d" || exit 2
    git init -q --template= -b main
    mkdir hk; cp "$hook" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
    kd=${pfx:+$pfx/}$mt; mkdir -p "$kd" memory
    printf '#!/usr/bin/env bash\necho "HYGIENE RAN from %s $*"\n' "$kd" > "$kd/$hy"
    case "$rung" in
      env) mkdir -p .githooks; printf 'GOV_KITROOT=%s\n' "$pfx" > .githooks/gate-env.sh ;;
      receipt) mkdir -p .governance
        printf '{\n  "files": [\n    {\n      "path": "%s",\n      "source": "gov/%s"\n    }\n  ]\n}\n' \
          "$kd/$hy" "$mt/$hy" > .governance/install.json ;;
    esac
    git add -A; git commit -q --no-verify -m fixture
    echo x > memory/note.md; git add memory/note.md
    git commit -q -m note 2>&1 )
}
out=$(run_prefix_commit vendor/gov env "$HOOK"); rc=$?
case "$out" in *"HYGIENE RAN from vendor/gov/$mt --staged"*) r=$rc ;; *) r=1 ;; esac
ck "AC1 GOV_KITROOT in gate-env.sh reaches the hygiene gate under vendor/gov/" "$r" 0
out=$(run_prefix_commit scripts receipt "$HOOK"); rc=$?
case "$out" in *"HYGIENE RAN from scripts/$mt --staged"*) r=$rc ;; *) r=1 ;; esac
ck "AC1 the install receipt reaches the hygiene gate under scripts/" "$r" 0
out=$(run_prefix_commit "" root "$HOOK"); rc=$?
case "$out" in *"HYGIENE RAN from $mt --staged"*) r=$rc ;; *) r=1 ;; esac
ck "AC1 the root probe reaches the hygiene gate at a root install" "$r" 0
# A MISS is an announced skip that still commits (F1 (c)), never a silent one.
out=$(run_prefix_commit vendor/gov none "$HOOK"); rc=$?
case "$out" in *"HYGIENE RAN"*) r=1 ;; *"memory-tree hygiene leg SKIPPED — no kit root"*) r=$rc ;; *) r=1 ;; esac
ck "AC1 an unresolvable kit root is an announced skip, and the commit proceeds" "$r" 0
# AC2, THE RED-FIRST CONTROL, against the hook as `2143b6d6` holds it: the same vendor/gov/ fixture
# skips the leg silently and exits 0. Pinned to a sha, so landing this unit cannot turn the control
# into the fixed hook. A repository that does not carry the sha SKIPS the control, out loud.
if git -C "$repo_src" show 2143b6d6:.githooks/pre-commit > "$tmp/old-pre-commit" 2>/dev/null && [ -s "$tmp/old-pre-commit" ]; then
  out=$(run_prefix_commit vendor/gov env "$tmp/old-pre-commit"); rc=$?
  case "$out" in *"HYGIENE RAN"*) r=1 ;; *) r=$rc ;; esac
  ck "AC2 red-first: the 2143b6d6 hook skips that leg silently and exits 0" "$r" 0
else
  echo "SKIP AC2 red-first control NOT RUN: 2143b6d6 is a coding-governance commit this repository does not carry"
fi

# ---- the policy guard, TOOL-dGroundRules-6 AC9 ----------------------------------------------------
# A stand-in guard at the root install says it ran and exits as written; its list, committed, names
# one path. Every commit below captures stderr, so none sits at a terminal and the owner's proof never
# admits. Staging the listed path is refused when the guard exits 1, when it exits 2, and when the
# index tracks no python resolver, so no launcher can judge it; staging none runs nothing and prints
# no policy guard line. The REAL guard's verdicts are the policy kit's `guard-*` fixture cases.
pk=policy; pl=.governance/policy.toml; d="$tmp/policy-guard"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p "$pk" vendor .governance; cp "$repo_src/$resolver" vendor/
printf '# the guarded set\n%s\n' "$pl" > "$pk/guarded-paths.txt"
printf 'print("GUARD RAN")\nraise SystemExit(1)\n' > "$pk/guard.py"
echo base > "$pl"; git add -A; git commit -q --no-verify -m fixture
for ex in 1 2; do
  printf 'print("GUARD RAN")\nraise SystemExit(%s)\n' "$ex" > "$pk/guard.py"
  echo "$ex" > "$pl"; git add "$pl"
  out=$(git commit -q -m "g$ex" 2>&1); rc=$?
  case "$out" in *"GUARD RAN"*) r=$rc ;; *) r=0 ;; esac
  ck "AC9 a listed path staged and the guard exiting $ex: refused" "$r" 1
done
printf 'print("GUARD RAN")\n' > "$pk/guard.py"
git rm -q --cached "vendor/${resolver##*/}"; echo 3 > "$pl"; git add "$pl"
out=$(git commit -q -m g3 2>&1); rc=$?
case "$out" in *"GUARD RAN"*) r=0 ;; *"no python launcher to judge them"*) r=$rc ;; *) r=0 ;; esac
ck "AC9 a listed path staged and no launcher: refused, not skipped" "$r" 1
git reset -q
printf 'print("GUARD RAN")\nraise SystemExit(1)\n' > "$pk/guard.py"
echo x > other.txt; git add other.txt
out=$(git commit -q -m other 2>&1); rc=$?
case "$out" in *"GUARD RAN"*|*"policy guard"*|*"policy-guard"*) r=1 ;; *) r=$rc ;; esac
ck "AC9 a commit staging no listed path runs no guard and prints no policy guard line" "$r" 0
# TOOL-dGroundRules-72: a listed path committed by `git commit -a` or `git commit -- <path>`, never
# added. Git hands the hook a temporary index and the real one stages nothing, so the block and the
# guard must both read the handed one. This stand-in refuses only when ITS OWN staged read names the
# listed path, so an arm reds when either read misses it. Each arm resets the real index first.
printf 'import subprocess, sys\nseen = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True).stdout.split()\nprint("GUARD SAW", *seen)\nsys.exit(1 if "%s" in seen else 0)\n' "$pl" > "$pk/guard.py"
git reset -q; echo 5 > "$pl"
out=$(git commit -qam g5 2>&1); rc=$?
case "$out" in *"GUARD SAW"*"$pl"*) r=$rc ;; *) r=0 ;; esac
ck "S1 a listed path committed by git commit -a, never added: refused by a guard that saw it" "$r" 1
git reset -q; echo 6 > "$pl"
out=$(git commit -qm g6 -- "$pl" 2>&1); rc=$?
case "$out" in *"GUARD SAW"*"$pl"*) r=$rc ;; *) r=0 ;; esac
ck "S1 a listed path committed by git commit -- <path>, never added: refused by a guard that saw it" "$r" 1
# TOOL-dDeclaredLoop-2 S11 (AC15): a stand-in loop kit guard.py beside the stand-in policy guard must
# run INSTEAD of it, so the verdict reads the guard values and the floor where the loop kit resolves.
# Each stand-in names itself; the policy one admits, the loop one refuses, so the commit is refused
# only when the loop guard ran, and its output must not carry the policy stand-in's line. Red with the
# block's verdict put back to "$g".
git reset -q; lk=loop; mkdir -p "$lk"
printf 'print("GUARD RAN")\n' > "$pk/guard.py"
printf 'print("LOOP VERDICT RAN")\nraise SystemExit(1)\n' > "$lk/guard.py"
echo 8 > "$pl"; git add "$pl"
out=$(git commit -q -m g8 2>&1); rc=$?
case "$out" in *"GUARD RAN"*) r=0 ;; *"LOOP VERDICT RAN"*) r=$rc ;; *) r=0 ;; esac
ck "S11 a loop kit guard.py beside the policy guard runs instead of it, and its refusal holds" "$r" 1
git reset -q; rm -rf "$lk"
printf 'print("GUARD RAN")\nraise SystemExit(1)\n' > "$pk/guard.py"
# TOOL-dGroundRules-21 S21: guard.py removed from the working tree while its list stays at HEAD, and a
# listed path staged. No rung resolves the guard, so the block's `else` refuses, naming the rungs.
rm -f "$pk/guard.py"; echo 4 > "$pl"; git add "$pl"
out=$(git commit -q -m g4 2>&1); rc=$?
case "$out" in *"policy guard"*) r=$rc ;; *) r=0 ;; esac
ck "S21 guard.py removed with its list at HEAD and a listed path staged: refused naming the policy guard" "$r" 1
# TOOL-dGroundRules-72: the same guard-less refusal for a listed path committed by path, never added.
git reset -q; echo 7 > "$pl"
out=$(git commit -qm g7 -- "$pl" 2>&1); rc=$?
case "$out" in *"no guard.py resolves"*) r=$rc ;; *) r=0 ;; esac
ck "S1 guard.py removed and a listed path committed by git commit -- <path>, never added: refused" "$r" 1
# ---- the red-fix join's staged form, TOOL-aNimbleMend-15 S12 --------------------------------------
# A stand-in join at the root install says how it was called and exits 1 while HEAD's message carries
# a `Red-fix:` trailer, the real join's staged verdict on a fix with no record; the real join's own
# refusal is armed in the memory-tree kit. The hook ran that join only inside the hygiene leg, so
# only beside a staged memory path. These arms hold the other branch: a commit staging NO memory
# path runs the join's staged form by itself, a product-only commit on top of an unrecorded fix is
# refused, a staged memory path still takes the hygiene leg alone, and a launcher or a kit that
# does not resolve is an announced skip that commits. Red with the `else` branch taken out of the hook.
rj=build_records.py; d="$tmp/red-fix-join"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p "$mt" vendor src memory; cp "$repo_src/$resolver" vendor/
printf 'import subprocess, sys\nprint("JOIN RAN", *sys.argv[1:])\nsaid = subprocess.run(["git", "log", "-1", "--format=%%B"], capture_output=True, text=True).stdout\nsys.exit(1 if "Red-fix:" in said else 0)\n' > "$mt/$rj"
printf '#!/usr/bin/env bash\necho "HYGIENE RAN $*"\n' > "$mt/$hy"
echo 0 > src/app.txt; git add -A; git commit -q --no-verify -m fixture
echo 1 > src/app.txt; git add src/app.txt
out=$(git commit -q -m plain 2>&1); rc=$?
case "$out" in *"HYGIENE RAN"*) r=1 ;; *"JOIN RAN join red-fix --staged"*) r=$rc ;; *) r=1 ;; esac
ck "S12 a commit staging no memory path runs the join's staged form, and over a clean HEAD it commits" "$r" 0
echo 2 > src/app.txt; git add src/app.txt; git commit -q --no-verify -m "fix: the leg reads green again" -m "Red-fix: a leg"
echo 3 > src/app.txt; git add src/app.txt
out=$(git commit -q -m product 2>&1); rc=$?
case "$out" in *"JOIN RAN join red-fix --staged"*) r=$rc ;; *) r=0 ;; esac
ck "S12 a product-only commit on top of an unrecorded fix is refused by the join" "$r" 1
git reset -q; echo x > memory/rec.md; git add memory/rec.md
out=$(git commit -q -m record 2>&1); rc=$?
case "$out" in *"JOIN RAN"*) r=1 ;; *"HYGIENE RAN --staged"*) r=$rc ;; *) r=1 ;; esac
ck "S12 a commit staging a memory path runs the hygiene leg, and the join's own branch does not run" "$r" 0
git rm -q --cached "vendor/${resolver##*/}"; git add src/app.txt
out=$(git commit -q -m no-launcher 2>&1); rc=$?
case "$out" in *"JOIN RAN"*) r=1 ;; *"pre-commit: red-fix join leg SKIPPED — no tracked python resolver, or no usable launcher, to run $mt/$rj."*) r=$rc ;; *) r=1 ;; esac
ck "S12 no tracked resolver is an announced skip of the join, and the commit proceeds" "$r" 0
rm -f "$mt/$rj"; echo 4 > src/app.txt; git add src/app.txt
out=$(git commit -q -m no-kit 2>&1); rc=$?
case "$out" in *"JOIN RAN"*) r=1 ;; *"pre-commit: red-fix join leg SKIPPED — no kit root: no install-receipt row for $mt/$rj, no $mt/$rj at the root, and no GOV_KITROOT declared in .githooks/gate-env.sh."*) r=$rc ;; *) r=1 ;; esac
ck "S12 a join no rung resolves is an announced skip naming every rung, and the commit proceeds" "$r" 0
cd "$tmp" || exit 2

# ---- the check 9 render, TOOL-aTrimmedWait-3 AC5/AC6 ----------------------------------------------
# A stand-in hygiene gate at the root install fails its FIRST run with the check line the real fail()
# prints, read from the producer here so a message edit there reds these arms, and passes every later
# run; it counts its runs. A stand-in generator says how it was called, then exits as `.gen-exit`
# says, staging a file on 0. Check 9 with a staging generator commits that file after a second
# grading; check 12 never runs the generator; a declining generator is never followed by a grading.
hy_src=$(cd "$repo_src" && git ls-files -- "*$hy" | head -n 1)
fail_n=$(grep -c 'echo "HYGIENE check $1 FAILED' "$repo_src/$hy_src")
[ "$fail_n" = 1 ] && r=0 || r=1
ck "AC6 the producer prints its check line from one fail() literal (found $fail_n)" "$r" 0
fail_tpl=$(grep -o 'echo "HYGIENE check $1 FAILED[^"]*"' "$repo_src/$hy_src" | head -n 1)
fail_tpl=${fail_tpl#echo \"}; fail_tpl=${fail_tpl%\"}
run_render_commit() { # <check N> <generator exit> -> the commit's output, its exit, the run count, HEAD's paths
  local d="$tmp/render-$1-$2" line=${fail_tpl/\$1/$1}
  line=${line/\$2/drift}
  rm -rf "$d"; mkdir -p "$d"
  ( cd "$d" || exit 2
    git init -q --template= -b main
    mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
    mkdir -p "$mt" vendor memory; cp "$repo_src/$resolver" vendor/
    printf '%s\n' "$line" > .hy-line; printf '%s\n' "$2" > .gen-exit
    cat > "$mt/$hy" <<'EOF'
#!/usr/bin/env bash
n=$(( $(cat .hy-runs 2>/dev/null || echo 0) + 1 )); echo "$n" > .hy-runs
[ "$n" = 1 ] || { echo "HYGIENE ok"; exit 0; }
cat .hy-line; exit 1
EOF
    cat > "$mt/gen_build_index.py" <<'EOF'
import subprocess, sys
print("GEN RAN", *sys.argv[1:])
if open(".gen-exit").read().strip() != "0":
    sys.exit(1)
open("memory/rendered.md", "w").write("rendered\n")
subprocess.run(["git", "add", "memory/rendered.md"], check=True)
EOF
    git add -A; git commit -q --no-verify -m fixture
    echo x > memory/note.md; git add memory/note.md
    git commit -q -m note 2>&1; echo "COMMIT RC=$?"
    echo "HYGIENE RUNS=$(<.hy-runs)"
    echo "HEAD CARRIES $(git show --name-only --format= HEAD | tr '\n' ' ')" )
}
out=$(run_render_commit 9 0)
case "$out" in *"GEN RAN --write-staged"*"grading the memory hygiene leg again"*"COMMIT RC=0"*"HYGIENE RUNS=2"*"memory/rendered.md"*) r=0 ;; *) r=1 ;; esac
ck "AC5 a check 9 refusal runs --write-staged, grades again, and commits the staged file" "$r" 0
out=$(run_render_commit 12 0)
case "$out" in *"GEN RAN"*) r=1 ;; *"COMMIT RC=0"*) r=1 ;; *"HYGIENE RUNS=1"*) r=0 ;; *) r=1 ;; esac
ck "AC6 a check 12 refusal never runs the generator, and the commit is refused" "$r" 0
out=$(run_render_commit 9 1)
case "$out" in *"COMMIT RC=0"*|*"grading the memory hygiene leg again"*) r=1 ;; *"GEN RAN --write-staged"*"HYGIENE RUNS=1"*) r=0 ;; *) r=1 ;; esac
ck "AC6 a declined render is followed by no second grading, and the commit is refused" "$r" 0

# ---- the derived legs, TOOL-dWitnessedBar-10 AC1/AC2/AC3 ------------------------------------------
# This repository's runner and its kit's python files, copied to a root install, read a fixture manifest: leg A
# guarded on a/, whose precommit argv exits as `.a-rc` says, and leg B with no precommit. A staged a/
# path runs A and commits; A failing refuses the commit naming it, and restored the same staged change
# commits; an unrelated staged path prints A not tripped and runs neither; no runner is an announced
# skip. B never runs. Red with the hook's derived call taken out, or with A's guard ignored.
rg_kit=run-gates  # the runner's kit directory and file stem, named once
rg_src=$(cd "$repo_src" && git ls-files -- "*$rg_kit/$rg_kit.sh" | head -n 1)
[ -n "$rg_src" ] || { echo "FAIL no tracked run-gates.sh in $repo_src — the derived arms cannot run"; exit 2; }
# Every tracked python file directly in the runner's kit directory, as a root install carries them: the
# commit-time list program imports its siblings at load, and the index names them so this line need not.
rg_py=$(cd "$repo_src" && git ls-files -- ":(glob)${rg_src%/*}/*.py")
case "$rg_py" in *"/precommit.py"*) ;; *) echo "FAIL no tracked precommit.py beside $rg_src in $repo_src — the derived arms cannot run"; exit 2 ;; esac
d="$tmp/derived"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p run-gates a b
# $rg_py is split on purpose: one tracked path per line, none of which holds a space or a glob character
( cd "$repo_src" && cp "$rg_src" $rg_py "$d/run-gates/" ) || exit 2
printf '%s\n' 'echo "A RAN"; exit "$(<.a-rc)"' > a.sh; echo 0 > .a-rc
printf '%s\n' 'echo "B RAN"' > b.sh
printf '%s\n' '[' '  {"name": "A", "argv": ["bash", "a.sh"], "guard": ["a/"], "precommit": ["bash", "a.sh"]},' \
  '  {"name": "B", "argv": ["bash", "b.sh"]}' ']' > gate-legs.json
git add -A; git commit -q --no-verify -m fixture
echo 1 > a/x; git add a/x
out=$(git commit -q -m ax 2>&1); rc=$?
case "$out" in *"B RAN"*) r=1 ;; *"A RAN"*"pre-commit: A ok"*) r=$rc ;; *) r=1 ;; esac
ck "AC2 a staged a/ path runs leg A through the derived list, and the commit proceeds" "$r" 0
echo 1 > .a-rc; echo 2 > a/x; git add a/x
out=$(git commit -q -m ax2 2>&1); rc=$?
case "$out" in *"pre-commit: A FAILED (rc 1)"*) r=$rc ;; *) r=0 ;; esac
ck "AC3 leg A's precommit argv failing refuses the commit, naming it" "$r" 1
echo 0 > .a-rc
git commit -q -m ax2 >/dev/null 2>&1; ck "AC3 ...and with A restored, the same staged change commits" $? 0
echo 1 > .a-rc; echo y > b/y; git add b/y
out=$(git commit -q -m by 2>&1); rc=$?
case "$out" in *"A RAN"*|*"B RAN"*) r=1 ;; *"pre-commit: A not tripped"*) r=$rc ;; *) r=1 ;; esac
ck "AC2 an unrelated staged path prints A not tripped, runs neither leg, and commits" "$r" 0
rm -rf run-gates; echo z > b/y; git add b/y
out=$(git commit -q -m no-runner 2>&1); rc=$?
case "$out" in *"A RAN"*) r=1 ;; *"derived pre-commit leg SKIPPED — no kit root"*) r=$rc ;; *) r=1 ;; esac
ck "S4 a runner no rung resolves is an announced skip, and the commit proceeds" "$r" 0
cd "$tmp" || exit 2

# ---- TOOL-dWellOiledMachine-10 AC11, AC12: the commit witness and the signal traps ------------------------
# A fresh clone wired to copies of this repo's pre-commit and commit-msg. AC11: a commit that succeeds
# adds one `pre-commit` and one `commit-msg` line naming the commit's tree; a refused commit adds none.
# AC12: each of pre-commit, commit-msg and pre-rebase, run by hand with a stand-in `git` first on PATH
# that stalls in `rev-parse --show-toplevel`, is sent TERM and then, in a second run, INT; each run exits
# 143 or 130 with one line naming the signal, and the witness log is unchanged. `set -m` puts each
# background hook in its own process group, so INT reaches it: a non-interactive shell's background job
# otherwise starts with INT ignored, and an ignored signal cannot be trapped.
w=$tmp/witness; mkdir -p "$w" && cd "$w" || exit 2
git init -q --template= -b main
mkdir hk; for h in pre-commit commit-msg pre-rebase; do cp "${HOOK%/*}/$h" hk/$h; chmod +x hk/$h; done
git config core.hooksPath hk
log=$(git rev-parse --path-format=absolute --git-common-dir)/gov/commit-witness.log
echo a > a; git add a; git commit -q -m first; ck "AC11 a commit on the default branch succeeds" $? 0
tree=$(git rev-parse HEAD^{tree}); tree8=${tree:0:8}
[ "$(grep -c " pre-commit $tree8 - *\$" "$log" 2>/dev/null)" = 1 ] && [ "$(grep -c " commit-msg $tree8 " "$log" 2>/dev/null)" = 1 ]
ck "AC11 ...and the log gains one pre-commit and one commit-msg line naming its tree" $? 0
before=$(wc -l < "$log")
git checkout -q -b feature/w; echo b > b; git add b
git commit -q -m refused 2>/dev/null; ck "AC11 a commit pre-commit refuses (off the default branch) is refused" $? 1
[ "$(wc -l < "$log")" = "$before" ]; ck "AC11 ...and leaves no witness" $? 0
git checkout -q main
realgit=$(command -v git)
mkdir -p stall
printf '#!/usr/bin/env bash\nif [ "$1 $2" = "rev-parse --show-toplevel" ]; then echo $$ > "%s/stall.pid"; exec sleep 30; fi\nexec "%s" "$@"\n' "$w" "$realgit" > stall/git
chmod +x stall/git
echo m > "$w/msg"
for h in pre-commit commit-msg pre-rebase; do
  for sig in TERM INT; do
    rm -f "$w/stall.pid"; before=$(wc -l < "$log")
    set -m
    PATH="$w/stall:$PATH" bash "hk/$h" "$w/msg" 2> "$w/err" &
    hpid=$!
    set +m
    for _ in $(seq 1 100); do [ -s "$w/stall.pid" ] && break; sleep 0.1; done
    kill -s "$sig" "$hpid" 2>/dev/null
    [ ! -f "$w/stall.pid" ] || kill -s TERM "$(<"$w/stall.pid")" 2>/dev/null
    wait "$hpid"; rc=$?
    want=143; [ "$sig" = INT ] && want=130
    [ "$rc" = "$want" ] && [ "$(grep -c "SIG$sig" "$w/err")" = 1 ] && [ "$(wc -l < "$log")" = "$before" ]
    ck "AC12 $h sent $sig mid-run exits $want with one line naming it and no witness (got $rc)" $? 0
  done
done
cd "$tmp" || exit 2

# ---- the frozen-spec edit, TOOL-dEarlyVerdict-2 AC6/AC7 -------------------------------------------
# A repository holding no kit: a commit staging a spec path under its build tB prints the leg's
# announced skip naming the module, and one staging only README.md prints no frozen-spec line. Then a
# stand-in under tools/, reached through GOV_KITROOT in gate-env.sh beside the tracked resolver, says how
# it was called and exits as written: 1 refuses the commit, 2 lets it land and prints the could-not-run
# line. The REAL verb's verdicts are the memory-tree kit's staged arms. Red with the block taken out.
# The README-only commit runs over a HEAD that changed no spec: the fixture's root commit, which
# `diff-tree` lists nothing for. The stand-in exits with the code the file beside it holds, read at
# each run, so no commit of its own moves HEAD between the arms.
dj=deviation_join.py; sp=memory/builds/tB/spec/2026-12-14-spec-TOOL-tB-1.md
d="$tmp/frozen-spec"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p "${sp%/*}"; echo base > README.md; echo "# TOOL-tB-1" > "$sp"
git add -A; git commit -q --no-verify -m fixture
echo 2 >> README.md; git add README.md
out=$(git commit -q -m readme 2>&1); rc=$?
case "$out" in *"frozen-spec"*) r=1 ;; *) r=$rc ;; esac
ck "AC6 a commit staging only README.md prints no frozen-spec edit line" "$r" 0
echo 1 >> "$sp"; git add "$sp"
out=$(git commit -q -m spec 2>&1); rc=$?
case "$out" in *"pre-commit: frozen-spec edit leg SKIPPED — no kit root: no install-receipt row for $mt/$dj"*) r=$rc ;; *) r=1 ;; esac
ck "AC6 a staged spec path and no kit: the frozen-spec edit leg's announced skip names $dj, and the commit proceeds" "$r" 0
lb=lib; mkdir -p "tools/$mt" "tools/$lb" .githooks; cp "$repo_src/$resolver" "tools/$lb/"
printf 'GOV_KITROOT=tools\n' > .githooks/gate-env.sh
printf 'import sys\nprint("FROZEN RAN", *sys.argv[1:])\nsys.exit(int(open(__file__ + ".rc").read()))\n' > "tools/$mt/$dj"
echo 0 > "tools/$mt/$dj.rc"
git add tools .githooks; git commit -q --no-verify -m "stand-in"
for ex in 1 2; do
  echo "$ex" > "tools/$mt/$dj.rc"
  echo "$ex" >> "$sp"; git add "$sp"
  out=$(git commit -q -m "spec $ex" 2>&1); rc=$?
  if [ "$ex" = 1 ]; then
    case "$out" in *"FROZEN RAN --staged"*) r=$rc ;; *) r=0 ;; esac
    ck "AC7 a stand-in exiting 1 refuses the commit staging a spec path" "$r" 1
  else
    case "$out" in *"FROZEN RAN --staged"*"could not run (exit 2)"*) r=$rc ;; *) r=1 ;; esac
    ck "AC7 a stand-in exiting 2 lets the commit land and prints could not run (exit 2)" "$r" 0
  fi
done
# TOOL-dEarlyVerdict-10 AC7 (S6): HEAD's own change names the spec and nothing is staged, so only the
# selector's `diff-tree` read can start the stand-in; at exit 1 the message-only amend is refused with
# HEAD unmoved. Red with the selector reading the staged names alone. Then, over a HEAD that changed no
# spec, a README-only commit starts no stand-in.
echo 1 > "tools/$mt/$dj.rc"
before=$(git rev-parse HEAD)
out=$(git commit -q --amend -m again 2>&1); rc=$?
case "$out" in *"FROZEN RAN --staged"*) [ "$rc" != 0 ] && [ "$(git rev-parse HEAD)" = "$before" ] && r=0 || r=1 ;; *) r=1 ;; esac
ck "10 AC7 a message-only amend of a commit that changed a spec runs the stand-in, and exit 1 leaves HEAD unmoved" "$r" 0
echo 3 >> README.md; git add README.md; git commit -q --no-verify -m "readme, no spec"
echo 4 >> README.md; git add README.md
out=$(git commit -q -m readme 2>&1); rc=$?
case "$out" in *"FROZEN RAN"*) r=1 ;; *) r=$rc ;; esac
ck "10 AC7 a README-only commit over a HEAD that changed no spec starts no stand-in" "$r" 0
cd "$tmp" || exit 2

# ---- the date-cutoffs row grade, TOOL-dEarlyVerdict-4 AC4 -----------------------------------------
# A stand-in ratchet.py under tools/, reached through GOV_KITROOT in gate-env.sh beside the tracked
# resolver, prints how it was called. A commit staging the cutoff home runs it as `cutoff-dates
# --staged`; a commit staging only README.md starts no stand-in. The REAL verb's verdicts are the
# memory-tree kit's `cutoff-row` plant. Red with the block taken out of the hook.
rt=ratchet.py; dc=memory/project/date-cutoffs.txt
d="$tmp/cutoff-dates"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p "tools/$mt" "tools/$lb" .githooks "${dc%/*}"; cp "$repo_src/$resolver" "tools/$lb/"
printf 'GOV_KITROOT=tools\n' > .githooks/gate-env.sh
printf 'import sys\nprint("RATCHET STUB", *sys.argv[1:])\nsys.exit(int(open(__file__ + ".rc").read()))\n' > "tools/$mt/$rt"
echo 0 > "tools/$mt/$rt.rc"
echo base > README.md; echo "# the cutoff home" > "$dc"
git add -A; git commit -q --no-verify -m fixture
echo 1 >> "$dc"; git add "$dc"
out=$(git commit -q -m cutoffs 2>&1); rc=$?
case "$out" in *"RATCHET STUB cutoff-dates --staged"*) r=$rc ;; *) r=1 ;; esac
ck "AC4 a commit staging $dc runs ratchet.py cutoff-dates --staged" "$r" 0
echo 2 >> README.md; git add README.md
out=$(git commit -q -m readme 2>&1); rc=$?
case "$out" in *"RATCHET STUB"*) r=1 ;; *) r=$rc ;; esac
ck "AC4 a commit staging only README.md starts no ratchet.py" "$r" 0
# TOOL-dEarlyVerdict-10 AC9 (S7): the stand-in's exit, read from the file beside it, through the block's
# switch. Red with the block's `rc=1` replaced by `:`, or with exit 2 refusing the commit, as at BASE.
for ex in 1 0 2; do
  echo "$ex" > "tools/$mt/$rt.rc"; echo "x$ex" >> "$dc"; git add "$dc"
  before=$(git rev-parse HEAD); out=$(git commit -q -m "cutoffs $ex" 2>&1); rc=$?
  check_exit_arm "10 AC9 a stand-in ratchet.py exiting $ex: 1 refuses with HEAD unmoved, 0 lands, 2 lands with its line" \
    "$ex" "$rc" "$before" "$(git rev-parse HEAD)" "$out" "RATCHET STUB cutoff-dates --staged" \
    "pre-commit: cutoff-dates leg could not run (exit 2); the bar still grades it"
done
cd "$tmp" || exit 2

# ---- the staged build instruments' names, TOOL-dEarlyVerdict-6 AC4 --------------------------------
# A stand-in lexicon.py under tools/, reached through GOV_KITROOT in gate-env.sh beside the tracked
# resolver, prints how it was called. A commit staging a `.py` under a build's build/ folder runs it as
# `--staged -- <that path>`; a commit staging only a `.md` in the same folder starts no stand-in. The
# REAL mode's verdicts are the lexicon kit's `dEV6` arms. Red with the block taken out of the hook.
lx=lexicon; bi=memory/builds/tB/build
d="$tmp/staged-names"; rm -rf "$d"; mkdir -p "$d"
cd "$d" || exit 2
git init -q --template= -b main
mkdir hk; cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk
mkdir -p "tools/$lx" "tools/$lb" .githooks "$bi"; cp "$repo_src/$resolver" "tools/$lb/"
printf 'GOV_KITROOT=tools\n' > .githooks/gate-env.sh
printf 'import sys\nprint("LEXICON STUB", *sys.argv[1:])\nsys.exit(int(open(__file__ + ".rc").read()))\n' > "tools/$lx/$lx.py"
echo 0 > "tools/$lx/$lx.py.rc"
echo base > README.md; echo "# the build log" > "$bi/log.md"
git add -A; git commit -q --no-verify -m fixture
printf 'def frobnicate_rows(): pass\n' > "$bi/zz-probe.py"; git add "$bi/zz-probe.py"
out=$(git commit -q -m instrument 2>&1); rc=$?
case "$out" in *"LEXICON STUB --staged -- $bi/zz-probe.py"*) r=$rc ;; *) r=1 ;; esac
ck "AC4 a commit staging $bi/zz-probe.py runs lexicon.py --staged -- with that path" "$r" 0
echo more >> "$bi/log.md"; git add "$bi/log.md"
out=$(git commit -q -m log 2>&1); rc=$?
case "$out" in *"LEXICON STUB"*) r=1 ;; *) r=$rc ;; esac
ck "AC4 a commit staging only a .md under the same folder starts no lexicon.py" "$r" 0
# TOOL-dEarlyVerdict-10 AC10 (S8): a staged `.sh` instrument, its path in the stand-in's argv, and the
# stand-in's exit through the block's switch. Red with the `.sh` alternative dropped from the selector,
# the block's `rc=1` replaced by `:`, or exit 2 refusing the commit, as at BASE.
for ex in 1 0 2; do
  echo "$ex" > "tools/$lx/$lx.py.rc"; printf 'frob_rows_%s() { :; }\n' "$ex" >> "$bi/zz-probe.sh"; git add "$bi/zz-probe.sh"
  before=$(git rev-parse HEAD); out=$(git commit -q -m "instrument $ex" 2>&1); rc=$?
  check_exit_arm "10 AC10 a staged .sh and a stand-in lexicon.py exiting $ex: 1 refuses with HEAD unmoved, 0 lands, 2 lands with its line" \
    "$ex" "$rc" "$before" "$(git rev-parse HEAD)" "$out" "LEXICON STUB --staged -- $bi/zz-probe.sh" \
    "pre-commit: lexicon staged leg could not run (exit 2); the bar still grades it"
done
cd "$tmp" || exit 2

# ---- one list, last, and a render in every form of the commit, TOOL-aSingleRefusal-1 -------------------------
# Stand-ins at a root install, each reading the index GIT_INDEX_FILE names, so an arm grades what the COMMIT holds.
# Under memory/, `map.txt` is stale while it is not `src/app.txt`, and `LIVE.md` while it is not `live ` and
# the map, so it can be right only after the map is; a staged record named `bad-name` fails check 5. The derived runner also
# prints the tracked `.say`, when it is not empty, and fails. The renderers read the work tree, as the real ones do;
# `gen_map.py` creates `made.txt` beside the map and exits as `.map-rc` says, and the index generator refuses
# a build README that types a `status:` with the real one's line on stdout. `.switch` is the policy value. Each leg's
# stand-in adds its letter to `.git/runs` at every run.
# The derived leg's refusal line is its producer's, as `fail_tpl` is: a function renamed there, or a reworded print, ends
# the suite here instead of leaving every arm below green over a line nothing prints (TOOL-aSingleRefusal-4 S4).
map_src=$repo_src/$(cd "$repo_src" && git ls-files -- '*test_codebase_map.py' | head -n 1)
map_fn=test_generated_artifacts_are_fresh; map_slot='{fn.__name__}'
map_tpl=$(grep -o 'print(f"FAIL {fn.__name__}' "$map_src" | head -n 1)
[ -n "$map_tpl" ] && grep -q "^def $map_fn(" "$map_src" || { echo "FAIL $map_src holds no $map_fn, or no FAIL line of its name — the render arms cannot run"; exit 2; }
map_tpl=${map_tpl#*\"}; map_entry=${map_tpl/"$map_slot"/$map_fn}
# /map line
init_refusal_repo() { # <name> -> cwd in a fresh repository at $tmp/<name>, everything committed and nothing stale
  rm -rf "${tmp:?}/$1"; mkdir -p "$tmp/$1"; cd "$tmp/$1" || exit 2
  git init -q --template= -b main
  cm=codebase-map; mkdir -p hk "$mt" "$rg_kit" "$cm" "$pk" vendor memory/builds/tB src
  cp "$HOOK" hk/pre-commit; chmod +x hk/pre-commit; git config core.hooksPath hk; cp "$repo_src/$resolver" vendor/
  printf '%s\n' \
    '#!/usr/bin/env bash' \
    'echo "progress: grading"; rc=0; echo d >> .git/runs' \
    '[ ! -s .say ] || { cat .say; rc=1; }' \
    '[ "$(git show :memory/map.txt)" = "$(git show :src/app.txt)" ] || { echo "'"$map_entry"'"; echo "    memory/map.txt is stale"; rc=1; }' \
    'echo "ok   test_other"' \
    'if [ "$rc" = 0 ]; then echo "pre-commit: map ok"; else echo "pre-commit: map FAILED (rc 1)"; fi' \
    'exit "$rc"' \
    > "$rg_kit/$rg_kit.sh"
  cat > "$mt/$hy" <<'EOF'
#!/usr/bin/env bash
echo "memory-hygiene: grading"; rc=0; echo h >> .git/runs
bad=$(git diff --cached --name-only -- memory | grep bad-name) && { echo "HYGIENE check 5 FAILED — recording-file names not matching:"; echo "$bad"; rc=1; }
[ "$(git show :memory/LIVE.md)" = "live $(git show :memory/map.txt)" ] || { echo "HYGIENE check 9 FAILED — generated build index differs:"; echo "memory/LIVE.md (stale)"; rc=1; }
echo "memory-hygiene: check 31: held"
exit "$rc"
EOF
  printf '%s\n' \
    'import sys' \
    'for path in ("memory/map.txt", "memory/made.txt"):' \
    '    open(path, "w", newline="\n").write(open("src/app.txt").read())' \
    'print("map: half written")' \
    'sys.exit(int(open(".map-rc").read()))' \
    > "$cm/gen_map.py"
  printf '%s\n' \
    'import subprocess, sys' \
    'print("build-index: slot filled")' \
    'if "status:" in open("memory/builds/tB/README.md").read():' \
    '    print("build-index: memory/builds/tB/README.md types a status its specs carry")' \
    '    sys.exit(1)' \
    'open("memory/LIVE.md", "w", newline="\n").write("live " + open("memory/map.txt").read())' \
    'if sys.argv[1] == "--write-staged":' \
    '    subprocess.run(["git", "add", "memory/LIVE.md"], check=True)' \
    > "$mt/gen_build_index.py"
  echo 'print(open(".switch").read().strip())' > "$pk/policy.py"
  echo on > .switch; echo 0 > .map-rc; : > .say; echo base > other.txt; echo "# tB" > memory/builds/tB/README.md
  echo v0 > src/app.txt; echo v0 > memory/map.txt; echo "live v0" > memory/LIVE.md
  git add -A; git commit -q --no-verify -m fixture
}
run_form_commit() { # <plain|all|paths> <path...> -> out, rc: one `git commit` of the paths in that form
  local form=$1; shift
  case $form in
    plain) git add -- "$@"; out=$(git commit -qm "$form" 2>&1); rc=$? ;;
    all) out=$(git commit -qam "$form" 2>&1); rc=$? ;;
    paths) git add -N -- "$@"; out=$(git commit -qm "$form" -- "$@" 2>&1); rc=$? ;;
  esac
}
check_reason_line() { # <entry text> <text> -> 0 when the line under that entry of `out`'s list holds the text
  grep -A1 -E "^  [0-9]+\. .*$1" <<< "$out" | tail -n 1 | grep -E '^     render NOT staged — ' | grep -qF -- "$2"
}

# AC1: three refusal lines of the two shapes, from two legs, among progress lines. The last four lines are the count
# and the three entries. Red with the list cut from the hook's exit.
init_refusal_repo one-list
printf '%s\n' "FAIL test_dossier_holds_no_prose" "    a.md:3 prose" "progress: next" "FAIL test_dossier_prose_carries_no_typed_count" "    a.md:9 3 files" > .say
echo x > memory/bad-name.md
run_form_commit plain .say memory/bad-name.md
want=("REFUSED — 3 fault(s)" "1. FAIL test_dossier_holds_no_prose · a.md:3 prose" "2. FAIL test_dossier_prose_carries_no_typed_count · a.md:9 3 files" "3. HYGIENE check 5 FAILED — recording-file names not matching: · memory/bad-name.md")
mapfile -t got < <(tail -n 4 <<< "$out"); r=$rc
for i in 0 1 2 3; do case ${got[i]:-} in *"${want[i]}"*) ;; *) r=0 ;; esac; done
ck "aSR-1 AC1 three faults of two legs are the hook's last lines, counted and numbered" "$r" 1
# /AC1

# TOOL-aSingleRefusal-4 AC6: the shapes of an entry, compared whole. A leg that prints no refusal line is listed by the
# runner's own line for it; an entry joins three lines and not the fourth, stops at a passing test's line, and is cut at
# 300 characters. Each red with its own branch of `add_refused_gate` cut.
init_refusal_repo entry-shapes; printf -v long 'x%.0s' {1..400}; long="FAIL test_long $long"
printf '%s\n' "pre-commit: other FAILED (rc 1)" "FAIL test_four" "    one" "    two" "    three" "    four" \
  "FAIL test_one" "    one" "ok   test_between" "$long" > .say
run_form_commit plain .say; mapfile -t got < <(tail -n 5 <<< "$out")
case ${got[0]:-} in *"REFUSED — 4 fault(s)"*) r=$rc ;; *) r=0 ;; esac; ck "aSR-4 AC6 four faults are counted" "$r" 1
names=("a leg with no refusal line is listed by the runner's line" "an entry joins three lines and not the fourth" \
  "a passing test's line ends an entry" "an entry is cut at 300 characters")
want=("other FAILED (rc 1)" "FAIL test_four · one · two · three" "FAIL test_one · one" "${long:0:300}")
for i in 0 1 2 3; do [ "${got[i+1]:-}" = "  $((i+1)). ${want[i]}" ]; ck "aSR-4 AC6 ${names[i]}" $? 0; done
# /AC6 shapes

# AC2, AC3: a stale map and index land in one try, both renders in HEAD and the status clean, in every form. A bad
# record added by name alone, given by path or under -a, is refused. Red with the add into `index.lock` cut, and with
# the hygiene leg, or the staged read, taken outside the handed index.
init_refusal_repo every-form; n=0
for form in plain all paths; do
  n=$((n+1)); echo "v$n" > src/app.txt; run_form_commit "$form" src/app.txt; r=$rc
  [ "$(git show HEAD:memory/map.txt)" = "v$n" ] && [ "$(git show HEAD:memory/made.txt)" = "v$n" ] && [ "$(git show HEAD:memory/LIVE.md)" = "live v$n" ] || r=1
  [ -z "$(git status --short)" ] || r=1
  ck "aSR-1 AC2 $form: a stale map and index land in one try, both inside the commit, and the status is clean" "$r" 0
done
echo x > memory/bad-name.md; run_form_commit paths memory/bad-name.md
case "$out" in *"HYGIENE check 5 FAILED"*) r=$rc ;; *) r=0 ;; esac
ck "aSR-1 AC3 a record under a bad name, given by path, is refused by check 5" "$r" 1
git reset -q; git add -N memory/bad-name.md; run_form_commit all
case "$out" in *"HYGIENE check 5 FAILED"*) r=$rc ;; *) r=0 ;; esac
ck "aSR-1 AC3 ...and under git commit -a, added and never committed, so is it" "$r" 1
# /AC2

# TOOL-aSingleRefusal-5 AC2, AC3: under the user's own GIT_INDEX_FILE a stale map is refused, not rendered, and the reason
# names the index git handed over. Both indexes, the map and HEAD stay as they were, and no `index.lock` is left behind.
# Red with the comparison cut from `write_commit_render`: plain by its second half, given paths by its first.
init_refusal_repo foreign-index; alt=$tmp/alt.index; at=$(git rev-parse HEAD)
for form in plain paths; do
  git reset -q --hard "$at"; git clean -qfd; cp .git/index "$alt"; echo v1 > src/app.txt; needle=next-index-
  [ "$form" = paths ] || { needle=alt.index; GIT_INDEX_FILE=$alt git add src/app.txt; }
  before=$(git ls-files -s; GIT_INDEX_FILE=$alt git ls-files -s)
  GIT_INDEX_FILE=$alt run_form_commit "$form" src/app.txt; r=$rc; check_reason_line "$map_entry" "$needle" || r=0
  [ "$(git ls-files -s; GIT_INDEX_FILE=$alt git ls-files -s)" = "$before" ] && [ "$(git rev-parse HEAD)" = "$at" ] || r=0
  [ "$(<memory/map.txt)" = v0 ] && [ ! -e memory/made.txt ] && [ ! -e .git/index.lock ] || r=0
  ck "aSR-5 $form: under a foreign index a stale map is refused by name, and neither index, the map nor HEAD moves" "$r" 1
done
# /aSR-5

# TOOL-aSingleRefusal-4 AC8: each leg runs once on a clean commit, and once more after a render. Red with the second
# grading of either leg made unconditional.
init_refusal_repo run-count; echo x > memory/note.md; run_form_commit plain memory/note.md
[ "$rc" = 0 ] && [ "$(tr -d '\n' < .git/runs)" = dh ]; ck "aSR-4 AC8 a clean commit runs each leg once" $? 0
rm .git/runs; echo v1 > src/app.txt; run_form_commit plain src/app.txt
[ "$rc" = 0 ] && [ "$(tr -d '\n' < .git/runs)" = ddhh ]; ck "aSR-4 AC8 a commit that renders the map and the index runs each twice" $? 0
# /AC8 runs

# AC4: each state in which a render does not happen refuses, its reason on the line under the stale check's entry, and
# nothing rendered is left staged or changed. Red with the reason dropped from the list, with the untracked listing
# read under the real index, and with the staged mode's reason read off its `render NOT staged` line alone.
# The states from plain-changed on are TOOL-aSingleRefusal-4 AC5: the first two red with the work tree's check skipped
# where the commit is given no paths, and each of the other five with its branch's reason replaced by another's.
init_refusal_repo declined; base=$(git rev-parse HEAD)
for state in switch changed staged exit readme plain-changed plain-new nothing no-map-renderer no-index-renderer no-python add-refused; do
  rm -f .git/index.lock.lock; git reset -q --hard "$base"; git clean -qfd; form=paths; entry=$map_entry; paths=(src/app.txt); gone=""
  echo v1 > src/app.txt
  case $state in
    switch) echo off > .switch; git commit -qm off --no-verify .switch; needle="memory.staged-render" ;;
    changed) echo x > other.txt; needle=other.txt ;;
    staged) echo x > fresh.txt; git add fresh.txt; needle=fresh.txt ;;
    exit) echo 1 > .map-rc; git commit -qm one --no-verify .map-rc; needle="exit 1: map: half written" ;;
    readme) needle="exit 1: build-index: memory/builds/tB/README.md types a status"
      printf 'status: OPEN\n' > memory/builds/tB/README.md ;;
    plain-changed) form=plain; echo x > other.txt; needle=other.txt ;;
    plain-new) form=plain; echo x > fresh.txt; needle=fresh.txt ;;
    nothing) echo 'print("map: nothing")' > "$cm/gen_map.py"; git commit -qm quiet --no-verify "$cm"; needle="the renderer moved nothing under memory/" ;;
    no-map-renderer) gone=$cm/gen_map.py; needle="no gen_map.py resolves" ;;
    no-index-renderer) gone=$mt/gen_build_index.py; needle="no gen_build_index.py resolves" ;;
    no-python) gone=vendor/${resolver##*/}; needle="no python launcher resolves" ;;
    add-refused) : > .git/index.lock.lock; needle="exit 128" ;;
  esac
  [ -z "$gone" ] || { git rm -q "$gone"; git commit -qm gone --no-verify; }
  case $state in
    readme|no-index-renderer) form=plain; entry="HYGIENE check 9 FAILED"; echo v0 > src/app.txt; echo stale > memory/LIVE.md; paths=(memory) ;;
    no-python) echo stale > memory/LIVE.md; paths+=(memory/LIVE.md) ;;
  esac
  run_form_commit "$form" "${paths[@]}"
  r=$rc; check_reason_line "$entry" "$needle" || r=0
  [ "$state" != no-python ] || check_reason_line "HYGIENE check 9 FAILED" "$needle" || r=0
  [ "$(<memory/map.txt)" = v0 ] && [ "$(git show :memory/map.txt)" = v0 ] && [ ! -e memory/made.txt ] || r=0
  ck "aSR-1 AC4 $state: refused, the reason under the stale check's entry, nothing rendered left behind" "$r" 1
done
# /AC4

# AC5: a refused commit given paths puts the rendered files back, removes the one the render created and names the
# bytes it put aside; the same commit without the fault then lands in one try. Red with the put-back cut.
init_refusal_repo put-back; echo v1 > src/app.txt; echo x > memory/bad-name.md
run_form_commit paths src/app.txt memory/bad-name.md; r=$rc
case "$out" in *"REFUSED — 1 fault(s)"*) ;; *) r=0 ;; esac
[ "$(cat memory/map.txt memory/LIVE.md)" = $'v0\nlive v0' ] && [ ! -e memory/made.txt ] || r=0
id=$(sed -n 's/.*the render out of memory\/LIVE.md; its bytes are kept as git blob //p' <<< "$out")
[ "$(git cat-file -p "$id" 2>/dev/null)" = "live v1" ] || r=0
ck "aSR-1 AC5 a refused commit given paths: one fault, the files as they were, the rendered bytes kept" "$r" 1
git rm -q -f --cached memory/bad-name.md; rm memory/bad-name.md; run_form_commit paths src/app.txt; r=$rc
[ "$(git show HEAD:memory/LIVE.md)" = "live v1" ] && [ -z "$(git status --short)" ] || r=1
ck "aSR-1 AC5 ...and without the fault it lands in one try" "$r" 0
# /AC5

# AC6: a renderer that rewrites one file, creates another and exits 1 leaves the status as it was, plain and given
# paths. Red with the put-back limited to the form given paths.
init_refusal_repo half-render; echo 1 > .map-rc; git commit -qam one --no-verify
for form in plain paths; do
  git reset -q --hard; git clean -qfd; echo v1 > src/app.txt; [ "$form" = paths ] || git add src/app.txt
  before=$(git status --short); run_form_commit "$form" src/app.txt; r=$rc
  case "$out" in *"map: half written"*) ;; *) r=0 ;; esac
  [ "$(git status --short)" = "$before" ] || r=0
  ck "aSR-1 AC6 $form: a renderer that fails halfway refuses and leaves the status as it was" "$r" 1
done
# /AC6

# AC8: the frozen-spec, cutoff-dates and lexicon blocks each refuse by name in the list, and exit 2 still lands with
# each block's line. Red with one block's refusal put back to a bare `rc=1`.
init_refusal_repo three-blocks; mkdir -p "$lx" "$bi" "${sp%/*}" "${dc%/*}"; echo 1 > .block-rc
for f in "$mt/$dj" "$mt/$rt" "$lx/$lx.py"; do echo 'raise SystemExit(int(open(".block-rc").read()))' > "$f"; done
echo a > "$sp"; echo a > "$dc"; git add -A; git commit -q --no-verify -m blocks
for ex in 1 2; do
  echo "$ex" > .block-rc; echo "$ex" >> "$sp"; echo "$ex" >> "$dc"; echo "x = $ex" > "$bi/zz-probe.py"
  run_form_commit plain .block-rc "$sp" "$dc" "$bi/zz-probe.py"
  if [ "$ex" = 1 ]; then
    r=$rc; for f in deviation_join ratchet lexicon; do case "$out" in *"  "[0-9]". $f refused"*) ;; *) r=0 ;; esac; done
    ck "aSR-1 AC8 three blocks exiting 1: the list names each" "$r" 1
  else
    r=$rc; [ "$(grep -c 'could not run (exit 2)' <<< "$out")" = 3 ] || r=1
    ck "aSR-1 AC8 three blocks exiting 2: the commit lands and prints each could-not-run line" "$r" 0
  fi
done
# /AC8

# TOOL-aSingleRefusal-3 AC1, AC2, AC3: the build index holds what the COMMIT holds, asked of the kit's own generator over
# one build with one prompt record. A record taken out with plain rm leaves the README, under -a and by path; a staged
# record the commit does not name is refused where the README names it, and does not refuse a commit whose README is right.
# AC1 and AC3 red with the two lines under GIT_ENV_LEAKS in tree_lib.py cut, AC2 with the hygiene leg's prefix cut.
# Each later arm starts from the state the one before it left, so the generator starts nine times (TOOL-aSingleRefusal-4
# S14): AC2 stages the record and the README that names it from the commit before, and AC3 takes that name out again.
# The join arm (TOOL-aSingleRefusal-4 AC10) stages the record of a Red-fix commit and commits another file by path: the
# commit's index holds no record, so J1 refuses. Red with the prefix and `with_hook_index` cut from the join's line.
# The last arm (TOOL-aSingleRefusal-5 AC2) commits a new record under a foreign index, with two more starts: the generator
# declines by name and moves nothing. Red with its guard's `rev-parse` back under `env`.
init_refusal_repo real-index
mt_src=$(cd "$repo_src" && git ls-files -- "*$mt/gen_build_index.py" | head -n 1)
( cd "$repo_src" && cp $(git ls-files -- ":(glob)${mt_src%/*}/*.py") "$tmp/real-index/$mt/" ) || exit 2  # split on purpose, as $rg_py is
. ./vendor/resolve-python.sh; py=$(resolve_python)
printf '%s\n' \
  '#!/usr/bin/env bash' \
  '. ./vendor/resolve-python.sh; py=$(resolve_python); cd "$(git rev-parse --show-toplevel)" || exit 2' \
  'out=$("$py" "${0%/*}/gen_build_index.py" --check --staged 2>&1) && { echo "memory-hygiene: held"; exit 0; }' \
  'echo "HYGIENE check 9 FAILED — generated build index differs:"; printf "%s\n" "$out"; exit 1' \
  > "$mt/$hy"
echo 'import sys; print({"memory.staged-render": "on", "tests.history-verdicts": "stored"}.get(sys.argv[2], ""))' > "$pk/policy.py"
tb=memory/builds/tOne; rec=$tb/prompts/2026-08-02-prompt-ARCH-tOne-1-brief.md
rm -r memory/builds memory/LIVE.md; mkdir -p "$tb/spec" "$tb/prompts" memory/project
printf '%s\n' MEMORY_ROOT=memory 'DISCIPLINES="arch"' 'FAMILIES="arch:ARCH"' > .memory-tree.conf
echo "# empty" > memory/project/stale-header-waiver.txt; echo "# notes" > memory/notes.md
printf '%s\n' '# ARCH-tOne-1 — a unit' '' '**Status:** INPROGRESS · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd' > "$tb/spec/2026-08-01-spec-tOne-1.md"
printf '%s\n' --- 'slug: tOne' 'node: a' 'opened: 2026-08-01' 'streams: arch' 'roster: ARCH' 'ids: ARCH-tOne-1' --- '' '# tOne' '' \
  '<!-- gen:build-index -->' '<!-- /gen:build-index -->' > "$tb/README.md"
printf '%s\n' '**Serves:** research ARCH-tOne-1' '' '# A brief' > "$rec"
git add -A; "$py" "$mt/gen_build_index.py" --write > /dev/null 2>&1; git add -A; git commit -q --no-verify -m real; base=$(git rev-parse HEAD)
git show "HEAD:$tb/README.md" | grep -qF "${rec##*/}" || { echo "FAIL the real-index fixture's README names no record, so its arms would pass over nothing"; fail=$((fail+1)); }
for form in all paths; do
  rm "$rec"; echo more >> memory/notes.md
  if [ "$form" = all ]; then run_form_commit all; else out=$(git commit -qm paths -- "$rec" memory/notes.md 2>&1); rc=$?; fi
  r=$rc; [ "$(git rev-parse HEAD)" != "$base" ] && ! git show "HEAD:$tb/README.md" | grep -qF "${rec##*/}" && [ -z "$(git status --short)" ] || r=1
  ck "aSR-3 AC1 $form: a record taken out with plain rm is in neither the commit nor its README, and the status is clean" "$r" 0
  [ "$form" = paths ] || git reset -q --hard "$base"
done
at=$(git rev-parse HEAD); git checkout -q "$base" -- "$rec" "$tb/README.md"; run_form_commit paths "$tb/README.md"; r=$rc
[ "$(git rev-parse HEAD)" = "$at" ] && check_reason_line "HYGIENE check 9 FAILED" "$rec" || r=0
ck "aSR-3 AC2 a README that names a staged record the commit leaves out is refused, the record named" "$r" 1
git show "$at:$tb/README.md" > "$tb/README.md"; echo "A line of prose." >> "$tb/README.md"; run_form_commit paths "$tb/README.md"; r=$rc
[ "$(git rev-parse HEAD)" != "$at" ] && [ "$(git status --short)" = "A  $rec" ] || r=1
ck "aSR-3 AC3 ...and beside the same staged record a commit whose README is right lands, the record still staged" "$r" 0
echo fix >> other.txt; git commit -q --no-verify -m "fix: other" -m "Red-fix: leg one" -- other.txt; at=$(git rev-parse HEAD)
"$py" "$mt/build_records.py" new red-fix --build tOne --unit ARCH-tOne-1 --leg "leg one" --red-line FAIL --commit HEAD > /dev/null 2>&1; git add memory
git diff --cached --name-only | grep -q red-fix || { echo "FAIL no red-fix record was staged, so the join arm would pass over nothing"; fail=$((fail+1)); }
echo next >> other.txt; run_form_commit paths other.txt; r=$rc
case "$out" in *"J1 · ${at:0:8} · leg one"*) [ "$(git rev-parse HEAD)" = "$at" ] || r=0 ;; *) r=0 ;; esac
ck "aSR-4 AC10 a staged red-fix record the commit leaves out does not answer the join, and the commit is refused by J1" "$r" 1
git reset -q --hard "$at"; cp .git/index "$alt"; mkdir -p "${rec%/*}"; git show "$base:$rec" > "$rec"; GIT_INDEX_FILE=$alt git add "$rec"
before=$(git ls-files -s; GIT_INDEX_FILE=$alt git ls-files -s; cat "$tb/README.md")
GIT_INDEX_FILE=$alt run_form_commit plain "$rec"; r=$rc; check_reason_line "HYGIENE check 9 FAILED" alt.index || r=0
[ "$(git ls-files -s; GIT_INDEX_FILE=$alt git ls-files -s; cat "$tb/README.md")" = "$before" ] && [ "$(git rev-parse HEAD)" = "$at" ] || r=0
ck "aSR-5 AC2 under a foreign index a stale build index is refused by name, and neither index, the README nor HEAD moves" "$r" 1
# /aSR-3
cd "$tmp" || exit 2

echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ]
