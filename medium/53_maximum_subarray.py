"""

53. Maximum Subarray
Difficulty: Medium
Link: https://leetcode.com/problems/maximum-subarray/

PROBLEM:
Given an integer array nums, find the contiguous subarray with the
largest sum and return its sum.

Example 1:
Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
Explanation: The subarray [4, -1, 2, 1] has the largest sum.

Example 2:
Input: nums = [1]
Output: 1

Example 3:
Input: nums = [5, 4, -1, 7, 8]
Output: 23

APPROACH:
Use Kadane's algorithm.

Maintain two variables:
- current: maximum sum of a non-empty subarray ending at the current index.
- best: maximum subarray sum found so far.

Initialize both variables with nums[0] to handle arrays containing
only negative numbers.

For every subsequent element x, choose between:
1. Starting a new subarray at x.
2. Extending the previous subarray by adding x.

current = max(x, current + x)

Then update the overall maximum:
best = max(best, current)

Return best after scanning the entire array.

Time Complexity: O(n)
Space Complexity: O(1)

where n = len(nums).
The input array is not modified.

"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current = best = nums[0]

        for i in range(1, len(nums)):
            x = nums[i]
            current = max(x, current + x)
            best = max(best, current)

        return best


# --- Tests ---
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-8, -3, -6, -2, -5, -4], -2),
        ([-1], -1),
        ([0, 0, 0], 0),
        ([1, 2, 3], 6),
        ([-10, 5, 6], 11),
    ]

    for nums, expected in test_cases:
        actual = solution.maxSubArray(nums)
        assert actual == expected, f"Expected {expected}, got {actual}"
        print(f"Input: {nums} | Output: {actual}")

    print(f"All {len(test_cases)} tests passed.")
