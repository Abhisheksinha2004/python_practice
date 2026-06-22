python_list=[1,2,3,4,5]
print(python_list)
import numpy as np
numpy_array=np.array([1,2,3,4,5])##creating arrays with from list,use it when you have to convert list to array
print(numpy_array)

#creating arrays with default values
#zeros
arr_zero=np.zeros(3)
print(arr_zero)
arr_zero1=np.zeros((2,3))
print(arr_zero1)
#ones
arr_ones=np.ones(3)
print(arr_ones)
arr_ones1=np.ones((2,3))
print(arr_ones1)
#with any values full(shape,value)
fulled_array=np.full((2,3),4)
print(fulled_array)
#creating sequence of numbers
arr=np.arange(1,10,2)
print(arr)
#creating identity matrix
iden_arr=np.eye(3)
print(iden_arr)

