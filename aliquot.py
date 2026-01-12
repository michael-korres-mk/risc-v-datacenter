import math

def aliquot(a1):
	al = 0
	for i in range(1, math.ceil(a1/2) + 1):
		if a1 % i == 0:
			al += i

	return al

a1 = 12
previous = a1
term = -1
while(previous != 1 and term != 0):
	term = aliquot(previous)
	previous = term
	print(term)
print(0)
