#!/usr/bin/env bash
# The reader CONTRACTS this repo's kits share, and the live readers that must obey each one. Four
# contracts live here now, which is why the leg is named in the plural:
#
#   1. MARKER-REGION well-formedness — the marker-region factory's three twins, Python, shell and
#      JavaScript, graded through the copies the kits carry, beside the generator's region writer. The
#      original contract, and the reason this harness exists.
#   2. The section-8 RESOLUTION MARK — two readers, one per kit, grading whether a fork is resolved.
#      Added when both were tightened from a first-line substring to a per-item shaped mark; they
#      cannot share code across a kit boundary, so AGREEMENT is proven instead.
#   3. The review-verdict vocabulary, below.
#   4. The SPEC SECTION HEADING - one reader and the twins no import can reach, each reading a section by
#      its title at any ordinal or by its tag; below.
#
#   bash <prefix>/memory-tree/marker-contract.test.sh    # "PASS (…cases × …readers)" + exit 0 = good
#
# THE FUNCTION IS NOW SHARED, AND THIS SUITE PROVES ITS THREE LANGUAGES AGREE (TOOL-dLinkedLibrary-18
# S8). The header used to say why there was no shared function: three readers were awk in the
# unattended kit and one was Python here, and a cross-kit edge is forbidden. The parity table of gov's
# lib dir made one legal: the factory's canonical copies live there, each kit carries its language's
# block inline, byte-identical, and that table reds a copy that drifts. So the deliverable is one
# contract in three languages, and AGREEMENT between them is what this file proves. It ships in the
# memory-tree kit and gov's lib dir ships to no adopter, so it reads no file of that dir: the Python
# twin through the `region_py` block `tree_lib.py` carries, the shell twin and the generated-region strip
# through the unattended kit's copies, and the JavaScript twin through the hooks kit's format guard, each
# kit found by the resolver below and each absence a loud SKIP. In gov the parity rows hold every copy
# byte-identical to its canonical, so this verdict is the canonical's.
#
# THE CASE TABLE BELOW IS THE CONTRACT. No reader restates it in prose; this file is where it lives.
# It was written after the readers DISAGREED in two places, both of them the Python side being
# permissive AND mutating: an indented marker and a marker carrying trailing whitespace were each
# accepted and then re-emitted bare, silently rewriting a line the author wrote. Two trailing spaces
# are a Markdown hard line break, so that input is authored, not pathological.
#
# THE FOURTH READER IS THE ONE THAT MATTERS. `splice()` in the unattended driver is the awk side's
# WRITING path — the copy whose absence, per its own comment, once destroyed data. A conformance test
# that covers three readers and skips it covers the wrong three.
#
# THE UNATTENDED KIT IS OPTIONAL, AND THIS LEG LIVES IN memory-tree. Both kit dirs are DERIVED from
# this script's own location, never spelled: a hardcoded `<prefix>/unattended` is wrong at every install
# prefix but the one it assumed, which is the class this repo gates repo-wide. When the sibling kit is
# absent the leg SKIPS LOUDLY and exits 0 — an adopter who installed memory-tree alone must not get a
# red bar for a kit they chose not to take, and a silent pass would claim coverage that never ran.
#
# This file deliberately does NOT define `fail() {`: check-arms.py discovers any tracked *.sh that
# does and demands a sibling test for it, and a test-for-the-test is not a thing this contract needs.
set -u
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
# ASK GIT for the repo-relative prefix; never subtract one path string from another. Under
# MSYS one directory has two spellings — `git rev-parse --show-toplevel` answers `C:/…` while
# `$(cd … && pwd)` answers `/c/…` — so the strip silently does not strip and the kit path comes
# out absolute in the wrong flavour. Measured here: every python case failed with
# ModuleNotFoundError while the awk cases passed, so 3 of 4 readers still "agreed".
KIT_MT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$(dirname "$0")" rev-parse --show-prefix)"; KIT_MT="${KIT_MT%/}"
PY=""
for c in "${GOV_PYTHON:-}" python3 python py; do
  [ -n "$c" ] || continue
  if "$c" -c "import sys" >/dev/null 2>&1; then PY=$c; break; fi
done
[ -n "$PY" ] || { echo "marker-contract: no usable python launcher"; exit 2; }
# TOOL-aRepatriatedFork-46: the unattended kit is a SIBLING, found through the resolver, which reads
# the install receipt before it probes beside this kit, rather than by typing its name after the
# prefix. A miss leaves both paths naming nothing, which is the announced skip below.
# The sibling-kit resolver (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test's parity
# table. A shell consumer runs it with the python it already resolved, so the receipt rung is
# read in Python and never parsed in bash. `resolve_kit_dir <python> <home> <anchor> <here>`
# prints the kit directory REPO-RELATIVE, or the resolver's named refusal on stderr and exits 1.
resolve_kit_dir() {
  local _rkd
  IFS= read -r -d '' _rkd <<'RKD' || :
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir
RKD
  "$1" -c "${_rkd%$'\n'}"'
import sys
try:
    d = resolve_kit_dir(*sys.argv[1:4])
except LookupError as e:
    sys.exit(str(e))
r = next((p for p in (d, *d.parents) if (p / ".git").exists()), d.anchor)
print(d.relative_to(r).as_posix())' "$2" "$3" "$4"
}
UNATTENDED_DIR=$(resolve_kit_dir "$PY" unattended unattended.sh "$ROOT/$KIT_MT" 2>/dev/null) || UNATTENDED_DIR=""
U="${UNATTENDED_DIR:-/nonexistent}/unattended.sh"
K="${UNATTENDED_DIR:-/nonexistent}/check-unattended.sh"
L="${UNATTENDED_DIR:-/nonexistent}/lib-unattended.sh"
# The JavaScript twin's home, the hooks kit's format guard, found the same way; absent, or with no
# `node`, its arm is one named SKIP line and the other twins are still graded.
HOOKS_DIR=$(resolve_kit_dir "$PY" hooks format-guard.js "$ROOT/$KIT_MT" 2>/dev/null) || HOOKS_DIR=""
FG="${HOOKS_DIR:-/nonexistent}/format-guard.js"
JS=1
if [ ! -f "$FG" ] || ! command -v node >/dev/null 2>&1; then
  JS=""
fi

st=0; ncase=0
O='<!-- gen:build-index -->'
C='<!-- /gen:build-index -->'

if [ ! -f "$U" ] || [ ! -f "$K" ]; then
  echo "marker-contract: SKIP — no unattended kit is installed beside this kit or in the install receipt,"
  echo "marker-contract: so the shell twin's copies do not exist here. The Python twin is covered by"
  echo "marker-contract: gen_build_index.py --selftest; this leg asserts AGREEMENT and needs both sides."
  exit 0
fi
[ -n "$JS" ] || echo "marker-contract: SKIP the JavaScript twin — no hooks kit's format-guard.js is installed beside this kit or in the install receipt, or no node is on PATH, so contract 1 grades the Python and shell twins alone"

T=$(mktemp -d) || exit 2
trap 'rm -rf "$T"' EXIT
# THE PYTHON TWIN, two ways: the kit's `read_region`, the factory block `tree_lib.py` carries, and the
# generator's `apply_region`, its thin caller of `set_region`. A verdict is theirs only when they agree.
cat > "$T/reader.py" <<PYR
import sys, os
sys.path.insert(0, os.path.join("$KIT_MT"))
import gen_build_index as G
import tree_lib as L
mode, path = sys.argv[1], sys.argv[2]
t = open(path, encoding="utf-8", newline="").read()
try:
    L.read_region(t, G.MARK_OPEN, G.MARK_CLOSE)
    read = "accept"
except L.RegionError:
    read = "refuse"
try:
    out = G.apply_region(t, G.MARK_OPEN + chr(10) + "X" + chr(10) + G.MARK_CLOSE, path)
    wrote = "accept"
except G.Problem:
    wrote = "refuse"
if mode == "verdict":
    print(read if read == wrote else "split(read_region %s, apply_region %s)" % (read, wrote))
elif wrote == "refuse":
    print("REFUSED")
else:
    # The MARKER LINES as rendered, so a caller can compare them against the input bytes. Counting
    # markers could not see a rewrite: a permissive reader that re-emits the bare marker still
    # renders exactly one, so the count is identical whether the author's line survived or not.
    for line in out.split(chr(10)):
        if line.strip() in (G.MARK_OPEN, G.MARK_CLOSE):
            print(repr(line))
PYR

# ---- the readers, each invoked as SHIPPED. The awk bodies are sliced out of the kit files at
# ---- run time rather than transcribed here, so an edit to the kit changes this test's verdict —
# ---- and a slice that fails to define its function is an ERROR, never a silent zero-reader pass.
slice() { sed -n "$2,$3p" "$1"; }
mk_awk() { # name · file · from · to  -> defines <name> in this shell from the SHIPPED bytes
  local n=$1 f=$2 a=$3 b=$4
  eval "$(slice "$f" "$a" "$b" | sed "1s/^[a-z_]*()/${n}()/")" 2>/dev/null
  declare -F "$n" >/dev/null || {
    echo "marker-contract: reader '$n' was not sliced out of $f lines $a-$b — the offsets no longer"
    echo "marker-contract: match the shipped function, so this leg would have tested nothing."
    exit 2
  }
}
# The shell twin's two functions in a kit copy of its `region_sh` block, each from its own line to the
# first line after it that closes its awk program, a DERIVED end rather than a counted one.
read_end_line() { awk -v s="${2:-0}" 'NR >= s && /"\$1"; }[[:space:]]*$/ {print NR; exit}' "$1"; }
read_start_line() { grep -n "^$2()" "$1" | head -1 | cut -d: -f1; }
mk_awk r_check  "$K" "$(read_start_line "$K" region)" "$(read_end_line "$K" "$(read_start_line "$K" region)")"
mk_awk r_unatt  "$U" "$(read_start_line "$U" region)" "$(read_end_line "$U" "$(read_start_line "$U" region)")"
mk_awk r_splice "$U" "$(read_start_line "$U" splice)" "$(read_end_line "$U" "$(read_start_line "$U" splice)")"

