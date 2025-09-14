class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        sum_of_digit = 0
        product_of_digit = 1
        for i in str(n):
           product_of_digit *= int(i) 
           sum_of_digit += int(i)
        return product_of_digit - sum_of_digit


        