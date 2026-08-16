#write a program to fill in a letter template given below with name and date.

letter='''
Dear <|name|>,
you are selected!
<|date|>
'''

print(letter.replace("<|name|>","harry").replace("<|date|>","24 sept 2025"))
print(letter.replace("<|name|>","ram").replace("<|date|>","23-01-2004"))