def mang_xoan_oc(n,m):
    matrix = []     #tao ma tran
    for i in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)
    
    all_elements = []   #duoi ma tran ra thanh list 
    for row in matrix:
        all_elements.extend(row)

    for i in range(len(all_elements)):
        for j in range(0,len(all_elements)-i-1):
            if all_elements[j] > all_elements[j+1]:
                all_elements[j], all_elements[j+1] = all_elements[j+1], all_elements[j]

    res = [[0]*m for _ in range(n)]
    top, bottom = 0, n-1
    left, right = 0, m-1
    index = 0

    while top <= bottom and left <= right:
        for i in range(left, right+1):
            res[top][i] = all_elements[index]
            index += 1
        top += 1
        
        for j in range(top, bottom+1):
            res[j][right] = all_elements[index]
            index += 1
        right -= 1

        if top <= bottom:
            for i in range(right, left-1, -1):
                res[bottom][i] = all_elements[index]
                index += 1
            bottom -= 1
        
        if left <= right:
            for i in range(bottom, top-1, -1):
                res[i][left] = all_elements[index]
                index += 1
            left += 1

    for row in res:
        print(*row)


n, m = map(int, input().split())
mang_xoan_oc(n,m)