class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        ans = 0
        i = 0
        while income >= 0 and i < len(brackets):
            if i == 0:
                temp = min(income, brackets[i][0])
            else:
                temp = min(income, brackets[i][0] - brackets[i-1][0])
            
            ans += temp * (brackets[i][1] / 100)
            income -= temp
            i += 1

        return ans
