# Kits: making one, and which wiring legs you lose

**What it is.** A kit is a directory under the tool root holding a `kit.toml`, the descriptor the
deployer installs it from. `kit-schema.toml` in the playbook kit declares every key a descriptor may
carry, one gate leg, `kit conformance`, grades every descriptor in the tree against it, and one factory
writes a new kit that gate accepts.

## Make a kit

- **Run the factory**, naming the kit and the layer it belongs to, a row of the playbook kit's
  `layers.toml`:

  <!-- run: no — it writes a kit into the tree it runs in -->
  ```bash
  python tools/playbook/core.py new tool-kit my-kit --layer layer.flow
  ```

  <!-- usage: script:tools/playbook/core.py#new 136f8fbd -->

  It writes `tools/my-kit/kit.toml`, a `README.md` opening with the kit's `gov:kit` version marker, and
  `my_kit.py` holding the version constant the descriptor names. In a tree that holds the deployer it
  also adds the kit's `[[entry]]` row to the registry. A name a kit, a directory or a retired row
  already holds is refused, and so is a layer `layers.toml` has no row for; a refusal writes nothing.
- **Then fill the descriptor in**: `requires` for a kit yours cannot run without, `resolves` for one it
  looks for and does less without, `records` for the record kinds it writes, `policies` for the policy
  keys it reads, and `[check]` for the command that proves an install still matches what it renders.

## Read a red

A `kit conformance` red names the descriptor and the key:

```
kit-factory: red · unknown-key · kit my-kit (tools/my-kit/kit.toml) · key `requries` is no field of tools/playbook/kit-schema.toml · remedy: declare it there with its reader, or drop it
```

- **A version declared `none`** is refused on a kit that ships a file: give it a constant.
- **A sibling kit probed for and named nowhere**: a file calls `resolve_kit_dir` on a kit that
  `requires`, `requires_if` and `resolves` all leave out. List it in `resolves`, or in `requires` where
  a miss stops your kit from working.
- **`not graded here`** is no red: your tree holds no record registry, policy catalogue or sibling kit
  for that arm to read.

Every kit in install order, each after the kits it requires:

<!-- run: no — a scratch adopter installs the default kits only, so the list is not this one's -->
```bash
python tools/playbook/kit_factory.py --list
```

<!-- usage: script:tools/playbook/kit_factory.py b6d59f2d -->

## Grade the versions, in gov

Only gov mints and grades kit versions, so this command runs in gov's own checkout. It holds every kit's
version line well formed, every `gov:kit` marker equal to its kit's constant, every shipped byte that moved
since the base dated by a bump, and the charter template's one marker in place:

<!-- run: no — it grades gov's own registry and history, which a scratch adopter lacks -->
```bash
python tools/govkit/govkit.py version --base origin/main
```

<!-- usage: verb:govkit.py:version bebf93d9 -->

With no `--base` and outside a push, a kit that moved with no bump reads `owed at the lander` and passes,
since the lander writes the bump.

## What your next `update` changes

- **Your kits' wiring legs become one.** These legs, each where you held its kit, leave your gate manifest:
  `cleanup skill wiring`, `drift-audit wiring`, `lexicon wiring`, `memory-recall skill wiring`,
  `playbook render wiring`, `process-monitor wiring`, `roles render wiring`, `run-gates wiring`,
  `runlog skill wiring` and `unattended skill wiring`. `kit wiring (every descriptor's check)` joins it with
  the run-gates kit. It runs each installed kit's own `[check]` and prints one line per kit, so a red
  names the kit to look at:

  ```
  kit-wiring: ok   lexicon · 4s
  kit-wiring: RED  runlog · exit 1 · tools/runlog/kit.toml [check]: bash tools/runlog/adopt-runlog.sh --check · 1s
  kit-wiring: 2 check(s) run · 1 red · 0 kit(s) declare none
  ```

  A kit whose check stays red until you fill something in, such as an unratified lexicon table, reds
  this leg until you do, as it did its own.
- **`kit version markers` and `verdict epoch (kit version dates the engine)` leave** with the
  script each one ran. Kit versions are minted and graded in gov, so your copy of a kit has nothing left to
  check there. `update` releases the retired `check-kit-versions` kit and writes an order naming each file
  gov has stopped shipping.
- **`playbook placeholder catalogue` leaves** too. `check-placeholders.sh --check <a> <b>` stays, for
  two filled files of your own.
