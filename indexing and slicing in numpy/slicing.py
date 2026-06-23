import numpy as np
arr=np.array([10,20,30,40,50,60])
#arr[start:end:step]
print(arr[1:5])
print(arr[:4])
print(arr[::2])
print(arr[::-1])
#fancy indexing
print(arr[[1,4,2]])