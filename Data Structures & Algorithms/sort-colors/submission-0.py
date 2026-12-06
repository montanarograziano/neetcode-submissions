class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        self._quicksort(nums, 0, len(nums) - 1)
        
    

    def _quicksort(self, nums, low, high):
        if low >= high:
            return
        
        pivot_idx = self._partition(nums, low, high)
        self._quicksort(nums, low, pivot_idx - 1)
        self._quicksort(nums, pivot_idx + 1, high)
    

    def _partition(self, nums, low, high):
        mid = (low + high) // 2
        nums[mid], nums[high] = nums[high], nums[mid]
        pivot = nums[high]
        i = low
        for j in range(low, high):
            if nums[j] <= pivot:
                nums[j], nums[i] = nums[i], nums[j]
                i += 1
        
        nums[high], nums[i] = nums[i], nums[high]
        return i
