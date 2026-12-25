class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        counts = {}
        pairs = 0
        for i in nums:
            if i not in counts:
                counts[i] = 1
            else:
                pairs += counts[i]
                counts[i] += 1
                
        return pairs
