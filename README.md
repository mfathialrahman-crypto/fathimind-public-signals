# FathiMind Public Signals
[![CI](https://github.com/mfathialrahman-crypto/fathimind-public-signals/workflows/Public%20Signals%20Check/badge.svg)](https://github.com/mfathialrahman-crypto/fathimind-public-signals/actions/workflows/ci.yml)

[![Status](https://img.shields.io/badge/Signals-Live-brightgreen)](https://github.com/mfathialrahman-crypto/fathimind-public-signals)
[![FathiMind](https://img.shields.io/badge/FathiMind-Ecosystem-blueviolet)](https://github.com/mfathialrahman-crypto/FathiMind)
[![Core Pro](https://img.shields.io/badge/Core%20Pro-MIT-orange)](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro)

**Transparent, non-secret signals from the FathiMind cognitive operating system.**

This repository exists so the outside world can see high-level system health and verified project versions without exposing private engines, host details, internal decision traces, or secrets.

---

## Current Snapshot (2026-12-09)

| Signal | Value |
|--------|-------|
| **HelixMind** | Operational (v1.2) |
| **MFR-Cognition** | STABLE (v4.2.257) — expanded host metrics, hardened redaction |
| **AetherMind** | Operational — cycle actions SHA-pinned |
| **SovereignEvolution** | Active (v1.44) — daily actions SHA-pinned |
| **Public Core Pro** | v2.2.17+pro · zero-dependency MIT · main CI currently blocked at pytest collection (`Evidence` import missing); mypy --strict and version-consistency pass. PR #14 restores implementation; tests/CLI checks pass but demo step has an empty-stdin invocation defect. No current-main test-count or coverage claim. |
| **Shared contracts** | RFC-0001 schemas documented in the public handbook |

Core Pro version sources are aligned across `version.py`, `pyproject.toml`, and this public status snapshot. The production decision layer exposes expected utility, risk-adjusted confidence, ranked actions, and a recommended action. The pure-Python report validator and CLI validation paths are covered by the project test suite.

---

## What is published here

- High-level health and status only
- Public component versions and generation markers
- Links to the public MIT component and the handbook
- No host metrics, private paths, secrets, internal decision payloads, or private decision traces

## Verification boundaries

- Test and coverage statements refer to the recorded local verification for Core Pro on 2026-12-07; they are not a claim that every private repository's GitHub Actions workflows are green.
- Private-engine health is reported at the high level only; no numeric HelixMind score is claimed.
- Scheduled-job execution is not claimed unless supported by an observed run.
- Performance claims are limited to measured evidence.

## Philosophy

Stars measure bookmarks.  
**Traces measure whether a system worked this morning.**

FathiMind produces structured decisions with evidence, confidence, and audit trails. This repository is the public window onto that reality, with sensitive traces kept private.

## Related

- [FathiMind HQ (handbook)](https://github.com/mfathialrahman-crypto/FathiMind)
- [MFR Adaptive Intelligence Core Pro (MIT)](https://github.com/mfathialrahman-crypto/MFR-Adaptive-Intelligence-Core-Pro)
- [Profile](https://github.com/mfathialrahman-crypto)
