class employee:
    language="py" #this is a class attribute
    salary=1200000

harry=employee()  #this is an instance attribute
harry.language="js" #insatance attribute takes preference over class attribute
print(harry.language,harry.salary)

