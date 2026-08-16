name="harry" # index numbering(->0,1,2,3,4)(<- -5,-4,-3,-2,-1)
print(name[0:3])
print(name[-4:-1])
print(name[1:4])
print(name[0:-4])

print(name[1:]) #is same as print(name[1:5])
print(name[:4]) #is same as print(name[0:4])

#string[start : end : step], alwys end index will not be included

word="amazing"
print(word[1:6:2]) #mzn

a="0123456789"
print(a[1:7:3]) #14

b="radhekrishna"
print(b[0:11:2])#rdersn
