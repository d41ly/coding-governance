# Brief — TOOL-aNamedLanding-4: the definition sniffer reads PHP's modifiers

**Serves:** research TOOL-aNamedLanding-4
**Caused-by:** TOOL-aNamedLanding-4

## The brief

### Goal

`DEFINITION_SNIFF` in `tools/lexicon/lexicon.py` decides whether a file holds a definition, and so what the coverage figure counts.
It misses a PHP class declared `final`, `readonly` or `final readonly`, and a method with a visibility and any other modifier, such
as `public static function for(`. A PHP file holding only those reads as one with no definition, and coverage is reported better
than it is. Found in an adopter on 2026-12-28.

### What was tried

- The class row with `(?:(?:abstract|final|readonly)[ \t]+)*class`, and one new row for methods,
  `(?:(?:abstract|final|public|protected|private|static)[ \t]+)+function[ \t]+&?[ \t]*\w`, match every shape above. A trial in memory
  over ten PHP shapes and four lines of prose matched each shape and none of the prose, `a public function of time` among them.
- `_SNIFF_WIDE` in `tools/lexicon/selftest.py` holds other rows of the pattern byte for byte, so those rows are left as they are.

### Acceptance

- One file of each shape is seen as holding a definition, and the same files read as empty over the pattern of today.
- The prose lines stay unmatched, and this repository's own naming check reads as before.

### Non-goals

- A PHP extractor, any other language, and a method with no `function` keyword.
