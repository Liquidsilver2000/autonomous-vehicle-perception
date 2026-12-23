import numpy as np
import pandas as pd
from src.association import assign
from src.preprocessing import observe
from src.evaluation import evaluate

F = np.array([[1.0, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]])
H = np.eye(4)[:2]


def track(frames: list, kalman: bool, noise: float, expiry: int = 4) -> list:
    tracks = {}
    next_id = 1
    history = []
    for points in frames:
        keys = list(tracks)
        for key in keys:
            state, cov, age = tracks[key]
            tracks[key] = (F @ state, F @ cov @ F.T + np.diag([0.2, 0.2, 0.3, 0.3]), age + 1)
        pairs = assign(np.array([tracks[k][0][:2] for k in keys]), points, 18)
        used = set()
        for i, j in pairs:
            key = keys[i]
            state, cov, _ = tracks[key]
            if kalman:
                gain = np.linalg.solve(H @ cov @ H.T + np.eye(2) * max(0.25, noise**2), H @ cov).T
                state = state + gain @ (points[j] - H @ state)
                cov = (np.eye(4) - gain @ H) @ cov
            else:
                state = np.r_[points[j], [0.0, 0.0]]
            tracks[key] = (state, cov, 0)
            used.add(j)
        for j, point in enumerate(points):
            if j not in used:
                tracks[next_id] = (np.r_[point, [0.0, 0.0]], np.eye(4) * 12, 0)
                next_id += 1
        tracks = {k: v for k, v in tracks.items() if v[2] <= expiry}
        history.append({k: v[0][:2].copy() for k, v in tracks.items()})
    return history


def analyze(sample: pd.DataFrame, decision: str, setting: int) -> dict:
    observed = observe(sample, int(decision.split("%")[0]) / 100, setting)
    frames = [
        g[["x", "y"]].dropna().sort_values("x").to_numpy() for _, g in observed.groupby("frame")
    ]
    detail, score = evaluate(observed, track(frames, True, setting))
    _, baseline = evaluate(observed, track(frames, False, setting))
    return dict(
        detail=detail,
        comparison=pd.DataFrame([score, baseline], index=["Kalman", "Last observation"]),
    )
