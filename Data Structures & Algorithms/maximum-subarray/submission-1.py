class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
      # Kadane's Algorithm
      # Mix of UpDown and Dynamic Programming
      current_sum = 0
      max_sum = float('-inf')
      
      for index in range(len(nums)):
        current_sum += nums[index]
        max_sum = max(max_sum, current_sum)

        if current_sum < 0:
          current_sum = 0
      
      return max_sum