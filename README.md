# Autonomous Vehicle Perception

Can motion prediction preserve identities as vehicles cross and detections disappear? Compare 10% and 40% dropout on the same road scene and noise draws.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Watch a simulated sensor lose and reacquire three moving vehicles, then compare two tracking rules. A low mean error can conceal lost identities because unmatched objects contribute only to match rate. Inspect all three metrics together.

## Data and analytical workflow

Three fictional vehicles traverse a 320-pixel-wide scene for 180 frames at 10 Hz. Paths intersect. Gaussian measurement jitter and a shared uniform dropout draw perturb each detection. Vehicle 2 also disappears near the crossing.

Compute time in seconds; mask occluded measurements and sort surviving detections by horizontal position. Only coordinate arrays enter the trackers. Predict position with a constant-velocity Kalman filter, then apply one-to-one minimum-distance assignment within 18 pixels. Unmatched detections start tracks. Tracks expire after four consecutive missed frames. The last-observation baseline uses the same assignment, detections and expiry.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8518
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8518
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. SciPy supplies gated linear assignment. NumPy implements Kalman propagation and correction. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

Scoring is a gated nearest-position comparison in a flat synthetic image plane. Ambiguous crossings can switch assignments. There is no real camera or vehicle control. Add variable object sizes and a separate camera-motion model.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default sensor jitter (px std. dev.).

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

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)

[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
