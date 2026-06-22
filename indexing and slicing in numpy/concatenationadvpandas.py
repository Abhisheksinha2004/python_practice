# vertically(row-wise) axis=0
# horizontally(column wise) axis=1

# pd.concate([df1,df2],axis=0,ignore_index=True)
import pandas as pd
#region1
df_Region1=pd.DataFrame({
    "CustomerID":[1,2],
    "Name":["Gopal","Raju"]
})
#region2
df_Region2=pd.DataFrame({
    "CustomerID":[3,4],
    "Name":["Shyam","Baburao"]
    
})
#concatenate vertically
df_concat=pd.concat([df_Region1,df_Region2],ignore_index=True) #defaultly->axis=0
print(df_concat)
df_concat=pd.concat([df_Region1,df_Region2],ignore_index=True,axis=1) 
print(df_concat)
