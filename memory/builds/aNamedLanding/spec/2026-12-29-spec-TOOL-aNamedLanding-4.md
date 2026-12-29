# TOOL-aNamedLanding-4 — the definition sniffer reads PHP's modifiers

**Status:** CLOSED · rev-1 · 2026-12-29 · node a · Tier-1 · base abe8c663 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-29-build-TOOL-aNamedLanding-4-1-acceptance-ledger.md](../build/2026-12-29-build-TOOL-aNamedLanding-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-4-1-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-4-2-spec-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-4-3-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-3-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-4-4-builder.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-4-builder.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-4-brief.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-4-brief.md) | research | — |
| [2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md](../reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md) | diff-review | TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/lexicon/lexicon.py#DEFINITION_SNIFF` decides which files count as holding a definition, and so
what the coverage line divides by. It misses a PHP class declared `final` or `readonly`, and a PHP
method that carries `static`, `abstract` or `final`, or that returns by reference. A PHP file holding
only those reads as empty, and coverage prints better than it is. This unit makes the pattern see them.

## 2. Scope (IN)

- **S1** — The class row of `DEFINITION_SNIFF` takes any run of `abstract`, `final` and `readonly` before
  `class`. Observed by AC1, AC2.
- **S2** — One new row takes a method: one or more of `abstract`, `final`, `public`, `protected`,
  `private` and `static`, then `function`, a name and `(`. Observed by AC1, AC2.
- **S3** — The new row stands directly after the class row. Every other line of `lexicon.py` stays byte
  for byte, the rows `tools/lexicon/selftest.py#_SNIFF_WIDE` holds and `KIT_LEXICON_VERSION` included.
  Observed by AC4.
- **S4** — One self-test block in `tools/lexicon/selftest.py`. It plants one file of each shape and one
  file of prose in a kit copy, and reads every shape as seen. It then puts the old row back and reads
  every one of those files as empty. Observed by AC3.

## 3. Non-goals (OUT)

- No PHP extractor, no `php` row in any `LANGS`, and no change for any other language.
- No method without the `function` keyword, and no arrow function (`fn`).
- No definition that starts after something else on its line, such as `#[Attribute] final class A`. The
  row stays anchored to the start of the line.
- No row for `trait`, and none for a plain `function &name(` with no modifier. The brief names neither.
- No version bump in this unit (§4, "The version").
- No page change. The kit's README calls the sniffer broad and incomplete and lists no shape.

### Edges

- **overlaps** `tools/lexicon/lexicon.py` — one row of one pattern changes and one is added; no other design's lines move
- **overlaps** `tools/lexicon/selftest.py` — one block is added after the `AC9 red` checks; no arm there changes

## 4. Design

### The two rows

The class row is replaced by these two lines, in this order. The first is the class row's new text and
the second is the new method row. Both keep the indentation and the `| ` of their neighbours:

```
        | (?:export[ \t]+)?(?:(?:abstract|final|readonly)[ \t]+)*class[ \t]+\w   # js, ts, php, java, kotlin
        | (?:(?:abstract|final|public|protected|private|static)[ \t]+)+function[ \t]+&?[ \t]*\w+[ \t]*\(  # php method
```

The class row admits everything it admits today, because its old optional `abstract` is one case of the
new repeated group.

**Where the new row stands.** It goes between the class row and the `interface|enum` row. `_SNIFF_WIDE`
begins at the `interface|enum` row and holds the four rows after it, so the new row is outside that run
of bytes. The two PHP rows are then one contiguous text, which one `run_case` `patch` can put back.

**The method row ends at `(`, where the brief's trial ended at the first letter of the name.** The
trial's row also matches a wrapped line of prose that starts `public function of time`, which today's
pattern does not match. A PHP method always has `(` after its name. Ending there loses none of the
shapes and keeps that prose unmatched.

### The version

`KIT_LEXICON_VERSION` stays `1.36`, and so does each `gov:kit lexicon@` marker. Two gates read the
version:

- `kit version markers` (`tools/check-kit-versions.sh`) holds the constant and its markers equal. It
  does not ask whether the kit's bytes moved.
- `kit epoch (shipped bytes move, the version moves)` (`tools/govkit/govkit.py#cmd_epoch`) does ask. Off
  the push boundary it prints `owed at the lander` and passes. The lander mints the next value through
  `tools/govkit/govkit.py#cmd_mint`, so a branch owes no bump.

### The self-test block

