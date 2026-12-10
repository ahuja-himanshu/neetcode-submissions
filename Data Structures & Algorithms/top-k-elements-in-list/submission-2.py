class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Recommended in interviews
        count = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for num, index in count.items():
            frequency[index].append(num)
        
        result = []
        for freq in range(len(frequency) - 1, 0, -1):
            for i in frequency[freq]:
                result.append(i)
                if len(result) == k:
                    return result
                
            