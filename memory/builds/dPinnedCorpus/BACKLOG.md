# dPinnedCorpus — asks

## Asks
- TOOL-dPinnedCorpus-5 · filed 2026-12-23 · backlog.derive_ready's R4 resolves an ask's seen locator as a literal tree path, so the 93 asks whose locator reads the install-prefix placeholder instead of the kit's tree path (tools/<kit>/...) grade R4 no forever and can never mandate a build; resolve the placeholder to the repository's tool root before the existence check, or refuse the placeholder spelling at the ask's write boundary · seen `tools/memory-tree/backlog.py`@ef070509fa · accept an ask whose seen locator spells the install-prefix placeholder for a tracked kit file grades R4 yes, or its write is refused naming the tree path

## Dispositions
- SEV · TOOL-dPinnedCorpus-5 · MED · dPinnedCorpus had to add a SCOPE row per ask before its build-readme scaffold would accept the mandate, and every other build carrying such an ask meets the same refusal
- KEEP · TOOL-dPinnedCorpus-5 · open for a memory-tree build: this build fixes the recall floor, and the R4 locator fix belongs to backlog.derive_ready
