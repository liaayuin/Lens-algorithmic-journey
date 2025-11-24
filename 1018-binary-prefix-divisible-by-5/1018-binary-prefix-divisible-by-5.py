class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        ans = []
        for i in range(len(nums)):
            ans.append(nums[0:i+1])
        arr = ["".join(map(str, sublist)) for sublist in ans]
        final = []
        for i in arr:
            temp = int(i, 2)
            final.append(temp % 5 == 0)
        return final
        
        