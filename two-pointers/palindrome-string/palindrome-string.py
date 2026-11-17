# Palindrome String (Two pointers, Easy)
# https://firecode.io/problems/py/palindrome-string?ref=gh

class Solution:
    def is_palindrome(self, string):
        left = 0
        right = len(string) - 1
        while left < right:
            if string[left].upper() != string[right].upper():
                return False
            left += 1
            right -= 1
        return True
