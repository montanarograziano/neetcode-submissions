class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = []
        pairs = sorted(zip(position, speed), key= lambda x: -x[0])
        for p, s in pairs:
            t = (target - p) / s
            if not fleets or t > fleets[-1]:
                fleets.append(t)
        
        return len(fleets)