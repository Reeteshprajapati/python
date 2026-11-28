matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
]
r =len(matrix)
c =len(matrix[0])
for i in range(0,r):
    for j in range(0,c):
        print(matrix[i][j],end=" ")
    print()