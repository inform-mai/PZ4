from recursion_fib import *
from iteration_fib import *
from time import *
import logging
logging.basicConfig(level=logging.DEBUG,filename='Time.log',filemode='w',format="%(asctime)s %(levelname)s %(message)s")

#Проверим, что обе функции верно работают:
print(f'50 число рекурсивной функции: {f_rec(50)}')
print(f'50 число итеративной функции: {f_iter(50)}')

start_rec = time()
f_rec(50)
end_rec = time()
time_rec = end_rec - start_rec
logging.info(f'Time of Recursion function: {time_rec}')

start_iter = time()
f_iter(50)
end_iter = time()
time_iter = end_iter - start_iter
logging.info(f'Time of Iteration function: {time_iter}')

if time_iter<time_rec:
    logging.info(f'Iteration function faster then Recursion function, difference: {time_rec - time_iter}')
if time_rec<time_iter:
    logging.info(f'Recursion function faster then Iteration function, difference: {time_iter - time_rec}')
