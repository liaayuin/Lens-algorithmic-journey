class Solution:
    def averageValue(self, nums: List[int]) -> int:
        arr = []
        avg = 0
        for i in nums:
            if i%3 == 0 and i%2 == 0:
                arr.append(i)
        if len(arr) != 0:
            avg = sum(arr)//len(arr)
        return avg
        