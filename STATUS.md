# Live Status

**Last public update:** 2026-12-09

```
HelixMind            : Operational (v1.2)
MFR-Cognition        : STABLE  v4.2.257  — expanded host metrics, hardened redaction
AetherMind           : Operational — cycle actions SHA-pinned
SovereignEvolution   : Active (v1.44) — daily actions SHA-pinned
Public Core Pro      : 2.2.17+pro (MIT, zero dependency) — current main CI is blocked at test collection: ImportError cannot import name Evidence. Repair PR #14 passes its full Actions matrix (39 tests per Python 3.10–3.13, 96.75% coverage, CLI, demo, strict type-check, version consistency) but remains unmerged.
Shared contracts     : RFC-0001 schemas (public handbook)
```

Verified signals (evidence-based):
- Public Core main commit `25b3ca38f39aa2884a54ce02dd8c4cad4252a769`: `version.py`, `pyproject.toml`, and README declare `2.2.17+pro`. Latest main Actions run [#48313736706](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro/actions/runs/48313736706) fails during pytest collection because `Evidence` cannot be imported from `mfr_core_pro.py`; type-check and version-consistency jobs pass. Open [PR #14](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro/pull/14) restores the missing implementation. Its later run [#48356440440](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro/actions/runs/48356440440) passes all jobs: 39/39 tests on each of Python 3.10–3.13, 96.75% coverage, CLI checks, demo, strict type-check, and version consistency. The repair remains unmerged, so current main is still blocked.
- AGENTS.md present with long-horizon section and current review footer across HQ, Core-Pro, and public-signals.
- Private engines: versions aligned per FathiMind handbook (Helix v1.2, Cognition v4.2.257, Aether v1.3, Evolution v1.44). Local suites verified in prior cycles. GitHub Actions on private repos may be affected by account billing limits; local verification does not replace CI.
- Decision traces remain private; only redacted status is published here.

Not claimed here:
- Numeric HelixMind score (e.g. 100/100).
- Exact wall-clock proof of every scheduled job outside observed Actions runs.
- Unverified CI green status for private-repo workflows under billing constraints.
- Performance claims beyond what tests and CI demonstrate.

No secrets, tokens, hostnames, or private state files are published in this repository.
