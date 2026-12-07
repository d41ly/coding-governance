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
- **`gov:end`** closes the note of the tag it names, where no definition gives the note its extent;
  see [Spans and `gov:end`](#spans-and-govend).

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

## Spans and `gov:end`

A note covers a stretch of code, its span, and most notes need no closing line because a definition
gives the span:

- A note whose next line, past blank lines and decorator lines, is a function or class definition
  spans that definition, its first line to its last. A `gov:feature` anchor spans the definition it
  heads the same way, and nothing else.
- A note with no definition under it runs to the first later `gov:end <its first tag>` line of its
  file that sits inside the definition enclosing the note, where one does.
- Otherwise a note inside a definition spans the rest of that definition.
- A note outside every definition with no `gov:end` has no span, and the `span` check refuses it.

```text
# gov:note feature.roles — the shell glue → tools/roles/README.md
roles_dir="$1"
# gov:end feature.roles
```

Definitions are read from the code record of HEAD, so a note in a file changed since the last commit
spans the committed definitions. `annotations.py spans` prints each note and anchor with its span and
the key of the definition that gives it, one JSON object per line. The span is what the edge check
reads: a note with a span is a `part-of` edge to its tags carrying the span's first and last line, and
an anchor an `implements` edge from the definition it heads (see [tags](tags.md)).

The `span` check pairs, file by file, each note no definition spans with the `gov:end` lines, and
refuses five shapes, each printed `annotations: span: <path> · <verdict> · <the line and why>`:

| Verdict | What it means |
|---|---|
| `unterminated` | a note no definition spans and no later `gov:end` of its first tag closes |
| `orphan` | a `gov:end` with no open note above it, including one naming a note a definition already spans |
| `mismatched` | a `gov:end` naming another tag than the note open above it |
| `crossed` | two pairs closing in the opposite order to their opens |
| `nested` | a note and its `gov:end` inside another open pair |

The check reads a file only up to its first fault, a note's first tag only, and never a span's body.
A line the grammar refuses, such as a `gov:end` with no tag, is the `grammar` check's to report and
never reaches the `span` check.

`annotations.py span-share --feature <name> --pattern <regex>` measures how much of a feature's code
outside its dossier a definition already spans: the runs of lines matching the pattern, two matches at
most three lines apart joining one run, in the tracked files outside the memory tree that a note can be
written in and that the feature's dossier does not claim. It prints the run count, how many a
definition encloses and the share, and `hybrid loses` with exit 1 at 80% or more, when `gov:end` would
be needed almost nowhere.

## The two keys

Set them in `.governance/policy.toml`; `python tools/policy/policy.py get <key>` reads the value in
force; each key's summary and usage are documented in [Policy keys](reference/policy.md).

| Key | Values | Default | What it does |
|---|---|---|---|
| `annotations.grammar` | `voluntary`, `required`, `pushed-at-read` | `voluntary` | Under `voluntary` only a comment block that carries a `gov:note` head line is graded. Under `required` every comment block a change touches since the compare base must open with one. `pushed-at-read` grades as `voluntary`. |
| `annotations.resolve-scope` | `every-comment-ref`, `notes` | `every-comment-ref` | Under `notes` every `refs=` id must be defined by a record and every `refs=` path tracked, read in the files carrying a note. Under `every-comment-ref` so must every id any comment line cites whose slug some record anchors, and every memory path such a line cites, read in every comment line of every profiled tracked file outside the memory root, whether or not it carries a note. |

## What the checks refuse

`python tools/memory-tree/annotations.py check [--only <arm>] [--base <rev>]` prints one line per
finding, `annotations: <arm>: <path>:<line> · <rule>`, then a summary per arm, and exits 1 on any
finding. An arm with nothing to grade prints `unarmed` and exits 0. The `check` verb is documented beside the marker namespace in [tags](tags.md).

- **`grammar`** — a head line the parser refuses (a bad tag, no `→`, a definition over 80
  characters, a bare `gov:feature` segment, a malformed `refs=`), a `MUST` or `NEVER` block with no
  `refs=`, a dated note block, and under `required` an unheaded comment block the change touched.
- **`resolve`** — a `refs=` id no record defines or a `refs=` path git does not track; under
  `every-comment-ref` also such ids and memory paths in every comment line of every profiled tracked file outside the memory root,
  its summary `<n> comment line(s) over <f> file(s) · <k> findings`. Under `notes` it prints `unarmed` only where no note exists.
- **`feature`** — an anchor no reuse entry of its tag names, an accepted entry whose anchor no line
  carries, a second anchor for one tag, and an anchor in a file no lexer reads. The entry-to-anchor
  direction binds an accepted entry only: a proposed entry whose anchor no line carries yet is listed,
  `proposed <name> · anchor gov:feature feature.<feature> not yet in the tree`, and counted on the summary
  line as `<p> proposed awaiting an anchor`, never red, so you see it before you accept it.
- **`markers`** — a `gov:<word>` the registry `tools/memory-tree/marker-words.toml` does not declare.
- **`span`** — a note and its `gov:end` lines that do not pair: `unterminated`, `orphan`,
  `mismatched`, `crossed` and `nested`, as [Spans and `gov:end`](#spans-and-govend) states.

Two more verbs serve other kits: `index` prints every head line's row as JSON, the bytes the
codebase map keeps as `memory/map/generated/annotations.json`, and `defined-ids --json` prints the
ids the memory tree defines and their slugs.

The drift report does not count a note's `refs=` as evidence that a unit shipped: a file whose only
lines citing an id are `gov:note` heads is dropped from that signal.
