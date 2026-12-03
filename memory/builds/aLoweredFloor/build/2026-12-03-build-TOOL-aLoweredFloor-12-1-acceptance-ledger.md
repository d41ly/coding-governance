# TOOL-aLoweredFloor-12 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-12
**Caused-by:** TOOL-aLoweredFloor-12

No merge bar, no self-test suite, no pass leg and no `py_reads.py --selftest` ran in this pass. The
criteria were observed on node a by probe scripts under the session scratchpad, over fixture
repositories made with `git init` and `git clone` under the user temp directory. The fixture bars were
the two kits' runners run in those clones, the spec's fixture bars. The `shell hygiene` leg's scanner
was refused by the role hook, so the `var-pipe` counts below come from a probe that applies the
scanner's `VAR_PIPE` pattern line by line, and the scanner's own run is owed to the close. The
rewritten suite sites and the fixtures that now copy `pass_legs.py` are `bash -n` clean; running them
is owed to the owner's slow-suite opt-in, which the owner left owed on 2026-12-03.

**Evidences:** TOOL-aLoweredFloor-12
- AC1 — `equivalence: 0 differing states` — the probe `eq12.sh` built `$E` with the runner kit of
  `ae2496c43` under `a/` and the unit's kit under `b/`, each beside its lib dir, proved `pp` with
  `--prove-paths` and `kid` and `kid2` with `--scope-prove` in kit `b`, planted `pn`'s proof row as arm
  N1 does, copied both records to kit `a`, and cloned `$E` twice. It printed one `same` line for each
  of the states cold, outside, script, sample, norow, stale and noreader [PINNED, the probe's output],
  `not plain` riding every state through the row `pn`. The compared output held the `GATE` lines, the
  `paths —` lines for `pn`, `pg` and `pp`, the `scope — orph runs: no parent row` line, the
  `GATE skip  kid  (scoped: big runs in this bar)` line, the dash key of `gx`, each executed leg's
  ledger key and the verdict record.
- AC2 — `no proof readr` — with kit `b`'s `derive_key_fields` spelling the reason `no proof readr`,
  the probe named the noreader state alone as differing, on the `paths — pp` and `paths — pn` lines,
  and printed `equivalence: 1 differing states` [PINNED, the probe's output].
- AC3 — `GATE reuse ga` — with kit `b`'s `derive_key_fields` keeping no argv word, the cold state
  differed on the key of `ga`, and the script state on `GATE ok    ga` against `GATE reuse ga`. Every
  state differed [DERIVED, the dash key of `gx` moved with it in each state].
- AC4 — `ga/\x1ffx/a.sh` — `derive_key_fields` called from `$E` over its manifest with the runner's
  inline resolver returned `ga/` and `fx/a.sh` joined by US as `ga`'s key spec, no absent or absolute
  word, an empty key spec for `u`, an empty scope for `kid2` and `!no parent row` for `orph`. It
  returned the parent's index for `kid` and the comma-joined paths for `pp` and `pn`.
- AC5 — `derive_key_fields` — over the built runner, the import grep and the `_ks_w` grep each print
  0, the `derive_key_fields` grep prints 6, and the `"$PYBIN"` grep prints 17, as at `ae2496c43`
  [PINNED, each grep's output].
- AC6 — `no proof was read` — with `pass_legs.py` removed from kit `b` and `GATE_REGEN_CHECK=0` on
  both clones, since kit.toml's regen check runs `pass_legs.py --check`, both bars of the cold state
  exited 0 GREEN. Kit `b` printed `run-gates: scope — no proof was read (No module named 'pass_legs'), so every scope_of leg runs`
  once [PINNED, a count of that line] and executed `kid` and `kid2`, and after the commit outside
  every guard it printed `GATE ok    ga` where kit `a` printed `GATE reuse ga`.
- AC7 — `no proof readr` — `scan_reason_literals`, lifted by `ast` out of the built `run_selftest`,
  run over the check's own argument returned no miss, reading the runner and `derive_key_fields`. Over
  a scratch copy of the kit whose `derive_key_fields` spells `no proof readr`, it returned that word.
  The `--selftest` run itself is owed to the close.
- AC8 — `var-pipe` — the probe counts 78 sites in the evidence suite and 165 in the canary suite
  after the rewrite, each at its registered row, from 91 and 167 at `ae2496c43` [PINNED, the probe's
  counts; 87 and 165 at `f2bdee7e`, and 78 and 165 at `d6688718`, by the same probe].
  `memory/project/spawn-idiom-sites.txt` is not touched. The scanner run is owed to the close.
- AC9 — `--shell-role --measure` — the counter's output, at `ae2496c43` from an extracted tree and at
  the built tree, each against its `shell-role` row [PINNED, the counter's output]:

  | path | at `ae2496c43` | built | row |
  |---|---|---|---|
  | `tools/run-gates/run-gates.sh` | 3972 | 3939 | 3802 |
  | `tools/run-gates/run-gates.test.sh` | 3369 | 3370 | 3254 |
  | `tools/run-gates/run-gates.evidence.test.sh` | 2972 | 2973 | 2480 |
  | `tools/gate-lint/fork-count.sh` | 348 | 348 | 344 |
  | `.githooks/pre-push.test.sh` | 2665 | 2666 | 2623 |

  The runner falls by 33 lines [DERIVED, 3972 less 3939] and stays above its row: what this build
  added and leaves is process control and the dirt rule, as the spec's section 4 states.
- AC10 — `KIT_RUN_GATES_VERSION=1.72` — the diff adds the one version line, 1.71 to 1.72 [DERIVED,
  one minor step], the README marker reads the same, and the README names `derive_key_fields` 4 times
  [PINNED, the grep's count].

## The fixtures S5 changed

`ru_repo` in the evidence suite, `build_sb_kit` in the same suite, whose AC6 arm reads a guarded
leg's union listing, and the lineage fixture of `.githooks/pre-push.test.sh`, whose fix push reuses
the guarded `pa`. Each copies `pass_legs.py` beside the runner. The two fixtures inside a repository
also write a `.gitignore` naming `__pycache__/`, since the bar now imports the module on every run and
its bytecode would make the tree dirty where `PYTHONDONTWRITEBYTECODE` is unset.

## What the close owes

The widened selftest check, observed RED on `no proof readr` planted in `derive_key_fields` and GREEN
restored by a direct `--selftest` run; the `shell hygiene` scanner run alone over the two suites; the
evidence, canary and pre-push suites, slow, on the owner's opt-in, the first run of the rewritten
sites and of the fixtures above; and the bar. The `portability` leg stays red on the five rows of
the table until the main loop widens them on the owner's approval.

## The probe

`eq12.sh`, run as `bash eq12.sh <worktree> ae2496c43 <plant>` with the plant `none` for AC1, `reason`
for AC2, `argv` for AC3 and `nomod` for AC6.

```bash
#!/usr/bin/env bash
# eq12.sh <worktree> <P sha> [plant] — TOOL-aLoweredFloor-12 AC1 to AC3 and AC6: the equivalence probe.
# Two kits in one committed fixture tree: the runner kit of P under a/, the unit's kit under b/. The
# tree is cloned to EA and EB; each runner runs in its own clone with the same command and environment,
# over the same states, and its GATE lines, its paths/scope stderr lines, each leg's ledger key and its
# verdict record are diffed, masked for the run id, durations and clocks.
# plant: none (AC1) · reason (AC2: `no proof reader` spelled `no proof readr` in kit b) · argv (AC3: kit
# b leaves the argv file words out) · nomod (AC6: pass_legs.py removed from kit b).
set -u
WT=$1; P=$2; PLANT=${3:-none}
T=$(cygpath -u "$TEMP")/e12$PLANT; E=$T/E; EA=$T/EA; EB=$T/EB; M=$T/m.json
rm -rf "$T"; mkdir -p "$E/a" "$E/b" "$T/out"
export GIT_AUTHOR_NAME=eq GIT_AUTHOR_EMAIL=eq@test.invalid GIT_COMMITTER_NAME=eq GIT_COMMITTER_EMAIL=eq@test.invalid
export GIT_AUTHOR_DATE='2026-12-03T12:00:00Z' GIT_COMMITTER_DATE='2026-12-03T12:00:00Z'
git -C "$WT" archive "$P" tools/run-gates tools/lib | tar -x -C "$E/a" --strip-components=1
cp -r "$WT/tools/run-gates" "$WT/tools/lib" "$E/b/"
find "$E" -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
for k in a b; do rm -f "$E/$k/run-gates/scope-proof.txt" "$E/$k/run-gates/paths-proof.txt"; done
case $PLANT in
  reason) python - "$E/b/run-gates/pass_legs.py" <<'PY'
import sys; p = sys.argv[1]; t = open(p, encoding="utf-8").read()
assert t.count('(False, "no proof reader")') == 1
open(p, "w", encoding="utf-8", newline="").write(t.replace('(False, "no proof reader")', '(False, "no proof readr")'))
PY
  ;;
  argv) python - "$E/b/run-gates/pass_legs.py" <<'PY'
import sys; p = sys.argv[1]; t = open(p, encoding="utf-8").read()
old = 'words = [resolve(a, troot) for a in l["argv"]] if src else []'
assert t.count(old) == 1
open(p, "w", encoding="utf-8", newline="").write(t.replace(old, 'words = []'))
PY
  ;;
esac
cd "$E" || exit 2
mkdir -p fx ga gb gc gp
printf '#!/usr/bin/env bash\necho a\nexit 0\n' > fx/a.sh
printf '#!/usr/bin/env bash\nexit 0\n' > 'fx/x#y.sh'
printf '#!/usr/bin/env bash\nexit 0\n' > fx/u.sh
printf '#!/usr/bin/env bash\nexit 0\n' > fx/g.sh
printf 'import sys\ntext = open("gp/f").read()\nsys.exit(1 if "broken" in text else 0)\n' > fx/pp.py
printf '#!/usr/bin/env bash\nrc=0\nfor f in bad/*; do [ -e "$f" ] && { echo "ROW ${f##*/}"; rc=1; }; done\nexit $rc\n' > fx/big.sh
printf '#!/usr/bin/env bash\n[ -e bad/one ] && { echo "ROW one"; exit 1; }\nexit 0\n' > fx/kid.sh
echo x > ga/f; echo y > gb/f; echo z > gc/f; echo fine > gp/f; echo o > other
printf '__pycache__/\n' > .gitignore
cat > "$M" <<'JSON'
[
  {"name": "ga", "argv": ["bash", "fx/a.sh", "fx/absent.txt", "/abs/word"], "guard": ["ga/"]},
  {"name": "gx", "argv": ["bash", "fx/x#y.sh"], "guard": ["gb/"]},
  {"name": "u", "argv": ["bash", "fx/u.sh"]},
  {"name": "pp", "argv": ["python", "fx/pp.py"], "ceiling": 60, "reads": {"paths": ["fx/pp.py", "gp/"]}},
  {"name": "pn", "argv": ["python", "fx/pp.py"], "ceiling": 60, "reads": {"paths": ["fx/pp.py", "g p/"]}},
  {"name": "pg", "argv": ["bash", "fx/g.sh"], "guard": ["gc/"], "reads": {"paths": ["gp/"]}},
  {"name": "big", "argv": ["bash", "fx/big.sh"], "ceiling": 60},
  {"name": "kid", "argv": ["bash", "fx/kid.sh"], "scope_of": "big", "ceiling": 60},
  {"name": "kid2", "argv": ["bash", "fx/kid.sh"], "scope_of": "kid", "ceiling": 60},
  {"name": "orph", "argv": ["bash", "fx/u.sh"], "scope_of": "nobody"}
]
JSON
CASE='{"name": "one", "subject": "case", "plant": {"bad/one": "x"}, "expect": ["ROW one"]}'
for k in a b; do
  cp "$M" "$k/gate-legs.json"
  printf '{"kid": {"rows": "^ROW ", "cases": [%s]}, "kid2": {"rows": "^ROW ", "cases": [%s]}}\n' "$CASE" "$CASE" > "$k/run-gates/scope-cases.json"
done
git init -q --template= -b main . && git config core.autocrlf false && git add -A && git commit -qm fixture || exit 2
# The proofs, by the unit's kit's own verbs, then copied so both kits carry byte-identical records.
env -u GATE_LEGS GOV_NODE=f python b/run-gates/py_reads.py --prove-paths pp > "$T/out/prove-pp" 2>&1
env -u GATE_LEGS GOV_NODE=f python b/run-gates/pass_legs.py --scope-prove kid > "$T/out/prove-kid" 2>&1
env -u GATE_LEGS GOV_NODE=f python b/run-gates/pass_legs.py --scope-prove kid2 > "$T/out/prove-kid2" 2>&1
grep -h 'PROVEN\|REFUSED' "$T/out"/prove-* | tr -d '\r'
# Unit 10's `not plain` state: pn's proof row planted by the module's own functions, as its arm N1 does.
python - b/run-gates gate-legs.json <<'PY'
import json, sys
sys.path.insert(0, sys.argv[1])
import py_reads as m
row = next(r for r in json.load(open("b/" + sys.argv[2], encoding="utf-8")) if r["name"] == "pn")
rec = m.read_paths_record(sys.argv[1])
rec["pn"] = ["pn", m.derive_paths_digest(row, ["fx/pp.py"], "."), "fx/pp.py", "1", "f", "2026-12-03"]
m.write_paths_record(rec, sys.argv[1])
PY
python b/run-gates/py_reads.py --paths-check 2>&1 | tr -d '\r'
cp b/run-gates/paths-proof.txt b/run-gates/scope-proof.txt a/run-gates/
[ "$PLANT" = nomod ] && rm -f b/run-gates/pass_legs.py
git add -A && git commit -qm proofs
EMPTY=$(git hash-object -w -t tree /dev/null)
git clone -q "$E" "$EA" && git clone -q "$E" "$EB" || exit 2
for c in "$EA" "$EB"; do git -C "$c" config core.autocrlf false; git -C "$c" hash-object -w -t tree /dev/null >/dev/null; done

# run_state <state> [env words] — one bar in each clone, its compared output under out/<state>.<a|b>.
run_state() {
  local st=$1 k c gd run; shift
  for k in a b; do
    c=$EA; [ "$k" = b ] && c=$EB
    ( cd "$c" && env -u GATE_FULL -u GATE_REUSE -u GATE_REUSE_PUSH -u GATE_REUSE_LINEAGE -u GATE_REUSE_DAY \
        GATE_LEGS="$M" GATE_TURNSTILE=0 GATE_JOBS=2 GATE_REUSE_SAMPLE=0 GATE_BASE="$EMPTY" "$@" \
        bash "$k/run-gates/run-gates.sh" > "$T/out/$st.$k.stdout" 2> "$T/out/$st.$k.stderr"; echo "rc $?" > "$T/out/$st.$k.rc" )
    gd=$c/.git; run=""; IFS= read -r run < "$gd/gate-run/current" 2>/dev/null
    {
      cat "$T/out/$st.$k.rc"
      tr -d '\r' < "$T/out/$st.$k.stdout" | grep '^GATE '
      tr -d '\r' < "$T/out/$st.$k.stderr" | grep -E '^run-gates: (paths|scope) — '
      for f in "$gd/gate-run/$run"/[0-9]*.leg; do [ -f "$f" ] && awk -F'\t' '{ print "key " $1 " " $7 }' "$f"; done | sort
      [ -f "$gd/gate-run/$run/verdict" ] && sed 's/^/verdict /' "$gd/gate-run/$run/verdict"
    } | sed -E "s/$run/RUNID/g; s/[0-9]+(\.[0-9]+)?s\b/Ns/g; s/[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]+Z?/CLOCK/g" \
      | sed -E 's/^(verdict (started|ended|wall|seconds|elapsed|at|run|stamp)[^\t]*)\t.*/\1\tMASKED/' > "$T/out/$st.$k"
  done
  if cmp -s "$T/out/$st.a" "$T/out/$st.b"; then echo "same $st"; else echo "differ $st"; diff "$T/out/$st.a" "$T/out/$st.b" | sed 's/^/    /'; DIFFER=$((DIFFER+1)); fi
}
both() { local c; for c in "$EA" "$EB"; do ( cd "$c" && eval "$1" && git add -A && git commit -qm "$2" ) >/dev/null 2>&1; done; }
DIFFER=0
# kit.toml declares a regen check run through pass_legs.py, which refuses the bar where the module is gone.
[ "$PLANT" = nomod ] && export GATE_REGEN_CHECK=0
run_state cold
both 'echo o2 > other' other;                       run_state outside GATE_REUSE=1
both 'echo "# more" >> fx/a.sh' 'ga script';         run_state script GATE_REUSE=1
run_state sample GATE_REUSE=1 GATE_REUSE_SAMPLE=1
both 'for k in a b; do printf "# emptied\n" > $k/run-gates/paths-proof.txt; done' 'record emptied'; run_state norow GATE_REUSE=1
both 'git checkout -q HEAD~1 -- a/run-gates/paths-proof.txt b/run-gates/paths-proof.txt; echo "# edit" >> fx/pp.py' 'pp edited'; run_state stale GATE_REUSE=1
both 'rm -f a/run-gates/py_reads.py b/run-gates/py_reads.py' 'no py_reads'; run_state noreader GATE_REUSE=1
echo "equivalence: $DIFFER differing states"
```
