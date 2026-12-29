import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> float:
    """
    Compute the Euclidean (L2) norm of a non-empty real vector. Entries may be extremely
    large or extremely small, so the computation must not overflow or underflow.

    Returns:
        The norm as a Python float. The all-zero vector has norm `0.0`.
    """
    max = np.max(np.abs(x))
    if max == 0:
        return 0
    x = x/max
    sum = 0.00
    for i in x:
        sum += np.square(i)
    return max * np.sqrt(sum)
