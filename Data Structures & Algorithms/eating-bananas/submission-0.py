class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
      left_pointer = 1
      right_pointer = max(piles)

      while left_pointer < right_pointer:
        total_hours = 0

        mid_pointer = (left_pointer + right_pointer) // 2

        for pile in piles:
          total_hours += (pile + mid_pointer - 1) // mid_pointer

          if total_hours > h:
            break
          
        if total_hours <= h:
          right_pointer = mid_pointer
        else:
          left_pointer = mid_pointer + 1

      return left_pointer    
        