# DEPL-dShippedRelease-66 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-66
**Caused-by:** DEPL-dShippedRelease-66

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon,
save one `--list` run of the checker over the tree before the first edit, which printed the retired legs as hits. Each
line below was seen by calling the changed checker in process, over a scratch repository or over the tree's live specs.
OWED names what the main loop has still to observe.

**Evidences:** DEPL-dShippedRelease-66
- AC1 — `ended-leg join` — over the scratch repository the line counts the held token, its spec and its row, no `[leg]` hit
  prints, and `--list` names the token as `NEAR [ended]` with its date, unit and successor. Over the tree, whose manifest
  has already lost the sixteen legs of `DEPL-dShippedRelease-10`, `scan_live_spec` returns no `[leg]` hit on a retired name
  for any live spec, and each row of `memory/project/ended-legs.txt` holds a token.
  OWED: the checker's own run over the tree, the leg `spec tokens (a spec's own names resolve)`. It stays red on the
  deleted path `tools/check-kit-versions.sh` until `DEPL-dShippedRelease-100` lands.
- AC2 — `[leg]` — a copy of the spec dated the day after the row's `ended-on` prints the hit, with the retirement and the
  successor in its reason. With the date compare taken out of `scan_live_spec` the same probe printed no hit.
- AC3 — `ENDED` — a row naming a leg the manifest holds, a row no live spec names, a malformed date, a day no calendar holds,
  a successor absent from the manifest, a short row and a second row of one leg each print it and exit 1.
- AC4 — `memory/project/spec-token-waivers.txt` — `git diff --stat 3059df0e73` over it prints nothing at this pass's tip.
  OWED: the same command at the close.

**The arms.** The spec's one `New arm:` line is the ended-leg block of `tools/check-spec-tokens.test.sh`, with two steps of its
incremental-mode arm. The suite has not been run, so each is OWED its red and its green. The staged breaks are in
the block's comment. Seen by probe: with the rows left out of `derive_spec_context`, a cached run over a moved row
differs from the plain run, and with them in it the two are byte-equal.
