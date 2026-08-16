f=open("chapter9/file.txt") #bydefault files are in read mode

lines=f.readlines()
print(lines,type(lines))

# #using while loop
# line=f.readline()
# while(line!=""):
#     print(line)
#     line=f.readline()


f.close()