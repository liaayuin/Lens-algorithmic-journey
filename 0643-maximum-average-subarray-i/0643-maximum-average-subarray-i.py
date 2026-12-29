class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        temp = sum(nums[0:k])
        answer = temp

        for i in range(k, len(nums)):
            temp += nums[i]
            temp -= nums[i-k]

            answer = max(answer, temp)
            
        return answer/k
        