#list-a collection of items stored in one variable
#lists are ordered,changeble and allow duplicates
students=["John","Mary","Lewis","Lucy","Jackson"]
print(students)
print(type(students))
mynum=[39,89,76,78,45,67]
print(mynum)
print(type(mynum))
#list constructor list()
mycourses=list(("HTML","CSS","JavaScript","Python"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list methods len(),insert(),remove()
#len
print(len(students))
print(len(mycourses))
#append()
students.append("James")
print(students)
#remove()
students.remove("Lewis")
print(students)
#insert()-adds item at given index
students.insert(1,"Anna")
print(students)
print(students)
#pop(),sort()
#loop
for a in students:
    print(a)
for x in students:
    print(x)