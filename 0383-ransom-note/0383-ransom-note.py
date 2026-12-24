class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
        counts = {}
        for i in magazine:
            if i not in counts:
                counts[i] = 1
            else:
                counts[i] += 1
        for i in ransomNote:
            if i not in counts:
                return False
            if counts[i] == 0:
                return False
            else:
                counts[i] -= 1
        return True        