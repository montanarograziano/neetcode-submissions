class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        n = len(hand)
        # 1, 2, 2, 3, 3, 4, 4, 5
        if n % groupSize:
            return False
        
        c = Counter(hand)
        for num in hand:
            if c[num]:
                for i in range(num, num + groupSize):
                    if not c[i]:
                        return False
                    
                    c[i] -= 1
        
        return True



        

