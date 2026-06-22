#
student={
    "name":"Abhishek sinha",
    "subjects" :{
        "phy":99,
        "chem":94,

        
    }
}
#using methods of keys
print(student["subjects"]["chem"])
print(student.keys())
print(list(student.keys()))
print(tuple(student.keys()))
print(len(student))
#using methods of values
print(student.values())
print(list(student.values()))
print(student.items())
print(list(student.items()))
pairs=list(student.items())
print(pairs[0])
#using get("key")
print(student.get("name"))
student.update({"surname":"sinha"})
print(student)
#sets in python
real={3,4,3,5,"hello","world","world"}
print(real)
print(len(real))
print(type(real))
print(real)
print(real)
emptydir={}
print(type(emptydir))
print(emptydir)
emptyset=set()
print(type(emptyset))
print(emptyset)
