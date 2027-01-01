class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        counts = {}
        left = 0
        currentSum = 0
        maxSum = 0

        for right in range(len(nums)):
            num = nums[right]

            counts[num] = counts.get(num, 0) + 1
            currentSum += num

            if right - left + 1 > k:
                old = nums[left]
                currentSum -= old
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]

                left += 1
            if right - left + 1 == k and len(counts) == k:
                maxSum = max(maxSum, currentSum)

        return maxSum