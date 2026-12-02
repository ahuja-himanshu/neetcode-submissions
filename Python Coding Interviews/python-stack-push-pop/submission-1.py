from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    # return arr[::-1]
    rev_arr: List[int] = []
    for _ in range(len(arr)):
        rev_arr.append(arr.pop())

    return rev_arr


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
