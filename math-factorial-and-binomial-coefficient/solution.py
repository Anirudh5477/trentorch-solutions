def factorial(n: int) -> int:
    """
    n: a non-negative integer

    Returns:
        n! = n * (n-1) * ... * 1, the product of every integer from 1 to
        n. factorial(0) is 1 (the empty-product convention).
    """
    if n==0:
        return 1
    return n*factorial(n-1)


def n_choose_k(n: int, k: int) -> int:
    """
    n, k: non-negative integers, 0 <= k <= n

    Returns:
        C(n, k) = n! / (k! * (n - k)!), the number of size-k subsets of
        an n-element set, as an integer.
    """
    ans = 1
    for i in range(n,n-k,-1):
        ans*=i
    for i in range(1,k+1):
        ans //= i
    return ans
