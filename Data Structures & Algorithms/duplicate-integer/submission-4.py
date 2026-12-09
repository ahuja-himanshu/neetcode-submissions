from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_duplicate = {}
        for num in nums:
            if num not in hash_duplicate:
                hash_duplicate[num] = 1
            else:
                return True 
        return False