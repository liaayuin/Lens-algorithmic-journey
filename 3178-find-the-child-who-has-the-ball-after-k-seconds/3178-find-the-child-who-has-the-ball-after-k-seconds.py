class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        turns = 2 * (n - 1)
        position = k % turns
        if position <= n - 1:
            return position
        else:
            return turns - position
        