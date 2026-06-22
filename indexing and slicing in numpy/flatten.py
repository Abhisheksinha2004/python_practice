#.ravel()->returns view
#.flatten()->returns copy
import numpy as np
arr=np.array([[2,44,53], [54,23,13]])
print(arr.ravel())
print(arr.flatten())