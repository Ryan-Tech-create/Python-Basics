#open(filename,mode)
#mode-w-write,r-read a-append x-create
x=open('example.txt','r')
print(x.read())
x.close()
#write
y=open('demo.txt','w')
y.write("I study Programming")
y.close()
#append
z=open('example.txt','a')
z.write('\n this is some appended text')
z.close()
#read
x=open('example.txt','r')
print(x.read())
x.close()
