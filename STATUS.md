# Public snapshot

This file is not a live status board. CI fetches Core Pro `main` and fails if the version below is not the `VERSION` assignment in that repository.

```
HelixMind            : handbook echo v1.2 (not measured here)
MFR-Cognition        : handbook echo v4.2.257 (not measured here)
AetherMind           : handbook echo; pin check lives in that repository
SovereignEvolution   : handbook echo v1.44 (not measured here)
Public Core Pro      : 2.2.27+pro
Shared contracts     : RFC-0001 schemas in the handbook repository
```

Checked on each CI run:
- `VERSION` from core `version.py` appears in this file and in README.md
- the core test workflow contains `--cov-fail-under=100`
- the core test workflow keeps `contents: read`

Not claimed here:
- A coverage percent copied by hand
- Proof that every scheduled job ran
- A numeric HelixMind score
- Host names, tokens, or private decision payloads
