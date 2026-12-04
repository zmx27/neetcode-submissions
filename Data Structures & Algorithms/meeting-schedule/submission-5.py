"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_intervals = intervals.sort(key=lambda i: i.start)
        for i in range(1, len(intervals)):
            first = intervals[i-1]
            second = intervals[i]
            if second.start < first.end:
                return False

        return True

