# write a class vector representing a vector of n dimensions.overload the + and + operator which calculates the sum and the dot(.) product of them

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
        dot_product = sum(self.components[i] * other.components[i] for i in range(self.n))
        return dot_product

    def __str__(self):
        return f"Vector({self.components})"


# Example usage:
v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

# Vector addition
v3 = v1 + v2
print("Sum:", v3)

# Dot product
dot = v1 * v2
print("Dot Product:", dot)
