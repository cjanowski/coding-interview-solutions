# Unique Number (Array, Easy)
# https://firecode.io/problems/py/unique-number?ref=gh

from typing import List

class Solution:
    def unique_number(self, arr: List[int]) -> int:
        counts = {}
        for num in arr:
            counts[num] = counts.get(num, 0) + 1
        for num in arr:
            if counts[num] == 1:
                return num
        return -1
