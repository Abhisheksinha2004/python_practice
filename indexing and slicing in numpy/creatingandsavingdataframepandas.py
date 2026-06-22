import pandas as pd
data={
    "Name":["aad","dscd","asadffhh"],
    "Age":[10,20,23],
    "City":["Delhi","Mumbai","Patna"]
}
df=pd.DataFrame(data)
print(df)
#saving to the csv file and removing the index
# df.to_csv("Hero.csv", index=False)
#saving to the excel file 
df.to_excel("Hero.xlsx", index=False)
#saving to the json file
df.to_json("abhi.json",index=False)