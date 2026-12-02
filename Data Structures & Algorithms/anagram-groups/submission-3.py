from collections import Counter, defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)
        for string in strs:
            hash_map[str(sorted(string))].append(string)
        
        return list(hash_map.values())
