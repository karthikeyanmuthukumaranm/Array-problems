arr=[0,0,34,4,3,0,4,0]
pos=neg=zero=0
for i in arr:
    if i>pos:
        pos+=1
    elif i<neg:
        neg+=1
    else:
        zero+=1
print(pos,neg,zero)