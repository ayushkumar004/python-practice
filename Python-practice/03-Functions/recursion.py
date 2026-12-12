"""recursion.py - Demonstrates basic-to-medium recursion: factorial, Fibonacci, power, and GCD."""

from functools import lru_cache


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fast_power(base: int, exp: int) -> int:
    """Compute base^exp in O(log exp) time using recursion."""
    if exp == 0:
        return 1
    half = fast_power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return base * half * half


def gcd(a: int, b: int) -> int:
    if b == 0:
        return a
    return gcd(b, a % b)


def main() -> None:
    print("Factorial(6)       :", factorial(6))
    print("Fibonacci(0..7)    :", [fibonacci(i) for i in range(8)])
    print("2^10 (fast_power)  :", fast_power(2, 10))
    print("GCD(48, 18)        :", gcd(48, 18))


if __name__ == "__main__":
    main()
