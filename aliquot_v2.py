# Read initial term (assumed 1–99999)
a = int(input("a1 = "))

print(a)

# Compute up to 50 next terms
for step in range(50):

    sum = 1          
    d = 2
    while d * d <= a:
        if a % d == 0:
            sum = sum + d
            if d != a // d:
                sum = sum + (a // d)
        d = d + 1

    a = sum
    print(a)

    if a == 0:
        break
