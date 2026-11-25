"""
50. Pow(x, n)
Difficulty: Medium
Link: https://leetcode.com/problems/powx-n/

PROBLEM:
Implement pow(x, n), which calculates x raised to the integer power n.

Example 1:
Input: x = 2.00000, n = 10
Output: 1024.00000

Example 2:
Input: x = 2.10000, n = 3
Output: 9.26100

Example 3:
Input: x = 2.00000, n = -2
Output: 0.25000

APPROACH:
Combine binary exponentiation with a logarithmic calculation near |x| = 1.

1. When 0.5 <= abs(x) <= 1.5, calculate the magnitude using
   exp(n * log1p(abs(x) - 1)). The log1p function is designed to
   calculate log(1 + t) accurately when t is close to zero.
   This helps reduce accumulated rounding errors for large exponents
   and bases close to 1. The interval is a chosen numerical threshold,
   not a requirement of binary exponentiation.
   Restore the negative sign when x is negative and n is odd.

2. For other bases, use binary exponentiation. For negative exponents,
   replace x with 1 / x and n with -n.

3. If n is odd, multiply the result by the current base.
   Square the base and divide n by 2 using integer division.
   Repeat until n becomes zero.

Time Complexity: O(log |n|) for binary exponentiation (O(1) for n = 0).
The logarithmic branch uses a constant number of floating-point operations.
Auxiliary Space Complexity: O(1).
"""

import math


class Solution:
    def myPow(self, x: float, n: int) -> float:
        magnitude = abs(x)

        if 0.5 <= magnitude <= 1.5:
            result = math.exp(n * math.log1p(magnitude - 1))
            return -result if x < 0 and n % 2 else result

        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0
        while n > 0:
            if n % 2:
                result *= x
            x *= x
            n //= 2

        return result


# --- Tests ---
if __name__ == "__main__":
    solution = Solution()

    tests = [
        (2.0, 10, 1024.0),
        (2.1, 3, 9.261),
        (2.0, -2, 0.25),
        (-2.0, 3, -8.0),
        (-1.1, -3, 1 / (-1.1 ** 3)),
        (-0.9999999968539456, -1669585506, 191.06370),
        (0.0, 5, 0.0),
        (3.0, 0, 1.0),
    ]

    for x, n, expected in tests:
        actual = solution.myPow(x, n)
        assert math.isclose(actual, expected, rel_tol=1e-7, abs_tol=1e-8)
        print(f"myPow({x}, {n}) = {actual:.5f}")
