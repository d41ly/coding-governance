# aPunctualBrief — asks

## Asks
- TOOL-aPunctualBrief-4 · filed 2027-01-01 · TWO ODD SHAPES OF A BRIEF ROW ARE STILL READ THREE WAYS. `check-brief-recorded.sh` also matches a brief row that is quoted inside another row, and `read_brief_paths` keeps a trailing CR on the path. `brief_row.py` does neither. No row in this tree has either shape, so no verdict differs today. Found by the builder of TOOL-aPunctualBrief-1, whose spec leaves both shell readers as they are · seen `tools/unattended/lib-unattended.sh` matching `read_brief_paths() {` · accept a run record holding one row of each shape gets the same answer from the leg, the library and the module, held by one arm → tools/unattended/lib-unattended.sh
- TOOL-aPunctualBrief-5 · filed 2027-01-01 · held red: suite runtime lifecycle fixtures red at c19b8416 on the daily held job, run 53141675156 · seen `{prefix}/runtime/lifecycle_fixture.py`@c19b8416 run `python {prefix}/runtime/lifecycle_fixture.py` · accept the suite is green on the daily held job at the default branch's tip

## Dispositions
- SEV · TOOL-aPunctualBrief-4 · LOW · no verdict differs on any row this tree holds
- KEEP · TOOL-aPunctualBrief-4 · outside the scope of the three units, and the two shell readers were left unchanged on purpose
- SEV · TOOL-aPunctualBrief-5 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · TOOL-aPunctualBrief-5 · filed by an unattended run for the owning build; outside this build's goal
