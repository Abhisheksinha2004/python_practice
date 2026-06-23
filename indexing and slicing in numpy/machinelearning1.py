
import pandas as pd

dataset = pd.read_csv("C:\Users\HP\Downloads\Loan payments data.csv")

print(dataset.head(10))
print(dataset.shape)


# import zipfile

# with zipfile.ZipFile(r"C:\Users\HP\Downloads\loan_data_2017.csv.zip", 'r') as z:
#     print(z.namelist())
