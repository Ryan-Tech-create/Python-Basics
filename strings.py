student_name="Ryan"
last_name=" Njogu"
#+-concatenation
print(student_name + last_name)
my_course="fullstack"
#strings methods find(),uppercase()
print(my_course)
print(my_course.upper())
print(my_course.title())
print(my_course.find("s"))
print(my_course.replace("fullstack","python"))
#len()
print(len(my_course))

#substring/slicing
my_fav="python"
print(my_fav)
print(len(my_fav))
print(my_fav[0:3])   #from 0 to 2
print(my_fav[2:])  #from 2 to the end
print(my_fav[:4])  #from beginning to 3rd
print(my_fav[::2])  #step
text="fullstack"
print(text[0:4])
print(text[4:])
print(text[:7])
#full
#stack
#fullsta

#fstring
name="Ryan"
fav_hobbie="football"
print(f"my name is {name} and my favorite hobbies is {fav_hobbie}")
#escape characteres
print(f"hello \n this goes to new line")
#\t-tab
print("name: \t course:")
#\"
print("he said \"hi\"")
#"don't be sorry be better" -kratos
print("\"Don\'t be sorry, be better\" -Kratos")
#\'
print('it\'s a good day')
