# Currency: how far behind the kits an install is

Two programs watch it. `kits.currency` runs in your repository and counts the releases of the kits that came out since you
installed. `kits.adopters` runs in gov and reads the receipt each registered project committed. Neither changes your files.

A release is a [`gov/v<date>.<n>` tag](releases.md). What your install came from is in
[its receipt](upgrade-steps.md#where-your-install-came-from).

## See how far behind you are

<!-- usage: script:tools/run-gates/check_currency.py#measure 1c6dc93e -->
<!-- run: no — it asks the kits' own repository over the network -->
```bash
python tools/run-gates/check_currency.py measure
```

```text
currency — over · behind 3 · from gov/v2026-10-19.1 · newest gov/v2026-10-22.1
```

It asks the address in your receipt for its release tags and downloads nothing else. The word after the dash is the verdict:

| Verdict | It means |
|---|---|
| `level` | no release is newer than yours |
| `within` | you are behind by no more than `currency.max-behind` releases |
| `over` | you are behind by more than that |
| `source, 0 behind` | this is the kits' own repository, so nothing was asked |
| `unverified` | nobody knows: the line gives the reason |

`unverified` never means up to date. You see it when the remote did not answer, when it lists no release yet, when it does not
list the release your receipt names, when your receipt names no address, or when a shallow clone cannot say which day you
installed. An install from no release (`any commit`) counts the releases dated after the day its receipt was last committed.

A tree with no receipt prints `currency — not installed: no receipt, currency unmeasured`. The command exits 0 whatever the
verdict, and 1 where it could not write its record or raise its question.

The answer is also kept in your clone, at `<git common dir>/govkit/currency/<commit>.json`. It is never committed. It counts the
calls to [moved paths](shims.md) this clone made and the upgrade steps that did not finish.

## What happens when you are too far behind

[`currency.max-behind`](reference/policy.md#currencymax-behind) sets how far is too far: `0`, `1`, `2` (the default) or `4`
releases. [`currency.on-behind`](reference/policy.md#currencyon-behind) says what happens then:

| Value | What happens |
|---|---|
| `owner-item`, the default | your owner is asked once per release, `update` or `wait`, as an [owner item](runtime.md#owner-items-a-deadline-on-every-question-left-to-you-and-the-push-while-you-are-away) of the kind `currency-behind`. Neither answer runs anything: [update](upgrade-steps.md) when you are ready |
| `note` | the line above is printed, and nothing else |
| `red` | the merge bar's leg `currency (releases behind gov)` fails |

### Fail the bar in a CI job

<!-- usage: script:tools/run-gates/check_currency.py b210a244 -->
The leg asks no network: it reads the record `measure` left in the clone, for this commit or the nearest one before it. A fresh CI
clone has none, and under `red` that fails too. [The workflow the kits render](emitted-ci.md) measures first by itself. In a job of
your own, measure first too:

<!-- run: no — it asks the kits' own repository over the network -->
```bash
python tools/run-gates/check_currency.py measure
python tools/run-gates/check_currency.py --leg
```

With `--record-only` after `measure`, the count is recorded and printed, and no owner item is raised, whatever `currency.on-behind`
says. The rendered workflow measures so, since a runner is no place to ask your owner from.

Under `red` an `unverified` record also fails. A job that measures an install made from no release needs the full history, not a
shallow clone. Under `note` and `owner-item` the leg prints `currency — not armed: currency.on-behind is <value>` and passes.

A record answers for as many days as [`currency.max-age-days`](reference/policy.md#currencymax-age-days) says: `7`, `14` (the
default) or `28`. Under `red` an older one fails with its age, so a machine that stopped measuring does not stay
green on an old answer: measure again.

## When it runs by itself

Two cadence rows, `kits-currency` and `kits-adopters`, run the two programs. `kits-adopters` prints
`kits.adopters — not installed: no adopter register here` everywhere but in gov.

- [`kits.host`](reference/policy.md#kitshost) says where. `session-start`, the default, runs them in the background
  [when a session opens](runtime.md#the-tick-of-a-sessions-start). `os-scheduler` is the scheduled task of your machine, which
  can take no lease and so runs neither today, and `cloud-routine` has no host yet: its rows print `not ready`. Another host joins once a
  registry adds it.
- [`kits.watch-cadence`](reference/policy.md#kitswatch-cadence) says how often: `daily`, the default, `weekly`, or
  `every-session`. A period runs once across every machine that shares your remote, so the record lands in one clone alone. Run
  `measure` yourself where you want it in yours.

## Gov's reading of its adopters

<!-- usage: script:tools/govkit/adopter_reading.py#read 472501d7 -->
From a clone of gov:

<!-- run: no — it reads every registered project's own remote -->
```bash
python tools/govkit/adopter_reading.py read
```

```text
kits.adopters — ab · read · releases 3 · steps-pending 1 · reported
kits.adopters — cd · unverified · the remote did not answer for its branch, git fetch exited 128 · reported
kits.adopters — 3 row(s) against gov/v2026-10-22.1 · 1 not registered
```

It reads each project of [the adopter register](kits.md) by its neutral key: how many releases it is behind, and which
[upgrade steps](upgrade-steps.md) wait for it. A project nobody registered yet is not read. Every reading is kept on gov's
remote, on `refs/gov/adopters/<key>`, with the releases that moved each kit and `orders_open`, how many
[orders](../WIRE-INTO-PROJECT.md#the-orders-update-leaves-under-governanceoutbox) in its install receipt nobody has marked as
done. A reading equal to the last adds nothing. `--key <key>` reads one.

[`deploy.currency`](reference/policy.md#deploycurrency) says what gov does about it:

| Value | A project over `currency.max-behind` | One that could not be read |
|---|---|---|
| `pull-and-watch`, the default | is reported, and gov's owner gets one `adopter-behind` item per release | is reported, with one item |
| `push-branches` | is offered the update on a branch, where its `grant` is `branch-push`; else it is reported, with one item | is reported, with one item, and never offered anything |
| `pull-only` | is recorded, and nothing is printed | is recorded |

[An offer](offers.md) is made once per release. One that was not made is recorded with the reason and with an `order`, what the
project has to do, and the next reading asks again. Where no offer program is installed the line says `kits.offer is not installed`.

### Reading a private project

Gov reads with none of your own git credentials. For an `https` address it asks the secret store for `adopter-<key>`, and hands
the value to git for that host alone. Under `runtime.secret-home = "os-keychain"` store it as `gov:adopter-<key>` in the Windows
Credential Manager, or in libsecret on Linux as `service gov name adopter-<key>`. A secret kept in an environment variable
(`env-injected`) does not reach the read, so a private project then reads `unverified`.
