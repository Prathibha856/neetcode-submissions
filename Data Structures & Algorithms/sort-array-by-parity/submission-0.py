class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        i, j = 0, len(nums) - 1
        while i < j:
            if nums[i] % 2 == 1:          # odd at the left → needs to move right
                if nums[j] % 2 == 0:      # even at the right → swap
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                    j -= 1
                else:
                    j -= 1                # right is also odd, skip it
            else:
                i += 1                    # left is already even, advance
        return nums