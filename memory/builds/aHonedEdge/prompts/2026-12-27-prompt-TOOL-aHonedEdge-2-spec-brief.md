# Spec brief — TOOL-aHonedEdge-2: the measurements and the pick

**Serves:** research TOOL-aHonedEdge-2
**Caused-by:** TOOL-aHonedEdge-2

## What it is

`python tools/improve/measure.py <base>..<head>` reads the code files a range touched, with commands only, and prints
one ranked pick: the files the improver is to read, and why each is on the list.

The seams are in the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`: read it whole before the design.

## What it has to do

1. **Population.** The code files the range changed that still exist at its head, by the trial replay's code pattern,
   less tests, fixtures and waiver lists. A file with no command that can prove a change is listed apart as
   `no command`, and is never picked: nothing found there could land.
2. **Readings, cheapest first.** From git and the source: net lines added, process launches added, definitions nobody
   in the tracked tree refers to. From a run of the file's own commands at the base and at the head: processes
   started, files opened, and files opened more than once. The counting is `prove.py`'s, imported and never copied.
3. **Limits.** One table in the module, each with its source: 50 net lines is the replay's; the others are any
   increase of the build's own base, or any unused definition. The base is the range's, so no stored baseline is
   needed. If one turns out to be needed, it is a population of `tools/memory-tree/legacy_ledger.py`.
4. **The pick.** Files over a limit first, by how many limits they pass and then by touches in the last thirty days.
   Budget left goes to the other files by touches. The budget is four files, the number the trial tried.
5. **Two orders.** `--order aimed` is the above and the default. `--order plain` ignores every reading and ranks by
   touches alone, which is the plain closing look. The trial of unit 4 needs both from one command.
6. **Output.** A table a person can read, and `--json` with each file's readings, the limit it passed and its
   commands. The same range gives the same bytes twice, so times are never part of it.
7. **A reading that could not be taken says so.** It never reads as zero, and an empty population is said, never
   printed as an empty pick alone.

## Limits

- A command is run only where it qualifies by `prove.py`'s rule, and each run is bounded.
- It writes nothing in the repository.
- It files no ask and keeps no history: readings over code no build touches are Maintain's, dTendedCadence's.

## Acceptance to spec

On a fixture repository: a file over each limit is picked first and names it; a file with no command is listed and not
picked; the plain order ignores the readings; two runs print the same bytes; a command that cannot run gives
`not read`. On this repository: one landed build's range gives a pick, and its readings agree with `git diff --numstat`.
