# label the program written in prob4 with comments


import os
# Specify the directory path (you can change it to any directory you want)
directory_path = "/"
# Get the list of files and directories path
contents = os.listdir(directory_path)
#print each file and directary
for item in contents:
    print(item)