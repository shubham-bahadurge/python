#qus number 1 for print a table of given number 
a = int (input("enter a number ;"))
for a in range(a,a*11,a):
    print(a)
# #qus num 2 for 
l = ["shubham " ,"aarti" ,"aniket", "abhiman" ,"sarika"]

for i in l:
    print (i)
print ("only which start with s")
for i in l:
    if i.startswith("s"):
        print(i)
       
# #qus 3 for 
c = int (input("enter a number "))
i = 1 
while i<=10:
    b = i*c
    print(b)
    i+=1
