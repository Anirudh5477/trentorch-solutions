def count_comparisons_linear_search(arr: list[int], target: int) -> tuple[bool, int]:
    """
    arr:    a list of numbers
    target: the value being searched for

    Returns:
        (found, comparisons): found is True if target is in arr, False
        otherwise. comparisons is the number of element-to-target
        comparisons actually performed (stop as soon as a match is
        found -- don't keep scanning).
    """
    com = 0
    for i in arr:
        com += 1
        if i == target:
            return (True, com)
    return (False, com)


def count_comparisons_binary_search(sorted_arr: list[int], target: int) -> tuple[bool, int]:
    """
    sorted_arr: a list of numbers, already sorted ascending
    target:     the value being searched for

    Returns:
        (found, comparisons): same shape as count_comparisons_linear_search,
        but using binary search -- each comparison must actually halve
        the remaining search space.
    """
    com = 0
    left = 0
    right = len(sorted_arr) - 1
    while ( left <= right ):
        mid = left + (right-left)//2
        com += 1
        if sorted_arr[mid] == target : 
            return (True, com)
        elif sorted_arr[mid] < target:
            left = mid+1
        else:
            right = mid - 1
    return (False, com)
