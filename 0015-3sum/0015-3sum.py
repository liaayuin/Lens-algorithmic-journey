class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        sort = sorted(nums)
        result = []

        for i in range(len(sort) - 2):
            if i > 0 and sort[i] == sort[i - 1]:
                continue
            fixedNum = sort[i]
            left = i + 1
            right = len(sort) -1
            while left < right:
                if fixedNum + sort[left] + sort[right] == 0:
                    temp = []
                    temp.append(fixedNum) 
                    temp.append(sort[left])
                    temp.append(sort[right])
                    left += 1
                    right -= 1
                    while left < right and sort[left] == sort[left - 1]:
                        left += 1
                    while left < right and sort[right] == sort[right + 1]:
                        right -= 1 

                    result.append(temp)

                elif fixedNum + sort[left] + sort[right] < 0:
                    left += 1
                else:
                    right -= 1
        return result
        