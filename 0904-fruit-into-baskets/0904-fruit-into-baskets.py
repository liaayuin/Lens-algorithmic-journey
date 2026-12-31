class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        counts = {}
        left = 0
        maxLength = 0
 
        for right in range(len(fruits)):
            fruit = fruits[right]
 
            counts[fruit] = counts.get(fruit, 0) + 1
 
            while len(counts) > 2:
                leftFruit = fruits[left]
                counts[leftFruit] -= 1
 
                if counts[leftFruit] == 0:
                    del counts[leftFruit]
 
                left += 1
 
            maxLength = max(maxLength, right - left + 1)
 
        return maxLength

        