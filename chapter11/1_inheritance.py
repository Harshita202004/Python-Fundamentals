class employee: #base/parent class
    company="ITC"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.salary}")

class programmer(employee):  # derived/child class
    company="ITC infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")

a=employee()
b=programmer()

print(a.company,b.company)