It goes in `tools/lexicon/selftest.py` directly after the last `AC9 red` check and before the
`TOOL-aGradedDialect-2` banner. `run_case` already copies the kit, plants the files and patches the copy,
and it refuses a patch whose old text is absent. `_U6` is the suite's one-function Python file, so the
coverage line has an armed file to count.

```python
#: TOOL-aNamedLanding-4 — PHP's modifiers. `_PHP_WIDE` is the class row and the method row as they stand
#: in `DEFINITION_SNIFF`, `_PHP_NARROW` the class row alone as it stood before them. Each shape is a file
#: of its own, so the count names how many the sniffer sees; the prose file holds no definition.
_PHP_WIDE = r"""(?:export[ \t]+)?(?:(?:abstract|final|readonly)[ \t]+)*class[ \t]+\w   # js, ts, php, java, kotlin
        | (?:(?:abstract|final|public|protected|private|static)[ \t]+)+function[ \t]+&?[ \t]*\w+[ \t]*\(  # php method"""
_PHP_NARROW = r"(?:export[ \t]+)?(?:abstract[ \t]+)?class[ \t]+\w   # js, ts, php, java, kotlin"
_PHP_SHAPES = (
    "final class Mark {}", "readonly class Point {}", "final readonly class Money {}",
    "abstract readonly class Shape {}", "    public static function for(string $key): self",
    "    static public function make(): self", "    final public function run(): void",
    "    abstract protected function name(): string;", "    private function &rows(): array",
    "    static function boot(): void")
_PHP_PROSE = ("a public function of time\npublic function of time\nThe final class of the day\n"
              "static functions are listed (below)\n    static function ($x) { return $x; }\n")
_php_files = {**_U6, "core/prose.php": "<?php\n" + _PHP_PROSE,
              **{f"core/shape{i}.php": f"<?php\n{s}\n" for i, s in enumerate(_PHP_SHAPES)}}
_php_conf = BASE_CONF.replace("conf::dark", "conf::dark php::dark")
code, out = run_case(_php_files, _php_conf)
check("sniffer: a PHP class or method behind any modifier is a definition carrier, and prose is not",
      code == 0 and f"armed 1 of {1 + len(_PHP_SHAPES)} " in out,
      f"unseen: {[s for s in _PHP_SHAPES if not lex.DEFINITION_SNIFF.search(s)]} {out}")
code, out = run_case(_php_files, _php_conf, patch=(_PHP_WIDE, _PHP_NARROW))
check("sniffer red: with the rows of before put back, every one of those PHP files reads as empty",
      code == 0 and "armed 1 of 1 " in out, out)
```

Every shape is a file of its own, so the count `armed 1 of 11` says that all ten are seen and the prose
file is not. A file is `core/shape<i>.php`, and `php` is declared `dark`, so nothing grades its names.

### What this does not check

- The arm reads the pattern over ten shapes. It does not prove that every PHP definition is seen.
- The sniffer feeds one printed fraction. No verdict changes in a repository where `php` is `dark`.

### Evidence

Measured at `abe8c663` on 2026-12-29, all figures PINNED:

- The ten shapes and the five prose lines of the block, over the pattern of today: none matched. Over
  the two rows above: the ten shapes matched and no prose line did.
- The block, run alone against a scratch copy of the kit: red with today's `lexicon.py`, where the first
  check names all ten shapes as unseen and the second refuses its patch. Green with the two rows, both
  checks passing.
- `scan_definition_carriers` over this repository's tracked files: either pattern finds the
  same set, 674 files (PINNED 2026-12-29). The repository tracks no `.php` file.

### Inventory

The block mints `_PHP_WIDE`, `_PHP_NARROW`, `_PHP_SHAPES`, `_PHP_PROSE`, `_php_files` and `_php_conf`. They
are module names, and `.lexicon.conf` declares no cell for constants or variables. No function or type is
minted.

### Files touched (estimate)

- `tools/lexicon/lexicon.py`
- `tools/lexicon/selftest.py`

## 5. Acceptance criteria

- **AC1** — When the probe below runs from the repository root, it prints `base 0 0` and then `now 10 0`.
  Each line gives the count of PHP shapes matched and the count of prose lines matched.
  Red when: a shape stays unseen, or a row admits a line of prose.

