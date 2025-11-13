def add_vectors(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Vectors must be of same length")
    return [v1[i] + v2[i] for i in range(len(v1))]

vec1 = [1, 2, 3]
vec2 = [4, 5, 6]
result = add_vectors(vec1, vec2)
print("Vector 1:", vec1)
print("Vector 2:", vec2)
print("Sum:", result)

