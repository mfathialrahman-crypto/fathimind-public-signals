# Live Status

**Last public update:** 2026-12-17

```
HelixMind            : Operational (v1.2)
MFR-Cognition        : STABLE  v4.2.257  — expanded host metrics, hardened redaction
AetherMind           : Operational — cycle actions SHA-pinned
SovereignEvolution   : Active (v1.44) — daily actions SHA-pinned
Public Core Pro      : 2.2.22+pro (MIT, zero dependency) — Production Decision Layer + CI-width risk adjustment + correct prior_belief seeding in Beta update, CI green (local), mypy --strict clean, 46 tests passed, 99% coverage on core module
Shared contracts     : RFC-0001 schemas (public handbook)
```

Verified signals (evidence-based):
- Public Core: `VERSION = "2.2.22+pro"` on repository main (product constant in version.py). Version sources aligned (version.py + pyproject.toml + README badge). Bayesian prior now correctly seeded from `prior_belief` (regression fixed). Decision layer incorporates approximate 95% CI width into expected_utility and risk_adjusted_confidence (capped). Production Decision Layer fields present and schema-validated, including recommended_action on all paths; schema requires the field. Additive evidence_summary field for independence-penalty auditability. Pure-Python report validator present. Zero-dependency MIT package. README version badge and text aligned. AGENTS.md review footer refreshed. from_json preserves optional created_at and record_id for replayable trails; stricter ISO 8601 validation for created_at. CLI: `--demo`, `--markdown`, positional file path, `--validate`. Fingerprint type-guard regression present. Coverage gate ≥85% enforced in CI (actual 99%). 46 tests passed on independent local verification 2026-12-17 (pytest, Python 3.10, 99% coverage). mypy --strict clean. Local verification confirms stability; CI status on main not re-checked in this cycle.
- AGENTS.md present with long-horizon section and current review footer across HQ, Core-Pro, and public-signals.
- Private engines: versions aligned per FathiMind handbook (Helix v1.2, Cognition v4.2.257, Aether v1.3, Evolution v1.44). Local suites verified in prior cycles. GitHub Actions on private repos may be affected by account billing limits; local verification does not replace CI.
- Decision traces remain private; only redacted status is published here.

Not claimed here:
- Numeric HelixMind score (e.g. 100/100).
- Exact wall-clock proof of every scheduled job outside observed Actions runs.
- Unverified CI green status for private-repo workflows under billing constraints.
- Performance claims beyond what tests and CI demonstrate.

No secrets, tokens, hostnames, or private state files are published in this repository.
