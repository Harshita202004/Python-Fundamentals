# Tuples are immutable, so they don't have methods like append(), remove(), or pop() which lists have.
# These two (count, index) are the only built-in methods available directly for tuples.

a=(1,23,45,45,False,"rohan","shivam")
print(a)

no=a.count(45)
print(no)

t = (1, 2, 3, 2, 2, 4)
print(t.count(2))  # Output: 3

t = (1, 2, 3, 4, 2)
print(t.index(2))  # Output: 1

#Indexing
t = (10, 20, 30, 40)
print(t[0])   # Output: 10
print(t[-1])  # Output: 40 (last element)

#Slicing
t = (1, 2, 3, 4, 5)
print(t[1:4])  # Output: (2, 3, 4)


###
#Length
print(len(t))  # Output: 5

#Concatenation
a = (1, 2)
b = (3, 4)
c = a + b
print(c)  # Output: (1, 2, 3, 4)

#  Repetition
t = (1, 2)
print(t * 3)  # Output: (1, 2, 1, 2, 1, 2)

# Membership Test
t = (10, 20, 30)
print(20 in t)      # Output: True
print(100 not in t) # Output: True

# Iteration
t = ('a', 'b', 'c')
for item in t:
    print(item)


#Tuple Unpacking
t = (1, 2, 3)
a, b, c = t
print(a, b, c)  # Output: 1 2 3

#Nested Tuples
t = (1, (2, 3), 4)
print(t[1][0])  # Output: 2

# Immutability
t = (1, 2, 3)
# t[0] = 100  ❌ This will raise TypeError












