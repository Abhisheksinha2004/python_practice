import numpy as np
arr_2d= np.array([[1,2,3],[4,5,6]])
print(arr_2d)
print(arr_2d.shape)
#size attribute returns tyotal number of elements in an array
arr=np.array([[10,20,30],[40,50,60]])
print(arr.size)
arr_1d=np.array([1,2,3])
arr_2d=np.array([[1,2,3],[4,5,6],[7,8,9]])
arr_3d=np.array([[[1,2],[3,4],[4,5],[6,7]]])
print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)
#checking the type of data type
arr_type=np.array([1,2,3,4])
print(arr_type.dtype)
arr_type2=np.array([1,2,3.8,4])
print(arr_type2.dtype)
#converting one data type to other
abhi=np.array([1.32,3.9,4.5,2.4])
int_con=abhi.astype(int)
print(int_con)
print(int_con.dtype)
print(abhi)