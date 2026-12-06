# Project continuity

Start with [AGENTS.md](../AGENTS.md) and [PROJECT_MEMORY.md](../PROJECT_MEMORY.md). Use [HANDOVER.md](HANDOVER.md) for next steps and [SESSION_LOG.md](SESSION_LOG.md) for history.

[BASELINE_INVENTORY.tsv](BASELINE_INVENTORY.tsv) captures the tracked files at the pre-memory commit `a867b28b290e2c1661393b562280b9107823a71c`. Git blob SHA values identify tracked Git objects; they are not raw document SHA-256 values. For a current inventory, use the Git tree and document register. A local checkout can run `git ls-tree -r HEAD` and `git log --oneline`. To compare changes since this baseline, run `git diff --name-status a867b28b290e2c1661393b562280b9107823a71c HEAD`.

All files in this directory are public. Do not store secrets or private personal data.
