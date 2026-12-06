# Notes and feature anchors in code comments

**What it is.** A code comment can carry a machine-readable head line, so a tag finds it and a check
can grade it. The memory-tree kit's `tools/memory-tree/annotations.py` holds the one parser and the
checks, and the `annotations` leg runs them. Three head lines exist, each written as the first text of
a comment line, after the comment marker:

```text
gov:note <tag>[,<tag>...] — <definition> → <target> [refs=<ref>[,<ref>...]]
gov:feature feature.<name>
gov:end <tag>
```

- **`gov:note`** opens a note. Its tags fit the tag grammar (lower-case dotted segments, at most 64
  bytes). The definition is at most 80 characters and says what the block is. The target, after
  `→`, is a tag, a repository path or a backticked command. `refs=` lists ids or repository paths,
  comma-joined, each with no space, comma or bracket.
- **`gov:feature`** anchors a feature in code. It carries the full tag `feature.<name>`, never a bare
  segment, and is joined with the reuse entry whose tag is `feature.<name>`.
- **`gov:end`** closes the note of the tag it names. It is parsed as a line; nothing pairs it with
  its note yet.

A head line counts only inside a comment or a Python docstring of a tracked file outside the memory
tree. A file with no extension is read by its shebang (`sh`, `bash`, `python` or `node`). The same
text inside a string literal is not a note.

## Write one

```python
# gov:note practice.land — the lander's retry → tools/push-main.sh refs=memory/DECISIONS.md
# A push that loses the race re-fetches and re-runs the bar once; it never forces.
```

Write the block so it still reads well with its pointer deleted, as
`memory/guides/ANNOTATION-STYLE.md` says. A note whose block holds a `MUST` or `NEVER` line carries
`refs=` to the record that owns the rule, and a note's block holds no calendar date: the date moves
to that record.

## The two keys

Set them in `.governance/policy.toml`; `python tools/policy/policy.py get <key>` reads the value in
force.

| Key | Values | Default | What it does |
|---|---|---|---|
| `annotations.grammar` | `voluntary`, `required`, `pushed-at-read` | `voluntary` | Under `voluntary` only a comment block that carries a `gov:note` head line is graded. Under `required` every comment block a change touches since the compare base must open with one. `pushed-at-read` grades as `voluntary`. <!-- usage: policy:annotations.grammar 587e8842 --> |
| `annotations.resolve-scope` | `every-comment-ref`, `notes` | `every-comment-ref` | Under `notes` every `refs=` id must be defined by a record and every `refs=` path tracked. Under `every-comment-ref` so must every id any comment line cites whose slug some record anchors, and every memory path such a line cites. <!-- usage: policy:annotations.resolve-scope 86677287 --> |

## What the checks refuse

`python tools/memory-tree/annotations.py check [--only <arm>] [--base <rev>]` prints one line per
finding, `annotations: <arm>: <path>:<line> · <rule>`, then a summary per arm, and exits 1 on any
finding. An arm with nothing to grade prints `unarmed` and exits 0. <!-- usage: script:tools/memory-tree/annotations.py#check 1cb96e96 -->

- **`grammar`** — a head line the parser refuses (a bad tag, no `→`, a definition over 80
  characters, a bare `gov:feature` segment, a malformed `refs=`), a `MUST` or `NEVER` block with no
  `refs=`, a dated note block, and under `required` an unheaded comment block the change touched.
- **`resolve`** — a `refs=` id no record defines or a `refs=` path git does not track; under
  `every-comment-ref` also such ids and memory paths on any comment line.
- **`feature`** — an anchor no reuse entry of its tag names, an accepted or proposed entry whose
  anchor no line carries, a second anchor for one tag, and an anchor in a file no lexer reads.
- **`markers`** — a `gov:<word>` the registry `tools/memory-tree/marker-words.toml` does not declare.

Two more verbs serve other kits: `index` prints every head line's row as JSON, the bytes the
codebase map keeps as `memory/map/generated/annotations.json`, and `defined-ids --json` prints the
ids the memory tree defines and their slugs.

The drift report does not count a note's `refs=` as evidence that a unit shipped: a file whose only
lines citing an id are `gov:note` heads is dropped from that signal.
