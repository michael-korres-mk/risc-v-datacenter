import random

def random_int_array(size, low, high):
    return [random.randint(low, high) for _ in range(size)]

# example
arr = random_int_array(10, 0, 100)
print(arr)
