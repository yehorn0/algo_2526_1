import time
from functools import lru_cache


def fib_naive(n: int) -> int:
    if n <= 1:
        return n

    return fib_naive(n-1) + fib_naive(n-2)


@lru_cache(maxsize=None)
def fib_top_down(n: int) -> int:  # Time: O(n), Space: O(n)
    if n <= 1:
        return n

    return fib_top_down(n - 1) + fib_top_down(n - 2)


def fib_bottom_up(n: int) -> int:  # Time: O(n), Space: O(1)
    if n <= 1:
        return n

    zero, one = 0, 1
    for _ in range(2, n):
        # next = zero + one
        # zero = one
        # one = next
        zero, one = one, zero + one

    return one + zero


if __name__ == '__main__':
    n = 30
    start = time.perf_counter()
    print(fib_naive(n), time.perf_counter() - start)

    start = time.perf_counter()
    print(fib_top_down(n), time.perf_counter() - start)

    start = time.perf_counter()
    print(fib_bottom_up(n), time.perf_counter() - start)
