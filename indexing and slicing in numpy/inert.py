# np.insert(array,index,value,asix=none)   asix is taken in 2d
# in 2d , asix=0 for row wise and asix =1 for column wise
import numpy as np
arr=np.array([12,32,44,2,13,45,54,245,40])
new_arr=np.insert(arr,3,420)
print(new_arr)
arr_2d=np.array([[1,2],[45,6]])
new_arr_2d=np.insert(arr_2d,1,[27,11],axis=0)
print(new_arr_2d)
new_arr_2d=np.insert(arr_2d,1,[27,11],axis=1)
print(new_arr_2d)
#Insertion at end->use append 
arr1=np.array([1,23,3,4,65])
new_arr_1=np.append(arr1,12)
print(new_arr_1)
new_arr_1=np.append(arr1,[254,12,54])
print(new_arr_1)