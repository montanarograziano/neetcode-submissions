"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        res = 0
        starts = [(i.start, 1) for i in intervals]
        ends = [(i.end, -1) for i in intervals]
        cur = 0
        for _, count in sorted(starts + ends):
            cur += count
            res = max(res, cur)
        
        return res
