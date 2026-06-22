emptyset=set()
emptyset.add(232)
emptyset.add(12)
emptyset.add(("Abhishek",321,"computer engineering"))
print(emptyset)
# emptyset.add([2,4,45])
#set cant use dir and list only tuple
print(emptyset)
set={2,4,3,"hello","py"}
print(set.pop())
print(set.pop())
#set.pop pick randomly and removes it
print(set)
#union and intersection in sets
set1={2,34,4,45,33}
set2={43,2,54,53,33,4}
print(set1.union(set2))
print(set1.intersection(set2))