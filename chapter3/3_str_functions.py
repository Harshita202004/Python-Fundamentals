name="harry"
print(len(name))
print(name.endswith("rry")) #return true
print(name.startswith("ha")) #return true
print(name.capitalize()) #Harry


# Sample string for demonstration
s = "  Hello World  "
s2 = "banana"
s3 = "abc123"
s4 = "Python is fun"
s5 = "123"

print("Original string:", repr(s))

# 1. len()
print("Length:", len(s))

# 2. lower()
print("Lowercase:", s.lower())

# 3. upper()
print("Uppercase:", s.upper())

# 4. strip()
print("Stripped:", s.strip())

# 5. replace()
print("Replace 'World' with 'Python':", s.replace("World", "Python"))

# 6. split()
print("Split by space:", s.strip().split(" "))

# 7. join()
print("Join with '-' :", "-".join(["a", "b", "c"]))

# 8. find()
print("Find 'l':", s.find("l"))  # first occurrence

# 9. index()
print("Index of 'W':", s.index("W"))

# 10. startswith() / endswith()
print("Starts with '  He':", s.startswith("  He"))
print("Ends with 'ld  ':", s.endswith("ld  "))

# 11. capitalize()
print("Capitalize:", s.strip().capitalize())

# 12. title()
print("Title Case:", s.strip().title())

# 13. count()
print("Count 'a' in 'banana':", s2.count("a"))

# 14. isalnum()
print("Is alphanumeric:", s3.isalnum())

# 15. isalpha()
print("Is alphabetic:", "abc".isalpha())

# 16. isdigit()
print("Is digit:", s5.isdigit())

# 17. isupper() / islower()
print("Is uppercase:", "ABC".isupper())
print("Is lowercase:", "abc".islower())

# 18. zfill()
print("Zfill (5):", "42".zfill(5))

# 19. format() / f-string
name = "Alice"
age = 25
print("Hello, {}".format(name))
print(f"{name} is {age} years old.")
