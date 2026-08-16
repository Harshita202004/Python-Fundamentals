#write a program to find out whether a file is identical & matches the content of another file

with open("chapter9/file.txt") as f:
    content1=f.read()

with open("chapter9/poem.txt") as f:
    content2=f.read()

if(content1==content2):
    print("Yes these files are identical")

else:
    print("No these files not are identical")