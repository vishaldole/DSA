# using sorted built-in function
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
         return ''.join(sorted(s)) == ''.join(sorted(t))


# without sorted built-in function
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        map = {}

        for ch in s:
            map[ch] = map.get(ch, 0) + 1

        for i in t:
            if i not in map or map[i] == 0:
                return False
            map[i] -= 1
        
        return True