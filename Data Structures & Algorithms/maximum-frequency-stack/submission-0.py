class FreqStack:

    def __init__(self):
        self.cur_max = 0
        self.counter = defaultdict(int)
        self.freq_map = defaultdict(list)
        

    def push(self, val: int) -> None:
        self.counter[val] += 1
        f = self.counter[val]
        self.freq_map[f].append(val)
        self.cur_max = max(self.cur_max, f)
        

    def pop(self) -> int:
        val = self.freq_map[self.cur_max].pop()
        self.counter[val] -= 1
        if not self.freq_map[self.cur_max]:
            self.cur_max -= 1
        return val
        
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()