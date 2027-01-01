import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # # Brute force solution
        # nums.sort()
        # return nums[-k]

        # Min Heapify solution
        min_heap = nums[:k] # Create a list upto k elements. MinHeap is implemented using List
        heapq.heapify(min_heap) # Create minheap

        for index in range(k, len(nums)):
          if nums[index] > min_heap[0]:
            # If element is bigger than our minheap root node, we replace it
            heapq.heapreplace(min_heap, nums[index])
        
        # Return the root element from minheap as it is guaranteed to be the kth largest
        return min_heap[0]
