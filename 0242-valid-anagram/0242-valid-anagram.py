class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = {}
        for i in s:
            if i not in counts.keys():
                counts[i] = 1
            else:
                counts[i] += 1
        for j in t:
            if j not in counts.keys():
                return False
            if counts[j] <= 0:
                return False
            else:
                counts[j] -= 1
        return True 



        