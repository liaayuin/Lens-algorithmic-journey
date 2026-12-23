class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        result = []
        for i in range(len(accounts)):
            temp = 0
            for j in range(len(accounts[i])):
                temp +=  accounts[i][j] 
            result.append(temp)
        return max(result)