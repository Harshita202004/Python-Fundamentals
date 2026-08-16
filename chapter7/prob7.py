#write a program to print the following start pattern
'''
    *
   ***
  *****
'''

n =int(input("enter your number:"))

for i in range(1,n+1):
    print(" " * (n-i),end="") # spaces #by default print statement gives the next line to prevent that end="" is used
    print("*"* (2*i-1),end="") #stars
    print("") #next line