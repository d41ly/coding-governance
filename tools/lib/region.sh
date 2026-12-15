# region.sh — the marker-region factory's shell twin (TOOL-dLinkedLibrary-18 S3). Sourced, never run.
#
# The canonical copy. `<prefix>/lib/` is gov-internal and ships nothing, so each kit file that reads
# or writes a marker region carries the `region_sh` block inline, and the unattended library the
# `gen_region_awk` block, byte-identical; `<prefix>/lib/resolve-python.test.sh`'s parity table reds a
# copy that drifts. The contract is `region.py`'s, beside this file: a marker line IS the marker after
# one trailing CR is stripped, a line that begins with it and is not it is malformed, and a pair is
# exactly one open and one close, the close after the open.
#
#   region <file> <open> <close>                 the lines between the pair; `-` reads stdin
#   splice <file> <open> <close> <payload-file>  the file with the payload between the pair
#   print_block <open> <close> <k> <file>        the k-th labelled block whole, markers included
#
# `region` and `splice` exit 3 on a malformed pair, a different answer from an empty slice. THE ORDER
# CHECK IS NOT DECORATION: a transposed pair satisfies a count-only check, and `splice` once moved a
# truncation over the run-state file that way.

# >>> region_sh -- canonical copy: region.sh in the gov lib dir (byte-identical; gated)
region()   { awk -v o="$2" -v c="$3" '
               { ln=$0; sub(/\r$/,"",ln) }
               index(ln,o)==1 { if (ln!=o) bad=1; no++; if (no==1) oat=NR; if (nc==0) inside=1; next }
               index(ln,c)==1 { if (ln!=c) bad=1; nc++; if (nc==1) cat=NR; inside=0; next }
               inside { print }
               END { if (bad || no!=1 || nc!=1 || cat<oat) exit 3 }' "$1"; }
splice()   { awk -v o="$2" -v c="$3" -v pf="$4" '
               { ln=$0; sub(/\r$/,"",ln) }
               index(ln,o)==1 { if (ln!=o) bad=1; no++; if (no==1) oat=NR; print
                                while ((getline pl < pf) > 0) { sub(/\r$/,"",pl); print pl }
                                close(pf); skip=1; next }
               index(ln,c)==1 { if (ln!=c) bad=1; nc++; if (nc==1) cat=NR; skip=0; print; next }
               skip { next }
               { print }
               END { if (bad || no!=1 || nc!=1 || cat<oat) exit 3 }' "$1"; }
# <<< region_sh

# The gen family's strip: the lines outside every `<!-- gen:<name> -->` region, regions nesting by
# depth, each marker pattern anchored at the end of the line so a marker carrying trailing text reads
# as content, which the Python `scan_family` refuses (§8 F3 of the unit's spec). One single-line
# assignment, because the memory-tree kit's deviation join reads its text.
# >>> gen_region_awk -- canonical copy: region.sh in the gov lib dir (byte-identical; gated)
GEN_REGION_AWK='{ sub(/\r$/, "") } /^<!-- gen:[^ ]+ -->$/ { g++; next } /^<!-- \/gen:[^ ]+ -->$/ { if (g > 0) g--; next } !g'
# <<< gen_region_awk

# The k-th block of <file> opening on a line that IS <open>, or <open>, a space and a label, through
# the next line that is <close> or <close> and a label, both markers printed, CRs kept; nothing when
# there is no k-th. Outside both blocks: only gov-internal suites source it.
print_block() {
  awk -v o="$1" -v c="$2" -v k="$3" '
    { ln = $0; sub(/\r$/, "", ln) }
    !f && (ln == o || index(ln, o " ") == 1) { i++; if (i == k) f = 1 }
    f { print }
    f && (ln == c || index(ln, c " ") == 1) { exit }' "$4"
}
