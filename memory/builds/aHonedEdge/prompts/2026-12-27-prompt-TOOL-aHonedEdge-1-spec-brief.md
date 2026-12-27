# Spec brief — TOOL-aHonedEdge-1: the proof command

**Serves:** research TOOL-aHonedEdge-1
**Caused-by:** TOOL-aHonedEdge-1

## What it is

`python tools/improve/prove.py <commit>` takes one commit, grades it against its parent and prints one verdict. It is
the first file of a new optional kit, `tools/improve/`, and it is useful alone: it does not ask who wrote the commit.

Its start is the trial's judge, `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py`.
Port what is needed and leave the trial's own parts behind: the pick from a replay file, the arms, the scoring. The
judge stays as it is; it belongs to a closed build. Read the methodology's proof standard first,
`memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md`, section 5.

The seams are in the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`: read it whole before the design.

## What it has to do

1. **Verdicts.** `does-not-apply`, `behaviour-changed`, `unproven`, `no-gain`, `proven-faster`, `proven-less-work`,
   `proven-smaller`. The three proven ones combine. The first that applies wins, as in the judge.
2. **First gap closed: reach.** Where a commit replaces lines, each added statement has to be reached by a run of the
   new code too. A replaced line plus a branch no command runs reads `unproven`, naming the line.
3. **Second gap closed: gates.** A gate file is each file the judge's pattern matches and each file a leg of
   `tools/gate-legs.json` runs. A commit that touches one is marked `gate`. It is graded like any other and owes one
   thing more, a **planted red**: on at least one altered tree the old gate exits non-zero for the alteration, and the
   new gate gives the same exit and the same output. Without one it reads `unproven`, saying so.
4. **Never provable.** A commit that edits a test, a fixture, a waiver or baseline list, `tools/gate-legs.json`, a
   threshold file or the improve kit itself reads `does-not-apply`: those judge the change.
5. **Subjects.** The commands that exercise a changed file are found by the command itself, from the leg manifest and
   the file's own `--check`, by the judge's qualifying rule. A file with none reads `unproven`, naming the file.
6. **What is owed.** The output names what was not run: the held suites of each touched kit, and timing where the
   class of the change owes it.
7. **Output.** One line a person can read, and `--json` for the unit that will call it. Exit 0 proven, 1 any other
   verdict, 2 nothing was graded.
8. **The caller's clone is never written.** Runs happen in copies under a work directory outside the repository, and
   the copies go when the run ends.

## The kit

A `kit.toml` that govkit's selfcheck accepts, registered in `tools/govkit/registry.toml`; a README; a self-test in a
file of its own, withheld from adopters and run by a held `selftests` leg, as the sibling kits do; a help page
`help/improve.md` with its usage rows and index line; the runbook section. `tools/branch-reconcile/kit.toml` is the
model, `layer.observability` the layer. No core kit imports or requires it.

## Limits

- Python standard library only, Windows and POSIX, the repository's interpreter floor.
- Every subprocess bounded, git and the tree kill included, which the judge leaves open. The blocks of `tools/lib` are
  carried inline and held by the parity table.
- The self-test is short: its plants use a small fixture repository, never this one. The builder observes each arm
  with a direct check, since no held suite runs in a pass.
- Each verdict above has a planted commit in the self-test, seen to give another verdict when its rule is broken.
- A child that is not Python is not counted. The command says so and claims nothing about it.
- The observer also counts the opens of each path, which unit 2 needs for files opened more than once.

## Acceptance to spec

The four planted cases of the build brief's first acceptance line; a plant for every other verdict; one real commit of
aKeenWhetstone's arms graded again to the class it had; the caller's `git status` unchanged by a run; govkit's
selfcheck green over the new kit.
