from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_nums = dict(Counter(nums))
        return sorted(count_nums, key=count_nums.get, reverse=True)[0:k]        