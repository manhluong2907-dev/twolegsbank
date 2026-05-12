n, m = map(int,input().split())
matrix = []
for i in range (n):
    row = list(map(int, input().split()))
    matrix.append(row)
min_row = [min(row) for row in matrix]

max_col = []
for j in range(m):
    column_elements = [matrix[i][j] for i in range(n)]
    max_col.append(max(column_elements))

counts = 0
for i in range(n):
    for j in range(m):
        if matrix[i][j] == min_row[i] and matrix [i][j] == max_col[j]:
            counts += 1
print(counts)