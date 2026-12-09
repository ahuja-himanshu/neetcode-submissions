from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Bruteforce
        for index_1 in range(len(nums)):
            for index_2 in range(index_1 + 1, len(nums)):
                if nums[index_1] + nums[index_2] == target:
                    return [index_1, index_2]
        
        # Efficient
        num_hash = {}
        for index, num in enumerate(nums):
            diff = target - num
            if diff not in num_hash:
                num_hash[num] = index
            else:
                return [num_hash[num], index]
