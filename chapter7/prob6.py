#write a program to calculate the factorial of a given number using for loop

n =int(input("enter your number:"))
product=1
for i in range(1,n+1): # if we take it to n then it will go upto n-1
    product=product*i

print(f"The factorial of {n} is {product}")