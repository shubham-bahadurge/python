import random
snake = 1
water = 2
gun = 3
print("==== welcome to shubhiii ====")
print("==== chose one ====")
print("snake = 1, water = 2, gun = 3")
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

computer = random.choice([1, 2, 3])
youchoise = int(input("enter your choise : "))


gmae(computer,youchoise)