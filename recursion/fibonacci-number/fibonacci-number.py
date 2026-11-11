# Fibonacci Number (Recursion, Easy)
# https://firecode.io/problems/py/fibonacci-number?ref=gh

class Solution:
    def fibonacci(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fibonacci(n - 1) + self.fibonacci(n - 2)
