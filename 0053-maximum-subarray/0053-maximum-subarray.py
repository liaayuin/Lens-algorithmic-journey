class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        thisSum = nums[0]
        maxSum = nums[0]
        for i in range(1, len(nums)):
            if thisSum + nums[i] < nums[i]:
                thisSum = nums[i]
                maxSum = max(thisSum, maxSum)
            else:
                thisSum += nums[i]
                maxSum = max(thisSum, maxSum)
        return maxSum


            

        