py_verdict() { "$PY" "$T/reader.py" verdict "$1"; }
# The JavaScript twin, the format guard's exported `readMarkerRegion`, required from the hooks kit.
read_js_verdict() { # file -> accept|refuse|error
  node -e 'const g = require(process.argv[1]); const t = require("fs").readFileSync(process.argv[2], "utf8")
const r = g.readMarkerRegion(t, process.argv[3], process.argv[4])
console.log(Array.isArray(r) ? "accept" : (r && r.error ? "refuse" : "error"))' "$ROOT/$FG" "$1" "$O" "$C" 2>/dev/null || echo error
}

# ONLY the readers' documented refusal code counts as a refusal. Mapping every nonzero status to
# `refuse` made a crash — an awk syntax error, a missing file, a reader that was never defined —
# indistinguishable from a correct rejection, so the suite would have gone green over a reader that
# could not run at all. Anything else reports `error`, which no `want` value matches.
verdict_awk() { # fn · file -> accept|refuse|error(N)
  "$1" "$2" "$O" "$C" >/dev/null 2>&1
  case $? in 0) echo accept ;; 3) echo refuse ;; *) echo "error($?)" ;; esac
}
verdict_splice() { # file -> accept|refuse|error(N)
  printf 'X\n' > "$T/payload"
  r_splice "$1" "$O" "$C" "$T/payload" >/dev/null 2>&1
  case $? in 0) echo accept ;; 3) echo refuse ;; *) echo "error($?)" ;; esac
}

case_run() { # name · want · file-content...
  local name=$1 want=$2; shift 2
  printf '%s\n' "$@" > "$T/case.md"
  ncase=$((ncase+1))
  local got
  for pair in "r_check:$(verdict_awk r_check "$T/case.md")" \
              "r_unatt:$(verdict_awk r_unatt "$T/case.md")" \
              "splice:$(verdict_splice "$T/case.md")" \
              "python:$(py_verdict "$T/case.md")" \
              ${JS:+"javascript:$(read_js_verdict "$T/case.md")"}; do
    got=${pair#*:}
    [ "$got" = "$want" ] || { echo "FAIL [$name] ${pair%%:*} said $got, contract says $want"; st=1; }
  done
}

#            name              want     the document
case_run "column-0"           accept  "head" "$O" "body" "$C" "tail"
case_run "trailing text"      refuse  "head" "$O x" "body" "$C" "tail"
case_run "trailing space"     refuse  "head" "$O  " "body" "$C" "tail"
case_run "trailing tab"       refuse  "head" "$(printf '%s\t' "$O")" "body" "$C" "tail"
case_run "close trailing ws"  refuse  "head" "$O" "body" "$C " "tail"
case_run "indented open"      refuse  "head" "   $O" "body" "$C" "tail"
case_run "indented close"     refuse  "head" "$O" "body" "   $C" "tail"
case_run "unpaired open"      refuse  "head" "$O" "body" "tail"
case_run "reversed pair"      refuse  "head" "$C" "body" "$O" "tail"
case_run "two pairs"          refuse  "head" "$O" "b" "$C" "$O" "b" "$C"

# ---- CR TOLERANCE, ASSERTED AT SOURCE. A CRLF fixture cannot test a CR guard here: this runtime
# ---- strips the CR before awk sees a byte, so all three awk readers answer identically whether
# ---- their `sub(/\r$/…)` is present or deleted — measured, the whole suite stayed green with all
# ---- three strips removed. An exit-status fixture would assert a property no runner on this host
# ---- can observe. So the rule is read out of the SHIPPED BYTES instead, which is platform-free.
ncase=$((ncase+1))
# PER READER, not per file. Each file holds more than one reader, so a `>=1` count over the whole
# file is satisfied by a SIBLING and cannot see one reader lose its strip — measured: deleting the
# strip from region() left the file-level count at 2 and this assertion green, which is the same
# false-control shape the fixture version had.
for r in "r_check $K region" "r_unatt $U region" "r_splice $U splice"; do
  set -- $r
  ln0=$(grep -n "^$3()" "$2" | cut -d: -f1)
  if ! sed -n "${ln0},$((ln0 + 12))p" "$2" | grep -q 'sub(/\\r\$/'; then
    echo "FAIL [CR tolerance @source] reader $1 in $2 carries no record-level CR strip"; st=1
  fi
done
# exactly ONE CR, both sides: awk's `sub(/\r$/,"")` removes one, and the Python predicate must too —
# `rstrip("\r")` would remove all of them, which is a divergence no fixture on this host can show.
# The second half is that the one predicate is the one every Python caller holds: a local copy passes the
# grep (TOOL-aTemperedLane-3 S7). The strip is read from the `region_py` block `tree_lib.py` carries, the
# factory's Python twin, and from nowhere else in that file, the block itself read by the factory's own
# `read_region`, its markers labelled (TOOL-dLinkedLibrary-18 S8).
{ "$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import gen_build_index as G, routed_commits as R, tree_lib as L
text = open(sys.argv[1] + "/tree_lib.py", encoding="utf-8").read().replace(chr(13) + chr(10), chr(10))
block = L.read_region(text, "# >>> region_py", "# <<< region_py", labelled=True)
strip = "line = line[:-1] if line.endswith(" + chr(34) + chr(92) + "r" + chr(34) + ") else line"
sys.exit(not (any(ln.strip() == strip for ln in block) and G.check_marker_line is R.check_marker_line is L.check_marker_line))' "$KIT_MT"; } || {
  echo "FAIL [CR tolerance @source] the Python marker predicate no longer strips exactly one CR, or gen_build_index, routed_commits and tree_lib do not share one check_marker_line"; st=1; }
# and the behavioural half, for the one reader whose CR handling this host CAN observe
printf 'head\r\n%s\r\nbody\r\n%s\r\ntail\r\n' "$O" "$C" > "$T/case.md"
[ "$(py_verdict "$T/case.md")" = accept ] || { echo "FAIL [one trailing CR] python rejected a CRLF document"; st=1; }

# ---- A BODY HOLDING A MARKER LINE (TOOL-dLinkedLibrary-52 AC24, TOOL-dLinkedLibrary-64 S13). `set_region`
# ---- refuses, naming the body line, a body line that begins with the open or the close marker: the marker,
# ---- labelled or not, and the MALFORMED shapes `<open>\t` and `<open>x`, the prefix `scan_pair` refuses, so
# ---- one write never leaves a pair no later read accepts; the region_py block `tree_lib.py` carries is the
# ---- factory's Python twin. RED with the body loop dropped from `set_region`, which writes the body whole,
# ---- and with its marker-only test, which writes the two malformed shapes.
ncase=$((ncase+1))
"$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import tree_lib as L
o, c = sys.argv[2], sys.argv[3]
text = chr(10).join(["head", o, "old", c, "tail", ""])
said = []
for body in (o + chr(10), "x" + chr(10) + c + " src=y" + chr(10), o + chr(9) + chr(10), o + "x" + chr(10)):
    try:
        L.set_region(text, o, c, body)
        said.append("written")
    except L.RegionError as e:
        said.append(e.rule if str(e).startswith("body line ") else "unnamed")
if said != ["body"] * 4:
    sys.exit("set_region said %r" % said)' "$KIT_MT" "$O" "$C" || {
  echo "FAIL [marker-bearing body] set_region wrote a body holding a marker or malformed marker line, or refused it without naming the body line"; st=1; }

# ---- THE DIRECT SPLICE (TOOL-dLightToll-3 AC6). `apply_region` writes a document holding each marker once, both
# ---- whole lines, without walking it, and calls `set_region` for anything else. Each row must give the bytes
# ---- `set_region` gives, or its refusal, and the four rows that can be spliced must not reach it, so this is
# ---- no comparison of `set_region` with itself. RED with the single-occurrence test dropped, which splices the
# ---- second pair and the second, malformed marker past. WHAT THIS DOES NOT CHECK: a marker family but this one.
ncase=$((ncase+1))
"$PY" -c 'import sys; sys.path.insert(0, sys.argv[1]); import gen_build_index as G, tree_lib as L
o, c, n, r = sys.argv[2], sys.argv[3], chr(10), chr(13)
rows = (("plain pair", n.join(["head", o, "old", c, "tail", ""]), "new" + n, "splice"),
        ("pair at the first line", n.join([o, "old", c, "tail"]), "new" + n, "splice"),
        ("empty region", n.join(["head", o, c, "tail", ""]), "new" + n, "splice"),
        ("empty body", n.join(["head", o, "old", c, ""]), "", "splice"),
        ("CR pair", (r + n).join(["head", o, "old", c, "tail", ""]), "new" + n, "write"),
        ("close on the last line", n.join(["head", o, "old", c]), "new" + n, "write"),
        ("marker in prose", n.join(["the " + o + " line", o, "old", c, ""]), "new" + n, "write"),
        ("body quoting a marker", n.join(["head", o, "old", c, ""]), "the " + o + " line" + n, "write"),
        ("body opening on a marker", n.join(["head", o, "old", c, ""]), o + " x" + n, "refuse"),
        ("second pair", n.join([o, "old", c, o, "old", c, ""]), "new" + n, "refuse"),
        ("second malformed marker", n.join([o, "old", c, o + " x", ""]), "new" + n, "refuse"),
        ("reversed pair", n.join([c, "old", o, ""]), "new" + n, "refuse"),
        ("no pair", n.join(["head", "tail", ""]), "new" + n, "refuse"))
