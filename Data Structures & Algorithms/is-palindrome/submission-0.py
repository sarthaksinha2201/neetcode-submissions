class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = []
        for char in s:
            if char.isalnum():
                string.append(char.lower())
             
        s = "".join(string)
        if s == s[::-1]:
            return True
        return False
        