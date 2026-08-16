#the self prevents the default parameter sending

class employee:
    language="py" #this is a class attribute
    salary=1200000

    def getinfo(self):
        print(f"The language is {self.language}. The salary is{self.salary}")

    @staticmethod #means we dont need any object 
    def greet():
        print("good morning")

harry=employee()
harry.language="js"
harry.greet()
harry.getinfo() #same as employee.getinfo(harry)