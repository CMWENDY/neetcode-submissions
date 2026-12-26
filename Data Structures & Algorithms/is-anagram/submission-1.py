class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map_1 = {}
        map_2 = {}

        if len(s) != len(t): return False

        for char in s:
            if char in map_1:
                map_1[char] += 1
            else: map_1[char] = 1
        
        for char in t:
            if char in map_2:
                map_2[char] += 1
            else: map_2[char] = 1
        
        if set(map_1.keys()) != set(map_2.keys()): return False

        for char in map_1:
            if map_1[char] != map_2[char]: return False
        
        return True
        

        
        