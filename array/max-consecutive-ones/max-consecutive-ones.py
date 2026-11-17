# Max Consecutive Ones (Array, Easy)
# https://firecode.io/problems/py/max-consecutive-ones?ref=gh

from typing import List

class Solution:
    def find_max_consecutive_ones(self, nums: List[int]) -> int:
        best = 0
        current = 0
        for num in nums:
            if num == 1:
                current += 1
                best = max(best, current)
            else:
                current = 0
        return best
