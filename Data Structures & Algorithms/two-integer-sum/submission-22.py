from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Using Dictionary
         diff_hash = {}
         for index, num in enumerate(nums):
            diff = target - num
            if diff in diff_hash:
                return [diff_hash[diff], index]
            diff_hash[num] = index