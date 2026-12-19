"""Sum of divisors for up to 128 integers below 2^62.

Small factors are stripped by trial division; what remains is split with
a deterministic Miller-Rabin test plus Pollard's rho, then the divisor
sum is built from the prime factorisation.
"""

import glob
import os
import sys
from functools import lru_cache
from math import gcd

SMALL_PRIMES = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
    67, 71, 73, 79, 83, 89, 97,
]
# Deterministic Miller-Rabin bases for n < 3.3e24, covering our range.
BASES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


@lru_cache(maxsize=None)
def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    seed = 88172645463325252 % n
    while True:
        seed = (seed * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        c = seed % (n - 1) + 1
        x = seed % n
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def factor_into(n, counts):
    if n == 1:
        return
    if is_prime(n):
        counts[n] = counts.get(n, 0) + 1
        return
    d = pollard(n)
    factor_into(d, counts)
    factor_into(n // d, counts)


def divisor_sum(x):
    counts = {}
    rest = x
    for p in SMALL_PRIMES:
        if p * p > rest:
            break
        while rest % p == 0:
            counts[p] = counts.get(p, 0) + 1
            rest //= p
    if rest > 1:
        factor_into(rest, counts)
    total = 1
    for p, e in counts.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    values = nums[1:1 + nums[0]]
    return "\n".join(str(divisor_sum(v)) for v in values) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, "rb") as handle:
                result = solve(handle.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open(os.path.join("/output", name), "w") as handle:
                handle.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
