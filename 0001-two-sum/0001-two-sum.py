import utils.transport
import utils.session
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count = {}
        for i in range(len(nums)):
            temp = target - nums[i]
            if temp in count.keys():
                return [count[temp], i]
            else:
                count[nums[i]] = i
        