class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        temp = str(num)
        count = 0
        
        for i in range(len(temp) - k + 1):
            window = temp[i:i + k]
            windowNum = int(window)
            if windowNum != 0 and num % windowNum == 0:

                count += 1

        return count

        