bad, calls = [], []
real = G.set_region
def record_set_region(*args, **kw):
    calls.append(1)
    return real(*args, **kw)
G.set_region = record_set_region
for name, text, body, want in rows:
    calls.clear()
    try:
        wrote = G.apply_region(text, o + n + body + c, "case")
    except G.Problem:
        wrote = None
    try:
        held = L.set_region(text, o, c, body)
    except L.RegionError:
        held = None
    said = "splice" if not calls else "refuse" if wrote is None else "write"
    if wrote != held or said != want:
        bad.append("%s: %s, wanted %s, bytes %s" % (name, said, want, "equal" if wrote == held else "differ"))
sys.exit("; ".join(bad) or 0)' "$KIT_MT" "$O" "$C" || {
  echo "FAIL [direct splice] apply_region wrote other bytes than set_region, accepted what it refuses, or took the other path"; st=1; }

# ---- NO MUTATION. Counting markers cannot see a rewrite — a permissive reader re-emits exactly one
# ---- bare marker, so the count is identical whether the author's line survived or not. Compare the
# ---- rendered marker LINES against the input, on the documents a permissive reader would rewrite.
ncase=$((ncase+1))
for shape in "   $O" "$O  "; do
  printf '%s\n%s\nbody\n%s\ntail\n' "head" "$shape" "$C" > "$T/case.md"
  got=$("$PY" "$T/reader.py" lines "$T/case.md")
  [ "$got" = "REFUSED" ] || {
    echo "FAIL [no mutation] a marker line the author wrote as '$shape' was accepted and rendered as: $got"
    st=1
  }
done

# ---- THE FAMILY CASES (TOOL-dLinkedLibrary-18 S2, S8). A marker FAMILY is a lead, a name and a tail:
# ---- the gen family `<!-- gen:<name> -->` and its close. The Python twin's `scan_family` reads its spans
# ---- nesting by depth and refuses an orphan close, an unclosed open, a crossed pair, a close naming
# ---- another name and a marker carrying trailing text; the unattended library's GEN_REGION_AWK strips
# ---- the same family without refusing anything. Each row pins both: scan_family's verdict, and the
# ---- lines the strip leaves. On a well-formed document the two strips must leave the same lines; the
# ---- trailing-text row is the one difference the contract pins, content to the strip and refused by
# ---- scan_family. WHAT THIS DOES NOT CHECK: any family but gen, which `scan_family` takes as data.
GEN_AWK=$(tr -d '\r' < "$L" | sed -n "s/^GEN_REGION_AWK='\(.*\)'\$/\1/p" | head -1)
[ -n "$GEN_AWK" ] || { echo "FAIL [family] no GEN_REGION_AWK assignment was read out of $L, so every strip row would compare nothing"; st=1; }
FAMILY_PY='import sys, os
sys.path.insert(0, sys.argv[2])
import tree_lib as L
lines = open(sys.argv[1], encoding="utf-8", newline="").read().split(chr(10))[:-1]
try:
    spans = L.scan_family(chr(10).join(lines), [("<!-- gen:", "<!-- /gen:", " -->")])
except L.RegionError as e:
    print("refuse:%s" % e.rule)
    raise SystemExit(0)
held = {i for s in spans for i in range(s.open, s.close + 1)}
print("accept:%s %s" % (",".join("%s@%d" % (s.name, s.depth) for s in spans),
                        "|".join(ln for i, ln in enumerate(lines) if i not in held)))
'
check_family_case() { # name · want from scan_family · want from the strip · document lines...
  local name=$1 want_py=$2 want_awk=$3 got_py got_awk; shift 3
  printf '%s\n' "$@" > "$T/family.md"
  ncase=$((ncase+1))
  got_py=$("$PY" -c "$FAMILY_PY" "$T/family.md" "$KIT_MT" 2>&1 | tr -d '\r')
  got_awk=$(awk "$GEN_AWK" "$T/family.md" | tr -d '\r' | paste -sd '|' -)
  [ "${got_py%% *}" = "$want_py" ] || { echo "FAIL [family/$name] scan_family said ${got_py%% *}, contract says $want_py"; st=1; }
  [ "$got_awk" = "$want_awk" ] || { echo "FAIL [family/$name] GEN_REGION_AWK left [$got_awk], contract says [$want_awk]"; st=1; }
  case $got_py in accept:*) [ "${got_py#* }" = "$got_awk" ] || {
    echo "FAIL [family/$name] the two strips disagree on a well-formed document: scan_family [${got_py#* }], GEN_REGION_AWK [$got_awk]"; st=1; } ;; esac
}
#           name              scan_family                       the strip            the document
check_family_case "nested pair"     "accept:build-index@1,build-units@2" "head|tail" \
  "head" "<!-- gen:build-index -->" "idx" "<!-- gen:build-units -->" "| u |" "<!-- /gen:build-units -->" "idx" "<!-- /gen:build-index -->" "tail"
check_family_case "trailing text"   "refuse:malformed"  "head|<!-- gen:a --> x|body|tail" "head" "<!-- gen:a --> x" "body" "<!-- /gen:a -->" "tail"
check_family_case "orphan close"    "refuse:orphan"     "a|b" "a" "<!-- /gen:c -->" "b"
check_family_case "unclosed open"   "refuse:unclosed"   "a"   "a" "<!-- gen:x -->" "b"
check_family_case "crossed pair"    "refuse:crossed"    "a|z" "a" "<!-- gen:a -->" "<!-- gen:b -->" "<!-- /gen:a -->" "<!-- /gen:b -->" "z"
check_family_case "another name"    "refuse:mismatched" "a|z" "a" "<!-- gen:a -->" "<!-- /gen:b -->" "z"


# =============================================================================================
# CONTRACT 2 — THE SECTION-8 RESOLUTION MARK. Two readers, one per kit, and they cannot share code:
# `plan_state` is awk inside the unattended driver, the hygiene side is awk inside this kit's engine,
# and a cross-kit edge is the thing this harness exists to forbid. So AGREEMENT is proven.
#
# WHY THE TWO SIDES ARE DRIVEN DIFFERENTLY, which is the part a reader will not guess. Three
# obstacles, each measured rather than assumed:
#
#   1. NOT SLICEABLE. The hygiene predicate is inline inside one long single-quoted awk program with
#      no function boundary, so the mk_awk slicing used above has nothing to cut. The alternative was
#      lifting it into its own shell function first; that restructures a thousand-line program to make
#      a test convenient, so the hygiene side is driven through a FIXTURE REPO instead — the way this
#      kit's own sibling test already drives it.
#   2. DISJOINT POPULATIONS. The hygiene section-8 block runs ONLY under a terminal status; the
#      planning verb discards its own classification for exactly those statuses. So no single fixture
#      document can be graded by both, and each case is written TWICE — same section 8, different
#      status — which is why the table carries a per-reader verdict and not one shared answer.
#   3. ONE CUTOFF IS ONE-SIDED, THE OTHER IS SHARED. FORK_MARK_CUTOFF gates the hygiene side alone;
#      the planning verb is tightened unconditionally, because it grades only the specs of the build
#      currently running. A case may therefore legitimately get two different verdicts, and the
#      table says so per row. FORK_ITEM_CUTOFF (TOOL-dDerivedDocket-31) gates BOTH: the engine sources
#      it and the planning side reads the same line as TEXT through the unattended library, so every
#      planning row below receives the value that reader returns for the fixture conf, and the rows
#      dated past it are the per-F-item contract.
#
# THE TABLE IS THE CONTRACT. Neither reader restates it in prose.

# The planning reader, sliced out of the SHIPPED driver bytes like the three above it.
#
# THE END LINE IS DERIVED, NOT COUNTED. It was `start + 45`, and the function has since grown past
# that: the slice silently truncated the last seven lines, which are the ones that decide READY vs
# FORKED. A magic span over a live function is a fixture that stops covering what it names, and it
# reports nothing when it does - the same could-not-fail shape this contract exists to catch.
_ps_start=$(grep -n '^plan_state()' "$U" | cut -d: -f1)
_ps_end=$(awk -v s="$_ps_start" 'NR>s && /^}/ {print NR; exit}' "$U")
[ -n "$_ps_end" ] && [ "$_ps_end" -gt "$_ps_start" ] || { echo "FAIL cannot find the closing brace of plan_state in $U, so the sliced reader below would be graded against a fragment"; exit 1; }
mk_awk r_plan "$U" "$_ps_start" "$_ps_end"
# The planning side's cutoff reader and the second planning caller, both DERIVED from the install
# prefix like the driver above, the library `L` at the head of this file. The reader is sliced the same
# way, so the harness grades shipped bytes.
PO="${UNATTENDED_DIR:-/nonexistent}/check-pass-order.sh"
_rc_start=$(grep -n '^read_fork_cutoff()' "$L" | cut -d: -f1)
_rc_end=$(awk -v s="${_rc_start:-0}" 'NR>s && /^}/ {print NR; exit}' "$L")
[ -n "$_rc_start" ] && [ -n "$_rc_end" ] && [ "$_rc_end" -gt "$_rc_start" ] || { echo "FAIL cannot slice read_fork_cutoff out of $L, so every planning row below would be handed a cutoff nothing read"; exit 1; }
mk_awk r_cutoff "$L" "$_rc_start" "$_rc_end"

