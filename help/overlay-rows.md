# Overlay rows — changing one of gov's structured rows

Gov ships structured rows as well as instruction units: a kind the kinds register lists with a `schema`
(`tools/playbook/kinds.toml`) has rows your repository may add, amend, replace or exclude. You do it the
way you change a unit (see [the instruction overlay](overlay.md)): from your own row in
`.governance/instructions.toml`, never by editing gov's row, which the next update overwrites.

The first kind to register a schema is the loop's items, `kind.item`, whose schema is
`tools/loop/item-schema.toml` and whose rows, fields and fixed rows the [loop definition](loop.md) page
describes. The examples below use a kind `fixture` whose schema declares the open set fields `grants`
and `needs`, the open scalar `ceiling`, and its owner seat at segment 1.

## See one kind's composition

`python tools/playbook/overlay_rows.py compose --kind item` composes the repository you run it in at <!-- usage: script:tools/playbook/overlay_rows.py#compose dd930bb1 -->
its last commit and prints one JSON object: `rows`, the composed rows; `states`, each gov row's state;
`held` and `stale`, the held patches and the stale edges; `operations`, each patch operation classified
`widens` or `narrows`; and `pins`, each gov row's eight-hex pin, the one an `amends` or `supersedes`
names. It exits 1 with each line of a refusal, and 2 naming `unarmed` and the path where the kind is
not registered with a schema, its schema file is absent, or your last commit holds no copy of the
kind's gov rows yet, as right after a first install, before its commit. A `schema` that names a file outside your repository, by an
absolute path, a `..` or a link, is refused by name, exit 1, and nothing of that file is read. The report a render prints passes over
a kind with no schema or no rows, and where you have staged something it reads what you staged.

