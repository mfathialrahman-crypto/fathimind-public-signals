# Live Status

**Last public update:** 2026-12-11

```
HelixMind            : Operational (v1.2)
MFR-Cognition        : STABLE  v4.2.257  — expanded host metrics, hardened redaction
AetherMind           : Operational — cycle actions SHA-pinned
SovereignEvolution   : Active (v1.44) — daily actions SHA-pinned
Public Core Pro      : 2.2.18+pro (MIT, zero dependency) — Production Decision Layer + additive evidence_summary transparency (total/independent/dependent counts), CI green, mypy --strict clean, 39 tests passed, 98% coverage on core module
Shared contracts     : RFC-0001 schemas (public handbook)
```

Verified signals (evidence-based):
- Public Core: `VERSION = "2.2.18+pro"` on repository main (product constant in version.py). Version sources aligned (version.py + pyproject.toml + README badge). Production Decision Layer fields present and schema-validated, including recommended_action on all paths; schema requires the field. Additive evidence_summary field for independence-penalty auditability. Pure-Python report validator present. Zero-dependency MIT package. README version badge and text aligned. AGENTS.md review footer refreshed. from_json preserves optional created_at and record_id for replayable trails; stricter ISO 8601 validation for created_at. CLI: `--demo` flag; positional file path works; `--validate` covers demo and JSON paths. Fingerprint type-guard regression present. Coverage gate ≥85% enforced in CI (actual ~98%). 39 tests passed on independent local verification 2026-12-10 (pytest, Python 3.10). mypy --strict clean. CI green on main after demo-step input fix.
- AGENTS.md present with long-horizon section and current review footer across HQ, Core-Pro, and public-signals.
- Private engines: versions aligned per FathiMind handbook (Helix v1.2, Cognition v4.2.257, Aether v1.3, Evolution v1.44). Local suites verified in prior cycles. GitHub Actions on private repos may be affected by account billing limits; local verification does not replace CI.
- Decision traces remain private; only redacted status is published here.

Not claimed here:
- Numeric HelixMind score (e.g. 100/100).
- Exact wall-clock proof of every scheduled job outside observed Actions runs.
- Unverified CI green status for private-repo workflows under billing constraints.
- Performance claims beyond what tests and CI demonstrate.

No secrets, tokens, hostnames, or private state files are published in this repository.
