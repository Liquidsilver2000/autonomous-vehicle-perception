import numpy as np
import pandas as pd


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n = round(180 * scale)
    phase = rng.uniform(-0.3, 0.3, 3)
    rows = []
    for frame in range(n):
        t = frame / (n - 1)
        for i in range(3):
            x = [25 + 270 * t, 295 - 270 * t, 45 + 220 * t][i]
            y = [68 + 27 * t, 96 - 27 * t, 108 + 8 * np.sin(5 * t + phase[i])][i]
            rows.append(
                (
                    frame,
                    f"Vehicle {i + 1}",
                    x,
                    y,
                    rng.normal(),
                    rng.normal(),
                    rng.random(),
                    i == 1 and 0.46 < t < 0.51,
                )
            )
    return pd.DataFrame(
        rows,
        columns=[
            "frame",
            "object",
            "true_x",
            "true_y",
            "noise_x",
            "noise_y",
            "drop_draw",
            "occluded",
        ],
    )
