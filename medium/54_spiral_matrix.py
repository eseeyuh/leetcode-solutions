"""
54. Spiral Matrix
Difficulty: Medium
Link: https://leetcode.com/problems/spiral-matrix/

PROBLEM:
Given an m x n matrix, return all elements of the matrix in spiral order.

Example 1:
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]

Example 2:
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]

APPROACH:
Use four boundaries: top, bottom, left, and right.
Traverse the remaining matrix layer by layer in clockwise order:
1. Traverse the top row from left to right, then increment top.
2. Traverse the right column from top to bottom, then decrement right.
3. If a row remains, traverse the bottom row from right to left,
   then decrement bottom.
4. If a column remains, traverse the left column from bottom to top,
   then increment left.

The boundary checks prevent duplicate visits when only one row or
one column remains. Stop when the boundaries cross.

Time Complexity: O(m * n) - each element is visited exactly once.
Auxiliary Space Complexity: O(1) - excluding the output list.
Output Space Complexity: O(m * n).

The problem guarantees a non-empty matrix.
"""


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:

            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1

            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result


# --- Tests ---
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
         [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
        ([[1]], [1]),
        ([[1, 2, 3, 4]], [1, 2, 3, 4]),
        ([[1], [2], [3], [4]], [1, 2, 3, 4]),
        ([[1, 2], [3, 4]], [1, 2, 4, 3]),
        ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], [1, 2, 3, 4, 8, 7, 6, 5]),
    ]

    for matrix, expected in test_cases:
        actual = solution.spiralOrder(matrix)
        assert actual == expected, f"Expected {expected}, got {actual}"
        print(actual)

    print(f"All {len(test_cases)} tests passed.")
