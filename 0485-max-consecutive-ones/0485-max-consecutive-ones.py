class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        result = []
        count = 0
        for i in range(len(nums)):
            if i == 0 and nums[i] == 1 :
                count += 1
            elif nums[i] == 1 and nums[i-1] == 1:
                count += 1
            elif nums[i] == 1 and nums[i-1] != 1:
                count = 0
                count += 1
            else:
                count = 0
            result.append(count)
        return max(result)



        