```sh
python - <<'PY'
import re, subprocess
from pathlib import Path
SHAPES = ["final class Mark {}", "readonly class Point {}", "final readonly class Money {}",
          "abstract readonly class Shape {}", "    public static function for(string $key): self",
          "    static public function make(): self", "    final public function run(): void",
          "    abstract protected function name(): string;", "    private function &rows(): array",
          "    static function boot(): void"]
PROSE = ["a public function of time", "public function of time", "The final class of the day",
         "static functions are listed (below)", "    static function ($x) { return $x; }"]
def read_sniff(src):
    i = src.index("DEFINITION_SNIFF = re.compile(")
    ns = {"re": re}
    exec(src[i:src.index("\n)\n", i) + 2], ns)
    return ns["DEFINITION_SNIFF"]
path = "tools/lexicon/lexicon.py"
old = subprocess.run(["git", "show", "abe8c663:" + path], capture_output=True, check=True).stdout.decode("utf-8")
for name, src in (("base", old.replace("\r\n", "\n")), ("now", Path(path).read_text(encoding="utf-8"))):
    rx = read_sniff(src)
    print(name, sum(bool(rx.search(s)) for s in SHAPES), sum(bool(rx.search(s)) for s in PROSE))
PY
```

- **AC2** — When the probe below runs, it prints `True True True True`: a plain, an `abstract`, an exported
  and an exported `abstract` class are still seen.
  Red when: the class row's new group drops a form the old row admitted.

```sh
python -B -c "import sys; sys.path.insert(0, 'tools/lexicon'); import lexicon as l; print(*[bool(l.DEFINITION_SNIFF.search(s)) for s in ('class A {', 'abstract class A {', 'export class A {', 'export abstract class A {')])"
```

- **AC3** — When the runner below runs, it prints `2 []`: both checks of the new block pass, and no other
  arm of the suite runs. With `lexicon.py` put back to `abe8c663` and the block kept, the same runner
  stops at `patch target not found in lexicon.py`.
  Red when: the block does not read all ten files as seen, or the old row does not read them as empty.

```sh
PYTHONUTF8=1 python -B - <<'PY'
import sys
from pathlib import Path
kit = Path("tools/lexicon").resolve()
sys.path.insert(0, str(kit))
src = (kit / "selftest.py").read_text(encoding="utf-8")
i = src.index("#: TOOL-aNamedLanding-4")
g = {"__name__": "arm", "__file__": str(kit / "selftest.py"), "_U6": {"core/a.py": "def build_index():\n    pass\n"}}
exec(src[:src.index("# ---- P1: the verb")] + "\nimport lexicon as lex\n" + src[i:src.index("\n# ====", i)], g)
print(g["PASSES"], g["FAILURES"])
PY
```

- **AC4** — When `git diff --numstat abe8c663 -- tools/lexicon/lexicon.py` runs, it prints `2`, `1` and the
  path. When `grep -c '^KIT_LEXICON_VERSION = "1.36"' tools/lexicon/lexicon.py` runs, it prints `1`.
  Red when: another row, a row `_SNIFF_WIDE` holds, or the version constant moved.
- **AC5** — When `python tools/lexicon/lexicon.py` runs, it exits 0. Its coverage line reads the same as
  that of the file at `abe8c663` over the same tree.
  Red when: a new row counts a file of this repository that holds no such definition, or a new name reds.
  figure: `armed 659 of 674`, PINNED 2026-12-29 at `abe8c663`. A commit that adds a code file moves it.

## 6. Gates

`lexicon naming predicates` · `lexicon selftest` · `playbook render selftest` · `govkit selftest` · `codebase-map kit selftest` · `drift-audit selftest` · `kit version markers`

The first grades this repository's names. The five self-tests are the legs whose guard the two files trip,
and they are held: they run only on the owner's typed opt-in. Until then AC3's runner is what exercises
the block.

New arm: tools/lexicon/selftest.py · covers AC1 AC3 · the old class row put back inside a kit copy, where the ten PHP files read as empty · none

## 7. Open questions

none. The end of the method row and the place of the new row are derived in §4 from the patterns and from
`_SNIFF_WIDE`.

## 8. Revision log

- rev-1 · 2026-12-29 · initial draft, from 2026-12-29-prompt-TOOL-aNamedLanding-4-brief.

## 9. Reuse audit

The seam extended is `tools/lexicon/lexicon.py#DEFINITION_SNIFF`, in place. The block reuses
`tools/lexicon/selftest.py#run_case` and its `patch`, as the `_SNIFF_WIDE` arm beside it does.
`tools/lexicon/selftest.py#build_kit_copy` only appends text to a module, so it cannot put a row back. No
reuse scout ran for this unit.

Recall terms used: `DEFINITION_SNIFF coverage sniffer DEAD SNIFFER armed denominator lexicon selftest widened php modifier`
