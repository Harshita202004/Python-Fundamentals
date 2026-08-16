s={1,5,32,54,5,5,5,"harry"}
print(s,type(s))

s.add(566)
print(s,type(s))

print("example\n\n")

a = {1, 2, 3}
b = {3, 4, 5}

a.add(6)                      # {1, 2, 3, 6}
a.update([7, 8])              # {1, 2, 3, 6, 7, 8}
a.remove(2)                   # {1, 3, 6, 7, 8}
a.discard(100)               # No error even if 100 not in set

print(a.union(b))            # {1, 3, 4, 5, 6, 7, 8}
print(a.intersection(b))     # {3}
print(a.difference(b))       # Elements in a but not in b
print(a.symmetric_difference(b))  # Elements in a or b but not both
