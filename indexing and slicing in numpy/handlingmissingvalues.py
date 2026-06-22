#first finding missing values by using np.isnan(array)
import numpy as np
arr=np.array([1,2,np.nan,4,np.nan,5])
print(np.isnan(arr))
arr=np.array([1,2,4,5])
print(np.isnan(arr))
#we canont compare np.nan values
print(np.nan==np.nan)  #interview question
#replacing missing values with np.nan_to_num(array,nan=value) default=0
arr=np.array([1,2,np.nan,4,np.nan,5])
cleaned_arr=np.nan_to_num(arr,nan=12)
print(cleaned_arr)
#finding infinite values by using np.isinf(array)
arr=np.array([1,2,np.inf,4,-np.inf,6,7])
print(np.isinf(arr))
#replacing infinte values by using np.nan_tp_num(arr,posinf=,neginf=)
cleaned_arr=np.nan_to_num(arr,posinf=100,neginf=-100)
print(cleaned_arr)