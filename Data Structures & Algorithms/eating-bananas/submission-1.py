class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
      min_speed = 1
      max_speed = max(piles)

      while min_speed < max_speed:
        total_hours = 0
        average_speed = (min_speed + max_speed) // 2

        for pile in piles:
          total_hours += (pile + average_speed - 1) // average_speed
          if total_hours > h:
            break
          
        if total_hours <= h:
          max_speed = average_speed
        else:
          min_speed = average_speed + 1
          
      return min_speed
        