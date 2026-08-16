marks={
    "harry":100,
    "subham":56,
    "rohan":23,
    0:"harry"
}

print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"harry":99,"renuka":100})
print(marks)

print(marks.get("harry2")) #prints none
# print(marks["harry2"]) #returns an error

print("example\n\n")

student = {
    "name": "Alice",
    "age": 21,
    "course": "Python"
}

print(student.get("name"))            # Alice
print(student.keys())                 # dict_keys(['name', 'age', 'course'])
print(student.values())               # dict_values(['Alice', 21, 'Python'])
print(student.items())                # dict_items([('name', 'Alice'), ('age', 21), ('course', 'Python')])

student.update({"age": 22})
print(student)                        # {'name': 'Alice', 'age': 22, 'course': 'Python'}

print(student.pop("course"))          # Python
print(student)                        # {'name': 'Alice', 'age': 22}

student.clear()
print(student)                        # {}
