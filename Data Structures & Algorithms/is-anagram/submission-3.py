from typing import List

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hash_s = {}
        # hash_t = {}

        # if len(s) != len(t):
        #     return False

        # for char in range(len(s)):
        #     hash_s[s[char]] = 1 + hash_s.get(s[char], 0)
        #     hash_t[t[char]] = 1 + hash_t.get(t[char], 0)
        
        # return (hash_s == hash_t)
        return sorted(s) == sorted(t)