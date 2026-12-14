# TOOL-dWellOiledMachine-984 — the loop kit's `request.py key -`: a request's content key from the bytes on stdin

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base c2a3d2c6 · streams tooling · order 39 · closes TOOL-dPlacedRequest-113
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-984-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-984-acceptance-ledger.md) | journal | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-984-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-984-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-984-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-984-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-984-adopt-brief.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-984-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dWellOiledMachine-4's prompt-submit pack keys the owner's prompt through `request.py key`, and its
§8 F3 (owner, 2026-10-29) picked the verb reading the prompt from stdin, so an unredacted prompt is
never written to disk to be keyed. The verb keys a file only, and the ask is TOOL-dPlacedRequest-113.
This unit gives `request.py key` the argument `-`, which keys the bytes on stdin exactly as it keys a
file holding the same bytes, ahead of unit 4.

## 2. Scope (IN)

- **S1** — The stdin read. `read_request_text(path)` in `tools/loop/request.py` reads
  `sys.stdin.buffer.read()` where `path` is `-`, else the file's bytes as today. Both go through the
  one strict `utf-8-sig` decode that follows (§4 "The decoding"). Observed by AC1, AC3, AC4.
- **S2** — The refusals. `-` takes the refusal paths `main` already has, its name printed as `-`: an
  empty stdin, or one empty once normalised, exits 2 with `request — refused: -: the request is empty
  once normalised`, and bytes that are not UTF-8 exit 2 with `request — refused: - is not UTF-8 at
  byte <n>`. Observed by AC2, AC4.
- **S3** — Two plants in `PLANTS`, run through `run_request_plant` in process. `stdin-pair` keys one
  body through a file and through stdin and holds where both keys are equal. `stdin-empty-refused`
  keys an empty stdin and holds where it exits 2 naming `empty once normalised`. Observed by AC1,
  AC2, AC5.
- **S4** — The kit's words. The module docstring's usage block, its `key` paragraph and its WHAT THIS
  DOES NOT CHECK paragraph state `-`. The `key` subparser's `file` argument gains help text naming
  `-`. `help/loop.md` gains one paragraph naming the verb (§4 "The help page"). Observed by AC6.

## 3. Non-goals (OUT)

- No other verb of `request.py` changes, and `--fixture`, `--plant` and `--selftest` read no stdin.
- No change to `derive_request_content_key` or to the memory-tree kit's normaliser, so every key a
  file gave before keys the same after.
- No `--stdin` flag. The owner's F3 pick and the ask both name `-`.
- No size cap on stdin. The file form has none either, and unit 4 caps the prompt it pipes.
- No terminal detection. A caller that leaves stdin open blocks the read, as `cat -` does.
- No edit to spec 4 and no edit to a CLOSED spec: a sibling spec pass revises spec 4.
- No piping of a prompt. Unit 4's hook runs `request.py key -` as a subprocess with the prompt on
  stdin, and that is unit 4's own scope; this unit leaves it no work. Spec 4's §3 declares the verb
  as a `consumes-from` external edge, and an edge naming this unit is that spec's own revision's to
  write, with this spec's reciprocal beside it.
- No write in dPlacedRequest's folder. TOOL-dPlacedRequest-113 is closed by this spec's `closes` verb.
- No change to `memory/map/generated/symbols.json`: no symbol is minted, moved or retired.

### Edges

- **consumes-from** external — the loop kit's landed `read_request_text`, `derive_request_content_key`, `run_request_plant` and `main` in `tools/loop/request.py` (TOOL-dPlacedRequest-19)

## 4. Design

### Evidence

- `read_request_text(path)` reads the file with `pathlib.Path(path).read_bytes()` and decodes the
  bytes with `data.decode("utf-8-sig")`. A `UnicodeDecodeError` becomes a ValueError naming `path`
  and the offset of the first undecodable byte in the bytes as read
  (`tools/loop/request.py#read_request_text`).
- `derive_request_content_key(text)` raises ValueError `the request is empty once normalised` where
  the memory-tree kit's `derive_content_key` returns an empty string
  (`tools/loop/request.py#derive_request_content_key`).
- `main` declares `key.add_argument("file")`. Its `key` branch prints a ValueError's text as is when
  it starts with `args.file`, else prefixed `<args.file>: `, and exits 2. It catches `OSError` and
  `LookupError` as `<args.file> cannot be keyed`, exit 2 (`tools/loop/request.py#main`).
