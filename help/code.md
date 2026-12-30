# Reading the code record: `gov code` and `gov map code`

**What it is.** The code record holds every definition a tree's code makes, its line range, the calls
between definitions and the tests that call them. `tools/playbook/gov_code.py` reads it for you, so a
lookup is one command instead of a text search and a file read. `show`, `callers` and `tests` read one
definition, `where` finds a word in every tracked file, and `map` lists the code by kit. No `gov` command
exists yet, so `gov code <verb>` and `gov map code` are spelled `gov_code.py <verb>` and `gov_code.py map`.

## Targets

`show`, `callers` and `tests` take one target:

- a key, `<path>::<qualified name>`, such as `tools/playbook/code_record.py::derive_code_record`;
- a path the record lists, which `show` answers with every definition of that file in line order, and
  `callers` and `tests` refuse, since they read one definition;
- a name, bare or dotted, which matches every definition whose qualified name is that name or ends in
  `.<name>`, so `g` and `Base.g` both find the method `g` of the class `Base`. When a name matches two or
  more definitions, `callers` and `tests` refuse and list the keys to pass instead.

## The verbs

- **Show a definition:** `python tools/playbook/gov_code.py show derive_code_record` prints one line per
  definition the target resolves to: its key, `function` or `class`, its path and line range, the
  first eight hex of its body hash, and its purpose, as [Purposes](#purposes) says.
  <!-- usage: script:tools/playbook/gov_code.py#show e854948e -->
- **Find its callers:** `python tools/playbook/gov_code.py callers tools/playbook/code_record.py::derive_code_record`
  prints a `calls —` line for each call the record resolved to the definition, then a `mentions —` line
  for each call it could not resolve that ends in the same name, such as `obj.h()` for a method `h`.
  A mention may be a call to another definition of that name, so the two are kept apart.
  <!-- usage: script:tools/playbook/gov_code.py#callers b0de06dd -->
- **Find its tests:** `python tools/playbook/gov_code.py tests derive_code_record` prints a `tests —`
  line for each call into the definition from a test file. <!-- usage: script:tools/playbook/gov_code.py#tests d686197d -->
- **Find a word:** `python tools/playbook/gov_code.py where scan_words` prints each tracked file holding
  the word as a whole word, with its count; paths after `--` narrow it, as in
  `python tools/playbook/gov_code.py where scan_words -- tools/`. It reads no record, so it answers for
  every language. It matches literal words only, never a pattern. <!-- usage: script:tools/playbook/gov_code.py#where c0b27ef4 -->
- **Map the code:** `python tools/playbook/gov_code.py map` prints one line per kit holding a code file,
  with its file and definition counts; the files under no kit are the kit `-`.
  `python tools/playbook/gov_code.py map tools/playbook` names the kit by its directory, as the map line
  prints it, and lists each of its definitions with the calls and tests into it.
  <!-- usage: script:tools/playbook/gov_code.py#map 2b34b4b3 -->

## The lines

```text
show       <key> · <kind> · <path>:<line>-<end_line> · hash <first 8 hex of the hash> · <purpose>
callers    calls — <caller key> · <caller path>:<line>
           mentions — <caller path>:<line> · <name>
tests      tests — <test path>:<line> · <test key>
where      <path> · <count>
floor      degraded — <why> · gov code where <name>
           not extracted for <ext> · gov code where <name>
empty      none — <target>
map        - code.<kit> — <files> files · <definitions> definitions · gov map code.<kit>
map <kit>  - <key> · <calls> calls, <tests> tests
```

Exit 0 when a verb prints a finding, 1 when it prints `none — <target>`, and 2 on a refusal: one
`gov-code: refused · <why>` line on standard error, for a malformed or ambiguous target, a file target
given to `callers` or `tests`, or a record that cannot be built, such as a ctags value with no ctags.

## Purposes

Each `show` line ends with the definition's purpose, one line saying what it is for. A purpose is derived
first, from a Python definition's docstring or, in another language, the `#` or `//` comment block right
above it: its first sentence, cut to 120 bytes at a word, and never a text that only repeats the name. A
comment that ends a line of code belongs to that line and is no purpose of what follows. The policy
key [`memory.code-enrich`](reference/policy.md#memorycode-enrich) says where the rest come from:

- `symbol-hash-slots`, the default: a slot an agent wrote in `memory/project/code-purposes.tsv`, keyed to
  the definition's body hash;
- `in-code-notes`: a `gov:note` whose span is the definition, such as one in the comment block above it;
- `derived-only`: nowhere, so a definition with no docstring or header has none.

A slot is fresh while its hash is the definition's body hash. When the body changes, the slot goes stale:
`show` still prints its text, marked `(stale)`, until a new slot replaces it. A definition with no purpose,
or only a stale one, shows `purpose pending` and is listed in `memory/project/code-purpose-pending.txt`,
which each landing re-renders.

**The agent's pass**, under `symbol-hash-slots` only:

1. `python tools/playbook/code_enrich.py pending --limit 40 --brief` prints a task for one agent: up to 40
   pending definitions, each with its key, its hash and its line range, then the rules and the answer
   format. `--kit tools/playbook` keeps one kit's definitions, and `--kit -` the files under none.
   <!-- usage: script:tools/playbook/code_enrich.py#pending 3f034fc9 -->
2. Give the task to an agent, and save the rows it returns, `<key> TAB <hash> TAB <purpose>`, to a file.
3. `python tools/playbook/code_enrich.py write rows.tsv` writes them as slots. It writes every row or none:
   a row whose key is not a definition, whose hash is not the definition's, whose purpose is longer than
   one line of 120 bytes, holds a control character or a backtick, only repeats the name, or names a
   definition that already holds a fresh slot is refused with its reason, and the command exits 2.
   <!-- usage: script:tools/playbook/code_enrich.py#write f750fcfe -->

Under the other two values `--brief` and `write` refuse, naming the value, so no agent writes a purpose nothing
reads.

## The floor: `gov code where`

`show`, `callers` and `tests` fall back to `where` when the record cannot answer, and say why first:

- **The record is degraded.** A derivation past its time ceiling is marked `time ceiling` and holds no
  rows, so the verb prints `degraded — time ceiling · gov code where <name>`.
- **The file's language is not extracted.** When the target's file has an extension the record names
  as `none:<ext>` (see [code languages](code-languages.md)), such as a Go file under the default
  [`memory.code-languages`](reference/policy.md#memorycode-languages) value, the verb prints
  `not extracted for <ext> · gov code where <name>`.

Then it prints `where`'s lines for `<name>`, the target's last name segment, or for a path target its
file name less the extension. The floor exits 0 when `where` finds the word and 1 when it does not.
`map` reads the rows too, so on a degraded record it refuses and names `where` instead.

## What it does not see

The record leaves out what only a run can show: dynamic dispatch, `eval`, a `bash -c` body and a call
built at run time. A mention is a name, not a resolved call. `where` counts words in tracked files, in
comments and strings too.
