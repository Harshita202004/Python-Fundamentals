#write a program to rename a file to "renamed_by_python.txt"

with open("chapter9/old.txt") as f:
    content=f.read()

with open("chapter9/renamed_by_python.txt","w") as f:
    f.write(content)

