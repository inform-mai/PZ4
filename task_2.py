def summing(my_list):
    total_sum = 0
    for i in my_list:
        if type(i) == list:
            total_sum += summing(i)
        else:
            total_sum += i
    return total_sum


print(summing([1, [2, 3], [4, [5, 6]], [-1, -5], 0]))
