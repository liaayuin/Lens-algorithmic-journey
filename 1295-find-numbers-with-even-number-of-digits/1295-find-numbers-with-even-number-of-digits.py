class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for i in nums:
            temp = len(str(abs(i)))
            if temp%2  == 0:
                count +=1
        return count


