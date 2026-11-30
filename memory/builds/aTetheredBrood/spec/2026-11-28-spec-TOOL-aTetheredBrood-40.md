# TOOL-aTetheredBrood-40 — who sends SIGHUP to the Git Bash identity read inside the full bar

**Status:** CLOSED · rev-1 · 2026-11-29 · node a · Tier-1 · base 05325035 · streams tooling · order 15 · ratified 2026-11-29

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md](../build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md) | research | — |
| [2026-11-28-build-TOOL-aTetheredBrood-40-bisect.py](../build/2026-11-28-build-TOOL-aTetheredBrood-40-bisect.py) | research | — |
| [2026-11-28-build-TOOL-aTetheredBrood-40-conkill.py](../build/2026-11-28-build-TOOL-aTetheredBrood-40-conkill.py) | research | — |
| [2026-11-28-build-TOOL-aTetheredBrood-40-probe.py](../build/2026-11-28-build-TOOL-aTetheredBrood-40-probe.py) | research | — |
| [2026-11-28-build-TOOL-aTetheredBrood-40-targets.py](../build/2026-11-28-build-TOOL-aTetheredBrood-40-targets.py) | research | — |
| [2026-11-29-build-TOOL-aTetheredBrood-40-red-fix-10.md](../build/2026-11-29-build-TOOL-aTetheredBrood-40-red-fix-10.md) | red-fix | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-40-1-researcher.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-40-1-researcher.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-40-2-researcher.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-40-2-researcher.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-40-brief.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-40-brief.md) | research | — |
| [2026-11-29-prompt-TOOL-aTetheredBrood-40-1-spec-writer.md](../prompts/2026-11-29-prompt-TOOL-aTetheredBrood-40-1-spec-writer.md) | log | — |
| [2026-11-29-prompt-TOOL-aTetheredBrood-40-spec-brief.md](../prompts/2026-11-29-prompt-TOOL-aTetheredBrood-40-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Find what ends the Git Bash identity read with SIGHUP (exit 256) inside a full bar on node a, so the
leak shapes leg can read its verdicts there. Name the sender, or the condition that makes Cygwin
raise SIGHUP, with a test that reproduces it and one that removes it. This is a research unit: its
product is the record `build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md` and the
instruments beside it, and it writes no repository file of its own.

## 2. Scope (IN)

- **S1** — Item 1. Reproduce inside the runner with the least of the bar. Run
  `tools/run-gates/run-gates.sh` with a leg manifest that holds the leak shapes leg alone, then the
  leg beside the legs that run with it in the bar's chunk. Find the smallest set that turns the read
  blind. Observed by AC1 and AC2.
- **S2** — Item 2. Find the sender, or the condition: a HUP-trapping canary process beside the read,
  per-process exit status, and what the runner does around a leg (`timeout`, process groups, its
  traps, its teardown reap). Observed by AC1 and AC2.
- **S3** — Item 3. Name the candidate fixes and the test that could reject each one, as
  `build/2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md` did. NOT OBSERVED: the brief's
  acceptance grades the cause and the figures, and names no observation of the candidate table.

## 3. Non-goals (OUT)

- Any edit to the repository.
- Any change to the runner, `tools/loop/position.py` or `tools/memory-tree/routed_commits.py`.
- Any process of this machine ended but the fixtures the research starts.

## 4. Design

### Where the record was read

At `05325035`, the run branch's head. Neither `main` at `065b05ce` nor `origin/main` at `f0320427`
holds the record or its instruments, so the base is the run branch. Commit `6482aa96` added the
record and the four instruments, and `d7bebb0b` completed the record.

### The method

The brief is `prompts/2026-11-28-prompt-TOOL-aTetheredBrood-40-brief.md`, and its owner confirmation
reads "Research SIGHUP first". Each live probe is a one-leg bar of `tools/run-gates/run-gates.sh`,
started by the main loop in a scratch clone, so no run touches this worktree. The instruments are
kept beside the record so a later pass can re-run any probe:

| instrument | what it runs |
|---|---|
| `build/2026-11-28-build-TOOL-aTetheredBrood-40-probe.py` | the canary and body probe |
| `build/2026-11-28-build-TOOL-aTetheredBrood-40-bisect.py` | one shell per body variant |
| `build/2026-11-28-build-TOOL-aTetheredBrood-40-targets.py` | one shell per target |
| `build/2026-11-28-build-TOOL-aTetheredBrood-40-conkill.py` | the console-host kill |

The brief's limitations bind every run: C1 to C9 of the build's prompt, and under C8 no bar subset
while another session's bar or lander runs on node a, and no leftover from the research.

The record recommends candidate F4.

### Files touched (estimate)

The research wrote no repository file. The main loop committed its record and instruments:

- `memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md`
- `memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-probe.py`
- `memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-bisect.py`
- `memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-targets.py`
- `memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-conkill.py`
- this spec's Status cell, which the main loop sets
- `memory/builds/aTetheredBrood/README.md`, the rendered brief that shows that cell

## 5. Acceptance criteria

The research record `build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md` is the evidence
each criterion reads. Each probe runs from the repository root. `pins` splits a record into its
paragraphs, bullets and table rows, with inline code removed. It holds each block quoting a count of
the form `<n> of <m>` or a number before a word of `FACT_UNITS` in `tools/playbook/writing_practice.py`,
and names each such block that carries neither PINNED nor DERIVED:

```bash
pins() { python -B - "$1" <<'EOF'
import re, sys
sys.path.insert(0, "tools/playbook")
import writing_practice as w
blocks, cur = [], []
for line in open(sys.argv[1], encoding="utf-8"):
    text = w.CODE_SPAN_RE.sub(" ", line).strip()
    if not text or text.startswith(("#", "|", "- ")):
        blocks += [" ".join(cur)] if cur else []
        cur = [text] if text.startswith("- ") else []
        blocks += [text] if text.startswith("|") else []
    else:
        cur.append(text)
blocks += [" ".join(cur)] if cur else []
held = [b for b in blocks if re.search(r"\b\d+ of \d+\b", b) or w.FACT_RE.search(b)]
loose = [b for b in held if not re.search(r"\b(PINNED|DERIVED)\b", b)]
print("pins\t%d figure blocks, %d unpinned" % (len(held), len(loose)))
for b in loose:
    print("unpinned\t" + b[:100])
sys.exit(1 if loose else 0)
EOF
}
```

- **AC1** — When
  `grep -n -E '^## (Settled|Not settled)$' memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md`
  runs, it prints both headings. The record says what it settled, and says the cause was not found
  and what was ruled out.
  Red when: the record names no cause and no ruled-out condition, so the grep prints neither
  heading and exits 1.
- **AC2** — When
  `pins memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md`
  runs, it prints `0 unpinned` and exits 0.
  Red when: a figure stands without its pin. A copy of the record with ` (PINNED, run b3)` cut from
  its line prints one `unpinned` block and exits 1.
  figure: the record read five figure blocks, none unpinned, and the cut copy read one unpinned
  block (PINNED, node a, 2026-11-29, one run each).

### What the probes do not check

- Whether a pin names the run that measured its figure. `pins` reads that a pin is there.
- A figure spelled another way, such as a count of runs in prose or a number written in words.
- Whether the sections AC1 finds hold what their headings say. A reader of the record judges that.

## 6. Gates

The research runs no gate and adds no arm. The main loop's close reads the record under the legs
below. The two recall floor legs are owed because the research record trips their guard.

`memory hygiene` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

## 7. Open questions

- **F1 — Which `order` does this unit's header carry?** The brief asks for an order before unit 42's
  16 that no other spec of this build declares. Every integer from 1 to 15 is already declared, by
  units 2 and 4 at 1, 3 at 2, 5 and 6 at 3, 1 and 8 at 4, then 7, 9, 10, 11, 12, 13, 18, 21, 22, 23
  and 24 at 5 to 15. The verb takes a positive integer only
  (`tools/memory-tree/gen_build_index.py#_parse_order`), so the two asks cannot both hold.
  - `order 15`, shared with TOOL-aTetheredBrood-24. It keeps the unit before 42, whose spec consumes
    the record's F3. The step becomes a two-unit group, as steps 1, 3 and 4 already are. This header
    carries it.
  - No `order` verb. Nothing collides, and the README lists the unit as unordered, so the build order
    no longer says it came before 42.
  - Renumber units 41, 42 and 43 up by one and give this unit 16. Those specs are CLOSED and frozen,
    and editing them is outside this unit's one file.
  - Recommendation: `order 15`. It keeps the sequence the brief wants, and a shared step is the
    build's existing shape.
  RESOLVED (agent, 2026-11-29, delegated): order 15, shared with TOOL-aTetheredBrood-24, which keeps
  this unit before TOOL-aTetheredBrood-42. The main loop kept the value this header carries.
  options: order 15 > no order > renumber · pick: order 15 · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-29 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a research record proving each figure carries a pin, and a spec for a research unit that ran without one"`
  ranked record and unit readers only. No existing seam fits beyond the one `pins` reuses:
  `writing_practice.py`'s `FACT_RE` and `CODE_SPAN_RE`, the pinned-facts arm's own definitions, read
  as they stand. The task's reuse names, `census.py`, `scope.py`, `reap.py`, the procmon hook,
  `scratch-guard.js`'s `checkPollWait` and `scanCommandHeads`, the runner's teardown reap and the
  unattended process ledger, are what the research read, and this spec edits none of them.
- Recall terms used: `SIGHUP exit 256 Git Bash identity read leak shapes blind tether research pinned-facts spec H1 check 21`
