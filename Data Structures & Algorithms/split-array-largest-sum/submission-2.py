class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def subarrays(candidate: int) -> int:
            cur_sum = 0
            subarrays = 1
            for num in nums:
                if cur_sum + num <= candidate:
                    cur_sum += num
                else:
                    cur_sum = num
                    subarrays += 1
            return subarrays
        
        l, r = max(nums), sum(nums)
        res = r

        while l <= r:
            m = (l + r) // 2
            print(m, subarrays(m))
            if subarrays(m) <= k:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1
        
        return res

        