- `run_request_plant(case)` writes each body of its case to a file under one scratch directory and
  runs `main(["key", <file>])` in process with stdout captured. A refusal case holds only where the
  scratch directory holds exactly `req-0.md` afterwards (`tools/loop/request.py#run_request_plant`).
- `--selftest` runs every `PLANTS` case through `loop_lib.run_selftest_cases`, which runs them in
  order in one process, never in parallel (`tools/loop/loop_lib.py#run_selftest_cases`).
- `sys.stdin.buffer.read()` is the kit's own idiom for reading stdin as bytes, as `claims.py key
  --stdin` does (`tools/loop/claims.py#main`).

### The decoding

`-` reads `sys.stdin.buffer`, the binary stream under `sys.stdin`, and never `sys.stdin` itself.
Text-mode stdin decodes with the locale's encoding, cp1252 on a Windows console, and keeps a leading
byte-order mark as a character. The binary stream hands the decode the bytes the caller wrote, with
no newline translation on any platform. Those bytes then take the same `data.decode("utf-8-sig")` a
file's bytes take, in the same function, so one byte string gives one text and one key whichever way
it arrived. The undecodable offset counts the bytes as read, as it does for a file.

An empty stdin decodes to an empty string, which `derive_content_key` normalises to nothing, so
`derive_request_content_key` raises its existing ValueError. The code decides the empty case: exit 2,
naming `empty once normalised`. No new refusal is written for it.

A file literally named `-` is still keyed as `./-`.

### The plants

`run_request_plant`'s case table pairs each body with its channel, `file` or `stdin`.

| Case | Bodies | Holds when |
|---|---|---|
| `stdin-pair` | `b"\xef\xbb\xbfFix the lander \xc3\xa9t\xc3\xa9\n"` as a file, then the same bytes on stdin | both exit 0 and print one twelve-hex key |
| `stdin-empty-refused` | `b""` on stdin | exit 2, a `request — refused: ` line naming `empty once normalised` |

A stdin body is fed by setting `sys.stdin` to `io.TextIOWrapper(io.BytesIO(body), encoding="latin-1")`
for the one `main(["key", "-"])` call, restored in a `finally`. The wrapper's text encoding is
latin-1 on purpose. A branch that read text-mode `sys.stdin` would decode the byte-order mark and the
`é` as latin-1 characters, so `stdin-pair` keys differently and reads MISSED on every platform. The
refusal check's file test becomes "the scratch directory holds exactly the files the case wrote",
`["req-0.md"]` for the two refusal cases that exist and none for `stdin-empty-refused`. The four
existing cases keep their bodies and their lines.

### The help page

`help/loop.md` gains one paragraph after the `--request` paragraph, naming the verb as bare
`request.py key <file>` and `request.py key -` spans. It says the verb prints a request's content key
alone and records nothing, and that `-` reads the words from standard input. A hook can key a prompt
it holds in memory without writing it to disk, and an input that is empty, not UTF-8 or empty once
folded is refused, exit 2. No span opens with `python`, so the docs leg's page-command reader
(`tools/govkit/docs_leg.py#read_page_commands`) reads none of them, and no usage row is owed.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `-` | argument value of `request.py key` | none |
| `stdin-pair` | `PLANTS` case | none |
| `stdin-empty-refused` | `PLANTS` case | none |

No function, class or constant is minted, so no lexicon cell grades this unit.

### Migration

None. The file form reads and keys as before, and `-` is a new read path that writes nothing.

### Files touched (estimate)

- `tools/loop/request.py` — S1 to S4
- `help/loop.md` — S4

### Alternatives rejected

- **A `--stdin` flag, as `claims.py key --stdin` has.** The owner's F3 pick in spec 4 and the ask
  TOOL-dPlacedRequest-113 both name `request.py key -`, and unit 4's hook is written against it.
- **A second reader beside `read_request_text`.** The decode and its offset arithmetic would then live
  twice, and the equal-key promise would rest on two copies staying alike.
- **A subprocess for the stdin plant.** It drives a real pipe, but on a host whose locale is UTF-8 a
  text-mode read also decodes the bytes, so the plant could not tell the two reads apart there. AC3
  drives the real pipe directly.

## 5. Production-readiness checklist

- security — the point of the unit: the prompt reaches the key through a pipe and is never written
  to disk by the verb. `read_request_text` writes nothing on either path, and the verb prints only
  the twelve-hex key or a refusal naming `-`, never the text.
- perf / scale — one read of stdin to its end and one hash, as for a file.
- error / empty / loading states — an empty stdin, one empty once normalised and one that is not
  UTF-8 exit 2 through the existing refusal paths. An unreadable stdin raises `OSError`, which the
  existing branch prints as `- cannot be keyed`, exit 2.
