#selecting a specific column->use square bracket
#filtering rows->use boolean conditions
#combining multiple conditions
#selecting columns returns a series and dataframe multiple columns of data 
#column=df["Column Name"]
#subset=df["Column1","Column2","....."]

#filtering rows
#based on single conditiion 
# filtered_rows=df[df["Salary"]>50000]
#combine multiple conditions
# filterd_rows=df[(df["Column"]>value)&(df["Column2"]<value2)]
import pandas as pd
data={
    "Name":["Ram","Shyam","Ghanshyam","Dhanshyam","Aditi","Jagdish","Raj","Simran"],
    "Age":[28,34,22,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,7000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]
}
df=pd.DataFrame(data)
print("Sample DataFrame")
# print(df)
# print("Name (Single column return series)")
# print(df["Name"])
# #selecting multiple columns
# print("Name and Salary")
# print(df[["Name", "Salary"]])
high_salary=df[df["Salary"]>50000]
print("Employ with salary>50000")
print(high_salary)
filtered=df[(df["Age"]>30)&(df["Salary"]>50000)]
print("Employee list Age>30 +Salary>50000")
print(filtered)
#using OR condition
filtered_OR=df[(df["Age"]>35)|(df["Performance Score"]>90)]
print("Employee older than 35 or score>90")
print(filtered_OR)