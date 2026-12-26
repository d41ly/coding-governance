# The origin check, `record_origin.py`

Every record the record door writes carries an origin, derived by the door and never typed. What each
value means is the adopt page's section [What `origin` means on a record](adopt.md#what-origin-means-on-a-record).
This page says where you see a record's origin, how the check re-derives it from history, and how the
values are ranked.

<!-- usage: script:tools/memory-tree/gov_record.py#new acafaf1e -->
To write a record, ask the door what its kind wants: `python tools/memory-tree/gov_record.py new <kind> --help`
names the kind's fields in order, the values a closed field takes, and one command line that passes once you
fill in `<slug>` and `<unit id>`, and `<stem>` for a kind you name yourself. `build-readme`, `spec`, `ask` and
`shape-run` take flags of their own, which the same call prints.

## Where a record shows its origin

`gov_record.py find` prints one row per record, `key · kind · build · origin · bytes · path:line`. The
fourth field is the origin the record's file carries, or `unrecorded` where its head carries none: a
record written before origins existed, or an id anchored in a file with no origin line, such as a spec.

`find` prints at most 40 rows, and past 40 its last line names the total and the flags that narrow it.
`--all` prints every matching row and no total line, for a script that must read them all. `--all` with a
question is refused (exit 2), because a question ranks only its nearest 200 records.

`gov_record.py show <key>` prints `origin <value>` as its first line, then the record or, with
`#<tag>`, the section. The line opens every slice, a section's included. `budget` counts the slice
alone, so the line adds nothing to a role's read budget.

## How the check derives an origin

<!-- usage: script:tools/memory-tree/record_origin.py 213f19c2 -->
<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries placeholders the shell reads as redirects -->

```bash
python tools/memory-tree/record_origin.py --check
python tools/memory-tree/record_origin.py --rank <value> <value>
python tools/memory-tree/record_origin.py --of <path> <path>
```

`--check` reads every tracked record under a build's `build`, `reviews` and `prompts` folders. A record
with no origin line is `unrecorded`: it is counted, and it is never red and never green. What each stored
value means is [What `origin` means on a record](adopt.md#what-origin-means-on-a-record). For each record
that carries one, the check reads history, never the door that wrote it:

1. The landing commit: the commit that added the record.
2. The landing build: the build folder the record sits in.
3. The subject: the unit ids the record's `**Serves:**` line names.
4. The subject's last change: the newest commit before the landing commit, on its first-parent line,
   whose subject or `Pass:` trailer names one of those ids. Its build is that id's slug.
5. The answer: `written` where no such commit exists or its build is the landing build, else
   `not-written`.

A stored `written` holds on `written`.
A stored `reconstructed` or `imported` value is graded on its provenance alone, in any build folder,
whatever the answer: a `reconstructed@<sha8> <sources>` value holds where the commit is the landing
commit or an ancestor of it and holds each source, and an `imported:<path>` value holds where the path
was a file at the landing commit's parent and lies outside the memory root.
So the adopt program's routing record and each ruling the record door imports read green in the
adoption build's own folder. Anything else is red. A red record prints one line naming its path, the
stored value, the derived answer and the commit and build that decided it, and the check exits 1.

When no record carries an origin, the check prints `origin — unarmed: 0 of <n> records carry an origin
line` and exits 0, which says it graded nothing. A shallow clone, a failed git call, or an origin given
twice or behind another comment prefix than its Serves line's exits 2 naming it.

Two gate legs run it. `record origin (stored origin against history)` runs `--check` over the repository.
`record origin selftest` builds a scratch repository per planted case, a `written` record whose subject
an earlier build changed among them, and the routing record and the ruling the real adopt program writes
in a scratch adopter's adoption build, and checks each one reds or passes as it should.

## The rank

`--rank` prints the values it is given in one order: `written` and `unrecorded` first, then
`imported:<path>`, then `reconstructed@<sha8> <sources>`. A word that opens no value continues the
`reconstructed@` value before it as one of its sources, and any other word exits 2 naming it. `--of`
prints `<path>`, its origin and its rank, tab-separated, one line per path, so a reader in another kit
ranks records with one call. The reuse digest sorts by this rank, a reconstructed record last.

## What the check does not check

- Whether a reconstructed record's sources support what it says. The check reads provenance, never content.
- Whether a record stored `reconstructed` or `imported` could have been `written`. A writer that
  under-claims ranks its record lower, which harms nothing.
- A codebase-map dossier `adopt reconstruct --land` writes, which carries an origin line but no Serves
  line, so no binding reads it.
- A record no commit adds yet. It is named `uncommitted` and not graded.
- A change to the subject on a merge's second parent, since only the landing commit's first-parent line is read.
- A unit a commit names in its body rather than its subject or its `Pass:` trailer.
