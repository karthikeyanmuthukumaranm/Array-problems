arr = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
diagonal=0
others=0
for i in range(len(arr)):
    diagonal+=arr[i][i]
    others+=arr[i][len(arr)-i-1]
print(diagonal,others)