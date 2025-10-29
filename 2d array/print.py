arr=[[2,4,5,6],
     [3,5,6,7]]
for i in arr:
    for j in i:
        print(j,end=' ')
    print()

arr=[[2,4,5,6],
     [3,5,6,7]]
total=0
for i in arr:
    for j in i:
        total+=j
print(total)