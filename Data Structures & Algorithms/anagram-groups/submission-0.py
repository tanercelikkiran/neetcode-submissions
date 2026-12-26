from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        key = [0] * 26

        for s in strs:
            for c in s:
                key[ord(c) - ord('a')] += 1
            if tuple(key) not in d.keys():
                d[tuple(key)] = [s]
            else:
                d[tuple(key)].append(s)
            key = [0] * 26

        return list(d.values())
            