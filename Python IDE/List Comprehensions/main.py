# List comprehensions build new sequences concisely
squares = [n * n for n in range(1, 6)]
print("Squares:", squares)

# Filter with an 'if' clause
evens = [n for n in range(1, 11) if n % 2 == 0]
print("Evens:", evens)

# Nested comprehension to flatten a matrix
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [value for row in matrix for value in row]
print("Flattened:", flat)

# Dict comprehension: word -> length
lengths = {word: len(word) for word in ["apple", "bat", "car"]}
print("Lengths:", lengths)

# Set comprehension keeps unique results
initials = {word[0] for word in ["alpha", "beta", "alpha"]}
print("Initials:", sorted(list(initials)))
