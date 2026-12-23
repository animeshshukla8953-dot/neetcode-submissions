class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""

        for i in s:
            if i.isalnum():
                word = word + i.lower()

        rev = word[::-1]

        if word == rev:
            return True
        else:
            return False