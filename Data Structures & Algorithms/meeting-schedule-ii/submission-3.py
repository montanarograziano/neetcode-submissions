"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = [x.start for x in intervals]
        end = [x.end for x in intervals]
        res = 0
        events = sorted([(ts, 1) for ts in start] + [(ts, -1) for ts in end], key= lambda x: (x[0], x[1]))
        tot = 0
        for _, count in events:
            tot += count
            res = max(res, tot)
        
        return res
