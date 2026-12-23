# Autonomous Vehicle Perception · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 6 passed in 4.71s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8518 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

Three hand-scored frames with errors of 5 px, unmatched and 0 px yield mean matched error 2.5 px, a 66.67% match rate, and one ID switch. The synthetic scene has 540 object-frames. Tests exercise gating, one-to-one matches, empty frames, expiry and reacquisition.

```text
540 generated rows
10% dropout
The Kalman tracker matched 99.6% of object-frames with 2.46 px mean error and 2 switches; last-observation tracking had 2 switches.
                  Matched error (px)  Match rate (%)  Identity switches
Kalman                        2.4586         99.6296                  2
Last observation              3.7268         99.6296                  2
40% dropout
The Kalman tracker matched 98.5% of object-frames with 3.04 px mean error and 4 switches; last-observation tracking had 4 switches.
                  Matched error (px)  Match rate (%)  Identity switches
Kalman                        3.0421         98.5185                  4
Last observation              4.2091         98.5185                  4
```

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: Scoring is a gated nearest-position comparison in a flat synthetic image plane. Ambiguous crossings can switch assignments. There is no real camera or vehicle control.

## Browser downloads and boundaries

Chromium changed the decision to **40% dropout** and selected **Vehicle 1**. The downloaded JSON reproduced the three displayed metrics (3.04, 98.52, 4.00). All 180 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection. Browser inspection verified registered animation frames and exercised Play and Pause.

Scale 0.5 with seed 0 generated 270 records. Scale 2 with seed 99999 generated 1,080. The most stressful decision option ran at both ends of the numerical control. The output contained 270 and 1,080 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8518
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
