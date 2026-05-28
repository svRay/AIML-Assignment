import time
import numpy as np

n = 1_000_000

py_list = list(range(n))

start_time = time.time()
py_result = [x * 2 for x in py_list]
list_time = time.time() - start_time

np_array = np.arange(n)

start_time = time.time()
np_result = np_array * 2
numpy_time = time.time() - start_time

print(f"Python List Time: {list_time:.6f} seconds")
print(f"NumPy Array Time: {numpy_time:.6f} seconds")
print(f"Speedup: {list_time / numpy_time:.2f}x faster")