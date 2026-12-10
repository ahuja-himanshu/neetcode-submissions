class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for n, c in count.items():
            frequency[c].append(n)

        result = []
        for idx in range(len(frequency) -1, 0, -1): # starting from last to first and in descending order
            for i in frequency[idx]:
                result.append(i)
                if len(result) == k:
                    return result