import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist


def assign(left: np.ndarray, right: np.ndarray, gate: float) -> list:
    if not len(left) or not len(right):
        return []
    distances = cdist(left, right)
    cost = np.where(distances <= gate, distances, (min(distances.shape) + 1) * (gate + 1))
    rows, cols = linear_sum_assignment(cost)
    return [(i, j) for i, j in zip(rows, cols) if distances[i, j] <= gate]
