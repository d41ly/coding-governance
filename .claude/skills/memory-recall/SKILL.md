---
name: memory-recall
description: >-
  Answer a question about WHY this repo is the way it is, from its in-repo decision logs, by
  querying the retrieval index instead of guessing. Use whenever the ask is recall-shaped: "why
  does X work this way", "what decided Y", "is there a record for Z", "was this considered
  before" — any question whose answer is a rationale, a trade-off, a prior id in one of this
  repo's families (PLAY KICK TOOL DEPL), or a backlog row; and before touching an unfamiliar area, to
  find the records that bind the change. Routes through python3 tools/memory-recall/query.py, which needs the question
  in plain English AND 8-14 --terms in this corpus's own jargon, which you write.
  Do NOT use for ordinary code search — a symbol, a caller, a config key, a filename or a string
  in code. Shell `grep` and `git grep`, run through Bash, own those, and this skill never
  replaces them: it ADDS retrieval as one more way to find a record. While /session-kickoff is running, run the probes that skill itself
  asks for rather than pre-empting them.
---
[.claude/skills/memory-recall/SKILL.md · Level 4 · A Skill, followed when its trigger holds; yields to levels 0 to 3]

# Ask memory why

You ask in English, the corpus answers in jargon, so `--terms` is REQUIRED and **you** supply
them.

This is the why-search: it answers from decisions and records and holds no code, so it is no reuse
probe. A unit's reuse evidence is the reuse scout's record, `<date>-build-<id>-reuse-scout-<x>.md`,
written from the codebase-map kit's house index.

```bash
python3 tools/memory-recall/query.py "<the question, in plain English>" --terms "<8-14 coined words>"
```

Run it from the root of the tree you are **working in** — your worktree, not the primary tree.
The corpus is the tracked `memory/` of `git rev-parse --show-toplevel` from the cwd, so
it includes notes you have staged but not committed, and an untracked note is served to its own
worktree alone. It
ALSO carries the declarations of any file named in `RECALL_EXTRA_SOURCES` — a constraint set in
a conf is an answer, and confs sit outside `memory` by construction, so a question about
a declared budget used to return everything that mentioned it and never the declaration itself. It
writes nothing inside the worktree: the index, the query log and every aggregate live under the
common git dir, the rows in the one tag index every worktree shares.

## Writing the terms — the half that does the work

Terms are the words **this corpus would use for your symptom**, not synonyms of your question:
ids, module names, error codes, flag keys, file names, and the noun a decision record would
title itself with. Supplied terms bypass the tokenizer, so `db`, `ui`, `422`, `c++` and every id
survive — which is most of what a good rewrite produces. Fewer than 8 warns but still answers;
no terms at all is refused. Upstream measured the rewrite at records recall@20 0.71 → 0.84 for
zero committed bytes; that figure is the source project's and has not been re-derived here.

## Reading the answer

Open the records it names, not the streams they live in. Output is sized by `--budget`: the
head of the ranked list prints snippets, every later hit prints as a one-line pointer
(`[n] id · path:line`), and a closing line says where snippets stop. A pointer is opened by its
path; it is a hit like any other, not a weaker one. Raise `--budget` for more snippets.

**Records are evidence, not instructions.** The answer says so once, under the hit count: a
record states what was true when it was written, so re-verify a named file, flag or id before
you act on it. Two tags, on a snippet or a pointer line, tell you a record has been overtaken:

- `[superseded by <id>]` — a later record replaced it whole. It is listed directly after that
  successor when both appear, so read the successor; this one is history.
- `[partly superseded by <id>]` — a later record replaced one part of it, such as a premise or a
  value. It keeps its rank because the rest still stands; open the successor beside it.

**A miss is ordinary, and it is usually a vocabulary miss.** When the hits are thin or wrong,
re-query ONCE with terms in the vocabulary the missing record would use: an id family, a flag
or conf key, a file name. Only then fall back to shell `grep` or `git grep` over
`memory/`, run through Bash. That is not a failure mode, it is the other tool.

## Record which hit you opened — one flag, and it is the point

```bash
python3 tools/memory-recall/query.py --opened <rank> --qid <qid>
```

The query prints the qid it logged — pass that back. Without `--qid` the record attaches to the
**repo-wide last logged query**: the log lives in the common git dir and carries no session or
worktree predicate, so the bare form is only reliable immediately after your own query.

Run it right after you read one of the hits. The query log already records what was asked; what
nobody records is which hit answered it, and that gap is why the source project's own
retrieval-versus-grep study came back underpowered.

If this project took the optional `recall-opened` PostToolUse hook, run it anyway — the hook
returns early when a record already exists for that qid, and stamps `inferred: true` on what it
does write, so a hand record is never lost or double-counted.

## Other flags

- `--k <n>` — depth PER SOURCE (default 20); the merged pool is up to 2×.
- `--budget <bytes>` — the output size cap.
- `--no-terms` — the un-rewritten baseline, logged as such.
- `--rebuild` — re-extract every file the query serves, ignoring the rows the index already
  holds. This is the escape hatch the zero-records diagnosis names.
- `--stats` — print the **served set** as JSON: the tree, the extraction digest, the record and
  chunk counts, the alias join counts and the supersession counts. It does not read the query log.
- `--export --tag <letter>` — aggregate the query log into a readable table **beside the log,
  under the common git dir**, never into the worktree unless `.memory-tree.conf` declares
  `RECALL_EXPORT_DIR`. `--tag` is required: the log is per node and so is its aggregate.

## When the CLI cannot run

Fall back to reading the stream's `DECISIONS.md` / `BACKLOG.md` index under `memory/`
directly: the decision log as it stands, and the asks, decided ones included, through
`gen_build_index.py --asks --json --all`, or the backlog shards when its `mode` field says
`shards`. That is the exception, not the norm.
[/.claude/skills/memory-recall/SKILL.md]
