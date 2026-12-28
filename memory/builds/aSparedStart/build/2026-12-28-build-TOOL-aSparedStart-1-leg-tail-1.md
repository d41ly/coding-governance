# TOOL-aSparedStart-1 leg-tail 1 — shell hygiene (a quoting hazard) failed in run unattended-17984269152379467330-2035534

**Serves:** leg-tail TOOL-aSparedStart-1

- **Leg:** shell hygiene (a quoting hazard)
- **Hash:** b41c534572aa2627a2e7cdcfe730083ee9dec9ed
- **Run:** unattended-17984269152379467330-2035534
- **Sha:** 55285d792ce5c3fb75f6da23e54c9610babee02b
- **Cause:** run:aSparedStart

```
# run-gates | leg shell hygiene (a quoting hazard) | exit 1
sh-hygiene: quoting — 174 tracked shell source(s) scanned, 211 site(s) in 91 key(s)
sh-hygiene: 1 quoting finding(s).
  tools/hooks/annotations-read.test.sh: 2 `heredoc-source` site(s) and no registry row declares them — write the source file with the edit tools, or keep it a tracked file the script copies: a heredoc mangles backslashes and carries the writer's line endings
    tools/hooks/annotations-read.test.sh@967adf63:291  cat > "$C_POLICY/policy-mirror.js" <<'JS'
    tools/hooks/annotations-read.test.sh@967adf63:374  cat > "$TMP/no-listing.js" <<'JS'
```
