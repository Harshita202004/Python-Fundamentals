a=int(input("Enter your age:"))

#if statement1
if(a%2==0):
    print("a is even")
#end of if statement1

#if statement2
if(a>=18):
    print("you are the above the age of consent")
    print("good for you")

elif(a<0):
    print("you are entering an invalid negative age")

else:
    print("you are the below the age of consent")
#end of if statement2


print("end of program")