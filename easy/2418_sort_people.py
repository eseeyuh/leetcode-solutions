# LeetCode 2418. Sort the People

class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        people = sorted(zip(names, heights), key=lambda x: x[1], reverse=True)
        result = []

        for i in range(len(people)):
            result.append(people[i][0])

        return result