- observability — each refusal is one `request — refused:` line on stdout naming `-` and its cause.
- risks — a caller that never closes stdin blocks the verb. Unit 4's hook runs it as a subprocess
  with its input given whole. The docstring's WHAT THIS DOES NOT CHECK paragraph states it.
- testing — the two plants of S3 join the `loop request fixtures` leg's `--selftest` run, and AC3 and
  AC4 drive a real pipe.
- migration — none, §4 "Migration".
- user docs — `help/loop.md`, §4 "The help page".

## 6. Acceptance criteria

The pipe criteria read one scratch file, `<scratch>/r.md`, `<scratch>` a fresh directory under the
scratchpad. A builder writes it with the command below, which writes the bytes of `stdin-pair`.

```bash
printf '\357\273\277Fix the lander \303\251t\303\251\n' > <scratch>/r.md
```

- **AC1** — When `python tools/loop/request.py --fixture --plant stdin-pair` runs, it prints one
  `request: stdin-pair · <key> · <key> · equal · held` line, both keys the same twelve hex digits,
  and exits 0.
  Red when: the `-` branch reads text-mode `sys.stdin`, so the latin-1 wrapper's text keys
  differently, or `-` falls through to the file read and is refused as a missing file.
- **AC2** — When `python tools/loop/request.py --fixture --plant stdin-empty-refused` runs, it prints
  one line holding `exit 2`, `request — refused: -: the request is empty once normalised` and
  `held`, and exits 0.
  Red when: an empty stdin prints a key, or is refused as `- cannot be keyed` because `-` was read
  as a file name.
- **AC3** — When `python tools/loop/request.py key - < <scratch>/r.md` runs, and again as
  `cat <scratch>/r.md | python tools/loop/request.py key -`, each prints the twelve hex digits that
  `python tools/loop/request.py key <scratch>/r.md` prints, and all three exit 0.
  Red when: a real pipe on this host decodes differently from the file read, the byte-order mark or
  the `é` reaching the key.
  figure: DERIVED — the key is the file form's own output at observation time.
- **AC4** — When `printf '' | python tools/loop/request.py key -` runs, it prints `request — refused:
  -: the request is empty once normalised` and exits 2. When `printf 'Fix\351' | python
  tools/loop/request.py key -` runs, it prints `request — refused: - is not UTF-8 at byte 3` and
  exits 2.
  Red when: an empty pipe hangs or keys, or a cp1252 byte is decoded by a platform default instead
  of refused.
- **AC5** — When `python tools/loop/request.py --fixture --plant <case>` runs for each of
  `normalised-pair`, `empty-refused`, `bom-pair` and `undecodable-refused`, each line ends `held` and
  each exits 0.
  Red when: the case table's channel or the generalised file test breaks a case that exists at the
  base.
- **AC6** — When `grep -n "request.py key -" help/loop.md tools/loop/request.py` runs, each file
  prints at least one line, and `python tools/loop/request.py key --help` names `-`.
  Red when: the page, the docstring or the argument's help omits the stdin form.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `docs` · `loop request fixtures`

New arm: tools/loop/request.py · covers AC1 AC2 · the plants `stdin-pair` and `stdin-empty-refused`: both read MISSED with the `-` branch of `read_request_text` removed, `stdin-pair` also with that branch reading text-mode `sys.stdin` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-984-adopt-brief,
  adopted as a discovery so unit 4's F3 pick has its verb, closing TOOL-dPlacedRequest-113.

## 10. Reuse audit

The seams extended: `read_request_text`, the one reader and decoder of a request's bytes, which gains
the stdin source so the decode is not copied; `main`'s existing `key` refusal paths, which name `-`
as they name a file; and `run_request_plant` with `PLANTS`, the module's own fixture table, which
the `loop request fixtures` leg already runs. The stdin read is the kit's idiom in
`tools/loop/claims.py#main`. The probe `python tools/codebase-map/reuse_lookup.py "read a request
text from stdin as bytes and key it like a file"` ranked generic names (`read_text`, `key`, `read`,
`read_bytes`), none of which reads or keys a request, so no seam outside `request.py` fits. No
reuse-scout record of this build names `request.py`, since unit 4's F3 resolved to this ask after
the scouts ran.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "read a request text from stdin as
bytes and key it like a file"`, and the terms request.py read_request_text
derive_request_content_key stdin.buffer utf-8-sig PLANTS run_request_plant content key
TOOL-dPlacedRequest-113 prompt-submit
