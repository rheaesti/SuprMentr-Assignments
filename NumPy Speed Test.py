import time
import numpy as np

nums = 1000000

list1 = list(range(nums))

start = time.time()
for i in range(len(list1)):
    list1[i] = list1[i] * 2
end = time.time()
print("List time:", end - start)

arr = np.arange(nums)

start = time.time()
arr = arr * 2
end = time.time()
print("NumPy time:", end - start)