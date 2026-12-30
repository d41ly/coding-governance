# TOOL-aForeignRunner-1 — the two cause plants seen red, then green

**Serves:** journal TOOL-aForeignRunner-1
**Caused-by:** TOOL-aForeignRunner-1

The main loop took these readings on node `a` in a fresh clone at the pass commit, by the two plant commands and no suite. Each break was
one edit of `record_causes.py`, read, and taken back.

- `check_causes` back on the door's question: `cause-not-local` fails in `none` and `other`.
- `read_drained_roots` back on it: the same.
- `check_native_root` back on it: the same.
- The class test dropped: `cause-malformed` fails in `none` and `other`.
- Any binding read as the build's node: `cause-not-local` fails in `other` alone.

After the fix pass of the closing review's first round, `a1e3b5ac`, in a fresh clone at that commit:

- The bound of a binding's header dropped: `cause-not-local` fails in its state `card` alone.
- The trailer read cut: `cause-in-trailer` fails in every state.
- The claim's prefix misread: `cause-not-local` fails in every state.

**Evidences:** TOOL-aForeignRunner-1

- seen-red — `memory-hygiene self-test` — red `cfaf8d46` — green `cfaf8d46` — in `tools/memory-tree/record_causes.py`, one at a time: each of the three graders back on `check_cause_target`, the class test dropped, any binding read as the build's node
- seen-red — `memory-hygiene self-test` — red `a1e3b5ac` — green `a1e3b5ac` — in `tools/memory-tree/record_causes.py`, one at a time: the header bound dropped, the trailer read cut, the claim prefix misread
