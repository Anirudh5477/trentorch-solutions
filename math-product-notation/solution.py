from collections.abc import Callable
from typing import Any


def product(f: Callable[..., Any], lo: int, hi: int) -> int:
    """
    f:  a function taking a single integer and returning a number
    lo: the starting index (inclusive)
    hi: the ending index (inclusive)

    Returns:
        Prod_{i=lo}^{hi} f(i), the product of f(i) for every integer i
        from lo to hi, both ends included. If hi < lo, the product is
        empty (1).
    """
    prod = 1
    for i in range(lo, hi+1):
        prod *= f(i)
    return prod
