# TOOL-dWellOiledMachine-73 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-73
**Caused-by:** TOOL-dWellOiledMachine-73

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
exited 0. The criteria were observed on 2026-12-07 at base `913bcb9dd`, over the pass's working tree. The evidence
is probes of `skills/session-kickoff/manifest-check.sh` and `tools/hooks/scratch-guard.js#checkRouted`, run in two
scratch repositories under `%TEMP%`: one with no runtime kit, and one holding a copy of the runtime kit's
`session_binding.py` and the three modules it imports, excluded from git.

The arms added to `skills/session-kickoff/manifest-check.test.sh` were written but not run. `bash -n` parsed the
suite, and the arm's gate reader, `read_route_verdict`, was run as a probe over the scratch repositories.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the WOM73 arms against a door that stores through `put-card`
  unconditionally, the base script's
- the legs section 7 lists, among them `manifest-check self-test`, `runtime session-binding fixtures` and
  `scratch-guard self-test`

**Evidences:** TOOL-dWellOiledMachine-73
- AC1: in the no-kit repository, `--card --write --session s73a` exited 0, printed
  `card — legacy home · runtime kit not installed` once, after the card and before `next —`, and wrote
  `.git/orientation/s73a.md` with no `.git/gov` directory. `--card --path --session s73a` printed that file;
  `--card --path` for a session with no card printed the binding's path. `--card --replay` read the legacy card
  back, `--card --check` named the legacy file, and `--card --append` stored into it and left no `.session.*`
  temp. In the kit repository the same write stored `.git/gov/session-bindings/s73b.md`, wrote nothing under
  `.git/orientation`, printed no legacy line, and `--card --path` printed the binding.
- AC2: with `.memory-tree.conf` naming `ROUTED_PATHS=src/`, a Tier-1 INPROGRESS spec and a `## route` naming it
  added to each card, `checkRouted` over a Write to `src/a.txt` answered allow for the no-kit legacy card, allow
  for the kit's binding, and deny for a session with no card.
- AC3: `grep -n "legacy home"` names the fallback in `skills/session-kickoff/manifest-check.sh` (its usage text
  and the door) and `tools/govkit/entries/kickoff-manifest.kit.toml`, and `help/orientation-card.md` names
  `<git common dir>/orientation/<session id>.md` as the card's home where the runtime kit is not installed.
