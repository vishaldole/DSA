class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}
        ans = []
        for s in strs:
            #create a key
            freq = [0] * 26
            for ch in s:
                freq[ord(ch) - ord('a')]+=1
            
            key = ""
            for i in range(26):
                key += "#" + str(freq[i])
            
            if key not in map:
                map[key] = []
            map[key].append(s)
        
        for val in map.values():
            ans.append(val)
        
        return ans