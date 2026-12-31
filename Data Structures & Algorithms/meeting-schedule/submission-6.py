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
        mini = intervals[0].start
        maxi = intervals[0].end

        for n in range(1, len(intervals)):
            i = intervals[n]
            if (i.start < maxi and i.start >= mini) or (i.end <= maxi and i.end > mini) or (i.start == mini and i.end == maxi):
                return False
            mini = min(mini, i.start)
            maxi = max(maxi, i.end)

        return True
