import numpy as np
empty_array = np.empty((2, 2))
full_array = np.full((2, 2), 7)
zeros=np.zeros((2,2))
arr = np.array([1, 2, 2, 3, 2, 4])
print(np.count_nonzero(arr == 2))  # 3
print(arr.size(0))
print(empty_array)
print(full_array)
print(zeros)
