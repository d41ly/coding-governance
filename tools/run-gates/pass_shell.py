#!/usr/bin/env python3
"""pass_shell.py — the shell-role and spawn-idiom scans, read for ONE pass's own shell files. TOOL-dEarlyRed-1.

    python <this kit>/pass_shell.py --base <rev> [--verdict-exit]

Run from inside the repository; it works from the root. `pass-legs.sh` calls it once per run, after
its runner and whether or not a leg was declared, so a pass that grows a shell file past its
shell-role row, or adds a spawn idiom past its registry count, reds at the pass and not at the bar.

1. THE TOUCHED SET (`read_touched_shell`). `git diff --name-only --diff-filter=d <base> HEAD`, each
   path kept when its name ends `.sh` or its basename holds no dot. A deleted file is not in the set.
   An empty set is one NOTE line and exit 0.
2. THE ROWS (`read_scan_rows`). The manifest `pass_legs.read_declared_runner()` names, else
   `pass_legs.LEGS_BESIDE`, and NEVER `GATE_LEGS`: under the pass-leg runner that is the filtered list,
   which carries neither row. A row is found by its argv, the word after the `sh_hygiene.py` word being
   `--shell-role` or `--spawn-idioms`, never by its name. A mode with no row is a NOTE, unarmed.
3. THE RUN (`run_scan`). The row's own argv, `{prefix}` resolved against the tool root, its first word
   this interpreter (the manifest's `python3` may be the Microsoft Store stub), run ONCE in the root
   under the row's `ceiling`. No path is added, so the bar's own files are scanned and its counts are
   these: a function a touched file takes from an untouched library counts (TOOL-aLeashedReaper-2).
4. THE FILTER. A finding is a line two spaces in under the scanner's `sh-hygiene: <n> ... finding(s).`
   header, and is kept when a touched path stands anywhere in it as a whole path. Each kept one prints
   `pass-legs: FINDING shell: <leg name>: <finding>`, the scanner's own words and figures, then one
   `pass-legs: remedy:` line picked by the finding's kind (`derive_remedy`): a shrink or a gone site
   is told to lower or delete its row, and only growth or an undeclared site is named the widen door
   of the ledger the row grades. The others are one `pass-legs: NOTE shell scan` line, their number and
   the first of them, which moves neither the word nor the exit.
5. THE EXITS (`main`). 0 clean, unarmed, or no shell file touched; 1 a kept finding; 2 a refusal: a
   scan that ran past its ceiling or exited outside 0 and 1, each one `pass-legs: FINDING shell
   refused:` line. A scan that exits 1 with no kept finding is clean, under its NOTE. A failed import
   of the two siblings, or any exception escaping `main`, is one `pass-legs: FINDING shell refused:`
   line naming it, and a refusal (TOOL-dEarlyRed-13): a crash never reads as a red scan.
   `--verdict-exit` is the runner's, and spells the word its record keeps as the code: 10 clean, 11
   red, 12 refused, 13 unarmed, 14 none. None of them is 1, the exit of an uncaught traceback.

WHAT IT DOES NOT CHECK. A finding that names no touched file reds nothing here, and only the first is
quoted: growth another pass left, a deleted file's row, a malformed ledger row, and an untouched file
whose count moved because a library this pass changed is one it sources. The bar reds on each. A raised
row's matching deviation record. Any scanner mode but the two.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(HERE))
# The sibling's exception, or None: `main` prints it as one refusal, so a kit copied without a
# sibling reads `refused` and never a red scan's exit 1 (TOOL-dEarlyRed-13).
IMPORT_FAILURE = None
try:
    import pass_legs  # noqa: E402  the sibling: the manifest it reads and the tool root it resolves against
    from precommit import resolve_prefix_token  # noqa: E402  the sibling's inline copy of the token rule
except Exception as e:  # noqa: BLE001  any import failure is the same refusal
    IMPORT_FAILURE = e

SAY = "pass-legs"
SCANNER = "sh_hygiene.py"
# The two modes in report order, each with the population its ledger registers, read where the
# ledger's own header line does not name one.
MODES = (("--shell-role", "shell-role"), ("--spawn-idioms", "spawn-idiom-sites"))
FINDINGS_HEADER = re.compile(r"^sh-hygiene: \d+ .*finding\(s\)\.")
LEDGER_HEADER = re.compile(r"^# ledger · ([^ ]+) · ")
REMEDY = ("pass-legs: remedy: raise the row with `ratchet.py widen %s --key <key> --reason <text> --unit <id>` "
          "and set its count to the measured figure; growth the unit's spec does not name is also a deviation "
          "record (Risk additive)")
# The record's word per verdict, as `--verdict-exit` spells it, and the order one word wins in. Off
# 1, so a traceback's exit can never spell `red`; the adapter reads every other code as `refused`.
VERDICT_CODES = {"clean": 10, "red": 11, "refused": 12, "unarmed": 13, "none": 14}
VERDICT_ORDER = ("refused", "red", "unarmed", "clean", "none")


def read_touched_shell(base: str) -> list:
    """The shell files the diff from <base> to HEAD adds or changes: a `.sh`, or a basename with no dot."""
    done = subprocess.run(["git", "diff", "--name-only", "-z", "--diff-filter=d", base, "HEAD", "--"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode != 0:
        raise OSError("git diff %s HEAD failed: %s" % (base[:8], (done.stderr or "").strip()))
    return [p for p in done.stdout.split("\0")
            if p and (p.endswith(".sh") or "." not in p.rsplit("/", 1)[-1])]


def read_scan_rows() -> dict:
    """{mode: manifest row} for each mode a row runs, read from the manifest beside the kit or the one
    the deploy file declares, never `GATE_LEGS`. The first row naming a mode wins."""
    path = pass_legs.read_declared_runner() or pass_legs.LEGS_BESIDE
    try:
        legs = json.loads(pathlib.Path(path).read_bytes().decode("utf-8"))
    except (OSError, ValueError) as e:
        raise OSError("the leg manifest %s does not read as JSON: %s" % (pathlib.Path(path).as_posix(), e))
    if not isinstance(legs, list):
        raise OSError("the leg manifest %s is not an array of rows" % pathlib.Path(path).as_posix())
    modes = dict(MODES)
    rows = {}
    for leg in legs:
        argv = leg.get("argv") if isinstance(leg, dict) else None
        words = [str(a) for a in argv] if isinstance(argv, list) else []
        for at, word in enumerate(words[:-1]):
            if word.replace("\\", "/").rsplit("/", 1)[-1] == SCANNER and words[at + 1] in modes:
                rows.setdefault(words[at + 1], leg)
                break
    return rows


def run_scan(leg: dict, mode: str, touched: list, troot: str) -> tuple:
    """Steps 3 and 4 for one row: (its word, the lines to print). The word is clean, red or refused."""
    name = str(leg.get("name") or mode)
    argv = [resolve_prefix_token(a, troot) for a in leg["argv"]]
    argv[0] = sys.executable
    ceiling = leg.get("ceiling")
    bound = ceiling if isinstance(ceiling, (int, float)) and not isinstance(ceiling, bool) and ceiling > 0 \
        else pass_legs.PASS_LEG_CAP_SECONDS
    try:
        done = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=bound)
    except subprocess.TimeoutExpired:
        return "refused", ["%s: FINDING shell refused: %s: ran past its ceiling of %ss" % (SAY, name, bound)]
    except OSError as e:
        return "refused", ["%s: FINDING shell refused: %s: %s" % (SAY, name, e)]
    if done.returncode not in (0, 1):
        said = [l for l in (done.stderr or done.stdout).splitlines() if l.strip()]
        return "refused", ["%s: FINDING shell refused: %s: %s" % (
            SAY, name, said[-1] if said else "exited %d and printed nothing" % done.returncode)]
    population = dict(MODES)[mode]
    ledger = argv[argv.index(mode) + 1] if argv.index(mode) + 1 < len(argv) else ""
    try:
        with open(ledger, encoding="utf-8") as f:
            named = LEDGER_HEADER.match(f.readline())
        population = named.group(1) if named else population
    except (OSError, ValueError):
        pass
    # A touched path as a WHOLE path: `a/b.sh` is in neither `x/a/b.sh` nor `a/b.sh.bak`; a `.` may end a sentence.
    names = re.compile(r"(?<![\w./-])(?:%s)(?![\w/-]|\.(?!\s|$))" % "|".join(map(re.escape, touched)))
    lines, others, under = [], [], False
    for line in done.stdout.splitlines():
        if FINDINGS_HEADER.match(line):
            under = True
        elif under and line.startswith("  "):
            if names.search(line[2:]):
                lines += ["%s: FINDING shell: %s: %s" % (SAY, name, line[2:]), derive_remedy(line[2:], population)]
            else:
                others.append(line[2:])
    word = "red" if lines else "clean"
    if others:
        lines.append("%s: NOTE shell scan — %s: %d finding(s) name no touched file, and the bar reds on them; "
                     "the first: %s" % (SAY, name, len(others), others[0]))
    return word, lines


def derive_remedy(finding: str, population: str) -> str:
    """The one `pass-legs: remedy:` line for one kept finding, picked by its kind (TOOL-dEarlyRed-13).
    A shrink or a gone site — `count fell`, `the file is gone`, `no longer finds`, or a registry count
    declared at W and measured at H below it — is told to lower or delete its row. Growth and an
    undeclared site keep the widen door of `population`."""
    counts = re.search(r"declares (\d+) site\(s\) at .*?the scan measures (\d+)", finding)
    if any(word in finding for word in ("count fell", "the file is gone", "no longer finds")) \
            or (counts and int(counts.group(2)) < int(counts.group(1))):
        return ("%s: remedy: lower or delete the row in this commit, as the finding says; a shrink owes "
                "no raise and no deviation record" % SAY)
    return REMEDY % population


def main(argv: list) -> int:
    """Step 5 and the CLI: the touched set, each mode's scan, one verdict and its exit."""
    args = [a for a in argv[1:] if a != "--verdict-exit"]
    words_exit = len(args) < len(argv) - 1
    if len(args) != 2 or args[0] != "--base" or not args[1] or args[1].startswith("-"):
        print("%s: usage: python pass_shell.py --base <rev> [--verdict-exit] — --base names the commit the "
              "pass started from" % SAY, file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    words = []
    if IMPORT_FAILURE is not None:
        print("%s: FINDING shell refused: %s: %s" % (SAY, type(IMPORT_FAILURE).__name__, IMPORT_FAILURE))
        words.append("refused")
    else:
        try:
            top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                                 encoding="utf-8", errors="replace")
            base = ""
            if top.returncode == 0 and top.stdout.strip():
                os.chdir(top.stdout.strip())
                said = subprocess.run(["git", "rev-parse", "--verify", "-q", args[1] + "^{commit}"],
                                      capture_output=True, text=True, encoding="utf-8", errors="replace")
                base = said.stdout.strip() if said.returncode == 0 else ""
            if not base:
                print("%s: FINDING shell refused: --base '%s' resolves to no commit in a repository here"
                      % (SAY, args[1]))
                words.append("refused")
            else:
                try:
                    touched = read_touched_shell(base)
                    rows = read_scan_rows() if touched else {}
                except OSError as e:
                    print("%s: FINDING shell refused: %s" % (SAY, e))
                    touched, rows = [], {}
                    words.append("refused")
                if not touched and not words:
                    print("%s: NOTE shell scan — no shell file touched since %s" % (SAY, base[:8]))
                    words.append("none")
                troot = pass_legs.derive_scope_root() if touched else ""
                for mode, _population in MODES if touched else ():
                    if mode not in rows:
                        print("%s: NOTE shell scan unarmed — the manifest holds no %s row" % (SAY, mode))
                        words.append("unarmed")
                        continue
                    word, lines = run_scan(rows[mode], mode, touched, troot)
                    for line in lines:
                        print(line)
                    words.append(word)
        except Exception as e:  # noqa: BLE001  a crash is one refusal, never a traceback's exit 1
            print("%s: FINDING shell refused: %s: %s" % (SAY, type(e).__name__, e))
            words.append("refused")
    verdict = next(w for w in VERDICT_ORDER if w in words)
    if words_exit:
        return VERDICT_CODES[verdict]
    return {"refused": 2, "red": 1}.get(verdict, 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
