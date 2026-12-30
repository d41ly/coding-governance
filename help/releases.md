# Releases of the kits: the tag, its notes and when one is cut

A release of gov is a git tag, `gov/v<date>.<n>`: the UTC date it was cut and a number that starts at 1 each day. The tag is
annotated, and its message is the release notes, written from the landing records since the tag before it. A tag is never moved
and never removed. A bad release is followed by a later one.

Only gov cuts releases. Where you installed the kits, you read them.

## Read a release's notes

Fetch the tags, then ask git:

<!-- run: no — it needs gov's own remote and a release on it -->
```bash
git fetch --tags
git for-each-ref --format='%(contents)' 'refs/tags/gov/v*'
```

```text
gov/v2026-10-30.1

since gov/v2026-10-23.2 at 1a2b3c4d, through 5e6f7a8b

landings (2)
- 9f8e7d6c · dExample · TOOL-dExample-1 TOOL-dExample-2 · landed-gated · core green
- 0a1b2c3d · dOther · TOOL-dOther-4 · landed-ungated · core green

kit versions (1)
- memory-tree 2.153 -> 2.154

platforms (2)
- windows-gitbash · verified · held run held-windows-20261030T081500Z-4242 at 5e6f7a8b
- linux · unverified · no held record at 5e6f7a8b or within 64 commits behind it
```

- The third line names where the notes start and end. The first release says `first release, baseline <sha>` instead: it starts at
  the commit before the oldest [landing record](deploy.md).
- **Landings** has one line per landing: its commit, its builds, its units, how it was gated, and what the full bar said of it
  when the notes were written.
- **Kit versions** has one line per kit whose version moved. A kit that exists at one end alone prints a word in brackets for the
  other end, such as `(unresolvable)`.

- **Platforms** has one line per platform gov supports, with what was known of it on the machine that cut the release:
  [verified, red, unverified or off](platforms.md#ask-what-is-known-of-a-commit). Releases cut before there was such a section have none.

A landing that left no landing record is not in the notes, and nothing here can see it.

## Cut a release

<!-- usage: verb:govkit.py:cut b9c73221 -->
You rarely run this yourself, since a schedule does. From a clone of gov:

<!-- run: no — it pushes a public tag -->
```bash
python tools/govkit/govkit.py cut
```

It reads the default branch's tip, the landing records and the tags from the remote, writes the notes, checks that they name every
landing and every version, and pushes the tag. It exits 0 when it cut a release, or when nothing landed since the last one
(`cut — nothing landed since <tag>`). It exits 2 when something did not answer, and then nothing was decided. `--tip <sha>` cuts at
an older commit of the default branch.

If another machine took the number first, it reads again and takes the next one, as often as `flow.route-backs` allows. If the
remote refuses the tag for another reason, it exits 1, leaves no tag in your clone, and asks you: an
[owner item](runtime.md#owner-items-a-deadline-on-every-question-left-to-you-and-the-push-while-you-are-away) of the kind
`kits-cut` that offers `retry` and `decline`.

It also refuses a commit where gov did not take every [upgrade step](upgrade-steps.md#how-gov-proves-a-step-before-you-meet-it) first.
It prints `cut refused — <sha8> has no green gov-first record` with the reason, exits 1, makes no tag, and asks you the same question.
Here `decline` is recommended, since a retry at that commit reads the same record: land the repair, and cut at that landing.

Where gov's `platforms.verify` is `bar` or `ci`, it refuses a commit that is not green on [each platform](platforms.md) as well. It
prints `cut refused — <sha8> is not verified on each platform` with a line per platform, exits 1 and makes no tag. A red platform asks
you the same question, with `decline` recommended. One that is only unverified asks nothing, since its job may still be running: the
next tick reads it again.

| Command | What it does |
|---|---|
| `python tools/govkit/govkit.py cut --tick` | cuts what `kits.cadence` says is due now, or says why nothing is |
| `python tools/govkit/govkit.py cut --notes <tag>` | prints a release's notes, then the same landings and versions as they read now |
| `python tools/govkit/govkit.py cut --check <file> --prev <rev> --head <rev>` | prints `MISSING` for each landing and version the notes in `<file>` leave out, and exits 1 on any |

A role agent, `gov-deployer`, can read the notes against the second half of `--notes` after a release. It holds nothing up: the
tag is out, and what it finds goes into the next one.

## When a release is cut

[`kits.cadence`](reference/policy.md#kitscadence) decides, in `.governance/policy.toml`:

| Value | A release is cut |
|---|---|
| `weekly`, the default | once in each ISO week with a landing, at the first tick that sees one |
| `daily` | once on each UTC day with a landing |
| `every-landing` | once per landing, on that landing's own commit, oldest first |
| `owner-cut` | when you say so: one owner item for the newest landing, at most one per `kits.watch-cadence` period |

A day or a week in which nothing landed cuts nothing. The tick runs where `kits.host` says. The default, `session-start`, runs it in
the background when a session opens: see [the session's own tick](runtime.md#the-tick-of-a-sessions-start). A landing also wakes it
once, so `every-landing` does not wait for the next day. That holds after the build has landed the records of its landing on top, too.

## Decline a release

Under `owner-cut` each question offers `cut` and `decline`. Answer from your own terminal, in the runtime kit's folder, with
`python owner_items.py answer <id> decline`.

`decline` is what is recommended, so a question you leave past its deadline is declined where `run.on-owner-silence` applies the
recommendation. A declined commit is not asked about again. The next landing opens a new question, and a release cut then covers
the declined landings too. `cut` tags the commit you were asked about, even if more has landed since.

Under every other cadence a release is cut without asking. To stop one commit that was refused, answer `decline` to that
question. To stop them all, set `kits.cadence = "owner-cut"`.

## What a release decides for you

Gov keeps a [forwarder for a moved path](shims.md) until `install.deprecation-window` releases have been cut since the move.
