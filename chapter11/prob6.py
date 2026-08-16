#write _str_()method to print the vector as follows

class Vector:
    def __init__(self, components):
        self.components = components
        self.n = len(components)

    def __add__(self, other):
        if self.n != other.n:
            raise ValueError("Vectors must have the same dimension for addition.")
        result = [self.components[i] + other.components[i] for i in range(self.n)]
        return Vector(result)

    def __mul__(self, other):
        if self.n != other.n:
            raise ValueError("Vectors must have the same dimension for dot product.")
        return sum(self.components[i] * other.components[i] for i in range(self.n))

    def __str__(self):
        # Use i, j, k for first three dimensions, then e4, e5, etc.
        labels = ['i', 'j', 'k'] + [f"e{d}" for d in range(4, self.n + 1)]
        parts = [f"{val}{labels[i]}" for i, val in enumerate(self.components)]
        return "Vector: " + " + ".join(parts)
    

# Example usage
v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

print(v1)            # Vector: 1i + 2j + 3k
print(v1 + v2)       # Vector: 5i + 7j + 9k
print(v1 * v2)       # 32
