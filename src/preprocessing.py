import pandas as pd
import numpy as np


def prepare(raw: pd.DataFrame) -> pd.DataFrame:
    if raw.duplicated(["frame", "object"]).any() or not raw.drop_draw.between(0, 1).all():
        raise ValueError("Invalid scene sample")
    return raw.assign(seconds=raw.frame / 10)


def observe(sample: pd.DataFrame, dropout: float, noise: float) -> pd.DataFrame:
    visible = (sample.drop_draw >= dropout) & ~sample.occluded
    return sample.assign(
        x=np.where(visible, sample.true_x + noise * sample.noise_x, np.nan),
        y=np.where(visible, sample.true_y + noise * sample.noise_y, np.nan),
    )
