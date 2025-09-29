import random
'''-1 for snake, 0 for water, 1 for gun'''
computer = random.choice([-1,0, 1])
youstr = input("Enter your choice: ")
youDict = {'s': -1, 'w': 0, 'g': 1}
reverseDict = {-1: 'snake', 0: 'water', 1: 'gun'}
you = youDict[youstr]
print(f" You chose {reverseDict[computer]}\n computerg chose {reverseDict[you]}")
if (you == computer):
    print("It's a Draw")
else:
    if (you == 1 and computer == 0) :
        print("You Win")
    elif (you == -1 and computer == 0):
        print("You Win")
    elif (you == -1 and computer == 1):
        print("You Lose")
    elif (you == 0 and computer == 1):
        print("You Win")
    elif (you == 0 and computer == -1):
        print("You Lose")
    elif (you == 1 and computer == -1):
        print("You Win") 
                   

    else:

     print("Something went wrong")    