"""scan_words — the CANONICAL `scan_words_py` block (TOOL-dLinkedLibrary-14 S7): every whole-word match of a list of
literal words over a tree's tracked files, from ONE `git grep -o -z -w -F -f -` call with the words on stdin, so the
argument list does not grow with the words and no word reaches git as an option.

Lifted at its second instance from drift-audit's open-asks signal. This lib dir ships nothing and a kit imports no
sibling kit, so the block between the markers travels INLINE, byte-identical, in the drift-audit kit's
`drift_report.py` and the playbook-render kit's `gov_code.py`; the `scan_words_py` row of the resolver test's
PARITY_ROWS reds a copy that drifts. A carrier imports `subprocess` itself.
"""
import subprocess


# >>> scan_words_py -- canonical copy: scan_words.py in the gov lib dir (byte-identical; gated)
def scan_words(root, words, pathspecs):
    """`(hits, None)`, `hits` each matched word's `{path: count}` over the tracked files `pathspecs` names, every
    one when it is empty; `({}, None)` on no match, git's exit 1; `(None, <git's last stderr line>)` on any exit
    above 1, which judges nothing. `-z` splits a path from its match by NUL, never by a ':' a path may hold."""
    if not words:
        return {}, None
    got = subprocess.run(["git", "-C", str(root), "grep", "-o", "-z", "-w", "-F", "-f", "-", "--", *pathspecs],
                         input="".join(w + "\n" for w in words), capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if got.returncode > 1:
        return None, ((got.stderr or "").strip().splitlines() or [f"exit {got.returncode}"])[-1]
    hits: dict = {}
    for line in got.stdout.splitlines():
        path, _, match = line.partition("\0")
        held = hits.setdefault(match.strip(), {})
        held[path] = held.get(path, 0) + 1
    return hits, None
# <<< scan_words_py
