# TOOL-aPunctualBrief-1 leg-tail 1 — shell hygiene (a quoting hazard) failed in run unattended-179882037557212431090-3130788

**Serves:** leg-tail TOOL-aPunctualBrief-1

- **Leg:** shell hygiene (a quoting hazard)
- **Hash:** 52032da7ee0303807cea52d7ec780d49a0975706
- **Run:** unattended-179882037557212431090-3130788
- **Sha:** 42e4d89ff7f1aafb32bf54c26dab72b99be1c311
- **Cause:** run:aPunctualBrief

```
# run-gates | leg shell hygiene (a quoting hazard) | exit 1
sh-hygiene: quoting — 174 tracked shell source(s) scanned, 210 site(s) in 91 key(s)
sh-hygiene: 1 quoting finding(s).
  tools/roles/adopt-roles.test.sh: 1 `heredoc-source` site(s) and no registry row declares them — write the source file with the edit tools, or keep it a tracked file the script copies: a heredoc mangles backslashes and carries the writer's line endings
    tools/roles/adopt-roles.test.sh@c598ac80:7034  cat > "$A81U/brief_row.py" <<'PY'
```
