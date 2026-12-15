f1 = open("my.txt","w")
f1.write("hi shubhii is here")
f1.close()
f = open("my.txt","r")

r1 = f.readline()
print(r1)
f.close()
