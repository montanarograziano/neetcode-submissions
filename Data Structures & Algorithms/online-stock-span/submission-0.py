class StockSpanner:

    def __init__(self):
        self.p = []
        
    # 100, 80, 60, 70, 60, 75, 85
    def next(self, price: int) -> int:
        res = 0
        self.p.append(price)
        for i in range(len(self.p) - 1, -1, -1):
            if self.p[i] <= price:
                res += 1
            else:
                break
        
        return res
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)