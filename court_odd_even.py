arr=[0,0,34,4,3,0,4,0]
odd_count=0
even_count=0
for i in arr:
    if i%2==0:
        even_count=even_count+1
    else:
        odd_count+=1
print(odd_count)
print(even_count)