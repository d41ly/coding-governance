**Serves:** research TOOL-dFurnishedOrders-1
**Caused-by:** TOOL-dFurnishedOrders-1

# Brief: dFurnishedOrders's unbuilt specs cross-checked against dBoundRoles as built, group b

## The prompt

> Run a spec re-ground but do not resume any builds yet.

— the owner, 2026-12-03, who then chose the scope "Mixed depth": the spec-token hits fixed in all eleven unbuilt
chain builds, and a cross-read against the landed parents for the four builds whose parents have all landed.

## The brief

### Goal

Classify every assumption the specs below make about the named parent units as AGREES, MISMATCH or UNKNOWN UNTIL
BUILT, against the parent as it is built on this branch's HEAD, `7c685cecc`. No spec is edited by you: your rows
feed a spec writer's re-ground brief.

**The parent units of this group:** `dBoundRoles` units 1, 2, 4, 7, 11, 12, 13, 15, 17, 18, 20, 22, 23, 25, 26. The parent build has landed, so three sources state what it built,
in this order of authority:

1. The landed code and rendered files the parent unit's spec names under its Files touched heading. A claim about
   a verb, a flag, a path, a function, a policy key, an exit code, a printed line or a record's shape is checked
   against the code, never against a spec's account of it.
2. The parent unit's deviation records, `memory/builds/<parent>/build/*-<unit id>-deviation-*.md`, and its red-fix
   and divergence records beside them: each states a departure from the spec the child may have read.
3. The parent unit's spec at HEAD, its revision lines first. `git diff 598a7650f HEAD -- <parent spec>` shows what
   moved since this build's last cross-read at `598a7650f`, and `git show 598a7650f:<parent spec>` reads it as the
   child last read it.

**The population, by citation.** A probe found each parent unit below named by the listed specs of this build, outside
their generated regions. The probe is a text match: verify each hit, and a hit that carries no assumption (a bare
mention, an edge line that only orders the units) is counted in your return and is no row.

- `TOOL-dBoundRoles-1`: specs 5, 8 to 9, 12, 15, 22, 32, 42
- `TOOL-dBoundRoles-2`: specs 2, 5, 7 to 8, 12, 15, 19, 22
- `TOOL-dBoundRoles-4`: specs 2, 9, 12, 17
- `TOOL-dBoundRoles-7`: specs 6, 14
- `TOOL-dBoundRoles-11`: specs 7, 16, 27 to 28
- `TOOL-dBoundRoles-12`: specs 1
- `TOOL-dBoundRoles-13`: specs 1, 5 to 7, 10, 14, 37, 42
- `TOOL-dBoundRoles-15`: specs 5, 8 to 9, 15
- `TOOL-dBoundRoles-17`: specs 2, 6, 10 to 11, 17, 19 to 20
- `TOOL-dBoundRoles-18`: specs 8, 32, 41, 45
- `TOOL-dBoundRoles-20`: specs 5, 9, 29
- `TOOL-dBoundRoles-22`: specs 2
- `TOOL-dBoundRoles-23`: specs 4, 18, 20
- `TOOL-dBoundRoles-25`: specs 6, 14
- `TOOL-dBoundRoles-26`: specs 7, 15, 24, 37, 42

The spec files are `memory/builds/dFurnishedOrders/spec/*-spec-TOOL-dFurnishedOrders-<n>.md`, and a parent's are
`memory/builds/<parent>/spec/*-spec-<FAMILY>-<parent>-<n>.md`. Read every mention of a listed parent unit in each
spec, with the sentence around it, then check it against the three sources.

**Verdicts.**

- **AGREES:** the parent as built does what the assumption says.
- **MISMATCH:** the parent as built does something else. The classes that turned up in the earlier cross-reads:
  a renamed or moved file, verb, flag, function, key or leg; a changed argument list, output line or exit code;
  a parent section renumbered or a line citation that now points at other text; a fork the parent resolved
  another way; a behaviour a deviation or red-fix record changed; a parent unit that ended DEFERRED or WONTDO, so
  what the child reads from it does not exist; a thing the child plans to build that the parent already built.
- **UNKNOWN UNTIL BUILT:** neither the parent as built nor the child's spec decides it.

A line citation into a parent spec or a code file that still points at the right text AGREES; say so only in the
count. One that points at other text now is a MISMATCH whose change is a citation by section or by symbol.

**Return.** Your return object's `findings` list holds one entry per MISMATCH and per UNKNOWN UNTIL BUILT row,
each an object with these keys: `spec` (the child spec's number), `parent` (the parent unit id), `verdict`,
`assumption` (the child's sentence, quoted, with its heading), `asBuilt` (what the parent built, quoted or
described, with the file and symbol or the record that shows it), `change` (one or two sentences: the revision
the child spec needs, or for UNKNOWN the question its build run must settle), and `cause` (the commit or record
that moved the parent, or `pre-existing`). Add one last entry `{"counts": ...}` giving, per child spec, the
number of assumptions checked and the number that AGREES, and listing the hits that carried no assumption. An
AGREES row is never an entry. `outcome` is `findings` when any MISMATCH or UNKNOWN row exists, else `clean`.

### Non-goals

- No write anywhere in the repository, no gate, no suite and no self-test. A probe that needs a file writes it
  under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/rev-dFurnishedOrders-b/` and nowhere else, and deletes nothing outside that folder.
- No review of the child specs' own design, wording, sizes or acceptance criteria, and no finding on a
  spec-token hit (a leg line, a moved path the checker names): a separate token pass fixes those.
- No parent unit outside the list above, and no child spec outside the population.
- No fork opened or re-opened: a fork the owner's picks resolved stays resolved as written.
- A parent's spec or record that looks wrong is a sentence in the `asBuilt` of the row it touches, never a
  finding of its own.
