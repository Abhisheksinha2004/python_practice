#broadcasting is used for mathmatical operations on arrays without using loops
import numpy as np
prices=np.array([100,200,300])
discount=10
new_prices=prices-(prices*discount/100)
print(new_prices)
arr1=np.array([10,20,30,40])
result=arr1*2
print(result)
arr_2d=np.array([[10,20],[30,40]])
arr0=np.array([1,2])
#arr0=np.array([1,2,3]) could not be broadcasted because of shape
res=arr_2d+arr0 #1d to 2d array
print(res)