class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) -1
        result = []
        while left < right:
            temp = numbers[left] + numbers[right]
            if temp == target:
                result.append(left + 1)
                result.append(right + 1)
            if temp < target:
                left += 1
            else:
                right -= 1
        return result
        