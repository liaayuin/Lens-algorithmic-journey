class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ans = []
        index = 0
        length = len(intervals)
        start, end = newInterval[0], newInterval[1]
        while index < length and start > intervals[index][1]:
            ans.append(intervals[index])
            index += 1
        while index < length and end >= intervals[index][0]:
            start = min(intervals[index][0], start)
            end = max(intervals[index][1], end)
            index += 1
        ans.append([start, end])
        while index < length:
            ans.append(intervals[index])
            index += 1
        return ans

        
    
    