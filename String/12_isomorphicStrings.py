class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapStoT = {}
        mapTtoS = {}

        for i in range(len(s)):
            if s[i] not in mapStoT and t[i] not in mapTtoS:
                mapStoT[s[i]] = t[i]
                mapTtoS[t[i]] = s[i]
            
            elif mapTtoS.get(t[i]) != s[i]:
                return False
            
            elif mapStoT.get(s[i]) != t[i]:
                return False

        return True
