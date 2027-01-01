import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """
    a, b: 1-D vectors of equal length.

    Returns:
        the cosine of the angle between a and b, or 0.0 if either has
        zero length.
    """
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if not (norm_a and norm_b):
        return 0
    return (a.T @ b)/(np.linalg.norm(a) * np.linalg.norm(b))