FT=$(mktemp -d) || exit 2
trap 'rm -rf "$T" "$FT"' EXIT
HYG="$ROOT/$KIT_MT/check-memory-hygiene.sh"
if [ ! -f "$HYG" ]; then
  echo "marker-contract: SKIP contract 2 — no hygiene engine at $HYG, so only one of its two readers exists"
else
( cd "$FT" || exit 2
  git init -q . >/dev/null 2>&1
  git config user.email t@t.test; git config user.name t; git config core.autocrlf false
  # The cutoff sits BELOW the fixture dates on purpose: these documents are the only place the
  # tightened hygiene reader can be exercised at all, because the real cutoff is deliberately set
  # ahead of every landed spec so nothing ratified goes retroactively red. FORK_ITEM_CUTOFF sits
  # BETWEEN the two fixture eras: the 2026-08-09 rows keep the section-wide reading, the 2026-09-20
  # rows are graded per F-item.
  # FORK_RECORD_CUTOFF (TOOL-dBoundRoles-11) sits past the 2026-09-20 F-item rows, whose agent marks carry
  # no record, so only the 2026-10-05 record rows are graded for one.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nFORK_MARK_CUTOFF="2026-08-01"\nFORK_ITEM_CUTOFF="2026-09-15"\nFORK_RECORD_CUTOFF="2026-10-01"\n' > .memory-tree.conf
  printf 'sentinel\n' > memory/HYGIENE.md 2>/dev/null || { mkdir -p memory && printf 'sentinel\n' > memory/HYGIENE.md; }
) >/dev/null 2>&1

# spec_doc <status> <the section 8 body>
spec_doc() {
  printf '# ARCH-tMark-1 — fixture\n\n**Status:** %s · rev-1 · 2026-08-09 · node a · Tier-2 · base 0123abcd\n\n## 1. Goal\n\nA goal.\n\n## 2. Scope (IN)\n\n- S1 something.\n\n## 3. Non-goals (OUT)\n\n- Nothing else.\n\n## 4. Design\n\nThe design.\n\n## 5. Production-readiness checklist\n\n- security: N/A.\n\n## 6. Acceptance criteria\n\n- AC1 When run, `check-memory-hygiene.sh` passes.\n\n## 7. Gates\n\n- memory hygiene.\n\n## 8. Open questions\n\n%s\n\n## 9. Revision log\n\n- rev-1 · 2026-08-09 · initial draft.\n\n## 10. Reuse audit\n\nNo existing seam fits.\n' "$1" "$2"
}

# Write every case into the fixture repo as a TERMINAL spec, one build folder each, then run the
# hygiene gate ONCE over the whole tree. N gate runs would cost N process startups to learn the same
# thing; the gate reports every file it faults, so one run answers every row.
mark_case_n=0
# AN ARRAY, because these names are MULTI-WORD. As a space-separated string with `set -- $MARK_NAMES`
# they word-split: ten cases became ~33 positional parameters, so case 1 reported as `none,`, case 2
# as `zero`, case 3 as `items`. Grading was unaffected - the fixture index drives it - so the
# misattribution surfaced only on the run where a row goes red, which is the one run the label has
# to be right on. It surfaced on exactly such a run: a real failure reported itself as `[mark/on]`.
MARK_NAMES=(); MARK_DATES=(); MARK_SLUGS=(); MARK_WANT_HYG=""; MARK_WANT_PLAN=""
# The FILENAME DATE is the fifth argument, 2026-08-09 by default, and BOTH copies carry it: the
# planning copy is named `<date>-plan-<n>.md` because `plan_state` reads the date from the basename,
# exactly as the engine does, and a dateless name would grade every row under the old reading.
mark_case() { # name · want_hygiene(red|silent) · want_plan(READY|FORKED) · section-8 body · [date]
  mark_case_n=$((mark_case_n+1))
  # the case number in two letters: a build slug holds no digit under the slug grammar (TOOL-dTotalRecall-5)
  local l=abcdefghijklmnopqrstuvwxyz d="${5:-2026-08-09}" slug
  slug="tMark${l:mark_case_n/26:1}${l:mark_case_n%26:1}"; mkdir -p "$FT/memory/builds/$slug/spec"
  spec_doc "CLOSED" "$4" > "$FT/memory/builds/$slug/spec/$d-spec-ARCH-$slug-1.md"
  spec_doc "SPECCED" "$4" > "$T/$d-plan-$mark_case_n.md"
  MARK_NAMES+=("$1"); MARK_DATES+=("$d"); MARK_SLUGS+=("$slug")
  MARK_WANT_HYG="$MARK_WANT_HYG $2"
  MARK_WANT_PLAN="$MARK_WANT_PLAN $3"
}

#          name                     hygiene   plan     the section 8 body
mark_case "none, zero items"        silent    READY    'none - no forks here.'
mark_case "marked on the open line" silent    READY    '- **F1 — a question?** RESOLVED (owner, 2026-08-09): picked.'
mark_case "marked on continuation"  silent    READY    '- **F1 — a question?** options.
  RESOLVED (agent, 2026-08-09, delegated): picked.'
mark_case "word, no attribution"    red       FORKED   '- **F1 — a question?** RESOLVED: informally, sometime.'
# THE PARKED GAP, PINNED AS A GAP RATHER THAN LEFT UNMENTIONED. A `none` opening line followed by an
# unresolved fork is NOT caught by either reader, and both say READY/silent. The per-item walk that
# would catch it was withdrawn on measurement: this corpus does not distinguish a FORK bullet from an
# OPTION bullet - of 287 section-8 bullets, 69 carry descriptive labels, and among those are both
# resolved forks and genuinely open ones - so a walk over-counts on real specs (it called a RESOLVED
# fork unresolved on a live tracked spec whose three option bullets each demanded a mark) and any
# label-shape discriminator under-counts instead, which is worse. Closing it needs section 8 to have
# a regular shape, which is a scope change and not a predicate change. TOOL-dDerivedDocket-31 IS that
# scope change, FORWARD-ONLY: this row stays a gap for a document dated before FORK_ITEM_CUTOFF, and
# its post-cutoff twin below reads red and FORKED.
mark_case "none line, later open"   silent    READY    'none - every fork below is RESOLVED in place.

- **F1 — answered?** yes.
  RESOLVED (owner, 2026-08-09): picked.

- **F2 — not answered?** still open, no mark.'
mark_case "first line denies it"    red       FORKED   'F1 below is NOT RESOLVED and needs the owner.

- **F1 — a question?** options, unmarked.'
mark_case "resolver off the set"    red       FORKED   '- **F1 — a question?** options.
  RESOLVED (builder, 2026-08-09): picked by a name the grammar does not admit.'
mark_case "fact-question, no mark"  red       FORKED   '- **FACT-QUESTION · F1 — does X hold?** a probe decides it.'
mark_case "fact-question + mark"    silent    READY    '- **FACT-QUESTION · F1 — does X hold?** a probe decides it.
  RESOLVED (agent, 2026-08-09, delegated): it holds.'
mark_case "hollow: no item, no none" red      FORKED   'This section says nothing at all in prose.'
# THE MARK WRAPS, which is this corpus's house style at its line width: fourteen tracked specs carry
# one, and every reader matched line-by-line missed all fourteen. It wraps INSIDE the parenthesis, so
# joining the section without squeezing whitespace leaves three spaces where the grammar wants one -
# the half of the fix that a naive join silently omits.
mark_case "mark wrapped at the paren" silent  READY    '- **F1 — a question?** options and a recommendation.
  RESOLVED (owner,
  2026-08-09): picked A.'
# AN EMPTY SECTION IS A REFUSAL in both readers - the build's own ratified fork. plan_state printed
# READY for it while the hygiene reader red it, and this is the one case that separates a resolved
# section from a hollow one, so it is the case the contract most needed and did not have. The
# neighbouring `hollow` row uses a PROSE line, which both readers already refuse.
mark_case "empty: no body at all"   red       FORKED   ''
# CASE AND WRAPPING GET THEIR OWN ROWS, because reverting either fix left this table green. The case
# alignment and the whitespace squeeze were both landed with no row that could see them, which is the
# could-not-fail shape this whole build is about - in the artifact whose job is proving the two
# readers agree.
#
# THE DENIAL ROW is the one that matters most: `/^none/` is an UNANCHORED prefix on a lowercased
# line, so a sentence saying the forks are NOT resolved read as a none-form and resolved the section.
# Aligning the readers on case aligned them on that. With items present the opening line no longer
# votes at all; only a conforming mark does.
mark_case "denial that starts with none" red   FORKED   'None of the forks below are resolved.

- **F1 — open?** nobody has signed this off.'
mark_case "none form in mixed case"     silent READY    'None - every fork below is RESOLVED in place.

- **F1 — answered?** yes.
  RESOLVED (owner, 2026-08-09): picked.'
mark_case "N/A in upper case, no items" silent READY    'N/A'

# ---- TOOL-dDerivedDocket-31 - THE F-ITEM ROWS, every one dated PAST the fixture FORK_ITEM_CUTOFF.
# ---- An F-item opens on a column-0 `- **F<n>` bullet or a `### F<n>` sub-head and spans every line
# ---- to the next one; each span needs its OWN mark. The hygiene side grades them at a terminal
# ---- status, and a Tier-2 section of any other shape through its shape arm; the planning side
# ---- grades the same bytes. The two defects the withdrawn per-item walk was measured on each get a
# ---- row: a wrapped mark (line-by-line matching) and option bullets (every bullet opening an item).
PD=2026-09-20
mark_case "item: F2 unmarked below a marked F1" red FORKED '- **F1 — answered?** options.
  RESOLVED (owner, 2026-08-09): picked.

