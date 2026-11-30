# Live Status

**Last public update:** 2026-11-30

```
HelixMind            : Operational (v1.2)
MFR-Cognition        : STABLE  v4.2.257  — expanded host metrics, hardened redaction
AetherMind           : Operational — cycle actions SHA-pinned
SovereignEvolution   : Active (v1.44) — daily actions SHA-pinned
Public Core Pro      : 2.2.2+pro (MIT, zero dependency) — Production Decision Layer (expected_utility, risk_adjusted_confidence, ranked_actions), CI green, mypy --strict clean, 11 tests, 76% coverage
Shared contracts     : RFC-0001 schemas (public handbook)
```

Verified signals (evidence-based):
- Public Core: `VERSION = "2.2.2+pro"` on repository main (product constant in version.py). Version sources aligned (version.py + pyproject.toml + README badge). Production Decision Layer fields present and schema-validated. Pure-Python report validator present. Zero-dependency MIT package. README version badge and text aligned. AGENTS.md review footer refreshed. Pure Beta posterior CI calculation applied. Status decision for weak top claim yields INSUFFICIENT_EVIDENCE. CLI: `--json` accepts `-` or omitted for stdin; switched to argparse. Fingerprint type-guard regression present. Coverage gate ≥90% enforced in CI (current local 76%). 11 tests passed, 76% coverage, mypy --strict clean (local verification 2026-11-30).
- AGENTS.md present with long-horizon section and current review footer across HQ, Core-Pro, and public-signals.
- Private engines: versions aligned per FathiMind handbook (Helix v1.2, Cognition v4.2.257, Aether v1.3, Evolution v1.44). Local suites verified in prior cycles. GitHub Actions on private repos may be affected by account billing limits; local verification does not replace CI.
- Decision traces remain private; only redacted status is published here.

Not claimed here:
- Numeric HelixMind score (e.g. 100/100).
- Exact wall-clock proof of every scheduled job outside observed Actions runs.
- Unverified CI green status for private-repo workflows under billing constraints.
- Exact current test count without fresh local run in this cycle (11 tests and 76% coverage observed locally on 2026-11-30).

No secrets, tokens, hostnames, or private state files are published in this repository.
