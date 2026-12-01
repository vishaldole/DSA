class Solution:
    def largestOddNumber(self, num: str) -> str:
        i = len(num) - 1
        ans = ""
        flg = 0
        while i >= 0:
            if flg == 0 and int(num[i])% 2 == 0:
                i = i - 1
            else:
                flg = 1
                ans = num[i] + ans
                i = i - 1
        return ans


# with python function
class Solution:
    def largestOddNumber(self, num: str) -> str:
        i = len(num) - 1
        
        while i >= 0:
            if int(num[i])% 2 != 0:
                return num[:i+1]
            i = i - 1
        return ""
            