- **F2 — not answered?** still open, no mark.' "$PD"
mark_case "item: both marked"              silent READY  '- **F1 — one?** RESOLVED (owner, 2026-08-09): a.
- **F2 — two?** RESOLVED (agent, 2026-08-09, delegated): b.' "$PD"
mark_case "item: mark only in backticks"   red    FORKED '- **F1 — one?** write `RESOLVED (owner, 2026-08-09): a` once decided.' "$PD"
mark_case "item: mark only in dquotes"     red    FORKED '- **F1 — one?** write "RESOLVED (owner, 2026-08-09): a" once decided.' "$PD"
mark_case "item: mark wrapped at the paren" silent READY '- **F1 — one?** options and a recommendation.
  RESOLVED (owner,
  2026-08-09): picked A.' "$PD"
mark_case "item: three options, one mark"  silent READY  '- **F1 — which way?** three ways.
- (a) the first way
- (b) the second way
- (c) the third way
  RESOLVED (owner, 2026-08-09): (a).' "$PD"
mark_case "item: none line, later open"    red    FORKED 'none - every fork below is RESOLVED in place.

- **F1 — answered?** yes.
  RESOLVED (owner, 2026-08-09): picked.

- **F2 — not answered?** still open, no mark.' "$PD"
mark_case "item: plain bullet before F1"   red    FORKED '- a note written as a bullet before any fork
- **F1 — one?** RESOLVED (owner, 2026-08-09): a.' "$PD"
mark_case "item: bullets and no F-item"    red    FORKED '- **Q — a question without a fork id?** RESOLVED (owner, 2026-08-09): a.' "$PD"
# ONE ROW PER ADMITTED SPELLING, each unmarked, so an engine admitting fewer either never opens the
# F-item (and the shape arm reds it instead of the mark arm) or opens it and still grades it.
mark_case "spelling: F1 bold, then the question" red FORKED '- **F1** — a question, unmarked.' "$PD"
mark_case "spelling: bold spans the question"    red FORKED '- **F1 — a question?** unmarked.' "$PD"
mark_case "spelling: a sub-head"                 red FORKED '### F1 — a question

options, unmarked.' "$PD"
mark_case "spelling: fact-question prefix"       red FORKED '- **FACT-QUESTION · F1 — does X hold?** a probe decides it, unmarked.' "$PD"
mark_case "item: none, zero items"          silent READY  'none - no forks here.' "$PD"

# ---- TOOL-dBoundRoles-11 - THE FORK RECORD ROWS, dated past FORK_RECORD_CUTOFF as well. An F-item an
# ---- `agent` mark resolves carries `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.<seg>` in
# ---- its span; both readers grade a missing record, a pick outside the options or not the first, and a
# ---- tag of another shape, and neither grades an `owner` mark. Not a row: a well-shaped tag the
# ---- registry lacks, which the hygiene side reds where the playbook kit is installed and the planning
# ---- side, reading no registry, never does; the hygiene suite's record arm grades that half.
RD=2026-10-05
mark_case "record: holds"                    silent READY  '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none' "$RD"
mark_case "record: one option"               silent READY  '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18' "$RD"
mark_case "record: wrapped across lines"     silent READY  '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a). options: (a) > (b) · pick:
  (a) · admitted-by: principle.p18' "$RD"
mark_case "record: pick outside its options" red    FORKED '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (c).
  options: (a) > (b) · pick: (c) · admitted-by: principle.p18' "$RD"
mark_case "record: pick not the first"       red    FORKED '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (b).
  options: (a) > (b) · pick: (b) · admitted-by: principle.p18' "$RD"
mark_case "record: absent, agent mark"       red    FORKED '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a).' "$RD"
mark_case "record: absent, owner mark"       silent READY  '- **F1 — which way?** RESOLVED (owner, 2026-10-05): (a).' "$RD"
mark_case "record: tag of another shape"     red    FORKED '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: practice.small' "$RD"
mark_case "record: only in backticks"        red    FORKED '- **F1 — which way?** RESOLVED (agent, 2026-10-05, delegated): (a).
  `options: (a) > (b) · pick: (a) · admitted-by: principle.p18`' "$RD"

( cd "$FT" && git add -A >/dev/null 2>&1 && git -c commit.gpgsign=false commit -q -m fx --no-verify ) >/dev/null 2>&1
hyg_out=$( cd "$FT" && bash "$HYG" 2>&1 )
# THE PLANNING SIDE'S CUTOFF, read from the SAME fixture conf through the reader the planning callers
# use. A row handed no cutoff would pass its post-cutoff case under the old reading, which is the
# defect the call-site count below guards in the shipped callers.
ITEM_CUT=$(r_cutoff "$FT/.memory-tree.conf")
ncase=$((ncase+1))
[ "$ITEM_CUT" = "2026-09-15" ] || { echo "FAIL [item/cutoff] the planning reader read [$ITEM_CUT] from the fixture conf, which declares 2026-09-15"; st=1; }
# ...and the fork record's, through the same reader given the key's name (TOOL-dBoundRoles-11).
REC_CUT=$(r_cutoff "$FT/.memory-tree.conf" FORK_RECORD_CUTOFF)
ncase=$((ncase+1))
[ "$REC_CUT" = "2026-10-01" ] || { echo "FAIL [record/cutoff] the planning reader read [$REC_CUT] for FORK_RECORD_CUTOFF from the fixture conf, which declares 2026-10-01"; st=1; }

i=0
for want_h in $MARK_WANT_HYG; do
  i=$((i+1))
  nm=${MARK_NAMES[i-1]}
  ncase=$((ncase+1))
  # Only the section-8 verdict is read. The scratch tree reds other checks on purpose and that noise
  # is ignored, exactly as this kit's sibling test documents — but the grep is anchored on the FILE
  # plus the section-8 reason, so an unrelated fault on the same file cannot forge a hit.
  if printf '%s\n' "$hyg_out" | grep -q "${MARK_SLUGS[i-1]}-1.md (terminal Status.*§8\|${MARK_SLUGS[i-1]}-1.md (terminal Status and a §8\|${MARK_SLUGS[i-1]}-1.md (§8 is not F-item shaped"; then got_h=red; else got_h=silent; fi
  [ "$got_h" = "$want_h" ] || { echo "FAIL [mark/$nm] hygiene said $got_h, contract says $want_h"; st=1; }
done

i=0
for want_p in $MARK_WANT_PLAN; do
  i=$((i+1))
  nm=${MARK_NAMES[i-1]}
  ncase=$((ncase+1))
  got_p=$(r_plan "$T/${MARK_DATES[i-1]}-plan-$i.md" "$ITEM_CUT" "" "$REC_CUT")
  [ "$got_p" = "$want_p" ] || { echo "FAIL [mark/$nm] plan_state said $got_p, contract says $want_p"; st=1; }
done

# THE THIRD READER (TOOL-dIndexedDesign-8 S7): `read_fork_items` of this kit's design_lib.py reads the same rows, every
# one dated at or after FORK_ITEM_CUTOFF, its verdict FORKED where an item carries no mark, or from FORK_RECORD_CUTOFF an
# agent mark and no record that holds. RED at the close by a reader that counts a quoted mark: `read_unquoted` returning
# its text whole.
"$PY" - "$KIT_MT" "$ITEM_CUT" "$REC_CUT" "$T" > "$T/fitems.out" <<'PYF' || true
import pathlib, re, sys
sys.path.insert(0, sys.argv[1])
from design_lib import read_fork_items
item_cut, rec_cut = sys.argv[2:4]
rows = [(int(m[2]), m[1], p) for p in pathlib.Path(sys.argv[4]).glob("*-plan-*.md")
        if (m := re.fullmatch(r"(\d{4}-\d{2}-\d{2})-plan-(\d+)\.md", p.name)) and m[1] >= item_cut]
for n, date, path in sorted(rows):
    items = read_fork_items(path.read_text(encoding="utf-8"))
    held = all(i["marks"] and (date < rec_cut or all(who != "agent" for who, _date in i["marks"])
                               or (i["record"] is not None and not i["record"]["fault"])) for i in items)
    print(n, "READY" if held else "FORKED")
PYF
_fi_n=0
while read -r _fi_row _fi_got; do
  _fi_n=$((_fi_n+1)); ncase=$((ncase+1))
  set -- $MARK_WANT_PLAN; shift $((_fi_row-1))
  [ "${_fi_got%$'\r'}" = "$1" ] || { echo "FAIL [mark/${MARK_NAMES[_fi_row-1]}] read_fork_items said $_fi_got, contract says $1"; st=1; }
done < "$T/fitems.out"
ncase=$((ncase+1)); _fi_owed=0
for _fi_d in "${MARK_DATES[@]}"; do [[ $_fi_d < $ITEM_CUT ]] || _fi_owed=$((_fi_owed+1)); done
[ "$_fi_n" -gt 0 ] && [ "$_fi_n" = "$_fi_owed" ] || { echo "FAIL [mark/fitems] read_fork_items graded $_fi_n row(s) of the $_fi_owed dated at or after $ITEM_CUT"; st=1; }

# THE FINDING NAMES THE FORK. A red row proves only that something about the section reddened; the
# per-item reading exists to say WHICH F-item is open, and the row above has a marked F1 beside it.
ncase=$((ncase+1))
printf '%s\n' "$hyg_out" | grep -F 'F-items carrying no conforming resolution mark in their own span' | grep -qE ': F2$' || {
  echo "FAIL [item/names-F2] the hygiene side did not name F2 as the open F-item below a marked F1"; st=1; }

