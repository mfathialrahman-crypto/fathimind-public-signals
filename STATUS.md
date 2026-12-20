# Live Status

**Last public update:** 2026-12-20

```
HelixMind            : Operational (v1.2)
MFR-Cognition        : STABLE  v4.2.257  — expanded host metrics, hardened redaction
AetherMind           : Operational — cycle actions SHA-pinned
SovereignEvolution   : Active (v1.44) — daily actions SHA-pinned
Public Core Pro      : 2.2.27+pro (MIT, zero dependency) — Production Decision Layer + CI-width risk adjustment + correct prior_belief seeding, 52 tests passed, 99% coverage, mypy --strict clean; GitHub Actions test/demo matrix and type-check passed on main commit 0bd918a
Shared contracts     : RFC-0001 schemas (public handbook)
```

Verified signals (evidence-based):
- Public Core: `VERSION = "2.2.27+pro"` on repository main (product constant in version.py); pyproject.toml and README version references align. Decision layer incorporates approximate 95% CI width into expected_utility and risk_adjusted_confidence. Production Decision Layer fields and evidence_summary are present; pure-Python report validator and CLI (`--demo`, `--markdown`, positional file path, `--validate`) are present. On 2026-12-20, Actions run [50595985884](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro/actions/runs/50595985884) passed the Python 3.10–3.13 test/demo matrix, strict mypy on Python 3.12, and version consistency on main commit `0bd918a0dafa20e47e4810af719fd62433a3a1a0`. The repository's latest commit message records 52/52 tests and 99% coverage; this status does not claim a new independent local run in this cycle.
- AGENTS.md present with long-horizon engineering constitution and current review footer across HQ, Core-Pro, and public-signals.
- Private engines: versions aligned per FathiMind handbook (Helix v1.2, Cognition v4.2.257, Aether v1.3, Evolution v1.44). These private components were not independently inspected in this cycle. Local verification does not replace CI.
- Decision traces remain private; only redacted status is published here.

Not claimed here:
- Numeric HelixMind score (e.g. 100/100).
- Exact wall-clock proof of every scheduled job outside observed Actions runs.
- Unverified CI green status for private-repo workflows.
- Performance claims beyond what tests and CI demonstrate.

No secrets, tokens, hostnames, or private state files are published in this repository.
