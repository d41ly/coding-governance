# Fix pass — aProppedDoor: the guide orders a README the opening refuses

**Serves:** journal TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

The rehearsal of the build's acceptance followed the prompt path of the verbs guide word for word, and `--open-build` stopped at check 122. Step 3 of "Start a run
from a PROMPT" in `tools/unattended/VERBS.template.md` orders "ALL SIX required front-matter keys", `slug`, `node`, `opened`, `streams`, `roster` and `ids`.
`gen_build_index.py` refuses `node`, `roster` and `streams` as derived keys, and with those out it refuses the README again, since no spec stands yet and no
`status:` key says what the build is.

- Correct that one passage and its copy in `memory/guides/UNATTENDED-VERBS.md`, which is the same bytes. It names the keys an opening is written with: `slug`, `opened`,
  `ids`, `authorized-by: prompt` and `status: OPEN`, and says that the last one comes out with the first spec, because the generator then refuses it.
- Read the generator for the truth of each word, `tools/memory-tree/gen_build_index.py`, and not this brief.
- Search the other shipped texts for the same list: the unattended Skill's template, the playbook path of the same guide, `skills/session-kickoff/SKILL.md`,
  `help/open-build.md`, `help/unattended.md` and the memory tree's hygiene guide. Correct each that orders a key the generator refuses, and say in your return which you read.
- Observe it: in a scratch clone under `%TEMP%/<short-name>`, a folder written as the old text orders is refused by the generator, and one written as the new text orders
  is not. Write both into the acceptance ledger of `TOOL-aProppedDoor-4` under a heading `## The opening's front matter`. The disk holds about 3 GB, so remove the
  clone when you are done.

## Rules

- No other change. No driver code, no test, no version line but the one a commit hook asks for.
- Never run a self-test suite, a gate or the bar.
- The unattended Skill renders to its size row with no byte to spare, and the row is not raised.
- The spec, its status and its text are the spec writer's. Edit none. A departure from the spec owes a deviation record, through `gov_record.py new deviation`.
- File no ask. Name what you could not repair in your return.
- A record cites code as `path#symbol` or by a pinned line, and a count beside a word such as "lines" carries `PINNED` or `DERIVED` on its line.
