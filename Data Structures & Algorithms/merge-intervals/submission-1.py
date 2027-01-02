class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
      intervals.sort(key=lambda interval: interval[0])
      output_intervals = [intervals[0].copy()]

      for index in range(1, len(intervals)):
        current_start = intervals[index][0]
        current_end = intervals[index][1]

        last_interval = output_intervals[-1]
        last_end = last_interval[-1]

        if current_start <= last_end:
          last_interval[-1] = max(last_end, current_end)
        else:
          output_intervals.append([current_start, current_end])

      return output_intervals