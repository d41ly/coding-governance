# gate-lint — source-hygiene scans over the languages whose failures are SILENT

```toml
feature = "gate-lint"
title = "Three scanners for the failure modes a reader cannot see: PowerShell's decoding traps, a shell loop that blocks forever, and Python text IO that decodes with the locale"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aLeakedHandle-1", "TOOL-cListedCensus-1"]

stage = ["step.test"]

[claims]
gate-legs = [
  "shell hygiene (a loop fed by a command substitution)",
  "shell-hygiene selftest",
  "encoding posture (text IO names its encoding)",
  "shell hygiene (a location probe asked from a moved directory)",
  "shell hygiene (a fork spent on builtin work)",
  "shell hygiene (a fixed-name temp renamed into place)",
  "shell hygiene (a stage committed with no staged-diff test)",
  "spawn budget (forks per hot entrypoint)",
  "encoding posture (an entry point writes stdout as UTF-8)",
  "encoding posture (JavaScript text IO names its encoding)",
  "cleanup posture (a tree removal that swallows its error)",
  "shell hygiene (a backslashed path handed to bash)",
  "shell hygiene (a quoting hazard)",
  "portability (shell lines only shrink)",
  "portability (execution-sensitive files are LF by class)",
  "powershell hygiene selftest",
  "portability (the interpreter floor, run for real)",
  "portability (a bare shell name launched)",
]
kits = ["gate-lint"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["a-gate-that-walks-the-repo-root-reads-other-worktrees.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/gate-lint/*",
  "memory/project/substitution-fed-loops.txt",
  "memory/project/encoding-posture-sites.txt",
  "memory/project/location-probe-waivers.txt",
  "memory/project/spawn-idiom-sites.txt",
  "memory/project/fork-ceilings.txt",
  "memory/project/encoding-stdout-sites.txt",
  "memory/project/encoding-js-sites.txt",
  "memory/project/path-literal-sites.txt",
  "memory/project/quoting-sites.txt",
  "memory/project/shell-role.txt",
]
```

The kit exists for one class of defect: source that a person reads as correct and a machine executes
wrongly, with no error anywhere. `ps-hygiene.py` owns PowerShell's two — case-only identifier
collisions, because PS variable names are case-INSENSITIVE, and a BOM-less script holding non-ASCII,
because 5.1 decodes it as CP1252 and an em dash closes a string early. `sh_hygiene.py` owns the
shell one: a `while … done` loop fed by a heredoc or here-string whose body holds a command
substitution, which reads until an EOF that a surviving grandchild can keep from ever arriving.
`encoding_posture.py` owns Python's: a text-mode file read or subprocess with no `encoding=`,
which decodes with cp1251 or cp1252 on a Windows node and UTF-8 in CI, so it crashes on one and
passes on the other.

## Constraints & why

**A scanner nobody runs proves nothing, and this kit spent its first month proving it.**
`ps-hygiene.py` landed in August 2026 wired to no leg, in a tree with zero `.ps1` files, printing
`OK — 0 .ps1 file(s) clean` and exiting 0. Its own closing review filed that as a finding and it
stayed open. The kit descriptor recorded it honestly as the hole `gate-lint-leg-wiring`, declared
undischargeable by construction — `discharge = { command = ["bash", "-c", "exit 1"] }` — rather than
as a silence. `TOOL-aLeakedHandle-1` discharged it by giving the kit its first two legs; the hole is
gone from the descriptor and the PowerShell half is still unlegged, which is a real gap and is
listed as one below rather than closed by association.

**Every scanner grades the files the index holds, never a walk of the disk.** An adopter may park its
linked worktrees inside its primary tree, untracked, and a walk from the root grades each of them as
another copy of the tree. `ps-hygiene.py` was the last walker: NicoCares' lander went red on six
findings in worktree copies on 2026-10-11, and `TOOL-cListedCensus-1` moved it to `git ls-files`. A
listing that failed exits 2 in all three scanners, and an empty one is never a pass: the two shell and
PowerShell scanners refuse it with 2, `encoding_posture.py` with 1. Both yield zero files, and only one
of them means there is nothing to grade. The class is
`memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md`.

