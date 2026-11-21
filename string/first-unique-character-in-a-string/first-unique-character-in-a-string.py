# First Unique Character in a String (String, Easy)
# https://firecode.io/problems/py/first-unique-character-in-a-string?ref=gh

from typing import Dict

class Solution:
    def first_unique_char(self, string: str) -> str:
        char_counts = {}
        for c in string:
            char_counts[c] = char_counts.get(c, 0) + 1
        for c in string:
            if char_counts[c] == 1:
                return c
        return ""
