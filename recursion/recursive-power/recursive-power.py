# Recursive Power (Recursion, Easy)
# https://firecode.io/problems/py/recursive-power?ref=gh

class Solution:
    def simple_pow(self, base: int, exponent: int) -> int:
        if exponent == 0:
            return 1
        return base * self.simple_pow(base, exponent - 1)
