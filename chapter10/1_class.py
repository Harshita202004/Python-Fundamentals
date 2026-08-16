class employee:
    language="python" #this is a class attribute
    salary=1200000

harry=employee()  #this is an instance attribute
harry.name="harry"
print(harry.name,harry.language,harry.salary)

#here name is insatance attribute and salary and language are class attributes as they directly belong to the class

rohan=employee() #rohan is object
print(rohan.salary,rohan.language)