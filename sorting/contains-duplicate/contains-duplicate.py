# Contains Duplicate (Sorting, Easy)
# https://firecode.io/problems/py/contains-duplicate?ref=gh

from typing import List

class Solution:
    def contains_duplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
