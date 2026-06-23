#Sorting data in column->use sort_values()
#df.sort_values(by="Column Name", True/False,inplace=True)
import pandas as pd
data={
    "Name":["Arun","Varun","Karun"],
    "Age":[28,34,22],
    "Salary":[1000,2000,3000]

}
df=pd.DataFrame(data)

# df.sort_values(by="Age",ascending=True, inplace=True)
# print("Sorted Age by Ascending")
# print(df)
df.sort_values(by=["Age","Salary"],ascending=[True,False], inplace=True)
print("Sorted Age by ascending and salary by descending")
print(df)
#Agreegation ->summary statistics
# df["Column Name"].mean()
# df["Column Name"].sum()
# df["Column Name"].min()
# df["Column Name"].max()
data={
    "Name":["Arun","Varun","Karun","Narun","MArun"],
    "Age":[28,34,22,34,28],
    "Salary":[5000,6000,45000,52000,48000]

}
df=pd.DataFrame(data)
avg_salary=df["Salary"].mean()
print(avg_salary)
#grouping and agreegation
grouped=df.groupby("Age")["Salary"].sum()
print(grouped)
#df.groupby("Age")->it creates goup based on the  unique  value in age column
#age=22->[45000]
# age=28->[50000,480000]
# age=34[60000,52000]
# [Salary].sum()
# age=22->[45000]
# age=28[50000,480000]->530000
# age=34[60000,520000]->112000
#for multiple columns
grouped=df.groupby(["Age","Name"])["Salary"].sum()
print(grouped)
#common agreggation function
# sum(),mean(),count(),min(),max(),std()