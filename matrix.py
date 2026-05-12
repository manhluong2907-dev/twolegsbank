matrix = []
for i in range(4):
    row = list(map(int,input().split()))
    matrix.append(row)

x_ab = matrix[1][0] - matrix[0][0]
y_ab = matrix[1][1] - matrix[0][1]
x_cd = matrix[3][0] - matrix[2][0]
y_cd = matrix[3][1] - matrix[2][1]

det_matrix = x_ab*y_cd - y_ab*x_cd

if det_matrix != 0:
    t = ((matrix[2][0]-matrix[0][0])*y_cd - (matrix[2][1]-matrix[0][1])*x_cd) / det_matrix
    
    x = matrix[0][0] + t*x_ab
    y = matrix[0][1] + t*y_ab
    
    print(x, y)

else:
    if x_ab * (matrix[2][1]-matrix[0][1]) == y_ab * (matrix[2][0]-matrix[0][0]):
        print("MANY")
    else:
        print("NO")