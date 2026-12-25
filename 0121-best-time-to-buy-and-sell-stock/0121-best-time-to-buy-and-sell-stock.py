class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = prices[0]
        profit = 0
        for i in prices:
            if i < buy:
                buy = i
                today = i - buy
                profit = max(profit, today)
            else:
                today = i - buy
                profit = max(profit, today)
        return profit


        