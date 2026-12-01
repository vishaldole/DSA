def isPalindrome(self, s: str) -> bool:
        filtered =""
        rev = ""

        for c in s:
            if c.isalnum():
                c = c.lower()
                filtered += c
                rev = c + rev
        
        return filtered == rev


## without isalnum()

class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered =""
        rev = ""
        s = s.lower()
        for c in s:
            if 'a' <= c <= 'z' or '0' <= c <= '9':
                filtered += c
                rev = c + rev
        
        return filtered == rev
