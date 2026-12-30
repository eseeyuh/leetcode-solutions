# LeetCode 1365. How Many Numbers Are Smaller Than the Current Number

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        result = []
        for i in range(len(nums)):
            counter = 0
            for j in range(len(nums)):
                if i != j and nums[i] > nums[j]:
                    counter += 1

            result.append(counter)

        return result
