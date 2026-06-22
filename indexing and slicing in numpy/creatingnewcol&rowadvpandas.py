import pandas as pd
data={
    "Name":["Ram","Shyam","Ghanshyam","Dhanshyam","Aditi","Jagdish","Raj","Simran"],
    "Age":[28,34,22,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]
}
df=pd.DataFrame(data)
print(df)
#square brackets df["Column_Name"]=some data
# df["Bonus"]=df["Salary"]*0.1
# print(df)
#df.insert(loc,Column_Name,data)
df.insert(0,"Bonus",df["Salary"]*0.1)
print(df)
#updating values at specific position->df.loc[row_index,"Column Name"]=new value
df.loc[0,"Salary"]=55000
print(df)
#updating entire values
df["Salary"]=df["Salary"]*1.05   #increasing salary by 5%
print(df) 
#removing column
#df.drop(columns=["ColumnName"],inplace=True)
print("Modified Data")
df.drop(columns=["Bonus","Performance Score"],inplace=True)
print(df) 
