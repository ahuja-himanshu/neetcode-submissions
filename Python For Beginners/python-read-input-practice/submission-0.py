def add_two_numbers() -> int:
    num_list = [int(x) for x in input().split(",")]
    sum = 0
    for num in num_list:
        sum += num
    
    return sum


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
