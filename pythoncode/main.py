#my first mini project in python
import random
print("==== welcome to shubhiii ====")
print("==== chose one ====")
print("snake = 1, water = 2, gun = 3")
#function for game 
def gmae (computer,youch):
    if computer==youch:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== macth drow ===")
    elif computer == 1 and youch == 2:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}") 
        print("=== computer win ===")
    elif computer == 1 and youch == 3:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== you win ===")
    elif computer ==2 and youch == 1:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== you win ===")
    elif computer ==2 and youch == 3:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== you win ===")
    elif computer ==3 and youch == 1:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== computer win  ===")
    elif computer ==3 and youch == 2:
        print(f"cpmuter choice : {computer}")
        print(f"your choice : {youchoise}")
        print("=== computer win ===")
#computer choce randomly
computer = random.choice([1, 2, 3])
#you can choise
name = input("enter your name : ")
youchoise = int(input("enter your choise : "))
if(youchoise<=3 and 0<youchoise):
    gmae(computer,youchoise)
    print(f"*** thank you {name} ***")
else:
    print(f"!!! {name} enter choice btw 1 to 3 !!! ")
