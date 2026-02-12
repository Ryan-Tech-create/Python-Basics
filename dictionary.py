#dictionary-stores data in key value pairs
student={
    "name":"Mike",
    "age":17,
    "city":"Mombasa"
}
print(student)
print(type(student))
#accessing values
print(student["name"])
print(student["city"])
#changing value
student["city"] = "New York"
print(student)
#adding key:value
student["course"] = "Python"
print(student)
#print all keys .keys()
print(student.keys())
#all values()
print(student.values())
#items
print(student.items())
#loop through the keys
for x in student.keys():
    print(x)
#loop through all values
for y in student.values():
    print(y)
#loop through all keys and values
for x,y in student.items():
    print(x,":",y)
