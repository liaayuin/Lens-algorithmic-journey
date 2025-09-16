class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        ans = []
        leftSum = 0
        rightSum = 0
        for i in range(len(nums)):
            if i == 0:
                leftSum = 0
                rightSum = sum(nums[i+1:])
            elif i == (len(nums)-1):
                rightSum = 0
                leftSum = sum(nums[:i])
            else:
                leftSum = sum(nums[:i])
                rightSum = sum(nums[i+1:])
            ans.append(abs(leftSum - rightSum))
        return ans
        

            

        