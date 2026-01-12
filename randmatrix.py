import random

def random_int_matrix(rows, cols, low, high):
    return [
        [random.randint(low, high) for _ in range(cols)]
        for _ in range(rows)
    ]

# example
mat = random_int_matrix(4, 4, 0, 9)
for row in mat:
    print(row)
