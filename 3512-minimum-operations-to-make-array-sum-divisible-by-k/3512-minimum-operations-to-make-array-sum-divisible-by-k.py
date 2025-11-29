class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        sums = 0
        for i in nums:
            sums += i
        return sums%k
        