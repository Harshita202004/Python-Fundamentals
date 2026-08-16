#a file contains a word "donkey" multiple times.you need to write a program which replace this word with ##### by updating the same file

word ="donkey"

with open("chapter9/file4.txt","r") as f:
    content=f.read()

contentnew=content.replace("######",word)  #replace(old,new)

with open("chapter9/file4.txt","w") as f:
    f.write(contentnew)