class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        
        sorted_intervals = sorted(intervals, key=lambda x:x[0])
        new_intervals = [sorted_intervals[0]]
        for i in range(len(sorted_intervals)):
            if sorted_intervals[i][0]<=new_intervals[-1][1]:
                new_intervals[-1][1] = max(new_intervals[-1][1], sorted_intervals[i][1])
            else:
                new_intervals.append(sorted_intervals[i])

        return new_intervals





        