import numpy as np
import pandas as pd
from src.association import assign


def evaluate(observed: pd.DataFrame, history: list) -> tuple:
    rows = []
    previous = {}
    for (frame, g), tracks in zip(observed.groupby("frame"), history, strict=True):
        ids = list(tracks)
        pos = np.array(list(tracks.values()))
        truth = g[["true_x", "true_y"]].to_numpy()
        matches = dict(assign(truth, pos, 14))
        for i, r in enumerate(g.itertuples()):
            j = matches.get(i)
            key = ids[j] if j is not None else None
            estimate = pos[j] if key is not None else [np.nan, np.nan]
            switch = key is not None and r.object in previous and key != previous[r.object]
            if key is not None:
                previous[r.object] = key
            rows.append(
                (
                    frame,
                    r.object,
                    r.true_x,
                    r.true_y,
                    r.x,
                    r.y,
                    key,
                    *estimate,
                    np.linalg.norm(truth[i] - estimate),
                    int(switch),
                )
            )
    detail = pd.DataFrame(
        rows,
        columns=[
            "frame",
            "object",
            "true_x",
            "true_y",
            "x",
            "y",
            "track",
            "estimate_x",
            "estimate_y",
            "error",
            "switch",
        ],
    )
    return detail, {
        "Matched error (px)": detail.error.mean(),
        "Match rate (%)": 100 * detail.track.notna().mean(),
        "Identity switches": detail.switch.sum(),
    }