**A kit file names nothing outside itself by literal, and the registry is what that costs.** The
shell scanner grades a repository's own sites, so the list of carried exceptions is nothing but
literals naming files outside the kit — which the carried-prefix ban refuses in a shipped kit body.
So THIS repository's registry lives at `memory/project/substitution-fed-loops.txt` beside the other
gate registries, and reaches the scanner as an argument in this repository's own leg row. The kit
descriptor names no registry at all — see the paragraph below for why the token it used to carry
had to go too.

**Naming the registry is not shipping it, and the first cut only named it.** `TOOL-aLeakedHandle-1`
landed the leg with an argv pointing at a path no descriptor rule wrote, so `silenced_legs` withheld
the leg at every adopter, `govkit apply` exited 1, and the receipt recorded no coverage — while the
descriptor comment beside it declared the `gate-lint-leg-wiring` hole discharged. A `seed` rule
shipping an EMPTY registry to that path closed it — and reopened the same wound one layer out, so
`TOOL-cMendedVintage-2` withdrew both halves together. Check 3 of `check-memory-hygiene.sh` keeps
`{memory_root}/project/` a closed set of names, so the seed wrote a file into every adopter's memory
tree that the adopter's own hygiene gate then refused; widening that case list reaches an adopter
only on a later `update` and reaches a FORKED checker never, and one live adopter runs a fork. The
argument went instead of the file: the scanner's registry positional is OPTIONAL, an absent one
grades against an empty declaration, and the shipped leg argv names no path. The two edits are ONE
commit by construction — dropping the seed while the argv still named the path is the withheld-leg
failure again, in the other direction. Its closing review is the record; the class is
gated by `govkit selfcheck`'s `gate legs` check, which used to skip any argv element carrying a
token it could not resolve — most of them — and now offers every entry's argv to one predicate
against a bare target. Not every element is graded even so: an element carrying an intake token no
bare target can answer, and one holding no path at all, are both left where they were, to `apply`'s
own refusal. Its replacement then graded a NARROWER population than it counted — the non-conditional
entries only, while the count beside it covered the registry — which round 2 caught as D2 and which
is why that line now states the graded selection against the registry. The check derives and prints
its own population on each run; read the counts there.

**The scan grades the LOOP-FEEDING forms alone, and that boundary was measured rather than argued.**
Run over this tree before the ban was wired, the predicate separated four populations that a looser
one would have merged: the loop heredocs carrying a substitution, the substitution-free loop
heredocs whose bodies are plain `$var` expansions, the non-loop heredocs, and the here-strings whose
substitution is an argument rather than a stream. Banning the argument forms would have redded every
assertion helper in the test files. The counts are DERIVED and printed on every run, green included.

**`done < <(…)` is counted and NOT banned, and the count is printed so nobody reads the green line
as covering it.** It carries the same EOF dependency. `TOOL-dScriptedRepeat-13` records that a NUL
stream cannot ride a heredoc, because command substitution strips NUL bytes, so process substitution
is the only form left for those consumers — banning it would contradict a landed decision this kit
does not own.

**The registry is keyed on the DELIMITER, never on a line number.** A line-keyed registry reds on an
edit above the waived line, and a gate whose steady state is red gets bypassed; this repo has
already paid two cycles for one. Set equality runs in both directions with the counts, so a drained
site forces its row out in the same commit instead of leaving a widened exemption behind.

**An empty population is a REFUSAL rather than a pass.** A scan that graded nothing reports the same
zero a clean tree does, and the two are indistinguishable from outside. Both scanners state in their
own headers what they do NOT check, because a structural check reads as a semantic one to everybody
who did not write it.

**The encoding scanner is a PORT, and gov's leg for it is gov's alone.** `TOOL-aRepatriatedFork-3`
took an adopter's AST predicate whole and changed only its population (`git ls-files`), its
registry (keyed on the ARM, same both-directions rule as the shell registry) and its clean line,
which prints the graded file count. The file ships with the kit's `**` include; the leg does not,
because a declared adopter leg reds at every adopter's next pull until they seed a registry, and
whether it replaces an adopter's own scanner is theirs to decide (that unit's §8 F2). The leg was
therefore an `[[exempt_leg]]` row in the govkit registry until `TOOL-dWitnessedBar-24` moved it into
the descriptor as a `[[gate_leg]]` of the portability pack: the ledger factory's `test.seed` now seeds
an adopter's population at the update, which removes the first-pull red that ruling was about.

