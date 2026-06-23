a=[1,2,3]
b=[4,5,6]
a.append(5)
print(a,b)
a.extend(b)
print(a)
a.insert(0,"Hi coders") #inserting at perticular index
print(a)


a=[1,2,3]
popped=a.pop(0) #deleting the particular index element

print(popped)

c=[1,2,3]
d=[3,4,5]

#set function
s1=set(c)
s2=set(d)

s3=s1.intersection(s2)
print(list(s3))