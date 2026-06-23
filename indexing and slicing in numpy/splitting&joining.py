str="a,b,c"
print(str.split(",")) ##gives list seperated by commas

s=str.split(",")
print("after splitting",s)

#join(iterable)
result=",".join(s)
print(result)
print(",".join(['a', 'b', 'c']))
