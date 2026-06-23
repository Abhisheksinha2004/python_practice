import pandas as pd
#read data from csv(commmon separated value) file into a  dataframe
#
#reading excel file
#df=pd.read_excel()
#reading json file
dg=pd.read_json(r"C:\Users\HP\Desktop\python\indexing and slicing in numpy\sample_Data.json")
print(dg)
#previewing the data
# print("Display 10 rows of first")
# print(dg.head(10))
# print("Display 10 rows of last")
#print(dg.tail(10))

#for reading data from cloud plateform->use gcsfs labrary

#for getting summary of the data,we use info() method,it gives information related to
#no. of rows&columns ,column name,int64,data type,non null counts,memory usage of the data frame
# data={
#     "Name":["aad","dscd","asadffhh"],
#     "Age":[10,20,23],
#     "City":["Delhi","Mumbai","Patna"]
# }
# df=pd.DataFrame(data)
# print(df)
# print("Displaying the info of data set")
# print(df.info())
#describe method provide a summary of discriptive statistics for numerical columns in  data frame
# data={
#     "Name":["Ram","Shyam","Ghanshyam","Dhanshyam","Aditi","Jagdish","Raj","Simran"],
#     "Age":[28,34,22,30,29,40,25,32],
#     "Salary":[50000,60000,45000,52000,49000,7000,48000,58000],
#     "Performance Score":[85,90,78,92,88,95,80,89]
# }
# df=pd.DataFrame(data)
# print("sample DataFrame")
# print(df)
# print("Descriptive Statistics")
# print(df.describe())  
#how big is the data set
#what are the names of columns->to know this shape and columns are used
data={
    "Name":["Ram","Shyam","Ghanshyam","Dhanshyam","Aditi","Jagdish","Raj","Simran"],
    "Age":[28,34,22,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,7000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]
}
df=pd.DataFrame(data)
print(df)
print(f'Shape: {df.shape}')
print(f'Column Names: {df.columns}')
