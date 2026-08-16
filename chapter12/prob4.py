# Write a program to display a / b where a and b are integers.
# If b = 0, display infinity by handling the ZeroDivisionError.

try:
    a=int(input("Enter a:"))
    b=int(input("Enter b:"))
    print(a/b)
except ZeroDivisionError as v:
    print("Infinite")