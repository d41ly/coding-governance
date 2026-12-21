# TOOL-dWellOiledMachine-98 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-98
**Caused-by:** TOOL-dWellOiledMachine-98

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `29e21c98c`. It writes no product path: by S1 and S3 the predicate
is this spec's own §4 text, and spec 95 is CLOSED and stays frozen. This pass observes AC1 to AC6 at HEAD on
2026-12-18 and closes the spec. `<spec N>` is the spec §6 names. Every call below ran from the repository root
after `eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' <spec 98>)"`.

**Evidences:** TOOL-dWellOiledMachine-98
- AC1 — `grep -c '^check_amended_before_built() {'` printed `1` over `<spec 98>`, and `0` over `<spec 95>`,
  `<spec 96>` and `<spec 97>` each; `type check_amended_before_built` printed `check_amended_before_built is a function` (PINNED 2026-12-18).
- AC2 — `grep -c -- '--format=%s <BASE>..HEAD |'` printed `0` over `<spec 96>` and `0` over `<spec 97>` (PINNED 2026-12-18).
- AC3 — `check_amended_before_built 90 95 999` exited 1, and `check_amended_before_built 90 999 90` exited 1
  (PINNED 2026-12-18). Not a predicate that can only refuse: AC6's calls exit 0 on the same tree.
- AC4 — `for c in cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6; do git merge-base --is-ancestor 24ceb3147 $c || echo $c; done`
  printed nothing (PINNED 2026-12-18).
- AC5 — `check_amended_before_built 97 105 94 2>&1 | grep -c "found no python launcher"` printed `0`, and
  `grep -c 'lib%/\*}/../lib/resolve-python.sh'` over `<spec 98>` printed `1` (PINNED 2026-12-18). The call itself
  exited 0 with nothing on stderr: unit 94 has built since §4's wave 5a evidence, which read no build commit.
- AC6 — `check_amended_before_built 90 95 90` exited 0 and `check_amended_before_built 93 95 90` exited 0, and
  `grep -c "read_attribution_tokens --rev[e]rse"` over `<spec 98>` printed `0` (PINNED 2026-12-18). Each call
  took about 3 s (PINNED 2026-12-18).

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
Setting spec 98 CLOSED leaves the build's renders stale; this dispatch does not declare them, so the main loop
re-renders them.
