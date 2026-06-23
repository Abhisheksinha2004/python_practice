import seaborn as sns
import matplotlib.pyplot as plt
print(sns.get_dataset_names())
df=sns.load_dataset("titanic")
print(df.head())
# sns.scatterplot(x="age", y= "fare", data=df, palette=["red","Green","black"], hue="class", size="pclass")
# plt.show()
# sns.histplot(df["age"],kde= True, bins= 15)
# plt.show()
# sns.barplot(x=df["sex"],y = df["fare"], palette=["red","green"])
# plt.show()

#following are used for  the outliers
# sns.boxplot(x=df["pclass"], y= df["fare"], palette=["red", "green"],hue=df["sex"])
# plt.show()

# sns.violinplot(x=df["pclass"],y=df["fare"], hue=df["sex"],palette=["red","green"])
# plt.show()

# sns.stripplot(x=df["pclass"],y=df["fare"],hue=df["sex"], palette=["red","green"],dodge="True")
# plt.show()
sns.jointplot(x=df["age"], y=df["fare"],palette=["red","green"],kind="hex",cmap="YlGnBu")
plt.show()