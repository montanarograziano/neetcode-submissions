class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self._quicksort(nums, 0, len(nums) - 1)
        return nums

    def _quicksort(self, nums: List[int], low: int, high: int) -> None:
        if low >= high:
            return

        pivot_idx = self._partition(nums, low, high)
        self._quicksort(nums, low, pivot_idx - 1)
        self._quicksort(nums, pivot_idx + 1, high)

    def _partition(self, nums: List[int], low: int, high: int) -> int:
            mid = low + (high - low) // 2
            nums[mid], nums[high] = nums[high], nums[mid]

            pivot = nums[high]
            i = low

            for j in range(low, high):
                if nums[j] <= pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1

            nums[i], nums[high] = nums[high], nums[i]
            return i