**The portability pack is a row value, not a kit.** `TOOL-dWitnessedBar-24` gives each rule of the
portable practice a leg carrying `pack = "portability"` and `enforces` naming its rule: the moved
encoding leg, its `--stdout` and `--js` arms, the backslashed-path and quoting modes of the shell
scanner, the `--shell-role` ledger of each shell file's code lines, `eol_class.py`'s line-ending class
read from the attribute and the index, and the PowerShell scanner's self-test. Two pack legs are gov's
own `[[exempt_leg]]` rows: the floor module's `census` and the run-gates kit's `--bare-bash` query.

**The location-probe ban is a second MODE of the shell scanner, not a second scanner.**
`TOOL-aGraftedHelix-45` gates `git -C <dir> rev-parse --show-*` and `cd <dir> && git rev-parse
--show-*` in shipped shell: under an inherited `GIT_DIR` both answer about `<dir>` as if it were the
root, and git exports one into a linked worktree's hooks. No line predicate can tell which probe a
hook reaches, so the leg bans the SPELLING — a probe opens its own substitution with `unset GIT_DIR
GIT_WORK_TREE;` or carries a waiver row whose reason prints on every run. It reuses the comment
cutter and the registry pair, with the key shape passed in: the probe as written, never a line.
Its population reaches extensionless files by their shell shebang, so the git hooks are graded
without the kit naming where a repository keeps them. The class record is
`memory/gotchas/inherited-git-dir-pins-the-work-tree-to-the-cwd.md`.

**The spawn-idiom lint is the THIRD mode, and a fork COUNT stands beside it.** `TOOL-aSparedSpawn-8`
grades forks spent on work bash does in-process — under MSYS each costs 89 to 315 ms. Four idioms
are BANNED with no registry escape. The first three cannot red falsely: `$(date +%s)`, `$(cat <<…`
and a `$(<f)` carrying a second redirection. The fourth, `awk-listing` (`TOOL-aNamedWedge-1`), is an
awk `-v` value bound from a whole-repo listing, whose MSYS spawn hung node a at 1.59 MB. It is the
one that can red falsely, and its remedy, the list handed to awk as a file operand, is free. Six more
are counted per (path, class) in a shrink-only registry, suites included, so regrowth reds while the drain proceeds. A lint reads source and cannot
see how often a site runs, so `fork-count.sh` counts forks per invocation of each declared hot
entrypoint under a PS4 trace, calibrates on a specimen first, and reds on growth above a ceiling and
on a ceiling left above a saving. Its leg is gov's alone: the ceilings name this repository's
entrypoints, so it is an `[[exempt_leg]]` while the script ships with the kit.

## Shared seams

- `memory/project/*.txt` — the shrink-only registry convention, shared with
  `unarmed-branches.txt` and `testsuite-count-waivers.txt`. Same
  directory, same both-directions rule. Membership is declared through `PROJECT_REGISTRY_EXTRA` in
  `.memory-tree.conf`, because hygiene check 3 keeps that directory a closed set.
- `tools/gate-legs.json` — the leg manifest is the single source for what the bar runs. The kit
  descriptor declares the same rows through `{kit}` tokens, and `govkit` compares the two
  spellings in both directions on NAME, SUBJECT and CHUNK and never on argv — which is what lets
  this repository's own row carry a registry argument the shipped descriptor does not.
- `git ls-files` as the population — the same derived-not-authored rule
  `check-testsuite-counts.sh` and `check-install-prefix.sh` already apply. A hand-kept list goes
  quiet on the file that arrives without being added to it.

## Reuse affordance

seam: `sh_hygiene.scan_file` — reuse for any per-line shell source classifier that must tell a
heredoc, a here-string and a process substitution apart; extend via the `CLASSES` table, which is
what both the report and the gated set are derived from, so a new class is one row and no second
list.

seam: the delimiter-keyed registry pair (`read_registry` + `check_registry`) — reuse for any ratchet
that must land green over a non-compliant population without keying on a line number; extend via the
`DELIMITER` shape test, which is the whole of the malformed-key refusal.

## Affordances

- `python tools/gate-lint/sh_hygiene.py [registry] [root]` — the tree scan. It prints every measured
  population, then the verdict. With no registry it grades against an empty declaration; with one
  that does not resolve it refuses.
- `python tools/gate-lint/sh_hygiene.py --selftest` — the predicate proved in both directions over a
  fixture holding the failing form and its nearest innocent neighbour.
