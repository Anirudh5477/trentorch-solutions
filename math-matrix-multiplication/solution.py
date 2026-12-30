import numpy as np


def matmul_from_scratch(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    a is (m, k), b is (k, n): the inner dimensions must match. Returns
    an (m, n) result where entry (i, j) is the dot product of a's row i
    and b's column j:

        result[i, j] = sum_p(a[i, p] * b[p, j])

    Implement this with explicit loops over i and j (using the
    provided dot-product-style reduction for the inner sum is fine, a
    literal triple-nested loop is not required) rather than np.matmul
    or the @ operator: the point of this question is seeing the
    row-dot-column mechanism directly, once, before relying on a
    library to do it for the rest of the curriculum.
    """
    if not (np.shape(a)[-1] == np.shape(b)[0]):
        raise ValueError
    c = np.zeros((np.shape(a)[0], np.shape(b)[-1]), dtype=np.result_type(a, b))

    for i in range(len(a)):
        for j in range(len(b[0])):
            total = 0
            for k in range(len(a[0])):
                total += a[i][k]*b[k][j]
            c[i][j] = total
    return c
