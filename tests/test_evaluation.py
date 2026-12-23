import numpy as np
from data.generate_data import generate
from src.preprocessing import prepare, observe
from src.evaluation import evaluate


def test_match_denominator_switch_and_error():
    sample = observe(prepare(generate()), 0, 0)
    d = sample[sample["object"].eq("Vehicle 1")].head(3)
    pts = d[["true_x", "true_y"]].to_numpy()
    scored, s = evaluate(d, [{1: pts[0] + [3, 4]}, {}, {2: pts[2]}])
    assert np.isclose(s["Matched error (px)"], 2.5)
    assert np.isclose(s["Match rate (%)"], 200 / 3)
    assert scored.switch.sum() == 1
