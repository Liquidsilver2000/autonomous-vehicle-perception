import numpy as np
from src.model import track
from src.association import assign


def test_gating_and_unique_assignment():
    a = np.array([[0, 1], [1, 1], [11, 11]])
    b = np.array([[0, 0], [11, 12], [100, 100]])
    pairs = assign(a, b, 3)
    assert pairs == [(0, 0), (2, 1)]


def test_empty_frames_retire_and_recreate():
    empty = np.empty((0, 2))
    hit = np.array([[10.0, 11.0]])
    for mode in (True, False):
        h = track([empty, hit, empty, empty, hit], mode, 1, expiry=1)
        assert [list(d) for d in h] == [[], [1], [1], [], [2]]
