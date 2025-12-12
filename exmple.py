#sum of first n number and find time complexity,space complexity
from time import time
import tracemalloc as tm
# def sumofn(n):
#     sum = 0
#     for i in range(1,n+1):
#         sum = sum+i
#     return sum

#solution 2
# def sumofn(n):
#     return int(n*(n+1))/2

# start_time = time()
# x=sumofn(100000000000000)
# end_time = time()
# duration_time = start_time-end_time
# print(x)
# print(duration_time)

#space complexity
def sumofn(n):
    sum = 0
    for i in range(1,n+1):
        sum = sum+i
    return sum
tm.start()
x=sumofn(1000)
print(x)
print(tm.get_traced_memory())
tm.stop()