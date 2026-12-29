# Unit brief — KICK-aFullMint-2: a change that moved version markers alone owes no manifest audit

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

The build's brief is `2026-12-29-prompt-TOOL-aFullMint-1-brief.md` in this folder. It holds the goal, the acceptance and the limits. This file adds what the main
loop read and measured at b917efc76f on 2026-12-29, so the writer need not do it again.

## What the records say

- `TOOL-aMendedFleet-65` §3 left the re-stamp out of the mint: the lander moves a watched file and cannot audit the claims the
  stamp vouches for.
- `TOOL-aMendedFleet-108` files the gap and offers two remedies: a watched change that moves only marker lines owes no audit,
  or the lander names the owed stamp before the bar runs. This unit takes the first and closes that ask.

## The recommendation: no machine writes the stamp

The stamp says somebody re-read the manifest's claims. A lander that writes it says so without having done it, needs a commit
sha the rewritten `--prepare` merge does not have yet, and repairs only the lander's own writes. The check is where the fault
is: check 5 of `skills/session-kickoff/manifest-check.sh` counts a marker move as drift. Teach it that such a change is no
drift, and both landing paths, a hand-made version commit and an adopter's `govkit update` are all covered, with no stamp
moved. The owner's request asks for a safe re-stamp; the spec records in its open questions why this meets it better.

## What check 5 does today

`W` is `git rev-list -1 <stamp sha>..HEAD -- <watch paths>`, and it must be an ancestor of, or equal to, `S`, the newest commit
that changed the `last-audit` value. At 1c1da64da2 `W` is the mint commit, and the only lines it changed in watched files are:

    <!-- gov:kit memory-tree@2.217 -->
    KIT_MEMORY_TREE_VERSION=2.217   # gov:kit memory-tree@2.217 — engine identity; ...

Every watched file that carries a version keeps it on a line that also holds the marker: those two,
`tools/run-gates/run-gates.sh@6f13c422:46` and `skills/session-kickoff/manifest-check.sh@664af1fc:72`, whose value is in quotes.

## The rule to specify

A changed line pair is version-only where both lines hold the same `gov:kit <id>@` markers, and the two are equal once
each line's own marker number is replaced wherever it stands on that line. So `KIT_X=1.4 # gov:kit x@1.4` to `1.5` twice passes. A line
whose marker moves together with any other text or number does not. A diff is version-only where every changed pair is, with
the same number of lines out and in. An added or removed line, file, mode change, rename, binary file or missing final newline is content.

- Walk the candidates newest first. The first one that `S` covers ends the check green, as today. One that `S` does not cover
  is passed over only where it is version-only, else the check is red, as today. A green tree then costs no more than now.
- **Merges matter.** `--prepare` folds the raised versions into the merge commit, so `W` is that merge and has no plain diff.
  Compare it with each parent over the watched paths: it is version-only where it is equal to, or version-only against, at
  least one parent, over all watched paths together. That is git's own rule for leaving a merge out, with the markers set
  aside. A merge that combines real watched changes of both sides still owes a stamp, as today.
- **A git call that fails must not read as an empty diff**, which would be green. The diff must ignore the user's settings
  for external diff tools, text conversion, colour, prefixes, renames and context.
- **The staged form of check 5** has the same fault for a version commit made by hand. Decide it by the same function.
- The kit ships to adopters: bash and the tools the file uses already, awk among them, CR and case safe on Windows.
- Check 9 counts commits to watched files, a marker move included. It is outside this unit; file an ask if the count is at risk.

## Tests and texts

- Arms in `skills/session-kickoff/manifest-check.test.sh`, beside arms 10 to 18: a marker-only commit is green; a marker plus
  another line is red; a marker line whose other text or another number moved is red; a real change under a later marker-only
  commit is red; the merge form green, and the merge form with a real change red; the staged form both ways; a file added and removed.
  The suite is a slow one that only the owner's typed opt-in starts, so say how the arms are run alone and seen red.
- The remedy texts of check 5 and of its staged form, and the file's header.
- The header of `tools/push-main.sh`: the sentence that says the mint does not re-stamp, so that a minted carrier still reds C5, is
  false after this unit. The same header says what `mint` raises; make it hold for TOOL-aFullMint-1 too, kits its own writes moved
  included. This unit alone edits that file, comments only.
- Any other text that says a landing's version change needs a re-stamp: search `help/`, `skills/session-kickoff/`,
  `WIRE-INTO-PROJECT.md`, `memory/guides/` and the templates behind them. Closed specs and records stay as they are.
- `skills/session-kickoff/manifest-check.sh` is on the manifest's watch line, so the pass commit carries the re-stamp of
  `memory/guides/SESSION-KICKOFF.md` after re-reading the claims drawn from it.
