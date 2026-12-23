class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        results = []
        for i in range(len(nums)):
            if i == 0:
                results.append(nums[i])
            else:
                c= nums[i] + results[len(results)-1]
                results.append(c)
        return results