# ---- BLANK AND ABSENT ARE THE DECLARED OFF STATE, in BOTH readers. Blank is the shipped adopter
# ---- default and the one value a date comparison gets wrong by default: every filename date sorts at
# ---- or after the empty string. So the post-cutoff F2 row is re-graded with the key blank and then
# ---- with it absent, and both readers must answer as they did before this cutoff existed.
_f2=$(printf '%s\n' "${MARK_NAMES[@]}" | grep -nxF 'item: F2 unmarked below a marked F1' | cut -d: -f1)
for _off in blank absent; do
  if [ "$_off" = blank ]; then _kv='FORK_ITEM_CUTOFF=""\n'; else _kv=''; fi
  printf "MEMORY_ROOT=memory\nDISCIPLINES=\"architecture\"\nFAMILIES=\"architecture:ARCH\"\nSPEC_FORMAT_CUTOFF=\"2026-07-15\"\nFORK_MARK_CUTOFF=\"2026-08-01\"\n$_kv" > "$FT/.memory-tree.conf"
  _cut=$(r_cutoff "$FT/.memory-tree.conf"); _crc=$?
  _ho=$( cd "$FT" && bash "$HYG" 2>&1 )
  ncase=$((ncase+1))
  [ "$_crc" = 0 ] && [ -z "$_cut" ] || { echo "FAIL [item/$_off] the planning reader returned rc=$_crc [$_cut] for a conf whose key is $_off"; st=1; }
  ncase=$((ncase+1))
  if printf '%s\n' "$_ho" | grep -q "${MARK_SLUGS[_f2-1]}-1.md (terminal Status.*§8\|${MARK_SLUGS[_f2-1]}-1.md (§8 is not F-item shaped"; then
    echo "FAIL [item/$_off] with FORK_ITEM_CUTOFF $_off the hygiene side still graded the post-cutoff F2 row per item"; st=1
  fi
  ncase=$((ncase+1))
  _p=$(r_plan "$T/$PD-plan-$_f2.md" "$_cut")
  [ "$_p" = READY ] || { echo "FAIL [item/$_off] with FORK_ITEM_CUTOFF $_off plan_state said $_p for the post-cutoff F2 row, and the section-wide reading says READY"; st=1; }
done

# THE CONTROL, and without it every row above could be passing for the wrong reason. The gate must
# have actually RUN over these fixtures: if the fixture repo were misbuilt, or the engine exited
# early, every case would read `silent` and the four rows wanting `silent` would pass while the six
# wanting `red` failed loudly — but a future edit that flipped all ten to `silent` would go green.
ncase=$((ncase+1))
printf '%s\n' "$hyg_out" | grep -q 'tMark' || {
  echo "FAIL [mark/control] the hygiene engine named no fixture at all, so contract 2 graded nothing"
  st=1
}
fi

# ---- EVERY PLANNING CALLER PASSES THE CUTOFF. A `plan_state` call handed one argument grades the
# ---- section as a whole, so it would plan READY on an unmarked F2 below a marked F1 while every row
# ---- above stayed green: the table grades the classifier, and this grades who calls it. Enumerated
# ---- by grep over the driver and the pass-order leg, comment lines dropped; the COUNT is printed and
# ---- a zero is a dead probe, never a clean one. TOOL-dBoundRoles-11 §8 F6: each also passes the fork
# ---- record's cutoff as its FOURTH argument, after the mode, `""`, `delegated` or `open`, so a caller
# ---- that forgot it would plan READY on a record check 12 reds.
_pcs=$(grep -nE 'plan_state "' "$U" "$PO" 2>/dev/null | grep -vE '^[^:]+:[0-9]+:[[:space:]]*#')
_pcs_n=$(printf '%s\n' "$_pcs" | grep -c . || true)
_pcs_bad=$(printf '%s\n' "$_pcs" | grep . | grep -vE 'plan_state "[^"]+" "\$FORK_CUTOFF" ("[^"]*"|[a-z]+) "\$FORK_RECORD_CUTOFF"' || true)
ncase=$((ncase+1))
if [ "${_pcs_n:-0}" -eq 0 ]; then
  echo "FAIL [item/callers] DEAD PROBE: no plan_state call site was found in $U or $PO, so no caller was graded"; st=1
elif [ -n "$_pcs_bad" ]; then
  echo "FAIL [item/callers] a plan_state call site does not pass FORK_CUTOFF second and FORK_RECORD_CUTOFF fourth:"; printf '%s\n' "$_pcs_bad"; st=1
else
  echo "marker-contract: $_pcs_n plan_state call site(s) in the driver and the pass-order leg, each passing both cutoffs"
fi

# ---- THE TWO READINGS OF ONE LINE, compared at TEST time. The engine SOURCES the conf; the planning
# ---- side re-parses it as text, because it must not execute a second kit's conf. The sanctioned form
# ---- of that re-parse is a compare against the authoritative read, so each spelling below goes to
# ---- both the sliced reader and a subshell `.` of the same file. Column-0 spellings must AGREE. A
# ---- spelling a shell accepts and the reader does not model must agree or REFUSE naming its line —
# ---- never come back blank, which is the declared OFF state and would silence the planning side alone.
CF="$T/cut.conf"
check_reader_pair() { # name · conf body · want (agree|refuse|refuse-value)
  printf '%s\n' "$2" > "$CF"
  local _t _trc _s
  _t=$(r_cutoff "$CF"); _trc=$?
  _s=$( . "$CF" >/dev/null 2>&1; printf '%s' "${FORK_ITEM_CUTOFF-}" )
  ncase=$((ncase+1))
  case "$3:$_trc" in
    agree:0) [ "$_t" = "$_s" ] || { echo "FAIL [reader/$1] text read [$_t], a sourced read [$_s]"; st=1; } ;;
    refuse:2) printf '%s' "$_t" | grep -qF 'in a spelling this text reader does not resolve' || { echo "FAIL [reader/$1] refused without naming the unresolved line: $_t"; st=1; } ;;
    refuse-value:2) printf '%s' "$_t" | grep -qF 'which is neither blank nor a zero-padded ISO date' || { echo "FAIL [reader/$1] refused a bad value without saying why: $_t"; st=1; } ;;
    *) echo "FAIL [reader/$1] wanted $3, the text reader returned rc=$_trc [$_t] and a sourced read gave [$_s]"; st=1 ;;
  esac
}
check_reader_pair "quoted, trailing comment" 'FORK_ITEM_CUTOFF="2026-09-15"  # note' agree
check_reader_pair "single-quoted"            "FORK_ITEM_CUTOFF='2026-09-15'" agree
check_reader_pair "repeated, last wins"      'FORK_ITEM_CUTOFF="2026-09-01"
FORK_ITEM_CUTOFF="2026-09-15"' agree
check_reader_pair "bare value"               'FORK_ITEM_CUTOFF=2026-09-15' agree
check_reader_pair "matched and empty"        'FORK_ITEM_CUTOFF=' agree
check_reader_pair "not a date"               'FORK_ITEM_CUTOFF=2026-09-15x' refuse-value
check_reader_pair "export prefix"            'export FORK_ITEM_CUTOFF="2026-09-15"' refuse
check_reader_pair "indented"                 '  FORK_ITEM_CUTOFF="2026-09-15"' refuse
check_reader_pair "inside a conditional"     'if true; then FORK_ITEM_CUTOFF="2026-09-15"; fi' refuse
# ...and the fork record's key, the reader given its name (TOOL-dBoundRoles-11): it reads that key and not
# the item key on the line above it, and agrees with a sourced read.
printf 'FORK_ITEM_CUTOFF="2026-09-15"\nFORK_RECORD_CUTOFF="2026-10-01"  # note\n' > "$CF"
_t=$(r_cutoff "$CF" FORK_RECORD_CUTOFF); _trc=$?
_s=$( . "$CF" >/dev/null 2>&1; printf '%s' "${FORK_RECORD_CUTOFF-}" )
ncase=$((ncase+1))
[ "$_trc" = 0 ] && [ "$_t" = "$_s" ] && [ "$_t" = 2026-10-01 ] \
  || { echo "FAIL [reader/record-key] the text reader returned rc=$_trc [$_t] for FORK_RECORD_CUTOFF, a sourced read [$_s]"; st=1; }


