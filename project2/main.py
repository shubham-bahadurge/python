import random
print("--- welcome to shubhiii ---")
name = input("enter your name :")
print(f"{name} lets play the game ")
print("---------------------")
print("******** rules ********")
print(f"{name} you have to guess a number btw 1 to 100\n you have 7 chances \n if you guess right you will win ")
print("----------------------")

num2 = random.randint(1,100)
ind = 1
while ind<=7 :
    num = int(input("enter a number :")) 
    ind+=1     
    if num==num2 :
        print(f"{name} win ")
        break

    elif num<num2 :
        print(f"{name} its too low")
    elif num>num2 :
        print(f"{name} its too high")
else :

    print(f"game over \nnumber was {num2}\n-----thank {name}------")
