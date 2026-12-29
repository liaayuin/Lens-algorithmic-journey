class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        temp = sum(arr[0:k])
        count = 0

        if temp/k >= threshold:
            count += 1

        for i in range(k, len(arr)):
            temp -= arr[i - k]
            temp += arr[i]

            if temp/k >= threshold:
                count += 1
                
        return count

        