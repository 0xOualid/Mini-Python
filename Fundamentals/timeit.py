### Timing Your Code ###

import timeit

# info = dir(timeit)
# print(info)

test1 = timeit.timeit("word = 'Hello'; word * 1000")
print(test1)

test2 = timeit.timeit(stmt="random.randint(0, 1000)", setup="import random")
print(test2)

test3 = timeit.repeat(stmt="random.randint(0, 1000)", setup="import random", repeat=4)
print(test3)

