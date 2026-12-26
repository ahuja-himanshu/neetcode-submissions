class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left_pointer = 0
        right_pointer = len(nums) - 1

        while left_pointer <= right_pointer:
          mid_pointer = (left_pointer + right_pointer) // 2

          # Check if target is at the mid
          if nums[mid_pointer] == target:
            return mid_pointer
          
          # Check if the target exists on the left side of the array
          if nums[left_pointer] <= nums[mid_pointer]:

            # Check if the target is within the left side array range
            if nums[left_pointer] <= target < nums[mid_pointer]:
              # Move the right pointer
              right_pointer = mid_pointer - 1
            else:
              left_pointer = mid_pointer + 1
            
          else:
            # Target potentially exists on the right side of the array
            
            # Check if the target is within the right side array range
            if nums[mid_pointer] < target <= nums[right_pointer]:
              left_pointer = mid_pointer + 1
            else:
              right_pointer = mid_pointer - 1
          
        # Target element not found
        return -1
        