# Reverse Integer (Math, Easy)
# https://firecode.io/problems/py/reverse-integer?ref=gh

class Solution:
    def reverse(self, input_int: int) -> int:
        reversed_out = 0
        n = input_int

        while n > 0:
            reversed_out = reversed_out * 10 + n % 10
            n = n // 10
        return reversed_out
