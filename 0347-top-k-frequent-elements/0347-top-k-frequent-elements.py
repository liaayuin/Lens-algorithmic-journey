class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for i in nums:
            if i not in counts:
                counts[i] = 1
            else:
                counts[i] += 1
        sortedCount = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
        ans = []
        for i, j  in sortedCount.items():
            if k == 0:
                break
            ans.append(i)
            k -= 1
        return ans
        