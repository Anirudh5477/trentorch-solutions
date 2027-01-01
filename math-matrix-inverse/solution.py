import numpy as np


def determinant(a: np.ndarray) -> float:
    """
    Mirrors np.linalg.det(a) / torch.linalg.det(a): a single scalar
    that is zero exactly when a is singular (not invertible).
    """
    if a.shape[0] != a.shape[1]:
        raise np.linalg.LinAlgError("Matrix must be square.")
    n = a.shape[0]
    if n == 0:
        return 1.0
    if n == 1:
        return float(a[0, 0])
    if n == 2:
        return float(a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0])
    return np.sum(   [ (-1)**i *a[0,i] * determinant(np.hstack((a[1: , :i], a[1: , i+1:]))) for i in range(a.shape[0])   ]   )
        


def is_invertible(a: np.ndarray) -> bool:
    """
    A square matrix is invertible iff its determinant is nonzero.
    Compare against 0 with a tolerance (np.isclose), not exact equality:
    floating-point determinant computations essentially never land on
    a bit-exact 0.0 even for a truly singular matrix.
    """
    try:
        det = determinant(a)
        return not np.isclose(det, 0.0)
    except np.linalg.LinAlgError:
        return False


def matrix_inverse(a: np.ndarray) -> np.ndarray:
    """
    Mirrors np.linalg.inv(a): the matrix A^-1 such that A @ A^-1 == I.

    Raise np.linalg.LinAlgError if `a` is not invertible (check with
    is_invertible first), rather than letting a near-singular matrix
    silently produce huge, meaningless numbers.
    """
    if not is_invertible(a):
        raise np.linalg.LinAlgError("Singular matrix cannot be inverted.")
        
    return np.linalg.inv(a)
