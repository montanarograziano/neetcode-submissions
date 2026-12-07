class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()
        cache = {}

        def get(i: int) -> int:
            if i not in cache:
                cache[i] = mountainArr.get(i)
            return cache[i]

        def binary_search(l: int, r: int, ascending: bool) -> int:
            while l <= r:
                m = (l + r) // 2
                num = get(m)
                if num == target:
                    return m
                if (num < target) == ascending:
                    l = m + 1
                else:
                    r = m - 1
            return -1

        # 1. Find the peak index
        l, r = 0, n - 1
        while l < r:
            m = (l + r) // 2
            if get(m) < get(m + 1):
                l = m + 1
            else:
                r = m

        peak = l
        peak_num = get(peak)
        if peak_num == target:
            return peak
        if target > peak_num:
            return -1

        # 2. Search the ascending left half first for the minimum index
        left_res = binary_search(0, peak - 1, True)
        if left_res != -1:
            return left_res

        # 3. Fallback to the descending right half
        return binary_search(peak + 1, n - 1, False)