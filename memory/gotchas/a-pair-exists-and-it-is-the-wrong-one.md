---
name: a-pair-exists-and-it-is-the-wrong-one
description: a scanner that pairs a delimiter with the next one of its kind finds a pair for a delimiter that opens nothing, and the span it then blanks is where the defect hides
kind: class
universal: false
cause: logic
language: javascript
platform: any
from: none — names its review by build and round, not by a review record and finding
gate: spawn-guard self-test
---

# A pair exists, and it is the wrong one

## Symptom

A scanner blanks quoted spans so prose cannot be read as code. It pairs a quote with the next quote
of the same kind on the line. Prose earlier on that line carries an apostrophe — `don't`, `won't`,
`it's`, `run 'em` — and that apostrophe pairs with the quote that opens a real string argument. The
span blanked between them is not a string. It is code, and it is the code the scanner was looking
for.

The tell is that a repair demanding a **matching pair** looks like it closes the class and does not.
An unpaired delimiter is one failure; a MISPAIRED one is another, and the second is invisible to
every fixture written for the first — because a fixture for "unpaired" carries exactly one quote, and
mispairing needs two.

## Where it bit

`tools/roles/spawn-guard.js`, the hook enforcing this repo's agent fan-out cap, in three of its string
views at once and defeating four of its five rules:

- rule 1 admitted a raw `parallel(` — `const re = /won't/; const r = await parallel([() => agent('a'), () => agent('b')])` exited 0
- rule 2's verifier-arity counter lost the `agent(` it counts
- rule 3 read a declared cap of `50` as the helper's default of `5`
- rule 5's ref-keyed-join ban stopped firing

Two closing-review rounds had already looked at that branch. `addc6169` repaired the unpaired case
and wrote *"needs a matching PAIR before it blanks anything, and so does this now"* — which was true,
and was the sentence that kept the class open for another release. The regression arm those rounds
left behind carries ONE apostrophe on its line, so it passes under the defect.

The second instance is `tools/unattended/check-arms-groups.sh`, the structural group linter, at
`TOOL-aGraftedHelix-38`. Its pass 1 frames a function by counting braces over lines with quoted
pairs blanked, one LINE at a time, so a single quote opening a program that spans four lines had no
partner on its line and blanked nothing. `check_helpers_hoisted` in
`tools/unattended/check-unattended.test.sh` carries `\(\) *\{` in such a program; that brace was
counted, the span never closed, every later line read as a function body, and the linter refused the
suite as `parsed 0 group(s)`: 16 failing arm lines. The repair carries the open quote to the next
line, and it met the class a second time on the way: blanking `"…"` pairs BEFORE `'…'` pairs, as the
shared `strip` does, pairs a double quote inside `sed -n 's/"a"\("b"\)/\1/p' "$f"` with the one
opening `"$f"`, swallowing the closing single quote between them, so the line read as opening a
string it closes. Measured, that moved one correctly framed span in
`tools/unattended/adopt-unattended.test.sh`; single-quoted pairs are now blanked first.

## The check

**Ask what the delimiter OPENS, not whether it has a partner.** A quote opens a string literal only
where one may legally begin: in JavaScript, never glued to the character that ends an expression, and
never after a bare word that is not a keyword. A partner test cannot reach that question.

Two consequences worth carrying into any scanner of this shape:

- **A fixture for "unpaired" does not cover "mispaired".** The mispairing needs a second delimiter on
  the same line, so the arm's name has to say SAME LINE and its fixture has to have two.
- **Correcting the pairing UN-HIDES everything else the wrong span was blanking.** Delimiters,
  comment openers and mode-switching characters all come back, and any consumer that reads across
  the line boundary — a paren balance, a bracket walk, a later comment strip — sees them for the
  first time. Three DENY-to-ADMIT moves were reproduced that way, by the fix, not by the defect. If
  the scanner's verdict matters, evaluate the rules over the OLD view as well and let a denial from
  either stand; that is monotone by construction and needs no argument about which characters moved.

Provenance: `TOOL-dMispairedQuote-1` and `TOOL-dMispairedQuote-3`, 2026-09-01.

Gated by `tools/roles/spawn-guard.test.sh`. The class arms are the ones named `mispaired quote: …`,
each carrying TWO quotes on the fan-out line and each with a control that removes the apostrophe;
`mispaired quote: SAME LINE is the load-bearing part` is the one that names the placement, because
the arm this class slipped past for a release put its single apostrophe on the line above. The
un-hiding half is gated by the `no-regress: …` arms and by the property arm over the tracked corpus.

The linter instance is gated by its own REFUSAL and its FRAME arms in
`tools/unattended/check-arms-groups.test.sh`: a span that runs unclosed to the end of the file, or
swallows a column-0 definition or `if in_shard` seam, exits 2 naming the function, the line it
opened on and the first line it swallowed, so a mis-framing the quote tracking still misses — a
multi-line double-quoted string or heredoc carrying a brace — is a named refusal rather than an
anonymous empty parse. Un-hiding applied here too: the corrected framing returns the gate suite's
own findings to the linter, which reports them.
