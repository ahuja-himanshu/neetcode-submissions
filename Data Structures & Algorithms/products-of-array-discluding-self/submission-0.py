from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_size = len(nums)
        answer = [1] * num_size

        # For left product
        left = 1
        for i in range(num_size):
          answer[i] = left
          left *= nums[i]

        # For right product
        right = 1
        for i in range(num_size - 1, -1, -1):
          answer[i] *= right
          right *= nums[i]
        
        return answer