class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}
        ans = []
        for s in strs:
            key = ''.join(sorted(s))
            if key not in map:
                map[key] = []    
            map[key].append(s)

        for val in map.values():
            ans.append(val)

        return ans