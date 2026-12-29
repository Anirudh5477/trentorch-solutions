import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    """
    Return the unit vector that points in the same direction as a non-zero vector.

    Returns:
        A NumPy array of the same shape with length 1. A zero vector has no direction, so it
        raises `ValueError`.
    """
    x = np.asarray(x)
    max = np.max(np.abs(x))
    if max == 0:
        raise ValueError
    return x / (max * np.sqrt(np.sum(np.square(x/max))))
