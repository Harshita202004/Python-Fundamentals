#  SNAKE,WATER,GUN GAME

#we all have playes snake,water gun game in our childhood.if you haven't,google the rules of this game and write a python program capable of playing this game with the user

import random
'''
1 for snake
-1 for for water
0 for gun

'''

computer=random.choice([-1,0,1])
youstr=input("Enter your choice(s for snake, w for water, g for gun):")
youdict={"s":1,"w":-1,"g":0}
reversedict={1:"snake",-1:"water",0:"gun"}

you=youdict[youstr]

#by now we have 2 numbers(variables),you and computer

print(f"You chose {reversedict[you]}\n Computer chose {reversedict[computer]}")

if(computer==you):
    print("Its a draw")

else:
    if(computer==-1 and you==1): #-1-1=-2
        print("you win!")

    elif(computer==-1 and you==0): #-1-0=-1
        print("you lose!")

    elif(computer==1 and you==-1): #-1+1=2
        print("you lose!")

    elif(computer==1 and you==0): #0+1=1
        print("you win!")

    elif(computer==0 and you==-1): #0+1=1
        print("you win!")

    elif(computer==0 and you==1): #0-1=-1
        print("you lose!")

    else:
        print("something went wrong!")

    '''
    #or
    if((computer-you)==-1 or (computer-you)==2):
        print("you lose)
    else:
        print("you win)
    '''