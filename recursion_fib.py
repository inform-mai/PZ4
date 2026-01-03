from functools import *


@lru_cache()
def f_rec(n):
    if n == 1:
        return 1
    if n == 2:
        return 1
    if n > 2:
        return f_rec(n - 1) + f_rec(n - 2)
