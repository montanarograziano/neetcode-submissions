class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l, r = 0, mountainArr.length() - 1

        while l < r:
            m = (l + r) // 2
            if mountainArr.get(m) < mountainArr.get(m + 1):
                l = m + 1
            else:
                r = m
        
        peak = l
        peak_num = mountainArr.get(peak)
        if peak_num == target:
            return peak
        if target > peak_num:
            return -1
        
        l, r = 0, peak - 1
        while l <= r:
            m = (l + r) // 2
            num = mountainArr.get(m)
            if num == target:
                return m
            elif num < target:
                l = m + 1
            else:
                r = m - 1

        l, r = peak + 1, mountainArr.length() - 1
        while l <= r:
            m = (l + r) // 2
            num = mountainArr.get(m)
            if num == target:
                return m
            elif num < target:
                r = m - 1
            else:
                l = m + 1
        

        return -1
        

