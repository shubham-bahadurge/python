def table (a):
    b = ""
    for i in range(1,11):
        b += f"{a}*{i}={i*a} "
    return b
for i in range(2,21):
    a = table(i)
    f = open(f"tables/table{i}.txt","w")
    f.write(a)
    f.close()