# =============================================================================================
# CONTRACT 3 - THE REVIEW-VERDICT VOCABULARY. Spelled independently in two kits with nothing pairing
# them: the unattended driver holds REVIEW_VERDICTS, the hygiene engine hardcodes the same three
# tokens in its own awk. A drift lets a run RECORD a verdict the hygiene gate then refuses, on an
# append-only record no verb can rewrite - the same cross-kit edge contract 2 exists to forbid, and
# the one the sibling grammar got and this pair did not.
#
# BOTH SIDES ARE READ AS DATA, never sourced, so this compares the shipped bytes rather than a copy.
ncase=$((ncase+1))
_cv_drv=$(sed -n 's/^REVIEW_VERDICTS="\(.*\)"$/\1/p' "$U" | head -1 | tr '|' '
' | sort)
_cv_hyg=$(grep -oE 'v != "[A-Z][A-Z ]*"' "$HYG" | sed 's/.*"\(.*\)"/\1/' | sort -u)
if [ -z "$_cv_drv" ] || [ -z "$_cv_hyg" ]; then
  echo "FAIL [verdict/read] one side of the verdict vocabulary read as EMPTY, so the comparison below would pass by comparing nothing: driver=[$_cv_drv] hygiene=[$_cv_hyg]"
  st=1
elif [ "$_cv_drv" != "$_cv_hyg" ]; then
  echo "FAIL [verdict/agree] the driver and the hygiene engine disagree on the closed verdict set, so a run can record a token the gate then refuses forever: driver=[$(echo $_cv_drv | tr '
' ' ')] hygiene=[$(echo $_cv_hyg | tr '
' ' ')]"
  st=1
fi


# =============================================================================================
# CONTRACT 4 - THE SPEC SECTION HEADING (TOOL-dIndexedDesign-9 S11). One rule: a section is `## <n>. <Title>` at any
# ordinal, whose value is never read, or `## [section.<seg>] <Title>` under that title's own tag; the first binds and a
# heading inside a fence is none. `design_lib.read_spec_section` holds it, and every reader that cannot import it, being
# another kit's, a slice of shipped bytes or awk inside the hygiene engine, spells its own title and tag pair. This table
# is where the rule is data. Each row is one heading with the tag it is, or `none`: the ten titles numbered as Tier-2
# numbers them, the five a Tier-1 spec numbers otherwise, the ten tagged, each of those again ending in the CR a CRLF
# spec carries (TOOL-dIndexedDesign-38 S24), and for each title the five headings that are none. Four sections are also
# read with a `## ` line quoted in a fence above their body, which ends none of them, and the Non-goals section under its
# numbered title's prefix alone, `## 3. Non-goals`, which every reader of its Edges block admits and which is none under a
# tag. Each reader is handed the row in the place of the section it reads, every other section standing numbered, and
# must see that section exactly where the row's tag is its own. WHAT THIS DOES NOT CHECK: a reader nobody added here,
# the prefix some numbered readers admit of another title, which no tracked spec spells, and the canon, which the hygiene
# suite arms.
SECT="$T/sect"; mkdir -p "$SECT"
RUNLOG_DIR=$(resolve_kit_dir "$PY" runlog model.py "$ROOT/$KIT_MT" 2>/dev/null) || RUNLOG_DIR=""
RECALL_DIR=$(resolve_kit_dir "$PY" memory-recall check-recall.py "$ROOT/$KIT_MT" 2>/dev/null) || RECALL_DIR=""
WORKFLOWS_DIR=$(resolve_kit_dir "$PY" workflows replay_scorer.py "$ROOT/$KIT_MT" 2>/dev/null) || WORKFLOWS_DIR=""
TOKENS="$KIT_MT/../check-spec-tokens.py"; [ -f "$TOKENS" ] || TOKENS=""   # gov's own checker, which no adopter receives
"$PY" - "$KIT_MT" "$SECT" "$RUNLOG_DIR" "$RECALL_DIR" "$UNATTENDED_DIR" "$WORKFLOWS_DIR" "$TOKENS" > "$SECT/said" 2>&1 <<'PYS' || st=1
import importlib.util, pathlib, sys
kit, out, runlog, recall, unattended, workflows, checker = sys.argv[1:8]
sys.dont_write_bytecode = True
sys.path.insert(0, kit)
import build_records, design_lib, reuse_entries, seen_red, tree_lib
TAGS = design_lib.SPEC_SECTION_TAGS
TITLES = list(TAGS)
FENCE = chr(96) * 3
bad, ran = [], 0


def load(folder, name):
    """A kit's module by path, or None with one SKIP line where that kit is not installed."""
    path = pathlib.Path(folder or "/nonexistent", name)
    if not path.is_file():
        print(f"marker-contract: SKIP the section readers of {name} - its kit is not installed beside this one")
        return None
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


# name, the title the row stands for, the heading lines, the tag it is or None
rows = [(f"numbered {t}", t, f"## {n}. {t}", TAGS[t]) for n, t in enumerate(TITLES, 1)]
rows += [(f"Tier-1 number {n}", t, f"## {n}. {t}", TAGS[t]) for n, t in (
    (5, "Acceptance criteria"), (6, "Gates"), (7, "Open questions"), (8, "Revision log"), (9, "Reuse audit"))]
rows += [(f"tagged {t}", t, f"## [{TAGS[t]}] {t}", TAGS[t]) for t in TITLES]
rows += [(f"ending in CR, {row}", t, heading + "\r", tag) for row, t, heading, tag in list(rows)]
for n, t in enumerate(TITLES, 1):
    other = TAGS[TITLES[n % len(TITLES)]]
    rows += [(f"another title's tag, {t}", t, f"## [{other}] {t}", None),
             (f"a tag beside an ordinal, {t}", t, f"## {n}. [{TAGS[t]}] {t}", None),
             (f"an unknown tag, {t}", t, f"## [section.nonsense] {t}", None),
             (f"indented, {t}", t, f"  ## [{TAGS[t]}] {t}", None),
             (f"fenced, {t}", t, f"{FENCE}\n## {n}. {t}\n{FENCE}", None)]
# RED with the fence test dropped from a section's end, and with `NON_GOALS_PREFIX` read as the whole title.
rows += [(f"a fenced heading above the body, {t}", t, f"## {TITLES.index(t) + 1}. {t}\n\n{FENCE}\n## Example heading\n{FENCE}", TAGS[t])
         for t in ("Scope (IN)", "Non-goals (OUT)", "Gates", "Revision log")]
rows += [(f"the prefix alone{cr and ', ending in CR'}", "Non-goals (OUT)", f"## 3. Non-goals{cr}", "section.non-goals") for cr in ("", "\r")]
rows += [("the prefix alone under the tag", "Non-goals (OUT)", "## [section.non-goals] Non-goals", None)]


def check(reader, name, heading, saw, want):
    global ran
    ran += 1
    if bool(saw) != want:
        bad.append(f"FAIL [section/{name}] {reader} {'read' if saw else 'did not read'} the section under "
                   f"{heading!r}, and the contract says {'it is that section' if want else 'it is no such section'}")


def build_spec(title, heading, body, status="SPECCED", bodies=None):
    """A ten-section spec, every heading numbered but `title`'s, which is `heading` over `body`."""
    held = {"Scope (IN)": "- **S1** - s. Observed by AC1.", "Open questions": "none", "Gates": "a gate",
            "Acceptance criteria": "- **AC1** - When `x` runs.", "Revision log": "- rev-2 · 2026-08-09 · §2 · s.",
            **(bodies or {}), title: body}
    parts = [f"{heading if t == title else f'## {n}. {t}'}\n\n{held.get(t, 'Text.')}\n" for n, t in enumerate(TITLES, 1)]
    return (f"# ARCH-tSect-1 - a spec\n\n**Status:** {status} · rev-2 · 2026-08-09 · node a · Tier-2 · base 0123abcd\n\n"
            + "\n".join(parts))


model, floor = load(runlog, "model.py"), load(recall, "check-recall.py")
keeps, scorer = load(unattended, "fix_keeps.py"), load(workflows, "replay_scorer.py")
tokens = load(str(pathlib.Path(checker).parent) if checker else "", pathlib.Path(checker or "check-spec-tokens.py").name)
MARK = "the body asked for"
readers = [("read_spec_section", t, lambda text, t=t: MARK in (design_lib.read_spec_section(text, TAGS[t]) or "")) for t in TITLES]
readers += [("design_lib.extract_gates", "Gates", lambda text: MARK in (design_lib.extract_gates(text) or "")),
            ("seen_red.extract_gates", "Gates", lambda text: MARK in (seen_red.extract_gates(text) or "")),
            ("read_seam_finding", "Reuse audit", reuse_entries.read_seam_finding),
            ("read_rev_log", "Revision log", lambda text: 7 in design_lib.read_rev_log(text)),
            ("read_spec_edges", "Non-goals (OUT)", lambda text: design_lib.read_spec_edges(text, "hands-off")),
            ("FOLD_LOG", "Revision log", lambda text: any(ln is not None and build_records.FOLD_LOG.match(ln)
                                                          for _n, ln in tree_lib.unfenced_lines(text)))]
if model:
    readers.append(("extract_open_questions", "Open questions", lambda text: MARK in model.extract_open_questions(text)))
if floor:
    readers.append(("S10_RE", "Reuse audit", lambda text: any(m["head"] for m in floor.S10_RE.finditer(text))))
for held, mod in (("check-spec-tokens.py", tokens), ("fix_keeps.py", keeps)):
    if mod:
        readers.append((f"{held} extract_acceptance", "Acceptance criteria",
                        lambda text, mod=mod: MARK in (mod.extract_acceptance(text) or "")))
bodies = {"Reuse audit": f"{MARK}: {reuse_entries.SEAM_FINDING}.", "Revision log": f"- rev-7 · 2026-08-09 · §2 · {MARK}.",
          "Non-goals (OUT)": f"{MARK}\n\n### Edges\n\n- **hands-off** `ARCH-tSect-9` - x"}
for name, title, heading, tag in rows:
    text = build_spec(title, heading, bodies.get(title, MARK))
    for reader, reads, saw in readers:
        if reads == title:
            check(reader, name, heading, saw(text), tag == TAGS[title])
if scorer:
    ran += 1
    if list(scorer.SPEC_TITLES) != list(TAGS.items()):
        bad.append(f"FAIL [section/table] replay_scorer.SPEC_TITLES is not design_lib.SPEC_SECTION_TAGS: {scorer.SPEC_TITLES!r}")

# The shell readers' documents, and what each must say. `plan_state` reads THIN where one of its three sections is unseen
# and FORKED where its Open questions is; `read_consumes_from` prints the edge's id or nothing; `check_chain_fold` joins
# the header's rev to its Revision log entry, or does not; and `print_owner_writes` prints the key its Scope names.
top = pathlib.Path(out)
PLAN = {"Scope (IN)": ("- s", "THIN"), "Acceptance criteria": ("- AC1", "THIN"), "Gates": ("a gate", "THIN"),
        "Open questions": ("- **F1** - q RESOLVED (owner, 2026-08-09): a", "FORKED")}
# The engine's: the finding each arm prints, planted in the body under the row's heading, and whether the finding means
# the arm SAW the section. A CLOSED spec, so the Open questions arm grades it. Goal, Design and Gates have no arm there.
HYG = {"Scope (IN)": ("- **S1** - s, observed by nothing.", "scope items naming neither", True),
       "Non-goals (OUT)": ("- n\n\n### Edges\n\n- **weird** x", "bullets whose head is neither", True),
       "Production-readiness checklist": ("- security", "missing declared READINESS_ROWS", True),
       "Acceptance criteria": ("- **AC1** - it works.", "acceptance bullets naming no backticked witness", True),
       "Open questions": ("- **F1 - q?** open.", "F-items carrying no conforming resolution mark", True),
       "Revision log": ("- rev-2 · 2026-08-09 · moved things.", "revision entries naming no section", True),
       "Reuse audit": ("no existing seam fits. Recall terms used: a b.", "§10 Reuse audit does not record", False)}
plan, edges, hyg, folds, keys = [], [], [], [], []
for folder in ("plan", "edges", "folds", "keys", "hyg/memory/builds/tSect/spec"):
    (top / folder).mkdir(parents=True, exist_ok=True)
for n, (name, title, heading, tag) in enumerate(rows, 1):
    want = tag == TAGS[title]
    if title in PLAN:
        body, unseen = PLAN[title]
        (top / f"plan/{n}.md").write_text(build_spec(title, heading, body), encoding="utf-8", newline="\n")
        plan.append(f"{n}|{'READY' if want else unseen}|{name}")
    if title == "Non-goals (OUT)":
        (top / f"edges/{n}.md").write_text(build_spec(title, heading, "- n\n\n### Edges\n\n- **consumes-from** `ARCH-tSect-9` - x"),
                                           encoding="utf-8", newline="\n")
        edges.append(f"{n}|{'ARCH-tSect-9' if want else ''}|{name}")
    for told, reads, body, seen, held in (("Revision log", "folds", "- rev-2 · 2026-08-09 · §2 · s.", "joined", folds),
                                          ("Scope (IN)", "keys", "- **S1** - sets `design.forks`.", "design.forks", keys)):
        if title == told:
            (top / f"{reads}/{n}.md").write_text(build_spec(title, heading, body), encoding="utf-8", newline="\n")
            held.append(f"{n}|{seen if want else ''}|{name}")
    if title in HYG:
        body, reason, shows = HYG[title]
        text = build_spec(title, heading, body, "CLOSED").replace("# ARCH-tSect-1 ", f"# ARCH-tSect-{n} ", 1)
        (top / f"hyg/memory/builds/tSect/spec/2026-08-09-spec-ARCH-tSect-{n}.md").write_text(text, encoding="utf-8", newline="\n")
        hyg.append(f"{n}|{'red' if want == shows else 'clean'}|{reason}|{name}")
for held, lines in (("plan", plan), ("edges", edges), ("folds", folds), ("keys", keys), ("hyg", hyg)):
    (top / f"{held}.rows").write_text("".join(line + "\n" for line in lines), encoding="utf-8", newline="\n")
print("\n".join(bad))
(top / "ran").write_text(f"{ran}\n", encoding="utf-8", newline="\n")
sys.exit(1 if bad else 0)
PYS
grep . "$SECT/said" || :
_sc_ran=$(cat "$SECT/ran" 2>/dev/null) || _sc_ran=""
if [ "${_sc_ran:-0}" -gt 0 ] 2>/dev/null; then ncase=$((ncase+_sc_ran)); else echo "FAIL [section/read] the Python readers graded no row, so contract 4 has no document to hand the shell ones"; st=1; fi

# The library's reader reads its slug class through a loader; this table's ids are one slug, so the class is that slug.
_cf_start=$(read_start_line "$L" read_consumes_from)
_cf_end=$(awk -v s="${_cf_start:-0}" 'NR>s && /^}/ {print NR; exit}' "$L")
mk_awk r_consumes "$L" "${_cf_start:-1}" "${_cf_end:-1}"
load_slug_class() { SLUG_CLASS=tSect; }
while IFS='|' read -r _sc_n _sc_want _sc_name; do
  ncase=$((ncase+1)); _sc_got=$(r_plan "$SECT/plan/$_sc_n.md" "")
  [ "$_sc_got" = "$_sc_want" ] || { echo "FAIL [section/$_sc_name] plan_state said $_sc_got, contract says $_sc_want"; st=1; }
done < "$SECT/plan.rows"
while IFS='|' read -r _sc_n _sc_want _sc_name; do
  ncase=$((ncase+1)); _sc_got=$(r_consumes "$SECT/edges/$_sc_n.md")
  [ "$_sc_got" = "$_sc_want" ] || { echo "FAIL [section/$_sc_name] read_consumes_from said [$_sc_got], contract says [$_sc_want]"; st=1; }
done < "$SECT/edges.rows"
# The driver's two readers of one section each. `check_chain_fold` is sliced whole, its spec handed by the array it reads
# and its fault line dropped. `print_owner_writes` is sliced to its awk program, since the rest of it asks git and the
# spec table. RED with the `[section...]` alternative dropped from either pattern.
_cf_start=$(read_start_line "$U" check_chain_fold)
_cf_end=$(awk -v s="${_cf_start:-0}" 'NR>s && /^}/ {print NR; exit}' "$U")
mk_awk r_fold "$U" "${_cf_start:-1}" "${_cf_end:-1}"
declare -A SPEC_PATH=()
check_chain_fault() { :; }
print_env_failure() { echo "marker-contract: $2"; exit 2; }
_cf_start=$(read_start_line "$U" print_owner_writes)
awk -v s="${_cf_start:-0}" 's && NR > s && /^}/ { exit } on { if (sub(/\047 \$_ow_kept\)$/, "")) { print; exit } print } s && NR > s && /< <\(awk \047$/ { on = 1 }' "$U" > "$SECT/keys.awk"
if ! grep -q 'inside = ' "$SECT/keys.awk"; then
  echo "marker-contract: the Scope reader's awk was not sliced out of print_owner_writes in $U, so this leg would have tested nothing."
  exit 2
fi
while IFS='|' read -r _sc_n _sc_want _sc_name; do
  ncase=$((ncase+1)); SPEC_PATH[u]="$SECT/folds/$_sc_n.md"; _sc_got=""
  if r_fold u 2; then _sc_got=joined; fi
  [ "$_sc_got" = "$_sc_want" ] || { echo "FAIL [section/$_sc_name] check_chain_fold said [$_sc_got], contract says [$_sc_want]"; st=1; }
done < "$SECT/folds.rows"
while IFS='|' read -r _sc_n _sc_want _sc_name; do
  ncase=$((ncase+1)); _sc_got=$(awk -f "$SECT/keys.awk" "$SECT/keys/$_sc_n.md" | cut -f2)
  [ "$_sc_got" = "$_sc_want" ] || { echo "FAIL [section/$_sc_name] print_owner_writes said [$_sc_got], contract says [$_sc_want]"; st=1; }
done < "$SECT/keys.rows"
# The engine reads one fixture repository once, SPEC_TAGS_CUTOFF blank: its section arms take both forms whatever the
# canon says, and only the finding each row plants is read back.
if [ ! -f "$ROOT/$KIT_MT/check-memory-hygiene.sh" ]; then
  echo "marker-contract: SKIP the hygiene engine's section arms - no engine beside this kit"
else
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_CUTOFF="2026-08-01"\nSPEC_WITNESS_CUTOFF="2026-08-01"\nSCOPE_JOIN_CUTOFF="2026-08-01"\nREV_SCOPE_CUTOFF="2026-08-01"\nFORK_ITEM_CUTOFF="2026-08-01"\nSPEC_EDGES_CUTOFF="2026-08-01"\nSPEC10_EVIDENCE_CUTOFF="2026-08-01"\nREADINESS_ROWS="zeta row"\nREADINESS_ROWS_CUTOFF="2026-08-01"\nSPEC_TAGS_CUTOFF=""\n' > "$SECT/hyg/.memory-tree.conf"
  printf 'sentinel\n' > "$SECT/hyg/memory/HYGIENE.md"
  ( cd "$SECT/hyg" && git init -q --template= . && git add -A && git -c user.email=t@t.test -c user.name=t commit -q -m fx --no-verify ) >/dev/null 2>&1
  ( cd "$SECT/hyg" && bash "$ROOT/$KIT_MT/check-memory-hygiene.sh" --only 12 ) > "$SECT/hyg.out" 2>&1
  while IFS='|' read -r _sc_n _sc_want _sc_why _sc_name; do
    ncase=$((ncase+1))
    if grep -F -- "-spec-ARCH-tSect-$_sc_n.md (" "$SECT/hyg.out" | grep -qF -- "$_sc_why"; then _sc_got=red; else _sc_got=clean; fi
    [ "$_sc_got" = "$_sc_want" ] || { echo "FAIL [section/$_sc_name] the hygiene engine said $_sc_got on '$_sc_why', contract says $_sc_want"; st=1; }
  done < "$SECT/hyg.rows"
fi


[ "$st" = 0 ] && echo "PASS ($ncase cases across 4 contracts, marker-region, section-8 mark with its F-item and fork-record cutoffs, review verdicts, and the spec section heading, held)"
exit $st
