import numpy as np
from numpy.typing import ArrayLike


def solve(a: ArrayLike, b: ArrayLike) -> float:
    """
    Compute the cosine of the angle between two equal-length vectors.

    Returns:
        A float in [-1, 1]. If either vector is all zeros the angle is undefined and the
        function returns `0.0`.
    """
    
    a = np.asarray(a)
    b = np.asarray(b)
    dot = a*b
    max_a = np.max(np.abs(a))
    if max_a == 0:
        return 0
    max_b = np.max(np.abs(b))
    if max_b == 0:
        raise ValueError

    return np.sum(dot) / ((max_a * (np.sqrt(np.sum(np.square(a/max_a))))) * (max_b * (np.sqrt(np.sum(np.square(b/max_b))))) )
