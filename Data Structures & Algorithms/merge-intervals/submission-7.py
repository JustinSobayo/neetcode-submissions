class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        for this question, we are given an array of intervals 
        we want to merge all overlappiong intervals
        return array of non overlapping intervals
        example
        Input: intervals = [[1,3],[1,5],[6,7]]

        Output: [[1,5],[6,7]]
        1.3
        1....5
        ......67
        this is a visual rep of the problem
        the first two are overlapping
        because the first interval's end time is greater than the second interval's start time
        right now they are sorted by start time and end time
        we want to sort by end time so that we can combine adjacent intervals that meet this condition
        left_end>right_start-> merge
        so first thing i would want to do is sort by end time then after sorting by end time, merge left and right using that condition
        """
        #sort by end time
        intervals.sort(key=lambda x : x[0])
        print(intervals)
        #now we can iterate over intervals and find overlapping intervals
        if len(intervals) == 1:
            return intervals
        i = 1
        end = len(intervals)
        while i < end:
            #for every interval i compare it with the previous
            left_interval = intervals[i-1]
            right_interval = intervals[i]
            #now i want to compare the left end vs right start
            left_end = left_interval[1]
            right_start = right_interval[0]
            if left_end>=right_start:
                #adjust the boundaries since we are about to merge two intervals, one is lost
                end -= 1
                #now we merge
                intervals[i-1].pop()
                intervals[i-1].append(max(right_interval[1], left_end))
                intervals.pop(i)
            else:
                i += 1
        return intervals
        