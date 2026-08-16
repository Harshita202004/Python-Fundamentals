class employee:
    a=1

    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e=employee()
e.a=45

e.show()

#if we run this code without writing @classmethod then it will show 45
