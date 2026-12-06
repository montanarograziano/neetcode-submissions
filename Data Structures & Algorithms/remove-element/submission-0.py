class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        l = 0
        r = 0
        while r < len(nums):
            if nums[r] != val:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                k += 1
            r += 1
        
        return k
