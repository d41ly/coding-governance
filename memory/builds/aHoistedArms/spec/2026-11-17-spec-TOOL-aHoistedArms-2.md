# TOOL-aHoistedArms-2 — `KEEPALIVE_INTERVAL` defaulted in the driver's init block

**Status:** CLOSED · rev-1 · 2026-11-17 · node a · Tier-1 · base 8eda4a5a0 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md) | research | TOOL-aHoistedArms-1 TOOL-aHoistedArms-3 |
| [2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md](../reviews/2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md) | diff-review | TOOL-aHoistedArms-1 TOOL-aHoistedArms-3 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/unattended/unattended.sh` reads `KEEPALIVE_INTERVAL` in `print_wake` and never defaults it,
so the driver suite's init-block arm names it undefaulted on main. `KEEPALIVE_INTERVAL=""` joins the
init block, the arm's population goes green, and the wake line's cadence stays what the conf says.

## 2. Scope (IN)

- **S1** — `KEEPALIVE_INTERVAL=""` sits in the driver's contiguous init block, on the line that
  holds `KEEPALIVE_CREATE=""` and `KEEPALIVE_DELETE=""`, after `KEEPALIVE_DELETE=""`. Observed by
  AC1.
- **S2** — The cadence `print_wake` prints is unchanged for a conf that declares the key, a conf
  that blanks it, and a conf that omits it. Observed by AC2.

## 3. Non-goals (OUT)

- No edit to `print_wake`, its header comment, the kit's `.unattended.conf.example`, the suite or
  any `help/` page. `help/idle-wake.md` already says the cadence is `KEEPALIVE_INTERVAL` from
  `.unattended.conf`, or `undeclared` when that is blank (`help/idle-wake.md@43165f60:49`).
- No static checker and no suite edit. Both are TOOL-aHoistedArms-1's, which builds after this unit
  and reads the init block this unit extends as text.
- No other undefaulted key. The probe in AC1 names only `KEEPALIVE_INTERVAL` at the base.
- No kit version bump by hand. The lander's mint moves the kit version.

## 4. Design

### What the code does today

Read at `8eda4a5a0`, the driver's blob `eb3b617a`.

- The init block is lines 699 to 705 (`tools/unattended/unattended.sh@eb3b617a:699`). It opens
  with `MEMORY_ROOT=memory; ` and ends at the comment on the next line, which is where the suite's
  awk read stops (`tools/unattended/unattended.test.sh@b17667af:2327`). `KEEPALIVE_CREATE` and
  `KEEPALIVE_DELETE` default on line 700 (`tools/unattended/unattended.sh@eb3b617a:700`).
- The conf is sourced after the block (`tools/unattended/unattended.sh@eb3b617a:763`), so a key the
  conf declares overrides its default.
- The one read is `cad=${KEEPALIVE_INTERVAL:-undeclared}` in `print_wake`
  (`tools/unattended/unattended.sh@eb3b617a:8883`). A blank value and an unset one print
  `undeclared` alike.
- The suite's arm iterates the keys of `tools/unattended/.unattended.conf.example`, keeps those the
  driver reads outside a comment, and names each one absent from the block
  (`tools/unattended/unattended.test.sh@b17667af:2330`). The example declares the key
  (`tools/unattended/.unattended.conf.example@19d83849:135`).
- Measured at `8eda4a5a0` with the arm's own loop as text: `checked=52 undefaulted: KEEPALIVE_INTERVAL`.

### The change

One assignment, `KEEPALIVE_INTERVAL=""`, appended to line 700 after `KEEPALIVE_DELETE=""`, with the
`; ` separator its neighbours use. The block stays contiguous and gains no comment line, so the
awk read still covers every line of it.

### What changes and what does not

A conf that declares the key, blanks it or omits it prints the same cadence before and after,
because the conf is sourced after the block and `:-` treats blank and unset alike. One input does
move. A `KEEPALIVE_INTERVAL` exported in the caller's environment, with no conf line, printed that
value before and prints `undeclared` after. No caller in the tree exports it: `git grep` at
`8eda4a5a0` finds the key only in conf files, templates, the adopter and test fixtures that write
it into a conf. This matches every sibling key in the block and the help page's statement that the
value comes from the conf.

### What the check does not check

- AC1 reads the block as text. It does not prove the default is reached on every path: a verb that
  ran before line 700 would not see it, and no verb does.
- AC2 evaluates the real init block and the expansion in a bare shell. It does not run `--wake`,
  whose fixture needs a run-state file. The wake arms of the suite cover that path, and no pass runs
  them.

### Inventory

No file, function, flag or key is minted. `KEEPALIVE_INTERVAL` is an existing conf key.

### Files touched (estimate)

- `tools/unattended/unattended.sh`

### Alternatives rejected

- **A new line for the key.** A fourth key family on its own line adds a line to the block for one
  assignment, and the keepalive pair's line already names its siblings.
- **Dropping the key from the suite's population.** The driver does read it, so the arm would be
  wrong, not quieter.

## 5. Acceptance criteria

The probes run from the worktree root. `$SCRATCH` is the run's scratch directory, spelled absolute.

- **AC1** — When the init-block probe below runs, it prints `checked=52 undefaulted:` with nothing
  after the colon.
  ```bash
  S=tools/unattended/unattended.sh; E=tools/unattended/.unattended.conf.example
  ib=$(awk '/^MEMORY_ROOT=memory; /{f=1} f{ if ($0 ~ /^[A-Za-z_][A-Za-z_0-9]*=/) print; else exit }' $S)
  c=0; u=""; for k in $(sed -n 's/^\([A-Z_][A-Z_]*\)=.*/\1/p' $E); do
    sed 's/[[:space:]]#.*$//; /^[[:space:]]*#/d' $S | grep -q "[^A-Z_]$k" || continue
    c=$((c+1)); case "$ib" in *"$k="*) ;; *) u="$u $k";; esac; done; echo "checked=$c undefaulted:$u"
  ```
  Red when: `KEEPALIVE_INTERVAL=""` is absent from `tools/unattended/unattended.sh`'s init block,
  or sits below a comment line that ends the block; it then prints
  `undefaulted: KEEPALIVE_INTERVAL`.
  figure: 52 is PINNED at `8eda4a5a0`; a key added to the example by another unit moves it, and
  only the empty tail is the criterion.
- **AC2** — When the cadence probe below runs at the base and at the pass's commit, it prints the
  same three lines both times: `cadence every 10 minutes`, `cadence undeclared`,
  `cadence undeclared`.
  ```bash
  for conf in 'KEEPALIVE_INTERVAL="every 10 minutes"' 'KEEPALIVE_INTERVAL=""' '# none'; do
    printf '%s\n' "$conf" > "$SCRATCH/k.conf"
    bash -c 'eval "$1"; . "$2"; echo "cadence ${KEEPALIVE_INTERVAL:-undeclared}"' _ "$ib" "$SCRATCH/k.conf"
  done
  ```
  `$ib` is AC1's block, read from the tree under test, and the expansion is `print_wake`'s.
  Red when: the default is non-empty, so the omitted-key conf prints that default instead of
  `undeclared`.

## 6. Gates

`lexicon naming predicates` · `shell hygiene (a loop fed by a command substitution)` · `scratch-guard self-test` · `tier2-review self-test` · `spec tokens (the pass's own spec)`

No arm is added or moved: the suite's init-block arm is the population this unit makes green, and
TOOL-aHoistedArms-1 owns its move. The close runs the bar once, after the last unit is terminal.
This spec's author ran no gate but the spec-token checker's `--spec` over this file.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-17 · initial draft from brief `2026-11-17-prompt-TOOL-aHoistedArms-1-brief`,
  item 4. Grounded at `8eda4a5a0`.

## 9. Reuse audit

The seam is the init block itself (`tools/unattended/unattended.sh@eb3b617a:699`), where every
sibling key defaults; no existing seam fits better, since the change is one assignment in it.
`tools/codebase-map/reuse_lookup.py` was run once for the build, per the brief, and returned only
name-stem matches.

Recall terms used: parity table verb row derived population arm static leg suite cost hostile-value matrix init block default.
