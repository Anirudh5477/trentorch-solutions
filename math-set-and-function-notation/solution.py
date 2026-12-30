def is_subset(a: set, b: set) -> bool:
    """
    a, b: Python sets

    Returns:
        True if every element of a is also in b (a is a subset of b,
        written a subseteq b), False otherwise.
    """
    return a<=b


def argmax(values: list[int]) -> int:
    """
    values: a non-empty list or tuple of numbers

    Returns:
        The INDEX of the largest value in values. If multiple values are
        tied for the maximum, return the first such index.
    """
    idx = 0
    max_val = values[0]
    for i,num in enumerate(values):
        if num > max_val:
            max_val = num
            idx = i
    return idx
