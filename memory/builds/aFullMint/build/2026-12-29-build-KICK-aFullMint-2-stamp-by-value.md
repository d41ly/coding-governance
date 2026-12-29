# KICK-aFullMint-2 — which commit vouches for the watched files: three rules over the landed history

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

Round 2 of the closing review found that check 5 trusts the newest stamp by date, which may be one a merge threw away. This probe chose the
rule that replaces it. The instrument is `2026-12-29-build-KICK-aFullMint-2-stamp-by-value.py` beside this record, run at 45004d3835 on node a, 2026-12-29.

## The rules

- **As at b917efc7** — green where the newest stamp by date contains the newest watched commit.
- **Gated** — as above, but by the commit `V` that introduced the stamp value `HEAD` carries, and green too where the watched files of `V` and `HEAD` differ by version markers alone.
- **Full** — green exactly where the watched files at `HEAD` are those of `V`, version markers aside. No date and no ancestry is read.

`V` is the last line of `git log --topo-order --ancestry-path -m --no-patch --format=%H -S<the last-audit value> <its sha>..HEAD`. The value holds a time and a sha, so one commit introduces it.

## What would make the full rule lose

One landed commit that is green at b917efc7's rule and red at the full one, with nothing unaudited in it.

## What was seen

The probe took each first-parent commit of `origin/main` from the tip back to bd1b5be707 of 2026-09-05, 976 commits (PINNED 2026-12-29), and was stopped there.

| Commits | As at b917efc7 | Gated | Full | Watched files, `V` to `HEAD` |
|---|---|---|---|---|
| 50 | red | green | green | version markers alone |
| 48 | red | green | green | equal |
| 0 | green | red | red | — |
| 0 | green | green | red | — |

Every other commit gave one answer under all three rules, or carried a stamp check 3 refuses.

## The pick

The full rule. It turns no landed commit red, it needs neither the search for the newest stamp nor the ancestor test, and it also reds a merge that drops an audited change with no marker moved,
which `KICK-aFullMint-4` had filed. The gated rule leaves that case green.
