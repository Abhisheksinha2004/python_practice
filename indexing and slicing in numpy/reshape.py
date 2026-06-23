import numpy as np
#reshape(rows,columns)
arr=np.array([20,32,332,728,21,12])
print(arr.reshape(2,3)) #it does not create a copy,it returns view
