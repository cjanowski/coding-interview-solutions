# Decimal to Binary (Recursion, Easy)
# https://firecode.io/problems/py/decimal-to-binary?ref=gh

class Solution:
    def to_binary(self, decimal: int) -> str:
        if decimal <= 1:
            return str(decimal)
        return self.to_binary(decimal // 2) + str(decimal % 2)
