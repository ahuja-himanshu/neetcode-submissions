class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        nums_size = len(nums)
        answer: list[list[int]] = []

        # We know last 2 numbers cannot add to 3Sum
        for offset in range(nums_size - 2):
            first = nums[offset]
            if first > 0:
                break
            if offset > 0 and first == nums[offset - 1]:
                continue

            left = offset + 1
            right = nums_size - 1

            while left < right:
                curr_sum = first + nums[left] + nums[right]
                if curr_sum == 0:
                    answer.append([first, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif curr_sum < 0:
                    left += 1
                else:
                    right -= 1

        return answer