- `python tools/gate-lint/ps-hygiene.py [root]` — the PowerShell scans over every tracked `.ps1`,
  refusing with 2 when there is none, and `--selftest` for the
  same proof. The scan is on no bar; the self-test is the `powershell hygiene selftest` leg.
- `memory/project/substitution-fed-loops.txt` — the carried sites. Delete a row when its site is
  drained; the leg reds if you delete one too early or too late.
- `python tools/gate-lint/encoding_posture.py [registry] [root] [pathspec ...]` — the Python
  text-IO scan; `--selftest` proves both arms fire on an offending fixture and clear on its twin.
- `python tools/gate-lint/sh_hygiene.py --location-probes [registry] [root] [pathspec ...]` — the
  location-probe ban. It prints the bare, scrubbed and three near-miss counts, every waived row's
  reason, and for each bare site its path, line and scrubbed spelling.
- `memory/project/location-probe-waivers.txt` — gov's waivers for that ban, keyed on the probe as
  written. It landed holding no row.
- `memory/project/encoding-posture-sites.txt` — gov's gov-internal carried sites, one row per
  file and arm. Lower a count or delete a row in the commit that drains the site.
- `python tools/gate-lint/sh_hygiene.py --spawn-idioms [registry] [root] [pathspec ...]` — the
  spawn-idiom lint. It prints each class's scanned, gated and near-miss counts and every registered
  row's reason; a BANNED site prints its path, line and remedy.
- `memory/project/spawn-idiom-sites.txt` — the carried spawn-idiom sites, per (path, class). Lower a
  count in the commit that converts a site.
- `python tools/gate-lint/sh_hygiene.py --temp-names [registry] [root] [pathspec ...]` — the temp-name
  lint: an `mv` whose source names a temp anyone can know before the write. It prints the `mv`,
  fixed, admitted and unfollowed counts, each unfollowed source and every registered row's reason;
  a failing key is one finding listing each site's path, line and source, and the remedy names the
  admitted forms: a `$(mktemp` temp, or a binder that expands `SRANDOM` only behind `${SRANDOM:-`.
- `memory/project/temp-name-sites.txt` — the carried fixed-temp sites, per path. Lower a count or
  delete a row in the commit that fixes a site.
- `python tools/gate-lint/sh_hygiene.py --stage-commits [registry] [root] [pathspec ...]` — the
  stage-commit lint: a commit after a `git add` in its scope with no `git diff --cached` test between
  them. It prints the commit, unchecked, admitted, unpaired and empty-ok counts, each unpaired and
  empty-ok site and every registered row's reason; a failing key is one finding listing each site's
  path, line and code, and the remedy names the test: `git diff --cached --quiet` after the stage.
- `memory/project/stage-commit-sites.txt` — the carried unchecked-stage sites, per path. Lower a count
  or delete a row in the commit that fixes a site.
- `bash tools/gate-lint/fork-count.sh memory/project/fork-ceilings.txt . [--only <id>]` — forks per
  hot entrypoint against its ceiling; `--selftest` proves the calibration holds and that a moved
  declaration refuses. A red prints the delta and the top ten `file:line` contributors.

## Gaps

- **The gov-internal encoding sites are carried, not drained.** Every file in that registry is one
  no adopter receives; the drain is a follow-up the owner ruled out of the unit that wired the leg.

- **The `ps-hygiene.py` SCAN is still on no leg.** This kit's original defect, half-closed. There are
  zero tracked `.ps1` files in this repository, so a scan leg here would refuse on every run; its
  `--selftest` is the `powershell hygiene selftest` leg (`TOOL-dWitnessedBar-24`), so the predicates
  run on the bar, and an adopter with `.ps1` files adds the scan leg itself, as the kit README says.
- **The carried sites, and nothing that schedules the drain.** The registry ratchets — the count
  can only fall — but a ratchet that never drains is a waiver wearing a ratchet's clothes. The drain
  is a backlog row against the tooling family, not a unit of the build that wired the leg.
- **The scan reads SHAPE, not reachability.** A `$(printf …)` in a loop heredoc body is a hit even
  though nothing about it can hang today. That is deliberate — the shape is what a later edit turns
  dangerous — but it means a registry row is not evidence that its site is safe.
- **One line, one form.** A redirect split across a line continuation is invisible to the predicate.
  None exists in this tree; a repo that writes them gets a silent miss rather than a refusal.
