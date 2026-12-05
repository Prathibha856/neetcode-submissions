
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        num_set = set(nums)
        longest = 0

        for num in num_set:

            # Check whether num is the start
            if num - 1 not in num_set:

                count = 1
                current = num

                # Count consecutive numbers
                while current + 1 in num_set:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest
