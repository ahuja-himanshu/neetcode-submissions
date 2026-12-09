from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_duplicate = set()
        for num in nums:
            if num in hash_duplicate:
                return True
            else:
                hash_duplicate.add(num)
            
        return False