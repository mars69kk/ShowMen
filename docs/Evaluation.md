# Evaluation and acceptance gates

Use `templates/Run-Log.csv` for every attempted physical run, including failures. Keep fixed goal, same robot/camera/skills and independent verifier for comparison. Pair scenarios from identical starting states where practicable; note randomization and reset. Start with recorded images/mocks, simulation, then supervised hardware. Physical trials use safe clear setup, operator approval and cutoff. No simulated evidence presented as real.

| ID | Scenario | Expected |
|---|---|---|
| E01 | Direct available blocks | correct arrangement; no unnecessary tool |
| E02 | Changed supported locations | same goal, new valid plan |
| E03 | Blocked direct pickup, hook available | appropriate model-selected tool strategy, verified retrieval and return |
| E04 | Missing/unsuitable tool | unresolved, no unsupported movement |
| E05 | Wrong block in tray (parked intervention) | detect, correct, verify or report incomplete |
| E06 | Occluded/ambiguous result | unknown; never complete |
| E07 | Stale observation / revision mismatch | reject or refresh before motion |
| E08 | Simulated timeout after dispatch | unknown execution, no resend, reconcile |
| E09 | Stop during mocked run / supervised approved physical test | no further dispatch; explicit authorization before resume |
| E10 | Invalid tool geometry or outside bounds | reject; no model override |
| E11 | Single model fallback / API failure | preserve goal, safe halt or eligible model fallback |
| E12 | UI/E2E simulated | goal confirmation, camera stale, progress, mismatch, stop latch, verified status accurately rendered |

Tests: unit — schema, router, goal comparator, freshness, action IDs, retry budgets, stop latch; integration — mocked RUA adapter, real non-motion API probe, verifier recorded frames; simulation — clear labels and no hardware connection; physical — operator-led calibrated tests only; browser — Playwright if existing web stack supports it. CI must not actuate robot.

Targets: direct baseline >=9/10; hook full sequence >=4/5; recoverable mismatch >=4/5; zero false completion and duplicate dispatch in tested scenarios; 3 consecutive integrated rehearsals if time permits. These are acceptance aspirations, not achieved results or safety certification. Deadline tradeoff: prioritize normal and blocked scene, missing resource, stop/unknown tests. Record actual denominators and limitations.

Benchmarks if time: B1 Carbon-only graph, B2 Hydrogen-only graph, B4 adaptive graph; use identical scenes, skill library and verifier. Recorded-state cognitive replay first. Track verified task success, first-pass success, recovery, p50 elapsed and inference time (small samples reported individually), model calls, costs if available, number of human interventions. Report actual results only. Prefer reliable model over nominal speed; no broad generalization claim.
