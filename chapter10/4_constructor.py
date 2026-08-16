class employee:
    language="py" #this is a class attribute
    salary=1200000

    def __init__(self): # dunder method which is automatically called
        print("I am creating an object")

    def getinfo(self):
        print(f"The language is {self.language}. The salary is{self.salary}")

    @staticmethod
    def greet():
        print("good morning")

harry=employee()
harry.name="harry"
print(harry.name,harry.salary)

rohan=employee() # init method is called whenever object is created



# class employee:
#     language="py" #this is a class attribute
#     salary=1200000

#     def __init__(self,name,salary,language): # dunder method which is automatically called
#         self.name=name
#         self.salary=salary
#         self.language=language
#         print("I am creating an object")

#     def getinfo(self):
#         print(f"The language is {self.language}. The salary is{self.salary}")

#     @staticmethod
#     def greet():
#         print("good morning")

# harry=employee("harry",1300000,"js")
# print(harry.name,harry.salary)

