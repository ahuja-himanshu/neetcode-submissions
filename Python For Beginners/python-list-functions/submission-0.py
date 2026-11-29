from typing import List # this is used to add type hints for List type

def get_sum(my_list: List[int]) -> int:
    return sum(my_list)

def get_min(my_list: List[int]) -> int:
    return min(my_list)

def get_max(my_list: List[int]) -> int:
    return max(my_list)


# do not modify below this line
print(get_sum([1, 2, 3, 4, 5]))
print(get_sum([5, 4, 5, 6]))

print(get_min([7, 3, 4, 5]))
print(get_min([5, 4, 5, 6]))

print(get_max([7, 3, 4, 5]))
print(get_max([5, 4, 5, 6]))
