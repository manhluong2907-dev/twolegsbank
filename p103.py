matrix=[]
for i in range(2):
    row = list(map(int, input().split()))
    matrix.append(row)

det_matrix = matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
det_x = matrix[0][2]*matrix[1][1] - matrix[0][1]*matrix[1][2]
det_y = matrix[0][0]*matrix[1][2] - matrix[0][2]*matrix[1][0]

if det_matrix != 0:
    x = det_x / det_matrix
    y = det_y / det_matrix
    print(f"{x:.1f} {y:.1f}")
else:
    if det_x == 0 and det_y == 0:
        print("inf")
    else:
        print("0")