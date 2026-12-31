"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 0:
            return True

        intervals.sort(key=lambda x: x.start)
        maxi = intervals[0].end

        for n in range(1, len(intervals)):
            i = intervals[n]
            if i.start < maxi:
                return False
            maxi = max(maxi, i.end)

        return True
