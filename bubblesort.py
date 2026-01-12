mylist = [99, 80, 2, 69, 33, 36, 13, 65, 75, 32]

for i in range(1,len(mylist)):
    for j in range(len(mylist)-1, i-1,-1):

        if mylist[j - 1] > mylist[j]:
            temp = mylist[j]
            mylist[j] = mylist[j - 1]
            mylist[j - 1] = temp
            
print(mylist)
