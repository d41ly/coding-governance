# Brief — aDeferredReader: reader coverage follows a key passed through a JS constant or a Python local

**Serves:** research TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-2

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Extend this build

> Extend the scan (Recommended)

## The brief

### Goal
`origin/main` at `03ef4e6c0` reds `arm_reader_coverage` on four dBoundRoles keys whose readers exist:
- `prompts.author`
- `roles.effort.<role>`
- `roles.effort.<workflow>.<stage>`
- `roles.effort.default`

The scan misses each read, because the key reaches the read call through a name that `MODULE_CONSTANT` does not bind. `READER_SHAPES` should follow those names, so the arm finds the four readers and the merged tree's `policy check` exits 0.

### Items
1. **A JS module constant passed by name.**
   - `tools/roles/spawn-guard.js@03ef4e6c:405` binds `const PROMPTS_AUTHOR_KEY = 'prompts.author'`, and `:409` reads `readPolicy(PROMPTS_AUTHOR_KEY, { repo: root })`.
   - The by-name shape and its binding cover `.js`, `.mjs` and `.cjs` files, as they now cover `.py`.
2. **A Python name bound inside a function to a literal, or to a literal joined with a name**, then passed to a call.
   - `tools/roles/roles_lib.py@03ef4e6c:2082-2086` binds `source = "roles.effort." + slot` and `source = "roles.effort.default"`, then reads `read_policy_setting(source, root)`.
   - The joined text is spelled as the existing joined shape spells it, the name spliced in as `{name}`.
3. **A Python name bound by a `for` over a tuple of literals.**
   - `tools/roles/roles_lib.py@03ef4e6c:2125-2126` reads `for source in (f"roles.effort.{name}.{key}", f"roles.effort.{slot}", "roles.effort.default"):` and then `read_policy_setting(source, root)`.
   - Each literal of the tuple is a text the name binds.
4. **A fixture sub-case per new shape.**
   - Each is a planted repository whose only read of its key goes through the shape.
   - Each is green with the shape and red when the shape is dropped, so the arm reports `has no reader`.
5. **The docs.** The page that lists the reader shapes names each new one, and so does the kit README's table of them.

### Acceptance
- On the tree that merges `origin/main` into this branch, `python tools/policy/check_policy.py` exits 0. `arm_reader_coverage` reads `0 finding(s)`, and none of the four dBoundRoles keys prints `has no reader`.
- Each new sub-case is green at the built commit and red on its staged break, which drops its shape.
- The three dTotalRecall dispositions still print.
- The `reader-coverage`, `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern`, `reader-coverage-carried` and `reader-coverage-deferred` fixtures each still exit 0, run alone.

### Gates
The `policy check` leg, `policy fixtures` run on demand for the reader-coverage cases (it is a held kit self-test), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- Editing `tools/roles/roles_lib.py`, `tools/roles/spawn-guard.js` or any other reader's code.
- Editing `tools/policy/catalogue.toml`, `presets.toml`, `unsummarised-keys.txt` or `unscanned-readers.txt`.
- Changing the deferred disposition, landed-owner derivation or the landed revision.
- Following a name across files, or through a call's return value.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
- The `kit-root-threaded` bypass.

### Limitations
- The four readers exist only on `origin/main`, so this unit builds on a branch that has merged `origin/main` at `03ef4e6c0` or later.
- A name bound in the same file is the reach, as `MODULE_CONSTANT` binds today. Whether a binding inside one function answers a call in another is a judgment the spec states, not one this brief decides.
- An over-approximation only ever hides a missing reader. The arm then reads a key as read when no call passes it, so the spec states which names the shape may over-bind, and what the arm does not check.

### Reuse
- `READER_SHAPES`, `MODULE_CONSTANT`, `scan_reader_keys` and `check_key_read` in `tools/policy/check_policy.py` are the seam. The joined shape already spells a joined key as `{name}`, and the `args` group already maps a name to every text a binding gives it.
- The outcome-case pattern of `RC_CASES` / `run_reader_coverage` is the fixture seam.
- Records: TOOL-dLandedOwners-2 (the by-name shape), TOOL-dGroundRules-21 S27 (the joined shape) and KICK-dKeptSession-80 (the argv shape).

## Drawn from the session

> The scan follows only Python module constants. A row in `unscanned-readers.txt` is refused because those files are scanned. So clearing them means changing the gate's scan, not building readers.
— agent, 2026-11-29

## Owner confirmation

Asked: origin/main has moved to 03ef4e6c0, and policy check there reds on 7 reader-coverage keys. This branch clears the 3 dTotalRecall keys. The other 4 (prompts.author and three roles.effort keys, owner dBoundRoles) came in with dBoundRoles' no-verify landing. Their only carriers, TOOL-dBoundRoles-10 and -21, are CLOSED, and no code reads them. So the merged tree still exits 1. What about those 4?
Answer: Extend this build

Asked: Correction: the 4 dBoundRoles keys do have readers on origin/main. spawn-guard.js reads prompts.author through a JS constant, and roles_lib.py reads the roles.effort keys through a local variable (`source = "roles.effort." + slot`, or a loop over a tuple of strings). reader coverage's scan follows only Python module constants. Unit 3 would therefore change the arm's READER_SHAPES (Tier-2), which first needs origin/main merged into this branch so the readers are in its tree. How should unit 3 go?
Answer: Extend the scan (Recommended)
