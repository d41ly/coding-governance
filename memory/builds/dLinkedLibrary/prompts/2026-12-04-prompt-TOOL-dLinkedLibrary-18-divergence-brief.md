**Serves:** journal TOOL-dLinkedLibrary-18
**Caused-by:** TOOL-dLinkedLibrary-18

# Revision brief — TOOL-dLinkedLibrary-18 rev-6, the builder's divergence at its first pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md` (rev-5) so it can be
built as written. Its builder (Workflow run `wf_a4d04684-b06`) returned a divergence before its first edit,
over HEAD `1adac31e6`, and wrote nothing. Each item below is the builder's evidence; re-verify each at HEAD
before folding it, and fold every one that holds in this one revision. Forks are settled under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18): record each as an §8 item RESOLVED (agent).

### Items

- **D1 — lexicon.** `python tools/lexicon/lexicon.py --suggest <name> --as py.function` refuses
  `is_marker_line` (answer: `check_marker_line`), `find_pair` (answer: `scan_pair`, the canon's verb is
  `scan`), and `splice_region`, `iter_regions`, `iter_family` (unruled verbs); `--as sh.function` refuses
  `region_nth` (unruled verb). `.lexicon.conf`'s `VERB_OFFENDER_PIN` is a two-sided equality, so every
  inlined copy of an offending name moves that leg red. Pick names the lexicon accepts for every minted
  function (ask it for each), or state why a pin move is the better answer and put `.lexicon.conf` in Files
  touched. List every renamed name in the §9 line: units 17, 23, 41, 45, 52, 54, 56 and 64 consume them by
  name, and the main loop folds the new names into those units' briefs.
- **D2 — the install-site scan.** `tools/codebase-map/selftest.py#_test_install_sites` asserts that an
  indented `// >>> helper` opener and an opener with no closer both count as installs; S6's re-point of
  `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE` to the strict family reader inverts both and turns the
  `codebase-map kit selftest` leg red. That scan counts openers and reads no region. Either keep its verdicts
  (and say how), or move the row to §3 with the other marker finds that slice no text, naming who owns it.
- **D3 — `_marker_index`.** `tools/memory-tree/gen_build_index.py#_marker_index(lines, mark)` returns the
  first match or `None`, and its callers rely on that (`insert_region`, the render loop's absence tests,
  `slot_violations`). It cannot be a thin caller of the two-marker pair finder, which raises on an absent
  pair. Say what it calls instead, the marker predicate being the evident answer.
- **D4 — AC8 and the census.** At this pass's tip the §4 query hits sites outside §4's table that §3 hands
  to `TOOL-dLinkedLibrary-43`, so `region census — 0 site(s) outside the factory` cannot print here, and
  F5(b)'s standing census arm would be red at the close if it asserts 0 over the tree. Restate AC8 and the
  `New arm:` line so this pass observes the planted-find half, and say what the standing arm asserts until
  unit 43 completes the population (an exclusion list, a pinned count that only shrinks, or the arm owed to
  43); re-settle F5 if its answer moves.
- **D5 — the suite where `tools/lib` is absent.** S8 makes `tools/memory-tree/marker-contract.test.sh`
  grade the factory's three files in `tools/lib`, but that suite ships in the memory-tree kit and `tools/lib`
  ships to no adopter. Say what the suite does where `tools/lib` is absent: skip loudly, or grade the in-kit
  copies.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`; write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. The status stays `INPROGRESS`.

### Acceptance

- The spec is at rev-6 with a §9 line naming D1 to D5 and this brief, and every item either folded or
  answered in §8.
- Files touched and §7 match the revised scope; `python tools/check-spec-tokens.py` resolves the spec's names.

### Gates

Run no gate leg, no suite, no bar. Verify each fold by a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Re-opening F1 to F4 beyond what D1 to D5 move.
