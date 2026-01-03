def f_iter(n):
    num_1 = 0
    num_2 = 1
    for i in range(n - 1):
        sm = num_1 + num_2
        num_2, num_1 = sm, num_2
    return num_2