class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = {}
        for i in s:
            if i not in counts:
                counts[i] = 1
            else:
                counts[i] += 1
        temp = 0
        for i in range(len(s)):
            if counts[s[i]] == 1:
                return i
                break
        return -1