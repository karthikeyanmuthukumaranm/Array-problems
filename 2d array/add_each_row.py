arr = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
for i in arr:
    row_total=0
    for j in i:
        row_total+=j
    print(row_total)