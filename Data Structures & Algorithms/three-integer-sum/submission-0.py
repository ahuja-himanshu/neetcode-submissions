class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        nums_size = len(nums)
        answer: List[List[int]] = []

        for offset in range(nums_size):
          # Check if the offset is positive.
          if nums[offset] > 0:
            break
          elif offset > 0 and nums[offset] == nums[offset - 1]:
            continue
          
          left = offset + 1
          right = len(nums) - 1

          while left < right:
              curr_sum = nums[offset] + nums[left] + nums[right]
              if curr_sum == 0:
                answer.append([nums[offset], nums[left], nums[right]])
                left, right = left + 1, right - 1
                while left < right and nums[left] == nums[left - 1]:
                  left += 1
                while left < right and nums[right] == nums[right + 1]:
                  right -= 1
              elif curr_sum < 0:
                left += 1
              elif curr_sum > 0:
                right -= 1
        
        return answer