import matplotlib.pyplot as plt
#plt.bar(x,height,color="color name",width=value,label="label name")
# product =["A","B","C","D"]
# sales=[1000,1500,800,1200]
# plt.bar(product , sales , color="orange", label="Sales 2025")
# plt.xlabel("Product")
# plt.ylabel("Sales")
# plt.title("Product Sale Comparison")
# plt.legend()
# plt.show()


#plt.pie(values, labels=label_list, colors=color_list, autopct="%1.1f%%")
# regions=["North","South","East","West"]
# revenue=[3000,2000,1500,1000]
# plt.pie(revenue, labels=regions, autopct="%1.1f%%", colors=["gold","skyblue","lightgreen","coral"])
# plt.title("Revenue contribution by Region")
# plt.show()

# plt.hist(data,bins=number_of_bins, color="colorname", edgecolor="black")
# scores=[45,67,89,56,78,88,92,60,74,81,59,66,75,82,70,73,68,77]

# plt.hist(scores, bins=5, color="purple",edgecolor="black")
# plt.xlabel("Score Range")
# plt.ylabel("Number of students")
# plt.title("score Distribution of Student")
# plt.show()

# scatter->used in machine learning
plt.scatter(x,y, color="color_name", marker="marker style", label="label name")
hours_studies=[1,2,3,4,5,6,7,8]
exam_scores=[50,55,60,65,70,75,80,85]

plt.scatter(hours_studies,exam_scores, color="green", marker="o", label="Student Data")

plt.xlabel("Hours studied")
plt.ylabel("Exam score")
plt.title("Relationship between Study Time and Exam Score")
plt.legend()
plt.grid(True)
plt.show()