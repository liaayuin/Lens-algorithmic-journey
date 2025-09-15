class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        words = list(map(str.strip, text.split()))
        count = len(words)
        for i in range(len(words)):
            isIt = False
            for j in words[i]:
                if j in brokenLetters:
                    isIt = True
            if isIt == True:
                count -= 1
        return count
