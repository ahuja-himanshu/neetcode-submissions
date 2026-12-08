import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    rev_list: List[int] = []
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
    
    while heap:
        rev_list.append(heapq.heappop(heap))

    rev_list.sort(reverse=True)
    return rev_list

# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
