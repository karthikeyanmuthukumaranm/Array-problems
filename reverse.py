arr=[0,0,34,4,3,0,4,0]
n=len(arr)
for i in range(n//2):
    arr[i],arr[n-i-1]=arr[n-i-1],arr[i]
print(arr)