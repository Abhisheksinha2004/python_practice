profile={
    "name":"Abhishek","age":21,"salary":200000
}

#dict.get()
l=profile.get("age","Not found")
print(l)

keys=profile.keys()
print(list(keys))

value=profile.values()
print(list(value))

all_items=profile.items()
print(list(all_items))  #returns tuple

popped_i=profile.popitem()
print(popped_i)
print(profile) #removes the last 
for k in profile.keys():
    print(k)
for k in profile.values():
    print(k)
    
for k in profile.items():
    print(k)    