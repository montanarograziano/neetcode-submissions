from typing import List


class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        changes = [0] * 1001

        for passengers, start, end in trips:
            changes[start] += passengers   # pick up
            changes[end] -= passengers     # drop off

        curr_passengers = 0
        for delta in changes:
            curr_passengers += delta
            if curr_passengers > capacity:
                return False

        return True