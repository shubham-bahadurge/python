# a = int (input("entir your age  :"))
# if(a>18):
#     print("you are pass")
# else:
#     print("you are fail")  
# i = 0  
# while i< 5:
#     print(i)
#     i+=1
# for i in range(6):
#     print(i) 
# def bignumber(a,b,c):
#     if a>b and a>c :
#         return a
#     if b>a and b>c :
#         return b
    

#     else :
#        return c
# a=1
# b=5
# c=4

# print (f"this is greter number = {bignumber(a,b,c)}") 

# def sumn (n):
#     if n==1 or n==0:
#         return 1
#     return n+sumn(n-1)
# n = int(input("enter a natural number "))
# print (f"sun of n natural number is = {sumn(n)} " )

def table (a):
    t = ""
    for i in range(1,11,):
        t += f"{i}*{a}={i*a}  "
    return t
a = table(2)
print(a)
