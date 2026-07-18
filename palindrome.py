class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        number = x
        remaining = 0

        while number > 0:
            last_number = number % 10
            remaining = remaining * 10 + last_number
            number = number // 10

        return remaining == x