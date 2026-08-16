#write a program to print the following start pattern

'''
*
***
*****
'''

n =int(input("enter your number:"))

for i in range(1,n+1):
    print("*"* (2*i-1),end="")
    print("")