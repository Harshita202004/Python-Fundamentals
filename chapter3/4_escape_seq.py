#escape sequence characters:\n, \t, \' ,\\ for newline,tab,singlequote,backslash

a="harry is a good boy\n but not a bad\t boy"
b="ramu and radha 'went' to buy \"chocolate\""#read as a double quote
print(a)
print(b)

print("\n")
#sequence characters

print("Line1\nLine2")         # \n: New line
print("Name:\tHarshita")      # \t: Tab
print("This is a backslash: \\")  # \\: Backslash
print("It\'s a string")       # \': Single quote
print("He said \"Hi\"")       # \": Double quote
print("Carriage\rReturn")     # \r: Carriage return (overwrites beginning)
print("Back\bspace")          # \b: Backspace
print("Form feed\fNext page") # \f: Form feed (effect may vary)
print("Bell sound\a")         # \a: Alert (may beep on some systems)
print("Unicode heart: \u2764")# \u: Unicode character (❤️)

