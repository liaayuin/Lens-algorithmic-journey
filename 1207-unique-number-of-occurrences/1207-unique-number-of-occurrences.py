class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = {}
        result = set()
        for i in arr:
            if i not in counts:
                counts[i] = 1
            else:
                counts[i] += 1
        for j in counts.values():
            if j not in result:
                result.add(j)
            else:
                return False
        return True