`compose --kind <kind> --rows -` also reads a JSON array of rows on standard input and adds them after
your overlay's own rows, each as one of yours: the rows a scenario a build was placed under activates
(see [the loop definition](loop.md), choosing a build's scenario). Each meets every refusal a row of
your overlay meets, the owned seat, a fixed field, a fixed row, an edge's pin and the row checks, and
keeps the `source` it arrived with, the scenario's tag, so a refusal names it. A row that is no object,
or one typing `origin`, is refused, exit 1; any `--rows` value but `-` is a usage error, exit 2.

The array takes one more element form, `{"exclude": "<tag>"}`, an object whose only key is `exclude`:
an exclusion a build applied to its own flow (see [the loop definition](loop.md), a build's own
changes). Its tag joins `instructions.exclude`'s tags before the composition runs, so it meets every
check an entry of that set meets, a fixed row, a tag a composed row still needs, a policy key naming
it, and those refusals name `instructions.exclude`. An `exclude` holding no tag is refused, exit 1.

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
python tools/playbook/overlay_rows.py compose --kind item
```

## Your own tag

A row of yours is tagged with `adopter` at the seat the kind's schema declares (`owner-seat`), for
example `fixture.adopter.extra`, so it never collides with a gov tag. A schema may list more than one
seat, `owner-seat = [2, 1]`, and a row of yours then holds `adopter` at any one of them: the item kind
takes `item.test.adopter.<name>` for an item of a gov stage and `item.adopter.<stage>.<name>` for
an item of a stage of your own. Gov's packs never ship `adopter` at any listed seat,
and a row of yours without it is refused under `owned`. You never write `origin`: every row read from
the overlay is the repository's, and a row typing `origin` is refused.

## Add a row

A `[[<kind>]]` table holding `tag` and the fields the schema declares; any other key is refused.

```toml
[[fixture]]
tag = "fixture.adopter.extra"
grants = ["read"]
ceiling = "low"
```

## Amend one of gov's rows

`edges = "amends=<tag>@<hash8>"` names gov's row and patches only the fields you name. A set field takes
`add` and `remove` lists; a scalar takes its new value. Every other field stays gov's as shipped.

```toml
[[fixture]]
tag = "fixture.adopter.alpha-tuned"
edges = "amends=fixture.alpha@1a2b3c4d"
add = { grants = ["write"] }
remove = { needs = ["fixture.beta"] }
ceiling = "high"
```

`add` or `remove` naming a scalar or an undeclared field is refused, naming the field.

## Replace one of gov's rows

`edges = "supersedes=<tag>@<hash8>"` puts your whole row in gov's place: it answers to gov's tag, so
every row naming gov's tag resolves to yours.

## Exclude one of gov's rows

List its tag in `instructions.exclude` in `.governance/policy.toml`, the same key that excludes units:

```toml
[instructions]
exclude = ["fixture.beta"]
```

The row is absent from the composition and its state reads `excluded`. A listed tag no gov row holds is
refused.

## Pins

A pin is the first eight hex digits of a hash over the row's canonical form: its fields as JSON, keys and
set values sorted, each string's whitespace folded. Reordering gov's keys or re-wrapping a string does
not move it. A pin with no `@`, one that is not eight hex digits, and one matching no revision of gov's
row are each refused.

## When gov changes a row you pin — instructions.stale

Gov's change records say whether each change to a row was `editorial` or `semantic`. Behind editorial
records only, your pin stands and nothing flags. A renamed row takes your edge with it, keeping the pin;
a split or removed row orphans it: an orphaned amendment is held out, an orphaned replacement runs on
its own, and each files an order. Behind a semantic record the edge is stale, and the
`instructions.stale` policy key decides what update does:

- `order` (the default) applies your patch over gov's new row and files an order to review it;
- `warn` applies it, prints the stale edge and journals it in `.governance/journal/stale-edges.tsv`,
  filing no order;
- `refuse` holds the update until you re-pin the edge with `instructions_edit.py`.

Under `order` and `warn`, a patch that no longer applies (gov's new row lacks a field you patch) is held
and gov's row runs as shipped, the order or the warning naming the field.

Each gov row's state is one of `unchanged`, `amended`, `replaced`, `excluded`, `stale` and `orphaned`.

## What you may not change, and how a widening is reported

A kind's schema says, field by field, what your rows may touch. A field is **open** when it declares
`widens`, the direction that widens it: `add` on a permission set such as `grants`, `remove` on a
constraint set such as `needs`, or an ordered list on a scalar such as `ceiling = ["low", "mid", "high"]`,
where a later value is wider, or on a numeric scalar the direction `widens = "rises-only"`, under which
your patch may raise the field's number and never lower it. A whole number or a string of decimal
digits is a number, so `"8212"` and `8212` are one value; a sign or a decimal point makes no number.
Every other field is **fixed**: one whose `fixed-by` names what fixes it (a principle, a floor item, or
a parser of gov's tools), and one that declares neither, which reads fixed by default. A schema may also list whole fixed rows under `[[fixed-row]]`. Nobody types the class: a
schema writing `class` is refused.

Update refuses the composition, naming the row, the field and what fixes it, when your overlay:

- amends a fixed field, whether or not gov's row ships it;
- amends or supersedes a fixed row, the refusal saying `a widening` when the patch would widen it;
- supersedes a row with a fixed field changed or dropped;
- excludes a fixed row;
- sets an ordered scalar to a value outside its order;
- lowers a `rises-only` scalar below gov's number, by `amends` or `supersedes`, the refusal saying
  `never lowered`, or sets it to a value that is no number.

An exclusion is also refused while something still relies on the excluded tag: another active row of any
kind holding it in a field whose schema `ref` role is `needs`, `actor` or `grants` (the refusal names the
row and the field), or a tag-valued policy key naming it, such as `roles.harness.builder` (the refusal
names the key). Take the tag from that row or key first, for example with an `amends` whose `remove`
drops it from `needs`. A requirer's member counts in its own spelling, read as the tag it names:
`role:<slot>` as `role.<slot>`, so an item whose `actor` is `role:gov-builder` relies on an excluded
`role.gov-builder`, and a leg's name, a trailing `?` aside, as its tag in the leg manifest
`gate-legs.json`, so a role granting `lexicon naming predicates?` relies on
`leg.lexicon.lexicon-naming-predicates`. The refusal then names the member as spelled.

Every patch operation the composition applies is classified `widens` or `narrows` from the field's
declared direction alone; a value equal to gov's is no operation. Where gov's own value sits outside
the field's order, any listed value reads `widens`, and where it is no number on a `rises-only` field,
any number does. The composition lists each widening with its row,
field, operation and gov's value, and the update's report prints each one, so what your repository widened
is never a guess.

## Reading the update's report

`govkit update --write` renders your charter again, and that render reports on every row and unit you have, whichever kit
the release moved. `update` prints it under `govkit update — composition: <n> line(s)`:

```text
  unchanged          [gov:item     ] item.build.pass
  amended            [gov:item     ] item.build.review
  repository         [repository   ] item.build.adopter.review-tuned · kind item · amends=item.build.review@1a2b3c4d
  widening           [repository   ] item.build.adopter.review-tuned on item.build.review · needs remove item.build.lint (gov: item.build.lint)
  review             [gov:item     ] item.build.new-gate · upstream of item.build.adopter.deploy-preview
  lost               [repository   ] item.build.adopter.pass-tuned · patch orphaned, its gov row item.build.old ended
```

It reads what the update has just staged, so it is about the release you are taking, before you commit it.

| Word | What the line says | What you do |
|---|---|---|
| `unchanged`, `amended`, `replaced`, `excluded`, `stale`, `orphaned` | the state of one of gov's rows, as above | a `stale` or `orphaned` one has an order in `.governance/outbox/` |
| `repository` | a row of your own, with its kind and the edge it has | nothing |
| `widening` | one value by which a patch of yours allows more than gov does | check that you still mean it |
| `review` | a row that gov has added and that a row of yours needs, directly or through others | read the new row. Your own may now wait for it, or run after it |
| `lost` | a change of yours that no longer applies | see below |

One line after the update's gate legs counts every word, its zeros too. If it ends in `no report was read`, there was no
report, and its zeros mean nothing. That is so under `GOVKIT_RERENDER=0`, in [an offer](offers.md), and where the render
was refused.

**A line `lost` is a change that this update took from you.** Each one prints once, at the update that took it:

- `patch orphaned`: gov ended the row that your patch amends. The patch is held out. Point it at another row, or drop it.
- `its row runs on its own`: gov ended the row that yours replaced. Yours still composes, in nobody's place.
- `patch held`: gov's row no longer has a field that your patch names, so all of that patch is held out. Take the field out
  of it, and pin it again.
- `restored leg`: you had taken one of gov's checks out of your own list of legs, and the update put it back. Today every
  update does, since no key holds a leg out yet: `instructions.exclude` does so once gate legs are a kind with a schema.

**The exit code says it too.** `update` ends on one of four:

| Exit | Meaning |
|---|---|
| 0 | clean |
| 1 | it has findings, for instance a setting nobody filled in, and none of your changes is lost |
| 2 | it was refused |
| 3 | a change of yours is lost. Any findings print as well, so read them all |

A script of yours that wraps `update` and takes 1 for "something is wrong" now meets exit 3 as well.
